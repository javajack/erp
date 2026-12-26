# H-PAY-SLIP independent audit · round 2

26 December 2026 · Salary structures, components and salary slips

Static review of HRMS `e1cfb4c16c6370ef857a32c7898effe4c5387c2d`. I followed the repayment citation into the local Lending checkout and checked framework calls in the local Frappe and ERPNext sources. No application code was imported or run.

## Sample results

| Rule verdict | High | Medium | Low | None | Total |
|---|---:|---:|---:|---:|---:|
| faithful | 0 | 0 | 0 | 7 | 7 |
| incomplete | 1 | 8 | 2 | 0 | 11 |
| inaccurate | 1 | 1 | 0 | 0 | 2 |
| wrong-citation | 0 | 0 | 0 | 0 | 0 |
| Total | 2 | 9 | 2 | 7 | 20 |

The sample contained no dispositions (0 agree, 0 disagree). The three function reviews found 41 behaviours and 8 gaps in the specified rule sets. The function checks are separate from the rule verdicts.

## High-severity findings

### H-PAY-SLIP-271 · Submit loan repayments · inaccurate

salary_slip.py 193–200 and 252 and salary_slip_loan_utils.py 119–180 support the guards, account selection, waiver, link and cancellation. The slip posting date and split are constructor inputs at loan_repayment.py 2750–2785. Ordinary insert, save and submit run validation (Frappe model/document.py 739, 846, 1745–1757). Lending 119–129 replaces the posting date with the current timestamp outside import. Lines 152–164 and 858–869 recalculate and round payable figures. GL dates use the repayment posting date at 2565 and 2582. Treating the slip date as effective can move a posting across periods.

**Corrected statement**

Reject negative net pay before submission. With Lending installed, normalize missing loans to an empty list and skip falsy payments. For each remaining row, request Normal Repayment with the loan, employee, company, product, unconverted total and split, slip posting date and slip end as value date, falling back to today for a missing end. Pass the run payable if a run is linked, otherwise the company default, and the employee accounting setting. The helper inserts and HRMS saves again. Outside import, Lending stamps the current time, recomputes dues at the value date, rounds payables at currency precision or two places and allocates the payment. With the payroll fields installed, a supplied payable turns on salary repayment. A salary repayment without that account fails. With loan accounting enabled, normal salary repayment debits payroll payable and credits the loan and interest receivable for the respective positive allocations (885–894, 2274–2312, 2552–2585, 2606–2628). HRMS enables the party waiver only for non-employee accounting before submitting. Success resets it to false and stores the repayment link on the child. Failure can bypass the reset. With Lending installed, cancellation treats missing rows as empty and cancels every linked repayment regardless of amount.

### H-PAY-SLIP-331 · Nontaxable earnings · incomplete

The rule leaves the future ordinary amount unspecified. Salary Slip 1150–1161 sets full payment days on a copy, suppresses recursive tax breakdown, excludes every Additional Salary link and multiplies by the ceiling of remaining periods less one. Lines 1175–1188 instead classify current rows by increment. At 2.4 periods a qualifying 100 per cycle contributes 200 in future earnings. Ordinary rounding as at 1034–1036 would give 100. Rule 332 covers this separately but is absent from the supplied function set.

**Corrected statement**

With a payroll period, sum nontaxable non-flexible earnings and their increments separately on submitted employee slips whose two dates fall between period start and slip start inclusive. Empty sums contribute zero and an increment can enter both sums. For each current nontaxable row count only its nonzero increment, adding the future recurring projection if linked and recurring. For that projection multiply the increment by the positive calendar-month gap from slip start to the relieving date if present or the additional salary end otherwise, capped at payroll period end. Reduce a positive gap by one when the month numbers match (2165–2201). A current row with no increment contributes its whole amount instead. Copy the slip, set payment days to total working days and recalculate net pay with the tax breakdown disabled. Sum only nontaxable copied earnings without an Additional Salary link and multiply by the ceiling of remaining periods minus one, without flooring at zero. Add this projection to the historical and current amounts and extras (1128–1190, 2053–2096).

## Function coverage

Each numbered item in the JSONL function notes is one check, calculation, selection, default or state change. A gap may qualify a behaviour that a rule already describes in part. Only the supplied IDs count toward function coverage.

| Function | Rule numbers | Behaviours | Gaps |
|---|---|---:|---:|
| `Arrear.fetch_existing_accrual_components` | 087 | 8 | 2 |
| `SalarySlip.compute_income_tax_breakup` | 273, 330, 331, 333, 335, 336 | 21 | 3 |
| `SalarySlip.compute_current_and_future_taxable_earnings` | 318 | 12 | 3 |

### Arrear.fetch_existing_accrual_components

- 214, 217–223 Parent membership only filters the query. Rule 087’s wording about totals by parent obscures that the output merges all supplied parents into one total per component. There is no parent type, parent field or separate accrual flag test.
- 220–221 A missing amount key defaults to zero. An explicit null is preserved and can fail numeric addition. A zero amount still creates a component entry.

### SalarySlip.compute_income_tax_breakup

- 1077 Rule 330 uses outside income in the total but omits the independent income_from_other_sources write. The helper at 2282–2295 sums submitted Employee Other Income for this employee, payroll period and company, falling back to zero.
- 1104 Rule 336 incorrectly promises zero for absent immediate tax. Frappe model/document.py 2448–2459 treats the second positional argument as filters and only promotes a truthy non-dictionary argument to a default. Zero leaves the default null. With the two structured attributes present, missing immediate tax can cause addition to fail before the future field is written.
- 1108 The same positional lookup returns null for missing payment-day tax. If the future calculation succeeds, current_month_income_tax then receives null. Normal calculation populates both inputs at 1981–1996.

### SalarySlip.compute_current_and_future_taxable_earnings

- 1033 Rule 318 describes the calculation but omits keeping the complete first result on the slip as current_taxable_earnings, including the extra-income fields (2156–2162).
- 1038–1044 Rule 318 names the pre-exemption counterpart without specifying that the first result’s own exempt amount is added back before multiplication. The payment-day exemption can differ.
- 1047–1049 The second result is also retained in full under current_taxable_earnings_for_payment_days. It does not replace the first result.

## Patterns

- **Inputs and saved values diverge.** Rule 271 follows the arguments into Lending but misses validation before persistence. Rule 208 overlooks the in-memory change made by a database update. Both issues emerged by following the called method.
- **Trigger descriptions omit callers or gates.** Assignment evaluation also builds the shared context (114). Projected deductions also evaluate slip formulas (281). Payroll basis and preview mode determine whether a leave map is built (247).
- **Rounding depends on the calculation.** The structured forecast uses nearest-integer rounding, the nontaxable projection rounds periods upward, and the timesheet status comparison uses the billing field’s precision (318, 331, 340). Applying a single convention would change results near thresholds.
- **Some gaps are local to a rule.** The verdicts assess each sampled record against its own ranges. Overlapping schema ranges split defaults across 020–022 and 060–061. Rule 332 supplies the projection details absent from 331. The latter omission matters for anyone implementing from the sampled rule alone.
