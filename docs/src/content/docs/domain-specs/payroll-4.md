---
title: "Payroll (part 4): income tax, benefits, gratuity and reports"
description: "Tax slabs, exemption declarations and proofs, housing relief, withholding tax on the slip, flexible benefits, incentives, gratuity and payroll reports."
sidebar:
  order: 73
---

This is part 4 of 5 of the payroll specification. Part 1 (payroll.md) lists the parts and defines the records and terms used here.

## Scope

This part covers income tax on salary (periods, slabs, declarations, proofs, the calculation on a slip), housing rent relief [India], flexible benefit applications and claims, incentives, retention bonuses, gratuity and the payroll reports. Rates and limits are data the employer maintains; the rules give none for any tax year.

## Requirements

### Periods and tax slabs

### PAY-R-301 Payroll period

The system must keep named tax periods per company with a start and end date ([H-PAY-RUN-TAX-459](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-459), [H-PAY-RUN-TAX-461](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-461), [H-PAY-RUN-TAX-462](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-462), [H-PAY-RUN-TAX-463](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-463)).

- Refusals: end before start (equal is allowed) ([H-PAY-RUN-TAX-071](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-071)); any overlap with another period of the company, including shared endpoints or one period enclosing the other ([H-PAY-RUN-TAX-072](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-072)).
- Lookup: the period of a company containing both given dates, else none ([H-PAY-RUN-TAX-073](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-073)). No ordering among candidates is defined.
- A new period is suggested as starting the day after the latest visible end of any company (else the default year start), and ending twelve months after its start less one day ([H-PAY-RUN-TAX-077](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-077)).
- Roles: System Manager, HR Manager, HR User maintain; Employee reads ([H-PAY-RUN-TAX-460](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-460)).

### PAY-R-302 Income tax slab

The system must keep submittable tax tables with an effective date, bands, optional other charges and limits ([H-PAY-RUN-TAX-406](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-406), [H-PAY-RUN-TAX-408](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-408), [H-PAY-RUN-TAX-411](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-411)).

| Data | Rule |
|---|---|
| Effective from | Required ([H-PAY-RUN-TAX-408](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-408)) |
| Company, currency | Currency required, taken from the company when a company is set ([H-PAY-RUN-TAX-062](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-062), [H-PAY-RUN-TAX-414](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-414), [H-PAY-RUN-TAX-416](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-416)) |
| Allow tax exemption | Default off ([H-PAY-RUN-TAX-409](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-409)) |
| Standard exemption amount | Optional, not negative ([H-PAY-RUN-TAX-413](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-413)) |
| Tax relief limit | Optional, not negative; income at or below it pays nothing ([H-PAY-RUN-TAX-417](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-417), [H-PAY-RUN-TAX-064](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-064)) |
| Disabled | Can be changed after submission ([H-PAY-RUN-TAX-412](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-412)) |
| Bands | From amount (required, default 0), to amount (empty or zero = no upper limit), percent (required), condition expression (optional) ([H-PAY-RUN-TAX-501](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-501), [H-PAY-RUN-TAX-502](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-502), [H-PAY-RUN-TAX-503](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-503), [H-PAY-RUN-TAX-504](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-504), [H-PAY-RUN-TAX-066](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-066)) |
| Other charges | Description, percent, optional minimum and maximum taxable income ([H-PAY-RUN-TAX-419](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-419), [H-PAY-RUN-TAX-420](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-420), [H-PAY-RUN-TAX-421](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-421), [H-PAY-RUN-TAX-422](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-422)) |
| Marginal relief limit [India] | Shown only for INR with a positive relief limit ([H-PAY-RUN-TAX-540](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-540)) |

- Roles: System Manager, HR Manager, HR User ([H-PAY-RUN-TAX-407](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-407)). A submitted slab offers creating a structure assignment with it ([H-PAY-RUN-TAX-063](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-063)).

### PAY-R-303 Which components are taxed by formula

