---
title: "L-ACCRUAL: rules 121 to 240"
description: "Rule catalogue for Interest accrual, demands, restructuring, write-off and classification, part 2 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 4 for [Interest accrual, demands, restructuring, write-off and classification](/kb/lending/l-accrual/). Source: `frappe/lending` at `f81a4491e1cb`.

<a id="l-accrual-121"></a>

### L-ACCRUAL-121 · Repost repairs unbalanced ledger of cancelled accruals on written-off or settled loans

`posting` · trigger `on_submit` · applies to Loan Accrual Repost, Loan Interest Accrual · confidence high

For a Written Off or Settled loan with a non-settlement write-off, a cancelled accrual (document status 2) is checked by summing the debits and credits that its voucher has on the `interest_accrued_account` of its Loan Product. If debit and credit differ, the system posts ledger entries for the cancelled accrual again when credit exceeds debit, and posts its cancellation entries when debit exceeds credit. Equal totals, or no rows on that account, leave the accrual alone.

**Conditions**

- The loan status is Written Off or Settled and a write-off date was found (see the preceding repost rule)
- The accrual document status is 2

**Edge cases**

- The sums include ledger rows already flagged as cancelled because no cancelled filter is applied.
- The raw `interest_accrued_account` field of the product is read; the same-as-regular account substitution is not involved for this field.

**Open questions**

- How the debit and credit comparison behaves when the account has no rows depends on the framework returning two empty sums, which compare as equal.

