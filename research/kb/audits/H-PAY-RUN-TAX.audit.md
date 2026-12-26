# H-PAY-RUN-TAX · Independent audit

26 December 2026 · Round 1 · HRMS `e1cfb4c16c6370ef857a32c7898effe4c5387c2d`

Of 70 sampled rules, **28 need changes**. The 10 high-severity findings affect payment days, tax, benefits, gratuity, journal entries or reported amounts. The clearest contradiction is rule 524. A half-day absence can reduce pay on a half-day holiday even with holiday inclusion switched off.

## Verdicts and severity

| Rule verdict | High | Medium | Low | None | Total |
|---|---:|---:|---:|---:|---:|
| faithful | 0 | 0 | 0 | 42 | 42 |
| incomplete | 9 | 11 | 2 | 0 | 22 |
| inaccurate | 1 | 3 | 2 | 0 | 6 |
| wrong-citation | 0 | 0 | 0 | 0 | 0 |
| **Total** | **10** | **14** | **4** | **42** | **70** |

The sample contained no dispositions (0 agree, 0 disagree). Function coverage is counted separately.

## Recurring errors

- **The controlling condition sometimes sits in a helper.** Rule 532 leaves out the application requirement and assignment fallback. Rules 074 and 523 omit the failure when holiday coverage cannot be resolved. Rule 057 describes the overlap search but drops the gate on rent payment.
- **Several monetary rules describe the calculation without the data selection or conversion step.** Rule 527 misses future recurring amounts inside the supplemental income term. Rule 141 skips the currency decision. Rule 217 gives company currency as the display unit while the report adds raw slip amounts.
- **Reversals lose a ledger step.** Rules 139 and 154 both stop at journal cancellation. They omit the submitted payment ledger records that must be cancelled first. These are two affected rules with a shared cause.
- **Metadata and runtime events are sometimes conflated.** Rules 261 and 343 use the before-insert event for static child properties and naming. Rule 454 treats a tab like a collapsible section. Rules 256 and 310 omit print suppression.
- **Some references only identify the surrounding feature.** Payroll Settings 13–17 does not implement leave display or the holiday denominator. Income Tax Slab 29–31 does not filter prior withholding. The other citations support the core behaviour in each case, so those redundant ranges alone did not warrant a wrong-citation verdict.

## High-severity findings

### H-PAY-RUN-TAX-097 · Direct gratuity accrual

**Incomplete · High**

Gratuity 52–56 includes a payroll submission branch absent from the statement. Lines 106–117 submit linked Additional Salary without overwriting the structure amount. The direct rows and unconditional cancellation request at 58–104 are described correctly. Gratuity JSON 170–175 defaults to payroll.

**Corrected statement**

When submitting a gratuity with payment through payroll enabled (the default), submit non-overwriting Additional Salary with employee, company, component, gratuity amount, payroll date and the gratuity reference. Otherwise require a truthy amount and post equal nominal amounts in both currency fields at the gratuity center, crediting payable with Employee and voucher details and debiting expense, each against the other. On any cancellation ignore links from GL Entry, Payment Ledger Entry and Advance Payment Ledger Entry, require a truthy amount again, rebuild the same rows for cancellation and update the status.

### H-PAY-RUN-TAX-139 · Post salary accrual

**Incomplete · High**

Payroll Entry 613–664 only requests the salary journal if ordinary earnings or deductions exist. The rule omits that gate, the employee alternative at 885–915 and the cancellation of submitted payment ledger entries before journals at 171–194. Lines 487–514, 842–871 and 958–979 support the signed aggregate calculation. The employee accounting switch is read at 585–588.

**Corrected statement**

With write access and a nonempty earnings or ordinary deductions map, debit earnings and credit deductions by account and center, falling back to the run center. Separately credit employee advance recoveries with Employee party, advance reference and the advance flag set to Yes. Use payroll amounts individually rounded to journal debit precision for the residual and convert each row separately, omitting zero converted amounts. Credit run-referenced payroll payable at the run center for the residual, or per employee for earnings less deductions when Payroll Settings enables employee-based accounting. Request submission with period remark and slip links. On cancellation bypass permissions and cancel submitted payment ledger records for each distinct linked submitted journal before cancelling that journal.

### H-PAY-RUN-TAX-141 · Build journal rows

**Incomplete · High**

Payroll Entry 940 defaults an omitted entry type to credit. Lines 947–949 invoke 1014–1031, which register currencies and choose the conversion direction. The rule describes only a numeric rate and rounded converted amount. Lines 958–1006 confirm that the original balance changes even if the converted row is dropped.

**Corrected statement**

