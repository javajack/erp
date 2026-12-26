---
title: "L-REPAY: rules 241 to 315"
description: "Rule catalogue for Loan repayment, schedules and repayment reposting, part 3 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 3 for [Loan repayment, schedules and repayment reposting](/kb/lending/l-repay/). Source: `frappe/lending` at `f81a4491e1cb`.

<a id="l-repay-241"></a>

### L-REPAY-241 · Replay: restructure for partial prepayments, demand booking otherwise

`state` · trigger `called-by:LoanRepaymentRepost.trigger_on_submit_events` · applies to Loan Repayment, Loan Restructure, Loan Demand · confidence high

For an "Advance Payment" or "Pre Payment" whose principal paid is less than the pending principal, a new loan reschedule is created from the principal paid and unbooked interest paid, later accruals and demands are reversed, and the reschedule is approved and submitted. For every other repayment, including a prepayment that clears the principal, demands are booked for unbooked interest and unbooked penalty that were paid, and for term loans principal paid ahead of the schedule is booked as a paid demand.

**Porting notes**

- The later steps of an ordinary submission are called one by one here; the repayment's own submit handler is not run.

**Evidence** [loan_repayment_repost.py L445–466](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L445-L466) `LoanRepaymentRepost.trigger_on_submit_events`; [loan_repayment.py L1169–1193](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1169-L1193) `LoanRepayment.book_interest_accrued_not_demanded`; [loan_repayment.py L574–577](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L574-L577) `LoanRepayment.process_reschedule`

---

<a id="l-repay-242"></a>

### L-REPAY-242 · Replay: applying totals, demands, deposit and ledger entries

`posting` · trigger `called-by:LoanRepaymentRepost.trigger_on_submit_events` · applies to Loan Repayment, Loan, Loan Disbursement · confidence high

Each replayed repayment then adds its amounts to the loan and disbursement totals (with the status changes that brings), applies the automatic small-balance demand write-off, updates the demands, moves the security deposit if it is an adjustment, writes the document and its rows to the database and posts its ledger entries. The loan's installment counters are then recomputed without a disbursement filter.

**Evidence** [loan_repayment_repost.py L468–476](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L468-L476) `LoanRepaymentRepost.trigger_on_submit_events`; [loan_repayment.py L1205–1209](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1205-L1209) `LoanRepayment.update_paid_amounts`

**Tests cited** `TestSameDayRepaymentRepost.test_repost_on_same_day_payments`

---

<a id="l-repay-243"></a>

### L-REPAY-243 · Replaying a Full Settlement resizes the settlement write-off

`posting` · trigger `called-by:LoanRepaymentRepost.trigger_on_submit_events` · applies to Loan Write Off, Loan · confidence high

After replaying a "Full Settlement", if the loan has a submitted settlement write-off, the written-off amount is recomputed as the repayment's payable principal less its principal paid, at 2 decimals. If it differs from the stored amount (also at 2 decimals), the write-off's ledger entries are reversed, the amount is updated and the entries are posted again. The Loan's written-off amount is set to the recomputed value in either case.

**Formula**

write_off_amount = round2(payable_principal_amount - principal_amount_paid)

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | write-off voucher accounts | write-off voucher accounts | recomputed write-off amount | old entries are reversed before reposting |

**Evidence** [loan_repayment_repost.py L478–500](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L478-L500) `LoanRepaymentRepost.trigger_on_submit_events`

**Tests cited** `TestLoanRepaymentRepost.test_loan_write_off_settlement_status_after_repost`

---

<a id="l-repay-244"></a>

### L-REPAY-244 · After the replay: disbursement loans, catch-up to today and classification

`automation` · trigger `called-by:LoanRepaymentRepost.on_submit` · applies to Loan, Process Loan Interest Accrual, Process Loan Demand, Process Loan Classification · confidence high

If the repost names a disbursement, the Loan's principal paid is recomputed from all submitted repayments (excluding restructure-tagged ones) minus the restructured principal. Interest is then accrued up to yesterday and demands generated up to today for the loan and disbursement. If the loan status is now "Closed", a loan classification run is created with posting date equal to the repost date.

**Evidence** [loan_repayment_repost.py L508–553](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L508-L553) `LoanRepaymentRepost.trigger_on_submit_events`

**Tests cited** `TestLoanRepaymentRepost.test_penal_interest_regenerated_after_reposting_repayment`

---

<a id="l-repay-245"></a>

### L-REPAY-245 · Schedule validation sequence and initial status

`state` · trigger `validate` · applies to Loan Repayment Schedule · confidence high

When a draft schedule without a status is validated it gets status "Initiated". Each validation then resets the row counter, sets the resume date for an installment skip, normalises the repayment period, sets the start date, checks the repayment method, rebuilds the customer schedule, rebuilds the co-lender schedule, restores the original start date for a skip, renumbers the rows and sets the maturity date.

**Porting notes**

- The row tables are regenerated on every validation, so manual edits to rows do not survive.

**Evidence** [loan_repayment_schedule.py L102–115](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L102-L115) `LoanRepaymentSchedule.validate`

---

<a id="l-repay-246"></a>

### L-REPAY-246 · Installment Skip: generation starts at the resume date, original start date is kept

`defaulting` · trigger `validate` · applies to Loan Repayment Schedule · confidence high

A schedule is an installment skip when its restructure type is "Installment Skip" and it has a loan restructure. For such a schedule the repayment start date is temporarily set to the restructure's repayment start date while rows are built, and afterwards set back to the start date of the previous active schedule (or left unchanged if there is none). One helper object is created per document and reused.

**Evidence** [loan_repayment_schedule.py L117–121](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L117-L121) `LoanRepaymentSchedule.get_skip_rows`; [loan_repayment_schedule.py L123–124](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L123-L124) `LoanRepaymentSchedule.is_installment_skip`; [loan_repayment_schedule.py L126–129](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L126-L129) `LoanRepaymentSchedule.set_skip_resume_date`; [loan_repayment_schedule.py L131–133](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L131-L133) `LoanRepaymentSchedule.restore_original_start_date`; [loan_installment_skip_request.py L537–541](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L537-L541) `SkipScheduleRows.get_original_start_date`

---

<a id="l-repay-247"></a>

### L-REPAY-247 · Which dates are skipped

`calculation` · trigger `called-by:make_repayment_schedule` · applies to Loan Repayment Schedule, Loan Restructure · confidence high

A payment date counts as skipped only on an installment skip schedule. The set of skipped dates is read once: the dates of all approved, submitted earlier skips of the loan plus the dates listed on this restructure, keeping only those on or after the resume date.

**Evidence** [loan_repayment_schedule.py L1221–1228](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1221-L1228) `LoanRepaymentSchedule.is_skipped_installment`; [loan_installment_skip_request.py L563–573](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L563-L573) `SkipScheduleRows.get_skipped_dates`; [loan_installment_skip_request.py L626–641](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L626-L641) `get_approved_skipped_dates`

---

<a id="l-repay-248"></a>

### L-REPAY-248 · EMI rounding method of the product

`defaulting` · trigger `called-by:make_repayment_schedule` · applies to Loan Product, Loan Repayment Schedule · confidence high

Installment amounts are rounded by the Loan Product's EMI rounding method (`emi_rounding_method`), "Round to Nearest" when empty. "No Rounding" rounds to currency precision; "Round to Nearest" rounds to a whole unit, up from a fraction of 0.5; any other value rounds up to a whole unit. A positive amount that would round to 0 or less becomes the smallest currency unit.

