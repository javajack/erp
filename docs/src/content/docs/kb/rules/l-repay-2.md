---
title: "L-REPAY: rules 121 to 240"
description: "Rule catalogue for Loan repayment, schedules and repayment reposting, part 2 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 3 for [Loan repayment, schedules and repayment reposting](/kb/lending/l-repay/). Source: `frappe/lending` at `f81a4491e1cb`.

<a id="l-repay-121"></a>

### L-REPAY-121 · Amounts copied onto the repayment

`calculation` · trigger `validate` · applies to Loan Repayment · confidence high

Interest, penalty, pending principal, payable principal, payable amount and total charges are copied rounded to currency precision; `cost_center` defaults to the company's. A Pending security shortfall's amount and a calculated due date are copied when present. Full Settlement, Write Off Settlement and Charges Waiver keep charges unrounded.

**Evidence** [loan_repayment.py L858–883](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L858-L883) `LoanRepayment.set_missing_values`; [loan_repayment.py L896–897](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L896-L897) `LoanRepayment.set_missing_values`

---

<a id="l-repay-122"></a>

### L-REPAY-122 · Salary deduction fields

`validation` · trigger `validate` · applies to Loan Repayment · confidence high

Where the salary fields exist, repayment from salary needs `payroll_payable_account`; giving the account alone ticks `repay_from_salary`. A new salary repayment copies the payroll setting for per-employee accounting.

**Refused when**

- Refused when salary repayment has no payroll payable account.

**Evidence** [loan_repayment.py L885–894](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L885-L894) `LoanRepayment.set_missing_values`

---

<a id="l-repay-123"></a>

### L-REPAY-123 · Disbursement link rules

`validation` · trigger `validate` · applies to Loan Repayment · confidence high

Line of Credit repayments need a disbursement unless they are write-off waivers, and any given disbursement must be a submitted one of the loan.

**Refused when**

- Refused when a line of credit repayment has no disbursement.
- Refused when the disbursement does not belong to the loan.

**Evidence** [loan_repayment.py L899–914](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L899-L914) `LoanRepayment.validate_disbursement_link`

---

<a id="l-repay-124"></a>

### L-REPAY-124 · Value date after migrated penalty

`validation` · trigger `validate` · applies to Loan Repayment · confidence high

The value date is validated against migrated penalty data of the loan and disbursement.

**Evidence** [loan_repayment.py L916–921](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L916-L921) `LoanRepayment.validate_value_date_after_migrated_penalty`

---

<a id="l-repay-125"></a>

### L-REPAY-125 · Value date after a normal restructure

`validation` · trigger `validate` · applies to Loan Repayment · confidence high

Unless made by a restructure, the value date may not be before the last normal restructure date, nor equal to it when a submitted repayment with a later value date exists.

**Refused when**

- Refused when the value date is not after the restructure.

**Evidence** [loan_repayment.py L923–949](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L923-L949) `LoanRepayment.validate_value_date_after_restructure`

---

<a id="l-repay-126"></a>

### L-REPAY-126 · Detecting a backdated repayment

`state` · trigger `validate, on_cancel` · applies to Loan Repayment · confidence high

Unless a write-off waiver, `is_backdated` is true when a submitted repayment of the loan (same disbursement for lines of credit) has a later value date, or on cancel the same or later. The flag is written directly.

**Evidence** [loan_repayment.py L951–978](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L951-L978) `LoanRepayment.check_future_entries`

---

<a id="l-repay-127"></a>

### L-REPAY-127 · Security deposit adjustment limit

`validation` · trigger `validate` · applies to Loan Repayment · confidence high

For Security Deposit Adjustment the amount may not exceed the submitted deposit's `available_amount` (row locked).

**Refused when**

- Refused when the amount exceeds the available deposit.

**Evidence** [loan_repayment.py L980–996](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L980-L996) `LoanRepayment.validate_security_deposit_amount`

---

<a id="l-repay-128"></a>

### L-REPAY-128 · Security deposit adjustment payable ceiling

`validation` · trigger `validate` · applies to Loan Repayment · confidence high

Without a `loan_adjustment`, the amount may not exceed payable amount plus unbooked interest; if it would, unaccrued interest is fetched, written into the amounts for allocation and added to the ceiling.

**Refused when**

- Refused when the amount exceeds what is payable.

**Evidence** [loan_repayment.py L998–1022](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L998-L1022) `LoanRepayment.validate_security_deposit_amount`

---

<a id="l-repay-129"></a>

### L-REPAY-129 · Loan and settlement state limits on repayment types

`validation` · trigger `validate` · applies to Loan Repayment · confidence high

A Closed loan accepts only the three waivers and Principal Adjustment. The capitalization types require a `loan_restructure`. A Full Settlement may not predate the last repayment; after one, other types except waivers are refused (per disbursement for lines of credit).

**Refused when**

- Refused for other types on a closed loan.
- Refused for capitalization outside a restructure.
- Refused for a backdated Full Settlement.
- Refused for posting after a Full Settlement.

**Evidence** [loan_repayment.py L1024–1093](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1024-L1093) `LoanRepayment.validate_repayment_type`

---

<a id="l-repay-130"></a>

### L-REPAY-130 · Written-off loans take recovery types only

`validation` · trigger `validate` · applies to Loan Repayment · confidence high

A Written Off loan accepts only Write Off Recovery or Write Off Settlement (or write-off waivers). Those two types are refused on other loans unless the loan is Settled.

**Refused when**

- Refused for another type on a written-off loan.
- Refused for recovery types on a loan not written off.

**Evidence** [loan_repayment.py L1095–1103](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1095-L1103) `LoanRepayment.validate_repayment_type`

---

<a id="l-repay-131"></a>

### L-REPAY-131 · Amount limits by repayment type

`validation` · trigger `validate` · applies to Loan Repayment · confidence high

The amount must be non-zero. A Normal Repayment may not exceed the payable amount when the product's `validate_normal_repayment` is on. Loan Closure must be at least payable amount less the product's `write_off_amount`. A waiver may not exceed the waivable amount.

**Refused when**

- Refused when the amount is zero.
- Refused when a normal repayment exceeds the payable amount.
- Refused when a closure pays too little.
- Refused when a waiver exceeds the overdue amount.

**Evidence** [loan_repayment.py L1105–1142](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1105-L1142) `LoanRepayment.validate_amount`

---

<a id="l-repay-132"></a>

### L-REPAY-132 · Closed disbursement takes no payment

`validation` · trigger `validate` · applies to Loan Repayment · confidence high

A repayment against a disbursement whose status is Closed is refused; other disbursement statuses are accepted by this check.

**Refused when**

- Refused when the disbursement is closed.

**Evidence** [loan_repayment.py L1144–1149](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1144-L1149) `LoanRepayment.validate_open_disbursement`

---

<a id="l-repay-133"></a>

### L-REPAY-133 · Waivable amount

`calculation` · trigger `called-by: validate_amount` · applies to Loan Repayment · confidence high

Interest waivers cover interest due plus unaccrued and unbooked interest; penalty waivers cover penalty due plus unbooked penalty; charge waivers cover the payable amount.

**Evidence** [loan_repayment.py L1151–1164](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1151-L1164) `LoanRepayment.get_waiver_amount`

---

<a id="l-repay-134"></a>

### L-REPAY-134 · Demands for unbooked interest and penalty

`posting` · trigger `on_submit` · applies to Loan Demand · confidence high

Positive `unbooked_interest_paid` creates a paid Interest demand (EMI for term loans, else Normal) and positive `unbooked_penalty_paid` a paid Penalty demand, dated the value date.

**Evidence** [loan_repayment.py L1166–1193](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1166-L1193) `LoanRepayment.book_interest_accrued_not_demanded`

---

<a id="l-repay-135"></a>

### L-REPAY-135 · Loan and disbursement totals after payment

`calculation` · trigger `on_submit` · applies to Loan, Loan Disbursement · confidence high

The disbursement's principal paid, the loan's total amount and principal paid and any positive excess are increased. An imported repayment only also sets Closed (Write Off Settlement) or Settled (Full Settlement) for non line-of-credit loans.

**Evidence** [loan_repayment.py L1195–1227](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1195-L1227) `LoanRepayment.update_paid_amounts`

---

<a id="l-repay-136"></a>

### L-REPAY-136 · Loan status set by a payment

`state` · trigger `on_submit` · applies to Loan · confidence high

For Write Off Settlement, an auto-closing payment within the write-off allowance of the payable amount closes the loan; otherwise the loan ends Settled with a settlement date; the schedule is closed either way. An auto-close by ordinary types (not a write-off waiver) closes the loan and Full Settlement settles it, reversing future entries unless reposting. Lines of credit keep their status. Paying off all pending principal closes the schedule, and limits are updated.

**Evidence** [loan_repayment.py L1229–1283](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1229-L1283) `LoanRepayment.update_paid_amounts`

---

<a id="l-repay-137"></a>

### L-REPAY-137 · Queued installment counts and shortfall update

`automation` · trigger `on_submit, on_cancel` · applies to Loan Repayment Schedule, Loan Security Shortfall · confidence high

Installment counts for the loan and disbursement, and the security shortfall status using principal paid, are recomputed after commit.

**Evidence** [loan_repayment.py L1285–1305](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1285-L1305) `LoanRepayment`; [loan_repayment.py L1285–1294](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1285-L1294) `LoanRepayment.enqueue_installment_count_update`; [loan_repayment.py L1296–1305](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1296-L1305) `LoanRepayment.enqueue_shortfall_status_update`

---

<a id="l-repay-138"></a>

### L-REPAY-138 · Writing off the small principal remainder

`calculation` · trigger `on_submit` · applies to Loan Repayment · confidence high

On auto close, when demanded principal was paid in part below payable principal and more principal than that was paid, the extra is added to the last principal detail row.

**Open questions**

- The saved value adds the remainder to the already increased amount, which looks like double counting.

**Evidence** [loan_repayment.py L1307–1332](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1307-L1332) `LoanRepayment.handle_auto_demand_write_off`

---

<a id="l-repay-139"></a>

### L-REPAY-139 · Full Settlement waivers and write-off

`automation` · trigger `on_submit (queued)` · applies to Loan Repayment, Loan Write Off, Loan Demand · confidence high

Unpaid unbooked interest is demanded; then unpaid interest, penalty and charges are each waived by new write-off waiver repayments. For Full Settlement, unpaid payable principal is written off by a submitted `Loan Write Off` flagged `is_settlement_write_off`.

**Evidence** [loan_repayment.py L1334–1412](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1334-L1412) `LoanRepayment.post_write_off_settlements`

---

<a id="l-repay-140"></a>

### L-REPAY-140 · Closing or reopening the schedule and disbursement

`state` · trigger `called-by: repayment submit and cancel` · applies to Loan Repayment Schedule, Loan Disbursement · confidence high

The Active schedule of the loan (and disbursement) becomes Closed, or on cancel Closed becomes Active. The disbursement becomes Closed on closing and Submitted on cancel.

**Evidence** [loan_repayment.py L1414–1434](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1414-L1434) `LoanRepayment.update_repayment_schedule_status`

---

<a id="l-repay-141"></a>

### L-REPAY-141 · Automatic loan closure test

`calculation` · trigger `called-by: allocate_amounts` · applies to Loan Repayment · confidence high

The shortfall is pending less paid principal plus unpaid charges. Auto close applies to a line of credit with excess; to a positive shortfall within `write_off_amount` covering what remains payable; to a principal overpayment within `excess_amount_acceptance_limit`; or to full principal with no shortfall and excess and unpaid total within limits. For waivers the total payable is the outstanding demands up to the value date.

