# H-PAY-SLIP audit

26 December 2026 · HRMS `e1cfb4c16c6370ef857a32c7898effe4c5387c2d`

## Sample results

| Rule verdict | High | Medium | Low | None | Total |
| --- | ---: | ---: | ---: | ---: | ---: |
| faithful | 0 | 0 | 0 | 46 | 46 |
| incomplete | 11 | 8 | 1 | 0 | 20 |
| inaccurate | 1 | 2 | 0 | 0 | 3 |
| wrong-citation | 0 | 0 | 1 | 0 | 1 |
| Total | 12 | 10 | 2 | 46 | 70 |

The sample contained no dispositions. Agreement and disagreement counts are both zero.

The clearest payment risk is rule 288. Its named caller cannot trigger overwrite cleanup. Applying the rule there could leave duplicate component amounts in the actual overwrite path. Rules 372 and 373 also omit how employee amounts become payroll payable debits.

## Scope and method

This was a static review of all 129 cited ranges, their callers and relevant helpers, including the cited local Frappe and ERPNext files. No ERP code was imported or run. Each rule was assessed on its own, including its trigger, formulas, settings, errors and ledger effects. A separate rule can cover a missing detail. The severity reflects the consequence of following the sampled record alone. It does not establish that the ERP itself pays incorrectly.

For schema records, the review covers the named fields and their properties. Adjacent fields included by overlapping line ranges belong to their own records. Source line numbers in the findings refer to the named controller unless a different file is given. Short rule numbers refer to H-PAY-SLIP.

## Recurring issues

- **A helper can accept inputs its caller never passes.** Validation bypasses the empty-frequency date default in 227. The net-pay caller leaves day dependence off in 272. The structure-row caller in 288 never supplies the overwrite record.

- **Eligibility is often hidden behind a general phrase.** Rules 313 and 314 omit selection tests for historical amounts and opening balances. A submitted flexible-benefit detail is outside these history sums. An assignment beginning before the period contributes no opening even if its stored balance is positive.

- **Some gaps reflect how the rules were divided.** Rule 104 gives the precision fallback omitted by 102. Rule 247 gives the leave selection omitted by 248. Rule 275 covers the conversion order missing from 277. Rule 374 gives journal instructions missing from 373. Cross-references would help readers reconstruct the full calculation.

- **A citation can stop just before the evidence.** Rule 023 correctly identifies the child table. Its assertion about permissions needs the empty list on line 45.

## Function coverage

| Function | Rules compared | Behaviours | Missing |
| --- | --- | ---: | ---: |
| `SalarySlip.calculate_net_pay` | 272, 273 | 17 | 3 |
| `SalarySlip.calculate_lwp_or_ppl_based_on_leave_application` | 248 | 12 | 2 |
| `SalaryStructureAssignment.validate_employee_promotion` | 177, 178 | 12 | 0 |
| `get_benefits_details_parent` | 297 | 8 | 0 |
| `make_salary_slip_from_timesheet` | 260, 261 | 16 | 0 |
| `SalarySlip.get_current_period_employee_benefit_amounts` | 300 | 14 | 3 |
| Total | | 79 | 8 |

The function review counts distinct checks, calculations, defaults, calls and state changes in each body. It compares only the supplied rule IDs. A helper call counts at its call site. Its internals are evidence for the effect of that call. The JSONL lists covered steps in each function note and omissions in its missing-behaviour list.

### `SalarySlip.calculate_net_pay`

- 929–936 — Supply the employee, slip bounds, frequency, payroll period and both cached employment dates to the factor calculation. Rule 272 describes the helper’s fallback without specifying the values this caller passes.
- 929–937 — This call does not pass day dependence. Payroll Period 99–108 and 125–135 default it off, selecting month counts for Monthly even when earnings are prorated. Rule 272 gives the alternatives without selecting this mode.
- 954–961 — Employer contributions are displayed separately and do not enter gross, total deductions or net. Rule 273 orders their calculation without stating this exclusion. Lines 922 and 975–982 confirm the totals use earnings, deductions and loans.

### `SalarySlip.calculate_lwp_or_ppl_based_on_leave_application`

- 762–766 — Build one date map for this employee over the full slip before walking working dates. Rule 248 omits this selection. The helper at 2667–2705 uses approved, submitted, unlinked unpaid or partially paid leave overlapping the interval and retains the last result per date. Rule 247 is outside this comparison.
- 781, 784, 789 — Convert the paid fraction to float with zero on conversion failure and the half-day and partial-pay flags to integers before testing them. Rule 248 only covers the missing or zero fraction and already interpreted flags.

### `SalarySlip.get_current_period_employee_benefit_amounts`

- 1534, 1546–1547 — Load ledger balances for the requested benefits and look up Accrual and Payout separately by salary component. Rule 300 mentions totals without their grouping or source. The helper at 1561–1578 restricts them to this employee and period. Rule 299 is outside this comparison.
- 1557 — Overwrite each input benefit’s amount in place with the final rounded result. Rule 300 names only the flag as a stored field.
- 1559 — Return the same updated benefit collection to the caller for subsequent processing at 1474–1476.