Default to credit. Register account and company currencies once. For company-currency accounts multiply the amount by the run rate and use rate one, otherwise leave the amount unchanged and carry the run rate. Include center, project and run dimensions. Increase payable for debits and decrease it for credits using the rounded original. Other types credit against the run without changing payable. Round the converted amount separately, add an Employee party if supplied and let an explicit reference type replace the reference and set the advance flag. Append only if the unrounded conversion is truthy.

### H-PAY-RUN-TAX-154 · Employee payment allocations

**Incomplete · High**

Payroll Entry 1172–1194 and 1196–1231 support the split, including negative employee nets. The reversal field omits the submitted Payment Ledger Entries at 171–194. They are cancelled before each distinct referenced journal with permissions ignored for both. Lines 1095–1104 and 1250–1260 also distinguish a positive run payment from individual nets and create a draft. Lines 1014–1031 determine the currency branch.

**Corrected statement**

For a positive overall payment, credit the payment account at the run center. With employee totals subtract deductions and loans from earnings, default missing amounts to zero and skip zero nets only. In that employee branch use the payment account for conversion of both sides. Multiply by the run rate for company-currency accounts and use rate one, otherwise keep the amount and carry the run rate. Independently round each percentage share at journal debit precision. Debit payroll payable by employee and center with run reference and dimensions. Save a draft cash or bank journal. When reversing linked submitted journals, cancel each journal’s submitted payment ledger entries first and then the journal, bypassing permissions on both.

### H-PAY-RUN-TAX-217 · Mode totals and chart

**Incomplete · High**

Payment Mode 108–136, 139–148 and 151–188 match the totals, lines and chart, but company currency at 133–134 only labels the cards. Lines 62–69 and 89–102 sum raw slip gross and net without converting them. An implementation that translates amounts to the displayed currency will differ on foreign-currency slips.

**Corrected statement**

Sum raw slip gross and net by branch and mode without exchange conversion. Include truthy net cells, total each branch and mode and sum the modes for overall net. Subtract net from gross for deductions. With branches append totals, a spacer and gross, deduction and net rows under the first mode. Label the green, red and blue cards with company currency even for unconverted values. Draw a bar for each mode from the totals map, including zero totals when there are no branches.

### H-PAY-RUN-TAX-230 · Numeric conversion and rounding policy

**Incomplete · High**

Frappe data.py 1148–1163 and 1242–1260 support conversion and dispatch, but naming the methods leaves tie handling unspecified. At 1263–1279 legacy rounding resolves exact halves to even at zero precision and upward at nonzero precision. Application 65–67 uses two places for its cap, while Computation 522–524 uses whole units. The trigger omits independent numeric conversion calls. Lines 1282–1337 distinguish commercial and modern banker rounding.

**Corrected statement**

Numeric conversion treats null as zero, strips commas, converts to float and calls rounding only with a precision. Conversion failures become zero. An invalid method raises an error even through numeric conversion. Direct rounding defaults to zero places. Choose the explicit method, then system preference, then legacy banker rounding. Legacy rounds the scaled value to eight decimals before resolving halves to even for integers and toward positive infinity at other precisions. Modern banker rounding uses even ties and commercial rounding targets ties away from zero. Reject a benefit application when its amount sum rounded to two places exceeds the maximum. Independently round report tax and charges to integers when enabled.

### H-PAY-RUN-TAX-524 · Attendance adjustments to payment days

**Inaccurate · High**

Salary Slip 494–499, 510–515, 572–577 and 605–621 exclude only dates passed as full holidays when the combined switch is off. With inclusion off, half-day holidays are absent from that exclusion list and can still incur the Half Day absence deduction. Lines 535 and 570–576 also update absent days. Lines 581–583 and 2755–2783 reject a correction mismatch.

**Corrected statement**

Outside preview use attendance or leave records for unpaid leave, replace a falsy override and warn on a different truthy one. Store unpaid leave, working days and attendance-mode absences. Set pay days to zero if initial days do not exceed unpaid leave. Otherwise subtract leave and, in Attendance mode, recorded absence. Within this Attendance deduction branch, increase absence and reduce pay days for unmarked days only when configured as Absent. The default is Present. Regardless of the unmarked-day setting, within that same branch increase absences and reduce pay days by the wage fraction (default 0.5) per submitted Half Day with absent remainder in the actual employment window. Unless holiday inclusion and holiday attendance are both on, exclude only the passed full-holiday dates. With inclusion off, half-day holidays remain eligible. For a positive correction require equality with submitted reversal days for this employee and exact slip dates or reject it, then add it last.

### H-PAY-RUN-TAX-527 · Annual slip tax inputs

**Incomplete · High**

Salary Slip 994–1010 also stores the prior pre-exemption basis and forces proof mode when the slip reaches period end. Lines 1031–1063 project full-cycle income with a rounded factor but use payment-day values for the current cycle. Lines 2127–2153 include future recurring adjustments in the additional term. Omitting these can change 1016–1029 even though the final subtraction is right. Lines 2033–2051 and 2282–2295 supply opening and other income.