**Evidence** [loan_repayment.py L1436–1496](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1436-L1496) `LoanRepayment.auto_close_loan`

---

<a id="l-repay-142"></a>

### L-REPAY-142 · Automatic waiver after closure

`automation` · trigger `on_submit` · applies to Loan Repayment · confidence high

If auto close applies, amounts are recalculated and one waiver repayment (flagged write-off waiver) is made for the last positive of interest, penalty, charges, then principal (Principal Adjustment).

**Evidence** [loan_repayment.py L1498–1549](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1498-L1549) `LoanRepayment`; [loan_repayment.py L1498–1512](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1498-L1512) `LoanRepayment.get_auto_waiver_type`; [loan_repayment.py L1514–1549](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1514-L1549) `LoanRepayment.create_auto_waiver`

---

<a id="l-repay-143"></a>

### L-REPAY-143 · Restoring loan figures when a payment is cancelled

`state` · trigger `on_cancel` · applies to Loan, Loan Disbursement, Loan Repayment Schedule · confidence high

For the listed cash, settlement, adjustment and waiver types and Charge Payment, the disbursement and loan paid totals and excess are reduced. Write-off types return the loan to Written Off; Full Settlement to Disbursed; if the schedule was Closed, the loan returns to Active (line of credit) or Disbursed. Schedules are reopened, future entries reversed and limits restored.

**Edge cases**

- Charges Waiver is not in the list, so its cancellation changes no loan totals.

**Evidence** [loan_repayment.py L1551–1629](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1551-L1629) `LoanRepayment.mark_as_unpaid`

---

<a id="l-repay-144"></a>

### L-REPAY-144 · Demand settlement from repayment rows

`calculation` · trigger `on_submit, on_cancel` · applies to Loan Demand · confidence high

Row amounts are summed per demand (negated on cancel). Waivers add to `waived_amount`, others to `paid_amount`; outstanding falls and partner share rises. Updates run in batches of 500 demands.

**Evidence** [loan_repayment.py L1631–1676](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1631-L1676) `LoanRepayment.update_demands`

---

<a id="l-repay-145"></a>

### L-REPAY-145 · Credit limit restored by principal

`calculation` · trigger `on_submit, on_cancel` · applies to Loan · confidence high

For a line of credit the available limit rises and utilized limit falls by principal paid, reversed on cancel.

**Evidence** [loan_repayment.py L1678–1693](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1678-L1693) `LoanRepayment.update_limits`

---

<a id="l-repay-146"></a>

### L-REPAY-146 · Security deposit consumed

`calculation` · trigger `on_submit, on_cancel` · applies to Loan Security Deposit · confidence high

Security Deposit Adjustment moves the amount paid from the deposit's `available_amount` to `allocated_amount`, reversed on cancel.

**Evidence** [loan_repayment.py L1695–1711](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1695-L1711) `LoanRepayment.update_security_deposit_amount`

---

<a id="l-repay-147"></a>

### L-REPAY-147 · Allocation rebuild

`calculation` · trigger `validate, on_submit` · applies to Loan Repayment · confidence high

Rows are cleared (hard deleted and reloaded on submit) and all paid totals zeroed. Write-off recovery figures are added, then either the chosen charges (Charge Payment or restructure charge waiver or capitalisation) or demands in offset order are paid; final closure adjustments follow.

**Evidence** [loan_repayment.py L1713–1730](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1713-L1730) `LoanRepayment.allocate_amounts`; [loan_repayment.py L1795–1813](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1795-L1813) `LoanRepayment`; [loan_repayment.py L1797–1802](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1797-L1802) `LoanRepayment.hard_clear_table`; [loan_repayment.py L1804–1813](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1804-L1813) `LoanRepayment.init_amounts`

---

<a id="l-repay-148"></a>

### L-REPAY-148 · Unallocated amount: unbooked interest, penalty, charges

`calculation` · trigger `validate, on_submit` · applies to Loan Repayment · confidence high

Money left after demands pays unaccrued plus unbooked interest (not for Charges or Penalty Waiver or Penalty Capitalization), then unbooked penalty (not for Interest Waiver or Carry Forward), then charges for write-off types.

**Evidence** [loan_repayment.py L1732–1769](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1732-L1769) `LoanRepayment.allocate_amounts`

---

<a id="l-repay-149"></a>

### L-REPAY-149 · Unallocated amount: principal and waivers

`calculation` · trigger `validate, on_submit` · applies to Loan Repayment · confidence high

Any remainder is principal, except for waiver, capitalization and carry forward types and a Partial Settlement below payable amount. Penalty waiver or capitalization adds it to penalty; interest waiver, capitalization or carry forward to interest. Interest and principal are rounded.

**Evidence** [loan_repayment.py L1771–1793](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1771-L1793) `LoanRepayment.allocate_amounts`

---

<a id="l-repay-150"></a>

### L-REPAY-150 · Recovery amounts on written-off and settled loans

`calculation` · trigger `validate` · applies to Loan Repayment · confidence high

For recovery types, or a Settled loan with a non-waiver type, unbooked interest and penalty and charges come from waived minus already recovered amounts, plus accrued amounts; payable becomes pending principal plus those interest and penalty figures.

**Evidence** [loan_repayment.py L1815–1873](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1815-L1873) `LoanRepayment.update_amounts_for_write_off_recovery`

---

<a id="l-repay-151"></a>

### L-REPAY-151 · Excess and rounding adjustments at closure

`calculation` · trigger `validate, on_submit` · applies to Loan Repayment · confidence high

On auto close or principal above pending, the surplus becomes `excess_amount` (Write Off Settlement compares with payable principal). A negative excess equal to unpaid demanded principal is added to the last detail row.

**Evidence** [loan_repayment.py L1875–1913](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1875-L1913) `LoanRepayment.handle_final_closure_payments`

---

<a id="l-repay-152"></a>

### L-REPAY-152 · Choosing the collection offset sequence

`calculation` · trigger `validate, on_submit` · applies to Loan Repayment · confidence high

Written Off loans use the written-off sequence; settlements, principal adjustment or capitalization and Settled non-waivers use the settlement one; NPA loans the sub-standard; others the standard. The last two, and Partial Settlement, also pay standalone interest.

**Refused when**

- Refused when no sequence is set on product or company.

**Evidence** [loan_repayment.py L1916–1944](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1916-L1944) `LoanRepayment.allocate_amount_against_demands`; [loan_repayment.py L2665–2681](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2665-L2681) `LoanRepayment.get_allocation_order`

---

<a id="l-repay-153"></a>

### L-REPAY-153 · Totals from allocated rows

`calculation` · trigger `validate, on_submit` · applies to Loan Repayment · confidence high

With a shortfall, principal starts at the smaller of amount and shortfall. Allocated rows then add to interest, principal, penalty (including additional interest), charges and partner shares.

**Evidence** [loan_repayment.py L1946–1972](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1946-L1972) `LoanRepayment.allocate_amount_against_demands`

---

<a id="l-repay-154"></a>

### L-REPAY-154 · Partner payment ratio

`calculation` · trigger `validate` · applies to Loan Repayment · confidence high

For partnered loans, share percentage and schedule type come from the Active schedule. The ratio is the partner percentage over 100 (collection), partner over borrower instalment rounded to a percent (EMI), or partner over borrower interest of the first row (POS reduction).

**Evidence** [loan_repayment.py L1974–2041](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1974-L2041) `LoanRepayment.set_partner_payment_ratio`

---

<a id="l-repay-155"></a>

### L-REPAY-155 · Paying selected charges

`calculation` · trigger `validate` · applies to Loan Repayment · confidence high

Each outstanding charge demand is paid up to the smallest of money left, the selected amount for that charge and its outstanding.

**Evidence** [loan_repayment.py L2043–2076](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2043-L2076) `LoanRepayment.allocate_charges`

---

<a id="l-repay-156"></a>

### L-REPAY-156 · Offset order: EMI and principal components

`calculation` · trigger `validate, on_submit` · applies to Loan Repayment · confidence high

For each component of the `Loan Demand Offset Order`: EMI pays BPI then EMI (term) or Normal then EMI interest; Principal pays Normal then term EMI principal and, for settlements, recovery, adjustment or Settled loans (not an underpaying Partial Settlement), prepays undemanded principal.

**Evidence** [loan_repayment.py L2078–2131](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2078-L2131) `LoanRepayment.apply_allocation_order`

---

<a id="l-repay-157"></a>

### L-REPAY-157 · Offset order: other components

`calculation` · trigger `validate, on_submit` · applies to Loan Repayment · confidence high

Normal pays Normal then EMI interest; Interest pays EMI interest only when allowed; Penalty, Additional Interest and Charges pay their own demands.

**Evidence** [loan_repayment.py L2133–2151](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2133-L2151) `LoanRepayment.apply_allocation_order`

---

<a id="l-repay-158"></a>

### L-REPAY-158 · Paying one demand type

`calculation` · trigger `called-by: apply_allocation_order` · applies to Loan Repayment · confidence high

Demands of the type are paid in given order up to outstanding less what this entry already paid them; positive payments are appended with invoice and partner share.

**Evidence** [loan_repayment.py L2153–2183](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2153-L2183) `LoanRepayment.adjust_component`; [loan_repayment.py L2201–2215](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2201-L2215) `LoanRepayment.adjust_component`

---

<a id="l-repay-159"></a>

### L-REPAY-159 · Partner share during allocation

`calculation` · trigger `called-by: adjust_component` · applies to Loan Repayment · confidence high

For partnered EMI rows the whole EMI share is computed once and spread; a full payment takes the scheduled share, a part payment a share never below 0, capped at the partner outstanding for EMI based partners.

**Evidence** [loan_repayment.py L2157–2162](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2157-L2162) `LoanRepayment.adjust_component`; [loan_repayment.py L2185–2199](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2185-L2199) `LoanRepayment.adjust_component`

---

<a id="l-repay-160"></a>

### L-REPAY-160 · Partner share of a paid demand

`calculation` · trigger `called-by: adjust_component` · applies to Loan Repayment · confidence high

EMI based partners take the given amount or the demand's partner outstanding; percentage collection takes ratio times paid; POS reduction takes ratio on interest and share percent over 100 on principal.

**Evidence** [loan_repayment.py L2217–2226](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2217-L2226) `LoanRepayment.get_loan_partner_share_paid`

---

<a id="l-repay-161"></a>

### L-REPAY-161 · Partner share of the whole amount

`calculation` · trigger `called-by: adjust_component` · applies to Loan Repayment · confidence high

EMI based and percentage collection partners take the payment ratio times the amount; a POS reduction partner takes the share percentage times the amount, with no division applied to turn the percentage into a fraction.

**Evidence** [loan_repayment.py L2228–2234](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2228-L2234) `LoanRepayment.get_overall_partner_share`

---

<a id="l-repay-162"></a>

### L-REPAY-162 · Ledger posting entry point

`posting` · trigger `on_submit, on_cancel` · applies to Loan Repayment · confidence high

Charges Waiver posts nothing and, if excess is negative with unpaid charges, raises a further write-off waiver. Restructure principal capitalization posts nothing. Cancellation reverses dated today. Waivers are not merged; party is not required for salary repayments without per-employee accounting.

**Evidence** [loan_repayment.py L2236–2272](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2236-L2272) `LoanRepayment.make_gl_entries`

---

<a id="l-repay-163"></a>

### L-REPAY-163 · Principal, interest and penalty entries