## High-severity findings

### H-PAY-SLIP-102 — Rebuild component basis (incomplete)

Payroll Correction 115–119 selects the first truthy precision from slip gross pay, System Settings currency precision and 2. Merely saying to resolve precision omits the setting and the fact that a numeric zero triggers fallback. Lines 187–193 use that choice for each amount, also described in rule 104.

**Corrected rule**

Load the linked slip and take its gross-pay precision, falling back on a falsy value to System Settings currency precision and then 2. Only then check for a missing slip. Clear all three arrear tables. Key unlinked earnings and then deductions by component using default amount or zero. Overlay accrued benefits with actual amount or zero and an accrual marker. Each later occurrence replaces the previous basis and destination.

### H-PAY-SLIP-248 — Application-based loss (incomplete)

Salary Slip 761–766 sources the date map for this employee and the entire slip. The rule starts at the loop and omits which leave can reduce pay. Lines 2667–2705 limit it to overlapping submitted, approved, unlinked unpaid or partially paid applications. Rule 247 covers that helper separately. Lines 768–800 support the weighting. Lines 781–789 also coerce the fraction and flags before use.

**Corrected rule**

Start at zero. Map this employee’s approved, submitted unpaid or partially paid applications overlapping the slip, accepting only empty or null slip links. Later results replace earlier ones for a date. Walk supplied working dates until the first date after relief. Skip missing leave and full holidays excluded by the type. Convert the half-day and partial-pay flags to integers and the paid fraction to a float, defaulting failed conversions to zero. For a flagged half day on its designated date or a flagged single-day leave use one minus the half-day wage share, otherwise one. For partial pay multiply by one minus the numeric paid fraction, using one for a falsy fraction. Halve the result on excluded half holidays and sum.

### H-PAY-SLIP-253 — Automatic delivery (incomplete)

Salary Slip 202–210 correctly gates the email call, but the rule describes the subsequent calls as unconditional business effects and leaves ledger_effects empty. Lines 212–244 require an earning-linked eligible award and staged benefit components respectively. Employee Benefit Ledger 21–24 and 43–73 insert one record per staged item. Payroll Entry 358–361 and 1840–1842 handle batch email separately.

**Corrected rule**

The slip submission hook requests email only outside payroll-entry and patch runs when the integer email_salary_slip_to_employee setting is enabled. Independently of delivery, mark gratuity or leave encashment Paid only through submitted Additional Salary for the employee dated within the slip and linked from earnings. Insert an Employee Benefit Ledger record for each staged accrual or payout, retaining its amount and slip reference. With no staged components create none.

### H-PAY-SLIP-272 — Period factors (incomplete)

Payroll Period 99–137 and HR utils 1083–1094 support the math. Salary Slip 928–937 explicitly supplies both employment values and leaves payment-day dependence at its default of zero. The rule gives both algorithms without specifying this selection. Its range also defines the gross conversions at 921–925, covered by rule 273.

**Corrected rule**

With a payroll period, save only the remaining factor for the employee, slip dates and frequency. Pass joining and relieving dates and leave day dependence off, so Monthly uses month counts even for a partially paid slip. Fetch dates only if both are absent. Use original period bounds for the total and slip start through the earlier of relief and period end for the remainder. A later joining date updates only an unused local start. Multiply the year difference by 12, add the month difference and add one when the ending day is at least the starting day. Other frequencies or explicit day dependence use inclusive interval days divided by inclusive slip days. The local gross helper sums day-adjusted earnings and rounds gross times exchange rate to base gross precision.

### H-PAY-SLIP-277 — Numeric conversion (incomplete)

Frappe data.py 1148–1163 and 1242–1260 support the conversion, fallback and exception claims. The rule omits the actual order and precision of the three monetary writes in its Salary Slip 983–985 citation. Rounding before conversion can change base pay. Rule 275 covers those writes separately.

**Corrected rule**

Convert comma-stripped numeric text to float, yielding zero for null or ordinary conversion failure. Round only for supplied precision, with an explicit method, system method or legacy banker’s method in that order. The supported methods are legacy banker’s, banker’s and commercial rounding. Precision is converted to an integer and defaults to zero for direct rounding. Propagate unknown-method errors. Round net pay to whole units for the slip total. Independently convert unrounded net at the exchange rate and round to base net precision. Round that base net to whole units, then apply base net precision again to the base rounded total.

### H-PAY-SLIP-288 — Replacement cleanup (inaccurate)

The trigger names add_structure_component, whose call at Salary Slip 1372–1379 supplies no additional salary. The parameter defaults to absent at 1830, so that path cannot enter 1847–1858. The operative caller at 1653–1681 passes the Additional Salary record.

**Corrected rule**

When add_additional_salary_components passes an overwrite to update_component_row, retain the selected match, other components and rows linked to different Additional Salary documents. Remove the other rows for this component. Ordinary structure-row updates never invoke this cleanup.

### H-PAY-SLIP-313 — Prior taxable income (incomplete)