**Evidence** [loan_accrual_repost.py L64–84](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_accrual_repost/loan_accrual_repost.py#L64-L84) `LoanAccrualRepost.repost_interest_accruals`

---

<a id="l-accrual-122"></a>

### L-ACCRUAL-122 · Repost for a running loan fills in missing accrual ledger entries

`posting` · trigger `on_submit` · applies to Loan Accrual Repost, Loan Interest Accrual · confidence high

For a loan with status Disbursed or Active, the repost makes ledger entries for every submitted Normal Interest accrual in the date range that has no uncancelled general ledger entry. Accruals that already have one, and accruals that are draft or cancelled, are skipped. Loans in any other status, for example Partially Disbursed or Closed, are not processed at all.

**Edge cases**

- No existing ledger entry is ever reversed on this branch.

**Evidence** [loan_accrual_repost.py L86–96](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_accrual_repost/loan_accrual_repost.py#L86-L96) `LoanAccrualRepost.repost_interest_accruals`

---

<a id="l-accrual-123"></a>

### L-ACCRUAL-123 · Foreclosure adjustment gets a security deposit row automatically

`defaulting` · trigger `validate` · applies to Loan Adjustment · confidence high

On every validation of a Loan Adjustment the amounts due on the loan are computed as of the posting date (`posting_date`). If a foreclosure type is chosen and no row of the adjustments table has the repayment type Security Deposit Adjustment, a row of that type is inserted as the first row, with amount equal to `available_security_deposit` of those amounts (0 if absent). The foreclosure shortfall check then runs. Without a foreclosure type nothing is added and nothing is checked.

**Conditions**

- `foreclosure_type` is filled for the row insertion and the check

**Edge cases**

- The row is inserted even when the available deposit is 0.
- An existing deposit row is kept with whatever amount the user entered; it is not compared with the available deposit here.
- Computing the amounts requires read permission on the Loan.

**Evidence** [loan_adjustment.py L35–50](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_adjustment/loan_adjustment.py#L35-L50) `LoanAdjustment.validate`; [loan_repayment.py L3244–3272](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3244-L3272) `calculate_amounts`

**Tests cited** `TestLoanAdjustment.test_auto_security_deposit_adjust_within_auto_write_off_limit`

---

<a id="l-accrual-124"></a>

### L-ACCRUAL-124 · Foreclosure shortfall may not exceed the product auto write-off amount

`validation` · trigger `validate` · applies to Loan Adjustment · confidence high

For a foreclosure adjustment the total net payable is pending principal plus demanded interest, penalty, unaccrued interest, unbooked interest, unbooked penalty and payable charges, minus the available security deposit, rounded to the currency precision (system default `currency_precision`, 2 if unset). The adjustment amount is the sum of the individually rounded, non-empty amounts of all rows except Security Deposit Adjustment rows. The shortfall is the difference, rounded. The adjustment is refused when the shortfall is strictly greater than the `write_off_amount` of the loan product (0 if unset).

**Conditions**

- Called only when `foreclosure_type` is filled

**Settings**

- Loan Product `write_off_amount`: largest shortfall accepted.

**Refused when**

- The shortfall exceeds the auto write-off limit of the loan product; the user is told the net payable, the adjustment total, the shortfall and the limit.

**Edge cases**

- A negative shortfall (rows exceed what is payable) passes this check.
- The deposit subtracted is the computed available deposit, not the amount of the deposit row.

**Formula**

shortfall = round(pending_principal + interest + penalty + unaccrued_interest + unbooked_interest + unbooked_penalty + charges - deposit) - round(sum(rows except deposit rows)); refuse if shortfall &gt; write_off_amount

**Evidence** [loan_adjustment.py L52–92](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_adjustment/loan_adjustment.py#L52-L92) `LoanAdjustment.validate_foreclosure_adjustment`; [loan_adjustment.py L38–38](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_adjustment/loan_adjustment.py#L38-L38) `LoanAdjustment.validate`

**Tests cited** `TestLoanAdjustment.test_validate_foreclosure_adjustment`

---

<a id="l-accrual-125"></a>

### L-ACCRUAL-125 · Submitting a Loan Adjustment creates one repayment per non-zero row

`posting` · trigger `on_submit` · applies to Loan Adjustment, Loan Repayment · confidence high

When a Loan Adjustment is submitted, the system creates and submits a Loan Repayment for each row of the adjustments table with a non-zero amount, in table order. Each repayment takes the loan, the adjustment posting date as value date, the row repayment type and amount, a link back to the adjustment (`loan_adjustment`), the chosen payment account and the loan disbursement. The repayment is inserted already submitted with `offset_based_on_npa` set to 1. Rows with an empty or zero amount are skipped.

**Porting notes**

- All repayments are created inside the submit transaction of the adjustment, so a refusal in any one aborts the whole submit.
- The cited code defines no cancel handler on Loan Adjustment; cancelling the linked repayments is left to the user and the framework link checks.

**Evidence** [loan_adjustment.py L94–105](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_adjustment/loan_adjustment.py#L94-L105) `LoanAdjustment.on_submit`; [loan_restructure.py L965–1005](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L965-L1005) `create_loan_repayment`

**Tests cited** `TestLoanAdjustment.test_loan_adjustment_submit`

---

<a id="l-accrual-126"></a>

### L-ACCRUAL-126 · Loan Adjustment form pick lists

`defaulting` · trigger `client` · applies to Loan Adjustment · confidence high

On the Loan Adjustment form the loan picker offers only submitted loans (`docstatus` 1) whose status is neither Closed nor Draft. The payment account picker offers only non-group, enabled accounts. After a loan is chosen the disbursement picker is limited to disbursements of that loan (`against_loan`), and it is unfiltered when the loan is cleared. These filters exist only in the browser.

**Evidence** [loan_adjustment.js L4–46](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_adjustment/loan_adjustment.js#L4-L46) `<module>`

---

<a id="l-accrual-127"></a>

### L-ACCRUAL-127 · Balance adjustment amount must be positive

`validation` · trigger `validate` · applies to Loan Balance Adjustment · confidence high

A Loan Balance Adjustment is refused when its amount is zero and, separately, when its amount is negative. The direction of the adjustment is chosen with the adjustment type (Credit Adjustment or Debit Adjustment), never with a sign. After these two checks the missing values are filled in and the restructure-in-process check runs.

**Refused when**

- The amount is zero; the user is told it cannot be zero.
- The amount is negative; the user is told it cannot be negative.

**Evidence** [loan_balance_adjustment.py L46–52](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_balance_adjustment/loan_balance_adjustment.py#L46-L52) `LoanBalanceAdjustment.validate`

---

<a id="l-accrual-128"></a>

### L-ACCRUAL-128 · Balance adjustment defaults

`defaulting` · trigger `validate` · applies to Loan Balance Adjustment · confidence high

During validation an empty posting date becomes today, an empty cost center becomes the default cost center of the company, and an empty `adjustment_receivable_account` is taken from the `loan_account` field of the Loan. Values already entered are kept.

**Evidence** [loan_balance_adjustment.py L63–71](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_balance_adjustment/loan_balance_adjustment.py#L63-L71) `LoanBalanceAdjustment.set_missing_values`

---

<a id="l-accrual-129"></a>

### L-ACCRUAL-129 · No balance adjustment while a restructure is pending

`validation` · trigger `validate` · applies to Loan Balance Adjustment · confidence high

A Loan Balance Adjustment is refused when the loan has a submitted Loan Restructure with status Initiated whose name differs from the `reference_name` of the adjustment. An adjustment that references that very restructure is allowed.

**Refused when**

- A different restructure of the loan is in process; the user is told no loan adjustment can be made.

**Open questions**

- When `reference_name` is empty, the result of the not-equal filter against an empty value is decided by the framework query builder; the intent appears to be that any initiated restructure blocks.

**Evidence** [loan_balance_adjustment.py L73–78](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_balance_adjustment/loan_balance_adjustment.py#L73-L78) `LoanBalanceAdjustment.validate_if_restructure_in_process`

---

<a id="l-accrual-130"></a>

### L-ACCRUAL-130 · Submit and cancel update the adjustment total on the Loan

`state` · trigger `on_submit` · applies to Loan Balance Adjustment, Loan · confidence high

On submit the amount of a Loan Balance Adjustment is added to the Loan field `credit_adjustment_amount` for a Credit Adjustment, or to `debit_adjustment_amount` for a Debit Adjustment; on cancel the same amount is subtracted from that field. The new total is written directly to the Loan and no other Loan field is changed by this step. The general ledger entries are posted afterwards (made on submit, reversed on cancel).

**Porting notes**

- The Loan row is read and written without a lock, so two concurrent adjustments on one loan can lose an update.
- On cancel the links from general ledger and payment ledger entries are ignored so the cancellation is not blocked.

**Formula**

new total = old total + amount (submit) or old total - amount (cancel)

**Evidence** [loan_balance_adjustment.py L80–108](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_balance_adjustment/loan_balance_adjustment.py#L80-L108) `LoanBalanceAdjustment.set_status_and_amounts`; [loan_balance_adjustment.py L110–116](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_balance_adjustment/loan_balance_adjustment.py#L110-L116) `LoanBalanceAdjustment.get_values_on_cancel`; [loan_balance_adjustment.py L118–122](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_balance_adjustment/loan_balance_adjustment.py#L118-L122) `LoanBalanceAdjustment.get_values_on_submit`; [loan_balance_adjustment.py L54–56](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_balance_adjustment/loan_balance_adjustment.py#L54-L56) `LoanBalanceAdjustment.on_submit`; [loan_balance_adjustment.py L58–61](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_balance_adjustment/loan_balance_adjustment.py#L58-L61) `LoanBalanceAdjustment.on_cancel`

---

<a id="l-accrual-131"></a>

### L-ACCRUAL-131 · Submitting an adjustment on a running demand loan first accrues interest up to the previous day

`automation` · trigger `on_submit` · applies to Loan Balance Adjustment, Loan Interest Accrual · confidence high

On submit, if the loan status is Disbursed or Partially Disbursed and the loan is not a term loan, the system runs interest accrual for that loan up to the day before the adjustment posting date, tagging the accruals with accrual type equal to the adjustment type. The accrual runs before the new adjustment total is written to the Loan, so it uses the principal as it was before this adjustment. Term loans, loans in other statuses (including Active) and cancellation trigger no accrual.

**Evidence** [loan_balance_adjustment.py L118–131](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_balance_adjustment/loan_balance_adjustment.py#L118-L131) `LoanBalanceAdjustment.get_values_on_submit`; [process_loan_interest_accrual.py L62–81](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_interest_accrual/process_loan_interest_accrual.py#L62-L81) `process_loan_interest_accrual_for_loans`; [loan_balance_adjustment.py L98–108](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_balance_adjustment/loan_balance_adjustment.py#L98-L108) `LoanBalanceAdjustment.set_status_and_amounts`

---

<a id="l-accrual-132"></a>

### L-ACCRUAL-132 · Balance adjustment general ledger entries

`posting` · trigger `on_submit` · applies to Loan Balance Adjustment · confidence high

A Loan Balance Adjustment posts two general ledger lines of the full amount, not merged, against the Loan. A Credit Adjustment credits the `adjustment_receivable_account` with the applicant as party and debits the `adjustment_account`; a Debit Adjustment debits the receivable account and credits the adjustment account. The remarks name the adjustment type, the loan and, when given, the reference number. Both lines carry the cost center and the adjustment posting date. On cancel the same lines are passed with the cancel flag to reverse them. Nothing is posted when loan accounting is disabled for the company.

**Settings**

- Company `enable_loan_accounting`: when off, no ledger entries are made.

**Edge cases**

- No currency conversion is applied: the account currency amounts equal the entered amount.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | adjustment account (credit adjustment) or adjustment receivable account (debit adjustment) | adjustment receivable account (credit adjustment) or adjustment account (debit adjustment) | the adjustment amount; debit and credit in account currency are set to the same figure | cancel reverses both lines |

**Evidence** [loan_balance_adjustment.py L133–178](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_balance_adjustment/loan_balance_adjustment.py#L133-L178) `LoanBalanceAdjustment.make_gl_entries`; [loan_controller.py L10–12](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/controllers/loan_controller.py#L10-L12) `LoanController.make_gl_entries`; [utils.py L397–398](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L397-L398) `loan_accounting_enabled`

---

<a id="l-accrual-133"></a>

### L-ACCRUAL-133 · Demand outstanding and posting date are reset on validate

`defaulting` · trigger `validate` · applies to Loan Demand · confidence high

When a Loan Demand is validated, `outstanding_amount` is set to `demand_amount` minus `paid_amount` (missing values count as 0, no rounding), `partner_share_allocated` is set to 0, and `posting_date` is set to today. Any posting date supplied by the caller, including a migration or run date, is therefore overwritten; `demand_date` is left as given.

**Edge cases**

- A demand created with `paid_amount` equal to the demand amount is born with zero outstanding.

**Formula**

outstanding = demand_amount - paid_amount

**Evidence** [loan_demand.py L63–67](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L63-L67) `LoanDemand.validate`; [loan_demand.py L76–80](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L76-L80) `LoanDemand.validate`

---

<a id="l-accrual-134"></a>

### L-ACCRUAL-134 · Co-lender share copied onto an EMI demand

`calculation` · trigger `validate` · applies to Loan Demand · confidence high

For a demand of a co-lent loan (`loan_partner` filled) with demand type EMI, `partner_share` is read from the Co-Lender Schedule row whose parent is the repayment schedule of the demand and whose payment date equals the demand date: the `principal_amount` column for a Principal demand and the `interest_amount` column for an Interest demand. Other demand types get no partner share.

**Edge cases**

- If no matching row exists the share stays empty.
- An EMI demand with a subtype other than Principal or Interest would fail here, because no column is chosen for it.

**Evidence** [loan_demand.py L69–80](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L69-L80) `LoanDemand.validate`

---

<a id="l-accrual-135"></a>

### L-ACCRUAL-135 · Demand submit posts accrued-to-receivable entries and marks the installment demanded

`posting` · trigger `on_submit` · applies to Loan Demand · confidence high

On submit, a Loan Demand posts general ledger entries only when its `demand_subtype` is Principal, Interest, Penalty or Additional Interest (charge demands, whose subtype is the charge name, post nothing here). It then sets `demand_generated` to 1 on the linked Repayment Schedule row, if the demand has a `repayment_schedule_detail`.

**Evidence** [loan_demand.py L87–90](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L87-L90) `LoanDemand.on_submit`; [loan_demand.py L106–110](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L106-L110) `LoanDemand.update_repayment_schedule`

---

<a id="l-accrual-136"></a>

### L-ACCRUAL-136 · Interest demand from a demand run triggers accrual up to the previous day

`automation` · trigger `on_submit` · applies to Loan Demand, Loan Interest Accrual · confidence high

After submit, when no repost is running (`on_repost` flag not set), the demand type is EMI or Normal, the subtype is Interest and the demand was created by a Process Loan Demand, the system runs interest accrual for the same loan and disbursement up to the day before the demand date. It passes `from_demand`, so this run computes no penal interest. Demands created any other way trigger no accrual.

**Evidence** [loan_demand.py L92–104](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L92-L104) `LoanDemand.on_submit`; [loan_interest_accrual.py L1031–1047](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1031-L1047) `process_interest_accrual_batch`

---

<a id="l-accrual-137"></a>

### L-ACCRUAL-137 · Cancelling a demand reverses its ledger entries, now or later

`posting` · trigger `on_cancel` · applies to Loan Demand · confidence high

When a Loan Demand is cancelled, the reversal of its general ledger entries is done immediately and `is_gl_cancelled` is set to 1, unless asynchronous reversal is enabled for the company as of today and the code is not running tests; in that case nothing is reversed now and the flag stays 0 for a later background job. In both cases the linked Repayment Schedule row gets `demand_generated` set back to 0 and a credit note is considered for charge demands.

**Settings**

- Company `enable_async_gl_reversal` together with `async_gl_reversal_start_date`: defer reversal when today is on or after the start date; without a start date reversal stays immediate.

**Porting notes**

- The deferred job takes cancelled documents with `is_gl_cancelled` 0, at most 5000 per run, locks each, reverses and commits one at a time.

**Evidence** [loan_demand.py L112–120](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L112-L120) `LoanDemand.on_cancel`; [loan_demand.py L122–123](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L122-L123) `LoanDemand.queue_cancel_gl`; [loan_demand.py L106–110](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L106-L110) `LoanDemand.update_repayment_schedule`; [utils.py L401–416](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L401-L416) `async_gl_reversal_enabled`; [utils.py L536–555](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L536-L555) `process_cancelled_documents`

---

<a id="l-accrual-138"></a>

### L-ACCRUAL-138 · Cancelling a charge demand raises a credit note for its invoice

`posting` · trigger `on_cancel` · applies to Loan Demand, Sales Invoice · confidence high

On cancel, only a demand of type Charges whose linked Sales Invoice is submitted gets a credit note: a return invoice for the applicant against that invoice, for the item named by the demand subtype, using the rate and income account of the original invoice line, dated today or the demand date if that is later.

**Edge cases**

- Charge demands without a submitted invoice (for example when loan accounting is off) are cancelled without any credit note.

**Evidence** [loan_demand.py L125–137](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L125-L137) `LoanDemand.make_credit_note`; [loan_demand.py L664–698](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L664-L698) `make_credit_note`

---

<a id="l-accrual-139"></a>

### L-ACCRUAL-139 · When a demand posts no ledger entries: accounting off, consolidation, imported

`posting` · trigger `on_submit, on_cancel` · applies to Loan Demand · confidence high

A Loan Demand makes or reverses no general ledger entries when loan accounting is disabled for the company, or when ledger consolidation applies to its `demand_date` (company flag on, start date set, date on or after it), in which case both posting and reversal are left to the consolidation job. Imported demands (`is_imported`) and documents handled during a data import are also skipped, on submit and on cancel. Entries are never merged.

**Settings**

- Company `enable_loan_accounting`; Company `loan_gl_consolidation` with `loan_gl_consolidation_start_date`.

**Edge cases**

- Consolidation is tested against `demand_date`, not `posting_date`, which is always today.

**Evidence** [loan_demand.py L139–151](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L139-L151) `LoanDemand.make_gl_entries`; [loan_controller.py L10–27](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/controllers/loan_controller.py#L10-L27) `LoanController.make_gl_entries`; [utils.py L419–438](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L419-L438) `gl_consolidation_enabled`; [utils.py L397–398](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L397-L398) `loan_accounting_enabled`

---

<a id="l-accrual-140"></a>

### L-ACCRUAL-140 · Demands that produce no ledger lines

`posting` · trigger `called-by:LoanDemand.make_gl_entries` · applies to Loan Demand · confidence high

No ledger lines are built for a demand with subtype Principal, for a demand of type Charges, or for any demand of a loan whose status is Written Off. The status test applies on cancel as well, so cancelling a demand after its loan is written off reverses nothing.

**Edge cases**

- Principal is already carried on the loan account from disbursement, so an installment principal demand has no accounting effect.

**Open questions**

- Whether skipping reversal for written-off loans is intended cannot be established from the code.

**Evidence** [loan_demand.py L156–164](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L156-L164) `LoanDemand.build_gl_map`

---

<a id="l-accrual-141"></a>

### L-ACCRUAL-141 · Account pair for interest, penalty and additional interest demands

`posting` · trigger `on_submit, on_cancel` · applies to Loan Demand · confidence high

For an Interest demand the debit is the `interest_receivable_account` and the credit the `interest_accrued_account`; for a Penalty demand they are `penalty_receivable_account` and `penalty_accrued_account`; for Additional Interest they are `additional_interest_receivable` and `additional_interest_accrued`, all from the Loan Product. When the product says same as regular interest accounts, the lookup substitutes the regular account for the special one. Posting is refused if either account of the pair is missing.

**Settings**

- Loan Product `same_as_regular_interest_accounts`: use the regular interest accounts instead of the special ones.

**Refused when**

- The accrual account for the demand subtype is not set on the Loan Product; the user is asked to set it.
- The receivable account for the demand subtype is not set on the Loan Product; the user is asked to set it.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | receivable account of the demand subtype | accrued account of the demand subtype | demand amount in company currency | cancel reverses the pair |

**Evidence** [loan_demand.py L173–199](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L173-L199) `LoanDemand.build_gl_map`; [loan_product.py L227–238](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L227-L238) `get_loan_product_accounts`

---

<a id="l-accrual-142"></a>

### L-ACCRUAL-142 · Broken period interest demand posts two pairs of entries

`posting` · trigger `on_submit, on_cancel` · applies to Loan Demand · confidence high

A demand of type BPI (broken period interest) with subtype Interest posts two pairs for the demand amount. First it debits `broken_period_interest_recovery_account` and credits `interest_receivable_account`, the credit line carrying the applicant as party. Second it debits `interest_receivable_account` and credits `interest_accrued_account`. The net effect is a debit to the recovery account and a credit to interest accrued.

**Refused when**

- Either account of the first pair is missing on the Loan Product.
- The receivable account of the first pair is missing on the Loan Product.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | broken period interest recovery account, then interest receivable | interest receivable, then interest accrued | demand amount | cancel reverses all four lines |

**Evidence** [loan_demand.py L169–172](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L169-L172) `LoanDemand.build_gl_map`; [loan_demand.py L180–213](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L180-L213) `LoanDemand.build_gl_map`; [loan_demand.py L220–251](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L220-L251) `LoanDemand.add_gl_entries`

---

<a id="l-accrual-143"></a>

### L-ACCRUAL-143 · Line details of demand ledger entries

`posting` · trigger `called-by:LoanDemand.build_gl_map` · applies to Loan Demand · confidence high

Each demand pair is added only if `demand_amount` rounded to currency precision (2 if unset) is not zero, and the unrounded amount is posted. Both lines reference the Loan as the against voucher and carry the demand cost center; the posting date is the demand `posting_date` while the document status is 1 and today otherwise (as on cancel). The debit line always carries the applicant as party; the credit line has a party only for BPI demands.

**Evidence** [loan_demand.py L215–253](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L215-L253) `LoanDemand.add_gl_entries`; [loan_demand.py L166–172](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L166-L172) `LoanDemand.build_gl_map`

---

<a id="l-accrual-144"></a>

### L-ACCRUAL-144 · Daily demand run for term loans: selection and batching

`automation` · trigger `called-by:ProcessLoanDemand.on_submit` · applies to Loan Demand, Loan, Process Loan Demand · confidence high

Term loan demands are generated for the loans returned by the open-loan query, optionally limited to a loan product or one loan. With a named loan the work runs at once in the current request; otherwise the loans are split into batches of 5000 and each batch is queued on the long queue, starting after the current transaction commits. The optional loan disbursement restricts the schedules processed.

**Edge cases**

- A named loan that does not qualify yields an empty list and produces no demand.

**Evidence** [loan_demand.py L256–285](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L256-L285) `make_loan_demand_for_term_loans`; [process_loan_demand.py L30–37](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_demand/process_loan_demand.py#L30-L37) `ProcessLoanDemand.on_submit`

---

<a id="l-accrual-145"></a>

### L-ACCRUAL-145 · Which loans are open for demand generation

`automation` · trigger `called-by:make_loan_demand_for_term_loans` · applies to Loan, Loan Demand · confidence high

A loan is picked for demand generation when it is submitted, its status is Disbursed, Partially Disbursed or Active, and its term-loan flag matches the run. Term loans must also have `excess_amount_paid` of 0 or less, or a repayment schedule type of Line of Credit; demand loans have no such condition. Optional filters restrict by loan product and by loan name, and results are ordered by applicant.

**Edge cases**

- Frozen loans are still selected; the freeze date is applied per installment later.

**Evidence** [loan_demand.py L497–520](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L497-L520) `get_open_loans`

---

<a id="l-accrual-146"></a>

### L-ACCRUAL-146 · Which installments are due for demand

`automation` · trigger `called-by:process_term_loan_batch` · applies to Loan Demand, Loan Repayment Schedule · confidence high

For a batch of loans, only submitted repayment schedules with status Active are used (optionally of one disbursement). Their Repayment Schedule rows with `payment_date` on or before the run posting date and `demand_generated` equal to 0 are taken in payment date order and locked for update. If no schedule matches, nothing happens.

**Porting notes**

- The row lock prevents two concurrent runs from demanding the same installment until the first commits.

**Evidence** [loan_demand.py L293–341](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L293-L341) `process_term_loan_batch`

---

<a id="l-accrual-147"></a>

### L-ACCRUAL-147 · Frozen loan: installments from the freeze date are not demanded

`validation` · trigger `called-by:process_term_loan_batch` · applies to Loan Demand, Loan · confidence high

Each loan has its `freeze_date` read once for the batch. An installment is skipped without any demand when the freeze date is set and is on or before the installment `payment_date`; installments due before the freeze date are demanded normally. Skipped rows stay undemanded.

**Evidence** [loan_demand.py L291–291](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L291-L291) `process_term_loan_batch`; [loan_demand.py L349–354](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L349-L354) `process_term_loan_batch`; [loan_demand.py L701–706](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L701-L706) `get_freeze_date_map`

---

<a id="l-accrual-148"></a>

### L-ACCRUAL-148 · Interest and principal demands raised per installment

`posting` · trigger `called-by:process_term_loan_batch` · applies to Loan Demand, Loan Repayment Schedule · confidence high

For each due installment a demand is raised for `interest_amount` (subtype Interest) when non-zero and another for `principal_amount` (subtype Principal) when non-zero, each rounded to currency precision, dated on the payment date and linked to the schedule, disbursement, schedule row and process run. The type is EMI, except that a row with no principal and a payment date before the schedule `repayment_start_date` is typed BPI and is created already paid (paid amount equals the unrounded interest).

**Edge cases**

- A row whose principal and interest are both zero gets no demand, so it is never marked as demanded and is read again on every later run.

**Evidence** [loan_demand.py L356–394](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L356-L394) `process_term_loan_batch`; [loan_demand.py L308–315](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L308-L315) `process_term_loan_batch`

**Tests cited** `TestLoanDemand.test_demands_made_for_installments_accrued_in_v15`

---

<a id="l-accrual-149"></a>

### L-ACCRUAL-149 · Error isolation, commits and installment counters in the term demand batch

`automation` · trigger `called-by:process_term_loan_batch` · applies to Loan Demand, Loan Repayment Schedule · confidence high

When the batch holds more than one loan, the work is committed after each installment; an error on an installment is logged against its loan and rolled back, and processing continues. When the batch holds a single loan the error is raised to the caller. After the last due row of a schedule has been handled, even if some rows were skipped or failed in a multi-loan batch, the installment counters of the loan are refreshed (and committed in a multi-loan batch); they are not refreshed if the error is raised.

**Refused when**

- In a single-loan run any error from creating a demand propagates and aborts the run.

**Edge cases**

- The counter refresh is called with the loan only, without a disbursement, even for a Line of Credit with several schedules.

**Porting notes**

- The error log is written before the rollback; whether the log entry survives depends on the framework logging behaviour.

**Evidence** [loan_demand.py L343–350](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L343-L350) `process_term_loan_batch`; [loan_demand.py L396–417](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L396-L417) `process_term_loan_batch`

---

<a id="l-accrual-150"></a>

### L-ACCRUAL-150 · Installment counters on the repayment schedule

`calculation` · trigger `called-by:process_term_loan_batch, reverse_demands` · applies to Loan Repayment Schedule · confidence high

The counters are computed from submitted EMI demands of the loan that have a schedule row, grouped by schedule row and demand date: each group counts as raised, as paid when its summed outstanding (rounded to currency precision) is 0 or less, else as overdue. The three totals (`total_installments_raised`, `total_installments_paid`, `total_installments_overdue`) are written to one submitted Active schedule of the loan (or of the disbursement when given); if none exists nothing is written.

**Evidence** [loan_repayment.py L3316–3375](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3316-L3375) `update_installment_counts`; [loan_demand.py L268–270](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L268-L270) `make_loan_demand_for_term_loans`

---

<a id="l-accrual-151"></a>

### L-ACCRUAL-151 · Demand run for demand (non-term) loans: batching

`automation` · trigger `called-by:ProcessLoanDemand.on_submit` · applies to Loan Demand, Loan, Process Loan Demand · confidence high

Demand loan interest demands are generated for the open non-term loans, optionally one named loan. A named loan is handled at once; otherwise batches of 5000 are queued on the long queue after commit. Process Loan Demand does not pass its loan product to this step, so a product-limited run still raises demands for demand loans of every product.

**Edge cases**

- The disbursement chosen on the process document is not applied to demand loans.

**Evidence** [loan_demand.py L420–442](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L420-L442) `make_loan_demand_for_demand_loans`; [process_loan_demand.py L30–42](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_demand/process_loan_demand.py#L30-L42) `ProcessLoanDemand.on_submit`

---

<a id="l-accrual-152"></a>

### L-ACCRUAL-152 · A failing demand loan does not stop the batch

`automation` · trigger `called-by:make_loan_demand_for_demand_loans` · applies to Loan Demand, Loan · confidence high

Demand loans are processed one by one; any error is caught, logged against the loan, and the next loan is processed. The error is not raised even when only one loan was requested, and no commit or rollback is issued in this loop.

**Porting notes**

- Writes made for the failing loan before the error stay in the open transaction.

**Evidence** [loan_demand.py L445–455](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L445-L455) `process_demand_loan_batch`

---

<a id="l-accrual-153"></a>

### L-ACCRUAL-153 · Interest demand amount of a demand loan

`calculation` · trigger `called-by:process_demand_loan_batch` · applies to Loan Demand, Loan Interest Accrual · confidence high

The pending interest of a demand loan is the sum of its submitted, non-imported Normal Interest accruals dated before the posting date and, if there was an earlier Interest demand (the latest `demand_date` on or before the posting date), on or after that demand date. It is capped at the undemanded interest: all such accruals before the posting date minus all submitted, non-imported Interest demands dated on or before it, rounded to currency precision (2 if unset) and floored at 0. The smaller value, rounded, is demanded as a Normal demand with subtype Interest dated on the posting date; a zero result creates nothing.

**Edge cases**

- The accrual of the posting date itself is excluded.
- An accrual dated on the last demand date is included in the first figure; the cap removes it if already demanded.

**Formula**

demand = round(min(accrued from the last demand date up to before posting_date, max(round(all accrued before posting_date - already demanded), 0)))

**Evidence** [loan_demand.py L458–489](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L458-L489) `make_loan_demand_for_demand_loan`; [loan_repayment.py L3480–3503](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3480-L3503) `get_accrued_interest`; [utils.py L82–95](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/utils.py#L82-L95) `get_last_demand_date_map`; [loan_demand.py L540–541](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L540-L541) `create_loan_demand`

**Tests cited** `TestLoanInterestAccrual.test_demand_loan_interest_demand`, `TestLoanDemand.test_next_installment_after_v15_accruals_gets_normal_demand`

---

<a id="l-accrual-154"></a>

### L-ACCRUAL-154 · Creating a loan demand

`posting` · trigger `called-by:process_term_loan_batch, make_loan_demand_for_demand_loan and other loan processes` · applies to Loan Demand · confidence high

The common routine that creates demands does nothing and returns nothing when the amount is empty or zero. Otherwise it creates a Loan Demand with the given loan, schedule, disbursement, schedule row, demand date, type, subtype, invoice, process run, paid amount, repayment, imported flag and partial pre-paid interest flag, sets `demand_amount` to the amount rounded to currency precision (2 if unset), saves and submits it, and returns its name. During a repost, change notifications are suppressed.

**Edge cases**

- A negative amount is not rejected by this routine.
- The posting date passed in is replaced with today by document validation.

**Evidence** [loan_demand.py L523–565](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L523-L565) `create_loan_demand`

---

<a id="l-accrual-155"></a>

### L-ACCRUAL-155 · Reversing demands: date window and type filters

`state` · trigger `called-by:repayment, repost, restructure, schedule cancel and loan freeze processes` · applies to Loan Demand · confidence high

Demand reversal selects submitted demands of the loan whose `demand_date` is on or after midnight of the given date; with `on_settlement_or_closure` the window starts one day later. Optional filters narrow by originating repayment, imported flag, demand type (asking for Penalty also takes Additional Interest), repayment schedule and disbursement. Each selected demand is locked, has link checks disabled and is cancelled, which reverses its ledger entries as for any cancelled demand.

**Edge cases**

- The time of day of the given date is dropped.

**Porting notes**

- Cancellations are processed one document at a time inside the calling transaction unless the caller queued the whole call.

**Evidence** [loan_demand.py L568–604](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L568-L604) `reverse_demands`; [loan_demand.py L611–626](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L611-L626) `reverse_demands`

---

<a id="l-accrual-156"></a>

### L-ACCRUAL-156 · Reversing demands including future ones

`state` · trigger `called-by:LoanRepayment reversal of future accruals and demands, penal reversal on repayment` · applies to Loan Demand · confidence high

With `future_demands` set, the on-or-after date condition is replaced by an either-or condition: demands of the named repayment schedule (any date) or demands dated strictly after the given date; without a schedule only demands strictly after the date are selected. The other filters still apply.

**Evidence** [loan_demand.py L603–609](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L603-L609) `reverse_demands`

---

<a id="l-accrual-157"></a>

### L-ACCRUAL-157 · Installment counters refreshed after demand reversal

`calculation` · trigger `called-by:reverse_demands` · applies to Loan Demand, Loan Repayment Schedule · confidence high

If any cancelled demand was an EMI demand with a schedule row, the installment counters are recomputed: per affected disbursement when the loan repayment schedule type is Line of Credit, otherwise once for the loan. If none was, no counter is touched.

**Evidence** [loan_demand.py L628–638](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L628-L638) `reverse_demands`

---

<a id="l-accrual-158"></a>

### L-ACCRUAL-158 · Building a credit note for loan charges

`posting` · trigger `called-by:LoanDemand.make_credit_note, LoanRepayment.make_credit_note_for_charge_waivers` · applies to Sales Invoice, Loan Demand · confidence high

A credit note is a return Sales Invoice for the loan against the original invoice, with its own outstanding not updated separately (`update_outstanding_for_self` 0), the same receivable account (`debit_to`), and one item line of quantity -1. The line rate is the given amount or else the original line rate, and its income account is the waiver account or else the original one. Without a supplied posting date it is today, or the demand date if later. The invoice is saved and submitted.

**Edge cases**

- When either the amount or the waiver account is missing, the original invoice line for the item is read; if no such line exists the call fails.

**Evidence** [loan_demand.py L641–698](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand/loan_demand.py#L641-L698) `make_credit_note`; [loan_repayment.py L694–706](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L694-L706) `LoanRepayment.make_credit_note_for_charge_waivers`

---

<a id="l-accrual-159"></a>

### L-ACCRUAL-159 · Default allocation order components

`defaulting` · trigger `validate` · applies to Loan Demand Offset Order · confidence high

A Loan Demand Offset Order saved with an empty components table gets two rows added in this order: Principal then Interest. A table that already has rows is not changed.

**Evidence** [loan_demand_offset_order.py L25–33](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_demand_offset_order/loan_demand_offset_order.py#L25-L33) `LoanDemandOffsetOrder.validate`

---

<a id="l-accrual-160"></a>

### L-ACCRUAL-160 · Accrual validation: defaults, mandatory amount and accrual date

`validation` · trigger `validate` · applies to Loan Interest Accrual · confidence high

On validation of a Loan Interest Accrual an empty `posting_date` becomes today and `accrual_date` is always set to today, replacing whatever the caller supplied. An accrual whose `interest_amount` is empty or zero is refused. An empty `last_accrual_date` is filled from the last-accrual-date logic for the loan, interest type and disbursement.

**Refused when**

- The interest amount is empty or zero; the user is told it is mandatory.

**Edge cases**

- A negative amount passes this check.
- The `accrual_date` argument of the creation routine therefore has no lasting effect.

**Evidence** [loan_interest_accrual.py L78–93](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L78-L93) `LoanInterestAccrual.validate`

---

<a id="l-accrual-161"></a>

### L-ACCRUAL-161 · Overlapping normal interest accruals are refused

`validation` · trigger `validate` · applies to Loan Interest Accrual · confidence medium

For Normal Interest accruals only, and once per document instance, saving is refused if a submitted Normal Interest accrual of the same loan and disbursement has a posting date on or after the new `start_date` and a start date on or before the new `posting_date`, comparing calendar dates with both ends inclusive. Penal interest accruals are not checked.

**Refused when**

- An existing submitted accrual overlaps the period; the user is shown the overlapping entries and the new period.

**Porting notes**

- The check is a plain read without a lock or unique constraint, so concurrent runs can still insert overlapping entries.

**Open questions**

- When the new entry has no `loan_disbursement`, the equality filter against an empty value is rendered by the query builder library; if it becomes an equals-null comparison the check never matches such entries. The demand loan path starts each period on the previous posting date, which would otherwise always overlap, so the check appears to be inactive for them.

**Evidence** [loan_interest_accrual.py L99–129](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L99-L129) `LoanInterestAccrual.validate_overlapping_accruals`; [loan_interest_accrual.py L95–97](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L95-L97) `LoanInterestAccrual.validate`

---

<a id="l-accrual-162"></a>

### L-ACCRUAL-162 · Submit of an accrual on an NPA loan moves it to interest suspense

`posting` · trigger `on_submit` · applies to Loan Interest Accrual, Journal Entry · confidence high

After posting its own ledger entries, an accrual with `is_npa` set and `unmark_npa` not set creates suspense journal entries, unless ledger consolidation applies to its posting date (then this is left to the monthly job) or the loan status is Written Off. The interest amount and additional interest are passed with the accrual date as journal posting date and the accrual posting date as value date; any interest type other than Normal Interest is treated as penal. The two resulting journal entry names are stored on the accrual.

**Conditions**

- `is_npa` set and `unmark_npa` not set
- Consolidation not applicable
- Loan status is not Written Off

**Evidence** [loan_interest_accrual.py L131–160](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L131-L160) `LoanInterestAccrual.on_submit`

---

<a id="l-accrual-163"></a>

### L-ACCRUAL-163 · Suspense journal entries for NPA accruals

`posting` · trigger `called-by:LoanInterestAccrual.on_submit` · applies to Journal Entry, Loan Interest Accrual · confidence high

With loan accounting enabled, a non-zero amount less the additional interest is journalled from the income account to the suspense account: interest income to `suspense_interest_income` for normal interest, penalty income to `penalty_suspense_account` for penal. A positive additional interest is journalled separately from `additional_interest_income` to `additional_interest_suspense`. A required suspense account that is missing on the product is refused.

**Refused when**

- The needed suspense account is not set on the Loan Product.
- The additional interest suspense account is not set on the Loan Product.

**Formula**

base journal amount = interest_amount - additional_interest

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | interest income or penalty income; additional interest income | interest suspense or penalty suspense; additional interest suspense | base amount and additional amount in company currency | cancel of the accrual cancels both journal entries |

**Evidence** [loan.py L2143–2187](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L2143-L2187) `make_suspense_journal_entry`; [loan_interest_accrual.py L148–157](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L148-L157) `LoanInterestAccrual.on_submit`

---

<a id="l-accrual-164"></a>

### L-ACCRUAL-164 · Cancelling an accrual reverses ledger and journal entries

`state` · trigger `on_cancel` · applies to Loan Interest Accrual, Journal Entry · confidence high

Cancelling an accrual reverses its general ledger entries immediately and sets `is_gl_cancelled` to 1, unless asynchronous reversal is enabled for the company as of today outside tests, when a background job does it later. Independently, when loan accounting is enabled, the linked `normal_interest_journal_entry` and `additional_interest_suspense_entry` journal entries are cancelled with link checks off (and without change notifications during a repost).

**Settings**

- Company `enable_async_gl_reversal` with `async_gl_reversal_start_date`.

**Edge cases**

- The accrual does not cancel any demand raised from it.

**Evidence** [loan_interest_accrual.py L162–181](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L162-L181) `LoanInterestAccrual.on_cancel`; [loan_interest_accrual.py L183–184](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L183-L184) `LoanInterestAccrual.queue_cancel_gl`; [utils.py L401–416](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L401-L416) `async_gl_reversal_enabled`; [utils.py L536–555](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L536-L555) `process_cancelled_documents`

---

<a id="l-accrual-165"></a>

### L-ACCRUAL-165 · Switches that stop or change accrual ledger posting

`posting` · trigger `on_submit, on_cancel` · applies to Loan Interest Accrual · confidence high

Accrual ledger entries are not made or reversed when loan accounting is disabled, or when consolidation applies to the accrual `posting_date` (the consolidation job then nets submissions and later cancellations). Cancelling an imported accrual (`is_imported`) reverses whatever ledger rows exist for the voucher, without rebuilding them. Submitting an imported accrual posts nothing.

**Settings**

- Company `enable_loan_accounting`, `loan_gl_consolidation`, `loan_gl_consolidation_start_date`.

**Evidence** [loan_interest_accrual.py L186–205](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L186-L205) `LoanInterestAccrual.make_gl_entries`; [loan_controller.py L10–27](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/controllers/loan_controller.py#L10-L27) `LoanController.make_gl_entries`; [utils.py L419–438](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L419-L438) `gl_consolidation_enabled`; [utils.py L397–398](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L397-L398) `loan_accounting_enabled`

**Tests cited** `TestVersion15Accruals.test_cancel_of_v15_accrual_reverses_its_gl`

---

<a id="l-accrual-166"></a>

### L-ACCRUAL-166 · No ledger for accruals dated on or after a write-off

`posting` · trigger `called-by:LoanInterestAccrual.make_gl_entries` · applies to Loan Interest Accrual · confidence high

For a loan with status Written Off, the latest `value_date` among its submitted Loan Write Off documents is looked up, and no ledger lines are built (on submit or cancel) for an accrual whose posting date is on or after it. Earlier-dated accruals are posted normally.

**Evidence** [loan_interest_accrual.py L209–220](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L209-L220) `LoanInterestAccrual.build_gl_map`

---

<a id="l-accrual-167"></a>

### L-ACCRUAL-167 · Accrual account selection and required accounts

`validation` · trigger `called-by:LoanInterestAccrual.make_gl_entries` · applies to Loan Interest Accrual · confidence high

Normal Interest uses the product `interest_accrued_account` and `interest_income_account`; every other interest type uses `penalty_accrued_account` and `penalty_income_account`. When the accrual carries an additional interest amount, `additional_interest_income` and `additional_interest_accrued` are required too. The accounts are read through the helper that applies the same-as-regular-accounts substitution. Posting is refused when a required account is missing.

**Settings**

- Loan Product `same_as_regular_interest_accounts`.

**Refused when**

- Normal interest without an interest accrued account on the product.
- Normal interest without an interest income account.
- Penal interest without a penalty accrued account.
- Penal interest without a penalty income account.
- Additional interest present without an additional interest income account (or the same-as-regular option).
- Additional interest present without an additional interest accrued account (or the same-as-regular option).

**Evidence** [loan_interest_accrual.py L222–277](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L222-L277) `LoanInterestAccrual.build_gl_map`; [loan_product.py L227–238](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_product/loan_product.py#L227-L238) `get_loan_product_accounts`

---

<a id="l-accrual-168"></a>

### L-ACCRUAL-168 · Ledger entries for the base part of an accrual

`posting` · trigger `on_submit, on_cancel` · applies to Loan Interest Accrual · confidence high

When `interest_amount` is non-zero, the base part is `interest_amount` minus `additional_interest_amount`; if it rounds to non-zero at currency precision, the accrued account is debited and the income account credited with the unrounded base part. Both lines are against the Loan, carry the cost center of the Loan, have remarks naming the period from `last_accrual_date` to `posting_date`, and are dated `accrual_date` while the document status is 1, else today. No party is set.

**Edge cases**

- An empty additional amount would have to be treated as 0; the stored currency field supplies that.

**Formula**

base = interest_amount - additional_interest_amount

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | interest accrued (or penalty accrued) | interest income (or penalty income) | base part, company currency | cancel reverses |

**Evidence** [loan_interest_accrual.py L222–224](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L222-L224) `LoanInterestAccrual.build_gl_map`; [loan_interest_accrual.py L279–316](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L279-L316) `LoanInterestAccrual.build_gl_map`

---

<a id="l-accrual-169"></a>

### L-ACCRUAL-169 · Ledger entries for additional interest

`posting` · trigger `on_submit, on_cancel` · applies to Loan Interest Accrual · confidence high

When `additional_interest_amount` rounds to non-zero, a further pair debits the `additional_interest_accrued` account and credits the `additional_interest_income` account with that amount, with the same remarks, cost center and dating as the base pair. The credit line names the base income account as its contra account.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | additional interest accrued | additional interest income | additional interest amount | cancel reverses |

**Evidence** [loan_interest_accrual.py L318–355](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L318-L355) `LoanInterestAccrual.build_gl_map`

---

<a id="l-accrual-170"></a>

### L-ACCRUAL-170 · Accrual calculation for a loan: inputs and term loan path

`calculation` · trigger `called-by:process_interest_accrual_batch, amounts computation` · applies to Loan, Loan Interest Accrual · confidence high

The accrual routine takes a loan, a posting date and, optionally, the accrual frequency (otherwise read from the Company field `loan_accrual_frequency`). For a term loan it builds, per active repayment schedule, the list of period end dates and the start date of the first period, then computes and books each period. The total unrounded interest is returned only when the caller asked for a projection (`is_future_accrual`).

**Settings**

- Company `loan_accrual_frequency`.

**Evidence** [loan_interest_accrual.py L375–398](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L375-L398) `calculate_accrual_amount_for_loans`; [loan_interest_accrual.py L434–435](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L434-L435) `calculate_accrual_amount_for_loans`

**Tests cited** `TestLoanInterestAccrual.test_future_interest_amount`

---

<a id="l-accrual-171"></a>

### L-ACCRUAL-171 · Accrual of a demand (non-term) loan

`calculation` · trigger `called-by:process_interest_accrual_batch, amounts computation` · applies to Loan, Loan Interest Accrual · confidence high

For a non-term loan the days are the calendar difference between the posting date and the last accrual date; nothing happens if it is 0 or less. Interest is computed on the pending principal at the loan `rate_of_interest` for those days, with the 31st-start exception when the company uses a 30-day convention and the day after the last accrual is the first disbursement date. If positive, one Normal Interest accrual is booked from the last accrual date (stored as start date) to the posting date with the pending principal as base amount. No frequency splitting applies.

**Edge cases**

- The created entry carries no schedule and no disbursement.
- The pending principal is taken for the whole loan even when a disbursement was requested.

**Formula**

days = posting_date - last_accrual_date; interest = one day of interest on the pending principal at the loan rate x counted interest days

**Evidence** [loan_interest_accrual.py L399–432](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L399-L432) `calculate_accrual_amount_for_loans`; [loan_interest_accrual.py L35–35](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L35-L35) `module`

**Tests cited** `TestLoanInterestAccrual.test_demand_loan_interest_demand`

---

<a id="l-accrual-172"></a>

### L-ACCRUAL-172 · Projecting interest of a demand loan books a real accrual

`state` · trigger `called-by:amounts computation with is_future_accrual` · applies to Loan, Loan Interest Accrual · confidence medium

The projection flag is not honoured on the demand loan path: when a caller computes future interest for a non-term loan, a submitted Loan Interest Accrual is still created, and the function returns 0 as the projected figure (or nothing at all when there are no days to accrue). The amounts computation makes this call, with accrual type Regular, when the requested date is after the latest accrual date and the call is not locking the loan.

**Edge cases**

- Term loans compute the projection without writing.

**Open questions**

- Whether writing an accrual from a read-style amounts enquiry is intended cannot be established; the code has no guard against it.

**Evidence** [loan_interest_accrual.py L376–378](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L376-L378) `calculate_accrual_amount_for_loans`; [loan_interest_accrual.py L399–435](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L399-L435) `calculate_accrual_amount_for_loans`; [loan_repayment.py L3061–3075](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L3061-L3075) `process_amount_for_loan`

---

<a id="l-accrual-173"></a>

### L-ACCRUAL-173 · Accrual period end dates by frequency

`calculation` · trigger `called-by:get_overlapping_dates and repayment schedule submit` · applies to Loan Interest Accrual, Company · confidence high

Given the start date and an end limit, period end dates up to and including the limit are listed. Daily: every day from the day after the start date. Weekly: every 7 days beginning 7 days after the first day of the week containing the start date. Monthly: the last day of each month, beginning with the month of the start date itself. Any other or missing frequency is refused.

**Settings**

- Company `loan_accrual_frequency`.

**Refused when**

- The accrual frequency is not Daily, Weekly or Monthly; the user is told it is not set on the company.

**Edge cases**

- No dates are returned when the first candidate is already past the limit.

**Open questions**

- Which weekday starts a week comes from the framework setting used by the week helper.

**Evidence** [loan_interest_accrual.py L438–461](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L438-L461) `get_accrual_frequency_breaks`

---

<a id="l-accrual-174"></a>

### L-ACCRUAL-174 · Booking the periods of each repayment schedule

`calculation` · trigger `called-by:calculate_accrual_amount_for_loans` · applies to Loan Interest Accrual, Loan Repayment Schedule · confidence high

For each schedule the period end dates are processed in list order. For each one the principal is looked up as of that date and interest is computed from the running start date to the end date, both inclusive, at the loan rate, with the 31st-start exception when the company uses a 30-day convention and the period starts on the schedule disbursement date. Only if the interest is positive is it added to the total and, unless this is a projection, booked (rounded to currency precision) as a Normal Interest accrual for that schedule; the next period then starts the day after that end date.

**Edge cases**

- A period with zero or negative interest does not move the start date, so its days are carried into the next period.
- The loan rate is used, not a rate stored on the schedule.

**Evidence** [loan_interest_accrual.py L474–511](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L474-L511) `process_loan_interest_accrual_per_schedule`; [loan_interest_accrual.py L35–35](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L35-L35) `module`

**Tests cited** `TestLoanInterestAccrual.test_loc_loan_interest_accrual`

---

<a id="l-accrual-175"></a>

### L-ACCRUAL-175 · Accrual is due on this date for the company frequency

`automation` · trigger `scheduler:daily_long` · applies to Process Loan Interest Accrual, Company · confidence high

The scheduled accrual runs for a company only when the date being accrued (yesterday) qualifies: with Daily frequency always, with Weekly frequency only when it is a Monday, and with Monthly frequency only when it is the first day of a month. Any other frequency value never qualifies.

**Settings**

- Company `loan_accrual_frequency`.

**Edge cases**

- Only companies that are not groups are processed by the scheduled job.
- Weekly and Monthly run days (Monday, 1st) differ from the period end dates used inside the calculation (week start based, month end).

**Evidence** [loan_interest_accrual.py L514–526](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L514-L526) `is_posting_date_accrual_day`; [process_loan_interest_accrual.py L53–59](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_interest_accrual/process_loan_interest_accrual.py#L53-L59) `schedule_accrual`; [hooks.py L245–246](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L245-L246) `<module>`

---

<a id="l-accrual-176"></a>

### L-ACCRUAL-176 · Interest for a date range includes both ends

`calculation` · trigger `called-by:process_loan_interest_accrual_per_schedule, repayment schedule submit` · applies to Loan Interest Accrual, Loan Repayment Schedule · confidence high

Interest for a range is computed for the number of days from the from date to the to date plus 1, passing the to date as the date that decides the year length, together with the principal, rate, company and the 31st-start flag.

**Formula**

days = to_date - from_date + 1

**Evidence** [loan_interest_accrual.py L529–542](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L529-L542) `get_interest_for_term`

---

<a id="l-accrual-177"></a>

### L-ACCRUAL-177 · Creating an accrual entry

`posting` · trigger `called-by:accrual, penal, import and prepayment processes` · applies to Loan Interest Accrual · confidence high

An accrual is created only when the interest amount rounded to currency precision is greater than 0. The stored interest and base amounts are rounded; posting date defaults to today; start date, process run, accrual type, interest type, rate, demand, schedule, schedule row, disbursement, additional interest, accrual date and imported flag are copied as given. The entry is saved and submitted, with change notifications suppressed during a repost.

**Edge cases**

- Zero or negative amounts create nothing.
- `additional_interest_amount` is stored as given, without rounding here.

**Evidence** [loan_interest_accrual.py L545–587](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L545-L587) `make_loan_interest_accrual_entry`

---

<a id="l-accrual-178"></a>

### L-ACCRUAL-178 · Merging schedule dates with frequency breaks, stopping before maturity

`calculation` · trigger `called-by:calculate_accrual_amount_for_loans` · applies to Loan Interest Accrual, Loan Repayment Schedule · confidence high

For each schedule with a maturity date, the frequency end dates from its start date to the posting date that fall strictly before the maturity date are added to the installment-based dates, then duplicates are removed and the list sorted ascending. A schedule without a maturity date gets no frequency dates and its list is left unsorted.

**Evidence** [loan_interest_accrual.py L590–613](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L590-L613) `get_overlapping_dates`

**Tests cited** `TestLoanInterestAccrual.test_loan_interest_accruals_after_maturity_date`

---

<a id="l-accrual-179"></a>

### L-ACCRUAL-179 · Principal on which term loan interest accrues

`calculation` · trigger `called-by:process_loan_interest_accrual_per_schedule` · applies to Loan Repayment Schedule · confidence high

The principal for a period is the `balance_loan_amount` of the schedule row with the latest `payment_date` on or before the period end date. If there is no such row, or its balance is zero, the schedule `current_principal_amount` is used instead.

**Edge cases**

- A fully repaid balance of 0 falls back to the full current principal because the test is for an empty value.

**Evidence** [loan_interest_accrual.py L616–629](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L616-L629) `get_principal_amount_for_term_loan`

---

<a id="l-accrual-180"></a>

### L-ACCRUAL-180 · Penal interest: rate, grace period and freeze cap

`calculation` · trigger `called-by:process_interest_accrual_batch, amounts computation, version 15 patch` · applies to Loan, Loan Interest Accrual, Loan Demand · confidence high

The penal rate is the loan `penalty_charges_rate`, or if empty the product `penalty_interest_rate`; if it rounds to 0 or less the function returns 0 and does nothing. A freeze date earlier than the posting date replaces the posting date. An overdue installment is processed only when the posting date is on or after its demand date plus the product `grace_period_in_days`; once past grace, penal days can start from the demand date itself.

**Settings**

- Loan `penalty_charges_rate`; Loan Product `penalty_interest_rate` and `grace_period_in_days`.

**Evidence** [loan_interest_accrual.py L646–662](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L646-L662) `calculate_penal_interest_for_loans`; [loan_interest_accrual.py L669–670](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L669-L670) `calculate_penal_interest_for_loans`; [loan_interest_accrual.py L724–729](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L724-L729) `calculate_penal_interest_for_loans`

---

<a id="l-accrual-181"></a>

### L-ACCRUAL-181 · Penal interest base: unpaid EMI demands grouped by installment

`calculation` · trigger `called-by:calculate_penal_interest_for_loans` · applies to Loan Demand, Loan Interest Accrual · confidence high

The overdue items are submitted EMI demands with a schedule row, dated on or before the posting date and with outstanding above 0 at currency precision, summed per schedule row (principal and interest together) as the pending amount. The principal outstanding of each installment is taken from its newest EMI Principal demand. An installment whose principal outstanding is missing or zero is skipped entirely, so an unpaid interest-only remainder earns no penal interest.

**Edge cases**

- The principal lookup does not filter on document status, so a cancelled principal demand can be the newest one.
- The overdue list is not filtered by the requested disbursement.
- Non-EMI demands never attract penal interest.

**Porting notes**

- The demand date and name of a grouped row are taken by the database from an arbitrary demand of the group.

**Evidence** [loan_interest_accrual.py L658–658](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L658-L658) `calculate_penal_interest_for_loans`; [loan_interest_accrual.py L672–687](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L672-L687) `calculate_penal_interest_for_loans`; [loan_interest_accrual.py L758–763](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L758-L763) `calculate_penal_interest_for_loans`; [loan_repayment.py L2809–2821](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2809-L2821) `get_unpaid_demands`; [loan_repayment.py L2867–2893](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2867-L2893) `get_unpaid_demands`

---

<a id="l-accrual-182"></a>

### L-ACCRUAL-182 · Penal interest: from which day each installment is charged

`calculation` · trigger `called-by:calculate_penal_interest_for_loans` · applies to Loan Interest Accrual, Loan Demand · confidence high

The last penal accrual date of each installment is the latest posting date of submitted Penal Interest accruals tagged with its schedule row (the rows are locked first; a given disbursement narrows the search), and charging starts the next day. If there is none, the latest penal accrual tied to the demand itself is used (older data), and then charging starts on that date, or on the demand date if that date is not after it. With no earlier accrual at all, charging starts on the demand date.

**Edge cases**

- On the older-data fallback the last accrued day is charged again when it is later than the demand date.
- The branch for demands without a schedule row cannot be reached, since only installment demands are listed.

**Porting notes**

- The lock and the aggregate are two separate queries because one database engine rejects locking with grouping.

**Evidence** [loan_interest_accrual.py L689–722](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L689-L722) `calculate_penal_interest_for_loans`; [loan_interest_accrual.py L730–756](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L730-L756) `calculate_penal_interest_for_loans`

---

<a id="l-accrual-183"></a>

### L-ACCRUAL-183 · Penal interest per day and split into penalty and additional interest

`calculation` · trigger `called-by:calculate_penal_interest_for_loans` · applies to Loan Interest Accrual, Loan Demand · confidence high

For each day from the start day to the posting date inclusive, the penal amount is one day of the penal rate on the pending installment amount. A day is used only if that amount rounds to more than 0. The additional interest is one day of the loan `rate_of_interest` on the outstanding principal, rounded to currency precision, and the penalty is the penal amount minus it, never below 0. The year divisor follows the company day count convention and is evaluated per calendar day (per year for the regular rate).

**Settings**

- Company `interest_day_count_convention`.

**Edge cases**

- A 30-day convention does not skip the 31st here; every calendar day is charged with the divisor of the convention.

**Formula**

penal = one day of the penal rate on the pending amount; additional = one day of rate_of_interest on the principal, rounded; penalty = max(penal - additional, 0)

**Evidence** [loan_interest_accrual.py L663–667](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L663-L667) `calculate_penal_interest_for_loans`; [loan_interest_accrual.py L763–793](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L763-L793) `calculate_penal_interest_for_loans`; [utils.py L17–20](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/utils.py#L17-L20) `daterange`; [loan_interest_accrual.py L1228–1230](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1228-L1230) `get_per_day_interest`; [loan_interest_accrual.py L35–35](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L35-L35) `module`

---

<a id="l-accrual-184"></a>

### L-ACCRUAL-184 · Penal interest booking: daily entries, one combined entry, or projection

`posting` · trigger `called-by:calculate_penal_interest_for_loans` · applies to Loan Interest Accrual, Loan Demand · confidence high

Normally each charged day books its own penal accrual and demands, dated that day. With `one_entry_per_demand` the rounded penal and penalty amounts and the additional interest are summed per installment and booked once, covering start day to posting date. In a projection (`is_future_accrual`) nothing is booked in the daily mode and the function returns the unrounded total penal interest of all installments; otherwise it returns nothing.

**Edge cases**

- The combined mode does not test the projection flag; its only caller shown is the migration patch, which does not project.

**Evidence** [loan_interest_accrual.py L778–779](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L778-L779) `calculate_penal_interest_for_loans`; [loan_interest_accrual.py L795–828](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L795-L828) `calculate_penal_interest_for_loans`; [book_penalty_of_v15_overdue_demands.py L30–32](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/patches/v16_0/book_penalty_of_v15_overdue_demands.py#L30-L32) `execute`

---

<a id="l-accrual-185"></a>

### L-ACCRUAL-185 · Dates inside a migrated combined penalty entry are refused

`validation` · trigger `validate` · applies to Loan Repayment, Loan Repayment Repost, Loan Interest Accrual · confidence high

If the global default `migrated_penalty_booked_till` exists and the given date is on or before it, the operation is refused when a submitted Penal Interest accrual of the loan (and disbursement, if given) starts before the date and ends on or after it. Dates after the default, or when the default is absent, pass. The check is used for a repayment value date and for a repost date.

**Refused when**

- The date falls inside a combined migrated penalty entry; the user is told the loan and that the date must be after the migrated-till date.

**Evidence** [loan_interest_accrual.py L831–855](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L831-L855) `validate_date_after_migrated_penalty`; [loan_repayment.py L916–921](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L916-L921) `LoanRepayment.validate_value_date_after_migrated_penalty`; [loan_repayment_repost.py L51–54](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_repost/loan_repayment_repost.py#L51-L54) `LoanRepaymentRepost.validate`

---

<a id="l-accrual-186"></a>

### L-ACCRUAL-186 · Penal accrual and the penalty and additional interest demands

`posting` · trigger `called-by:calculate_penal_interest_for_loans` · applies to Loan Interest Accrual, Loan Demand · confidence high

For a penal charge the system books a Penal Interest accrual with the pending installment amount as base, the full penal amount (penalty plus additional interest), the penal rate, the originating demand, its disbursement and schedule row, and the additional interest portion. Unless the loan is Written Off, it then raises a Penalty demand for the penalty portion if positive and an Additional Interest demand for the additional portion if it rounds to more than 0, both dated the day after the accrual end date and linked to the schedule and disbursement.

**Edge cases**

- If the penal amount rounds to 0 no accrual is made, though demands are still tested.
- Written-off loans accrue penal interest without raising demands.

**Evidence** [loan_interest_accrual.py L858–911](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L858-L911) `make_penal_interest_entries`

---

<a id="l-accrual-187"></a>

### L-ACCRUAL-187 · Loans selected for an accrual run

`automation` · trigger `called-by:ProcessLoanInterestAccrual.on_submit` · applies to Process Loan Interest Accrual, Loan · confidence high

An accrual run takes submitted loans with status Disbursed, Partially Disbursed, Active or Written Off, with a non-empty loan product, and either `excess_amount_paid` of 0 or less or a Line of Credit repayment schedule type. It can be narrowed to one loan, a loan product, a company and a maximum number of loans.

**Edge cases**

- Term and demand loans are both included.
- Loans with excess payment held, other than Line of Credit, accrue nothing.

**Evidence** [loan_interest_accrual.py L927–981](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L927-L981) `make_accrual_interest_entry_for_loans`; [process_loan_interest_accrual.py L36–47](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_interest_accrual/process_loan_interest_accrual.py#L36-L47) `ProcessLoanInterestAccrual.on_submit`

---

<a id="l-accrual-188"></a>

### L-ACCRUAL-188 · Accrual run batching and arguments

`automation` · trigger `called-by:ProcessLoanInterestAccrual.on_submit` · applies to Process Loan Interest Accrual, Loan Interest Accrual · confidence high

With a named loan the accrual is processed immediately, honouring `from_demand`. Without one the selected loans are split into batches of 3000 queued on the long queue after commit; the `from_demand` flag is not passed to the queued batches. The posting date, process name, accrual type, accrual date and disbursement are passed in both cases.

**Evidence** [loan_interest_accrual.py L982–1006](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L982-L1006) `make_accrual_interest_entry_for_loans`

---

<a id="l-accrual-189"></a>

### L-ACCRUAL-189 · Per loan accrual processing: penal first, then normal, freeze date override

`automation` · trigger `called-by:make_accrual_interest_entry_for_loans` · applies to Loan Interest Accrual, Loan · confidence high

For each loan the accrual frequency of its company is read once per company (refused if unset, which aborts the batch). Unless the run comes from a demand, penal interest is calculated first; then normal interest. Both use the loan `freeze_date` when it has one, in place of the run posting date, even if the freeze date is later than that posting date. In a batch of more than one loan each loan is committed separately and a failure is logged and rolled back; a single-loan run re-raises the error.

**Refused when**

- In a single-loan run, any calculation or posting error is passed to the caller.

**Evidence** [loan_interest_accrual.py L1023–1062](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1023-L1062) `process_interest_accrual_batch`

**Tests cited** `TestLoanInterestAccrual.test_accrual_in_batch_with_freeze_date`

---

<a id="l-accrual-190"></a>

### L-ACCRUAL-190 · Accrual frequency is mandatory for the company

`validation` · trigger `called-by:process_interest_accrual_batch, schedule_accrual` · applies to Company, Loan Interest Accrual · confidence high

The company accrual frequency (`loan_accrual_frequency`) is read from the Company; if it is empty the accrual is refused.

**Refused when**

- No accrual frequency is set on the company; the user is told which company.

**Edge cases**

- The scheduled job reads it company by company, so one company without it stops the job at that point.

**Evidence** [loan_interest_accrual.py L1423–1435](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1423-L1435) `get_loan_accrual_frequency`

---

<a id="l-accrual-191"></a>

### L-ACCRUAL-191 · Finding the last accrual posting date

`calculation` · trigger `called-by:validate, accrual and penal calculation, schedule submit` · applies to Loan Interest Accrual · confidence high

The latest posting date is taken over submitted accruals of the loan and interest type, with rows locked, optionally narrowed to a demand, a schedule row or a disbursement, and, in a projection, to dates on or before the posting date. If there is none, the interest type is Normal Interest and no demand or schedule row was given, the migration date of an imported loan is used in its place.

**Porting notes**

- The maximum is computed in code because one database engine rejects locking with an aggregate.

**Evidence** [loan_interest_accrual.py L1075–1108](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1075-L1108) `get_last_accrual_date`

**Tests cited** `TestVersion15Accruals.test_interest_after_v15_accrual_is_accrued_once`

---

<a id="l-accrual-192"></a>

### L-ACCRUAL-192 · Start date of the next period for a repayment schedule

`calculation` · trigger `called-by:get_parent_wise_dates` · applies to Loan Interest Accrual, Loan Repayment Schedule · confidence high

When a schedule is named, the result is the day after the last accrual date. Without any accrual it is the schedule `moratorium_end_date` for an EMI moratorium with an end date, otherwise the schedule `posting_date`; if the loan has `no_interest_till_month_end` it moves to the first day of the following month. The accrual lookup itself is not filtered by schedule, and later disbursements are not considered in this branch.

**Evidence** [loan_interest_accrual.py L1110–1132](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1110-L1132) `get_last_accrual_date`; [loan_interest_accrual.py L1078–1085](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1078-L1085) `get_last_accrual_date`

**Tests cited** `TestLocNoInterestTillMonthEnd.test_loc_loan_no_interest_till_month_end`

---

<a id="l-accrual-193"></a>

### L-ACCRUAL-193 · Last accrual date without a schedule: disbursement and moratorium adjustments

`calculation` · trigger `called-by:validate, demand loan accrual, penal calculation, prepayment accrual` · applies to Loan Interest Accrual · confidence high

For Penal Interest the found date (possibly none) is returned unchanged. For Normal Interest with an earlier accrual, if the latest qualifying disbursement date is after it, the result becomes the day before that disbursement. With no earlier accrual, the result is the day after the moratorium end date when the active schedule of the loan has an EMI moratorium ending after the disbursement date, otherwise the day before the disbursement date.

**Edge cases**

- The moratorium lookup takes any active schedule of the loan, not the requested disbursement.

**Open questions**

- When no qualifying disbursement exists, the day arithmetic is applied to an empty date and its result depends on the framework date helper.

**Evidence** [loan_interest_accrual.py L1134–1166](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1134-L1166) `get_last_accrual_date`

---

<a id="l-accrual-194"></a>

### L-ACCRUAL-194 · Migration date stands in for imported accrual history

`defaulting` · trigger `called-by:get_last_accrual_date` · applies to Loan, Loan Disbursement · confidence high

A migration date is returned only when the Loan is imported (`is_imported`), the requested disbursement, if any, is imported too, and the Loan has a `migration_date`. Otherwise there is none.

**Evidence** [loan_interest_accrual.py L1169–1177](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1169-L1177) `get_migration_date`

---

<a id="l-accrual-195"></a>

### L-ACCRUAL-195 · Disbursement date used as accrual anchor

`calculation` · trigger `called-by:get_last_accrual_date, get_last_demand_date` · applies to Loan Disbursement · confidence high

Among submitted disbursements of the loan dated on or before the posting date (optionally a single named one), the earliest date is used for a Line of Credit loan and the latest date for any other loan. The result is empty when there is none.

**Evidence** [loan_interest_accrual.py L1180–1205](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1180-L1205) `get_last_disbursement_date`

---

<a id="l-accrual-196"></a>

### L-ACCRUAL-196 · Days in a year

`calculation` · trigger `called-by:get_year_divisor, get_interest_days_and_year_divisor` · applies to Loan Interest Accrual · confidence high

A year has 366 days when it is divisible by 4 and not by 100, or divisible by 400; otherwise 365.

**Evidence** [loan_interest_accrual.py L1208–1214](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1208-L1214) `days_in_year`

---

<a id="l-accrual-197"></a>

### L-ACCRUAL-197 · One day of interest

`calculation` · trigger `called-by:calculate_penal_interest_for_loans` · applies to Loan Interest Accrual · confidence high

One day of interest is principal times annual rate in percent divided by 100 times the year divisor, converted to a float without currency rounding. The date defaults to today and the day count convention to the Company field `interest_day_count_convention`.

**Formula**

per_day = principal x rate / (year_divisor x 100)

**Evidence** [loan_interest_accrual.py L1217–1230](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1217-L1230) `get_per_day_interest`

---

<a id="l-accrual-198"></a>

### L-ACCRUAL-198 · Year divisor by day count convention

`calculation` · trigger `called-by:interest calculations` · applies to Company · confidence high

The year divisor is 365 for Actual/365 and 30/365, 360 for Actual/360 and 30/360, and for any other value, including Actual/Actual or none, the number of days in the calendar year of the posting date. The two conventions 30/360 and 30/365 also count days on a 30-day month basis.

**Settings**

- Company `interest_day_count_convention`.

**Evidence** [loan_interest_accrual.py L1233–1240](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1233-L1240) `get_year_divisor`; [loan_interest_accrual.py L1243–1247](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1243-L1247) `is_thirty_day_convention`; [loan_interest_accrual.py L35–35](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L35-L35) `<module>`

---

<a id="l-accrual-199"></a>

### L-ACCRUAL-199 · 31st day allowance: schedule disbursed on the 31st

`calculation` · trigger `called-by:process_loan_interest_accrual_per_schedule` · applies to Loan Repayment Schedule · confidence high

A period qualifies for the 31st-start exception only if its first day is a 31st, equals the schedule `posting_date`, the schedule has no `restructure_type`, and `current_principal_amount` equals `disbursed_amount` (only this disbursement makes up the principal).

**Evidence** [loan_interest_accrual.py L1250–1262](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1250-L1262) `is_schedule_disbursement_date`; [loan_interest_accrual.py L1265–1271](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1265-L1271) `starts_on_schedule_disbursement_date`

**Tests cited** `TestLoanInterestAccrual.test_tranche_disbursed_on_31st_for_30_360_convention`

---

<a id="l-accrual-200"></a>

### L-ACCRUAL-200 · 31st day allowance: demand loan first disbursed on the 31st

`calculation` · trigger `called-by:calculate_accrual_amount_for_loans` · applies to Loan Disbursement · confidence high

For a demand loan the exception applies only if the first day of the period is a 31st and equals the date of the earliest submitted disbursement of the loan.

**Evidence** [loan_interest_accrual.py L1274–1284](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1274-L1284) `is_first_disbursement_date`

---

<a id="l-accrual-201"></a>

### L-ACCRUAL-201 · Counting interest days under 30-day month conventions

`calculation` · trigger `called-by:get_interest_days_and_year_divisor` · applies to Loan Interest Accrual · confidence high

For a span of a given number of calendar days ending on a date, the result is 0 if the number is 0 or less, and the calendar number itself for actual conventions. For 30/360 and 30/365 each date is mapped to year x 360 + (month - 1) x 30 + day, where the last day of any month counts as day 30; the days are the mapped end date minus the mapped day before the start. So the 31st adds nothing and the last day of February completes a 30-day month. When the 31st-start exception applies, the start is moved back one day so money lent on the 31st earns that day.

**Formula**

days = key(end) - key(start - 1); key(d) = d.year*360 + (d.month-1)*30 + (30 if d is month end else d.day)

**Evidence** [loan_interest_accrual.py L1287–1306](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1287-L1306) `get_interest_days`; [loan_interest_accrual.py L1294–1297](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1294-L1297) `get_interest_days.days_through`; [loan_interest_accrual.py L1234–1235](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1234-L1235) `get_year_divisor`

**Tests cited** `TestLoanInterestAccrual.test_daily_accrual_for_30_360_convention`

---

<a id="l-accrual-202"></a>

### L-ACCRUAL-202 · Interest amount for a span of days

`calculation` · trigger `called-by:get_interest_for_term, demand loan accrual` · applies to Loan Interest Accrual · confidence high

The convention of the company gives the counted days and year divisor for the span ending on the posting date. Unless a per-day figure is supplied, it is principal x rate / (divisor x 100) as an unrounded float. The result is per-day interest times counted days, with no currency rounding.

**Formula**

interest = principal x rate / (year_divisor x 100) x days

**Evidence** [loan_interest_accrual.py L1309–1332](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1309-L1332) `get_interest_amount`

---

<a id="l-accrual-203"></a>

### L-ACCRUAL-203 · Actual/Actual periods that cross a year end

`calculation` · trigger `called-by:get_interest_amount, repayment schedule` · applies to Loan Interest Accrual · confidence high

The counted days and divisor are taken from the two helpers, the divisor from the year of the end date. Only for the convention Actual/Actual, when there are days and the span starts and ends in different years, the divisor is replaced by days divided by the sum over each year of the days falling in it over the length of that year.

**Edge cases**

- An empty convention string does not take this split although it otherwise behaves as actual over actual.

**Formula**

divisor = days / (sum over the years of: days of the span in that year / length of that year)

**Evidence** [loan_interest_accrual.py L1335–1353](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1335-L1353) `get_interest_days_and_year_divisor`

---

<a id="l-accrual-204"></a>

### L-ACCRUAL-204 · Reversing accruals from a date

`state` · trigger `called-by:repayment, repost, restructure, schedule cancel and loan freeze processes` · applies to Loan Interest Accrual · confidence high

Submitted accruals of the loan with posting date on or after midnight of the given date are selected, optionally by interest type (asking for Penal Interest also takes Additional Interest), repayment schedule and disbursement. With `future_accruals`, the date condition is replaced by: of the named schedule, or posted strictly after the date (only the latter without a schedule). With `in_background` the cancellation is queued after commit and nothing is returned; otherwise the list of selected accruals is returned.

**Evidence** [loan_interest_accrual.py L1365–1402](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1365-L1402) `reverse_loan_interest_accruals`

---

<a id="l-accrual-205"></a>

### L-ACCRUAL-205 · Cancelling the selected accruals

`state` · trigger `called-by:reverse_loan_interest_accruals` · applies to Loan Interest Accrual · confidence high

Each selected accrual is locked and, if still submitted, cancelled with link checks disabled (no change notification during a repost), which reverses its ledger and journal entries. All selected accruals are returned, including any skipped because already cancelled.

**Evidence** [loan_interest_accrual.py L1405–1420](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1405-L1420) `cancel_accruals`

---

<a id="l-accrual-206"></a>

### L-ACCRUAL-206 · Schedules considered for term accrual and the freeze cap

`calculation` · trigger `called-by:get_overlapping_dates` · applies to Loan Repayment Schedule, Loan · confidence high

Accrual covers submitted Active schedules of the loan whose `posting_date` is on or before the run date (optionally one disbursement). A loan freeze date earlier than the run date caps the date. Each schedule gets its own start date from the schedule-specific last accrual logic.

**Porting notes**

- The schedules are read in no defined order.

**Evidence** [loan_interest_accrual.py L1438–1472](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1438-L1472) `get_parent_wise_dates`

---

<a id="l-accrual-207"></a>

### L-ACCRUAL-207 · Period end dates from installments, maturity, daily start and freeze date

`calculation` · trigger `called-by:get_overlapping_dates` · applies to Loan Repayment Schedule, Loan Interest Accrual · confidence high

For each schedule: with Daily frequency the start date itself is added when it is before maturity and not after the run date; each installment with `payment_date` between the start date and the run date (inclusive) adds the day before the payment date as a period end. Then, if the loan has a freeze date later than the start date of the last schedule examined, the freeze date itself is added to the first schedule.

**Edge cases**

- The freeze date is added even when it lies after the run date.

**Open questions**

- A schedule without a maturity date is compared with an empty date here; the outcome depends on the framework date helper.

**Evidence** [loan_interest_accrual.py L1473–1512](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1473-L1512) `get_parent_wise_dates`

---

<a id="l-accrual-208"></a>

### L-ACCRUAL-208 · Maturity closes the last period

`calculation` · trigger `called-by:get_parent_wise_dates` · applies to Loan Repayment Schedule · confidence high

For every schedule with a `maturity_date` on or before the run date, the day before maturity is added as a period end date. The maturity date of each schedule is also returned for the later cut-off of frequency dates.

**Evidence** [loan_interest_accrual.py L1515–1525](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_interest_accrual/loan_interest_accrual.py#L1515-L1525) `add_maturity_breaks`

**Tests cited** `TestLoanInterestAccrual.test_loan_interest_accruals_after_maturity_date`

---

<a id="l-accrual-209"></a>

### L-ACCRUAL-209 · Cancelling a repayment delinks later NPA log entries

`state` · trigger `on_cancel of Loan Repayment` · applies to Loan NPA Log, Loan Repayment · confidence high

All Loan NPA Log rows of the loan with `npa_date` on or after the given date (today if none) get `delinked` set to 1; nothing is deleted. The repayment cancellation calls this with the repayment value date, only when the cancellation is not from a bulk payment, the repayment is not back-dated, and the latest accrual posting date of the loan is after that value date.

**Conditions**

- Repayment is being cancelled and neither `from_bulk_payment` nor `is_backdated` applies
- Latest accrual posting date of the loan is later than the value date

**Edge cases**

- The accrual lookup that decides the call does not filter on document status, so cancelled accruals count.

**Evidence** [loan_npa_log.py L29–45](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_npa_log/loan_npa_log.py#L29-L45) `delink_npa_logs`; [loan_repayment.py L798–830](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L798-L830) `LoanRepayment.on_cancel`

---

<a id="l-accrual-210"></a>

### L-ACCRUAL-210 · Order of restructure validation

`automation` · trigger `validate` · applies to Loan Restructure · confidence high

On validation a Loan Restructure runs, in order: the pending-restructure check, the restructure date check, completed tenure, fetching overdue amounts, security deposit allocation, waiver checks, charge details, balance amounts, installment skip preparation, missing values, repayment start date check, new loan amount and new terms. For a document that is already saved the draft repayment schedule is then created or updated; for a new one this happens after insert.

**Evidence** [loan_restructure.py L99–114](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L99-L114) `LoanRestructure.validate`; [loan_restructure.py L139–140](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L139-L140) `LoanRestructure.after_insert`

---

<a id="l-accrual-211"></a>

### L-ACCRUAL-211 · Only one initiated restructure per loan

`validation` · trigger `validate` · applies to Loan Restructure · confidence high

Validation is refused when any submitted Loan Restructure of the same loan has status Initiated.

**Refused when**

- Another restructure of this loan is already initiated; the user is told so.

**Edge cases**

- Draft restructures of the same loan do not block each other.

**Evidence** [loan_restructure.py L116–120](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L116-L120) `LoanRestructure.validate_against_initiated_restructure`

---

<a id="l-accrual-212"></a>

### L-ACCRUAL-212 · Restructure date may not precede the last accrual

`validation` · trigger `validate` · applies to Loan Restructure · confidence high

For Normal Restructure and Installment Skip, the latest posting date over all submitted Loan Interest Accruals of the loan (any interest type) is found; a `restructure_date` earlier than that calendar date is refused. The same date is allowed. Pre Payment and Advance Payment are not checked.

**Refused when**

- The restructure date is before the last accrued date; the user is shown that date.

**Evidence** [loan_restructure.py L126–137](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L126-L137) `LoanRestructure.validate_restructure_date`

---

<a id="l-accrual-213"></a>

### L-ACCRUAL-213 · Installment Skip runs its own preparation

`validation` · trigger `validate` · applies to Loan Restructure, Loan Installment Skip Request · confidence high

For restructure type Installment Skip, validation runs the skip preparation: loan eligibility, date after the last demand, no due installment without demand, no overdue, valid skipped installments, no demand beyond them, and setting of the new terms (these checks belong to the installment skip rules).

**Evidence** [loan_restructure.py L122–124](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L122-L124) `LoanRestructure.prepare_installment_skip`; [loan_installment_skip_request.py L332–339](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L332-L339) `InstallmentSkip.prepare`

---

<a id="l-accrual-214"></a>

### L-ACCRUAL-214 · Completed tenure counts demanded installments

`calculation` · trigger `validate, api:set_completed_tenure` · applies to Loan Restructure · confidence high

`completed_tenure` is the number of rows with `demand_generated` 1 in the submitted Active repayment schedule of the loan (of the loan disbursement if given). The value is stored on the document and returned. The method is also callable from the browser, which calls it when the loan is chosen.

**Evidence** [loan_restructure.py L224–237](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L224-L237) `LoanRestructure.set_completed_tenure`; [loan_restructure.js L20–26](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.js#L20-L26) `<module>`

---

<a id="l-accrual-215"></a>

### L-ACCRUAL-215 · Overdue figures taken as of the restructure date

`calculation` · trigger `validate` · applies to Loan Restructure · confidence high

Amounts due are computed as of `restructure_date` for the loan and disbursement and each is rounded to currency precision (2 if unset): pending principal; total overdue from the payable amount; principal, interest and penalty overdue; available security deposit; and `unaccrued_interest` as unaccrued plus unbooked interest, floored at 0. The unpaid demands are then used to refresh the charges table. Values typed by the user are overwritten.

**Formula**

unaccrued_interest = max(round(round(unaccrued) + round(unbooked)), 0)

**Evidence** [loan_restructure.py L401–423](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L401-L423) `LoanRestructure.update_overdue_amounts`

---

<a id="l-accrual-216"></a>

### L-ACCRUAL-216 · Security deposit set off against overdues in a Normal Restructure

`calculation` · trigger `validate` · applies to Loan Restructure · confidence high

For Normal Restructure the adjusted figures are reset to 0 and the available security deposit is applied in turn to principal overdue (into `principal_adjusted`), then interest overdue (into `adjusted_interest_amount`), then penalty overdue (into `adjusted_penalty_amount`), while any deposit remains. `adjusted_unaccrued_interest` stays 0. Other restructure types are not touched.

**Edge cases**

- `adjusted_penalty_amount` is not a field of the document, so the part applied to penalty is not stored and the balance penalty is not reduced by it.

**Open questions**

- Whether the penalty part of the deposit should reduce the penalty balance is not settled by the code.

**Evidence** [loan_restructure.py L152–176](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L152-L176) `LoanRestructure.allocate_security_deposit`

---

<a id="l-accrual-217"></a>

### L-ACCRUAL-217 · Applying deposit to one overdue component

`calculation` · trigger `called-by:allocate_security_deposit` · applies to Loan Restructure · confidence high

With a positive remaining deposit: if it is at least the component amount, the whole component is added to the adjusted field and subtracted from the deposit; otherwise the whole remainder is added to the field and the deposit becomes 0. The remaining deposit is returned.

**Evidence** [loan_restructure.py L261–272](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L261-L272) `LoanRestructure.adjust_component`

---

<a id="l-accrual-218"></a>

### L-ACCRUAL-218 · Waivers may not exceed what is overdue

`validation` · trigger `validate` · applies to Loan Restructure · confidence high

Validation refuses: an interest waiver greater than overdue interest minus the deposit-adjusted interest; a charge row whose `charges_waiver_amount` exceeds its `charges_overdue`; a penalty waiver greater than overdue penalty; and, when an unaccrued interest waiver is entered, one greater than unaccrued interest minus the adjusted unaccrued interest. Equal amounts are accepted.

**Refused when**

- Interest waiver exceeds overdue interest.
- A charge waiver exceeds that charge overdue; the charge and overdue amount are shown.
- Penalty waiver exceeds overdue penalty.
- Unaccrued interest waiver exceeds the unadjusted unaccrued interest.

**Edge cases**

- The penalty waiver limit ignores any deposit already applied to penalty.

**Evidence** [loan_restructure.py L475–493](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L475-L493) `LoanRestructure.validate_waiver_amount`

---

<a id="l-accrual-219"></a>

### L-ACCRUAL-219 · Charge rows merged from unpaid charge demands

`defaulting` · trigger `validate` · applies to Loan Restructure · confidence high

Unpaid demands of type Charges are grouped by `demand_subtype`, summing outstanding amounts rounded to currency precision into both the overdue and balance figures. Each new group starts with zero capitalise and waiver amounts and a treatment of Capitalize for a Normal Restructure, else Carry Forward.

**Evidence** [loan_restructure.py L495–519](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L495-L519) `LoanRestructure.get_charges_details`

---

<a id="l-accrual-220"></a>

### L-ACCRUAL-220 · Charges table synchronised with current unpaid charges

`defaulting` · trigger `validate` · applies to Loan Restructure · confidence high

Only for a Normal Restructure, and only when a list of unpaid demands is supplied. Rows not marked `is_post_restructure_charge` are matched by charge: an existing row has its `charges_overdue` updated when different (other entries are kept), a missing charge is appended, and rows whose charge no longer has unpaid demands are removed. Post-restructure charge rows are left alone. The totals are then checked and row balances recalculated.

**Edge cases**

- The later call during validation passes no demand list and therefore does nothing; the refresh happens in the call made while fetching overdue amounts.
- A newly appended row has capitalise amount 0, so the recalculation treats its whole overdue amount as waived.

**Evidence** [loan_restructure.py L521–560](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L521-L560) `LoanRestructure.fetch_charges_details`

---

<a id="l-accrual-221"></a>

### L-ACCRUAL-221 · Charge rows must reconcile with unpaid demands

`validation` · trigger `validate` · applies to Loan Restructure · confidence high

Per charge, the sum of `charges_overdue` over non post-restructure rows (rows without a charge ignored) must equal the sum of outstanding charge demands, compared at currency precision. A charge in the table with no unpaid demand, a differing total (for example duplicate rows) and an unpaid charge missing from the table are each refused.

**Refused when**

- A table charge has no unpaid demand.
- The table total for a charge differs from the demanded total; the user is asked to remove duplicates and refresh.
- A charge with unpaid demands is missing from the table; the user is asked to refresh.

**Evidence** [loan_restructure.py L562–602](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L562-L602) `LoanRestructure.validate_charges_total`

---

<a id="l-accrual-222"></a>

### L-ACCRUAL-222 · Capitalised and waived portion of each charge

`calculation` · trigger `validate` · applies to Loan Restructure · confidence high

A post-restructure charge row gets zero overdue and waiver and a balance equal to its `restructure_charge_amount`. For every other row the capitalise amount must lie between 0 and the overdue amount (both rounded to currency precision); the waiver is overdue minus capitalise amount and the balance equals the capitalise amount.

**Refused when**

- A capitalise amount is negative.
- A capitalise amount exceeds the overdue amount of the charge.

**Formula**

waiver = round(overdue - capitalize_amount); balance = capitalize_amount

**Evidence** [loan_restructure.py L604–626](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L604-L626) `LoanRestructure.calculate_balance_charges`

**Tests cited** `TestLoanRestructure.test_loan_restructure_charges_waiver_and_capitalization`

---

<a id="l-accrual-223"></a>

### L-ACCRUAL-223 · Balances left after adjustment and waiver

`calculation` · trigger `validate` · applies to Loan Restructure · confidence high

Balance principal is principal overdue minus adjusted principal. Balance interest is interest overdue minus adjusted interest minus interest waiver. Balance unaccrued interest is unaccrued interest minus its adjustment and waiver. Balance penalty is penalty overdue minus penalty waiver. Each result is rounded to currency precision (2 if unset); the penalty inputs are not pre-rounded.

**Formula**

each balance = round(overdue - adjusted - waived)

**Evidence** [loan_restructure.py L178–201](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L178-L201) `LoanRestructure.calculate_balance_amounts`

---

<a id="l-accrual-224"></a>

### L-ACCRUAL-224 · Defaults for new terms and repayment start date

`defaulting` · trigger `validate` · applies to Loan Restructure · confidence high

An empty `repayment_start_date` becomes the restructure date, an empty or zero new rate becomes the old rate, an empty repayment method becomes the loan method, and an empty or zero new period becomes `old_tenure`.

**Edge cases**

- A new rate of 0 percent cannot be set, because it counts as empty.

**Evidence** [loan_restructure.py L211–222](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L211-L222) `LoanRestructure.set_missing_values`

---

<a id="l-accrual-225"></a>

### L-ACCRUAL-225 · Repayment start date not before restructure date

`validation` · trigger `validate` · applies to Loan Restructure · confidence high

Validation is refused when the calendar date of `repayment_start_date` is earlier than that of `restructure_date`.

**Refused when**

- The repayment start date is before the restructure date; both dates are shown.

**Evidence** [loan_restructure.py L203–209](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L203-L209) `LoanRestructure.validate_repayment_start_date`

---

<a id="l-accrual-226"></a>

### L-ACCRUAL-226 · New loan amount after restructure

`calculation` · trigger `validate` · applies to Loan Restructure · confidence high

The new loan amount starts as pending principal minus deposit-adjusted principal. For a Normal Restructure it adds balance interest when the normal interest treatment is Capitalize, balance unaccrued interest when that treatment is Capitalize, balance penalty when the penal treatment is Capitalize, and every positive charge balance whose row treatment is Capitalize. The result is rounded to 2 decimals, independent of the currency precision setting.

**Edge cases**

- Post-restructure charges add to the amount only if their row treatment is Capitalize.
- Waived amounts are never added.

**Formula**

new_loan_amount = round(pending_principal - principal_adjusted + capitalised interest + capitalised unaccrued + capitalised penalty + capitalised charges, 2)

**Evidence** [loan_restructure.py L239–259](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L239-L259) `LoanRestructure.calculate_new_loan_amount`

**Tests cited** `TestOverdueLoanRestructure.test_loan_restructure_capitalization`

---

<a id="l-accrual-227"></a>

### L-ACCRUAL-227 · New rate, method, period and EMI

`calculation` · trigger `validate` · applies to Loan Restructure · confidence high

Missing new terms fall back to the old rate and to the `repayment_method` and `repayment_periods` of the Loan. Only for Repay Over Number of Periods is `new_monthly_repayment_amount` computed, from the new loan amount, new rate, period count and frequency, with the product `emi_rounding_method` (Round to Nearest if unset). Otherwise the entered or existing instalment is left as is.

**Settings**

- Loan Product `emi_rounding_method`.

**Evidence** [loan_restructure.py L628–651](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L628-L651) `LoanRestructure.update_restructured_loan_details`

---

<a id="l-accrual-228"></a>

### L-ACCRUAL-228 · Standard instalment formula used by the restructure

`calculation` · trigger `called-by:update_restructured_loan_details` · applies to Loan Restructure, Loan Repayment Schedule · confidence high

A One Time frequency forces one period. With a non-zero rate the instalment is the annuity amount with periodic rate = rate / (periods per year x 100), where periods per year are 12, 26, 52, 365, 4 or 1 for Monthly, Bi-Weekly, Weekly, Daily, Quarterly and One Time; with zero rate it is amount / periods. Rounding: No Rounding uses currency precision, Round to Nearest rounds half up to a whole unit, any other value rounds up; a positive amount that would round to 0 or less becomes the smallest currency unit.

**Formula**

emi = P r (1+r)^n / ((1+r)^n - 1)

**Evidence** [utils.py L33–48](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/utils.py#L33-L48) `get_monthly_repayment_amount`; [utils.py L95–103](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/utils.py#L95-L103) `get_frequency`; [utils.py L14–30](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment_schedule/utils.py#L14-L30) `round_emi`; [loan_restructure.py L645–651](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L645-L651) `LoanRestructure.update_restructured_loan_details`

---

<a id="l-accrual-229"></a>

### L-ACCRUAL-229 · Frequency and period count used for the EMI

`calculation` · trigger `called-by:update_restructured_loan_details` · applies to Loan Restructure · confidence high

For Installment Skip the frequency is that of the current schedule and the period count is the number of open installments minus the skipped ones. For every other restructure type the frequency is Monthly and the count is `new_repayment_period_in_months`.

**Evidence** [loan_restructure.py L653–657](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L653-L657) `LoanRestructure.get_frequency_for_emi`; [loan_restructure.py L659–663](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L659-L663) `LoanRestructure.get_periods_for_emi`; [loan_installment_skip_request.py L341–343](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L341-L343) `InstallmentSkip.emi_periods`; [loan_installment_skip_request.py L345–346](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_installment_skip_request/loan_installment_skip_request.py#L345-L346) `InstallmentSkip.repayment_frequency`

---

<a id="l-accrual-230"></a>

### L-ACCRUAL-230 · Draft repayment schedule created or refreshed

`integration` · trigger `after_insert, validate` · applies to Loan Restructure, Loan Repayment Schedule · confidence high

The restructure keeps a draft Loan Repayment Schedule linked to it (and to the disbursement). The extra interest to put on the first instalment is the balance interest and the balance unaccrued interest, each only when its treatment is Add To First EMI. An existing draft is locked, updated and saved; otherwise a new one is inserted. Permission checks on the schedule are skipped if the restructure itself ignores permissions.

**Evidence** [loan_restructure.py L707–732](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L707-L732) `LoanRestructure.make_update_draft_loan_repayment_schedule`

**Tests cited** `TestLoanRestructure.test_normal_restructure_first_emi_schedule_days`

---

<a id="l-accrual-231"></a>

### L-ACCRUAL-231 · Values handed to the new repayment schedule

`data-model` · trigger `called-by:make_update_draft_loan_repayment_schedule` · applies to Loan Restructure, Loan Repayment Schedule · confidence high

The schedule receives the loan, restructure link, new method, repayment start date, moratorium end date, new period count and instalment, new rate, new loan amount as both loan amount and current principal, the restructure date as posting date, the repayment frequency, restructure type and disbursement. The first-instalment extra interest is passed only for Normal Restructure and Installment Skip and is 0 otherwise.

**Evidence** [loan_restructure.py L749–768](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L749-L768) `LoanRestructure.get_schedule_details`

---

<a id="l-accrual-232"></a>

### L-ACCRUAL-232 · Repayment frequency of the new schedule

`defaulting` · trigger `called-by:get_schedule_details` · applies to Loan Restructure, Loan Repayment Schedule · confidence high

The old frequency is `old_repayment_frequency`, or that of the Active schedule of the loan. A One Time frequency becomes Monthly when the new period count is more than 1; otherwise the old frequency is kept.

**Evidence** [loan_restructure.py L734–740](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L734-L740) `LoanRestructure.get_new_repayment_frequency`; [loan_restructure.py L742–747](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L742-L747) `LoanRestructure.get_active_schedule_frequency`

**Tests cited** `TestLoanRestructure.test_restructure_of_one_time_loan_uses_new_tenure`

---

<a id="l-accrual-233"></a>

### L-ACCRUAL-233 · Status assigned when a restructure is submitted

`state` · trigger `on_submit` · applies to Loan Restructure · confidence high

A Pre Payment restructure is set to Approved at once. Then, for a submitted document whose status is neither Approved nor Rejected, the status is set to Initiated. An explicitly passed status is applied only when the previous condition does not hold.

**Conditions**

- Status values are Initiated, Approved and Rejected

**Edge cases**

- A status of Approved set before submit (as the repayment-driven reschedule does) is kept.

**Evidence** [loan_restructure.py L142–150](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L142-L150) `LoanRestructure.set_status`; [loan_restructure.py L379–382](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L379-L382) `LoanRestructure.on_submit`

---

<a id="l-accrual-234"></a>

### L-ACCRUAL-234 · Submit sequence of a restructure

`state` · trigger `on_submit` · applies to Loan Restructure, Loan Repayment Schedule · confidence high

On submit the status is assigned, the draft repayment schedule of the restructure is moved to Initiated and submitted, and the status workflow is applied, so a restructure already Approved takes effect within the same submit.

**Evidence** [loan_restructure.py L379–382](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L379-L382) `LoanRestructure.on_submit`

---

<a id="l-accrual-235"></a>

### L-ACCRUAL-235 · Changing the repayment schedule status

`state` · trigger `called-by:on_submit, apply_workflow` · applies to Loan Repayment Schedule · confidence high

For Initiated, the draft schedule of the restructure is loaded, given status Initiated, saved and submitted. For any other status (Active or Rejected) the status is written directly on all schedules linked to the restructure, whatever their document status.

**Edge cases**

- If no draft schedule exists at submit, loading it fails.

**Evidence** [loan_restructure.py L364–377](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L364-L377) `LoanRestructure.update_repayment_schedule_status`

---

<a id="l-accrual-236"></a>

### L-ACCRUAL-236 · A decided restructure cannot change status

`validation` · trigger `before_update_after_submit` · applies to Loan Restructure · confidence high

On an update after submit, if the stored status was Approved or Rejected and the new status differs, the update is refused; the document has to be cancelled instead.

**Refused when**

- The status of an approved or rejected restructure is being changed; the user is told to cancel it.

**Evidence** [loan_restructure.py L277–287](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L277-L287) `LoanRestructure.validate_status_change`; [loan_restructure.py L274–275](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L274-L275) `LoanRestructure.before_update_after_submit`

**Tests cited** `TestLoanRestructure.test_status_cannot_change_after_approval`

---

<a id="l-accrual-237"></a>

### L-ACCRUAL-237 · Approval or rejection after submit drives the workflow

`state` · trigger `on_update_after_submit` · applies to Loan Restructure · confidence high

After an update of a submitted restructure, the workflow is applied only if the status before the update was Initiated.

**Evidence** [loan_restructure.py L289–295](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L289-L295) `LoanRestructure.on_update_after_submit`

---

<a id="l-accrual-238"></a>

### L-ACCRUAL-238 · Effects of approving a restructure

`posting` · trigger `on_submit, on_update_after_submit` · applies to Loan Restructure, Loan, Loan Repayment, Loan Repayment Schedule · confidence high

When the status is Approved on a submitted document: a skip request is first re-checked for demands raised since it was made. For a Normal Restructure with non-zero `unaccrued_interest`, waiver and capitalisation repayments for interest, penalty and charges, the principal adjustment and its repayments are then created. The old schedule is retired. For Normal Restructure, post-restructure charge demands, Loan totals, security deposit and restructure count follow. The new schedule becomes Active; for Installment Skip the loan terms are updated.

**Edge cases**

- The bookings are gated on unaccrued interest: when it is 0, no interest, penalty or charge waiver or capitalisation and no principal adjustment repayment is created, even if overdue amounts exist.

**Open questions**

- Whether the gate on unaccrued interest is intentional is not evident.

**Evidence** [loan_restructure.py L297–320](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L297-L320) `LoanRestructure.apply_workflow`

**Tests cited** `TestLoanRestructure.test_unaccrued_interest_capitalization_gl_entries`, `TestOverdueLoanRestructure.test_clears_principal_overdue_demands_on_normal_restructure`

---

<a id="l-accrual-239"></a>

### L-ACCRUAL-239 · Overdue principal capitalised at approval

`calculation` · trigger `called-by:apply_workflow` · applies to Loan Restructure · confidence high

Before the adjustment repayments, if principal overdue is positive and nothing was adjusted from the security deposit, `principal_adjusted` is set to the whole principal overdue; a principal adjustment above 0 then becomes a Principal Capitalization repayment and any adjusted interest an Interest Adjustment repayment.

**Edge cases**

- The value is set in memory after the document was saved and is not written back by these lines.
- A partly deposit-adjusted principal is not topped up.

**Evidence** [loan_restructure.py L905–907](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L905-L907) `LoanRestructure.set_principal_adjustment_on_restructure`; [loan_restructure.py L940–957](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L940-L957) `LoanRestructure.make_loan_repayment_for_adjustment`

---

<a id="l-accrual-240"></a>

### L-ACCRUAL-240 · Rejecting a restructure

`state` · trigger `on_update_after_submit` · applies to Loan Restructure, Loan Repayment Schedule · confidence high

When the status becomes Rejected, the schedules linked to the restructure are set to Rejected; nothing else is booked.

**Evidence** [loan_restructure.py L321–322](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_restructure/loan_restructure.py#L321-L322) `LoanRestructure.apply_workflow`

---