`posting` · trigger `on_submit` · applies to Loan Repayment · confidence high

With accounting on, the payment account is debited for principal against the loan account, and for interest and for penalty (less additional interest) against the receivable accounts, or the loan account for write-off types. Non-NPA interest and penalty waivers also debit income against the payment account.

**Refused when**

- Refused when the loan account is missing.
- Refused when the interest receivable account is missing.
- Refused when the interest income account is missing.
- Refused when the payment account is missing.
- Refused when the loan account is missing for penalty.
- Refused when the penalty receivable account is missing.
- Refused when the penalty income account is missing.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | payment account | loan or receivable accounts | principal, interest, penalty paid | reverse entries |

**Evidence** [loan_repayment.py L2274–2354](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2274-L2354) `LoanRepayment.get_gl_map`

---

<a id="l-repay-164"></a>

### L-REPAY-164 · Additional interest entries

`posting` · trigger `on_submit` · applies to Loan Repayment · confidence high

Additional interest paid is posted against the additional interest receivable (loan account for write-off types); a penalty waiver uses the waiver account and, when not NPA, reverses income against it.

**Refused when**

- Refused when the additional interest waiver account is missing.
- Refused when the loan account is missing.
- Refused when the additional interest receivable account is missing.
- Refused when the additional interest income account is missing.
- Refused when the waiver account is missing for income reversal.

**Evidence** [loan_repayment.py L2356–2387](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2356-L2387) `LoanRepayment.get_gl_map`

---

<a id="l-repay-165"></a>

### L-REPAY-165 · Excess, charge and invoice entries

`posting` · trigger `on_submit` · applies to Loan Repayment · confidence high

A non-zero excess goes to the interest waiver account (auto close, negative) or customer refund account. Charges without invoice on write-off types credit the recovery account; invoiced charges credit each invoice's `debit_to`. Round-off and partner entries are added and the rows processed.

**Refused when**

- Refused when the interest waiver account is missing.
- Refused when the customer refund account is missing.
- Refused when the refund account is not set on the product.
- Refused when the write off recovery account is missing.
- Refused when a charge row has no receivable account.

**Evidence** [loan_repayment.py L2389–2471](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2389-L2471) `LoanRepayment.get_gl_map`

---

<a id="l-repay-166"></a>

### L-REPAY-166 · Round-off entry

`posting` · trigger `on_submit` · applies to Loan Repayment · confidence high

Except for Penalty Waiver, a difference between payment account debits and amount paid smaller than 1 is posted to the company's `round_off_account`.

**Refused when**

- Refused when the payment account is missing.
- Refused when the round off account is missing.

**Evidence** [loan_repayment.py L2473–2490](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2473-L2490) `LoanRepayment.add_round_off_gl_entry`

---

<a id="l-repay-167"></a>

### L-REPAY-167 · Co-lender ledger entries

`posting` · trigger `on_submit` · applies to Loan Repayment · confidence high

With partner accounting on, the partner principal share debits the credit account and the interest share debits the interest share account, both against the payable account.

**Refused when**

- Refused when the credit account is missing.
- Refused when the payable account is missing.
- Refused when the partner interest share account is missing.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | partner credit / interest share | partner payable | partner shares | reverse entries |

**Evidence** [loan_repayment.py L2492–2528](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2492-L2528) `LoanRepayment.add_loan_partner_gl_entries`

---

<a id="l-repay-168"></a>

### L-REPAY-168 · Ledger row party and dating

`posting` · trigger `called-by: get_gl_map` · applies to Loan Repayment · confidence high

Each movement is a debit and credit pair against the loan (the credit may reference an invoice). Parties are blank on waiver entries, and on the debit side for Customers or summary payroll accounting. Rows are dated today during a repost, else the posting date.

**Evidence** [loan_repayment.py L2530–2585](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2530-L2585) `LoanRepayment.add_gl_entry`

---

<a id="l-repay-169"></a>

### L-REPAY-169 · Ledger remarks

`defaulting` · trigger `called-by: add_gl_entry` · applies to Loan Repayment · confidence high

Manual remarks are used if given, else a shortfall or plain repayment text naming the loan; a reference number is appended.

**Evidence** [loan_repayment.py L2646–2663](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2646-L2663) `LoanRepayment.get_remarks`

---

<a id="l-repay-170"></a>

### L-REPAY-170 · Which account receives the money

`posting` · trigger `called-by: get_gl_map` · applies to Loan Repayment · confidence high

Charges Waiver has none. Cash-type repayments use `payroll_payable_account` when repaid from salary, else `payment_account`. Other types read the mapped loan product account (waiver, loan, security deposit, subsidy or income account).

**Refused when**

- Refused when no account is found.

**Evidence** [loan_repayment.py L2587–2630](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2587-L2630) `LoanRepayment.get_payment_account`

---

<a id="l-repay-171"></a>

### L-REPAY-171 · No prepayment during moratorium

`validation` · trigger `validate` · applies to Loan Repayment · confidence high

Advance and Pre Payments are refused while the value date is not after the Active schedule's `moratorium_end_date`.

**Refused when**

- Refused during the moratorium.

**Evidence** [loan_repayment.py L2729–2747](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2729-L2747) `LoanRepayment.no_repayments_during_moratorium`

---

<a id="l-repay-172"></a>

### L-REPAY-172 · Ledger remarks text of a repayment

`defaulting` · trigger `called-by:LoanRepayment ledger entry construction` · applies to Loan Repayment · confidence high

The remarks put on the ledger lines of a repayment are chosen in this order. If the user entered manual remarks (`manual_remarks`), they are used. Otherwise, if the repayment has a security shortfall amount (`shortfall_amount`) and the amount paid (`amount_paid`) is strictly greater than it, the text says it is a shortfall repayment of that amount and also a repayment against the loan. If there is a shortfall amount and the amount paid is not greater, the text says it is a shortfall repayment of that amount against the loan. In every other case it says it is a repayment against the loan. When a reference number (`reference_number`) is present it is appended to whichever text was chosen, including manual remarks.

**Edge cases**

- A zero `shortfall_amount` counts as no shortfall.

**Evidence** [loan_repayment.py L2646–2663](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2646-L2663) `LoanRepayment.get_remarks`; [loan_repayment.py L2540–2540](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2540-L2540) `LoanRepayment.add_gl_entry`

---

<a id="l-repay-173"></a>

### L-REPAY-173 · Collection offset sequence is read from the Loan Product, then the Company

`defaulting` · trigger `called-by:LoanRepayment.allocate_amount_against_demands` · applies to Loan Repayment · confidence high

The allocation code asks for one of four collection offset sequences by name: standard asset, sub-standard asset, written-off asset, or settlement collection. The matching field on the repayment's Loan Product is read first (cached). If that is empty, the same-named field on the repayment's Company is read. If both are empty, the operation is refused.

**Settings**

- Loan Product and Company: `collection_offset_sequence_for_standard_asset`, `collection_offset_sequence_for_sub_standard_asset`, `collection_offset_sequence_for_written_off_asset`, `collection_offset_sequence_for_settlement_collection`; the Loan Product value wins.

**Refused when**

- Neither the Loan Product nor the Company has the requested offset sequence: the user is told to set it in one of the two.

**Evidence** [loan_repayment.py L2665–2681](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2665-L2681) `LoanRepayment.get_allocation_order`; [loan_repayment.py L1921–1944](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1921-L1944) `LoanRepayment.allocate_amount_against_demands`

---

<a id="l-repay-174"></a>

### L-REPAY-174 · Cancelling a Full Settlement also cancels later waivers and the settlement write-off

`state` · trigger `on_cancel` · applies to Loan Repayment, Loan Write Off · confidence high

When a repayment of type "Full Settlement" is cancelled, the system finds every submitted Loan Repayment of the same loan with value date (`value_date`) on or after the settlement's value date and of type "Interest Waiver", "Penalty Waiver" or "Charges Waiver", and cancels them one by one in ascending value date order. For a Line of Credit loan only waivers of the same disbursement are taken. It then looks for one submitted Loan Write Off of the loan that is flagged as a settlement write-off (`is_settlement_write_off`) with value date on or after the settlement value date, and cancels it if found. Outside automated tests this work is queued to run after the current transaction commits, so it is not atomic with the cancellation of the settlement itself.

**Conditions**

- `repayment_type` is "Full Settlement" and the repayment is being cancelled.

**Edge cases**

- Only a single settlement write-off is cancelled even if more than one matches.
- The search does not exclude waivers that the settlement did not itself create.

**Porting notes**

- If the queued job fails, the settlement stays cancelled while its waivers and write-off remain submitted.

**Evidence** [loan_repayment.py L2683–2727](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2683-L2727) `LoanRepayment.cancel_linked_repayments_and_write_off`; [loan_repayment.py L755–761](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L755-L761) `LoanRepayment.on_cancel`

---

<a id="l-repay-175"></a>

### L-REPAY-175 · No Pre Payment or Advance Payment during a moratorium

`validation` · trigger `validate` · applies to Loan Repayment · confidence high

A repayment of type "Pre Payment" or "Advance Payment" is refused while the loan is in a moratorium. The moratorium end date (`moratorium_end_date`) is read from a submitted Loan Repayment Schedule of the loan with status "Active"; no disbursement filter is applied. The payment is blocked when that end date, taken as a date-time, is greater than or equal to the repayment's value date (`value_date`). Loans with no active schedule or no moratorium end date are not restricted, and other repayment types are not checked.

**Conditions**

- Runs during validate, but not for rows loaded through data import (validate returns early then).

**Refused when**

- A Pre Payment or Advance Payment whose value date is not after the moratorium end date is refused; the message shows the moratorium end date and the value date.

**Edge cases**

- Because the end date is compared as midnight, a value date on the end date itself with a later time of day is allowed.
- For a Line of Credit loan the schedule that supplies the date is whichever active schedule the query returns.

**Porting notes**

- The same date lookup is reused by the Loan Security Sale proceeds logic to choose a repayment type.

**Evidence** [loan_repayment.py L2729–2737](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2729-L2737) `LoanRepayment.no_repayments_during_moratorium`; [loan_repayment.py L2740–2747](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2740-L2747) `get_moratorium_end_date`; [loan_repayment.py L119–128](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L119-L128) `LoanRepayment.validate`; [loan_repayment.py L146–146](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L146-L146) `LoanRepayment.validate`

---

<a id="l-repay-176"></a>

### L-REPAY-176 · Moratorium end date lookup used to choose how sale proceeds are applied

`defaulting` · trigger `called-by:get_repayment_type` · applies to Loan Security Sale, Loan Repayment · confidence high

When proceeds of a security sale exceed the dues of a disbursement (both compared at 2 decimals), the system asks for the loan's current moratorium end date as of the proceeds date. If there is none, the repayment is raised as "Pre Payment". If there is one, the proceeds are raised as "Loan Closure" only when the amount is at least the closure payable less the Loan Product write-off amount (`write_off_amount`), and otherwise the operation is refused. When the amount does not exceed the dues it is a "Normal Repayment".

**Refused when**

- The loan is in a moratorium and the proceeds exceed the dues without closing the loan: the user is told to use a proceeds date after the moratorium ends.