Salary Slip 994–996 and 2033–2046 give the subtraction correctly. The historical sums exclude flexible rows and require both slip dates within an inclusive window, even at the current start (2053–2096). The assignment opening is zero before the payroll period (2048–2051). The rule leaves these monetary boundaries implicit. Rules 311–312 document the helpers separately.

**Corrected rule**

From payroll period start through current slip start inclusive, sum taxable non-flexible earnings on submitted employee slips with both dates inside the window. Add taxable earnings to date or zero from the assignment only if it starts on or after period start. With exemptions enabled subtract non-flexible exempt deductions over the same window. Return the net and the amount subtracted, zero when disabled.

### H-PAY-SLIP-314 — Paid tax opening (incomplete)

Salary Slip 2098–2110 reuses the opening for each component as stated. Lines 1942–1944 and 2048–2096 specify which slips and assignment qualify. The rule leaves out both the non-flexible restriction and the date tests, including suppression of an older assignment’s opening. Rules 311–312 document the helpers separately.

**Corrected rule**

Sum non-flexible variable-tax deductions for the requested component on submitted employee slips whose two dates fall inclusively between payroll period start and this slip’s start. For each component add the assignment’s tax deducted to date or zero only when its effective date is on or after payroll period start.

### H-PAY-SLIP-323 — Annual slab calculation (incomplete)

The ordinary caller at Salary Slip 1930–1939 is valid, but 1741–1744 also enters 1941–1953 directly for a tax overwrite. That path still computes the annual structured tax. Only the current share is replaced at 1971–1972. Income Tax Slab 22–43 and 112–116 support the stated order and default surcharge.

**Corrected rule**

For both ordinary variable tax and an Additional Salary tax overwrite, load prior component tax from period start through slip start and compute annual tax on the base excluding immediate-tax additions in slip context. Return zero tax and charges at or below the relief limit. Otherwise apply bands, a truthy regional relief result, surcharge and then other charges. Default surcharge adds zero. Keep the combined tax and discard the charge subtotal. For an overwrite the supplied amount becomes the current structured share and the immediate-tax difference is excluded from the current deduction.

### H-PAY-SLIP-335 — Displayed taxable amount (incomplete)

Salary Slip 1081–1099 subtracts the stated amounts, but the rule leaves the meaning of tax through this slip unspecified. Lines 1249–1256 sum prior paid plus current payment-day tax for every component. Lines 1065–1071 and 2255–2280 also explain how the standard amount can enter the declaration when exemptions are disabled. Rule 336 describes the component sum separately.

**Corrected rule**

Skip the breakdown without a payroll period. Reset standard exemption, declaration and pre-tax deductions to zero. With a slab allowing exemptions, set the standard amount and annual exempt deductions. With any slab, calculate declaration as total exemptions less the displayed standard amount. A configured standard amount still enters total exemptions when exemptions are disabled. Subtract nontaxable earnings, pre-tax deductions, declaration and standard from total earnings. Sum prior paid tax plus current payment-day-adjusted tax across the component map for tax deducted to date, starting at zero.

### H-PAY-SLIP-372 — Withheld payment basis (incomplete)

Payroll Entry 1068–1089 reads process_payroll_accounting_entry_based_on_employee and rebuilds per-employee totals. Lines 1152–1167 also allocate Lending repayments when that map is populated. Neither setting nor allocation side effect appears in the rule. Lines 1100–1109 and Salary Withholding 137–145 write the saved journal name to selected cycles on release. Payroll Entry 1169–1259 and 782–827 confirm the resulting draft entries.

**Corrected rule**

Require write access and a payment account. Reset employee totals and read Payroll Settings process_payroll_accounting_entry_based_on_employee. Select submitted run slips contained in its dates, only Withheld for release and excluding Withheld otherwise. Include rows counted in totals or excluded from totals but included in accounts. Add nonstatistical earnings and subtract nonstatistical deductions, also accumulating each category by employee when enabled. With Lending subtract the last selected row’s repayment per employee once and record nonzero repayments if employee totals exist. Only a positive run balance creates a draft payment journal crediting the payment account and debiting payroll payable, split by employee when employee totals exist. For release, write its name to all selected withholding cycles.

### H-PAY-SLIP-373 — Employee payment allocation (incomplete)

Payroll Entry 516–571 supports the lookup, but 1196–1231 computes employee net, skips zero only, converts via the payment account and builds rounded payroll payable debits by center. The rule and its empty ledger_effects omit those entries. Salary Withholding 137–145 links the journal to cycles. Lines 1014–1031 give the currency conversion and 1172–1173 the precision. Rule 374 separately covers the journal.

**Corrected rule**

With employee-wise payroll accounting enabled, accumulate by employee and category, retaining the first supplied structure. For each employee subtract deductions and loan repayments from earnings, defaulting missing amounts to zero. Skip zero balances and keep negative ones. Convert using the payment account, multiplying by the run rate and setting the journal rate to one for a company-currency payment account. Otherwise retain the amount and run rate. Cache center percentages per employee from the latest submitted matching assignment effective by run end. Fall back to employee, department or run center at 100%. Debit payroll payable for each converted percentage share rounded at journal debit precision with employee party, run reference, dimensions, center and exchange rate. On withheld release link the saved journal to the selected cycles.