The system must pick the income tax components for a slip in this order ([H-PAY-SLIP-305](/kb/rules/h-pay-slip-3/#h-pay-slip-305), [H-PAY-SLIP-306](/kb/rules/h-pay-slip-3/#h-pay-slip-306)).

1. Evaluated structure deductions flagged "variable on taxable salary" with no formula and a zero fixed amount (the row condition is not tested).
2. Otherwise variable rows already on the slip.
3. Otherwise, only for a new slip, the enabled variable components of the company; if the company has its own list the general ones are ignored; a notice is shown.

- Setting: component flag variable on taxable salary.

### PAY-R-304 Periods in the year and periods remaining

The system must compute how many pay periods remain from the slip start to the earlier of relieving date and period end ([H-PAY-SLIP-272](/kb/rules/h-pay-slip-3/#h-pay-slip-272), [H-PAY-RUN-TAX-075](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-075), [H-PAY-RUN-TAX-076](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-076)).

- Monthly: months = 12 times year difference plus month difference, plus 1 when the end day is at least the start day. Calendar months count even if pay depends on payment days.
- Other frequencies: inclusive days of the interval divided by inclusive days of the slip period, not rounded or clamped.
- A later joining date does not shorten the count; an earlier relieving date does ([H-PAY-SLIP-272](/kb/rules/h-pay-slip-3/#h-pay-slip-272)).
- The total number of periods in the year is counted the same way over the whole payroll period, with no joining or relieving date applied ([H-PAY-SLIP-272](/kb/rules/h-pay-slip-3/#h-pay-slip-272), [H-PAY-RUN-TAX-075](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-075), [H-PAY-RUN-TAX-076](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-076)).

### Annual taxable income

### PAY-R-305 Actual income of the period

The system must take income already paid from submitted slips of the employee whose start and end both fall between the period start and the current slip start ([H-PAY-SLIP-311](/kb/rules/h-pay-slip-3/#h-pay-slip-311), [H-PAY-SLIP-313](/kb/rules/h-pay-slip-3/#h-pay-slip-313)).

- prior taxable = sum of taxable non-flexible earnings, plus the opening taxable earnings from the assignment, minus exempt deductions when the slab allows exemptions ([H-PAY-SLIP-313](/kb/rules/h-pay-slip-3/#h-pay-slip-313)).
- Openings (taxable earnings and tax already deducted) apply only when the assignment starts on or after the period start ([H-PAY-SLIP-312](/kb/rules/h-pay-slip-3/#h-pay-slip-312), [H-PAY-SLIP-314](/kb/rules/h-pay-slip-3/#h-pay-slip-314)).
- prior tax = non-flexible variable tax rows of that component on those slips plus the opening ([H-PAY-SLIP-314](/kb/rules/h-pay-slip-3/#h-pay-slip-314)).
- Amounts are summed without currency conversion ([H-PAY-SLIP-311](/kb/rules/h-pay-slip-3/#h-pay-slip-311)).

### PAY-R-306 Current and future income

- Each taxable earning is split into the structure part (amount less additional increment) and the extra part; a row without an increment counts its default amount in full-cycle mode, and the adjusted amount in payment-day mode. Rows left out of the slip total still count if taxable ([H-PAY-SLIP-315](/kb/rules/h-pay-slip-3/#h-pay-slip-315)).
- future structured = full-cycle taxable earnings times (remaining periods rounded to the nearest whole, ties to even, minus 1); there is no floor at zero ([H-PAY-SLIP-318](/kb/rules/h-pay-slip-3/#h-pay-slip-318)).
- A recurring additional increment is projected by months: relieving date if any, else its end date, capped at period end; months = 12 times year difference plus month difference, minus 1 if positive and same month number. Calendar months apply to every frequency ([H-PAY-SLIP-317](/kb/rules/h-pay-slip-3/#h-pay-slip-317)).
- Exempt deductions reduce structured and extra income in the same way when the slab allows, with one difference: a deduction without an increment contributes its current amount, not its default amount, even in full-cycle mode, so an amount already reduced for payment days is what gets projected ([H-PAY-SLIP-316](/kb/rules/h-pay-slip-3/#h-pay-slip-316)).

### PAY-R-307 Exemptions and other income

1. If the slab allows exemptions, read one submitted record of this employee and period: the proof submission when the slip's "tax on unsubmitted proofs" switch is on, else the declaration. There is no fall back between them ([H-PAY-SLIP-320](/kb/rules/h-pay-slip-3/#h-pay-slip-320)).
2. Add the slab standard exemption, whether or not exemptions are allowed ([H-PAY-SLIP-320](/kb/rules/h-pay-slip-3/#h-pay-slip-320)).
3. The switch is forced on when the period ends on or before the slip end date ([H-PAY-SLIP-319](/kb/rules/h-pay-slip-3/#h-pay-slip-319), [H-PAY-SLIP-320](/kb/rules/h-pay-slip-3/#h-pay-slip-320)).
4. Other income = sum of submitted other-income records for the employee, period and company ([H-PAY-SLIP-321](/kb/rules/h-pay-slip-3/#h-pay-slip-321)).

annual taxable = prior taxable + current + future structured + extra + other income minus total exemptions. The structured base removes additions marked for immediate tax ([H-PAY-SLIP-322](/kb/rules/h-pay-slip-3/#h-pay-slip-322)).

### PAY-R-308 Annual tax on an amount

The system must compute annual tax in this order.

1. If income is at or below the relief limit, tax and charges are 0 ([H-PAY-RUN-TAX-064](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-064)).
2. Order bands by lower limit, skipping those whose condition is false. When a band starts exactly one above the previous accepted upper limit, start it at that upper limit. An empty or zero upper limit means up to income ([H-PAY-RUN-TAX-065](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-065), [H-PAY-RUN-TAX-066](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-066), [H-PAY-SLIP-324](/kb/rules/h-pay-slip-3/#h-pay-slip-324)).
3. Band tax = (min(income, upper) minus start) times percent / 100, only when income exceeds the start; no rounding ([H-PAY-RUN-TAX-066](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-066)).
4. [India] Marginal relief: if a marginal limit is set and relief limit is below income which is below the marginal limit, tax = min(tax, income minus relief limit) ([H-PAY-RUN-TAX-069](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-069), [H-PAY-SLIP-326](/kb/rules/h-pay-slip-3/#h-pay-slip-326)).
5. Apply other charges in stored order: skip when a non-zero minimum exceeds income or a non-zero maximum is below it (bounds inclusive); charge = running tax times percent / 100, added to tax (compounding) ([H-PAY-RUN-TAX-070](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-070), [H-PAY-SLIP-327](/kb/rules/h-pay-slip-3/#h-pay-slip-327)).

- Surcharge is a regional hook with no default (adds zero) ([H-PAY-RUN-TAX-068](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-068)).
- Refusals: a band condition with an unknown name, bad syntax or other error ([H-PAY-RUN-TAX-067](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-067), [H-PAY-SLIP-325](/kb/rules/h-pay-slip-3/#h-pay-slip-325)).
- Caveat: a non-zero upper limit below the start gives a negative band; see part 5 ([H-PAY-RUN-TAX-066](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-066)).

### PAY-R-309 Slab validation on the slip

The system must require the assignment's slab to be enabled and effective on or before the period start ([H-PAY-SLIP-310](/kb/rules/h-pay-slip-3/#h-pay-slip-310)).

- Refusals: no slab (fix the assignment), disabled slab, slab effective too late ([H-PAY-SLIP-307](/kb/rules/h-pay-slip-3/#h-pay-slip-307), [H-PAY-SLIP-310](/kb/rules/h-pay-slip-3/#h-pay-slip-310)).
- No period for the dates: warn and skip the tax; a manual overwrite instead fails ([H-PAY-SLIP-307](/kb/rules/h-pay-slip-3/#h-pay-slip-307), [H-PAY-SLIP-309](/kb/rules/h-pay-slip-3/#h-pay-slip-309)).
- Company, currency and submitted state of the slab are not checked ([H-PAY-SLIP-310](/kb/rules/h-pay-slip-3/#h-pay-slip-310)), see part 5.

### PAY-R-310 Tax on the slip

The system must spread the outstanding annual tax over the remaining periods ([H-PAY-SLIP-328](/kb/rules/h-pay-slip-3/#h-pay-slip-328), [H-PAY-SLIP-329](/kb/rules/h-pay-slip-3/#h-pay-slip-329)).

1. share = payment days / whole working days when the tax component depends on payment days (first unlinked row, else component) and whole working days are not zero, else 1.
2. structured share = (annual structured tax minus tax already paid) / (remaining periods minus 1 plus share), when the divisor is above 0, else 0. It can be negative ([H-PAY-SLIP-328](/kb/rules/h-pay-slip-3/#h-pay-slip-328)).
3. Immediate tax = tax on total income minus annual structured tax, only if immediate additions are non-zero ([H-PAY-SLIP-329](/kb/rules/h-pay-slip-3/#h-pay-slip-329)).
4. current tax = max(0, structured share plus immediate tax). This value goes on the deduction row, even when zero, and the row is then adjusted for payment days like other components; no rounding is applied before the row precision ([H-PAY-SLIP-329](/kb/rules/h-pay-slip-3/#h-pay-slip-329), [H-PAY-SLIP-389](/kb/rules/h-pay-slip-4/#h-pay-slip-389)).
5. Each component is stored with prior paid, annual and structured tax, immediate tax and current amounts ([H-PAY-SLIP-329](/kb/rules/h-pay-slip-3/#h-pay-slip-329)).

### PAY-R-311 Manual tax override

The first variable deduction row linked to an additional pay record decides ([H-PAY-SLIP-308](/kb/rules/h-pay-slip-3/#h-pay-slip-308)). If that record overwrites the structure amount, only that component is computed, its amount is used as the structured share, immediate tax is not added, the share is 1, and other tax components are not processed. Otherwise that row is removed and the normal calculation runs ([H-PAY-SLIP-308](/kb/rules/h-pay-slip-3/#h-pay-slip-308), [H-PAY-SLIP-323](/kb/rules/h-pay-slip-3/#h-pay-slip-323), [H-PAY-SLIP-328](/kb/rules/h-pay-slip-3/#h-pay-slip-328)).

### PAY-R-312 Tax breakdown shown on the slip

When a payroll period exists the slip must show ([H-PAY-SLIP-330](/kb/rules/h-pay-slip-3/#h-pay-slip-330), [H-PAY-SLIP-335](/kb/rules/h-pay-slip-3/#h-pay-slip-335), [H-PAY-SLIP-336](/kb/rules/h-pay-slip-3/#h-pay-slip-336)):

| Figure | Definition |
|---|---|
| Non-taxable earnings | Prior non-taxable slip amounts and increments, plus current, plus projected future ([H-PAY-SLIP-331](/kb/rules/h-pay-slip-3/#h-pay-slip-331), [H-PAY-SLIP-332](/kb/rules/h-pay-slip-3/#h-pay-slip-332)) |
| Cost to company | Past, current and future structured earnings before exemptions, current extra, unclaimed benefits and non-taxable earnings; 0 when tax was not computed ([H-PAY-SLIP-330](/kb/rules/h-pay-slip-3/#h-pay-slip-330)) |
| Total earnings | Cost to company plus other income ([H-PAY-SLIP-330](/kb/rules/h-pay-slip-3/#h-pay-slip-330)) |
| Pre-tax deductions | History, current and projected exempt deductions, only if the slab allows ([H-PAY-SLIP-333](/kb/rules/h-pay-slip-3/#h-pay-slip-333)) |
| Declaration | Total exemptions less the displayed standard exemption ([H-PAY-SLIP-335](/kb/rules/h-pay-slip-3/#h-pay-slip-335)) |
| Annual taxable | Total earnings less non-taxable, pre-tax deductions, declaration and standard; no floor ([H-PAY-SLIP-335](/kb/rules/h-pay-slip-3/#h-pay-slip-335)) |
| Tax to date, future tax, total | Sum over components of prior and current payment-day tax; future = annual structured tax plus full tax on extra minus to date; total = to date plus future ([H-PAY-SLIP-336](/kb/rules/h-pay-slip-3/#h-pay-slip-336)) |

- Formula projections of exempt deductions move dates by month (monthly), 6 days (weekly) or 13 days (fortnightly) per step, and other non-daily frequencies (bimonthly) are not shifted; a daily slip that needs one fails ([H-PAY-SLIP-334](/kb/rules/h-pay-slip-3/#h-pay-slip-334)).

### Declarations, proofs and other income

### PAY-R-320 Exemption categories and subcategories

The system must keep exemption categories with an optional maximum and active flag (default on), and subcategories under one category, with maximum (taken from the category when empty), active flag and description ([H-PAY-RUN-TAX-321](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-321), [H-PAY-RUN-TAX-323](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-323), [H-PAY-RUN-TAX-324](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-324), [H-PAY-RUN-TAX-366](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-366), [H-PAY-RUN-TAX-367](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-367), [H-PAY-RUN-TAX-368](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-368), [H-PAY-RUN-TAX-369](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-369)).

- Refusal: a subcategory maximum above the category maximum; a blank category maximum counts as 0, so any positive sub-maximum is refused ([H-PAY-RUN-TAX-045](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-045)).

### PAY-R-321 Declaration

The system must let an employee declare planned exemptions for a period ([H-PAY-RUN-TAX-326](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-326), [H-PAY-RUN-TAX-328](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-328), [H-PAY-RUN-TAX-331](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-331), [H-PAY-RUN-TAX-334](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-334)).

- Lines: subcategory (required), category and maximum fetched, amount not negative ([H-PAY-RUN-TAX-339](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-339), [H-PAY-RUN-TAX-340](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-340), [H-PAY-RUN-TAX-341](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-341), [H-PAY-RUN-TAX-342](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-342)).
- Roles: System Manager, HR Manager, HR User and Employee all create and submit ([H-PAY-RUN-TAX-327](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-327)).
- Refusals, in order: inactive employee ([H-PAY-RUN-TAX-008](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-008)); a repeated subcategory ([H-PAY-RUN-TAX-046](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-046)); another draft or submitted declaration for the employee and period ([H-PAY-RUN-TAX-047](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-047)).
- declared = sum of amounts ([H-PAY-RUN-TAX-048](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-048)). exemption = capped total (PAY-R-323) plus housing relief (PAY-R-330).

### PAY-R-322 Proof submission

The system must let proofs be submitted for a period ([H-PAY-RUN-TAX-343](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-343), [H-PAY-RUN-TAX-348](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-348), [H-PAY-RUN-TAX-349](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-349)).

- Lines: subcategory, category, maximum, type of proof (required), amount, attachment; optional header attachment and rent paid ([H-PAY-RUN-TAX-354](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-354), [H-PAY-RUN-TAX-358](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-358), [H-PAY-RUN-TAX-361](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-361), [H-PAY-RUN-TAX-362](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-362), [H-PAY-RUN-TAX-363](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-363)).
- Roles as the declaration ([H-PAY-RUN-TAX-344](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-344)).
- A draft proof can import lines from a submitted declaration of the company (empty table only); the server mapping does not check the declaration state and does not copy the rent fields ([H-PAY-RUN-TAX-059](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-059), [H-PAY-RUN-TAX-061](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-061)). The import needs create on proofs and read on the declaration ([H-PAY-RUN-TAX-059](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-059)).
- actual amount = rent paid plus sum of line amounts ([H-PAY-RUN-TAX-048](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-048)).
- Refusals as the declaration, with proof totals computed before the duplicate check ([H-PAY-RUN-TAX-046](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-046), [H-PAY-RUN-TAX-047](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-047)).

### PAY-R-323 Capping the exemptions

For both documents ([H-PAY-RUN-TAX-049](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-049)): refresh each line's category and maximum from its subcategory; add lines in order into a running total per category; cap each line at its non-zero line maximum and the running total at the non-zero category maximum after every addition; sum category totals and round at the field precision. Line amounts are not changed. A zero maximum does not cap; a negative line can lower an already capped total.

### PAY-R-324 Other income

The system must record submitted other income: employee, period, company, source (optional), amount (not negative, company currency) ([H-PAY-RUN-TAX-314](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-314), [H-PAY-RUN-TAX-315](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-315), [H-PAY-RUN-TAX-316](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-316), [H-PAY-RUN-TAX-317](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-317), [H-PAY-RUN-TAX-318](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-318)). HR Manager, HR User and Employee may submit ([H-PAY-RUN-TAX-313](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-313)). Design decision: because an employee could raise taxable income or submit the record unreviewed, the new system should offer an HR approval step; the source gives submit to the employee ([H-PAY-RUN-TAX-313](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-313)).

### Housing rent relief [India]

### PAY-R-330 Annual relief for a declaration [India]

For a declaration with monthly rent ([H-REST-012](/kb/rules/h-rest-1/#h-rest-012), [H-REST-013](/kb/rules/h-rest-1/#h-rest-013), [H-REST-014](/kb/rules/h-rest-1/#h-rest-014), [H-REST-018](/kb/rules/h-rest-1/#h-rest-018)):

1. Require the company's basic and house rent components, else refuse with the fields to configure ([H-REST-012](/kb/rules/h-rest-1/#h-rest-012)).
2. Take submitted assignments starting within the period in order; if none starts at the opening, add the latest earlier one; clamp earlier starts to the opening. No assignment: a draft gets zero, submission refuses ([H-REST-013](/kb/rules/h-rest-1/#h-rest-013)).
3. For each assignment whose structure has a house rent earning, preview a full-cycle slip at its start and multiply the basic and house rent amounts by the periods until the day before the next start (or period end): daily = days, weekly = whole weeks, fortnightly = whole fortnights, monthly = calendar months counted inclusively, twice-monthly = half the months ([H-REST-014](/kb/rules/h-rest-1/#h-rest-014), [H-REST-015](/kb/rules/h-rest-1/#h-rest-015), [H-REST-016](/kb/rules/h-rest-1/#h-rest-016)). A relieving date is not considered ([H-PAY-RUN-TAX-053](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-053)).
4. annual relief = max(0, least of annual house rent allowance, monthly rent times 12 minus 10% of annual basic, and 50% (metro) or 40% of annual basic); monthly relief = annual / 12 ([H-REST-017](/kb/rules/h-rest-1/#h-rest-017), [H-REST-018](/kb/rules/h-rest-1/#h-rest-018), [H-PAY-RUN-TAX-055](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-055)). Nothing is computed when allowance or rent is zero.
5. Add the annual relief to the total exemption and store allowance, annual and monthly relief, each rounded at its own field precision ([H-REST-024](/kb/rules/h-rest-1/#h-rest-024), [H-REST-025](/kb/rules/h-rest-1/#h-rest-025)).

- Fields: monthly rent, metro flag (declaration and proof); company basic, house rent and arrears components ([H-REST-007](/kb/rules/h-rest-1/#h-rest-007), [H-REST-008](/kb/rules/h-rest-1/#h-rest-008)). Lookup limited to earnings ([H-REST-128](/kb/rules/h-rest-2/#h-rest-128)). Arrears component is defined but none of these rules use it.
- A rounding method not recognised stops the operation ([H-REST-025](/kb/rules/h-rest-1/#h-rest-025)).
- An empty or unrecognised payroll frequency stops the rent calculation ([H-REST-016](/kb/rules/h-rest-1/#h-rest-016)); the preview is refused when the caller lacks Employee read permission ([H-REST-015](/kb/rules/h-rest-1/#h-rest-015)).

### PAY-R-331 Relief on a proof [India]

With rent paid ([H-REST-019](/kb/rules/h-rest-1/#h-rest-019), [H-REST-020](/kb/rules/h-rest-1/#h-rest-020), [H-REST-021](/kb/rules/h-rest-1/#h-rest-021), [H-REST-022](/kb/rules/h-rest-1/#h-rest-022)):

1. Require both rental dates; end minus start must be at least 14 days (15 inclusive days) ([H-REST-019](/kb/rules/h-rest-1/#h-rest-019), [H-REST-020](/kb/rules/h-rest-1/#h-rest-020)).
2. Refuse if another submitted proof of the employee and period has a start or end inside this range (inclusive). A stored range enclosing this one is not caught ([H-REST-021](/kb/rules/h-rest-1/#h-rest-021)); the one-per-period rule of PAY-R-322 usually refuses anyway ([H-REST-194](/kb/rules/h-rest-2/#h-rest-194)).
3. factor = inclusive days / 30 times 2, rounded to the nearest whole (ties to even), divided by 2. monthly rent = rent paid / factor ([H-REST-022](/kb/rules/h-rest-1/#h-rest-022)).
4. Compute annual relief as in PAY-R-330 with that rent; eligible = monthly relief times factor ([H-REST-022](/kb/rules/h-rest-1/#h-rest-022)).
5. Add eligible to the exemption amount and store monthly rent, monthly relief and eligible total ([H-REST-024](/kb/rules/h-rest-1/#h-rest-024)).

- Order in the document: status and duplicate-subcategory checks, ordinary totals, then relief; for a proof the duplicate-document check runs after relief ([H-REST-193](/kb/rules/h-rest-2/#h-rest-193), [H-REST-194](/kb/rules/h-rest-2/#h-rest-194), [H-REST-195](/kb/rules/h-rest-2/#h-rest-195), [H-REST-024](/kb/rules/h-rest-1/#h-rest-024)).

### Flexible benefits

### PAY-R-340 Benefit application

The system must let an employee allocate the yearly flexible benefit maximum across components ([H-PAY-RUN-TAX-247](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-247), [H-PAY-RUN-TAX-257](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-257)).

- Data: employee, date (default today), payroll period, company, currency, maximum, rows of component, component maximum and amount ([H-PAY-RUN-TAX-249](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-249), [H-PAY-RUN-TAX-253](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-253), [H-PAY-RUN-TAX-254](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-254), [H-PAY-RUN-TAX-251](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-251), [H-PAY-RUN-TAX-264](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-264), [H-PAY-RUN-TAX-262](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-262), [H-PAY-RUN-TAX-263](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-263)).
- The row list is built from the latest submitted assignment on the date (no company filter) ([H-PAY-RUN-TAX-011](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-011), [H-PAY-RUN-TAX-012](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-012), [H-PAY-RUN-TAX-015](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-015)).
- Order: inactive check, duplicate (one submitted per employee and period; drafts do not block), rows required, maxima refreshed, amounts ([H-PAY-RUN-TAX-009](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-009), [H-PAY-RUN-TAX-010](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-010)).
- Each amount above 0 and at most the component maximum; the rounded (2 places) sum of amounts must not exceed the maximum ([H-PAY-RUN-TAX-013](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-013), [H-PAY-RUN-TAX-014](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-014)).
- Refusals: no rows; duplicate; no assignment on the date; component not in the assignment; amount missing, non-positive or above maximum; sum above maximum ([H-PAY-RUN-TAX-009](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-009), [H-PAY-RUN-TAX-010](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-010), [H-PAY-RUN-TAX-011](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-011), [H-PAY-RUN-TAX-012](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-012), [H-PAY-RUN-TAX-013](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-013), [H-PAY-RUN-TAX-014](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-014)).
- Roles: HR roles submit; Employee creates but cannot submit ([H-PAY-RUN-TAX-248](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-248)). The shown remaining benefit = maximum minus sum of positive amounts, not clamped ([H-PAY-RUN-TAX-017](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-017)).
- Setting: mandatory benefit application (default off) stops fall back to the assignment amounts ([H-PAY-RUN-TAX-019](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-019), [H-PAY-RUN-TAX-487](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-487)).

### PAY-R-341 Benefit claim

The system must let an employee claim a benefit and pay it through payroll ([H-PAY-RUN-TAX-265](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-265), [H-PAY-RUN-TAX-270](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-270), [H-PAY-RUN-TAX-272](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-272)).

- Data: employee, component, payroll date (default today), claimed amount, eligible amount, yearly benefit, attachments ([H-PAY-RUN-TAX-267](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-267), [H-PAY-RUN-TAX-270](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-270), [H-PAY-RUN-TAX-271](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-271), [H-PAY-RUN-TAX-272](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-272), [H-PAY-RUN-TAX-274](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-274), [H-PAY-RUN-TAX-277](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-277), [H-PAY-RUN-TAX-278](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-278)).
- Source of the yearly amount: the submitted application for the period, else the assignment (only when applications are optional) ([H-PAY-RUN-TAX-019](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-019)). No period or component gives 0 and therefore every claim is refused ([H-PAY-RUN-TAX-018](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-018), [H-PAY-RUN-TAX-023](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-023)).
- Eligible amount: accrued-on-claim components: round(accrued plus current cycle preview minus paid); refuse if paid exceeds accrued plus preview. Current cycle preview is taken only for that method ([H-PAY-RUN-TAX-020](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-020), [H-PAY-RUN-TAX-031](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-031), [H-PAY-RUN-TAX-032](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-032)). Full-claim components: yearly amount minus paid, no floor ([H-PAY-RUN-TAX-033](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-033)). Any other payout method gives 0, so the claim is refused ([H-PAY-RUN-TAX-033](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-033), [H-PAY-RUN-TAX-023](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-023)).
- Refusals: payroll date before today (also at submission); claim not above 0 or above eligible; another submitted claim for the component in the same calendar month ([H-PAY-RUN-TAX-022](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-022), [H-PAY-RUN-TAX-023](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-023), [H-PAY-RUN-TAX-024](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-024)); no assignment on the date when a payroll period covers it ([H-PAY-RUN-TAX-018](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-018)); for the accrue-on-claim preview, no read access to the employee ([H-PAY-RUN-TAX-020](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-020)).
- Effect: submits an additive additional pay record on the payroll date; its refusal fails the claim ([H-PAY-RUN-TAX-025](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-025)).
- Roles: HR submits; Employee creates ([H-PAY-RUN-TAX-266](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-266)).

### PAY-R-342 Benefit ledger

The system must keep one ledger of accruals and payouts per employee, component and period ([H-PAY-RUN-TAX-282](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-282), [H-PAY-RUN-TAX-287](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-287)).

- Data: type (Accrual or Payout), posting date (default today), component, amount and yearly amount (not negative), flexible flag, reference, slip ([H-PAY-RUN-TAX-288](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-288), [H-PAY-RUN-TAX-289](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-289), [H-PAY-RUN-TAX-292](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-292), [H-PAY-RUN-TAX-294](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-294), [H-PAY-RUN-TAX-295](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-295), [H-PAY-RUN-TAX-297](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-297)).
- Only earning components ([H-PAY-RUN-TAX-027](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-027)). Accrual raises the balance, payout lowers it ([H-PAY-RUN-TAX-032](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-032)); flexible rows reference the application or assignment ([H-PAY-RUN-TAX-028](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-028), [H-PAY-RUN-TAX-029](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-029)).
- Cancelling or deleting a slip deletes its rows; cancelling an arrear or correction deletes rows by reference ([H-PAY-RUN-TAX-030](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-030)).
- Users read it; no role is granted create ([H-PAY-RUN-TAX-283](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-283)). Design decision: the system writes ledger rows itself as part of the submitting document ([H-PAY-RUN-TAX-028](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-028)).

### Incentive and retention bonus

### PAY-R-343 Incentive

Data: employee, amount, component, pay date, currency, company ([H-PAY-RUN-TAX-303](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-303), [H-PAY-RUN-TAX-304](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-304), [H-PAY-RUN-TAX-305](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-305), [H-PAY-RUN-TAX-309](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-309), [H-PAY-RUN-TAX-311](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-311)). Refusals: inactive employee; no structure assignment of any kind ([H-PAY-RUN-TAX-008](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-008), [H-PAY-RUN-TAX-035](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-035)). Submission creates and submits an additive additional pay record using the employee's company ([H-PAY-RUN-TAX-036](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-036)). Cancelling the incentive does not cancel that record ([H-PAY-RUN-TAX-036](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-036)). HR Manager submits; HR User creates ([H-PAY-RUN-TAX-302](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-302)).

### PAY-R-344 Retention bonus

- Data: employee, company, payment date, amount, component, currency ([H-PAY-RUN-TAX-490](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-490), [H-PAY-RUN-TAX-491](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-491), [H-PAY-RUN-TAX-492](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-492), [H-PAY-RUN-TAX-493](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-493), [H-PAY-RUN-TAX-498](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-498), [H-PAY-RUN-TAX-499](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-499)).
- Refusals: inactive employee ([H-PAY-RUN-TAX-039](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-039), [H-PAY-RUN-TAX-008](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-008)); payment date before today, on every validation including submission ([H-PAY-RUN-TAX-039](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-039)).
- Submit: if a matching enabled submitted supplement exists (employee, component, date, company, this bonus) add the amount to it, else create and submit one ([H-PAY-RUN-TAX-040](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-040), [H-PAY-RUN-TAX-041](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-041)).
- Cancel: subtract the amount; cancel the supplement only at exactly zero, else write the remainder, which may be negative ([H-PAY-RUN-TAX-042](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-042)).
- Reminder: email HR Manager 14 days before payment ([H-PAY-RUN-TAX-044](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-044)). HR roles submit; Employee reads ([H-PAY-RUN-TAX-489](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-489)).

### Gratuity

### PAY-R-350 Gratuity rules

A rule has a calculation basis (current band, or sum of all previous bands), applicable earning components (required), bands (from year, to year where 0 means open, fraction), service rounding (round off default, take exact completed years, manual), working days per year (default 365) and minimum years ([H-PAY-RUN-TAX-396](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-396), [H-PAY-RUN-TAX-397](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-397), [H-PAY-RUN-TAX-398](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-398), [H-PAY-RUN-TAX-399](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-399), [H-PAY-RUN-TAX-400](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-400), [H-PAY-RUN-TAX-401](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-401), [H-PAY-RUN-TAX-403](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-403), [H-PAY-RUN-TAX-404](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-404), [H-PAY-RUN-TAX-405](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-405)). HR Manager and HR User maintain ([H-PAY-RUN-TAX-394](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-394)).

- Refusals: a non-zero upper bound below the lower; a 0 to 0 band mixed with others. Overlaps and gaps are not checked ([H-PAY-RUN-TAX-081](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-081), [H-PAY-RUN-TAX-082](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-082)).
- Disabled flag ([H-PAY-RUN-TAX-395](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-395)).

### PAY-R-351 Gratuity amount

Data: employee, posting date, rule, experience (manual), amount (read only), pay through payroll (default on), payroll date and component when on; expense, payable account and payment mode when off ([H-PAY-RUN-TAX-374](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-374), [H-PAY-RUN-TAX-376](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-376), [H-PAY-RUN-TAX-378](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-378), [H-PAY-RUN-TAX-386](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-386), [H-PAY-RUN-TAX-388](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-388), [H-PAY-RUN-TAX-389](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-389), [H-PAY-RUN-TAX-390](/kb/rules/h-pay-run-tax-4/#h-pay-run-tax-390)). HR Manager and HR User create; no submit or cancel right is granted ([H-PAY-RUN-TAX-371](/kb/rules/h-pay-run-tax-3/#h-pay-run-tax-371)).

1. Unless manual: relieving date required; days = relieving minus joining (no extra day) minus qualifying attendance rows (leave basis: leave of unpaid types; attendance basis: absent), each one day ([H-PAY-RUN-TAX-085](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-085), [H-PAY-RUN-TAX-086](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-086)).
2. years = days / (days per year or 1); round to nearest with ties to even for round off, else keep the fraction at field precision; must be at least the minimum (equal passes) ([H-PAY-RUN-TAX-087](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-087)).
3. basis = sum of default amounts of the applicable earnings on the latest submitted slip by start date (any company); zero-valued matches count ([H-PAY-RUN-TAX-088](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-088), [H-PAY-RUN-TAX-089](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-089), [H-PAY-RUN-TAX-090](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-090)).
4. Current band: first band containing years (inclusive, open end) with a non-zero fraction: basis times years times fraction ([H-PAY-RUN-TAX-091](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-091)). Sum of previous bands: each fully passed band charges its width, the containing band charges the remaining years; years in a gap are charged at the later band ([H-PAY-RUN-TAX-092](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-092)).
5. Round once at amount precision; refuse if no band matched ([H-PAY-RUN-TAX-093](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-093)).

- Manual mode skips relieving date and minimum checks ([H-PAY-RUN-TAX-085](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-085)). Every validation overwrites the amount ([H-PAY-RUN-TAX-085](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-085)).
- Refusals: no relieving date; below minimum service; no applicable component; no submitted slip; no matching earning; no band ([H-PAY-RUN-TAX-085](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-085), [H-PAY-RUN-TAX-087](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-087), [H-PAY-RUN-TAX-088](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-088), [H-PAY-RUN-TAX-089](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-089), [H-PAY-RUN-TAX-090](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-090), [H-PAY-RUN-TAX-093](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-093)).

### PAY-R-352 Paying gratuity

- Through payroll: submission creates an additive additional pay record; slip submit marks the gratuity Paid and cancel Unpaid; nothing is posted at gratuity submission ([H-PAY-RUN-TAX-095](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-095), [H-PAY-RUN-TAX-096](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-096)).
- Direct: post debit expense, credit payable with the employee as party, same number in both currency fields; a zero amount refuses ([H-PAY-RUN-TAX-097](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-097)). Payments update the paid amount; above the gratuity refuses; Paid when submitted and paid equals amount at precision, else Unpaid ([H-PAY-RUN-TAX-094](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-094), [H-PAY-RUN-TAX-098](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-098)).
- Discard sets Cancelled ([H-PAY-RUN-TAX-099](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-099)).
- Cancel posts reversal rows even for the payroll route, see part 5 ([H-PAY-RUN-TAX-617](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-617)).
- [India] The setup rule "Indian Standard Gratuity Rule": current band, minimum 5 years, one open band, fraction 15/26, no earning component (calculation refuses until one is added), round off service ([H-PAY-RUN-TAX-542](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-542), [H-REST-010](/kb/rules/h-rest-1/#h-rest-010)). UAE contract rules are also seeded ([H-REST-011](/kb/rules/h-rest-1/#h-rest-011)).

### Loans through payroll

### PAY-R-355 Salary loan checks

With the lending module: salary repayment by an employee applicant needs an applicant and company, read access on the employee and an assignment currency equal to the company default currency; only term loans can be repaid from salary ([H-REST-198](/kb/rules/h-rest-2/#h-rest-198), [H-REST-199](/kb/rules/h-rest-2/#h-rest-199)). Loan rows on slips are in part 2 (PAY-R-146); the lending fields are added to slips and loans at installation ([H-REST-097](/kb/rules/h-rest-1/#h-rest-097), [H-REST-098](/kb/rules/h-rest-1/#h-rest-098), [H-REST-099](/kb/rules/h-rest-1/#h-rest-099)).

### Reports

### PAY-R-360 Access and row filtering

Reports must apply the registered roles (roles in the table) and the user's record restrictions on linked records after the query; internal totals can still include hidden rows ([H-PAY-RUN-TAX-636](/kb/rules/h-pay-run-tax-6/#h-pay-run-tax-636)). Design decision: totals must be computed over the visible rows only, so that they reconcile ([H-PAY-RUN-TAX-636](/kb/rules/h-pay-run-tax-6/#h-pay-run-tax-636)).

| Report | Roles |
|---|---|
| Accrued earnings | System Manager, HR Manager, HR User ([H-PAY-RUN-TAX-505](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-505)) |
| Bank remittance | HR Manager ([H-PAY-RUN-TAX-506](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-506)) |
| CTC break-up | HR Manager, System Manager, HR User, Employee ([H-PAY-RUN-TAX-507](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-507)) |
| Income tax computation | Employee, HR User, HR Manager, Employee Self Service ([H-PAY-RUN-TAX-508](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-508)) |
| Income tax deductions | HR User, HR Manager, Employee, Employee Self Service ([H-PAY-RUN-TAX-509](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-509)) |
| Payment mode summary | HR User, HR Manager, Employee ([H-PAY-RUN-TAX-510](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-510)) |
| Bank transfer (ECS) | HR Manager, HR User ([H-PAY-RUN-TAX-511](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-511)) |
| Salary register | HR User, HR Manager, with total row ([H-PAY-RUN-TAX-512](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-512)) |

Design decision: an employee must see only their own rows in these reports; several grant the Employee role without stating a row condition ([H-PAY-RUN-TAX-509](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-509), [H-PAY-RUN-TAX-510](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-510)).

### PAY-R-361 Salary register

Filters: from date and to date (defaults a month ago and today), company, currency, status (default Submitted), employee, department, designation, branch, employer contributions toggle. Slips must lie wholly inside the dates; a currency filter only restricts when it differs from the company currency ([H-PAY-RUN-TAX-221](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-221), [H-PAY-RUN-TAX-639](/kb/rules/h-pay-run-tax-6/#h-pay-run-tax-639)). Columns: employee details, days, earnings, gross, deductions, loan repayment (lending only), total deduction, net, then employer contributions ([H-PAY-RUN-TAX-224](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-224)). Component columns only for non-zero amounts, an earning winning over a deduction of the same name ([H-PAY-RUN-TAX-222](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-222), [H-PAY-RUN-TAX-223](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-223)). total deduction = slip deductions plus loan repayment, converted by the slip rate only when the chosen currency equals the company currency ([H-PAY-RUN-TAX-227](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-227), [H-PAY-RUN-TAX-642](/kb/rules/h-pay-run-tax-6/#h-pay-run-tax-642)). No matching slip returns nothing ([H-PAY-RUN-TAX-577](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-577)).

### PAY-R-362 Tax computation report

For employees employed in the period who have a submitted assignment with a structure and an enabled tax slab, whatever its date ([H-PAY-RUN-TAX-196](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-196), [H-PAY-RUN-TAX-197](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-197)), project the rest of the year by previewing slips from the day after the last submitted slip (else period start) until period end or relieving date; previews are not prorated ([H-PAY-RUN-TAX-198](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-198), [H-PAY-RUN-TAX-199](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-199), [H-PAY-RUN-TAX-632](/kb/rules/h-pay-run-tax-6/#h-pay-run-tax-632), [H-PAY-RUN-TAX-633](/kb/rules/h-pay-run-tax-6/#h-pay-run-tax-633)). gross = opening taxable plus actual and previewed base gross ([H-PAY-RUN-TAX-200](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-200)). Add other income, component relief, category relief (proofs first, declarations only if requested and no proofs), housing and standard relief ([H-PAY-RUN-TAX-201](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-201), [H-PAY-RUN-TAX-202](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-202), [H-PAY-RUN-TAX-204](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-204), [H-PAY-RUN-TAX-205](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-205), [H-PAY-RUN-TAX-206](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-206)). payable = max(0, applicable tax minus tax deducted) ([H-PAY-RUN-TAX-211](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-211)). Rounding follows the variable component switch ([H-PAY-RUN-TAX-566](/kb/rules/h-pay-run-tax-5/#h-pay-run-tax-566)). Refusal: no matching employee ([H-PAY-RUN-TAX-196](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-196)). Known inaccuracies are in part 5.

### PAY-R-363 Cost to company break-up

Requires employee and assignment, read access to both, and HR or System Manager role for another employee; refuses a zero cost ([H-PAY-RUN-TAX-183](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-183), [H-PAY-RUN-TAX-184](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-184), [H-PAY-RUN-TAX-185](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-185)). Annualise a preview by 12 monthly, 24 fortnightly, 6 twice-monthly, 52 weekly, 365 daily; annual to 2 places; share = annual times 100 / cost, to 2 places ([H-PAY-RUN-TAX-186](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-186), [H-PAY-RUN-TAX-189](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-189)). Show earnings, deductions, variable tax and employer contributions with totals, then net and gross ([H-PAY-RUN-TAX-190](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-190), [H-PAY-RUN-TAX-191](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-191), [H-PAY-RUN-TAX-192](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-192)).

### PAY-R-364 Other reports

- Accrued earnings: accrued minus paid per employee, component, period; a positive non-flexible balance offers an unsaved additional pay record ([H-PAY-RUN-TAX-174](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-174), [H-PAY-RUN-TAX-175](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-175), [H-PAY-RUN-TAX-176](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-176)).
- Bank remittance: runs with employees paid from a bank account, posting date strictly between the limits, slips Submitted or Paid with bank details; net pay unconverted; IFSC if present [India] ([H-PAY-RUN-TAX-178](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-178), [H-PAY-RUN-TAX-179](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-179), [H-PAY-RUN-TAX-180](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-180)).
- Income tax deductions: one row per deduction of a component flagged income tax, with tax identifier for India [India] ([H-PAY-RUN-TAX-213](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-213), [H-PAY-RUN-TAX-214](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-214), [H-REST-200](/kb/rules/h-rest-2/#h-rest-200)).
- Payment mode summary by branch: net by mode, total deductions = gross minus net ([H-PAY-RUN-TAX-215](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-215), [H-PAY-RUN-TAX-216](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-216), [H-PAY-RUN-TAX-217](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-217), [H-REST-202](/kb/rules/h-rest-2/#h-rest-202)).
- Bank transfer: bank name and account for bank payment, else the mode; IFSC and MICR for India [India] ([H-PAY-RUN-TAX-218](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-218), [H-PAY-RUN-TAX-219](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-219), [H-REST-201](/kb/rules/h-rest-2/#h-rest-201)).
- Monthly report filters: company, month and year (required), department and branch; these reports match month and year against the slip start date, although the year list is built from slip end dates ([H-REST-159](/kb/rules/h-rest-2/#h-rest-159), [H-PAY-RUN-TAX-213](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-213)).

## Calculations in full

### Annual tax

Illustrative slab (not any real year): relief limit 700,000; bands 0 to 400,000 at 0%, 400,001 to 800,000 at 5%, 800,001 to 1,200,000 at 10%, above at 15%; other charge 4%.

Annual taxable 1,000,000: band 2 starts at 400,000 (adjacent bound), 5% of 400,000 = 20,000; band 3: 10% of 200,000 = 20,000; tax 40,000. Charge 4% = 1,600; total 41,600 ([H-PAY-RUN-TAX-065](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-065), [H-PAY-RUN-TAX-066](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-066), [H-PAY-RUN-TAX-070](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-070)).

Marginal relief [India]: marginal limit 750,000, income 710,000: band tax 15,500; excess over relief limit 10,000 is smaller, so tax 10,000, plus 4% = 10,400 ([H-PAY-RUN-TAX-069](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-069), [H-PAY-RUN-TAX-070](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-070)).

### Spreading tax on a June slip

Period April to March, monthly pay. Remaining periods from 1 June to 31 March: 9 month difference plus 1 = 10 ([H-PAY-RUN-TAX-075](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-075)). Annual structured tax 41,600, tax paid 6,900. Payment days 23.5 of 25, share 0.94 (component depends on payment days). Divisor = 10 minus 1 plus 0.94 = 9.94. Current tax = 34,700 / 9.94 = 3,490.95 (before rounding 3,490.9457). The row is then prorated for payment days: 3,490.9457 times 0.94 = 3,281.49 ([H-PAY-SLIP-328](/kb/rules/h-pay-slip-3/#h-pay-slip-328), [H-PAY-SLIP-329](/kb/rules/h-pay-slip-3/#h-pay-slip-329), [H-PAY-SLIP-389](/kb/rules/h-pay-slip-4/#h-pay-slip-389)). With share 1 the divisor would be 10 and tax 3,470.00.

### Immediate tax

Total taxable 1,000,000 includes 100,000 marked for immediate tax. Structured base 900,000: 20,000 plus 10% of 100,000 = 30,000, plus 4% = 31,200. Tax on total 41,600. Immediate = 10,400. With the figures above: structured share = (31,200 minus 6,900) / 9.94 = 2,444.67; current = 2,444.67 plus 10,400 = 12,844.67; times 0.94 = 12,073.99 on the row ([H-PAY-SLIP-322](/kb/rules/h-pay-slip-3/#h-pay-slip-322), [H-PAY-SLIP-329](/kb/rules/h-pay-slip-3/#h-pay-slip-329)).

### Exemption capping

Category maximum 150,000; lines 100,000 (line maximum 150,000) and 80,000 (line maximum 50,000): first adds 100,000; second is capped at 50,000, running 150,000 = cap. Exemption 150,000 while declared is 180,000 ([H-PAY-RUN-TAX-048](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-048), [H-PAY-RUN-TAX-049](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-049)).

### Housing relief [India]

Annual basic 360,000, allowance 144,000, monthly rent 12,000, metro: terms 144,000; 144,000 minus 36,000 = 108,000; 180,000. Relief 108,000, monthly 9,000 ([H-REST-017](/kb/rules/h-rest-1/#h-rest-017), [H-REST-018](/kb/rules/h-rest-1/#h-rest-018)).

Proof: rent paid 150,000 from 1 April to 31 March (365 days): 365 / 30 times 2 = 24.33, rounds to 24, factor 12. Monthly rent 12,500; relief = min(144,000; 150,000 minus 36,000 = 114,000; 180,000) = 114,000; monthly 9,500; eligible 114,000 ([H-REST-022](/kb/rules/h-rest-1/#h-rest-022)).

### Benefit claim

Accrued on claim: accrued 15,000, current cycle 5,000, paid 4,000: eligible 16,000; a claim of 16,000 is accepted, 16,000.01 refused ([H-PAY-RUN-TAX-032](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-032), [H-PAY-RUN-TAX-023](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-023)). Full-claim component with yearly 60,000 and paid 4,000: eligible 56,000 ([H-PAY-RUN-TAX-033](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-033)).

### Gratuity

[India] rule, joining 1 January 2018, relieving 1 July 2025, no deducted days: days 2,738; 2,738 / 365 = 7.501, rounds to 8. Basis (basic default) 30,000: 30,000 times 8 times 15 / 26 = 138,461.54 ([H-PAY-RUN-TAX-086](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-086), [H-PAY-RUN-TAX-087](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-087), [H-PAY-RUN-TAX-091](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-091), [H-PAY-RUN-TAX-093](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-093)).

Sum of previous bands, bands (0 to 1, 0), (1 to 5, 21/30), (5 to open, 1), service 6.5 years kept exact, basis 10,000: band one 0; band two 4 times 10,000 times 0.7 = 28,000; open band 1.5 times 10,000 = 15,000; total 43,000 ([H-PAY-RUN-TAX-092](/kb/rules/h-pay-run-tax-1/#h-pay-run-tax-092), [H-REST-011](/kb/rules/h-rest-1/#h-rest-011)).

### Cost break-up

Monthly basic 30,000 and annual cost 720,000: annual 360,000, share 50.00 ([H-PAY-RUN-TAX-189](/kb/rules/h-pay-run-tax-2/#h-pay-run-tax-189)).