**Evidence** [proceeds.py L80–105](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/proceeds.py#L80-L105) `SaleProceeds.get_repayment_type`; [loan_repayment.py L2740–2747](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2740-L2747) `get_moratorium_end_date`

---

<a id="l-repay-177"></a>

### L-REPAY-177 · Which Loan Demands count as unpaid, and their filters

`calculation` · trigger `called-by:get_amounts` · applies to Loan Demand, Loan Repayment · confidence high

The list of unpaid demands of a loan contains its submitted Loan Demands whose demand date (`demand_date`) is on or before the given date (today when none is given) and whose outstanding amount (`outstanding_amount`), rounded to the currency precision (system default, 2 if unset or zero), is greater than 0. Optional filters narrow by Loan Product, by demand type (ignored when the requested type is "Penalty"), by a list of charge codes matched against the demand subtype, by sales invoice, by demand subtype, by disbursement, and a row limit. Asking for subtype "Penalty" selects demands whose type and subtype are both either "Penalty" or "Additional Interest". Each row returned also carries the partner amount still unallocated, computed as partner share less partner share allocated.

**Settings**

- System default `currency_precision` (2 when not set) controls the rounding of the outstanding test.

**Edge cases**

- Demands with a negative or zero rounded outstanding amount are left out.
- A limit is applied by the database to the whole ordered result.

**Porting notes**

- Callers include the dues calculation, days-past-due processing and penal interest accrual.

**Evidence** [loan_repayment.py L2788–2855](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2788-L2855) `get_unpaid_demands`; [loan_repayment.py L2888–2904](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2888-L2904) `get_demand_query`

---

<a id="l-repay-178"></a>

### L-REPAY-178 · Order in which unpaid demands are returned

`calculation` · trigger `called-by:get_amounts` · applies to Loan Demand, Loan Repayment · confidence high

Unpaid demands are sorted ascending by demand date, then disbursement date, then repayment schedule row (`repayment_schedule_detail`), then demand type, then creation time, and only then by one last key: the invoice date when the requested demand subtype is "Charges", otherwise the demand subtype. Because creation time comes before the last key, subtype or invoice date only breaks ties between demands created at the same instant. Allocation of a payment walks demands in this order.

**Porting notes**

- The position of empty values in the ordering follows the database.

**Evidence** [loan_repayment.py L2806–2826](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2806-L2826) `get_unpaid_demands`

---

<a id="l-repay-179"></a>

### L-REPAY-179 · Pending amount per installment (installment-wise mode of the unpaid demand query)

`calculation` · trigger `called-by:calculate_penal_interest_for_loans` · applies to Loan Demand · confidence high

In installment-wise mode the query keeps only demands of type "EMI" that are linked to a repayment schedule row, and returns for each schedule row the sum of the outstanding amounts as the pending amount (`pending_amount`). When a row lock is requested, the matching demand rows are locked and the sums are added up in application code instead of in the database, because a lock cannot be combined with grouping. When not in installment-wise mode, a lock request simply locks the selected demand rows until the transaction ends.

**Edge cases**

- The per-row sum includes only demands that passed the earlier date and outstanding filters.

**Porting notes**

- A new implementation needs equivalent row locking to stop two payments allocating the same demand.

**Evidence** [loan_repayment.py L2853–2885](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2853-L2885) `get_unpaid_demands`; [loan_interest_accrual.py L658–658](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L658-L658) `calculate_penal_interest_for_loans`

---

<a id="l-repay-180"></a>

### L-REPAY-180 · Pending principal of a loan or of one Line of Credit disbursement

`calculation` · trigger `called-by:process_amount_for_loan` · applies to Loan, Loan Disbursement · confidence high

Pending principal is computed by the first matching case. (1) For a Line of Credit loan when a disbursement is named: the sum of disbursed amount less principal paid of that Loan Disbursement, 0 if nothing is found, without rounding. (2) Loan status "Cancelled": 0. (3) Status "Disbursed", "Closed", "Active", "Written Off" or "Settled" on a loan that is not Line of Credit: total payment plus debit adjustments less credit adjustments less principal paid less total interest payable. (4) Every other case, including a Line of Credit loan without a disbursement: disbursed amount plus debit adjustments less credit adjustments less principal paid. Cases 3 and 4 treat missing values as 0 and round to the currency precision (2 if unset).

**Edge cases**

- The result can be negative; nothing floors it at zero.
- A named disbursement is ignored for loans that are not Line of Credit.

**Porting notes**

- Also used by interest accrual, write-off, disbursement, security release, shortfall and the outstanding report.

**Formula**

case 3: total_payment + debit_adjustment_amount - credit_adjustment_amount - total_principal_paid - total_interest_payable; case 4: disbursed_amount + debit_adjustment_amount - credit_adjustment_amount - total_principal_paid

**Evidence** [loan_repayment.py L2907–2942](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2907-L2942) `get_pending_principal_amount`

---

<a id="l-repay-181"></a>

### L-REPAY-181 · Repayment type decides which demands are collected

`defaulting` · trigger `called-by:get_amounts` · applies to Loan Repayment · confidence high

The repayment type narrows the demands considered. "Interest Waiver", "Interest Capitalization" and "Interest Carry Forward" take EMI demands of subtype Interest. "Penalty Waiver" and "Penalty Capitalization" take Penalty demands. "Charges Waiver", "Charge Payment" and "Charges Capitalization" take Charges demands. "Advance Payment" takes all EMI demands. Every other type, or no type, takes all unpaid demands.

**Evidence** [loan_repayment.py L2949–2964](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2949-L2964) `get_demand_type`

---

<a id="l-repay-182"></a>

### L-REPAY-182 · Loading the dues of a loan for a repayment date

`calculation` · trigger `called-by:calculate_amounts` · applies to Loan Repayment · confidence high

To work out dues, the system loads the Loan (with a row lock if the caller asks), collects its unpaid demands as of the given date using the demand type and subtype implied by the repayment type, the selected charge codes and the selected disbursement, and then computes the summary amounts from them with the loan status. One exception applies: when the demands wanted are interest demands and the loan is not a term loan, the demand type filter is dropped, because interest of a demand loan may be a "Normal" demand or, if it came from data import, an "EMI" demand. When loan details are requested the loan record is returned together with the amounts.

**Evidence** [loan_repayment.py L2967–3007](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2967-L3007) `get_amounts`

---

<a id="l-repay-183"></a>

### L-REPAY-183 · Dues buckets built from unpaid demands

`calculation` · trigger `called-by:get_amounts` · applies to Loan Repayment · confidence high

The outstanding amount of each unpaid demand is added to one bucket. Demand subtype "Interest" goes to interest (`interest_amount`), subtype "Principal" to payable principal, subtypes "Penalty" and "Additional Interest" to penalty, and any other demand whose type is "Charges" to charges (`total_charges_payable`). A demand matching none of these is not counted. The payable amount (`payable_amount`) is principal plus interest plus penalty plus charges. Each bucket and the total are rounded to the currency precision (2 if unset), each rounded separately from the unrounded sums. The demand list itself is returned as `unpaid_demands`.

**Formula**

payable_amount = round(principal + interest + penalty + charges)

**Evidence** [loan_repayment.py L3025–3047](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3025-L3047) `process_amount_for_loan`; [loan_repayment.py L3087–3101](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3087-L3101) `process_amount_for_loan`

---

<a id="l-repay-184"></a>

### L-REPAY-184 · Other figures reported with the dues

`calculation` · trigger `called-by:get_amounts` · applies to Loan Repayment · confidence high

With the dues the system also reports: the pending principal of the loan or disbursement; the written-off amount (`written_off_amount`) and the excess amount already held (`excess_amount_paid`) of the Loan; and the due date (`due_date`), which is the last interest demand date on or before the given date, or a disbursement date when there is no interest demand. All numbers are rounded to the currency precision (2 if unset).

**Evidence** [loan_repayment.py L3032–3059](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3032-L3059) `process_amount_for_loan`; [loan_repayment.py L3087–3101](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3087-L3101) `process_amount_for_loan`; [loan_repayment.py L3403–3410](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3403-L3410) `get_last_demand_date`

---

<a id="l-repay-185"></a>

### L-REPAY-185 · Unbooked interest is included in dues unless the loan is Closed or Settled

`calculation` · trigger `called-by:get_amounts` · applies to Loan Repayment · confidence high

Unbooked interest, meaning interest accrued but not yet demanded, is calculated as of the loan's freeze date (`freeze_date`) if it has one, otherwise as of the given date, counting from the last interest demand date and limited to the selected disbursement. It is not calculated for loans with status "Closed" or "Settled", where it stays 0. It is rounded to the currency precision (2 if unset) and reported separately; it is not part of `payable_amount` at this stage.

**Edge cases**

- The freeze date replaces the given date even when the freeze date is later than the given date.

**Evidence** [loan_repayment.py L3049–3059](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3049-L3059) `process_amount_for_loan`; [loan_repayment.py L3092–3095](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3092-L3095) `process_amount_for_loan`

**Tests cited** `TestLoanRepayment.test_loc_loan_unbooked_interest`

---

<a id="l-repay-186"></a>

### L-REPAY-186 · Estimate of interest and penalty not yet accrued for a later date

`calculation` · trigger `called-by:get_amounts` · applies to Loan Repayment · confidence high

Estimates are made only when the last Normal Interest accrual dated before the given date falls on an earlier calendar day than the given date, and the caller did not ask for row locks. Unaccrued interest (`unaccrued_interest`) is estimated by the interest accrual routine up to the day before the given date, or up to the given date itself for "Loan Closure", and rounded to the currency precision. Unbooked penalty (`unbooked_penalty`) is estimated by the penal interest routine always up to the day before the given date and is not rounded here. A loan freeze date replaces both cut-off dates. In all other cases both values stay 0.

**Conditions**

- A previous Normal Interest accrual exists before the given date (no accrual at all means no estimate).
- `for_update` is false, so a repayment being validated or submitted with locks does not include these estimates.

**Edge cases**

- A repayment computed with locks can therefore see smaller closure dues than the on-screen preview.

**Evidence** [loan_repayment.py L3061–3085](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3061-L3085) `process_amount_for_loan`; [loan_repayment.py L3416–3434](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3416-L3434) `get_latest_accrual_date`; [loan_repayment.py L3307–3309](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3307-L3309) `init_amounts`

---

<a id="l-repay-187"></a>

### L-REPAY-187 · Previewing dues of a demand loan for a later date books an interest accrual

`posting` · trigger `called-by:process_amount_for_loan` · applies to Loan, Loan Interest Accrual · confidence high

For a loan that is not a term loan, the routine used to estimate unaccrued interest does not honour the estimate-only flag (`is_future_accrual`). When there is at least one day between the last accrual date and the cut-off date and the interest is positive, it creates and submits a real Loan Interest Accrual of type "Normal Interest" on the loan's pending principal at the loan rate. The amount returned as unaccrued interest is nevertheless 0 (nothing when there are no days, which is rounded to 0). Term loans only add up the estimate per schedule and create nothing.

**Conditions**

- Conditions of the estimate rule above hold and the loan has `is_term_loan` unset.

**Edge cases**

- A read-only looking preview changes data for demand loans.

**Porting notes**

- Decide explicitly whether to reproduce this side effect; a clean estimate should not write.

**Open questions**

- Whether the write is intended cannot be told from the code.

**Evidence** [loan_interest_accrual.py L383–435](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L383-L435) `calculate_accrual_amount_for_loans`; [loan_interest_accrual.py L564–587](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L564-L587) `make_loan_interest_accrual_entry`; [loan_interest_accrual.py L492–509](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L492-L509) `process_loan_interest_accrual_per_schedule`; [loan_repayment.py L3066–3075](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3066-L3075) `process_amount_for_loan`

---

<a id="l-repay-188"></a>

### L-REPAY-188 · Bulk dues: permission, loaded data and rows returned

`permission` · trigger `api:get_bulk_due_details` · applies to Loan · confidence high

The externally callable bulk dues method takes a list of loans, a date and a `consolidated` switch (default off). An empty list returns an empty result. If any requested loan is missing from the list of loans the user may view, the whole call is refused. For each existing loan, when it is a Line of Credit loan and `consolidated` is off, one result row is produced per disbursement that has an active repayment schedule (a loan with none produces no row), using only that disbursement's demands. Otherwise one row is produced per loan with all its demands and no disbursement.

**Refused when**

- A requested loan is not visible to the user (or does not exist): the call is refused with a permission error.

**Edge cases**

- A switch passed as any non-empty text counts as on.

**Porting notes**

- The Loan Partner payout report calls this method and keys the result by loan, so with a Line of Credit loan only the last disbursement row survives.

**Evidence** [loan_repayment.py L3104–3151](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3104-L3151) `get_bulk_due_details`; [loan_repayment.py L3174–3213](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3174-L3213) `get_bulk_due_details`; [utils.py L57–69](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/utils.py#L57-L69) `get_disbursement_map`

**Tests cited** `TestLoanRepaymentClosureAndWaivers.test_get_bulk_due_details`

---

<a id="l-repay-189"></a>

### L-REPAY-189 · Bulk dues: demand selection

`calculation` · trigger `called-by:get_bulk_due_details` · applies to Loan Demand · confidence high

The bulk calculation reads in one query all submitted demands of the requested loans with demand date on or before the given date and outstanding amount, rounded to the currency precision (2 if unset), above 0. No ordering is applied, and no demand type filter is applied.

**Evidence** [loan_repayment.py L3216–3228](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3216-L3228) `get_all_demands`; [loan_repayment.py L2888–2904](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2888-L2904) `get_demand_query`

---

<a id="l-repay-190"></a>

### L-REPAY-190 · Bulk dues: buckets and fields per row, and differences from the single-loan figures

`calculation` · trigger `called-by:get_bulk_due_details` · applies to Loan · confidence high

Each bulk row is built from the same buckets as the single-loan calculation (interest, principal, penalty including additional interest, charges) and carries the loan, disbursement, pending principal, payable amount, unbooked interest, written-off amount, demands, last demand date, excess paid and available security deposit. Amounts are rounded to the currency precision (2 if unset), except total charges which is left unrounded. No estimate of unaccrued interest or unbooked penalty is made, so both stay 0. The loan query does not read the excess-paid or freeze-date columns, so `excess_amount_paid` is always 0 here.

**Edge cases**

- A loan frozen for accrual is not treated differently in the bulk figures.
- Status Closed or Settled does not suppress unbooked interest here.

**Evidence** [utils.py L98–142](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/utils.py#L98-L142) `process_amount_for_bulk_loans`; [loan_repayment.py L3120–3139](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3120-L3139) `get_bulk_due_details`; [loan_repayment.py L3300–3313](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3300-L3313) `init_amounts`

---

<a id="l-repay-191"></a>

### L-REPAY-191 · Bulk dues: security deposit, unbooked interest and last demand date lookup

`calculation` · trigger `called-by:get_bulk_due_details` · applies to Loan, Loan Security Deposit · confidence high

Available security deposit per loan is the sum of `available_amount` over its Loan Security Deposit records, 0 when there are none; no document status filter is applied. Unbooked interest and last demand date are looked up per loan. For a Line of Credit row in non-consolidated mode, unbooked interest is looked up by the pair of loan and disbursement although the source map is keyed by loan only, so it is always 0. The last demand date is the loan-wide one, shared by all disbursement rows, and pending principal is taken from the pair of loan and disbursement.

**Edge cases**

- The single-loan calculation does report unbooked interest per disbursement, so the two figures differ for Line of Credit loans.

**Evidence** [loan_repayment.py L3141–3193](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3141-L3193) `get_bulk_due_details`; [loan_repayment.py L3542–3543](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3542-L3543) `get_unbooked_interest_for_bulk_loans`

---

<a id="l-repay-192"></a>

### L-REPAY-192 · Unbooked interest for many loans at once

`calculation` · trigger `called-by:get_bulk_due_details` · applies to Loan Interest Accrual, Loan Demand · confidence high

For each loan the latest submitted demand of subtype "Interest" dated on or before the given date is found. Unbooked interest is the sum of submitted, non-imported "Normal Interest" accruals of the loan with posting date on or after that demand date and strictly before the given date. A loan with no interest demand gets no figure (treated as 0), even if it has accruals. Partial pre-paid interest demands are not excluded from the latest-date search and nothing is subtracted for them, and the result is not rounded here.

**Edge cases**

- Imported accruals are skipped because an imported demand already covers them.

**Evidence** [loan_repayment.py L3506–3543](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3506-L3543) `get_unbooked_interest_for_bulk_loans`

---

<a id="l-repay-193"></a>

### L-REPAY-193 · Pending principal for many loans at once

`calculation` · trigger `called-by:get_bulk_due_details` · applies to Loan, Loan Disbursement · confidence high

In bulk mode a Line of Credit loan that is not consolidated gets, per active-schedule disbursement, disbursed amount less principal paid, unrounded. Otherwise the status rules apply per loan: "Cancelled" gives 0; "Disbursed", "Closed", "Active" or "Written Off" gives total payment plus debit adjustments less credit adjustments less principal paid less total interest payable; any other status gives disbursed amount plus debit less credit less principal paid. The last two are rounded to the currency precision (2 if unset). Unlike the single-loan function, "Settled" is not in the second group and a consolidated Line of Credit loan goes through these status rules.

**Edge cases**

- A disbursement named by an active schedule but not found among the loan's disbursements raises an unhandled lookup error.

**Porting notes**

- For Settled loans and consolidated Line of Credit loans the bulk and single figures can differ.

**Formula**

status group: total_payment + debit_adjustment_amount - credit_adjustment_amount - total_principal_paid - total_interest_payable

**Evidence** [utils.py L7–54](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/utils.py#L7-L54) `get_pending_principal_amount_for_loans`

---

<a id="l-repay-194"></a>

### L-REPAY-194 · Active disbursements per loan

`defaulting` · trigger `called-by:get_bulk_due_details` · applies to Loan Repayment Schedule · confidence high

The disbursements listed for a loan in bulk dues are those named on its Loan Repayment Schedules whose status is "Active", one entry per schedule. The query filters by loan and status only.

**Evidence** [utils.py L57–69](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/utils.py#L57-L69) `get_disbursement_map`

---

<a id="l-repay-195"></a>

### L-REPAY-195 · Last interest demand date for many loans

`calculation` · trigger `called-by:get_bulk_due_details` · applies to Loan Demand · confidence high

The last demand date map holds, per loan, the latest demand date of submitted demands of the given subtype (default "Interest") on or before the given date. Loans without such a demand are absent. Unlike the single-loan lookup it does not exclude partial pre-paid interest demands, does not split by disbursement and has no fallback to a disbursement date. An empty loan list returns an empty map.

**Porting notes**

- Also used by the demand-generation logic to find the start of undemanded interest.

**Evidence** [utils.py L72–95](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/utils.py#L72-L95) `get_last_demand_date_map`

---

<a id="l-repay-196"></a>

### L-REPAY-196 · Unused helpers for latest demand and accrual dates

`data-model` · trigger `called-by:no caller found in the application` · applies to Loan Demand, Loan Interest Accrual · confidence medium

The package utility module also defines a latest-demand-date lookup (latest submitted demand of a subtype, default "Interest", on or before a date, optionally for one loan) and a latest-accrual-date lookup (latest submitted accrual of a type, default "Interest", strictly after a date, across all loans). A search of the application found no caller of either; the dues logic uses the similarly named functions of the repayment module, which behave differently.

**Evidence** [utils.py L145–163](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/utils.py#L145-L163) `get_last_demand_date`; [utils.py L166–181](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/utils.py#L166-L181) `get_latest_accrual_date`

---

<a id="l-repay-197"></a>

### L-REPAY-197 · Dues preview method: access check and result shape

`permission` · trigger `api:calculate_amounts` · applies to Loan Repayment · confidence high

The externally callable dues calculation first requires read permission on the named Loan and refuses otherwise. It starts from a zero-filled set of amounts, computes dues for the date, repayment type, charge codes and disbursement given, and adds the available security deposit (sum of `available_amount` of the loan's Loan Security Deposit records, 0 if none). It returns the amounts alone, or the amounts together with the loan record when `with_loan_details` is set.

**Refused when**

- The user lacks read permission on the loan: a permission error is raised by the framework check.

**Porting notes**

- Callers include the Loan Restructure form and server logic, Loan Adjustment, Collection Case, security sale, installment skip, the portal/API and repayment repost.

**Evidence** [loan_repayment.py L3231–3273](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3231-L3273) `calculate_amounts`; [loan_repayment.py L3294–3297](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3294-L3297) `calculate_amounts`; [loan_repayment.py L3300–3313](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3300-L3313) `init_amounts`

---

<a id="l-repay-198"></a>

### L-REPAY-198 · Closure and settlement totals in the dues preview

`calculation` · trigger `called-by:calculate_amounts` · applies to Loan Repayment · confidence high

For repayment types "Loan Closure", "Full Settlement" and "Write Off Settlement" the dues are restated. Payable principal becomes the whole pending principal. For "Loan Closure" interest becomes demanded interest plus unbooked interest plus unaccrued interest; for the two settlement types it stays the demanded interest only. For all three, unbooked penalty is added to penalty. Payable amount becomes principal plus interest plus penalty plus charges, with no further rounding.

**Formula**

payable = pending_principal + interest + (penalty + unbooked_penalty) + charges

**Evidence** [loan_repayment.py L3275–3292](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3275-L3292) `calculate_amounts`

---

<a id="l-repay-199"></a>

### L-REPAY-199 · Installment counters on the active schedule

`state` · trigger `called-by:LoanRepayment.enqueue_installment_count_update` · applies to Loan Repayment Schedule · confidence high

The counters are recomputed from all submitted EMI demands of the loan (one disbursement if given) that are linked to a schedule row, summed per schedule row and demand date. Each such group counts as raised (`total_installments_raised`); it is counted as paid (`total_installments_paid`) when its outstanding sum, rounded to the currency precision (2 if unset), is 0 or less, and as overdue (`total_installments_overdue`) otherwise. The three numbers are written to one submitted schedule with status "Active" for the loan (and disbursement). If there is no active schedule nothing is written.

**Edge cases**

- An installment not yet due but unpaid counts as overdue.
- Called without a disbursement on a multi-disbursement loan, the loan-wide counts are written to a single one of the active schedules.

**Porting notes**

- Triggered from repayment submit and cancel (queued after commit), demand creation and reversal, repost and a data patch.

**Evidence** [loan_repayment.py L3316–3376](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3316-L3376) `update_installment_counts`; [loan_repayment.py L1285–1294](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1285-L1294) `LoanRepayment.enqueue_installment_count_update`; [loan_demand.py L631–638](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L631-L638) `reverse_demands`

**Tests cited** `TestLoanRepaymentSchedule.test_installment_counts_after_reversing_demands`

---

<a id="l-repay-200"></a>

### L-REPAY-200 · Last demand date of a loan, with disbursement-date fallback

`calculation` · trigger `called-by:process_amount_for_loan` · applies to Loan Demand, Loan Disbursement · confidence high

The last demand date is the latest demand date of submitted demands of the loan with the wanted subtype (default "Interest") on or before the given date, ignoring partial pre-paid interest demands (`is_partial_pre_paid_interest` set), limited to a disbursement when given. If there is none, a disbursement date is used instead: among submitted disbursements dated on or before the given date, the earliest one for a Line of Credit loan and the latest one for any other loan. If there is no disbursement either, the result is empty.

**Porting notes**

- Also used by write-off and loan closure logic.

**Evidence** [loan_repayment.py L3379–3410](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3379-L3410) `get_last_demand_date`; [loan_interest_accrual.py L1180–1205](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1180-L1205) `get_last_disbursement_date`

---

<a id="l-repay-201"></a>

### L-REPAY-201 · Latest accrual date before a given date

`calculation` · trigger `called-by:process_amount_for_loan` · applies to Loan Interest Accrual · confidence high

The latest accrual date is the greatest posting date among submitted Loan Interest Accruals of the loan with the given interest type (default "Normal Interest") and posting date strictly before the given date, limited to a disbursement when given. It is empty when there is no such accrual.

**Evidence** [loan_repayment.py L3413–3434](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3413-L3434) `get_latest_accrual_date`

---

<a id="l-repay-202"></a>

### L-REPAY-202 · Unbooked interest of a loan

`calculation` · trigger `called-by:process_amount_for_loan` · applies to Loan Interest Accrual, Loan Demand · confidence high

Unbooked interest is the accrued interest since the last demand, rounded to the currency precision (2 if unset), less the interest already paid in advance through partial pre-paid interest demands dated after the last demand date. The result is not floored at 0, so it can be negative, and the difference is not re-rounded.

**Porting notes**

- Also used by loan closure and write-off logic.

**Formula**

unbooked = round(accrued since last demand) - partial pre-paid interest

**Evidence** [loan_repayment.py L3437–3448](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3437-L3448) `get_unbooked_interest`

---

<a id="l-repay-203"></a>

### L-REPAY-203 · Interest paid ahead through partial pre-paid demands

`calculation` · trigger `called-by:get_unbooked_interest` · applies to Loan Demand · confidence medium

This is the sum of the paid amounts (`paid_amount`) of submitted EMI Interest demands of the loan that are flagged as partial pre-paid interest and dated strictly after the last demand date, limited to a disbursement when given, 0 if none, rounded to the currency precision (2 if unset).

**Edge cases**

- With an empty last demand date the date comparison matches nothing in a standard database.

**Evidence** [loan_repayment.py L3451–3474](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3451-L3474) `get_partial_pre_paid_interest`

---

<a id="l-repay-204"></a>

### L-REPAY-204 · Accrued interest over a window

`calculation` · trigger `called-by:get_unbooked_interest` · applies to Loan Interest Accrual · confidence high

Accrued interest is the sum of `interest_amount` of submitted, non-imported Loan Interest Accruals of the loan with the given interest type (default "Normal Interest"), with posting date strictly before the given date and, when a last demand date is supplied, on or after that date; a disbursement filter applies when given. Missing sums become 0. Imported accruals are excluded because a matching imported demand already exists.

**Porting notes**

- Also used by undemanded interest booking and write-off recovery.

**Evidence** [loan_repayment.py L3477–3503](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3477-L3503) `get_accrued_interest`

---

<a id="l-repay-205"></a>

### L-REPAY-205 · Net amount paid on a loan

`calculation` · trigger `called-by:Loan Refund validation` · applies to Loan, Loan Refund · confidence high

Net paid amount is the Loan's total amount paid less its refund amount, 0 when the loan is not found or either is empty in the database sum.

**Evidence** [loan_repayment.py L3546–3555](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3546-L3555) `get_net_paid_amount`

---

<a id="l-repay-206"></a>

### L-REPAY-206 · Creating a repayment from a bank transaction: checks on the transaction and loan

`validation` · trigger `api:create_loan_repayment_bts` · applies to Bank Transaction, Loan Repayment · confidence high

This POST method requires write permission on the Bank Transaction. It refuses in this order when: the transaction deposit is 0 or less; its unallocated amount is 0 or less; the loan does not exist; the loan is not submitted; the loan's company differs from the company of the transaction's bank account; or the transaction already names a party (type and party both set) that is not the loan's applicant type and applicant.

**Refused when**

- Deposit not positive: repayments can only be created from a deposit.
- No unallocated amount: the transaction is already fully reconciled.
- The loan does not exist (reported as not found).
- The loan is not submitted.
- The loan belongs to a different company than the bank account.
- The transaction party is not the loan applicant.
- The user has no write permission on the Bank Transaction.

**Evidence** [loan_repayment.py L3570–3626](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3570-L3626) `create_loan_repayment_bts`

**Tests cited** `TestLoanRepayment.test_create_loan_repayment_from_bank_transaction`

---

<a id="l-repay-207"></a>

### L-REPAY-207 · Creating a repayment from a bank transaction: allowed type and reference checks

`validation` · trigger `api:create_loan_repayment_bts` · applies to Bank Transaction, Loan Repayment · confidence high

Eight repayment types can be created this way; they are the ones in the constant of bank reconciliation repayment types cited here, and waivers, capitalisations and adjustments are not among them. A "Charge Payment" is accepted only when the caller asks to edit the document before saving (`allow_edit`). A named disbursement must be a submitted disbursement of this loan. A named mode of payment must exist. A named cost center must belong to the loan's company. A reference number may not be longer than 140 characters. The posting and reference dates must be parseable.

**Steps**

1. Allowed: Normal Repayment; Advance Payment; Pre Payment
2. Allowed: Loan Closure; Partial Settlement; Full Settlement
3. Allowed: Write Off Recovery; Charge Payment

**Refused when**

- Repayment type outside the allowed list.
- "Charge Payment" without the edit option, because the charges must be selected.
- Disbursement not a submitted disbursement of the loan.
- Mode of Payment does not exist.
- Cost Center belongs to another company.
- Reference Number longer than 140 characters.
- Posting or reference date is not a valid date.

**Evidence** [loan_repayment.py L3558–3567](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3558-L3567) `<module>`; [loan_repayment.py L3628–3660](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3628-L3660) `create_loan_repayment_bts`

---

<a id="l-repay-208"></a>

### L-REPAY-208 · Creating a repayment from a bank transaction: defaults, submission and reconciliation

`automation` · trigger `api:create_loan_repayment_bts` · applies to Bank Transaction, Loan Repayment · confidence high

The new Loan Repayment takes loan, applicant type, applicant, loan product and company from the Loan; posting date is now; value date is the supplied posting date, else the transaction date; the amount paid is the whole unallocated amount of the transaction; the reference number is the supplied one, else the transaction's; the reference date is the supplied one, else the transaction date; the bank account is the transaction's and the payment account is that bank account's ledger account; disbursement, mode of payment and cost center are as supplied. With `allow_edit` the unsaved document is returned and nothing else happens. Otherwise it is inserted and submitted, the loan applicant is written to the transaction as party if it had no party, and the standard bank reconciliation is called to match the repayment for its amount as a newly created voucher.

**Edge cases**

- A transaction with a party type but no party is overwritten with the applicant.

**Porting notes**

- Reconciliation logic itself belongs to the accounting application.

**Evidence** [loan_repayment.py L3597–3599](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3597-L3599) `create_loan_repayment_bts`; [loan_repayment.py L3656–3705](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3656-L3705) `create_loan_repayment_bts`

**Tests cited** `TestLoanRepayment.test_create_loan_repayment_from_bank_transaction`

---

<a id="l-repay-209"></a>

### L-REPAY-209 · Bank reconciliation screen: Loan Repayment voucher option

`integration` · trigger `client` · applies to Bank Transaction, Loan Repayment · confidence high

On the bank reconciliation screen, creating a Loan Repayment is offered only for transactions with a deposit above 0. The loan picker lists submitted loans of the screen's company whose status is not "Draft", "Sanctioned", "Closed" or "Settled", restricted to the party as applicant when party type and party are chosen. The type list is the server list without "Charge Payment", defaulting to "Normal Repayment", and the disbursement picker lists submitted disbursements of the chosen loan.

**Edge cases**

- The status restriction exists only in the browser; the server method does not check loan status.

**Evidence** [bank_reconciliation_tool.js L1–89](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/public/js/bank_reconciliation_tool.js#L1-L89) `<module>`; [loan_repayment.py L3628–3628](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3628-L3628) `create_loan_repayment_bts`

---

<a id="l-repay-210"></a>

### L-REPAY-210 · Bulk payment intake: permission, ordering and existence checks

`validation` · trigger `api:post_bulk_payments` · applies to Loan Repayment · confidence high

The externally callable POST method accepts a list of repayment rows and requires create permission on Loan Repayment. Rows are sorted by loan (`against_loan`) then value date. If any named loan does not exist, nothing is processed: the response status is set to 404 and a message listing the loans is returned instead of an exception. The same happens if any row carries a disbursement value that is not a submitted Loan Disbursement. Loans are checked for existence only, not for submission.

**Refused when**

- The user may not create Loan Repayments: the framework permission check refuses.
- Unknown loans: response 404 with the list, no processing.
- Disbursements missing or not submitted: response 404 with the list, no processing.

**Edge cases**

- A row with the disbursement key present but empty is treated as naming a missing disbursement.
- A row without loan or value date fails during sorting.

**Evidence** [loan_repayment.py L3708–3741](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3708-L3741) `post_bulk_payments`

**Tests cited** `TestLoanRepayment.test_bulk_payments`

---

<a id="l-repay-211"></a>

### L-REPAY-211 · Bulk payment batch is run in the background with a trace id

`automation` · trigger `api:post_bulk_payments` · applies to Loan Repayment · confidence high

After the checks, rows are grouped by loan and disbursement and a random 10-character trace id is made. In automated tests the batch runs immediately and nothing is returned. Otherwise it is queued as a background job and the caller gets the job id (`job_id`) and the trace id (`trace_id`).

**Evidence** [loan_repayment.py L3743–3755](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3743-L3755) `post_bulk_payments`

---

<a id="l-repay-212"></a>

### L-REPAY-212 · Grouping bulk payment rows

`calculation` · trigger `called-by:post_bulk_payments` · applies to Loan Repayment · confidence high

Rows are grouped first by loan and then by disbursement; a row with no disbursement key goes into an empty-string group. Within a group rows keep the order of the sorted input, so they are ascending by value date.

**Evidence** [loan_repayment.py L3761–3772](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3761-L3772) `group_by_loan_and_loan_disbursement`; [loan_repayment.py L3712–3713](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3712-L3713) `post_bulk_payments`

**Tests cited** `TestLoanRepayment.test_bulk_payments_for_multiple_disbursements`

---

<a id="l-repay-213"></a>

### L-REPAY-213 · Bulk batch: one logged, separately committed unit per loan and disbursement

`automation` · trigger `called-by:post_bulk_payments` · applies to Loan Repayment, Bulk Repayment Log · confidence high

For each loan and then each disbursement group, a Bulk Repayment Log is saved with loan, disbursement, time, the rows as text and the trace id, and committed. The group is then submitted. On success the log status is "Success". On any error the transaction is rolled back, undoing every repayment of that group, the log gets status "Failure", the error trace and, when known, the failing row (`failed_repayment`). The log is submitted and committed either way, so a failed group does not stop the other groups.

**Refused when**

- An error returned by the group submit is raised again inside the handler block, which rolls back the group and records the failure; the caller of the batch sees no exception.

**Edge cases**

- If the failure happens before a failing row is identified (for example while building the document), the variable holding the row is unset or left from the previous group, so the handler can itself fail or record the wrong row.

**Porting notes**

- Explicit commits make each group durable independently.

**Evidence** [loan_repayment.py L3776–3828](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3776-L3828) `bulk_repost`

**Tests cited** `TestLoanRepayment.test_bulk_repayment_logs`

---

<a id="l-repay-214"></a>

### L-REPAY-214 · Bulk batch: date window used for follow-up processing of a loan

`calculation` · trigger `called-by:bulk_repost` · applies to Loan Repayment · confidence high

For each loan the first date of the window (`from_date`) is the smallest first-row value date over its disbursement groups. The last date (`to_date`) is the smallest, not the largest, of the groups' last-row value dates. Dates of failed groups are included.

**Edge cases**

- With several disbursements, demands and accruals are processed only up to the earliest of the groups' latest payment dates.

**Open questions**

- Whether taking the minimum for the last date is intended.

**Evidence** [loan_repayment.py L3777–3794](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3777-L3794) `bulk_repost`

---

<a id="l-repay-215"></a>

### L-REPAY-215 · Bulk submit of one group stops at the first failing row

`automation` · trigger `called-by:bulk_repost` · applies to Loan Repayment · confidence high

Each row of a group is turned into a Loan Repayment document, flagged as coming from a bulk payment, linked to the bulk log and submitted in order. The first row whose submit raises an error ends the group and is returned together with the error; errors raised while building the document are not caught here. Because of the bulk flag, the repayment's own submit and cancel handlers return early, so demand allocation, loan totals and ledger posting are left to the repost that follows.

**Evidence** [loan_repayment.py L3834–3848](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3834-L3848) `loan_and_loan_disbursement_wise_submit`; [loan_repayment.py L216–217](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L216-L217) `LoanRepayment.on_submit`; [loan_repayment.py L798–799](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L798-L799) `LoanRepayment.on_cancel`

---

<a id="l-repay-216"></a>

### L-REPAY-216 · After a loan's bulk rows: demands, accruals and a repost

`automation` · trigger `called-by:bulk_repost` · applies to Loan, Loan Repayment Repost · confidence high

After all groups of a loan, and even if all of them failed, the system generates loan demands and interest accruals for the loan up to the window's last date, then creates and submits a Loan Repayment Repost for the whole loan with repost date equal to the first date, cancelling future accruals, demands and EMI demands, and commits. No disbursement is set on the repost. An error here is not caught, so it stops the processing of the remaining loans.

**Porting notes**

- A repost older than six months is itself queued by the repost submit method.

**Evidence** [loan_repayment.py L3851–3867](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3851-L3867) `post_bulk_submit_actions`; [loan_repayment.py L3830–3831](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3830-L3831) `bulk_repost`

---

<a id="l-repay-217"></a>

### L-REPAY-217 · Hourly creation of credit notes for charge waivers

`automation` · trigger `scheduler:hourly_long` · applies to Loan Repayment · confidence high

A scheduled job picks up to 500 submitted repayments of type "Charges Waiver" whose credit note is not yet generated (`is_invoice_generated` is 0), oldest first by creation. For each it creates the credit note for the waived charges, posts the related suspense entries with the amounts from that step, sets the flag without changing the modified time, and commits. A failure is logged and rolled back for that repayment only, which stays pending and is retried next hour.

**Porting notes**

- Because failed items are retried and ordered first, 500 permanently failing waivers would block newer ones.

**Evidence** [loan_repayment.py L3870–3904](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3870-L3904) `process_pending_credit_notes`; [hooks.py L255–262](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L255-L262) `<module>`

---

<a id="l-repay-218"></a>

### L-REPAY-218 · Repost document: fields, submitters and what it covers

`data-model` · trigger `api:submit` · applies to Loan Repayment Repost · confidence medium

A Loan Repayment Repost names a loan (mandatory), optionally a disbursement, and a repost date (mandatory): repayments on and after that date are posted again. It has two child tables, the repayments to repost and the repayments to cancel, and five switches, all off by default: clear demand allocation before repost, delete ledger entries, cancel future EMI demands, cancel future accruals and demands, and ignore on-cancel amount update. Its status is one of "Draft", "Queued", "In Process", "Completed" or "Cancelled", default "Draft". The listed permissions give it only to System Manager.

**Open questions**

- No use of the ignore on-cancel amount update switch was found in the repost code.

**Evidence** [loan_repayment_repost.json L40–135](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.json#L40-L135) `<module>`; [loan_repayment_repost.json L136–165](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.json#L136-L165) `<module>`; [loan_repayment_repost.py L37–48](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L37-L48) `LoanRepaymentRepost`

---

<a id="l-repay-219"></a>

### L-REPAY-219 · Repost validation runs three steps

`validation` · trigger `validate` · applies to Loan Repayment Repost · confidence high

When a repost is validated, the list of repayments to repost is rebuilt, the repost date is checked against the latest Normal Restructure, and the date is checked against penalty that was booked as single entries during a data migration, for the loan and disbursement. The migrated-penalty check refuses the date only when a system default records the date till which penalty was migrated, the repost date is on or before it, and a submitted "Penal Interest" accrual of the loan starts before the repost date and ends on or after it.

**Settings**

- System default `migrated_penalty_booked_till`; without it the check does nothing.

**Refused when**

- The repost date falls inside a penalty period booked as one entry while migrating: the user is told the date must be after the migrated-till date.

**Evidence** [loan_repayment_repost.py L51–54](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L51-L54) `LoanRepaymentRepost.validate`; [loan_interest_accrual.py L834–855](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L834-L855) `validate_date_after_migrated_penalty`

---

<a id="l-repay-220"></a>

### L-REPAY-220 · Repost date must be after the latest Normal Restructure

`validation` · trigger `validate` · applies to Loan Repayment Repost, Loan Restructure · confidence high

The latest approved, submitted "Normal Restructure" of the loan (by restructure date) is found. If there is one and the repost date is on or before its restructure date, the repost is refused, because payments made before a restructure cannot be posted again on the new schedule.

**Refused when**

- Repost date on or before the latest Normal Restructure date: the user is told the date must be later and which restructure it is.

**Evidence** [loan_repayment_repost.py L56–63](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L56-L63) `LoanRepaymentRepost.validate_repost_date_after_restructure`; [loan_repayment_repost.py L565–567](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L565-L567) `get_last_restructure`; [loan_repayment_repost.py L556–562](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L556-L562) `get_normal_restructures`

**Tests cited** `TestRepostAfterNormalRestructure.test_repost_counts_only_payments_after_restructure`

---

<a id="l-repay-221"></a>

### L-REPAY-221 · Which repayments a repost covers

`calculation` · trigger `validate` · applies to Loan Repayment Repost, Loan Repayment · confidence high

On every validation the list of repayments to repost is emptied and refilled with the submitted repayments of the loan whose value date is on or after the repost date, limited to the disbursement when one is set, ordered by value date descending and then creation descending. Each row stores the repayment and, as its posting date, the repayment's value date. All repayment types are included. The separate list of repayments to cancel is left as the user filled it.

**Edge cases**

- Manual changes to the list of repayments to repost are discarded.
- A repayment listed for cancellation that is not in the covered list is not cancelled.

**Evidence** [loan_repayment_repost.py L65–86](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L65-L86) `LoanRepaymentRepost.get_repayment_entries`

---

<a id="l-repay-222"></a>

### L-REPAY-222 · Submitting a repost: one at a time, long ranges go to the background

`state` · trigger `api:submit` · applies to Loan Repayment Repost · confidence high

On submit the stored status is read with a row lock and the submit is refused if it is already "Queued" or "In Process". Outside automated tests, if the repost date is earlier than 6 months before today, the user is informed, the status is set to "Queued" and the actual submission is queued on the long queue with a 36000 second time limit, to start after commit. Otherwise the status is set to "In Process" and the document is submitted at once.

**Refused when**

- The repost is already queued or in process: the user is told to wait for it to finish.

**Porting notes**

- A repost created automatically for a back-dated repayment enqueues the background worker directly and therefore bypasses this check.

**Evidence** [loan_repayment_repost.py L88–118](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L88-L118) `LoanRepaymentRepost.submit`

---

<a id="l-repay-223"></a>

### L-REPAY-223 · Automatic repost for a back-dated repayment

`automation` · trigger `called-by:LoanRepayment.on_submit` · applies to Loan Repayment, Loan Repayment Repost · confidence high

When a submitted repayment is back-dated and is not a write-off waiver, a Loan Repayment Repost is created for its loan and disbursement with repost date equal to its value date and both switches for cancelling future demands and accruals on. In tests it is submitted directly; otherwise its status is set to "Queued" and a deduplicated background job runs it after commit.

**Evidence** [loan_repayment.py L391–399](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L391-L399) `LoanRepayment.on_submit`; [loan_repayment.py L403–428](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L403-L428) `LoanRepayment.create_repost`

---

<a id="l-repay-224"></a>

### L-REPAY-224 · Repost screen is locked while queued or running

`state` · trigger `client` · applies to Loan Repayment Repost · confidence high

On the repost form, when the status is "Queued" or "In Process", saving and the primary action are removed, the form is read-only and a banner says the repost is being processed in the background. The list view shows the status as the indicator, treating an empty status as "Draft".

**Evidence** [loan_repayment_repost.js L4–21](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.js#L4-L21) `<module>`; [loan_repayment_repost_list.js L1–15](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost_list.js#L1-L15) `<module>`

---

<a id="l-repay-225"></a>

### L-REPAY-225 · Background submission of a repost and failure reset

`automation` · trigger `called-by:LoanRepaymentRepost.submit` · applies to Loan Repayment Repost · confidence high

The background worker loads the repost and submits it. If that raises, the transaction is rolled back. If the repost is nevertheless already submitted (for example a duplicate job ran it), the worker returns silently. Otherwise the status is set back to "Draft", a comment with the error trace is added, this is committed and the error is raised again.

**Evidence** [loan_repayment_repost.py L587–603](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L587-L603) `process_loan_repayment_repost`

---

<a id="l-repay-226"></a>

### L-REPAY-226 · Repost execution order

`automation` · trigger `on_submit` · applies to Loan Repayment Repost · confidence high

Submitting a repost raises the per-transaction database write limit to four times its current value, sets status "In Process", optionally clears demand allocation, reverses the covered repayments, cancels future demands and accruals (with the repost flag on, which suppresses screen notifications), replays the repayments, queues ledger reconsolidation and sets status "Completed". Apart from the reconsolidation job everything runs in one transaction.

**Porting notes**

- The limit is multiplied each time on the same database connection, so it compounds within a long-lived process.

**Evidence** [loan_repayment_repost.py L120–144](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L120-L144) `LoanRepaymentRepost.on_submit`

---

<a id="l-repay-227"></a>

### L-REPAY-227 · Cancelling a repost only changes its status

`state` · trigger `on_cancel` · applies to Loan Repayment Repost · confidence high

Cancelling a Loan Repayment Repost sets its status to "Cancelled". Nothing that the repost did is undone.

**Evidence** [loan_repayment_repost.py L167–168](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L167-L168) `LoanRepaymentRepost.on_cancel`

---

<a id="l-repay-228"></a>

### L-REPAY-228 · Queueing GL reconsolidation after a repost

`automation` · trigger `called-by:LoanRepaymentRepost.on_submit` · applies to Loan Repayment Repost · confidence high

If the loan has a company and that Company has a GL consolidation start date (`loan_gl_consolidation_start_date`), a long-queue job is queued after commit with the loan, company, repost date and start date. Otherwise nothing happens. No de-duplication is applied, because the consolidation is idempotent per loan and month.

**Settings**

- Company `loan_gl_consolidation_start_date` switches the step on.

**Evidence** [loan_repayment_repost.py L146–165](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L146-L165) `LoanRepaymentRepost.reconsolidate_gl`

---

<a id="l-repay-229"></a>

### L-REPAY-229 · Month-by-month reconsolidation of a loan

`posting` · trigger `called-by:LoanRepaymentRepost.reconsolidate_gl` · applies to Process Loan Accounting · confidence high

Starting at the month end of the later of the repost date and the first day of the consolidation start month, the job runs the loan consolidation for every month end up to the current month end and commits after each month. For each month the consolidation routine does nothing unless loan accounting and consolidation are enabled for the company and there is deferred or reversal-pending data; otherwise it locks the loan and creates and submits a Process Loan Accounting document for that month, posting only the difference.

**Porting notes**

- A failure in a later month keeps the earlier months committed.

**Evidence** [loan_repayment_repost.py L606–618](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L606-L618) `reconsolidate_gl_for_loan`; [process_loan_accounting.py L416–447](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_accounting/process_loan_accounting.py#L416-L447) `run_consolidation_for_loan`

---

<a id="l-repay-230"></a>

### L-REPAY-230 · Repost cancels future demands and accruals according to two switches

`posting` · trigger `called-by:LoanRepaymentRepost.on_submit` · applies to Loan Repayment Repost, Loan Demand, Loan Interest Accrual · confidence high

With "cancel future EMI demands" on, submitted EMI demands dated on or after the repost date are cancelled. With "cancel future accruals and demands" on, submitted interest accruals posted on or after the repost date are cancelled, then Penalty and Additional Interest demands, then demands of type "Normal" that are marked imported, all from the repost date. Every call is limited to the repost's disbursement when one is set. With both switches off nothing is cancelled here.

**Edge cases**

- The dates are compared from midnight of the repost date, so same-day records are cancelled.
- Interest demands made for old demand-loan accruals are cancelled so that re-accrual demands the interest again.

**Evidence** [loan_repayment_repost.py L170–198](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L170-L198) `LoanRepaymentRepost.cancel_demands`; [loan_demand.py L580–612](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L580-L612) `reverse_demands`; [loan_interest_accrual.py L1366–1390](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1366-L1390) `reverse_loan_interest_accruals`

---

<a id="l-repay-231"></a>

### L-REPAY-231 · Optional reset of demand allocation before a repost

`state` · trigger `called-by:LoanRepaymentRepost.on_submit` · applies to Loan Repayment Repost, Loan Demand · confidence high

When "clear demand allocation before repost" is on, the demands referenced by the detail rows of all covered repayments are reset directly in the database: paid amount 0, waived amount 0 and outstanding amount equal to the demand amount. The demand amount is looked up only for submitted demands of this loan, so any other referenced demand gets outstanding 0. All allocation detail rows of those repayments are then deleted.

**Edge cases**

- Because the detail rows are gone, the reversal step that follows cannot take amounts off these demands again.
- A cancelled demand referenced by a repayment is rewritten too.
- The partner share already allocated on the demand is not reset.

**Evidence** [loan_repayment_repost.py L200–241](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L200-L241) `LoanRepaymentRepost.clear_demand_allocation`; [loan_repayment_repost.py L128–129](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L128-L129) `LoanRepaymentRepost.on_submit`

---

<a id="l-repay-232"></a>

### L-REPAY-232 · Reversing covered repayments: real cancellation or in-place reversal

`posting` · trigger `called-by:LoanRepaymentRepost.on_submit` · applies to Loan Repayment Repost, Loan Repayment · confidence high

Covered repayments are handled newest first. One that is listed in the entries to cancel is truly cancelled, with link checks ignored and flagged as coming from a repost. Any other stays submitted: in memory it is treated as cancelled, its demand allocations are reversed, a security deposit adjustment is returned to the deposit, and for "Advance Payment" and "Pre Payment" the loan restructure it created is cancelled.

**Evidence** [loan_repayment_repost.py L243–260](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L243-L260) `LoanRepaymentRepost.trigger_on_cancel_events`; [loan_repayment.py L1696–1711](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1696-L1711) `LoanRepayment.update_security_deposit_amount`; [loan_repayment.py L850–856](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L850-L856) `LoanRepayment.cancel_loan_restructure`

---

<a id="l-repay-233"></a>

### L-REPAY-233 · Ledger entries of a reposted repayment are reversed or deleted

`posting` · trigger `called-by:LoanRepaymentRepost.trigger_on_cancel_events` · applies to Loan Repayment Repost, Loan Repayment · confidence high

For each repayment that is not being cancelled, if "delete ledger entries" is on, all general ledger rows of that voucher are removed with a direct database delete. If it is off, the normal ledger reversal of the repayment is posted.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | reverse of original entries | reverse of original entries | original amounts | deletion variant leaves no trace of the original rows |

**Evidence** [loan_repayment_repost.py L262–269](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L262-L269) `LoanRepaymentRepost.trigger_on_cancel_events`

**Tests cited** `TestLoanRepaymentRepost.test_gl_entries_after_loan_repayment_repost`

---

<a id="l-repay-234"></a>

### L-REPAY-234 · Reopening loan and schedule when a reposted repayment had closed them

`state` · trigger `called-by:LoanRepaymentRepost.trigger_on_cancel_events` · applies to Loan, Loan Repayment Schedule · confidence high

For a reposted (not cancelled) repayment whose pending principal is above 0 and whose principal paid is at least that pending principal: unless its type is "Write Off Recovery", "Write Off Settlement" or "Full Settlement", the Loan status is set to "Disbursed" and the closure date cleared. In all these cases the repayment schedule of status "Closed" is set back to "Active", and for a disbursement the Loan Disbursement status is set back to "Submitted".

**Evidence** [loan_repayment_repost.py L271–285](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L271-L285) `LoanRepaymentRepost.trigger_on_cancel_events`; [loan_repayment.py L1415–1434](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1415-L1434) `LoanRepayment.update_repayment_schedule_status`

---

<a id="l-repay-235"></a>

### L-REPAY-235 · Loan totals are rewound to the position before the repost date

`calculation` · trigger `called-by:LoanRepaymentRepost.trigger_on_cancel_events` · applies to Loan, Loan Disbursement · confidence high

While reversing, the Loan's principal paid and amount paid are set to the sums over submitted repayments of the loan with value date strictly before the repost date, excluding repayments tagged with a Normal Restructure, minus the totals that those restructures carried away; excess amount paid is set to 0. For the repost's disbursement, or else the disbursement of the repayment just processed, the disbursement's principal paid is set to the sum of principal paid before the repost date (no restructure exclusion). This is recomputed once per covered repayment, so nothing is rewound when there are none.

**Evidence** [loan_repayment_repost.py L287–332](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L287-L332) `LoanRepaymentRepost.trigger_on_cancel_events`

---

<a id="l-repay-236"></a>

### L-REPAY-236 · Amounts carried away by Normal Restructures

`calculation` · trigger `called-by:LoanRepaymentRepost.trigger_on_cancel_events` · applies to Loan Restructure · confidence high

The restructured totals are the sums of principal paid and amount paid recorded on all approved, submitted Normal Restructures of the loan. Repayments linked to any of those restructures (empty link treated as none) are excluded from repayment sums, because a restructure moves what it saw into the new loan amount and resets the loan totals.

**Evidence** [loan_repayment_repost.py L570–576](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L570-L576) `get_restructured_totals`; [loan_repayment_repost.py L579–584](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L579-L584) `exclude_restructure_entries`; [loan_repayment_repost.py L556–562](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L556-L562) `get_normal_restructures`

---

<a id="l-repay-237"></a>

### L-REPAY-237 · Replay preparation: written-off status and demand flags

`state` · trigger `called-by:LoanRepaymentRepost.on_submit` · applies to Loan, Loan Repayment Schedule · confidence high

Before replaying, if the loan has a submitted ordinary (non-settlement) Loan Write Off with value date on or after the repost date, the Loan status is set to "Disbursed" for the replay and set to "Written Off" again after all repayments are replayed. With "cancel future EMI demands" on, the demand-generated mark is cleared on rows with payment date on or after the repost date in all submitted active schedules of the loan (no disbursement filter), except rows with nothing payable on Installment Skip schedules.

**Evidence** [loan_repayment_repost.py L349–367](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L349-L367) `LoanRepaymentRepost.trigger_on_submit_events`; [loan_repayment_repost.py L505–506](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L505-L506) `LoanRepaymentRepost.trigger_on_submit_events`; [utils.py L456–490](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L456-L490) `update_repayment_schedule_demand_generated`

**Tests cited** `TestLoanRepaymentRepost.test_loan_write_off_recovery_status_after_repost`, `TestInstallmentSkipRepost.test_repost_with_installment_skips`

---

<a id="l-repay-238"></a>

### L-REPAY-238 · Replay order and catching up demands and accruals before each repayment

`automation` · trigger `called-by:LoanRepaymentRepost.on_submit` · applies to Loan Repayment Repost, Loan Repayment · confidence high

Covered repayments that are not being cancelled are replayed oldest first. Before each one, a Process Loan Demand is submitted for the loan up to the repayment's value date and a Process Loan Interest Accrual up to the day before it, both limited to the repost's disbursement. The old allocation rows of the repayment are deleted, it is marked submitted again and its pending principal and excess amount are reset to 0.

**Evidence** [loan_repayment_repost.py L369–407](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L369-L407) `LoanRepaymentRepost.trigger_on_submit_events`

---

<a id="l-repay-239"></a>

### L-REPAY-239 · Replay: dues and missing values recomputed

`calculation` · trigger `called-by:LoanRepaymentRepost.trigger_on_submit_events` · applies to Loan Repayment Repost, Loan Repayment · confidence high

For a "Charge Payment" with selected charges, their charge codes are kept and used to pick charge demands; for every other repayment the selected charge rows are deleted. Dues are recomputed for the repayment's value date, type and disbursement with row locks, and interest payable, penalty, pending principal, payable principal, payable amount and total charges are written on the repayment (rounded to currency precision, 2 if unset). A default cost center is filled if empty and a pending security shortfall amount of the loan is picked up.

**Evidence** [loan_repayment_repost.py L409–424](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L409-L424) `LoanRepaymentRepost.trigger_on_submit_events`; [loan_repayment.py L859–880](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L859-L880) `LoanRepayment.set_missing_values`

---

<a id="l-repay-240"></a>

### L-REPAY-240 · Replay: pending principal, write-off interest waiver and allocation

`calculation` · trigger `called-by:LoanRepaymentRepost.trigger_on_submit_events` · applies to Loan Repayment Repost, Loan Repayment · confidence high

Pending principal is recomputed from the loan using the repost's disbursement (not the repayment's) and rounded to currency precision. If the loan is being replayed as written off and the repayment is a write-off waiver of type "Interest Waiver", its amount paid is replaced in the database by demanded interest plus unbooked interest. The pre-validation step sets the payment account again, the "Security Deposit Adjustment" type is restored, and the amount is allocated against the recomputed dues.

**Edge cases**

- A repost without disbursement on a Line of Credit loan uses the loan-level pending principal formula.

**Evidence** [loan_repayment_repost.py L397–401](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L397-L401) `LoanRepaymentRepost.trigger_on_submit_events`; [loan_repayment_repost.py L426–443](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L426-L443) `LoanRepaymentRepost.trigger_on_submit_events`

**Tests cited** `TestSameDayRepaymentRepost.test_backdated_repayment_allocation_resets_on_repost`

---
