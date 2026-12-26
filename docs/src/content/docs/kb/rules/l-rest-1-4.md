---
title: "L-REST-1: rules 361 to 413"
description: "Rule catalogue for Loan security, collateral, origination, integrations and reports (part 1), part 4 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 4 for [Loan security, collateral, origination, integrations and reports (part 1)](/kb/lending/l-rest-1/). Source: `frappe/lending` at `f81a4491e1cb`.

<a id="l-rest-1-361"></a>

### L-REST-1-361 · Sale item quantities and uniqueness

`validation` · trigger `validate` · applies to Loan Security Sale, Loan · confidence high

On submission the loan and applicant are locked and pledged quantities are read with locks. Mutual fund rows are split across folios. Each security and holding may appear once, the expected price is refreshed from the current price, and the running total per security of the larger of quantity and sold quantity must not exceed what is pledged. Folio units are then checked.

**Refused when**

- A repeated security and holding is refused.
- Selling more than pledged against the loan is refused.

**Evidence** [loan_security_sale.py L239–281](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.py#L239-L281) `LoanSecuritySale.validate_items`

---

<a id="l-rest-1-362"></a>

### L-REST-1-362 · Sale proceeds totals

`calculation` · trigger `validate` · applies to Loan Security Sale · confidence high

Row proceeds are sold quantity times sale price; gross proceeds are their sum and net proceeds are gross less deductions and charges.

**Edge cases**

- No rounding is applied.

**Formula**

net = sum(sold_qty * sale_price) - deductions - charges

**Evidence** [loan_security_sale.py L283–287](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.py#L283-L287) `LoanSecuritySale.set_proceeds`

---

<a id="l-rest-1-363"></a>

### L-REST-1-363 · Sale shortfall must belong to the loan

`validation` · trigger `validate` · applies to Loan Security Sale, Loan Security Shortfall · confidence high

When a sale links a Loan Security Shortfall, that shortfall must have been raised for the same loan as the sale; this is checked on every save.

**Refused when**

- A shortfall of another loan, or of no loan, is refused.

**Evidence** [loan_security_sale.py L289–300](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.py#L289-L300) `LoanSecuritySale.validate_shortfall_loan`

---

<a id="l-rest-1-364"></a>

### L-REST-1-364 · A cured shortfall cannot be sold against

`validation` · trigger `before submit` · applies to Loan Security Sale · confidence high

A sale linked to a shortfall that is already Completed cannot be submitted; the link must be cleared and another reason chosen.

**Refused when**

- Submitting against a cured shortfall is refused.

**Evidence** [loan_security_sale.py L302–312](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.py#L302-L312) `LoanSecuritySale.validate_shortfall_open`

---

<a id="l-rest-1-365"></a>

### L-REST-1-365 · Shortfall marked as sale triggered

`state` · trigger `sale submit` · applies to Loan Security Shortfall · confidence high

A linked shortfall in Pending, Notified or Escalated becomes Sale Triggered.

**Evidence** [loan_security_sale.py L314–319](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.py#L314-L319) `LoanSecuritySale.trigger_shortfall_sale`

---

<a id="l-rest-1-366"></a>

### L-REST-1-366 · Sold quantity and price required

`validation` · trigger `before submit` · applies to Loan Security Sale · confidence high

At least one item needs a positive sold quantity, and every sold item a positive sale price.

**Refused when**

- A sale with nothing sold is refused.
- A sold row without a price is refused.

**Evidence** [loan_security_sale.py L321–330](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.py#L321-L330) `LoanSecuritySale.validate_sold_items`

---

<a id="l-rest-1-367"></a>

### L-REST-1-367 · Assignment status after a sale or its cancellation

`state` · trigger `sale submit and cancel` · applies to Loan Security Assignment · confidence high

Assignments of the loan that are submitted and Pledged or Repossessed and that contain a sold security are re-evaluated: Repossessed when every security of the assignment has nothing left pledged on the loan, otherwise Pledged.

**Evidence** [loan_security_sale.py L332–347](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/loan_security_sale.py#L332-L347) `LoanSecuritySale.update_assignment_status`

---

<a id="l-rest-1-368"></a>

### L-REST-1-368 · Applying proceeds to the loan

`posting` · trigger `apply_proceeds` · applies to Loan Security Sale, Loan Repayment · confidence high

Sale charges cannot be booked when a loan has no open disbursement. Otherwise charges are booked against the first open disbursement, and gross proceeds less deductions are applied to the disbursements in order: each takes the smaller of the remainder and its loan closure payable amount. What is left is returned as surplus.

**Refused when**

- Charges with no open disbursement are refused.

**Edge cases**

- Charges are not deducted here; they are recovered through the repayment of the charge demand.

**Formula**

remaining starts at gross_proceeds - deductions

**Evidence** [proceeds.py L19–38](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/proceeds.py#L19-L38) `SaleProceeds.apply`; [proceeds.py L15–17](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/proceeds.py#L15-L17) `SaleProceeds.__init__`

---

<a id="l-rest-1-369"></a>

### L-REST-1-369 · Disbursements that receive proceeds

`calculation` · trigger `apply proceeds` · applies to Loan, Loan Disbursement · confidence high

For a Line of Credit loan the submitted disbursements not Closed are taken, ordered by disbursement date then creation. Other loans are repaid as a whole without naming a disbursement.

**Evidence** [proceeds.py L40–49](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/proceeds.py#L40-L49) `SaleProceeds.get_disbursements`

---

<a id="l-rest-1-370"></a>

### L-REST-1-370 · Repayment created from proceeds

`posting` · trigger `apply proceeds` · applies to Loan Repayment, Loan Security Sale · confidence high

A Loan Repayment is inserted and submitted with the loan, disbursement, company, posting and value date equal to the proceeds date, the amount, the chosen type and the sale name as reference. A row recording it is inserted on the sale.

**Evidence** [proceeds.py L51–78](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/proceeds.py#L51-L78) `SaleProceeds.repay`

---

<a id="l-rest-1-371"></a>

### L-REST-1-371 · Repayment type for proceeds

`calculation` · trigger `apply proceeds` · applies to Loan Repayment, Loan Product · confidence high

An amount not above the current dues (2 decimals) is a Normal Repayment. A larger one is a Pre Payment outside a moratorium. During a moratorium it is a Loan Closure when at least the closure amount less the product write off amount, and refused otherwise.

**Settings**

- Loan Product.`write_off_amount`

**Refused when**

- Proceeds above dues that do not close a loan in moratorium are refused.

**Evidence** [proceeds.py L80–105](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/proceeds.py#L80-L105) `SaleProceeds.get_repayment_type`

---

<a id="l-rest-1-372"></a>

### L-REST-1-372 · Amounts due at the proceeds date

`calculation` · trigger `apply proceeds` · applies to Loan, Loan Repayment · confidence high

Dues and closure amounts come from the repayment amount calculation as of the proceeds date for the disbursement and payment type.

**Evidence** [proceeds.py L107–113](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/proceeds.py#L107-L113) `SaleProceeds.get_amounts`

---

<a id="l-rest-1-373"></a>

### L-REST-1-373 · Booking the sale charge

`posting` · trigger `apply proceeds` · applies to Sales Invoice, Loan Demand, Loan Security Sale · confidence high

Without charges nothing is booked. With loan accounting enabled a sales invoice is raised for the configured sale charge item dated the proceeds date, billed to the applicant when a Customer; with a disbursement, its loan demands are tagged with it, and an invoice that raised no demand is refused. Without accounting a Charges demand is created. The voucher type and name are recorded on the sale.

**Settings**

- Lending Settings.`sale_charge`
- Company.`enable_loan_accounting`

**Refused when**

- An invoice that raised no loan demand is refused.

**Evidence** [proceeds.py L115–160](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_sale/proceeds.py#L115-L160) `SaleProceeds.book_charges`; [utils.py L397–398](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/utils.py#L397-L398) `loan_accounting_enabled`

---

<a id="l-rest-1-374"></a>

### L-REST-1-374 · Collateral valuation inputs

`data-model` · trigger `shortfall checks and reports` · applies to Loan Security, Loan Security Type · confidence high

A valuation uses a price map (current prices unless supplied) and the loan to value and sell loan to value ratios of securities.

**Evidence** [loan_security_shortfall.py L66–69](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L66-L69) `CollateralValuation.__init__`; [loan_security_shortfall.py L95–98](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L95-L98) `get_current_price_map`

---

<a id="l-rest-1-375"></a>

### L-REST-1-375 · Valuing the collateral of a loan

`calculation` · trigger `shortfall checks` · applies to Loan, Loan Security · confidence high

Over securities with positive pledged quantity: value is price times quantity; allowed amount is value times loan to value percent; sell amount is value times the sell ratio, or 100 when none. It also flags a missing price and whether any security has a sell level.

**Formula**

allowed = sum(value * ltv / 100); sell = sum(value * (sell_ltv or 100) / 100)

**Evidence** [loan_security_shortfall.py L71–92](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L71-L92) `CollateralValuation.value_loan`

---

<a id="l-rest-1-376"></a>

### L-REST-1-376 · Outstanding amount compared with collateral

`calculation` · trigger `shortfall checks` · applies to Loan · confidence high

The outstanding amount of a loan is its pending principal. Cancelled loans have none; Disbursed, Closed, Active, Written Off and Settled term or demand loans use total payment plus debit less credit adjustments, principal paid and total interest payable; other cases, including Partially Disbursed and Line of Credit, use disbursed amount plus debit less credit adjustments and principal paid. Values use currency precision (default 2).

**Evidence** [loan_security_shortfall.py L101–106](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L101-L106) `get_outstanding_amount`; [loan_repayment.py L2907–2940](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L2907-L2940) `get_pending_principal_amount`

---

<a id="l-rest-1-377"></a>

### L-REST-1-377 · Current loan to value percent

`calculation` · trigger `shortfall checks` · applies to Loan Security Shortfall · confidence high

Loan amount divided by security value times 100; zero when the security value is zero.

**Evidence** [loan_security_shortfall.py L109–110](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L109-L110) `get_current_ltv`

---

<a id="l-rest-1-378"></a>

### L-REST-1-378 · Shortfall reduced by a repayment

`state` · trigger `after repayment submit, queued after commit` · applies to Loan Security Shortfall, Loan Repayment · confidence high

The open shortfall of the loan is locked. When the amount passed in, the principal paid by the repayment, is at least the shortfall amount, it becomes Completed with zero percentage and a cure method, and untouched draft sales are discarded. Otherwise the shortfall amount is reduced by it.

**Edge cases**

- Nothing happens without an open shortfall.
- Open means Pending, Notified, Escalated or Sale Triggered.

**Formula**

shortfall_amount = shortfall_amount - principal_amount_paid

**Evidence** [loan_security_shortfall.py L113–143](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L113-L143) `update_shortfall_status`; [loan_repayment.py L1296–1305](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_repayment/loan_repayment.py#L1296-L1305) `LoanRepayment.enqueue_shortfall_status_update`

---

<a id="l-rest-1-379"></a>

### L-REST-1-379 · Proposing an additional pledge for a loan

`automation` · trigger `whitelisted add_security from the shortfall form` · applies to Loan Security Assignment, Loan · confidence high

With read permission on the loan an unsaved assignment is returned with loan, company, applicant and the security owner set to the applicant.

**Evidence** [loan_security_shortfall.py L147–162](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L147-L162) `add_security`

---

<a id="l-rest-1-380"></a>

### L-REST-1-380 · Which loans and applicants a shortfall run checks

`automation` · trigger `submission of Process Loan Security Shortfall` · applies to Loan, Sanctioned Loan Amount, Loan Security Shortfall · confidence high

Loans checked are secured loans in Disbursed or Partially Disbursed, optionally one loan or applicant. Applicants checked are Customers with a Sanctioned Loan Amount. Existing open shortfalls are mapped by loan, and by applicant for those without a loan. The process submits the check without loan or applicant restriction.

**Evidence** [loan_security_shortfall.py L165–208](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L165-L208) `check_for_ltv_shortfall`; [loan_security_shortfall.py L49–50](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L49-L50) `<module>`; [process_loan_security_shortfall.py L36–37](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/process_loan_security_shortfall/process_loan_security_shortfall.py#L36-L37) `ProcessLoanSecurityShortfall.on_submit`

---

<a id="l-rest-1-381"></a>

### L-REST-1-381 · Loan level shortfall detection

`calculation` · trigger `shortfall run` · applies to Loan, Loan Security Shortfall · confidence high

For each loan the shortfall is outstanding less allowed amount. With pledged quantity and a shortfall above zero at 6 decimals it is created or updated, and marked sale triggered when no price is missing, some security has a sell level and outstanding exceeds the sell amount. Otherwise an existing open shortfall is closed when the shortfall is zero or less.

**Edge cases**

- A loan with nothing pledged but money outstanding gets no new shortfall.

**Formula**

shortfall = outstanding - allowed

**Evidence** [loan_security_shortfall.py L211–232](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L211-L232) `check_for_ltv_shortfall`

---

<a id="l-rest-1-382"></a>

### L-REST-1-382 · Applicant level shortfall detection

`calculation` · trigger `shortfall run` · applies to Sanctioned Loan Amount, Loan Security Shortfall · confidence high

Open applicant shortfalls of applicants no longer holding a sanctioned amount are closed. For each applicant the allowed value of all pledges is compared with total pending principal: a negative difference creates or updates an applicant shortfall of that size with the loan to value on full market value; otherwise an open one is closed. The sanctioned amount limit is then set to the allowed value.

**Formula**

shortfall = pending_principal_amount - security_value

**Evidence** [loan_security_shortfall.py L235–265](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L235-L265) `check_for_ltv_shortfall`

---

<a id="l-rest-1-383"></a>

### L-REST-1-383 · Allowed value of an applicant pledges

`calculation` · trigger `applicant shortfall check` · applies to Loan Security · confidence high

Current prices times pledged quantity times the loan to value ratio, summed; missing price or ratio counts as 0.

**Evidence** [loan_disbursement.py L962–998](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_disbursement/loan_disbursement.py#L962-L998) `get_total_pledged_security_value`; [loan_security_shortfall.py L241–241](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L241-L241) `check_for_ltv_shortfall`

---

<a id="l-rest-1-384"></a>

### L-REST-1-384 · Closing a shortfall without cover

`state` · trigger `shortfall run` · applies to Loan Security Shortfall · confidence high

The shortfall is set Completed with zero amount and percentage, without a cure method.

**Evidence** [loan_security_shortfall.py L268–274](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L268-L274) `close_shortfall_without_cover`

---

<a id="l-rest-1-385"></a>

### L-REST-1-385 · Creating or updating a shortfall record

`posting` · trigger `shortfall run` · applies to Loan Security Shortfall · confidence high

The open shortfall of the loan, or of the applicant with no loan, is reused; otherwise a new one is made. Applicant type is always set to Customer, applicant to the given value, with time, loan amount, security value, shortfall amount and percentage, process reference and missing price flag. A sale triggered one gets that status; it is saved.

**Edge cases**

- For a loan shortfall the applicant passed is empty.
- An existing status is kept unless a sale is triggered.

**Evidence** [loan_security_shortfall.py L277–318](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L277-L318) `create_loan_security_shortfall`

---

<a id="l-rest-1-386"></a>

### L-REST-1-386 · Ratios per security

`data-model` · trigger `valuation` · applies to Loan Security, Loan Security Type · confidence high

For all or listed securities the ratio field (loan to value, or sell ratio) of the security is used when non zero, else that of its type.

**Evidence** [loan_security_shortfall.py L321–341](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L321-L341) `get_ltv_ratio_map`

---

<a id="l-rest-1-387"></a>

### L-REST-1-387 · Applicant collateral summary

`calculation` · trigger `applicant shortfall` · applies to Loan Security · confidence high

Over positive pledged quantities of the applicant: market value is price times quantity and a flag shows any missing price; the helper for loans tells whether any quantity is positive.

**Evidence** [loan_security_shortfall.py L348–357](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L348-L357) `get_applicant_collateral`; [loan_security_shortfall.py L344–345](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L344-L345) `has_pledged_qty`

---

<a id="l-rest-1-388"></a>

### L-REST-1-388 · Immediate recheck of a loan shortfall

`state` · trigger `assignment submit, sale submit and cancel` · applies to Loan Security Shortfall · confidence high

If the loan has an open shortfall (locked), its outstanding and collateral are recomputed. A shortfall of zero or less at 6 decimals closes it with the given cure method; otherwise value, amount and percentage are refreshed. No new shortfall is created here.

**Evidence** [loan_security_shortfall.py L360–387](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L360-L387) `recheck_loan_shortfall`; [loan_security_assignment.py L99–100](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_assignment/loan_security_assignment.py#L99-L100) `LoanSecurityAssignment.on_submit`

---

<a id="l-rest-1-389"></a>

### L-REST-1-389 · Completing an open shortfall

`state` · trigger `run or recheck` · applies to Loan Security Shortfall · confidence high

The shortfall becomes Completed with zero amount and percentage and the given or derived cure method, and untouched sales are discarded.

**Evidence** [loan_security_shortfall.py L390–404](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L390-L404) `update_pending_shortfall`

---

<a id="l-rest-1-390"></a>

### L-REST-1-390 · Discarding untouched draft sales

`automation` · trigger `shortfall completion` · applies to Loan Security Sale · confidence high

Draft sales of the shortfall with no item sold are deleted ignoring permissions; drafts with a sold quantity remain.

**Evidence** [loan_security_shortfall.py L407–412](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L407-L412) `discard_untouched_sales`

---

<a id="l-rest-1-391"></a>

### L-REST-1-391 · How a shortfall was cured

`calculation` · trigger `completion` · applies to Loan Security Shortfall · confidence high

In order: Sale if a submitted sale is linked; Repayment if a submitted repayment of the loan (or applicant) was created since the shortfall; Additional Pledge if a submitted Pledged assignment was; else Price Recovery.

**Evidence** [loan_security_shortfall.py L415–428](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L415-L428) `get_cure_method`

---

<a id="l-rest-1-392"></a>

### L-REST-1-392 · Pending principal of an applicant

`calculation` · trigger `applicant shortfall` · applies to Loan · confidence high

Over loans of the applicant in Disbursed or Partially Disbursed: total payment less total interest payable less principal paid.

**Edge cases**

- Loans with another status, such as Active, are not counted.

**Formula**

sum(total_payment) - sum(total_interest_payable) - sum(total_principal_paid)

**Evidence** [loan_security_shortfall.py L431–439](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_shortfall/loan_security_shortfall.py#L431-L439) `get_pending_principal_amount_for_applicant`

---

<a id="l-rest-1-393"></a>

### L-REST-1-393 · Security type save

`validation` · trigger `validate and on update` · applies to Loan Security Type · confidence high

Saving checks the sell ratio and afterwards copies a changed mutual fund flag to the securities of the type.

**Evidence** [loan_security_type.py L33–34](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_type/loan_security_type.py#L33-L34) `LoanSecurityType.validate`; [loan_security_type.py L36–37](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_type/loan_security_type.py#L36-L37) `LoanSecurityType.on_update`

---

<a id="l-rest-1-394"></a>

### L-REST-1-394 · Sell LTV floor on the security type

`validation` · trigger `validate` · applies to Loan Security Type, Loan Security · confidence high

A non zero `sell_ltv` must be at least the `loan_to_value_ratio`.

**Refused when**

- A sell ratio below the loan to value ratio is refused.

**Evidence** [loan_security_type.py L40–46](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_type/loan_security_type.py#L40-L46) `validate_sell_ltv`

---

<a id="l-rest-1-395"></a>

### L-REST-1-395 · Security type dashboard

`report` · trigger `form dashboard` · applies to Loan Security Type · confidence high

Links Loan Security, Loan Security Price, Loan Security Assignment and Loan Security Release by `loan_security_type`.

**Evidence** [loan_security_type_dashboard.py L1–8](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan_security_type/loan_security_type_dashboard.py#L1-L8) `get_data`

---

<a id="l-rest-1-396"></a>

### L-REST-1-396 · One sanctioned amount per applicant and company

`validation` · trigger `validate` · applies to Sanctioned Loan Amount · confidence high

A second record for the same applicant and company is refused.

**Refused when**

- A duplicate record is refused.

**Edge cases**

- Applicant type is not part of the check.

**Evidence** [sanctioned_loan_amount.py L25–35](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/sanctioned_loan_amount/sanctioned_loan_amount.py#L25-L35) `SanctionedLoanAmount.validate`

---

<a id="l-rest-1-397"></a>

### L-REST-1-397 · Telemetry skip conditions

`integration` · trigger `any telemetry call` · applies to all transactions · confidence high

Nothing is recorded during install, migrate, patch, test or import, or when telemetry is not enabled.

**Evidence** [telemetry.py L61–69](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L61-L69) `_skip_context`; [telemetry.py L72–73](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L72-L73) `_should_skip`

---

<a id="l-rest-1-398"></a>

### L-REST-1-398 · Telemetry property filtering

`permission` · trigger `any telemetry event` · applies to all transactions · confidence high

Only empty values, booleans and numbers pass as they are; text passes only for keys with a fixed vocabulary, unknown values becoming other. All other properties are dropped.

**Evidence** [telemetry.py L76–83](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L76-L83) `sanitize_properties`; [telemetry.py L23–58](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L23-L58) `<module>`

---

<a id="l-rest-1-399"></a>

### L-REST-1-399 · Telemetry never blocks business actions

`integration` · trigger `telemetry handlers` · applies to all transactions · confidence high

Every telemetry handler logs any error it raises and swallows it, so telemetry never blocks a submit.

**Evidence** [telemetry.py L86–96](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L86-L96) `never_raise`; [telemetry.py L90–94](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L90-L94) `never_raise.wrapper`

---

<a id="l-rest-1-400"></a>

### L-REST-1-400 · Recording a usage event

`integration` · trigger `each capture` · applies to all transactions · confidence high

An event is sent with sanitised properties and then the conversion check runs.

**Evidence** [telemetry.py L99–105](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L99-L105) `capture`

---

<a id="l-rest-1-401"></a>

### L-REST-1-401 · Once only telemetry milestones

`state` · trigger `first time events` · applies to Lending Telemetry Milestone · confidence high

A milestone is claimed by inserting a record for the event inside a savepoint; failure to insert means already claimed. If sending fails the claim is deleted and the error raised.

**Evidence** [telemetry.py L111–118](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L111-L118) `_claim_milestone`; [telemetry.py L121–122](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L121-L122) `_release_milestone`; [telemetry.py L125–137](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L125-L137) `_claim_and_send`

---

<a id="l-rest-1-402"></a>

### L-REST-1-402 · First time events only for young sites

`integration` · trigger `first time events` · applies to Lending Telemetry Milestone · confidence high

A first time event is sent only when site age is known, not zero and at most 30 days, with the day since install added. It drives the conversion check unless told otherwise.

**Evidence** [telemetry.py L140–157](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L140-L157) `capture_first`; [telemetry.py L19–19](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L19-L19) `<module>`

---

<a id="l-rest-1-403"></a>

### L-REST-1-403 · Site conversion event

`integration` · trigger `after events` · applies to Lending Telemetry Milestone · confidence high

Once per site: the first event only records a start marker; a later event more than 14 days after it sends a conversion event with the days elapsed.

**Evidence** [telemetry.py L169–192](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L169-L192) `_track_conversion`; [telemetry.py L164–166](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L164-L166) `<module>`

---

<a id="l-rest-1-404"></a>

### L-REST-1-404 · Lead and application submission events

`integration` · trigger `on submit` · applies to Loan Lead, Loan Application · confidence high

A submitted lead reports applicant and employment type, pre qualification status and whether bureau consent and report exist. A submitted application reports applicant type, status, term and secured flags, whether it came from a lead and has a decision. Both claim a first time event.

**Evidence** [telemetry.py L199–210](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L199-L210) `on_loan_lead_submit`; [telemetry.py L214–226](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L214-L226) `on_loan_application_submit`

---

<a id="l-rest-1-405"></a>

### L-REST-1-405 · Loan booking and disbursement events

`integration` · trigger `on submit` · applies to Loan, Loan Disbursement · confidence high

Booking reports applicant type, repayment method, frequency and periods, term, secured, application, partner and import flags. Disbursement reports applicant type, frequency, term, partner, withheld deposit and import flags. Each claims a first time event.

**Evidence** [telemetry.py L230–245](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L230-L245) `on_loan_submit`; [telemetry.py L249–261](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L249-L261) `on_loan_disbursement_submit`

---

<a id="l-rest-1-406"></a>

### L-REST-1-406 · Repayment, restructure and write off events

`integration` · trigger `on submit` · applies to Loan Repayment, Loan Restructure, Loan Write Off · confidence high

Repayment reports type and term, NPA, backdated, bulk, partner and import flags and claims a first time event. Restructure reports type, status, NPA and waived charges. Write off reports NPA and settlement flags.

**Evidence** [telemetry.py L265–278](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L265-L278) `on_loan_repayment_submit`; [telemetry.py L282–291](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L282-L291) `on_loan_restructure_submit`; [telemetry.py L295–302](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L295-L302) `on_loan_write_off_submit`

---

<a id="l-rest-1-407"></a>

### L-REST-1-407 · Events for other submitted documents

`integration` · trigger `on submit` · applies to Loan Adjustment, Loan Refund, Loan Balance Adjustment, Loan Transfer, Loan Security Assignment, Loan Security Release, Loan Security Deposit, Bulk Repayment Log, Credit Bureau Report, Loan Decision · confidence high

Each document type maps to an event name with selected properties; security pledge, bureau report and loan decision also claim a first time event.

**Evidence** [telemetry.py L338–342](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L338-L342) `on_submit_event`; [telemetry.py L307–334](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L307-L334) `<module>`

---

<a id="l-rest-1-408"></a>

### L-REST-1-408 · NPA, freeze and collection case events

`integration` · trigger `after insert` · applies to Loan NPA Log, Loan Freeze Log, Collection Case · confidence high

NPA log insert reports NPA, manual and delinked flags; freeze log insert records a status change; a new collection case reports applicant type and status and claims a first time event.

**Evidence** [telemetry.py L349–353](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L349-L353) `on_loan_npa_log_insert`; [telemetry.py L357–358](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L357-L358) `on_loan_freeze_log_insert`; [telemetry.py L362–364](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L362-L364) `on_collection_case_insert`

---

<a id="l-rest-1-409"></a>

### L-REST-1-409 · Closure, charge, price and preview events

`integration` · trigger `closure APIs and other APIs` · applies to Loan · confidence high

Loan closure reports requested or closed, and only an actual closure claims the first closure event. Manual charges report the basis, bulk price updates the count, and schedule previews the frequency and tenure.

**Evidence** [telemetry.py L368–372](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L368-L372) `capture_loan_closure`; [telemetry.py L379–380](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L379-L380) `capture_charge_applied`; [telemetry.py L384–385](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L384-L385) `capture_security_prices_updated`; [telemetry.py L389–393](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L389-L393) `capture_repayment_schedule_previewed`; [loan.py L1073–1073](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/loan_management/doctype/loan/loan.py#L1073-L1073) `<module>`

---

<a id="l-rest-1-410"></a>

### L-REST-1-410 · Process run and setup milestones

`integration` · trigger `process submit and setup insert` · applies to Process Loan Interest Accrual, Process Loan Demand, Loan Product, Scorecard · confidence high

The first run of each process (accrual, demand, classification, dunning, accounting, security shortfall) is recorded without driving conversion; the first creation of each setup record type (product, security type, partner, dunning rule, strategy, scorecard, category, classification, document type, purpose) is recorded.

**Evidence** [telemetry.py L408–411](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L408-L411) `on_process_submit`; [telemetry.py L432–435](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L432-L435) `on_milestone_insert`; [telemetry.py L397–428](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L397-L428) `<module>`

---

<a id="l-rest-1-411"></a>

### L-REST-1-411 · Daily portfolio summary

`report` · trigger `daily scheduler` · applies to Loan, Loan Disbursement, Loan Repayment, Loan Demand · confidence high

Skipped when telemetry is off or no submitted loan is Disbursed, Active or Partially Disbursed. Otherwise it sends counts of active, NPA and overdue loans (days past due above 0), and yesterday disbursements, repayments and demands, plus the weekday.

**Evidence** [telemetry.py L442–472](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/telemetry.py#L442-L472) `capture_daily_portfolio_pulse`

---

<a id="l-rest-1-412"></a>

### L-REST-1-412 · App tile permission

`permission` · trigger `apps screen` · applies to all transactions · confidence high

The Lending app tile is allowed for Administrator and for system users, not for website users.

**Evidence** [utils.py L7–14](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/utils.py#L7-L14) `check_app_permission`; [hooks.py L16–16](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/hooks.py#L16-L16) `<module>`

---

<a id="l-rest-1-413"></a>

### L-REST-1-413 · Inclusive date range

`calculation` · trigger `accrual and loan date loops` · applies to Loan Interest Accrual, Loan · confidence high

Dates from start to end are produced one per day, both ends included; an end before the start gives none.

**Evidence** [utils.py L17–20](https://github.com/frappe/lending/blob/f81a4491e1cbfc97c16063011382226bf232a452/lending/utils.py#L17-L20) `daterange`

---