**Evidence** [loan_repayment_schedule.py L135–139](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L135-L139) `LoanRepaymentSchedule.get_emi_rounding_method`; [utils.py L14–30](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/utils.py#L14-L30) `round_emi`

**Tests cited** `TestLoanRepaymentSchedule.test_monthly_repayment_amount_does_not_round_down_to_zero`

---

<a id="l-repay-249"></a>

### L-REPAY-249 · Row numbering and maturity date

`defaulting` · trigger `validate` · applies to Loan Repayment Schedule · confidence high

Rows of the customer schedule are renumbered from 1 in their current order. When there is at least one row, the maturity date is the payment date of the last row; otherwise it is left as it was.

**Evidence** [loan_repayment_schedule.py L141–143](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L141-L143) `LoanRepaymentSchedule.reset_index`; [loan_repayment_schedule.py L145–147](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L145-L147) `LoanRepaymentSchedule.set_maturity_date`

---

<a id="l-repay-250"></a>

### L-REPAY-250 · Repayment frequency and method defaults

`defaulting` · trigger `validate` · applies to Loan Repayment Schedule · confidence high

An empty repayment frequency becomes "Monthly". A "One Time" frequency forces the method "Repay Over Number of Periods" with 1 period. A restructured schedule with exactly 1 period is switched to "One Time".

**Evidence** [loan_repayment_schedule.py L363–373](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L363-L373) `LoanRepaymentSchedule.set_repayment_period`

**Tests cited** `TestLoanRepaymentSchedule.test_pre_payment_dates_move_when_repayment_frequency_is_empty`

---

<a id="l-repay-251"></a>

### L-REPAY-251 · Start date for pro-rated calendar month schedules

`defaulting` · trigger `validate` · applies to Loan Repayment Schedule · confidence high

For schedule type "Pro-rated calendar months" without a restructure type, the repayment start date is overwritten with the last day of the posting date's month, or the day after it when payments fall on "Start of the next month".

**Evidence** [loan_repayment_schedule.py L1067–1073](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1067-L1073) `LoanRepaymentSchedule.set_repayment_start_date`

---

<a id="l-repay-252"></a>

### L-REPAY-252 · Repayment method checks

`validation` · trigger `validate` · applies to Loan Repayment Schedule · confidence high

A schedule without a repayment start date is refused. With method "Repay Over Number of Periods" the number of periods is required. With method "Repay Fixed Amount per Period" and no restructure type, the monthly amount is taken from the Loan, must be present and may not exceed the schedule's loan amount.

**Refused when**

- No repayment start date.
- Method by number of periods without periods.
- Fixed-amount method with no monthly amount on the loan.
- Monthly repayment amount greater than the loan amount.

**Evidence** [loan_repayment_schedule.py L1075–1089](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1075-L1089) `LoanRepaymentSchedule.validate_repayment_method`

---

<a id="l-repay-253"></a>

### L-REPAY-253 · Submitting an Advance or Pre Payment schedule raises paid demands

`posting` · trigger `on_submit` · applies to Loan Repayment Schedule, Loan Demand · confidence high

On submit, only schedules of restructure type "Advance Payment" or "Pre Payment" act. The first row whose demand is not yet generated is taken and, for an advance payment, marked generated. From the Loan Restructure, interest is the unaccrued interest, replaced by the adjusted unaccrued interest when that is non-zero and smaller (then flagged as partial pre-paid), and principal is the absolute value of the balance principal. An EMI Interest demand (only if interest is above 0) and an EMI Principal demand are created dated at the schedule's posting date with the paid amount equal to the demand amount; they are linked to the schedule row only for an advance payment.

**Edge cases**

- A principal amount of 0 creates no demand.
- An advance payment schedule with no ungenerated row would fail on the missing row.

**Evidence** [loan_repayment_schedule.py L150–152](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L150-L152) `LoanRepaymentSchedule.on_submit`; [loan_repayment_schedule.py L161–231](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L161-L231) `LoanRepaymentSchedule.make_demand_for_advance_payment`; [loan_demand.py L541–551](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L541-L551) `create_loan_demand`

**Tests cited** `TestLoanRepayment.test_demand_generation_upon_pre_payment`

---

<a id="l-repay-254"></a>

### L-REPAY-254 · Accrual of interest up to the early payment when its schedule is submitted

`posting` · trigger `on_submit` · applies to Loan Interest Accrual · confidence high

For an Advance or Pre Payment schedule, interest is computed on current principal minus the signed balance principal of the restructure, at the schedule rate, from the day after the last Normal Interest accrual to the day before the posting date. If positive, the span is cut by the company's accrual frequency (the end date is appended when the last cut is before it) and each piece gets a Regular Normal Interest accrual equal to the total times piece days over total days, rounded to currency precision, carrying this schedule and the principal used. No disbursement is recorded on these accruals.

**Edge cases**

- If the frequency produces no cut date at all in the span, no accrual is booked even though interest is positive.
- Each piece is rounded on its own, so the pieces may not add exactly to the total.

**Formula**

piece interest = round(total interest * piece days / total days)

**Evidence** [loan_repayment_schedule.py L233–273](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L233-L273) `LoanRepaymentSchedule.make_demand_for_advance_payment`; [loan_repayment_schedule.py L188–190](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L188-L190) `LoanRepaymentSchedule.make_demand_for_advance_payment`

**Tests cited** `TestLoanRepaymentSchedule.test_accrual_breaks_for_advance_and_pre_payments`

---

<a id="l-repay-255"></a>

### L-REPAY-255 · Row count assigned after an early-payment schedule is submitted

`state` · trigger `on_submit` · applies to Loan Repayment Schedule · confidence medium

At the end of the early-payment submit step the number of periods on the in-memory document is set to the row counter minus the moratorium tenure. The row counter was reset to 0 at the start of submit and no rows are added in this step, so the value is the negative of the moratorium tenure (0 without moratorium). The method does not write it to the database.

**Open questions**

- Whether anything later saves this in-memory value.

**Evidence** [loan_repayment_schedule.py L150–152](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L150-L152) `LoanRepaymentSchedule.on_submit`; [loan_repayment_schedule.py L274–274](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L274-L274) `LoanRepaymentSchedule.make_demand_for_advance_payment`

---

<a id="l-repay-256"></a>

### L-REPAY-256 · A schedule cannot be cancelled while its restructure is submitted

`validation` · trigger `before_cancel` · applies to Loan Repayment Schedule, Loan Restructure · confidence high

Cancelling a schedule that belongs to a loan restructure is refused while that restructure is submitted, unless link checks are being ignored by the caller.

**Refused when**

- The linked Loan Restructure is still submitted: cancel it first.

**Evidence** [loan_repayment_schedule.py L276–277](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L276-L277) `LoanRepaymentSchedule.before_cancel`; [loan_repayment_schedule.py L352–361](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L352-L361) `LoanRepaymentSchedule.validate_loan_restructure_status`

---

<a id="l-repay-257"></a>

### L-REPAY-257 · A schedule cannot be cancelled while its disbursement is submitted

`validation` · trigger `on_cancel` · applies to Loan Repayment Schedule, Loan Disbursement · confidence high

Cancelling a schedule linked to a Loan Disbursement is refused while that disbursement is submitted, unless link checks are being ignored by the caller.

**Refused when**

- The linked Loan Disbursement is still submitted: cancel it first.

**Evidence** [loan_repayment_schedule.py L285–285](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L285-L285) `LoanRepaymentSchedule.on_cancel`; [loan_repayment_schedule.py L338–350](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L338-L350) `LoanRepaymentSchedule.validate_loan_disbursement_status`

---

<a id="l-repay-258"></a>

### L-REPAY-258 · Schedule cancellation: broken period accrual, status and links

`state` · trigger `on_cancel` · applies to Loan Repayment Schedule, Loan Interest Accrual · confidence high

On cancel, one submitted Loan Interest Accrual of this schedule whose amount equals the broken period interest (rounded to currency precision, 2 if unset) is looked up and cancelled. Link checks to interest accruals and demands are ignored and the status is set to "Cancelled".

**Edge cases**

- The match is by amount, so an ordinary accrual of the same amount on the schedule could be picked.

**Evidence** [loan_repayment_schedule.py L287–300](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L287-L300) `LoanRepaymentSchedule.on_cancel`; [loan_repayment_schedule.py L334–336](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L334-L336) `LoanRepaymentSchedule.on_cancel`

---

<a id="l-repay-259"></a>

### L-REPAY-259 · Schedule cancellation can reverse accruals and demands

`posting` · trigger `on_cancel` · applies to Loan Repayment Schedule, Loan Demand, Loan Interest Accrual · confidence high

When the canceller sets the reverse-accruals flag (`reverse_interest_accruals`) on the schedule, accruals and demands of this schedule dated on or after its posting date are cancelled. Outside tests both reversals are queued on the long queue after commit; in tests they run at once. The flag is set by disbursement cancellation (from the disbursement's own setting) and by the restructure code.

**Porting notes**

- The queued reversals can fail after the schedule is already cancelled.

**Evidence** [loan_repayment_schedule.py L302–332](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L302-L332) `LoanRepaymentSchedule.on_cancel`; [loan_disbursement.py L252–252](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L252-L252) `<module>`; [loan_restructure.py L455–455](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L455-L455) `<module>`

---

<a id="l-repay-260"></a>

### L-REPAY-260 · Building the customer schedule

`calculation` · trigger `validate` · applies to Loan Repayment Schedule · confidence high

The customer rows are cleared and the broken period interest reset to 0. For an installment skip, the completed rows of the previous schedule are copied first. Then rows carried over from a previous schedule or disbursement are added, which also returns the balance, carried interest, extra principal and pending days. New rows are generated at the schedule rate with full principal and interest shares only if the returned balance, rounded as described in the next rule, is above 0.

**Evidence** [loan_repayment_schedule.py L375–398](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L375-L398) `LoanRepaymentSchedule.make_customer_repayment_schedule`; [loan_installment_skip_request.py L543–561](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L543-L561) `SkipScheduleRows.copy_completed_rows`

---

<a id="l-repay-261"></a>

### L-REPAY-261 · The balance test for generating rows rounds to whole units

`calculation` · trigger `validate` · applies to Loan Repayment Schedule · confidence high

The test that decides whether new customer rows are generated passes the document's precision method itself, not a number, as the rounding precision. The framework's integer conversion turns that into 0, so the balance is rounded to a whole unit with the system rounding method before being compared with 0. A positive balance that rounds to 0 therefore produces no new rows.

**Porting notes**

- Looks like a mistake; decide whether to reproduce it.

**Evidence** [loan_repayment_schedule.py L388–388](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L388-L388) `LoanRepaymentSchedule.make_customer_repayment_schedule`; [document.py L3551–3551](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3551-L3551) `Document.precision`; [data.py L1183–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1183-L1192) `cint`; [data.py L1242–1248](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1248) `rounded`; [loan_repayment_schedule.py L388–389](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L388-L389) `LoanRepaymentSchedule.make_customer_repayment_schedule`

---

<a id="l-repay-262"></a>

### L-REPAY-262 · Co-lender schedule variants

`calculation` · trigger `validate` · applies to Loan Repayment Schedule, Loan Partner · confidence high

Only when a loan partner is set, the co-lender rows are rebuilt from the current principal amount. "EMI (PMT) based": the partner's share percentage of principal, at the partner rate, with full principal and interest shares. "Collection at partner's percentage": the whole principal at the customer rate, with the partner percentage applied to both principal and interest of each row. Any other partner schedule type: the partner percentage of principal at the partner rate, with the partner percentage applied again to row principal and interest kept at 100 percent. No carried interest, extra principal or pending days apply.

**Edge cases**

- Co-lender rows do not copy rows of a previous schedule.
- The co-lender pass uses the same generator, so whenever it recomputes broken period interest the value stored on the schedule is overwritten with one based on the partner balance.

**Evidence** [loan_repayment_schedule.py L400–438](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L400-L438) `LoanRepaymentSchedule.make_co_lender_schedule`; [utils.py L185–199](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/utils.py#L185-L199) `get_loan_partner_details`; [loan_repayment_schedule.py L1294–1294](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1294-L1294) `LoanRepaymentSchedule.add_broken_period_interest`

**Tests cited** `TestLoanRepaymentSchedule.test_pre_payment_restructure_with_loan_partner_and_bpi`

---

<a id="l-repay-263"></a>

### L-REPAY-263 · Installment amount and number of periods before generating rows

`calculation` · trigger `validate` · applies to Loan Repayment Schedule · confidence high

For "Flat Interest Rate" the installment is computed from balance, rate, periods and frequency. Otherwise, without a restructure type and with a method other than "Repay Fixed Amount per Period", it is the annuity amount. Otherwise the schedule's stored monthly repayment amount is used, and for a fresh fixed-amount schedule the number of periods is derived from that amount. All computed amounts use the product rounding method.

**Evidence** [loan_repayment_schedule.py L460–481](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L460-L481) `LoanRepaymentSchedule.make_repayment_schedule`

---

<a id="l-repay-264"></a>

### L-REPAY-264 · Annuity, flat and period-count formulas

`calculation` · trigger `called-by:make_repayment_schedule` · applies to Loan Repayment Schedule · confidence high

Periods per year are 12 monthly, 26 bi-weekly, 52 weekly, 365 daily, 4 quarterly and 1 one-time. The annuity installment with a non-zero rate is P*r*(1+r)^n/((1+r)^n-1), where r is the annual rate over periods per year times 100 and one-time forces n = 1; with a zero rate it is P/n. The flat installment is (P + P*rate*n/(y*100))/n, where y is 12 for monthly and 1 otherwise. The period count is 1 for one-time, the ceiling of P/EMI at zero rate, and otherwise the ceiling of log(EMI/(EMI-P*r)) in base 1+r; it is refused if the EMI is not positive or does not exceed the periodic interest.

**Refused when**

- The monthly repayment amount is 0 or less.
- The monthly repayment amount does not exceed the periodic interest.

**Formula**

EMI = P*r*(1+r)^n / ((1+r)^n - 1)

**Evidence** [utils.py L33–48](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/utils.py#L33-L48) `get_monthly_repayment_amount`; [utils.py L50–78](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/utils.py#L50-L78) `get_repayment_periods`; [utils.py L80–92](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/utils.py#L80-L92) `get_flat_monthly_repayment_amount`; [utils.py L95–103](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/utils.py#L95-L103) `get_frequency`

**Tests cited** `TestLoanRepaymentSchedule.test_get_repayment_periods_with_zero_interest`

---

<a id="l-repay-265"></a>

### L-REPAY-265 · Tenure and broken period setup before the row loop

`calculation` · trigger `validate` · applies to Loan Repayment Schedule · confidence high

The first payment date is the repayment start date and the previous payment date is the posting date. Adjusted interest (`adjusted_interest`) is carried into the first row only. The moratorium end date and applicable tenure are determined, and the broken period days are remembered for the first row. The stored broken period days are reset to 0 when the table being built already has rows or when the number is negative, though a negative value is still used for the first row. The recovery method and treatment of broken period interest come from the Loan Product.

**Evidence** [loan_repayment_schedule.py L452–458](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L452-L458) `LoanRepaymentSchedule.make_repayment_schedule`; [loan_repayment_schedule.py L483–506](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L483-L506) `LoanRepaymentSchedule.make_repayment_schedule`

---

<a id="l-repay-266"></a>

### L-REPAY-266 · Row loop: moratorium capitalisation and interest per period

`calculation` · trigger `validate` · applies to Loan Repayment Schedule · confidence high

Rows are produced while the balance is above 0. On a monthly schedule with a moratorium, the first time the payment date passes the moratorium end date with moratorium type "EMI", treatment "Capitalize" and accumulated interest, the balance becomes the loan amount (not the current principal) plus that interest and the installment is recomputed. Each row then gets its interest days and year divisor, and interest, principal, new balance and total from the installment split routine, passing the flat-rate flag, disbursement charges on the first row only, and the broken period adjustment on the first row only when the treatment is "Adjust within the EMI amount".

**Evidence** [loan_repayment_schedule.py L508–562](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L508-L562) `LoanRepaymentSchedule.make_repayment_schedule`

---

<a id="l-repay-267"></a>

### L-REPAY-267 · Splitting an installment into interest and principal

`calculation` · trigger `called-by:make_repayment_schedule` · applies to Loan Repayment Schedule · confidence high

Interest is the balance (or the extra principal of a new disbursement, when given) times rate times interest days over divisor times 100, rounded to currency precision; flat rate uses loan amount times rate over divisor times 100. Principal is the installment less interest (including any broken period adjustment) less disbursement charges. Carried-forward interest is added to interest; carried excess interest is added to interest and taken from principal. Interest above the installment is capped at it, the excess carried to the next row and principal set to 0. The new balance is balance plus interest less installment rounded to 2 decimals; if negative, the shortfall is taken off principal and the balance is 0. Pending days are added to the row's day count.

**Edge cases**

- The balance uses 2 decimals regardless of currency precision.
- When interest exceeds the installment the balance does not change.

**Evidence** [utils.py L126–182](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/utils.py#L126-L182) `get_amounts`

---

<a id="l-repay-268"></a>

### L-REPAY-268 · Row loop: partner POS rows and skipped installments

`calculation` · trigger `validate` · applies to Loan Repayment Schedule · confidence high

For co-lender rows of type "POS reduction plus interest at partner ROI", while there is a matching customer row, the principal is taken from that customer row and the balance reduced by the partner share of it. On a skipped payment date principal, interest and total are 0, the balance is unchanged and the interest is held back; all held-back interest is added to the next non-skipped row's interest and total.

**Edge cases**

- Interest held on skipped dates after the last payable row is never added to any row.

**Evidence** [loan_repayment_schedule.py L564–581](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L564-L581) `LoanRepaymentSchedule.make_repayment_schedule`

**Tests cited** `TestInstallmentSkipRestructure.test_installment_skip_rebuilds_schedule_and_skips_the_demand`

---

<a id="l-repay-269"></a>

### L-REPAY-269 · Row loop: rows during and right after a moratorium

`calculation` · trigger `validate` · applies to Loan Repayment Schedule · confidence high

On a monthly schedule with a moratorium, a row dated on or before the end date has principal 0, balance equal to the current principal, and its interest added to an accumulator. With moratorium type "EMI" its total and interest are 0; otherwise the total is the interest. The first row after the end date, with type "EMI" and treatment "Add to first repayment", gets the accumulated interest added to its interest.

**Evidence** [loan_repayment_schedule.py L583–604](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L583-L604) `LoanRepaymentSchedule.make_repayment_schedule`

**Tests cited** `TestLoanRepaymentSchedule.test_moratorium_date_jump`

---

<a id="l-repay-270"></a>

### L-REPAY-270 · Row loop: broken period interest added to rows and row storage

`calculation` · trigger `validate` · applies to Loan Repayment Schedule · confidence high

With "Amortized Over Tenure" the amortised broken period amount is added to the interest and total of every generated row. With "Add to First EMI" and treatment "On top of first EMI" the broken period amount is added to the first generated row. The row is stored with the table's principal and interest share percentages, after which the previous date becomes this date, the next date is taken, and first-row-only values (carried interest, extra principal, pending days, extra days) are cleared.

**Evidence** [loan_repayment_schedule.py L606–626](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L606-L626) `LoanRepaymentSchedule.make_repayment_schedule`; [loan_repayment_schedule.py L645–650](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L645-L650) `LoanRepaymentSchedule.make_repayment_schedule`

---

<a id="l-repay-271"></a>

### L-REPAY-271 · Residue on the last row, monthly amount and period count

`calculation` · trigger `validate` · applies to Loan Repayment Schedule · confidence high

When the method is "Repay Over Number of Periods", or a restructured schedule uses "Repay Fixed Amount per Period", the last payable row takes the remaining balance as extra principal, gets balance 0 and total equal to interest plus principal. After the loop, broken period interest for "Add to Last EMI" is added. For customer rows of a fresh schedule the stored monthly amount is the computed installment (the first row total for "One Time"); for a restructured one the number of periods becomes the row count. Co-lender generation stops before these assignments.

**Evidence** [loan_repayment_schedule.py L634–643](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L634-L643) `LoanRepaymentSchedule.make_repayment_schedule`; [loan_repayment_schedule.py L652–663](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L652-L663) `LoanRepaymentSchedule.make_repayment_schedule`

---

<a id="l-repay-272"></a>

### L-REPAY-272 · Identifying the last payable row of the term

`calculation` · trigger `called-by:make_repayment_schedule` · applies to Loan Repayment Schedule · confidence high

A date is the last payable row when it is not skipped and every later date up to the tenure (tenure minus rows done further periods) is skipped. Once the number of rows reaches the tenure, any non-skipped date qualifies.

**Evidence** [loan_repayment_schedule.py L665–676](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L665-L676) `LoanRepaymentSchedule.is_last_payable_row`

---

<a id="l-repay-273"></a>

### L-REPAY-273 · Broken period interest added to the last installment

`calculation` · trigger `called-by:make_repayment_schedule` · applies to Loan Repayment Schedule · confidence high

When the product recovery method is "Add to Last EMI", the schedule's broken period interest is added to the interest and total of the last row of the table just generated, including the co-lender table, without applying any share percentage.

**Edge cases**

- A table with no rows would fail here.

**Evidence** [loan_repayment_schedule.py L678–681](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L678-L681) `LoanRepaymentSchedule.add_bpi_to_last_row`

---

<a id="l-repay-274"></a>

### L-REPAY-274 · Moratorium end date of a fresh schedule

`calculation` · trigger `validate` · applies to Loan Repayment Schedule · confidence high

Only for schedules without a restructure type, with a moratorium tenure and monthly frequency: for "Monthly as per cycle date" the end date is the start date plus tenure minus 1 months; for other types it is the start date plus tenure months, less 1 day for "Pro-rated calendar months". Restructured schedules keep the end date they already have.

**Evidence** [loan_repayment_schedule.py L683–697](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L683-L697) `LoanRepaymentSchedule.set_moratorium_end_date`

**Tests cited** `TestLoanRepaymentSchedule.test_correct_moratorium_periods_after_restructure`

---

<a id="l-repay-275"></a>

### L-REPAY-275 · Broken period interest recovery method

`calculation` · trigger `validate` · applies to Loan Repayment Schedule · confidence high

For "Amortized Over Tenure" or "Add to First EMI", the broken period interest is computed before the loop. Amortised: the amount divided by the number of repayment periods is added to each row. First EMI: the whole amount is the first-row adjustment. For other methods both are 0.

**Edge cases**

- The divisor is the number of periods, not the tenure including moratorium.

**Evidence** [loan_repayment_schedule.py L699–727](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L699-L727) `LoanRepaymentSchedule.apply_broken_period_interest_method`

**Tests cited** `TestLoanRepaymentSchedule.test_no_cost_emi_calculation_with_bpi_treatment`

---

<a id="l-repay-276"></a>

### L-REPAY-276 · How broken period interest is computed

`calculation` · trigger `called-by:apply_broken_period_interest_method` · applies to Loan Repayment Schedule · confidence high

Broken period interest is the interest on the balance for the extra days ending one month before the payment date, on the company day-count basis, unrounded; it is stored on the schedule. When the product method is "Upfront Deduction", an extra row dated one month before the payment date is also added with principal 0 and that interest as its total.

**Evidence** [loan_repayment_schedule.py L1270–1295](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1270-L1295) `LoanRepaymentSchedule.add_broken_period_interest`

---

<a id="l-repay-277"></a>

### L-REPAY-277 · Next payment date by frequency

`calculation` · trigger `called-by:make_repayment_schedule` · applies to Loan Repayment Schedule · confidence high

A monthly schedule moves forward by one calendar month, keeping a month-end date at month end, when its schedule type is empty or is any of the five named types listed in the conditions. Otherwise the frequency decides: bi-weekly adds 14 days, weekly 7, daily 1, and quarterly 3 months. Anything else, including "One Time", leaves the date unchanged.

**Conditions**

- Schedule type "Monthly as per repayment start date"
- Schedule type "Monthly as per cycle date"
- Schedule type "Line of Credit"
- Schedule type "Pro-rated calendar months"
- Schedule type "Flat Interest Rate"

**Evidence** [loan_repayment_schedule.py L729–751](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L729-L751) `LoanRepaymentSchedule.get_next_payment_date`; [utils.py L7–11](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/utils.py#L7-L11) `add_single_month`

**Tests cited** `TestLoanRepaymentSchedule.test_get_next_payment_date_advances_when_schedule_type_is_blank`

---

<a id="l-repay-278"></a>

### L-REPAY-278 · Applicable tenure of a schedule

`calculation` · trigger `validate` · applies to Loan Repayment Schedule · confidence high

The tenure is chosen by the first match. Monthly and (loan status "Sanctioned", which is assumed when empty, or a Line of Credit schedule): periods plus moratorium tenure. Advance or Pre Payment with a moratorium: periods plus moratorium tenure. Loan "Partially Disbursed": the number of rows of the loan's submitted active schedule. Otherwise: periods.

**Evidence** [loan_repayment_schedule.py L753–770](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L753-L770) `LoanRepaymentSchedule.get_applicable_tenure`

---

<a id="l-repay-279"></a>

### L-REPAY-279 · Broken period days and the extra row

`calculation` · trigger `validate` · applies to Loan Repayment Schedule · confidence high

Broken period days are recalculated for monthly schedules whose restructure type is not "Normal Restructure", "Installment Skip" or "Advance Payment", and for Pre Payment schedules that are not one-time. They are the days from the posting date to one month before the first payment date, which can be negative. If positive, with no moratorium and a loan not "Partially Disbursed", the tenure grows by 1.

**Evidence** [loan_repayment_schedule.py L772–785](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L772-L785) `LoanRepaymentSchedule.get_applicable_tenure`; [loan_repayment_schedule.py L39–40](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L39-L40) `<module>`

---

<a id="l-repay-280"></a>

### L-REPAY-280 · When rows are carried over from the previous schedule

`calculation` · trigger `validate` · applies to Loan Repayment Schedule · confidence high

Carry-over applies when the loan is "Partially Disbursed" on a non Line of Credit schedule (a further disbursement), or for an Advance or Pre Payment schedule that is not one-time. Otherwise the balance is the current principal with no carried amounts. The previous schedule is the submitted "Active" one of the loan (of the same disbursement for Line of Credit); it must exist. Its installment counters are copied; a restructured schedule takes its disbursement; its monthly amount is taken except for Advance Payment.

**Evidence** [loan_repayment_schedule.py L787–822](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L787-L822) `LoanRepaymentSchedule.add_rows_from_prev_disbursement`

---

<a id="l-repay-281"></a>

### L-REPAY-281 · Carry-over case 1: copying earlier rows and accruing to the new date

`calculation` · trigger `validate` · applies to Loan Repayment Schedule · confidence high

This case applies when the new start date is after the previous one, or the previous first row is before the previous start date. Previous rows dated before the posting date (or on it, for Advance and Pre Payment) are copied with their principal, interest, total, days and demand flag, with charges 0 and the balance overwritten with the current principal; rows with principal count as completed periods. For a top-up the previous broken period interest is kept. Interest on the last balance from the last copied date (or previous posting date) to the posting date is carried as previous interest when the days are positive.

**Porting notes**

- The branch meant to stop at the first later row can never be reached, so every previous row is examined.

**Evidence** [loan_repayment_schedule.py L824–855](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L824-L855) `LoanRepaymentSchedule.add_rows_from_prev_disbursement`; [loan_repayment_schedule.py L876–891](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L876-L891) `LoanRepaymentSchedule.add_rows_from_prev_disbursement`

**Tests cited** `TestLoanRepaymentSchedule.test_payment_date_unchanged_with_same_day_prepayments`

---

<a id="l-repay-282"></a>

### L-REPAY-282 · Carry-over: restructure inside a moratorium restarts the installment

`calculation` · trigger `validate` · applies to Loan Repayment Schedule · confidence high

In carry-over case 1, if the schedule is restructured and its posting date is on or before the moratorium end date, the installment is recomputed on the current principal over all repayment periods and generation starts from the current principal with no carried interest, extra principal or pending days; none of the later steps run.

**Evidence** [loan_repayment_schedule.py L857–874](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L857-L874) `LoanRepaymentSchedule.add_rows_from_prev_disbursement`

---

<a id="l-repay-283"></a>

### L-REPAY-283 · Carry-over cases 2 and 3: new date before the first period, or unchanged dates

`calculation` · trigger `validate` · applies to Loan Repayment Schedule · confidence high

If case 1 does not apply and the date one month before the new start date is after the posting date, the previous start date is restored and interest on the previous principal from the previous posting date to the new posting date is added to broken period interest, unless one-time. Otherwise the previous first row's interest is carried as previous interest and the disbursed amount is passed on as extra principal for the first generated row.

**Evidence** [loan_repayment_schedule.py L892–906](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L892-L906) `LoanRepaymentSchedule.add_rows_from_prev_disbursement`

---

<a id="l-repay-284"></a>

### L-REPAY-284 · Carry-over: top-up principal and recomputed installment

`calculation` · trigger `validate` · applies to Loan Repayment Schedule · confidence high

For a further disbursement (no restructure type) the current principal becomes the disbursed amount plus the previous balance. With "Repay Over Number of Periods" the installment is then recomputed on it over the periods less the completed ones.

**Formula**

current_principal = disbursed_amount + previous balance

**Evidence** [loan_repayment_schedule.py L969–980](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L969-L980) `LoanRepaymentSchedule.add_rows_from_prev_disbursement`

---

<a id="l-repay-285"></a>

### L-REPAY-285 · Advance Payment schedule: the already-paid installment row

`calculation` · trigger `validate` · applies to Loan Repayment Schedule · confidence high

The row for the advance has interest equal to the restructure's adjusted unaccrued interest, principal equal to the installment less that interest, and balance equal to the current principal. Its date is the next payment date after the last carried date; for monthly cycle-date schedules posted before the first row it is the product's cycle date (ignoring the minimum-days rule when the previous schedule had no broken period interest). Before the first row it is never earlier than the first installment date. Interest from the posting date to that date is carried into the next row, generation resumes one period later, and one more period counts as completed.

**Edge cases**

- The day count stored on this row is the pending days computed by carry-over case 1 (last carried date to posting date), 0 otherwise.
- When carry-over case 3 applied, the extra principal it set is not cleared for an advance payment, unlike for a pre payment.

**Evidence** [loan_repayment_schedule.py L908–968](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L908-L968) `LoanRepaymentSchedule.add_rows_from_prev_disbursement`

**Tests cited** `TestLoanRepayment.test_advance_payment_before_first_payment`, `TestLoanRepaymentSchedule.test_date_after_advance_payment_rescheduling`

---

<a id="l-repay-286"></a>

### L-REPAY-286 · Pre Payment schedule: the interim installment row

`calculation` · trigger `validate` · applies to Loan Repayment Schedule · confidence high

For a Pre Payment that is not one-time, the next date is the next period after the last carried date, or, if posted before the first row, the later of the product cycle date and the first installment date. If days to it are positive, interest is that on the current principal for those days, plus any part of unaccrued interest above a smaller non-zero adjusted figure; principal is the installment less interest, or the whole principal when it does not exceed the installment. The row is added with the previous schedule's demand flag for that date, carried values are cleared and generation resumes one period later.

**Edge cases**

- With no positive days the row has 0 principal and 0 interest.
- Principal can be negative if interest exceeds the installment.

**Evidence** [loan_repayment_schedule.py L982–1044](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L982-L1044) `LoanRepaymentSchedule.add_rows_from_prev_disbursement`

**Tests cited** `TestLoanRepayment.test_prepayments_before_first_emi_keep_deferred_repayment_start_date`

---

<a id="l-repay-287"></a>

### L-REPAY-287 · First installment date of the previous schedule

`calculation` · trigger `called-by:add_rows_from_prev_disbursement` · applies to Loan Repayment Schedule · confidence high

If the previous schedule came from a Pre Payment or Advance Payment, its first installment date is its first row's payment date; otherwise it is its repayment start date.

**Evidence** [loan_repayment_schedule.py L1053–1059](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1053-L1059) `LoanRepaymentSchedule.get_first_emi_date`

---

<a id="l-repay-288"></a>

### L-REPAY-288 · Carrying an already-raised demand flag to the rebuilt row

`state` · trigger `called-by:add_rows_from_prev_disbursement` · applies to Loan Repayment Schedule · confidence high

The demand flag of the first row in the previous schedule with the same payment date is carried to the rebuilt row, 0 if there is none, so an installment already skipped by an earlier advance is not demanded again.

**Evidence** [loan_repayment_schedule.py L1061–1065](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1061-L1065) `LoanRepaymentSchedule.get_prev_schedule_demand_generated`

---

<a id="l-repay-289"></a>

### L-REPAY-289 · Days and year divisor of a row

`calculation` · trigger `called-by:make_repayment_schedule` · applies to Loan Repayment Schedule · confidence high

Monthly schedules use the monthly day routine; other frequencies the non-monthly one. When a fixed divisor is returned (flat rate), both day counts equal the days and that divisor is used. Otherwise the calendar days are kept on the row and the interest days and divisor come from the company day-count basis.

**Evidence** [loan_repayment_schedule.py L1091–1122](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1091-L1122) `LoanRepaymentSchedule.get_days_and_months`

---

<a id="l-repay-290"></a>

### L-REPAY-290 · Days for non-monthly frequencies

`calculation` · trigger `called-by:get_days_and_months` · applies to Loan Repayment Schedule · confidence high

The first row (payment date equal to the start date) counts days from the posting date. Later rows count 14 for bi-weekly, 7 weekly, 1 daily, the days since the previous date for quarterly. One-time counts from posting date to start date.

**Evidence** [loan_repayment_schedule.py L1246–1258](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1246-L1258) `LoanRepaymentSchedule.get_non_monthly_days`

**Tests cited** `TestLoanRepaymentSchedule.test_quarterly_repayment_schedule_uses_calendar_days`

---

<a id="l-repay-291"></a>

### L-REPAY-291 · Monthly day count for cycle-date, start-date, Line of Credit and pro-rated schedules

`calculation` · trigger `called-by:get_days_and_months` · applies to Loan Repayment Schedule · confidence high

On the first row after a Normal Restructure or Installment Skip the days run from the posting date. Otherwise, for these four schedule types the days run from one month before the payment date, or from the previous payment date when that is after the posting date. They run from the posting date instead when extra days are negative, or positive with a moratorium on a fresh schedule, or positive on a Normal Restructure or Installment Skip. Positive extra days on a fresh schedule without moratorium produce broken period interest separately.

**Evidence** [loan_repayment_schedule.py L1156–1158](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1156-L1158) `LoanRepaymentSchedule.get_monthly_interest_days_and_months`; [loan_repayment_schedule.py L1164–1194](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1164-L1194) `LoanRepaymentSchedule.get_monthly_interest_days_and_months`

---

<a id="l-repay-292"></a>

### L-REPAY-292 · Recognising the first row after a full schedule rebuild

`calculation` · trigger `called-by:get_monthly_interest_days_and_months` · applies to Loan Repayment Schedule · confidence high

It is the first row when the restructure type is "Normal Restructure" or "Installment Skip" with a loan restructure, the payment date equals the start date and is after the posting date, and the schedule type is one of the four date-based monthly types.

**Evidence** [loan_repayment_schedule.py L1230–1243](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1230-L1243) `LoanRepaymentSchedule.is_first_emi_after_normal_restructure`

---

<a id="l-repay-293"></a>

### L-REPAY-293 · Monthly day count for flat and other schedule types

`calculation` · trigger `called-by:get_days_and_months` · applies to Loan Repayment Schedule · confidence medium

"Flat Interest Rate" monthly gives days 1 and divisor 12 (the yearly variant cannot be reached from the monthly path). Other types not in the date-based list: if the payment date is the month's expected date (last day, or the day after it for "Start of the next month") the days are 30; otherwise the first row counts from the posting date and later rows count from the payment date to its month end. The pro-rated rules inside this part are unreachable because pro-rated schedules are handled by the date-based part.

**Evidence** [loan_repayment_schedule.py L1160–1169](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1160-L1169) `LoanRepaymentSchedule.get_monthly_interest_days_and_months`; [loan_repayment_schedule.py L1195–1219](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1195-L1219) `LoanRepaymentSchedule.get_monthly_interest_days_and_months`

---

<a id="l-repay-294"></a>

### L-REPAY-294 · Interest on the company day-count basis

`calculation` · trigger `called-by:make_repayment_schedule` · applies to Loan Repayment Schedule · confidence high

For an interval of days ending the day before a date, the interest days and year divisor follow the Company day-count convention. Interest is principal times rate times interest days over divisor times 100, unrounded. The interval is treated as starting on a disbursement when its first day is the posting date of a schedule that is not restructured and whose current principal equals its disbursed amount.

**Evidence** [loan_repayment_schedule.py L1124–1134](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1124-L1134) `LoanRepaymentSchedule.get_interest_basis`; [loan_repayment_schedule.py L1136–1139](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1136-L1139) `LoanRepaymentSchedule.get_interest_for_days`; [loan_repayment_schedule.py L1141–1142](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1141-L1142) `LoanRepaymentSchedule.starts_on_disbursement_date`; [loan_interest_accrual.py L1265–1271](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1265-L1271) `starts_on_schedule_disbursement_date`

---

<a id="l-repay-295"></a>

### L-REPAY-295 · How interest days and the divisor follow the convention

`calculation` · trigger `called-by:get_interest_basis` · applies to Company · confidence high

Actual conventions count calendar days; 30-day conventions count on a 360-day calendar where each month end counts as day 30, the 31st adds nothing, and an interval starting on a disbursement made on the 31st earns that day. The divisor is 365 for /365, 360 for /360, else the days in the end year. For "Actual/Actual" spanning two years, the divisor is weighted so each year's days use that year's length.

**Evidence** [loan_interest_accrual.py L1289–1306](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1289-L1306) `get_interest_days`; [loan_interest_accrual.py L1234–1240](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1234-L1240) `get_year_divisor`; [loan_interest_accrual.py L1339–1353](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1339-L1353) `get_interest_days_and_year_divisor`; [loan_repayment_schedule.py L1124–1134](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1124-L1134) `LoanRepaymentSchedule.get_interest_basis`

---

<a id="l-repay-296"></a>

### L-REPAY-296 · Storing a schedule row

`calculation` · trigger `called-by:make_repayment_schedule` · applies to Loan Repayment Schedule · confidence high

Interest and principal are multiplied by the share percentages (default 100) and the total is principal plus interest plus charges. A row inside an "EMI" moratorium or on a skipped date is stored with its demand marked generated, so no demand is ever raised for it. The first co-lender row total becomes the partner monthly amount if that is empty, and only customer rows are counted.

**Evidence** [loan_repayment_schedule.py L1311–1344](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1311-L1344) `LoanRepaymentSchedule.add_repayment_schedule_row`

---

<a id="l-repay-297"></a>

### L-REPAY-297 · One-month step that keeps month-end dates at month end

`calculation` · trigger `called-by:get_next_payment_date` · applies to Loan Repayment Schedule · confidence high

When the next payment date of a monthly schedule is one month later, the helper `add_single_month` first tests whether the given date is the last day of its month. If it is, the result is the last day of the following month. Otherwise the result is the date plus one calendar month.

**Conditions**

- The repayment frequency (`repayment_frequency`) is monthly.
- The schedule type (`repayment_schedule_type`) is either blank or any of the Loan Product types: start-date, cycle-date, Line of Credit, pro-rated or flat interest.

**Edge cases**

- A date that is not month end but has no counterpart in the next month is shortened by the framework month addition to that month's last day. Because that result is a month end, every later step then stays on month ends, so a series starting late in January moves to the end of February and then to the end of March, not to the original day of March.

**Porting notes**

- Month addition relies on the framework date library, which clamps to the last valid day of the target month.

**Evidence** [utils.py L7–11](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/utils.py#L7-L11) `add_single_month`; [loan_repayment_schedule.py L730–741](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L730-L741) `LoanRepaymentSchedule.get_next_payment_date`; [data.py L312–314](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L312-L314) `add_to_date`

---

<a id="l-repay-298"></a>

### L-REPAY-298 · Rounding of an installment amount

`calculation` · trigger `called-by:get_monthly_repayment_amount, get_flat_monthly_repayment_amount` · applies to Loan Repayment Schedule, Loan Application, Loan Restructure · confidence high

An installment amount is rounded by the rounding method of the Loan Product (`emi_rounding_method`). The currency precision is the system default `currency_precision`; 2 is used when it is missing or evaluates to 0. "No Rounding" rounds to that precision with the system rounding method. "Round to Nearest" returns a whole number: the next integer up when the fractional part is 0.5 or more, otherwise the integer below. Any other value, including "Round Up", returns the ceiling as a whole number. If the unrounded amount is above 0 but the rounded result is 0 or less, the result is the smallest currency unit, 10 to the power of minus the precision.

**Settings**

- Loan Product `emi_rounding_method`: "Round to Nearest" (field default, also used by the schedule when the stored value is empty), "Round Up" or "No Rounding".
- System default `currency_precision`: decimals used by "No Rounding" and by the smallest unit.

**Edge cases**

- Amounts of 0 or below are rounded by the same method and are never raised to the smallest unit.
- "Round to Nearest" is half-up to whole units whatever the system rounding method is; only "No Rounding" uses the system method, which is banker's rounding (legacy) when none is set.

**Formula**

smallest_unit = 10^(-precision); result = smallest_unit if amount &gt; 0 and rounded &lt;= 0, else rounded

**Evidence** [utils.py L14–30](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/utils.py#L14-L30) `round_emi`; [loan_repayment_schedule.py L135–139](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L135-L139) `LoanRepaymentSchedule.get_emi_rounding_method`; [loan_product.json L586–594](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L586-L594) `<module>`; [data.py L1242–1248](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1248) `rounded`

**Tests cited** `TestLoanRepaymentSchedule.test_monthly_repayment_amount_does_not_round_down_to_zero`

---

<a id="l-repay-299"></a>

### L-REPAY-299 · Level installment (annuity) amount

`calculation` · trigger `called-by:make_repayment_schedule, add_rows_from_prev_disbursement, Loan Application, Loan Restructure` · applies to Loan Repayment Schedule, Loan Application, Loan Restructure · confidence high

The level installment is computed from the principal, the annual interest rate in percent, the number of periods and the repayment frequency. With the frequency "One Time" the number of periods is forced to 1. When the rate is non-zero, the periodic rate is the annual rate divided by (periods per year times 100) and the annuity formula is applied; when the rate is zero or missing, the principal is divided by the number of periods. The result is rounded by the installment rounding rule [L-REPAY-298](/kb/rules/l-repay-3/#l-repay-298), using the method passed by the caller, "Round to Nearest" if none is passed.

**Edge cases**

- "One Time" with a non-zero rate gives P * (1 + rate/100), a full year of interest whatever the actual term.
- The function does not check the inputs: 0 periods divides by zero, and a frequency unknown to the periods-per-year table fails when the rate is non-zero.
- The exact calendar length of a period plays no part; only the count of periods per year ([L-REPAY-302](/kb/rules/l-repay-3/#l-repay-302)) does.

**Formula**

r = rate / (get_frequency(frequency) * 100); EMI = round_emi(P * r * (1+r)^n / ((1+r)^n - 1)) if rate != 0, else round_emi(P / n)

**Evidence** [utils.py L33–48](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/utils.py#L33-L48) `get_monthly_repayment_amount`; [utils.py L95–103](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/utils.py#L95-L103) `get_frequency`; [loan_repayment_schedule.py L468–475](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L468-L475) `LoanRepaymentSchedule.make_repayment_schedule`; [loan_repayment_schedule.py L973–980](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L973-L980) `LoanRepaymentSchedule.add_rows_from_prev_disbursement`; [loan_application.py L273–279](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L273-L279) `LoanApplication.get_repayment_details`; [loan_restructure.py L640–651](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L640-L651) `LoanRestructure.update_restructured_loan_details`

**Tests cited** `TestLoanRepaymentSchedule.test_monthly_repayment_amount_does_not_round_down_to_zero`

---

<a id="l-repay-300"></a>

### L-REPAY-300 · Number of periods for a fixed installment

`calculation` · trigger `called-by:make_repayment_schedule` · applies to Loan Repayment Schedule · confidence high

For a schedule that repays a fixed amount per period and is not a restructure, the number of periods (`repayment_periods`) is derived from the principal, rate, installment and frequency, and stored on the schedule. "One Time" always gives 1, before any check. Otherwise all three amounts are read as numbers with missing values as 0, and an installment of 0 or less is refused. With a rate of 0 or less the count is the principal divided by the installment, rounded up. With a positive rate the installment must exceed one period's interest on the principal, and the count is the annuity period formula rounded up.

**Conditions**

- The schedule type is not "Flat Interest Rate".
- `repayment_method` is "Repay Fixed Amount per Period".
- `restructure_type` is empty.

**Refused when**

- Refused when the frequency is not "One Time" and the installment is 0 or less; the user is told it must be greater than zero.
- Refused when the rate is positive and the installment is less than or equal to the principal times the periodic rate; the user is told it must exceed the periodic interest.

**Edge cases**

- A principal of 0 gives 0 periods.
- The ceiling is applied to a floating-point result without tolerance.

**Formula**

r = rate / (get_frequency(frequency) * 100); n = ceil(P / EMI) if rate &lt;= 0, else ceil(log_(1+r)(EMI / (EMI - P*r)))

**Evidence** [utils.py L50–78](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/utils.py#L50-L78) `get_repayment_periods`; [utils.py L95–103](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/utils.py#L95-L103) `get_frequency`; [loan_repayment_schedule.py L460–481](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L460-L481) `LoanRepaymentSchedule.make_repayment_schedule`

**Tests cited** `TestLoanRepaymentSchedule.test_get_repayment_periods_with_zero_interest`

---

<a id="l-repay-301"></a>

### L-REPAY-301 · Flat-rate installment amount

`calculation` · trigger `called-by:make_repayment_schedule` · applies to Loan Repayment Schedule · confidence high

A "Flat Interest Rate" schedule charges interest on the original principal for the whole term and spreads principal plus that interest evenly over the periods. The divisor for the number of periods is 12 when the frequency is "Monthly" and 1 for every other frequency. The total divided by the periods is rounded by [L-REPAY-298](/kb/rules/l-repay-3/#l-repay-298). This branch takes precedence over the annuity and fixed-amount branches, including for restructured schedules.

**Conditions**

- `repayment_schedule_type` is "Flat Interest Rate".

**Edge cases**

- For a frequency other than "Monthly", each period is counted as a whole year of interest.
- P is the balance passed to row generation (the partner balance in the co-lender pass), not necessarily the sanctioned loan amount.
- A missing rate is not coerced to 0 here and would fail; 0 periods divides by zero.

**Open questions**

- The code shown does not prevent a flat-rate schedule with a non-monthly frequency; whether that combination is intended is not established.

**Formula**

total_interest = P * rate * n / (years * 100); EMI = round_emi((P + total_interest) / n); years = 12 if Monthly else 1

**Evidence** [utils.py L80–92](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/utils.py#L80-L92) `get_flat_monthly_repayment_amount`; [loan_repayment_schedule.py L460–467](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L460-L467) `LoanRepaymentSchedule.make_repayment_schedule`

**Tests cited** `TestLoanInterestAndClassification.test_flat_rate_interest_method`

---

<a id="l-repay-302"></a>

### L-REPAY-302 · Periods per year for each repayment frequency

`data-model` · trigger `called-by:get_monthly_repayment_amount, get_repayment_periods, Loan Application` · applies to Loan Repayment Schedule, Loan Application · confidence high

The periodic rate and instalment counts use a fixed table of periods per year: "Monthly" 12, "Bi-Weekly" 26, "Weekly" 52, "Daily" 365, "Quarterly" 4 and "One Time" 1. Any other frequency value has no entry and yields no number. The Loan Application uses the same table for its total payable interest and to turn a tenure in months into a number of instalments, treating a blank frequency as "Monthly".

**Edge cases**

- "Daily" is always 365, including in leap years and regardless of the company day-count convention.

**Evidence** [utils.py L95–103](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/utils.py#L95-L103) `get_frequency`; [loan_application.py L300–300](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L300-L300) `LoanApplication.calculate_payable_amount`; [loan_application.py L346–347](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_application/loan_application.py#L346-L347) `get_instalment_count`

---

<a id="l-repay-303"></a>

### L-REPAY-303 · Interest of one schedule row

`calculation` · trigger `called-by:make_repayment_schedule` · applies to Loan Repayment Schedule · confidence high

Each generated row computes its interest in `get_amounts`, rounded to the currency precision (system default `currency_precision`, 2 when missing or 0). On a reducing-balance schedule the base is the outstanding balance, except that when a non-zero additional principal is passed (a new tranche) the base is that additional principal alone for this row. Interest is base times annual rate times interest days divided by (year divisor times 100). On a "Flat Interest Rate" schedule interest is the loan amount (`loan_amount`) times the rate divided by (year divisor times 100), independent of the balance and of the days. Any broken period adjustment passed by the caller is then added without further rounding.

**Conditions**

- A broken period adjustment (`bpi_amount`) is passed only on the first loop row and only when the Loan Product `bpi_treatment` is "Adjust within the EMI amount".

**Edge cases**

- A missing rate counts as 0.
- Interest days of 0 give 0 interest; the calendar day count replaces them only when no interest day value is passed at all.
- The divisor is named `months` in the code: it is 12 on a monthly flat schedule and otherwise the company year divisor. A flat schedule with a non-monthly frequency therefore charges loan amount times rate over the year divisor times 100 on each row, which is one day of interest.
- The flat formula uses the loan amount even in the co-lender pass, where the balance is the partner balance.

**Formula**

reducing: flt(base * rate * interest_days / (divisor * 100), precision); flat: flt(loan_amount * rate / (divisor * 100), precision); interest = that + bpi_amount

**Evidence** [utils.py L126–145](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/utils.py#L126-L145) `get_amounts`; [loan_repayment_schedule.py L547–562](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L547-L562) `LoanRepaymentSchedule.make_repayment_schedule`; [loan_repayment_schedule.py L1118–1122](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1118-L1122) `LoanRepaymentSchedule.get_days_and_months`; [loan_repayment_schedule.py L1195–1201](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1195-L1201) `LoanRepaymentSchedule.get_monthly_interest_days_and_months`

**Tests cited** `TestLoanInterestAndClassification.test_flat_rate_interest_method`

---

<a id="l-repay-304"></a>

### L-REPAY-304 · Principal of a row, carried interest and the cap at the installment

`calculation` · trigger `called-by:make_repayment_schedule` · applies to Loan Repayment Schedule · confidence high

Principal of a row is the installment minus the row interest (including any broken period adjustment) minus the disbursement charges. Carry-forward interest (the schedule `adjusted_interest`, first loop row only) is then added to interest without reducing principal. Interest carried over from earlier rows, when above 0, is added to interest and subtracted from principal. Finally, if interest exceeds the installment, interest is set to the installment, the excess is carried to the next row and principal is set to 0.

**Conditions**

- Disbursement charges are passed only on the first loop row.
- Carry-forward interest is cleared after the first loop row.

**Steps**

1. principal = installment - interest - disbursement charges.
2. If carry-forward interest is non-zero, add it to interest.
3. If carried interest is above 0, add it to interest, subtract it from principal and clear it.
4. If interest is above the installment, carry the difference, set interest to the installment and principal to 0.

**Edge cases**

- Carry-forward interest comes on top of the installment split, so the row total exceeds the installment by that amount unless the cap applies.
- A carried amount that is 0 or negative is not applied and is handed back unchanged.
- Principal is not floored at 0: charges larger than installment minus interest make it negative.

**Formula**

principal = EMI - interest - charges; carried = max(total interest - EMI, 0)

**Evidence** [utils.py L147–160](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/utils.py#L147-L160) `get_amounts`; [loan_repayment_schedule.py L454–454](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L454-L454) `LoanRepaymentSchedule.make_repayment_schedule`; [loan_repayment_schedule.py L559–560](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L559-L560) `LoanRepaymentSchedule.make_repayment_schedule`; [loan_repayment_schedule.py L647–647](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L647-L647) `LoanRepaymentSchedule.make_repayment_schedule`

---

<a id="l-repay-305"></a>

### L-REPAY-305 · New balance, final-row adjustment and row day count

`calculation` · trigger `called-by:make_repayment_schedule` · applies to Loan Repayment Schedule · confidence high

After the interest and principal split, the new balance is the old balance plus the row interest minus the installment, rounded to 2 decimals. If it is below 0, the negative amount is added to principal (reducing it) and the balance becomes 0. Total payment is principal plus interest. Pending days from an earlier schedule, when above 0, are added to the day count of this row only; they do not change its interest. The helper returns interest, principal, the charges unchanged, the new balance, total payment, days and the interest still to be carried.

**Edge cases**

- The balance is rounded to 2 decimals even when the currency precision differs.
- The balance moves by installment minus interest, so on a row with disbursement charges it falls by principal plus charges, more than the principal shown.
- On a row capped at the installment the balance does not move.
- Rows are generated while the balance is above 0 and there is no iteration limit, so an installment that never exceeds the periodic interest does not terminate unless some other rule ends the schedule.

**Porting notes**

- Add an explicit guard against a non-amortising installment when re-implementing the row loop.

**Formula**

balance = flt(balance + interest - EMI, 2); if balance &lt; 0: principal = principal + balance, balance = 0

**Evidence** [utils.py L162–182](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/utils.py#L162-L182) `get_amounts`; [loan_repayment_schedule.py L508–508](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L508-L508) `LoanRepaymentSchedule.make_repayment_schedule`; [loan_repayment_schedule.py L645–650](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L645-L650) `LoanRepaymentSchedule.make_repayment_schedule`

---

<a id="l-repay-306"></a>

### L-REPAY-306 · Advance Payment schedule marks the first pending row as demanded

`state` · trigger `on_submit` · applies to Loan Repayment Schedule · confidence high

When a schedule of restructure type "Advance Payment" is submitted, the first row in table order whose demand is not yet generated (`demand_generated`) has that flag set to 1 directly in the database, through `set_demand`. This stops a later demand run from raising the installment again; the demands themselves are raised by the same submit step ([L-REPAY-253](/kb/rules/l-repay-3/#l-repay-253)). "Pre Payment" schedules do not set the flag here, and other schedules skip the whole step.

**Conditions**

- `restructure_type` is "Advance Payment".
- The schedule is being submitted.

**Edge cases**

- If every row already has its demand generated, no row is selected and reading its name fails; the code has no guard for this.

**Porting notes**

- The write bypasses document validation and events, and the in-memory row is not updated.

**Evidence** [utils.py L106–107](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/utils.py#L106-L107) `set_demand`; [loan_repayment_schedule.py L161–174](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L161-L174) `LoanRepaymentSchedule.make_demand_for_advance_payment`; [loan_repayment_schedule.py L150–152](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L150-L152) `LoanRepaymentSchedule.on_submit`

---

<a id="l-repay-307"></a>

### L-REPAY-307 · Loan Partner terms read by schedules and disbursement accounting

`data-model` · trigger `called-by:make_co_lender_schedule, Loan Disbursement ledger entries` · applies to Loan Repayment Schedule, Loan Partner, Loan Disbursement · confidence high

The terms of a Loan Partner are read by name, at the time of use, as five values: the partner share percentage (`partner_loan_share_percentage`), the partner schedule type (`repayment_schedule_type`), `receivable_account`, `credit_account` and the switch `enable_partner_accounting`. The repayment schedule uses the share and type to build co-lender rows. The Loan Disbursement, when the switch is on, posts an entry between the two accounts for the disbursed amount times the share percentage divided by 100.

**Conditions**

- The caller has a loan partner set.

**Settings**

- Loan Partner `enable_partner_accounting`: switches on the partner entry at disbursement.

**Edge cases**

- The values are not copied to the schedule by this lookup, so a rebuilt schedule follows the partner record as it stands then.
- A partner name with no record returns nothing and the callers then fail.

**Evidence** [utils.py L185–199](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/utils.py#L185-L199) `get_loan_partner_details`; [loan_repayment_schedule.py L401–408](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L401-L408) `LoanRepaymentSchedule.make_co_lender_schedule`; [loan_disbursement.py L893–902](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L893-L902) `LoanDisbursement.make_gl_entries`

---

<a id="l-repay-308"></a>

### L-REPAY-308 · First row after a full rebuild counts days from the posting date

`calculation` · trigger `called-by:get_monthly_interest_days_and_months` · applies to Loan Repayment Schedule · confidence high

In a monthly schedule, a row is treated as the first installment after a rebuild when all of these hold: the restructure type is "Normal Restructure" or "Installment Skip", a Loan Restructure is linked, the row date equals the repayment start date in use during generation, the schedule posting date is strictly before the row date, and the schedule type is one of "Monthly as per cycle date", "Monthly as per repayment start date", "Line of Credit" or "Pro-rated calendar months". Such a row covers the calendar days from the posting date to its date, instead of one month or a broken period. No other day-count adjustment is applied to it.

**Conditions**

- The repayment frequency is "Monthly".

**Edge cases**

- During an Installment Skip the start date in use is the restructure's resume date.
- Blank and "Flat Interest Rate" schedule types never qualify.
- A row dated on the posting date does not qualify.

**Evidence** [loan_repayment_schedule.py L1230–1243](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1230-L1243) `LoanRepaymentSchedule.is_first_emi_after_normal_restructure`; [loan_repayment_schedule.py L40–40](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L40-L40) `<module>`; [loan_repayment_schedule.py L1156–1158](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1156-L1158) `LoanRepaymentSchedule.get_monthly_interest_days_and_months`; [loan_repayment_schedule.py L1103–1104](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1103-L1104) `LoanRepaymentSchedule.get_days_and_months`; [loan_repayment_schedule.py L126–129](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L126-L129) `LoanRepaymentSchedule.set_skip_resume_date`

**Tests cited** `TestLoanRestructure.test_normal_restructure_first_emi_schedule_days`

---

<a id="l-repay-309"></a>

### L-REPAY-309 · Calendar days of a row for non-monthly frequencies

`calculation` · trigger `called-by:get_days_and_months` · applies to Loan Repayment Schedule · confidence high

For any frequency other than "Monthly", a row whose date equals the repayment start date covers the days from the schedule posting date to that date. Every other row covers 14 days for "Bi-Weekly", 7 for "Weekly", 1 for "Daily", and for "Quarterly" the actual days since the previous payment date. For "One Time", a row not on the start date covers the days from the posting date to the start date. These calendar days are then converted to interest days and a year divisor by the company day-count convention ([L-REPAY-310](/kb/rules/l-repay-3/#l-repay-310) describes the same conversion).

**Conditions**

- `repayment_frequency` is not "Monthly".

**Edge cases**

- The start-date test comes before the frequency test.
- Any other frequency value returns no day count.
- The previous payment date starts as the posting date and then follows each generated row.
- When rows were carried over and the start date was moved forward, the first newly generated row still counts from the posting date because it matches the start date.

**Formula**

days = date_diff(payment_date, posting_date) on the start date; else 14, 7, 1 or date_diff(payment_date, previous_payment_date)

**Evidence** [loan_repayment_schedule.py L1246–1258](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1246-L1258) `LoanRepaymentSchedule.get_non_monthly_days`; [loan_repayment_schedule.py L1115–1122](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1115-L1122) `LoanRepaymentSchedule.get_days_and_months`; [loan_repayment_schedule.py L452–453](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L452-L453) `LoanRepaymentSchedule.make_repayment_schedule`; [loan_repayment_schedule.py L645–646](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L645-L646) `LoanRepaymentSchedule.make_repayment_schedule`

**Tests cited** `TestLoanRepaymentSchedule.test_quarterly_repayment_schedule_uses_calendar_days`

---

<a id="l-repay-310"></a>

### L-REPAY-310 · Amount of broken period interest

`calculation` · trigger `called-by:get_monthly_interest_days_and_months, apply_broken_period_interest_method` · applies to Loan Repayment Schedule · confidence high

Broken period interest is the interest on the balance for the additional days, taken as the days ending just before the date one month ahead of the payment date. The additional days are read as a whole number. The calendar days are converted to interest days and a year divisor by the Company `interest_day_count_convention`, with a flag when the window starts on the disbursement date, and the amount is balance times rate times interest days divided by (year divisor times 100). It is not rounded to currency precision. The amount is stored on the schedule as `broken_period_interest`, replacing any earlier value, and returned to the caller.

**Settings**

- Company `interest_day_count_convention`: determines interest days and year divisor.

**Edge cases**

- Missing balance or rate count as 0.
- The stored value is the full amount before any co-lender share; the co-lender pass, if it recomputes, overwrites it with a figure on the partner balance.

**Formula**

BPI = balance * rate * interest_days / (year_divisor * 100), over cint(additional_days) days ending the day before payment_date - 1 month

**Evidence** [loan_repayment_schedule.py L1270–1274](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1270-L1274) `LoanRepaymentSchedule.add_broken_period_interest`; [loan_repayment_schedule.py L1294–1295](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1294-L1295) `LoanRepaymentSchedule.add_broken_period_interest`; [loan_repayment_schedule.py L1136–1139](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1136-L1139) `LoanRepaymentSchedule.get_interest_for_days`; [loan_repayment_schedule.py L1124–1134](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1124-L1134) `LoanRepaymentSchedule.get_interest_basis`

**Tests cited** `TestLoanInterestAndClassification.test_broken_period_interest_for_amortized_over_tenure`

---

<a id="l-repay-311"></a>

### L-REPAY-311 · Upfront Deduction adds a separate broken period interest row

`calculation` · trigger `called-by:add_broken_period_interest` · applies to Loan Repayment Schedule · confidence high

When the Loan Product `bpi_recovery_method` is "Upfront Deduction", computing broken period interest also appends a schedule row for it. The row is dated one month before the payment date being processed, has principal 0 and charges 0, has the broken period interest as interest and total, keeps the current balance, and records the additional days as its day count. It goes into the table being generated (customer or co-lender) with that pass's principal and interest shares. For any other recovery method no row is added here.

**Conditions**

- `bpi_recovery_method` of the Loan Product is "Upfront Deduction".

**Settings**

- Loan Product `bpi_recovery_method` (field default "Upfront Deduction").

**Edge cases**

- A customer row added this way counts towards the schedule row count.
- The row is stored through [L-REPAY-313](/kb/rules/l-repay-3/#l-repay-313) and [L-REPAY-314](/kb/rules/l-repay-3/#l-repay-314).

**Evidence** [loan_repayment_schedule.py L1276–1293](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1276-L1293) `LoanRepaymentSchedule.add_broken_period_interest`; [loan_repayment_schedule.py L1343–1344](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1343-L1344) `LoanRepaymentSchedule.add_repayment_schedule_row`; [loan_product.json L571–577](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.json#L571-L577) `<module>`

**Tests cited** `TestLoanInterestAndClassification.test_broken_period_interest_for_upfront_deduction`

---

<a id="l-repay-312"></a>

### L-REPAY-312 · When broken period interest is computed during generation

`calculation` · trigger `called-by:make_repayment_schedule` · applies to Loan Repayment Schedule · confidence high

Broken period interest is computed on two paths. Before the row loop, it is computed when the recovery method is "Amortized Over Tenure" or "Add to First EMI", using `broken_period_interest_days`, whatever the schedule type. Inside the monthly day count of the schedule types "Monthly as per cycle date", "Line of Credit", "Monthly as per repayment start date" and "Pro-rated calendar months", it is computed again, or for the first time under other methods, when the additional days are positive, the schedule has no moratorium tenure and it is not a restructure. On the second path the additional days are then set to 0 for that call.

**Conditions**

- The second path runs only for monthly repayment frequency, and is not reached for a row that qualifies under [L-REPAY-308](/kb/rules/l-repay-3/#l-repay-308).
- Before the second path, a day count from the posting date replaces the normal one, and the additional days are set to 0, when they are negative, or positive on a non-restructured schedule with a moratorium tenure, or positive on a schedule of a full-rebuild restructure type (`REBUILD_SCHEDULE_TYPES`).

**Edge cases**

- With "Add to Last EMI" or a blank method the second path still records `broken_period_interest`; only "Upfront Deduction" adds a row for it there.
- "Amortized Over Tenure" divides the pre-loop amount by the number of periods, and "Add to First EMI" holds it for the first installment ([L-REPAY-275](/kb/rules/l-repay-3/#l-repay-275)).
- The stored number of days is reset to 0 when rows already exist or when it is negative.

**Evidence** [loan_repayment_schedule.py L712–727](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L712-L727) `LoanRepaymentSchedule.apply_broken_period_interest_method`; [loan_repayment_schedule.py L1156–1159](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1156-L1159) `LoanRepaymentSchedule.get_monthly_interest_days_and_months`; [loan_repayment_schedule.py L1164–1194](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1164-L1194) `LoanRepaymentSchedule.get_monthly_interest_days_and_months`; [loan_repayment_schedule.py L486–492](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L486-L492) `LoanRepaymentSchedule.make_repayment_schedule`; [loan_repayment_schedule.py L40–40](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L40-L40) `<module>`; [loan_repayment_schedule.py L1103–1104](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1103-L1104) `LoanRepaymentSchedule.get_days_and_months`

**Tests cited** `TestLoanInterestAndClassification.test_broken_period_interest_for_add_to_first_emi`

---

<a id="l-repay-313"></a>

### L-REPAY-313 · Rows with nothing payable are stored as already demanded

`state` · trigger `called-by:add_repayment_schedule_row` · applies to Loan Repayment Schedule · confidence high

When a row is added to a schedule, its demand-generated flag (`demand_generated`) is forced to 1 if the moratorium type is "EMI", a moratorium end date is set and the payment date is on or before it, or if the date is a skipped installment of an Installment Skip. This overrides the value passed by the caller, so no demand is later raised for the row. Otherwise the caller's value is kept, 0 by default. A missing target table means the customer table `repayment_schedule`.

**Conditions**

- `moratorium_type` is "EMI" and the payment date is not after `moratorium_end_date`, or the date is skipped ([L-REPAY-247](/kb/rules/l-repay-3/#l-repay-247)).

**Edge cases**

- A "Principal" moratorium does not set the flag, because interest is still payable.
- The moratorium test here does not look at the repayment frequency or the moratorium tenure.

**Evidence** [loan_repayment_schedule.py L1297–1320](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1297-L1320) `LoanRepaymentSchedule.add_repayment_schedule_row`

---

<a id="l-repay-314"></a>

### L-REPAY-314 · Share scaling, row total and row storage

`calculation` · trigger `called-by:make_repayment_schedule, add_rows_from_prev_disbursement, add_broken_period_interest, copy_completed_rows` · applies to Loan Repayment Schedule · confidence high

Before a row is stored, its interest and principal are each multiplied by the passed share percentage divided by 100 (both 100 by default). The row total is then recomputed as principal plus interest plus charges, with missing charges as 0, and the total passed by the caller is ignored. No rounding is applied, charges are not scaled by any share, and the balance and day count are stored as passed. The first co-lender row with no partner monthly amount yet recorded sets `partner_monthly_repayment_amount` to its total.

**Edge cases**

- The partner amount is filled whenever it is empty or 0, so a first co-lender total of 0 lets a later row set it.
- An already filled partner amount is not recalculated by this step.
- The co-lender pass passes the same disbursement charges on its first row, so they are not split between lender and partner.
- Rows copied by an Installment Skip keep their charges and demand flag; their total is recomputed from the copied parts.

**Formula**

interest = interest * interest_share / 100; principal = principal * principal_share / 100; total = principal + interest + charges

**Evidence** [loan_repayment_schedule.py L1297–1341](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1297-L1341) `LoanRepaymentSchedule.add_repayment_schedule_row`; [loan_repayment_schedule.py L560–560](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L560-L560) `LoanRepaymentSchedule.make_repayment_schedule`; [loan_installment_skip_request.py L552–561](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L552-L561) `SkipScheduleRows.copy_completed_rows`

---

<a id="l-repay-315"></a>

### L-REPAY-315 · Counting the customer rows of a schedule

`state` · trigger `called-by:add_repayment_schedule_row` · applies to Loan Repayment Schedule · confidence high

Every row added to the customer table increases a transient counter, `number_of_rows`, by 1; co-lender rows are not counted, and the payment date passed to the counter is not used. The counter is reset to 0 at the start of validation and again on submit. At the end of customer row generation for a restructured schedule, `repayment_periods` is set to this count, so it includes copied, skipped-moratorium and broken period rows added to the customer table.

**Conditions**

- The row goes to a table other than `colender_schedule`.

**Edge cases**

- An unrestructured schedule keeps its own `repayment_periods` at this point.
- The submit step of an early payment schedule also derives the period count from this counter after resetting it ([L-REPAY-255](/kb/rules/l-repay-3/#l-repay-255)).

**Formula**

repayment_periods = number_of_rows (restructured schedules)

**Evidence** [loan_repayment_schedule.py L1346–1347](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1346-L1347) `LoanRepaymentSchedule.increment_number_of_rows`; [loan_repayment_schedule.py L1343–1344](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L1343-L1344) `LoanRepaymentSchedule.add_repayment_schedule_row`; [loan_repayment_schedule.py L106–106](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L106-L106) `LoanRepaymentSchedule.validate`; [loan_repayment_schedule.py L150–152](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L150-L152) `LoanRepaymentSchedule.on_submit`; [loan_repayment_schedule.py L654–663](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/loan_repayment_schedule.py#L654-L663) `LoanRepaymentSchedule.make_repayment_schedule`

---