**Corrected statement**

To prior taxable earnings add opening income only if the assignment starts on or after period opening. Subtract exempt deductions when allowed and record the prior amount before exemptions separately. Round the remaining period count to the nearest integer with ties to even, then subtract one. Multiply full-cycle structured taxable pay by that result to project future earnings. Use payment-day amounts for current structured and supplemental income, including future recurring additions and permitted deduction offsets. At or beyond period close force proof mode before calculating exemptions. Sum prior, current and projected taxable income with submitted other income for the employee, period and company. Default missing other income to zero, set unclaimed benefits to zero and deduct total exemptions. Subtract current full-tax supplements from that result for the structured basis.

### H-PAY-RUN-TAX-529 · Spread annual tax

**Incomplete · High**

Salary Slip 1946–1978 gives the stated structured amount, but the cited slab 22–31 returns zero tax and charges at or below the relief limit. Salary Slip 927–937 uses the remaining factor from Payroll Period 110–137, shortened by an earlier relieving date. Neither boundary is specified. Lines 1980–1996 distinguish this intermediate amount from final tax.

**Corrected statement**

For a payroll period use the remaining factor from slip start through the earlier of period end and relieving date, in exact months for monthly pay or inclusive days divided by slip days otherwise. Calculate slab tax on the structured basis with slip evaluation data, taking zero at or below the tax relief limit. For an Additional Salary override take its amount as structured tax and keep the share at one. Without an override, use the first matching deduction without Additional Salary or fall back to the component master. Use paid days divided by nonzero integer working days for day-dependent tax, else one. Divide annual structured tax less prior withholding by the adjusted divisor (remaining factor minus one plus that share) only if the divisor is positive. Otherwise use zero. This gives the structured amount before final tax adjustments.

### H-PAY-RUN-TAX-532 · Periodic flexible benefit

**Incomplete · High**

Salary Slip 1444–1476 resolves a parent before filtering. The rule omits the mandatory application setting and precedence at 2547–2578. At 1526–1557 and 1565–1578 the factor, proration, aggregation and rounding agree. A missing application can suppress the entire accrual. Payroll Period 125–137 gives the divisor.

**Corrected statement**

With a period, prefer the employee’s submitted benefit application for it. Use the salary structure assignment only when no application exists and the mandatory benefit application setting is off. Stop without a parent. For each of its flexible accrual components, divide the annual amount by the total period factor, using zero if the factor is zero. The factor counts exact months for monthly pay and otherwise divides inclusive period days by slip days. Prorate day-dependent rows by paid days over integer working days without a divisor guard. Apply payout logic using employee-period totals by component and movement type. Round at benefit detail precision and then to whole units where requested, and stage the results.

## Function completeness

The six functions contain 74 inventoried behaviours. The audit records 25 gaps or missing details relative to the rule IDs assigned to those functions. A gap can concern one part of a behaviour or several related defaults. The JSONL gives the numbered inventory and separate gap descriptions for each function.

| Function | Rules by suffix | Behaviours | Gaps | Main omission |
|---|---|---:|---:|---|
| `get_start_end_dates` | 156 | 12 | 4 | Direct-call defaults, fiscal lookup failures and invalid frequencies |
| `get_columns` | 213, 214 | 8 | 8 | Column types, order, currency bindings and display properties |
| `get_benefit_components` | 021 | 12 | 4 | Effective assignment and application precedence, missing period and result shape |
| `IncomeTaxComputationReport.get_applicable_tax` | 209, 230 | 14 | 4 | Column creation, evaluation context, failed loads and output fields |
| `create_employee_benefit_ledger_entry` | 028, 029, 532, 533, 534, 535 | 15 | 2 | Single-row lookup and insert failure paths |
| `get_salary_slips` | 221 | 13 | 3 | Raw query scope, invalid status and empty return shape |

## Scope and evidence

I read all 162 cited ranges for the 70 sampled rules and traced the relevant callers and helpers in the local pinned sources. I checked each listed function against its assigned rules in `research/kb/rules/H-PAY-RUN-TAX.jsonl`. Counts apply only to the sample. A missing detail here may be documented in a different rule outside the comparison set.

The review covers the stated behaviour and the branches, settings, defaults, side effects and errors that directly govern it. Pure layout details such as list-view placement do not change a field’s business constraints. The column-builder inventory includes layout because defining report columns is its entire purpose.

Line numbers refer to the named controllers, reports or DocType JSON in HRMS unless a framework file is identified. I consulted the local Frappe and ERPNext dependencies for rounding, naming, validation, form rendering, dates and accounting. No application code was run or imported.
