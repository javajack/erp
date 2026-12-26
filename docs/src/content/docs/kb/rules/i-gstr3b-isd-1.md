---
title: "I-GSTR3B-ISD: rules 001 to 120"
description: "Rule catalogue for GSTR-3B, input service distribution, ITC-04, bill of entry and return export, part 1 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 4 for [GSTR-3B, input service distribution, ITC-04, bill of entry and return export](/kb/india-gst/i-gstr3b-isd/). Source: `resilient-tech/india-compliance` at `e5fa88154747`.

<a id="i-gstr3b-isd-001"></a>

### I-GSTR3B-ISD-001 · Expose the unpaid amount

`state` · trigger `onload` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The server adds `outstanding_amount` to the load response only for status 1. Draft and cancelled bills receive no balance from this hook.

**Conditions**

- The bill has submitted status.

**Evidence** [bill_of_entry.py L43–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L43-L47) `BillofEntry.onload`

**Tests cited** `TestBillofEntry.test_pay_bill_of_entry_in_parts`, `TestBillofEntry.test_cancel_and_amend_paid_bill_of_entry`

---

<a id="i-gstr3b-isd-002"></a>

### I-GSTR3B-ISD-002 · Calculate remaining customs liability

`calculation` · trigger `onload` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The bill subtracts net journal debits in account currency from the payable rounded to its field precision. It treats an absent aggregate as zero, rounds the difference at the same precision and floors it at zero.

**Conditions**

- Only submitted journal rows matching bill type, name and customs payable account count.

**Edge cases**

- Credits can restore an unpaid amount. Overpayments never produce a negative displayed balance.

**Formula**

Paid = sum of debits minus sum of credits. Outstanding = max(0, rounded(rounded(payable) − paid)).

**Evidence** [bill_of_entry.py L50–65](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L50-L65) `BillofEntry.outstanding_amount`

**Tests cited** `TestBillofEntry.test_pay_bill_of_entry_in_parts`, `TestBillofEntry.test_rounding_leaves_nothing_to_pay`, `TestBillofEntry.test_nothing_payable`, `TestBillofEntry.test_cancel_and_amend_paid_bill_of_entry`

---

<a id="i-gstr3b-isd-003"></a>

### I-GSTR3B-ISD-003 · Refresh taxes before validation

`calculation` · trigger `before_validate` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The bill validates templates before creating the tax controller. It sets item rates, recomputes customs and taxable totals, then refreshes tax amounts. Only customs duty and taxes are payable.

**Conditions**

- The bill enters its pre-validation phase.

**Steps**

1. Check item templates and populate item rates.
2. Sum duties and taxable values before recalculating taxes and payable.

**Formula**

`total_amount_payable` = `total_customs_duty` + `total_taxes`.

**Evidence** [bill_of_entry.py L67–68](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L67-L68) `BillofEntry.before_validate`; [bill_of_entry.py L131–136](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L131-L136) `BillofEntry.set_taxes_and_totals`; [bill_of_entry.py L138–141](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L138-L141) `BillofEntry.calculate_totals`

**Tests cited** `TestBillofEntry.test_create_bill_of_entry`, `TestBillofEntry.test_charge_type_actual_preserves_item_wise_tax_rates`, `TestBillofEntry.test_get_items_keeps_existing_rows`

---

<a id="i-gstr3b-isd-004"></a>

### I-GSTR3B-ISD-004 · Build the customs tax base

`calculation` · trigger `called-by:calculate_totals` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

Each row adds duty to assessable value without multiplying by quantity. The bill totals the resulting taxable values and duties separately, starting both at zero.

**Conditions**

- The calculation visits every bill item.

**Edge cases**

- The duty and taxable totals are not rounded here, and this step does not default a missing `assessable_value` or `customs_duty` to zero.

**Formula**

`taxable_value` = `assessable_value` + `customs_duty`. Each header total is the sum of the corresponding row values.

**Evidence** [bill_of_entry.py L143–153](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L143-L153) `BillofEntry.set_total_customs_and_taxable_values`

**Tests cited** `TestBillofEntry.test_create_bill_of_entry`, `TestBillofEntry.test_get_items_keeps_existing_rows`

---

<a id="i-gstr3b-isd-005"></a>

### I-GSTR3B-ISD-005 · Replace a template outside its applicable set

`defaulting` · trigger `called-by:set_taxes_and_totals` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The bill supplies current taxable value as both net rates, together with tax category, bill date and company. It checks item taxes followed by group taxes from the immediate group up to the root. If validation returns candidates excluding the selected template, it chooses the first and reports the row change. No candidates or a valid choice leaves the selection intact.

**Conditions**

- The item has a code and a selected item tax template, and the item or a parent group supplies tax records.

**Steps**

1. Collect the item's own tax records before those of its group and successive ancestors.
2. Validate that list against the bill date, company, category and current taxable value.
3. Retain a qualifying selection. If alternatives exist and the selection fails, replace it with the first candidate and notify the user.

**Edge cases**

- The template check runs before this pass recomputes `taxable_value`, so the value compared with the template's rate range is the one the row held beforehand, not assessable value plus duty as just edited.

**Porting notes**

- The lookup precedes recomputation of row taxable values.

**Evidence** [bill_of_entry.py L281–318](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L281-L318) `BillofEntry.validate_item_tax_template`; [bill_of_entry.py L131–136](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L131-L136) `BillofEntry.set_taxes_and_totals`

---

<a id="i-gstr3b-isd-006"></a>

### I-GSTR3B-ISD-006 · Apply account rates per item

`defaulting` · trigger `before_validate` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

For Actual charges the controller sets the row rate to zero and preserves manual item rates, defaulting missing JSON to an empty object. Other rows clear rates when there are no items. Otherwise they update the existing map by item name using the template detail matching template and account, falling back to the tax row rate.

**Conditions**

- There are tax rows to process.

**Steps**

1. Preserve manual item allocations for Actual rows and set their header rate to zero.
2. For other rows, clear the map if there are no items. Otherwise update each named item using its account-specific template rate or the row rate.

**Edge cases**

- The update leaves unrelated existing keys in a nonempty map.

**Evidence** [bill_of_entry.py L131–136](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L131-L136) `BillofEntry.set_taxes_and_totals`; [taxes_controller.py L126–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L126-L161) `<module>`; [taxes_controller.py L226–258](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L226-L258) `<module>`

**Tests cited** `TestBillofEntry.test_charge_type_actual_preserves_item_wise_tax_rates`, `TestBillofEntry.test_get_items_keeps_existing_rows`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr3b-isd-007"></a>

### I-GSTR3B-ISD-007 · Calculate charges and running totals

`calculation` · trigger `called-by:calculate_totals` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

Actual rows keep their numeric amount. For other rows, the controller sums rate times quantity for On Item Quantity and rate times taxable value divided by 100 otherwise. Missing item rates count as zero. Only calculated rows on round-off accounts round to whole units, using nearest with ties to even. Each `base_total` includes the taxable base plus taxes through that row.

**Conditions**

- The bill has recomputed its taxable base.

**Steps**

1. Calculate the taxable base and identify the accounts subject to whole-unit rounding.
2. Visit charges in table order and obtain each final amount before adding it to the running sum.
3. Store each running total with the base included and store the final charge sum separately.

**Formula**

`total_taxes` = sum of final row amounts. Calculated charge = sum of item rate × applicable multiplier.

**Evidence** [bill_of_entry.py L138–141](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L138-L141) `BillofEntry.calculate_totals`; [taxes_controller.py L187–204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L187-L204) `<module>`; [taxes_controller.py L260–272](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L260-L272) `<module>`

**Tests cited** `TestBillofEntry.test_create_bill_of_entry`, `TestBillofEntry.test_non_gst_charge_in_boe`, `TestBillofEntry.test_charge_type_actual_preserves_item_wise_tax_rates`

---

<a id="i-gstr3b-isd-008"></a>

### I-GSTR3B-ISD-008 · Reset matching and refresh item GST

`state` · trigger `validate` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

Validation classifies tax rows, checks purchases and taxes, then sets `reconciliation_status` to Unreconciled. It updates GST treatment and item detail before valuation and claim period checks. The temporary detail list pairs typed taxes and rates with existing items by row name, skipping untyped taxes and unmatched keys.

**Conditions**

- The customs bill is being validated.

**Steps**

1. Classify and validate.
2. Reset reconciliation, update GST and valuation, then process the claim period.

**Evidence** [bill_of_entry.py L73–80](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L73-L80) `BillofEntry.validate`; [taxes_controller.py L85–88](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L85-L88) `<module>`; [taxes_controller.py L37–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L37-L59) `<module>`

**Tests cited** `TestBillofEntry.test_gst_details_in_boe`, `TestBillofEntry.test_itc_claim_period_auto_set`

---

<a id="i-gstr3b-isd-009"></a>

### I-GSTR3B-ISD-009 · Match the purchase company

`validation` · trigger `validate` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The bill checks each distinct invoice returned by the name lookup against its company. The lookup itself does not compare the requested and returned counts.

**Conditions**

- The query finds a Purchase Invoice named on at least one item.

**Refused when**

- A different company stops validation and identifies the invoice and expected company.

**Evidence** [bill_of_entry.py L155–167](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L155-L167) `BillofEntry.validate_purchase_invoice`

---

<a id="i-gstr3b-isd-010"></a>

### I-GSTR3B-ISD-010 · Match the purchase registration

`validation` · trigger `validate` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The company GSTIN on each retrieved purchase must equal the company GSTIN on the bill, even when the company itself matches.

**Conditions**

- The invoice is among the purchases found for bill items.

**Refused when**

- A registration mismatch reports the invoice and required company GSTIN.

**Evidence** [bill_of_entry.py L155–163](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L155-L163) `BillofEntry.validate_purchase_invoice`; [bill_of_entry.py L169–174](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L169-L174) `BillofEntry.validate_purchase_invoice`

---

<a id="i-gstr3b-isd-011"></a>

### I-GSTR3B-ISD-011 · Require submitted purchases

`validation` · trigger `validate` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

Only a purchase with document status 1 passes the submission check. The bill cannot use a draft or cancelled purchase.

**Conditions**

- An invoice was retrieved for the bill.

**Refused when**

- For any other status the user is told to submit the named purchase first.

**Evidence** [bill_of_entry.py L155–163](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L155-L163) `BillofEntry.validate_purchase_invoice`; [bill_of_entry.py L176–181](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L176-L181) `BillofEntry.validate_purchase_invoice`

---

<a id="i-gstr3b-isd-012"></a>

### I-GSTR3B-ISD-012 · Require customs applicability

`validation` · trigger `validate` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

Each invoice must have `is_boe_applicable` enabled. A disabled flag blocks inclusion regardless of the item's quantity.

**Conditions**

- An invoice was retrieved for the bill.

**Refused when**

- The error identifies the purchase excluded from customs processing.

**Evidence** [bill_of_entry.py L155–163](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L155-L163) `BillofEntry.validate_purchase_invoice`; [bill_of_entry.py L183–186](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L183-L186) `BillofEntry.validate_purchase_invoice`

**Tests cited** `TestBillofEntry.test_sez_goods_with_gst_taxes_cannot_be_linked_to_boe`, `TestBillofEntry.test_boe_not_applicable_excludes_invoice_from_boe`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr3b-isd-013"></a>

### I-GSTR3B-ISD-013 · Require a purchase line reference

`validation` · trigger `validate` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

Every item must carry the purchase detail key `pi_detail`. The presence of a purchase header alone does not satisfy this check.

**Conditions**

- The bill contains item rows.

**Refused when**

- A blank detail stops validation and identifies the row needing a Purchase Invoice Item.

**Evidence** [bill_of_entry.py L155–156](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L155-L156) `BillofEntry.validate_purchase_invoice`; [bill_of_entry.py L188–197](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L188-L197) `BillofEntry.validate_purchase_invoice`

---

<a id="i-gstr3b-isd-014"></a>

### I-GSTR3B-ISD-014 · Check membership in the combined purchase lines

`validation` · trigger `validate` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The bill retrieves all line names belonging to any purchase named on the bill. It accepts the key if it belongs to that combined set, without pairing it again to this row’s purchase.

**Conditions**

- The row supplies a purchase detail key.

**Refused when**

- An absent key in the combined set produces a row error naming the detail and stated purchase.

**Evidence** [bill_of_entry.py L155–156](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L155-L156) `BillofEntry.validate_purchase_invoice`; [bill_of_entry.py L188–194](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L188-L194) `BillofEntry.validate_purchase_invoice`; [bill_of_entry.py L198–205](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L198-L205) `BillofEntry.validate_purchase_invoice`

---

<a id="i-gstr3b-isd-015"></a>

### I-GSTR3B-ISD-015 · Require a configured integrated tax account

`validation` · trigger `validate` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The tax validator requires an input IGST account even when no charge has a positive amount. It cannot continue with an empty account.

**Conditions**

- The bill requests the company Input configuration with failure reporting enabled.

**Settings**

- GST Settings must supply the company input `igst_account`.

**Refused when**

- A missing input IGST account directs the user to configure it for the company.

**Evidence** [bill_of_entry.py L207–212](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L207-L212) `BillofEntry.validate_taxes`

**Tests cited** `TestBillofEntry.test_non_input_gst_account_in_boe`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr3b-isd-016"></a>

### I-GSTR3B-ISD-016 · Check account ownership and level

`validation` · trigger `validate` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The bill requires the charge account to belong to its company and be a leaf. Only after these tests does it skip special GST checks for zero amounts or accounts outside the company GST set.

**Conditions**

- Every tax row is checked before any zero amount or non-GST exemption.

**Refused when**

- A foreign or unresolved account produces a company mismatch identifying the row.
- A group account prompts the user to choose an individual account.

**Evidence** [bill_of_entry.py L214–220](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L214-L220) `BillofEntry.validate_taxes`; [accounts_controller.py L4000–4016](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4000-L4016) `<module>`

---

<a id="i-gstr3b-isd-017"></a>

### I-GSTR3B-ISD-017 · Restrict nonzero GST charges

`validation` · trigger `validate` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

Only the input accounts for IGST, cess and non-ad-valorem cess can carry these charges. Non-GST charges and zero amounts bypass this restriction.

**Conditions**

- The tax amount is truthy and the account is in the company GST account set.

**Refused when**

- Any other GST account with an amount produces a row error limiting the charge to input IGST or cess.

**Evidence** [bill_of_entry.py L214–216](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L214-L216) `BillofEntry.validate_taxes`; [bill_of_entry.py L219–231](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L219-L231) `BillofEntry.validate_taxes`

**Tests cited** `TestBillofEntry.test_non_gst_charge_in_boe`, `TestBillofEntry.test_non_input_gst_account_in_boe`

---

<a id="i-gstr3b-isd-018"></a>

### I-GSTR3B-ISD-018 · Constrain quantity charges

`validation` · trigger `validate` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The bill allows quantity charging only for a type containing `cess_non_advol`. Such a type may use On Item Quantity or Actual. Untyped rows bypass this test.

**Conditions**

- The nonzero GST charge has a tax type.

**Refused when**

- A quantity charge on another type identifies the incompatible row.
- A non-ad-valorem type with any other basis prompts the user to choose quantity or actual.

**Evidence** [bill_of_entry.py L219–220](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L219-L220) `BillofEntry.validate_taxes`; [bill_of_entry.py L233–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L233-L233) `BillofEntry.validate_taxes`; [transaction.py L496–519](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L496-L519) `<module>`

**Tests cited** `TestBillofEntry.test_non_input_gst_account_in_boe`

---

<a id="i-gstr3b-isd-019"></a>

### I-GSTR3B-ISD-019 · Demand item rates on manual GST

`validation` · trigger `validate` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The validator decodes `item_wise_tax_rates` and requires a nonempty result. Other charge types skip this manual allocation check.

**Conditions**

- A nonzero GST account row uses Actual.

**Refused when**

- An empty allocation stops the bill because item tax reporting would be incomplete.

**Evidence** [bill_of_entry.py L219–220](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L219-L220) `BillofEntry.validate_taxes`; [bill_of_entry.py L235–246](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L235-L246) `BillofEntry.validate_taxes`

**Tests cited** `TestBillofEntry.test_charge_type_actual_without_item_wise_tax_rates`, `TestBillofEntry.test_charge_type_actual_preserves_item_wise_tax_rates`

---

<a id="i-gstr3b-isd-020"></a>

### I-GSTR3B-ISD-020 · Reconcile manual tax with item rates

`validation` · trigger `validate` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The bill indexes item quantities and taxable values by name. It sums each supplied rate times quantity for exact type `cess_non_advol` or times taxable value divided by 100 otherwise. Unknown keys contribute zero. The unrounded absolute discrepancy may equal 1.

**Conditions**

- The charge is nonzero GST with Actual basis and a populated rate map.

**Refused when**

- A difference greater than 1 reports the row and entered amount and suggests quantity charging for specific cess or net total for other GST.

**Formula**

Difference = absolute value of (sum of rate × multiplier − `tax_amount`).

**Evidence** [bill_of_entry.py L219–220](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L219-L220) `BillofEntry.validate_taxes`; [bill_of_entry.py L235–238](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L235-L238) `BillofEntry.validate_taxes`; [bill_of_entry.py L248–274](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L248-L274) `BillofEntry.validate_taxes`

**Tests cited** `TestBillofEntry.test_charge_type_actual_without_item_wise_tax_rates`, `TestBillofEntry.test_charge_type_actual_preserves_item_wise_tax_rates`

---

<a id="i-gstr3b-isd-021"></a>

### I-GSTR3B-ISD-021 · Require an IGST row

`validation` · trigger `validate` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The set of charge account heads must include the configured input IGST account. This membership check imposes no minimum tax amount.

**Conditions**

- The bill has completed its charge checks.

**Refused when**

- If absent, the user is told which integrated tax account must be present.

**Evidence** [bill_of_entry.py L276–279](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L276-L279) `BillofEntry.validate_taxes`

**Tests cited** `TestBillofEntry.test_non_input_gst_account_in_boe`

---

<a id="i-gstr3b-isd-022"></a>

### I-GSTR3B-ISD-022 · Identify new bill items

`defaulting` · trigger `called-by:set_missing_values` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

When applying defaults the bill gives each unnamed item a generated hash of length 10. Existing names remain stable and every customs duty is converted to a numeric value before account defaults.

**Conditions**

- Bill defaults are requested for the current items.

**Evidence** [bill_of_entry.py L114–116](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L114-L116) `BillofEntry.set_defaults`; [bill_of_entry.py L118–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L118-L124) `BillofEntry.set_item_defaults`

**Tests cited** `TestBillofEntry.test_get_items_keeps_existing_rows`

---

<a id="i-gstr3b-isd-023"></a>

### I-GSTR3B-ISD-023 · Default the customs accounts

`defaulting` · trigger `called-by:set_missing_values` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The bill reads its cached company and fills each empty customs account independently. It preserves any expense or payable account already selected.

**Conditions**

- The bill is applying company defaults.

**Settings**

- Company fields `default_customs_expense_account` and `default_customs_payable_account` supply missing accounts.

**Evidence** [bill_of_entry.py L114–116](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L114-L116) `BillofEntry.set_defaults`; [bill_of_entry.py L126–129](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L126-L129) `BillofEntry.set_default_accounts`

**Tests cited** `TestBillofEntry.test_get_items_keeps_existing_rows`

---

<a id="i-gstr3b-isd-024"></a>

### I-GSTR3B-ISD-024 · Add the initial IGST charge

`defaulting` · trigger `called-by:set_missing_values` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

Defaults apply to the target or to the source itself when no target is supplied. If the source company lacks input IGST the routine exits before recomputation. Otherwise it recalculates even if that account already appears.

**Conditions**

- The mapper or item fetch requests missing values.

**Steps**

1. For a missing IGST row, look up a rate by account on a Purchase Taxes and Charges Template, falling back to zero.
2. Clear placeholder charges only if none has an account. Append an On Net Total charge typed `igst` and recalculate.

**Refused when**

- If GST Settings has no Input account row at all for the company, the account lookup raises an error naming the account type and company, so the items are not fetched or mapped.

**Edge cases**

- There is no explicit template ordering or company filter on the rate query.

**Evidence** [bill_of_entry.py L472–512](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L472-L512) `set_missing_values`; [__init__.py L796–815](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L796-L815) `<module>`

**Tests cited** `TestBillofEntry.test_get_items_keeps_existing_rows`

---

<a id="i-gstr3b-isd-025"></a>

### I-GSTR3B-ISD-025 · Authorize item retrieval

`permission` · trigger `api:india_compliance.gst_india.doctype.bill_of_entry.bill_of_entry.BillofEntry.get_items_from_purchase_invoice` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The item endpoint checks draft status first. An empty purchase selection then produces a notice and no change. With purchases selected it requires write access to Bill of Entry and read access to Purchase Invoice.

**Conditions**

- The caller requests purchase items for a bill.

**Refused when**

- A status other than 0 reports that fetching is limited to drafts.
- An empty selection stops retrieval with a notice that no purchase invoices were chosen.
- Missing bill write access denies the operation.
- Missing purchase read access denies the operation.

**Edge cases**

- Both permission checks are for the document type as a whole. The endpoint does not check access to each selected Purchase Invoice.

**Evidence** [bill_of_entry.py L405–416](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L405-L416) `BillofEntry.get_items_from_purchase_invoice`

**Tests cited** `TestBillofEntry.test_get_items_keeps_existing_rows`

---

<a id="i-gstr3b-isd-026"></a>

### I-GSTR3B-ISD-026 · Extend the draft without overwriting edits

`state` · trigger `api:india_compliance.gst_india.doctype.bill_of_entry.bill_of_entry.BillofEntry.get_items_from_purchase_invoice` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The server snapshots existing nonempty `pi_detail` keys. It clears all rows only when this snapshot is empty, then appends fetched rows whose keys were absent. It reapplies defaults even when nothing was appended.

**Conditions**

- The authorized draft has selected purchases.

**Steps**

1. Record the populated purchase detail keys before fetching anything.
2. Discard unidentified placeholders only when no linked lines exist.
3. Append lines missing from the initial set and apply defaults to the result.

**Edge cases**

- A placeholder can survive beside an existing linked row.

**Evidence** [bill_of_entry.py L417–427](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L417-L427) `BillofEntry.get_items_from_purchase_invoice`

**Tests cited** `TestBillofEntry.test_get_items_keeps_existing_rows`

---

<a id="i-gstr3b-isd-027"></a>

### I-GSTR3B-ISD-027 · Project pending purchase lines

`defaulting` · trigger `called-by:get_items_from_purchase_invoice` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The join returns code, name, parent purchase, pending quantity, unit, cost center, tax template, treatment and detail key. It copies the full taxable value into both taxable and assessable values and substitutes the parent project only for a null item project. It adds no submission or category condition here.

**Conditions**

- The parent is selected, `is_boe_applicable` equals 1 and `pending_boe_qty` is positive.

**Evidence** [bill_of_entry.py L766–792](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L766-L792) `get_pi_items`

**Tests cited** `TestBillofEntry.test_project_in_gl_entries`, `TestBillofEntry.test_boe_not_applicable_excludes_invoice_from_boe`, `TestBillofEntry.test_get_items_keeps_existing_rows`

---

<a id="i-gstr3b-isd-028"></a>

### I-GSTR3B-ISD-028 · Search outstanding import purchases

`permission` · trigger `api:india_compliance.gst_india.doctype.bill_of_entry.bill_of_entry.fetch_pending_boe_invoices` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The permission-aware list enforces submitted, applicable Overseas or SEZ invoices with positive pending quantity. It returns distinct name, company and company GSTIN using the requested offset and page length. Search text supplies a contains pattern only without a name filter. A truthy name filter whose second element is null becomes a nonempty-name test.

**Conditions**

- The caller supplies list filters and pagination.

**Evidence** [bill_of_entry.py L795–829](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L795-L829) `fetch_pending_boe_invoices`; [__init__.py L92–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L92-L92) `<module>`

**Tests cited** `TestBillofEntry.test_boe_not_applicable_excludes_invoice_from_boe`

---

<a id="i-gstr3b-isd-029"></a>

### I-GSTR3B-ISD-029 · Map a purchase into a customs draft

`integration` · trigger `api:india_compliance.gst_india.doctype.bill_of_entry.bill_of_entry.make_bill_of_entry` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The mapper omits the posting date and keeps only positive pending rows. It maps line name to `pi_detail` and taxable to assessable value, sets quantity to the pending amount, falls back to header project when missing and applies bill defaults. It returns the mapped document, optionally extending a supplied target.

**Conditions**

- The source is a submitted Overseas or SEZ Purchase Invoice and passes mapper permissions.

**Steps**

1. On a submitted purchase that needs a Bill of Entry and still has a line with positive pending quantity, the form offers a Create action for the customs draft.

**Refused when**

- The mapper rejects a source outside the submitted import categories or lacking required access.

**Edge cases**

- The mapping condition itself does not prorate assessable value for a partial quantity.
- The pending-quantity flag that shows the action is computed when the purchase form is loaded.

**Evidence** [bill_of_entry.py L515–520](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L515-L520) `make_bill_of_entry`; [bill_of_entry.py L526–552](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L526-L552) `make_bill_of_entry`; [bill_of_entry.py L521–524](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L521-L524) `make_bill_of_entry.update_item_qty`; [__init__.py L92–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L92-L92) `<module>`; [purchase_invoice.js L71–81](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/purchase_invoice.js#L71-L81) `<module>`; [purchase_invoice.py L42–46](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L42-L46) `<module>`

**Tests cited** `TestBillofEntry.test_create_bill_of_entry`, `TestBillofEntry.test_project_in_gl_entries`, `TestBillofEntry.test_create_bill_of_entry_for_sez_goods_only`, `TestBillofEntry.test_sez_pending_boe_qty`

---

<a id="i-gstr3b-isd-030"></a>

### I-GSTR3B-ISD-030 · Limit each quantity to the pending amount

`validation` · trigger `before_submit` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The bill reads pending quantities by purchase detail and compares each row independently. Equality is accepted and there is no lower bound here.

**Conditions**

- The bill is about to submit.

**Refused when**

- An excess identifies the item whose quantity exceeds its pending amount.

**Edge cases**

- Two rows of the same bill that reference one purchase line are each compared with the full pending quantity and are not added together, so their combined quantity can exceed it and leave the pending quantity negative after submission.

**Porting notes**

- Repeated lines can pass individually. No explicit lock protects the read against concurrent submissions.

**Evidence** [bill_of_entry.py L70–71](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L70-L71) `BillofEntry.before_submit`; [bill_of_entry.py L429–443](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L429-L443) `BillofEntry.validate_qty`

**Tests cited** `TestBillofEntry.test_pending_boe_qty`, `TestBillofEntry.test_sez_pending_boe_qty`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr3b-isd-031"></a>

### I-GSTR3B-ISD-031 · Restore or consume pending quantities

`state` · trigger `called-by:update_pending_boe_qty` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

A grouped query sums quantities on submitted bill items by purchase detail. A left join updates only the referenced purchase lines and treats a missing sum as zero. It does not clamp negative results.

**Conditions**

- Submission or cancellation affects the linked invoice lines.

**Steps**

1. Identify the affected purchase detail keys.
2. Aggregate submitted bill quantities for those keys and join the sums back to the purchase rows.
3. For each affected row subtract the sum or zero from the purchased quantity.

**Formula**

`pending_boe_qty` = invoice row quantity − sum of submitted bill row quantities.

**Evidence** [bill_of_entry.py L445–469](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L445-L469) `BillofEntry.update_pending_boe_qty`; [bill_of_entry.py L86–86](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L86-L86) `BillofEntry.on_submit`; [bill_of_entry.py L94–94](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L94-L94) `BillofEntry.on_cancel`

**Tests cited** `TestBillofEntry.test_pending_boe_qty`, `TestBillofEntry.test_sez_pending_boe_qty`

---

<a id="i-gstr3b-isd-032"></a>

### I-GSTR3B-ISD-032 · Enforce rupee accounts

`validation` · trigger `called-by:validate_account_currency` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

Only INR passes the bill’s currency override. An unspecified currency also fails.

**Conditions**

- The accounting controller requests account currency validation.

**Refused when**

- A different or absent currency identifies the account requiring INR.

**Evidence** [bill_of_entry.py L373–377](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L373-L377) `BillofEntry.validate_account_currency`

**Tests cited** `TestBillofEntry.test_validate_account_currency_error_message`

---

<a id="i-gstr3b-isd-033"></a>

### I-GSTR3B-ISD-033 · Identify stock and fixed assets

`report` · trigger `called-by:update_valuation_rate` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The bill deduplicates codes and performs separate cached Item lookups for `is_stock_item` and `is_fixed_asset` equal to 1. Each lookup returns matching names or an empty list without querying when there are no codes.

**Conditions**

- The bill supplies item codes.

**Evidence** [bill_of_entry.py L379–390](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L379-L390) `BillofEntry.get_stock_items`; [bill_of_entry.py L392–403](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L392-L403) `BillofEntry.get_asset_items`

---

<a id="i-gstr3b-isd-034"></a>

### I-GSTR3B-ISD-034 · Value ineligible imported assets and stock

`calculation` · trigger `validate` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The bill marks asset codes and copies purchase line expense accounts by detail. Place of supply does not independently restrict this bill. It groups absolute nonzero item GST components by the last account per type. For perpetual stock or fixed assets it sets the valuation rate to the whole ineligible amount, negated on a return, without quantity division.

**Conditions**

- Regional valuation runs for registered Indian companies unless `is_opening` is Yes. Tax accounts must be typed and the item marked ineligible.

**Settings**

- Company `enable_perpetual_inventory` determines whether stock qualifies.

**Edge cases**

- A zero amount leaves valuation unchanged.
- The Bill of Entry item has no stored `valuation_rate` field among its fields, so this value lives only on the in-memory row and is recomputed when the landed cost voucher is prepared.

**Formula**

Ineligible amount = sum of absolute CGST, SGST, IGST and both cess amounts.

**Evidence** [bill_of_entry.py L79–79](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L79-L79) `BillofEntry.validate`; [ineligible_itc.py L490–502](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L490-L502) `<module>`; [ineligible_itc.py L424–450](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L424-L450) `<module>`; [ineligible_itc.py L42–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L42-L64) `<module>`; [ineligible_itc.py L87–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L87-L111) `<module>`; [ineligible_itc.py L298–326](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L298-L326) `<module>`; [ineligible_itc.py L486–487](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L486-L487) `<module>`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`; [ineligible_itc.py L21–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L21-L30) `<module>`; [transaction.py L195–202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L195-L202) `<module>`; [bill_of_entry_item.json L9–42](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry_item/bill_of_entry_item.json#L9-L42) `<module>`

---

<a id="i-gstr3b-isd-035"></a>

### I-GSTR3B-ISD-035 · Post the customs voucher

`posting` · trigger `on_submit` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The bill builds its general ledger rows, applies regional adjustments, posts the batch and then refreshes pending quantities. Cancellation reverses the voucher before refreshing quantities.

**Conditions**

- The bill is submitted.

**Steps**

1. Build and adjust the rows.
2. Post through the general ledger service and refresh pending quantities.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Customs expense and charge accounts | Customs payable | Duty plus taxes in the voucher | Cancellation reverses the voucher before restoring pending quantities. |

**Evidence** [bill_of_entry.py L82–86](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L82-L86) `BillofEntry.on_submit`; [bill_of_entry.py L91–94](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L91-L94) `BillofEntry.on_cancel`

**Tests cited** `TestBillofEntry.test_create_bill_of_entry`, `TestBillofEntry.test_pending_boe_qty`

---

<a id="i-gstr3b-isd-036"></a>

### I-GSTR3B-ISD-036 · Debit customs duty by item

`posting` · trigger `on_submit` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The bill debits the customs expense account for the row’s duty with zero credit. It passes the item, project and item cost center through the ledger builder and uses a placeholder remark.

**Conditions**

- Each item contributes one proposed ledger row.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Customs expense | Offset in the payable row | Item customs duty | Cancellation reverses the voucher entries. |

**Evidence** [bill_of_entry.py L320–337](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L320-L337) `BillofEntry.get_gl_entries`; [bill_of_entry.py L91–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L91-L93) `BillofEntry.on_cancel`

**Tests cited** `TestBillofEntry.test_create_bill_of_entry`, `TestBillofEntry.test_project_in_gl_entries`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr3b-isd-037"></a>

### I-GSTR3B-ISD-037 · Debit charge accounts

`posting` · trigger `on_submit` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The bill debits the charge account for the signed tax amount with zero credit. It uses the header cost center, substituting the cached company cost center only when both header center and GST type are missing.

**Conditions**

- Each tax or other charge contributes a proposed row.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Charge account | Offset in the payable row | Signed charge amount | Cancellation reverses the voucher entries. |

**Evidence** [bill_of_entry.py L339–356](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L339-L356) `BillofEntry.get_gl_entries`; [bill_of_entry.py L91–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L91-L93) `BillofEntry.on_cancel`

**Tests cited** `TestBillofEntry.test_create_bill_of_entry`, `TestBillofEntry.test_non_gst_charge_in_boe`

---

<a id="i-gstr3b-isd-038"></a>

### I-GSTR3B-ISD-038 · Credit the customs liability

`posting` · trigger `on_submit` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The final row credits the customs payable account for the entire amount payable and carries the bill cost center. The debit is zero.

**Conditions**

- The item and tax rows have been built.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Offset in item and tax rows | Customs payable | Total payable | Cancellation reverses the voucher entries. |

**Evidence** [bill_of_entry.py L358–370](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L358-L370) `BillofEntry.get_gl_entries`; [bill_of_entry.py L91–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L91-L93) `BillofEntry.on_cancel`

**Tests cited** `TestBillofEntry.test_create_bill_of_entry`

---

<a id="i-gstr3b-isd-039"></a>

### I-GSTR3B-ISD-039 · Reclassify ineligible input tax

`posting` · trigger `on_submit` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

On submission, for each item with a nonzero ineligible tax amount the bill debits the company's default GST expense account with that amount and credits each input tax account with its component. For an item that is neither a fixed asset nor flagged as a stock item, it first also credits GST expense and debits the item's expense account, taken from the purchase line, when one is found. The stock flag is set only under perpetual inventory, so with perpetual inventory off a stock item follows this expense path too. Rows use the bill cost center or else the company cost center, and the item's cost center is preferred on the expense debit. Company and account currency take the same amounts and the transaction currency amount divides by the conversion rate, or by 1 when the bill has none.

**Conditions**

- The registered Indian company bill is not opening and has nonzero ineligible tax.

**Settings**

- Company `default_gst_expense_account` supplies the clearing expense account.

**Refused when**

- Without that account the posting stops and requests company configuration.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | GST expense, then applicable item expense | Input tax accounts, with GST expense credited for the transfer | Ineligible item components at account value | Cancellation reverses the voucher entries. |

**Evidence** [bill_of_entry.py L84–84](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L84-L84) `BillofEntry.on_submit`; [bill_of_entry.py L91–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L91-L93) `BillofEntry.on_cancel`; [ineligible_itc.py L505–512](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L505-L512) `<module>`; [ineligible_itc.py L66–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L66-L85) `<module>`; [ineligible_itc.py L452–456](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L452-L456) `<module>`; [ineligible_itc.py L21–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L21-L30) `<module>`; [ineligible_itc.py L126–152](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L126-L152) `<module>`; [ineligible_itc.py L163–203](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L163-L203) `<module>`; [ineligible_itc.py L281–296](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L281-L296) `<module>`; [ineligible_itc.py L332–333](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L332-L333) `<module>`; [ineligible_itc.py L110–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L110-L111) `<module>`; [ineligible_itc.py L24–27](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L24-L27) `<module>`

---

<a id="i-gstr3b-isd-040"></a>

### I-GSTR3B-ISD-040 · Reverse and detach customs matches

`state` · trigger `on_cancel` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The bill exempts GL Entry links, reverses by voucher type and number and recomputes pending quantities. It clears match status and both link fields on GST Inward Supply records linked to this bill, setting action to No Action.

**Conditions**

- The cancellation hook runs.

**Steps**

1. Allow general ledger links during cancellation and reverse the voucher.
2. Refresh pending quantities before resetting linked inward supply records.

**Porting notes**

- Only GL Entry is exempted. Other framework links can still block cancellation.

**Evidence** [bill_of_entry.py L91–105](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L91-L105) `BillofEntry.on_cancel`

**Tests cited** `TestBillofEntry.test_pending_boe_qty`, `TestBillofEntry.test_cancel_and_amend_paid_bill_of_entry`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr3b-isd-041"></a>

### I-GSTR3B-ISD-041 · Remove ledger history on deletion

`state` · trigger `on_trash` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

Deleting the bill directly deletes GL Entry records with matching voucher type and number only when the switch is enabled. Otherwise this hook leaves them intact.

**Conditions**

- Accounts Settings enables `delete_linked_ledger_entries`.

**Settings**

- Accounts Settings `delete_linked_ledger_entries` controls physical deletion.

**Evidence** [bill_of_entry.py L108–112](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L108-L112) `BillofEntry.on_trash`

---

<a id="i-gstr3b-isd-042"></a>

### I-GSTR3B-ISD-042 · Prepare the payment journal

`integration` · trigger `api:india_compliance.gst_india.doctype.bill_of_entry.bill_of_entry.make_journal_entry_for_payment` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The returned Bank Entry dates both posting and cheque today and identifies the bill in its remark. It appends an account-currency debit to customs payable referencing the bill and credits the company bank default or failing that cash default for the same outstanding amount. Both rows use company cost center. This endpoint prepares the document without posting it.

**Conditions**

- The mapper requires submitted status and access to the bill.

**Settings**

- Company `default_bank_account` takes priority over `default_cash_account`.

**Refused when**

- A non-submitted bill or denied mapping access prevents creation.

**Edge cases**

- The server does not require a positive balance here.
- Neither journal row's amount is re-checked, so a fully paid bill produces rows of zero. When the company has neither a default bank nor a default cash account the credit row is added without an account.

**Evidence** [bill_of_entry.py L555–560](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L555-L560) `make_journal_entry_for_payment`; [bill_of_entry.py L588–603](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L588-L603) `make_journal_entry_for_payment`; [bill_of_entry.py L561–586](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L561-L586) `make_journal_entry_for_payment.set_missing_values`

**Tests cited** `TestBillofEntry.test_create_bill_of_entry`, `TestBillofEntry.test_pay_bill_of_entry_in_parts`, `TestBillofEntry.test_rounding_leaves_nothing_to_pay`, `TestBillofEntry.test_nothing_payable`, `TestBillofEntry.test_cancel_and_amend_paid_bill_of_entry`

---

<a id="i-gstr3b-isd-043"></a>

### I-GSTR3B-ISD-043 · Group selected stock references

`report` · trigger `called-by:get_items_for_landed_cost_voucher` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The bill retrieves stock-update flags by distinct purchase name and complete invoice rows by distinct detail key. It groups rows by actual parent, attaching that parent’s flag and retaining retrieval order within each group.

**Conditions**

- The mapper needs stock references for the bill items.

**Evidence** [bill_of_entry.py L735–763](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L735-L763) `get_purchase_invoice_details`

---

<a id="i-gstr3b-isd-044"></a>

### I-GSTR3B-ISD-044 · Choose the stock movement for duty

`defaulting` · trigger `called-by:make_landed_cost_voucher` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

For stock-updating invoices the helper uses the selected purchase rows. Otherwise, when the first row references a receipt, it fetches submitted receipt rows by linked detail. Each selected row gets its bill detail and full duty through the invoice detail key. The result is keyed by stock row name.

**Conditions**

- The purchase updates stock itself or its first selected item references a receipt.

**Edge cases**

- Repeated keys overwrite earlier mappings. Mixing receipt workflows within one purchase can misclassify later rows.

**Evidence** [bill_of_entry.py L684–712](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L684-L712) `get_items_for_landed_cost_voucher`; [bill_of_entry.py L732–732](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L732-L732) `get_items_for_landed_cost_voucher`

**Tests cited** `TestBillofEntry.test_create_bill_of_entry`

---

<a id="i-gstr3b-isd-045"></a>

### I-GSTR3B-ISD-045 · Apportion duty to subsequent receipts

`calculation` · trigger `called-by:make_landed_cost_voucher` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence medium

When a purchase did not update stock and its first billed line has no purchase receipt, the helper fetches every submitted Purchase Receipt row that references that invoice. Each receipt row gets the duty of the invoice line it points to, multiplied by the receipt quantity and divided by the invoice line quantity, without rounding, and it is linked to the matching bill row.

**Conditions**

- The invoice does not update stock and the first selected line lacks a purchase receipt.

**Edge cases**

- The fetch is by invoice, not by billed line. A receipt row for an invoice line that is not on the bill has no duty and no quantity in the lookups, so the multiplication fails and the landed cost voucher cannot be created.
- A zero invoice quantity has no protective fallback.

**Formula**

Receipt duty = line duty × receipt quantity ÷ invoice line quantity.

**Evidence** [bill_of_entry.py L684–687](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L684-L687) `get_items_for_landed_cost_voucher`; [bill_of_entry.py L691–692](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L691-L692) `get_items_for_landed_cost_voucher`; [bill_of_entry.py L700–700](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L700-L700) `get_items_for_landed_cost_voucher`; [bill_of_entry.py L714–732](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L714-L732) `get_items_for_landed_cost_voucher`

---

<a id="i-gstr3b-isd-046"></a>

### I-GSTR3B-ISD-046 · Prepare manual landed cost

`integration` · trigger `api:india_compliance.gst_india.doctype.bill_of_entry.bill_of_entry.make_landed_cost_voucher` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The mapper returns a Landed Cost Voucher without a local source status predicate. It dates it today, selects manual distribution, appends one reference per distinct movement parent and loads the corresponding items.

**Conditions**

- The caller maps a bill with access through the document mapper.

**Refused when**

- With no stock movement items the user is told there is nothing to allocate.

**Evidence** [bill_of_entry.py L606–611](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L606-L611) `make_landed_cost_voucher`; [bill_of_entry.py L656–668](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L656-L668) `make_landed_cost_voucher`; [bill_of_entry.py L612–632](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L612-L632) `make_landed_cost_voucher.set_missing_values`

**Tests cited** `TestBillofEntry.test_create_bill_of_entry`

---

<a id="i-gstr3b-isd-047"></a>

### I-GSTR3B-ISD-047 · Carry duty into landed cost

`calculation` · trigger `called-by:make_landed_cost_voucher` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The voucher first loads every stock-item and fixed-asset line of each referenced document, not only the billed ones, and the user must be allowed to select that document. Each loaded line then takes its duty and bill row from the duty map by its receipt line key, and one charge on the customs expense account takes the summed duty. When that sum is not exactly equal to the bill's `total_customs_duty`, a warning asks for a manual check and processing continues with the GST expense adjustment.

**Conditions**

- The target has loaded movement rows.

**Refused when**

- A user without select permission on a referenced document is refused.

**Edge cases**

- A loaded line that is absent from the duty map, such as a stock line of the same receipt or stock-updating invoice that the bill does not include, has no fallback and the preparation fails.
- Billed lines of items that are neither stock nor fixed assets are not loaded, so their duty is left out and the warning appears.
- The equality test uses no rounding tolerance, so apportioned fractions can trigger the warning.

**Formula**

Customs charge = sum of assigned applicable charges.

**Evidence** [bill_of_entry.py L634–654](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L634-L654) `make_landed_cost_voucher.set_missing_values`; [landed_cost_voucher.py L61–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L61-L83) `<module>`; [landed_cost_voucher.py L608–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L608-L641) `<module>`

**Tests cited** `TestBillofEntry.test_create_bill_of_entry`, `TestBillofEntry.test_non_gst_charge_in_boe`

---

<a id="i-gstr3b-isd-048"></a>

### I-GSTR3B-ISD-048 · Add capitalized GST to landed cost

`calculation` · trigger `called-by:make_landed_cost_voucher` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The helper reruns bill valuation and adds the full matching valuation rate to each row’s applicable charges. It appends a further customs-labelled charge against company GST expense only when the accumulated addition is nonzero.

**Conditions**

- A landed cost row references a bill item with a nonzero valuation rate.

**Edge cases**

- Split receipts can repeat the full rate for one bill item.
- This path calls the Bill of Entry valuation directly, so the exclusions for opening entries and for companies outside India or unregistered that apply during validation and posting are not tested here.

**Formula**

Added charge = sum of linked nonzero valuation rates across target rows.

**Evidence** [bill_of_entry.py L654–654](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L654-L654) `make_landed_cost_voucher.set_missing_values`; [ineligible_itc.py L458–484](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L458-L484) `<module>`; [ineligible_itc.py L515–516](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L515-L516) `<module>`; [ineligible_itc.py L497–499](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L497-L499) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr3b-isd-049"></a>

### I-GSTR3B-ISD-049 · Initialize customs editing

`defaulting` · trigger `client` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

Setup installs claim-period search and HSN autocomplete. Load disables manual item additions and creates the bill controller. Posting date changes refresh the claim period. Refresh uses `bill_of_entry_no` for reconciliation before returning early for drafts.

**Conditions**

- The browser sets up or reloads the form.

**Evidence** [bill_of_entry.js L4–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.js#L4-L22) `<module>`

---

<a id="i-gstr3b-isd-050"></a>

### I-GSTR3B-ISD-050 · Offer payment and valuation actions

`integration` · trigger `client` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

Payment mapping appears only on submitted bills with positive loaded outstanding balance. Landed cost mapping appears for a submitted bill with positive duty or any nondraft with an ineligible item, including a cancelled bill.

**Conditions**

- The bill is not a draft.

**Evidence** [bill_of_entry.js L22–50](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.js#L22-L50) `<module>`

---

<a id="i-gstr3b-isd-051"></a>

### I-GSTR3B-ISD-051 · Inspect the customs ledger

`report` · trigger `client` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The ledger shortcut filters by voucher number, company and the single posting day with consolidated voucher grouping. Only status 2 requests cancelled entries.

**Conditions**

- The form has left draft status.

**Evidence** [bill_of_entry.js L52–66](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.js#L52-L66) `<module>`; [bill_of_entry.js L22–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.js#L22-L22) `<module>`

---

<a id="i-gstr3b-isd-052"></a>

### I-GSTR3B-ISD-052 · Initialize import company fields

`defaulting` · trigger `client` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

Clearing company clears just its GSTIN in this handler. Otherwise the form chooses the first returned GSTIN option and fills both customs accounts from the company defaults.

**Conditions**

- The company changes.

**Edge cases**

- The two account fields are overwritten with the company's current defaults even when the user had already chosen accounts, and a company without a default leaves that field empty.

**Evidence** [bill_of_entry.js L69–84](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.js#L69-L84) `<module>`

---

<a id="i-gstr3b-isd-053"></a>

### I-GSTR3B-ISD-053 · Select purchase sources

`validation` · trigger `client` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

The browser locks company and GSTIN in a multi-selection dialog using the pending purchase search. With selections it calls the item endpoint, hides the dialog and marks the form dirty on success.

**Conditions**

- The user requests purchase lines.

**Refused when**

- Without company or GSTIN the browser requests both before opening.
- An empty selection prompts the user to select a purchase and leaves the dialog open.

**Evidence** [bill_of_entry.js L86–119](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.js#L86-L119) `<module>`

---

<a id="i-gstr3b-isd-054"></a>

### I-GSTR3B-ISD-054 · Propagate customs edits

`calculation` · trigger `client` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

Editing either base field updates taxable value and its document sum. Duty edits additionally total duties. A taxable total change updates taxes and changes to duty or tax totals update payable. Removal directly refreshes only the taxable sum.

**Conditions**

- The user edits assessable value, duty or header totals, or removes an item.

**Edge cases**

- Removing a row refreshes only `total_taxable_value`. The handler does not recompute `total_customs_duty`, so the header keeps the removed row's duty until another duty edit or a server-side recalculation.
- None of these client sums applies a rounding step of its own.

**Formula**

Row taxable value = assessable value + duty. Payable = sum of duties + total taxes.

**Evidence** [bill_of_entry.js L121–143](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.js#L121-L143) `<module>`; [bill_of_entry.js L152–154](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.js#L152-L154) `<module>`; [bill_of_entry.js L214–243](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.js#L214-L243) `<module>`

---

<a id="i-gstr3b-isd-055"></a>

### I-GSTR3B-ISD-055 · Switch charge basis and reset rates

`defaulting` · trigger `client` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

A chosen template fetches row rates and clearing it refreshes rates, then tax amounts update. For an account change with available account options, GST accounts switch only from Actual to On Net Total and other accounts switch only from non-Actual to Actual. A switch zeroes rate and tax, empties item rates, reloads them for GST and recalculates. Missing account or options leaves the row alone.

**Conditions**

- The item template changes or the tax account changes on a Bill of Entry.

**Steps**

1. Check whether the selected account and account options are available.
2. If the current basis is incompatible, switch it and clear charge values and item rates.
3. For GST accounts fetch replacement rates before recalculating.

**Evidence** [bill_of_entry.js L144–150](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.js#L144-L150) `<module>`; [bill_of_entry.js L157–162](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.js#L157-L162) `<module>`; [bill_of_entry.js L196–212](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.js#L196-L212) `<module>`

---

<a id="i-gstr3b-isd-056"></a>

### I-GSTR3B-ISD-056 · Filter customs account choices

`permission` · trigger `client` · applies to Bill of Entry, Bill of Entry Item · India-specific · confidence high

All three pickers select company leaves. Customs payable requires a Liability whose account type differs from Payable, expense requires Expense and the cost center has no further condition.

**Conditions**

- The browser constructs the bill controller.

**Evidence** [bill_of_entry.js L164–194](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.js#L164-L194) `<module>`

---

<a id="i-gstr3b-isd-057"></a>

### I-GSTR3B-ISD-057 · Set the input credit month

`defaulting` · trigger `validate` · applies to Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

An out-of-scope document clears `itc_claim_period` and exits. Otherwise a missing claim month defaults to the two-digit posting month followed by four-digit year, even if filed. Existing values including Deferred go to validation unchanged.

**Conditions**

- The bill or recipient reaches claim validation without match or action arguments.

**Evidence** [bill_of_entry.py L80–80](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L80-L80) `BillofEntry.validate`; [isd_recipient_invoice.py L46–46](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L46-L46) `ISDRecipientInvoice.validate`; [itc_claim.py L32–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L32-L48) `<module>`; [itc_claim.py L256–262](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L256-L262) `<module>`; [itc_claim.py L282–288](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L282-L288) `<module>`; [itc_claim.py L155–156](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L155-L156) `<module>`

**Tests cited** `TestBillofEntry.test_itc_claim_period_auto_set`, `IntegrationTestISDRecipientInvoice.test_itc_claim_period_auto_set_on_submit`, `IntegrationTestISDRecipientInvoice.test_itc_claim_period_deferred_is_retained`, `TestITCClaim.test_calc_default_is_posting_period_even_if_filed`

---

<a id="i-gstr3b-isd-058"></a>

### I-GSTR3B-ISD-058 · Validate the claim and warn on filing

`validation` · trigger `validate` · applies to Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

A claim period is required unless `ignore_mandatory` is set. Each nonempty claim must be Deferred or a valid two-digit month followed by four digits. A GST Return Log marked Filed for this GSTIN, period and GSTR3B gives an orange warning with a field shortcut. Deferred and blank periods never count as filed.

**Conditions**

- The document reaches claim validation.

**Refused when**

- A blank claim period raises a required-field error unless `ignore_mandatory` is set.
- Malformed nonempty periods prompt the user for month followed by year.

**Evidence** [bill_of_entry.py L80–80](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L80-L80) `BillofEntry.validate`; [isd_recipient_invoice.py L46–46](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L46-L46) `ISDRecipientInvoice.validate`; [itc_claim.py L34–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L34-L34) `<module>`; [itc_claim.py L200–205](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L200-L205) `<module>`; [itc_claim.py L291–308](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L291-L308) `<module>`; [itc_claim.py L232–238](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L232-L238) `<module>`; [transaction.py L205–226](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L205-L226) `<module>`

**Tests cited** `IntegrationTestISDRecipientInvoice.test_itc_claim_period_invalid_format`, `IntegrationTestISDRecipientInvoice.test_itc_claim_period_deferred_is_retained`, `IntegrationTestISDRecipientInvoice.test_itc_claim_period_change_to_filed_period_warns`, `TestITCClaim.test_validate_period_format`, `TestITCClaim.test_is_gstr3b_filed_deferred`, `TestITCClaim.test_is_gstr3b_filed_none_or_empty`

---

<a id="i-gstr3b-isd-059"></a>

### I-GSTR3B-ISD-059 · Recheck changed claims on submitted documents

`validation` · trigger `before_update_after_submit` · applies to Bill of Entry, ISD Recipient Invoice · India-specific · confidence high

A submitted edit runs claim validation directly, without recomputing an empty claim. If no previous document is available or the period stayed the same the hook does nothing.

**Conditions**

- A pre-save copy exists and the claim period differs.

**Evidence** [bill_of_entry.py L88–89](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L88-L89) `BillofEntry.before_update_after_submit`; [isd_recipient_invoice.py L50–51](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L50-L51) `ISDRecipientInvoice.before_update_after_submit`; [itc_claim.py L311–319](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L311-L319) `<module>`

**Tests cited** `IntegrationTestISDRecipientInvoice.test_itc_claim_period_change_unfiled_to_unfiled`, `IntegrationTestISDRecipientInvoice.test_itc_claim_period_change_to_filed_period_warns`

---

<a id="i-gstr3b-isd-060"></a>

### I-GSTR3B-ISD-060 · Establish ISD precision and virtual value

`calculation` · trigger `validate` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

Both invoices use tax row `tax_amount` precision and source `distributed_igst` precision for their respective calculations. The virtual grand total adds numeric tax and expense without another rounding step. Only ISD Distribution Invoice takes the distributor role.

**Conditions**

- An ISD invoice initializes its precision or exposes its virtual total.

**Formula**

`grand_total` = `total_tax` + `total_expense`.

**Evidence** [isd_controller.py L42–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L42-L44) `ISDController.grand_total`; [isd_controller.py L46–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L46-L47) `ISDController.is_distribution_side`; [isd_controller.py L62–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L62-L64) `ISDController.setup_precision`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_grand_total_is_served_by_the_controller`

---

<a id="i-gstr3b-isd-061"></a>

### I-GSTR3B-ISD-061 · Choose the counterparty account

`defaulting` · trigger `validate` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

A company-only invoice clears populated party type and party and leaves the internal party account empty. Against a party, the supplied provisional account takes precedence over the account resolved by party type, party and company.

**Conditions**

- The controller initializes party fields.

**Refused when**

- The party account lookup refuses a user who may not read the account it resolves.

**Edge cases**

- The party account is looked up only when `isd_provisional_account` is empty, so an account left over from an earlier party is kept and validated instead of the new party's account.
- With a party type of Customer or Supplier but no party, the lookup returns the company's default receivable or payable account.

**Evidence** [isd_controller.py L66–77](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L66-L77) `ISDController.setup_party_fields`; [party.py L511–513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L511-L513) `get_party_account`; [party.py L534–539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L534-L539) `find_party_account`; [party.py L570–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L570-L576) `check_account_permission`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_party_account_validations`, `IntegrationTestISDDistributionInvoice.test_against_party_gl_entries`

---

<a id="i-gstr3b-isd-062"></a>

### I-GSTR3B-ISD-062 · Check the company address

`validation` · trigger `validate` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

Validation starts with owner links, followed by distributor category, GSTIN checks, supply locations and formatted addresses. The company address must be enabled and dynamically linked to this Company.

**Conditions**

- A company address is supplied.

**Refused when**

- A disabled or wrongly linked company address reports the address and required company.

**Evidence** [isd_controller.py L80–89](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L80-L89) `ISDController.is_linked`; [isd_controller.py L91–96](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L91-L96) `ISDController.validate_addresses`; [isd_controller.py L98–113](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L98-L113) `ISDController.validate_address_links`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_address_validations`, `IntegrationTestISDRecipientInvoice.test_address_validations`

---

<a id="i-gstr3b-isd-063"></a>

### I-GSTR3B-ISD-063 · Check the other address

`validation` · trigger `validate` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

The second address must be enabled and dynamically linked to the chosen party type and name in party mode, or to the same Company otherwise.

**Conditions**

- The party address is populated.

**Refused when**

- An invalid link or disabled address identifies the address and expected owner.

**Evidence** [isd_controller.py L80–89](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L80-L89) `ISDController.is_linked`; [isd_controller.py L98–101](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L98-L101) `ISDController.validate_address_links`; [isd_controller.py L115–128](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L115-L128) `ISDController.validate_address_links`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_address_validations`, `IntegrationTestISDRecipientInvoice.test_address_validations`

---

<a id="i-gstr3b-isd-064"></a>

### I-GSTR3B-ISD-064 · Require a distributor registration

`validation` · trigger `validate` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

On a distribution the company is the distributor. On a receipt the party is the distributor. Its cached GST category must be Input Service Distributor.

**Conditions**

- The distributing address is present.

**Refused when**

- Any other distributing category identifies the address lacking distributor registration.

**Evidence** [isd_controller.py L130–136](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L130-L136) `ISDController.get_distribution_and_recipient_address`; [isd_controller.py L138–150](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L138-L150) `ISDController.validate_isd_party`; [__init__.py L93–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L93-L93) `<module>`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_address_validations`, `IntegrationTestISDRecipientInvoice.test_address_validations`

---

<a id="i-gstr3b-isd-065"></a>

### I-GSTR3B-ISD-065 · Exclude distributor recipients

`validation` · trigger `validate` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

The party on a distribution and the company on a receipt are the receiving side. Their address category must differ from Input Service Distributor.

**Conditions**

- The receiving address is present.

**Refused when**

- A receiving distributor registration produces an error linking to the incompatible address.

**Evidence** [isd_controller.py L130–136](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L130-L136) `ISDController.get_distribution_and_recipient_address`; [isd_controller.py L138–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L138-L140) `ISDController.validate_isd_party`; [isd_controller.py L152–160](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L152-L160) `ISDController.validate_isd_party`; [__init__.py L93–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L93-L93) `<module>`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_address_validations`, `IntegrationTestISDRecipientInvoice.test_address_validations`

---

<a id="i-gstr3b-isd-066"></a>

### I-GSTR3B-ISD-066 · Check available GSTIN statuses

`validation` · trigger `validate` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

The controller passes each populated GSTIN and the invoice to status validation independently. It skips pair comparisons when either registration is absent.

**Conditions**

- At least one GSTIN is present.

**Settings**

- GST Settings `validate_gstin_status` enables the external status check.

**Evidence** [isd_controller.py L162–169](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L162-L169) `ISDController.validate_gstins`; [transaction.py L1690–1695](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1690-L1695) `<module>`

---

<a id="i-gstr3b-isd-067"></a>

### I-GSTR3B-ISD-067 · Prevent distribution to self

`validation` · trigger `validate` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

Identical GSTINs are forbidden in either direction. A missing registration skips this pairwise test.

**Conditions**

- Both company and party GSTINs are present.

**Refused when**

- Equal GSTINs produce an error identifying the prohibited same-registration transfer.

**Evidence** [isd_controller.py L168–176](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L168-L176) `ISDController.validate_gstins`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_gstin_validations`

---

<a id="i-gstr3b-isd-068"></a>

### I-GSTR3B-ISD-068 · Match the PAN

`validation` · trigger `validate` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

The controller compares the slices starting at zero-based offset 2 and ending before offset 12. All characters in those slices must match.

**Conditions**

- Both GSTINs are populated.

**Refused when**

- Different PAN portions produce a message identifying both registrations.

**Evidence** [isd_controller.py L168–169](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L168-L169) `ISDController.validate_gstins`; [isd_controller.py L178–183](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L178-L183) `ISDController.validate_gstins`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_gstin_validations`

---

<a id="i-gstr3b-isd-069"></a>

### I-GSTR3B-ISD-069 · Refresh locations and formatted addresses

`defaulting` · trigger `validate` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

The server overwrites both supply locations from their respective addresses and regenerates both displays. A location joins GST state number and state with a hyphen. A missing address or missing state yields null.

**Conditions**

- The address checks have passed.

**Edge cases**

- The hyphenated value is built whenever the state name is present, even if the state number is missing, in which case the number part is the text form of an empty value.

**Evidence** [isd_controller.py L185–187](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L185-L187) `ISDController.set_pos_from_address`; [isd_controller.py L189–191](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L189-L191) `ISDController.set_address_display`; [isd.py L237–243](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L237-L243) `get_place_of_supply_for_address`

---

<a id="i-gstr3b-isd-070"></a>

### I-GSTR3B-ISD-070 · Require a positive denominator

`validation` · trigger `validate` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

Numeric total turnover must be strictly positive before any ratio can be established.

**Conditions**

- The distributor checks turnover.

**Refused when**

- Zero or negative total turnover prompts the user for a positive total.

**Evidence** [isd_controller.py L195–201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L195-L201) `ISDController.validate_turnover_and_ratio`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_turnover_and_ratio_validations`

---

<a id="i-gstr3b-isd-071"></a>

### I-GSTR3B-ISD-071 · Bound the receiving branch share

`validation` · trigger `validate` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

Branch turnover must be positive and no greater than total turnover. The entire turnover can belong to one branch.

**Conditions**

- The distributor checks numeric branch and total turnover.

**Refused when**

- A zero or negative branch value prompts for positive turnover.
- A value above total turnover reports the branch excess.

**Evidence** [isd_controller.py L195–197](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L195-L197) `ISDController.validate_turnover_and_ratio`; [isd_controller.py L202–206](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L202-L206) `ISDController.validate_turnover_and_ratio`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_turnover_and_ratio_validations`

---

<a id="i-gstr3b-isd-072"></a>

### I-GSTR3B-ISD-072 · Separate the displayed ratio from the signed fraction

`calculation` · trigger `validate` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

The displayed percentage uses field precision and stays unsigned. Allocation uses the unrounded fraction with negative sign for a credit note. A zero denominator returns zero from the fraction helper.

**Conditions**

- The distributor calculates shares.

**Formula**

Display = rounded(100 × branch turnover ÷ total turnover). Allocation = sign × branch turnover ÷ total turnover.

**Evidence** [isd_controller.py L208–211](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L208-L211) `ISDController.validate_turnover_and_ratio`; [isd.py L95–104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L95-L104) `get_distribution_ratio`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_turnover_and_ratio_validations`, `IntegrationTestISDDistributionInvoice.test_return_purchase_invoice_is_distributed_as_a_credit_note`

---

<a id="i-gstr3b-isd-073"></a>

### I-GSTR3B-ISD-073 · Supply the cost center and sequence account checks

`defaulting` · trigger `validate` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

A missing cost center takes the cached company cost center. The controller checks the party account only in party mode and then invokes expense head validation in either mode.

**Conditions**

- The shared invoice controller validates accounts.

**Evidence** [isd_controller.py L214–222](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L214-L222) `ISDController.validate_accounts`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_cost_center_defaults_on_the_document`

---

<a id="i-gstr3b-isd-074"></a>

### I-GSTR3B-ISD-074 · Require company leaf accounts

`validation` · trigger `validate` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

The named account must be populated, belong to this company and be an individual ledger. Checks stop at the first failing condition for that account.

**Conditions**

- The controller validates a party, expense or provisional account.

**Refused when**

- A blank account reports the required role.
- A company mismatch identifies the account and expected company.
- A group account is rejected as unsuitable for that role.

**Evidence** [isd_controller.py L263–278](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L263-L278) `ISDController._validate_account`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_party_account_validations`, `IntegrationTestISDDistributionInvoice.test_expense_head_validations`

---

<a id="i-gstr3b-isd-075"></a>

### I-GSTR3B-ISD-075 · Require a balance sheet party account

`validation` · trigger `validate` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

The party account’s cached report type must be Balance Sheet. Company-only transactions bypass this restriction.

**Conditions**

- Party mode is enabled and the resolved account passed basic checks.

**Refused when**

- An account in another report is identified as requiring balance sheet classification.

**Evidence** [isd_controller.py L219–220](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L219-L220) `ISDController.validate_accounts`; [isd_controller.py L224–236](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L224-L236) `ISDController.validate_party_account`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_party_account_validations`

---

<a id="i-gstr3b-isd-076"></a>

### I-GSTR3B-ISD-076 · Match party and account types

`validation` · trigger `validate` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

A Customer requires a Receivable account and a Supplier requires a Payable account. Other party types have no expected type in this mapping.

**Conditions**

- The invoice uses party mode.

**Refused when**

- A mismatch reports the account and the type required by the party.

**Evidence** [isd_controller.py L219–220](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L219-L220) `ISDController.validate_accounts`; [isd_controller.py L227–230](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L227-L230) `ISDController.validate_party_account`; [isd_controller.py L238–243](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L238-L243) `ISDController.validate_party_account`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_party_account_validations`

---

<a id="i-gstr3b-isd-077"></a>

### I-GSTR3B-ISD-077 · Collect invalid expense heads

`validation` · trigger `validate` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

Every source row must have a valid company leaf expense account. Validation collects account errors before stopping. When disabled this check is skipped.

**Conditions**

- GST Settings enables `distribute_expense_with_isd_credit`.

**Settings**

- GST Settings `distribute_expense_with_isd_credit` gates expense validation.

**Refused when**

- Any invalid expense heads stop the document with row indices and accounts.

**Evidence** [isd_controller.py L245–261](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L245-L261) `ISDController.validate_expense_heads`; [isd.py L107–108](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L107-L108) `distribute_expense_with_isd_credit`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_expense_head_validations`, `IntegrationTestISDRecipientInvoice.test_expense_not_distributed_gl_entries`

---

<a id="i-gstr3b-isd-078"></a>

### I-GSTR3B-ISD-078 · Determine tax ledger amounts by component

`calculation` · trigger `validate` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

Start each of IGST, CGST, SGST and the two cess heads at zero. The distributor sums each absolute source total times signed share, rounding per row at source precision. The recipient instead sums the received distributed components after per-row rounding at that precision.

**Conditions**

- Source rows are available for aggregation.

**Edge cases**

- On the distributing side the head balances stay split by the source head even for an inter-state distribution. The row-level merger into integrated tax is not applied to these balances, so CGST and SGST input accounts are still the ones credited.

**Formula**

Head balance = sum of rounded row contributions for that side.

**Evidence** [isd_controller.py L281–288](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L281-L288) `ISDController.get_tax_amounts_by_head`; [isd_controller.py L290–298](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L290-L298) `ISDController.get_credit_by_source_head`; [isd_controller.py L300–307](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L300-L307) `ISDController.get_distributed_by_head`; [isd_controller.py L345–346](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L345-L346) `ISDController.setup_tax_amounts`; [isd.py L111–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L111-L124) `get_row_itc`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_igst_pi_same_state_distribution_stays_igst`, `IntegrationTestISDDistributionInvoice.test_intra_state_pi_same_state_distribution_keeps_cgst_sgst`, `IntegrationTestISDDistributionInvoice.test_intra_state_pi_inter_state_distribution_recipient_igst_only`, `IntegrationTestISDDistributionInvoice.test_inter_state_distribution_gl_entries`

---

<a id="i-gstr3b-isd-079"></a>

### I-GSTR3B-ISD-079 · Classify and check existing tax accounts

`validation` · trigger `validate` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

After precision setup, existing rows take their type from the account map. The controller computes component balances and checks every existing account against the company input accounts excluding nulls, even before unregistered handling.

**Conditions**

- The server prepares tax totals on either invoice.

**Steps**

1. Initialize precision, identify the tax types of existing accounts and derive component balances.
2. Check every supplied account against the populated company input set before any unregistered handling.

**Refused when**

- Accounts outside the input set stop validation with a list of rows and accounts.
- Denied company permission prevents input account retrieval.
- The input account lookup is refused when GST Settings holds no Input account row for the company, even if the invoice has no tax rows.

**Edge cases**

- The input accounts are fetched on every run of this step, including for an empty tax table.

**Evidence** [isd_controller.py L309–314](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L309-L314) `ISDController.set_taxes_and_totals`; [isd_controller.py L327–333](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L327-L333) `ISDController.set_gst_tax_type`; [isd_controller.py L335–343](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L335-L343) `ISDController.validate_gst_tax_rows`; [isd.py L252–255](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L252-L255) `get_input_gst_accounts`; [__init__.py L799–813](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L799-L813) `get_gst_accounts_by_type`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_tax_row_validations`, `IntegrationTestISDRecipientInvoice.test_gst_account_type_validations`

---

<a id="i-gstr3b-isd-080"></a>

### I-GSTR3B-ISD-080 · Clear tax rows for an unregistered recipient

`state` · trigger `validate` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

On an ISD Recipient Invoice whose recipient counts as unregistered, the controller empties the tax table, computes the header totals and provisional values, and stops. It does not check for missing input accounts, build tax rows or check the inter-state heads. The recipient counts as unregistered when the company GSTIN is empty, or when a company address is set and its GST category is Unregistered. A distribution invoice, and a recipient with a GSTIN but no company address, follow the regular path.

**Conditions**

- This is a receipt with no company GSTIN or a company address categorized Unregistered.

**Edge cases**

- Distributed CGST and SGST on an inter-state receipt are accepted for an unregistered recipient, because the head check is never reached.

**Evidence** [isd_controller.py L49–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L49-L60) `ISDController.is_recipient_side_and_unregistered`; [isd_controller.py L315–325](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L315-L325) `ISDController.set_taxes_and_totals`

**Tests cited** `IntegrationTestISDRecipientInvoice.test_unregistered_recipient_books_taxes_to_gst_expense`, `IntegrationTestISDRecipientInvoice.test_unregistered_recipient_expenses_tax_when_expense_not_distributed`

---

<a id="i-gstr3b-isd-081"></a>

### I-GSTR3B-ISD-081 · Require accounts for used heads

`validation` · trigger `validate` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

For each component with a nonzero credit at source precision the company must have a matching input account. Zero rounded components need no account.

**Conditions**

- The invoice follows the regular tax path.

**Settings**

- GST Settings supplies company input accounts.

**Refused when**

- Missing accounts produce a combined list of components and direct the user to GST Settings.

**Evidence** [isd_controller.py L321–325](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L321-L325) `ISDController.set_taxes_and_totals`; [isd_controller.py L348–363](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L348-L363) `ISDController.validate_missing_gst_account`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_missing_input_gst_account_blocks_distribution`

---

<a id="i-gstr3b-isd-082"></a>

### I-GSTR3B-ISD-082 · Synchronize configured tax rows

`defaulting` · trigger `called-by:set_taxes_and_totals` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

Without source items the taxes table is cleared. Otherwise each configured head overwrites the account on the last existing row of its type or creates a row if absent. Unconfigured heads are skipped and duplicate existing rows are not explicitly removed.

**Conditions**

- The regular tax path runs.

**Edge cases**

- A row of the same tax type that appears twice is not merged. Only the last such row has its account overwritten here.

**Evidence** [isd_controller.py L365–382](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L365-L382) `ISDController.set_tax_accounts`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_tax_row_validations`

---

<a id="i-gstr3b-isd-083"></a>

### I-GSTR3B-ISD-083 · Total distributed credit and expense

`calculation` · trigger `called-by:set_tax_totals` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

When the controller refreshes header totals with expense sharing disabled, it first sets every row's distributed expense to zero. It sums the five distributed tax components of all source rows into `total_tax` and rounds that sum at the `total_tax` precision. It sums distributed expense into `total_expense` but asks the invoice header for the precision of `distributed_expense`. That field belongs to the source rows, not the header, so the lookup returns no precision and `total_expense` is left unrounded by this step.

**Conditions**

- The controller refreshes header totals.

**Settings**

- GST Settings `distribute_expense_with_isd_credit` retains distributed expenses when enabled.

**Formula**

`total_tax` = rounded sum of the five distributed components over all rows. `total_expense` = unrounded sum of distributed expense over all rows.

**Evidence** [isd_controller.py L384–396](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L384-L396) `ISDController.set_tax_totals`; [isd_controller.py L412–416](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L412-L416) `ISDController.set_tax_totals`; [isd.py L33–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L33-L35) `sum_row_tax_by_type`; [isd.py L107–108](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L107-L108) `distribute_expense_with_isd_credit`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`; [document.py L3570–3579](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L3570-L3579) `Document.precision`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_grand_total_is_served_by_the_controller`, `IntegrationTestISDRecipientInvoice.test_expense_not_distributed_gl_entries`

---

<a id="i-gstr3b-isd-084"></a>

### I-GSTR3B-ISD-084 · Replace amounts and discard zero taxes

`validation` · trigger `called-by:set_tax_totals` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

At source precision a nonzero entered amount is forbidden for a calculated zero component. Otherwise the calculated head amount overwrites the row at tax precision, even if a nonzero entry differed. Rows ending at zero drop out.

**Conditions**

- A tax row exists.

**Refused when**

- An unsupported nonzero amount identifies the invalid tax component.

**Edge cases**

- This step runs a second time after a distribution is clamped to the purchase invoice limits. If clamping brings a head to zero while its tax row still holds the earlier nonzero amount, the invalid tax entry refusal fires.

**Evidence** [isd_controller.py L397–410](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L397-L410) `ISDController.set_tax_totals`; [isd_distribution_invoice.py L308–314](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L308-L314) `ISDDistributionInvoice.clamp_to_distribution_limits`; [isd_distribution_invoice.py L386–390](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L386-L390) `ISDDistributionInvoice.clamp_itc_surplus`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_tax_row_validations`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr3b-isd-085"></a>

### I-GSTR3B-ISD-085 · Enforce interstate receipt heads

`validation` · trigger `called-by:set_taxes_and_totals` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

The controller sums received amounts by head and checks CGST and SGST at source precision. Distributors and local receipts bypass this rule.

**Conditions**

- The invoice reaches type checks on the receiving side and is interstate.

**Refused when**

- Each nonzero local component appears in an error table directing the user to integrated tax.

**Evidence** [isd_controller.py L418–438](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L418-L438) `ISDController.validate_gst_account_types`

**Tests cited** `IntegrationTestISDRecipientInvoice.test_gst_account_type_validations`

---

<a id="i-gstr3b-isd-086"></a>

### I-GSTR3B-ISD-086 · Set the provisional balance

`calculation` · trigger `called-by:set_taxes_and_totals` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

Keep a supplied provisional account. If absent use the resolved party account in party mode or the company default otherwise. Validate the selected account as a company leaf, then round the combined header amounts to tax precision.

**Conditions**

- The controller finishes totals.

**Settings**

- Company `default_isd_provisional_account` supplies the company-only fallback.

**Refused when**

- The selected clearing account is blank.
- The selected clearing account belongs to a different company.
- The selected clearing account is a group account.

**Formula**

`isd_provisional_amount` = rounded(`total_tax` + `total_expense`).

**Evidence** [isd_controller.py L440–449](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L440-L449) `ISDController.set_provisional_values`; [isd_controller.py L263–278](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L263-L278) `ISDController._validate_account`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_grand_total_is_served_by_the_controller`, `IntegrationTestISDDistributionInvoice.test_against_party_gl_entries`

---

<a id="i-gstr3b-isd-087"></a>

### I-GSTR3B-ISD-087 · Reverse both ISD voucher types

`state` · trigger `on_cancel` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

The controller exempts GL Entry and Payment Ledger Entry links, then requests reversal by document type and name. Other linked types remain subject to framework controls.

**Conditions**

- An invoice reaches cancellation.

**Evidence** [isd_controller.py L452–454](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L452-L454) `ISDController.on_cancel`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_cancel_reverses_gl_entries`, `IntegrationTestISDRecipientInvoice.test_recipient_cancel_reverses_gl_entries`

---

<a id="i-gstr3b-isd-088"></a>

### I-GSTR3B-ISD-088 · Clean up ISD ledger references

`state` · trigger `on_trash` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

When an ISD invoice is deleted, the controller first cleans up repost references and unreconcile references to it. It then reads Accounts Settings `delete_linked_ledger_entries`. Only when that switch is on does it delete the GL Entry and Payment Ledger Entry records whose voucher type and number match the invoice. When the switch is off, those ledger records are left in place.

**Conditions**

- An ISD invoice is deleted.

**Settings**

- Accounts Settings `delete_linked_ledger_entries` enables physical deletion.

**Porting notes**

- Removal of the repost and unreconcile references edits other documents with permission checks bypassed.

**Evidence** [isd_controller.py L457–465](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L457-L465) `ISDController.on_trash`; [accounts_controller.py L540–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L540-L545) `AccountsController._remove_references_in_unreconcile`; [accounts_controller.py L585–596](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L585-L596) `AccountsController._remove_references_in_repost_doctypes`

---

<a id="i-gstr3b-isd-089"></a>

### I-GSTR3B-ISD-089 · Build an unmerged ISD posting

`posting` · trigger `on_submit` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

The controller refreshes precision and expense mode, then appends tax, distributed expense and ineligible credit adjustments in order. The distributor credits the distributed accounts and debits the provisional account. The recipient uses opposite sides. Empty batches skip posting and other batches disable merging.

**Conditions**

- An invoice calls the posting routine.

**Steps**

1. Initialize precision and the expense sharing mode.
2. Construct tax rows first, then distributed expenses and then ineligible credit adjustments.
3. Submit a nonempty batch with merging disabled.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Distributor provisional or recipient components | Distributor components or recipient provisional | Signed invoice components | Cancellation reverses the voucher entries. |

**Evidence** [isd_controller.py L467–472](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L467-L472) `ISDController.make_gl_entries`; [isd_controller.py L474–488](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L474-L488) `ISDController.get_gl_entries`; [isd_controller.py L452–454](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L452-L454) `ISDController.on_cancel`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_eligible_distribution_gl_entries`, `IntegrationTestISDDistributionInvoice.test_credit_note_gl_entries`, `IntegrationTestISDRecipientInvoice.test_manual_recipient_gl_entries`

---

<a id="i-gstr3b-isd-090"></a>

### I-GSTR3B-ISD-090 · Construct signed ledger rows

`posting` · trigger `called-by:get_gl_entries` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

Round to tax precision and skip zero. Use the signed amount on the requested side in both ledger and account currency. Prefer row cost center and project over header defaults, carry row name as voucher detail and preserve counterpart and supplied remarks or a distribution description. Provisional rows include party identifiers only in party mode.

**Conditions**

- A posting component is supplied.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Requested debit side | Requested credit side | Same signed value in ledger and account currency | Cancellation reverses the voucher entries. |

**Evidence** [isd_controller.py L490–523](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L490-L523) `ISDController.add_gl_entry`; [isd_controller.py L536–547](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L536-L547) `ISDController.add_provisional_gl_entry`; [isd_controller.py L452–454](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L452-L454) `ISDController.on_cancel`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_credit_note_gl_entries`, `IntegrationTestISDDistributionInvoice.test_against_party_gl_entries`

---

<a id="i-gstr3b-isd-091"></a>

### I-GSTR3B-ISD-091 · Require a GST expense destination

`validation` · trigger `called-by:get_gl_entries` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

The controller reads the cached company default for GST expense. It cannot substitute the provisional account if this lookup fails.

**Conditions**

- The posting needs a GST expense account.

**Settings**

- Company `default_gst_expense_account` supplies this ledger.

**Refused when**

- A missing default directs the user to configure GST expense for that company.

**Evidence** [isd_controller.py L525–534](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L525-L534) `ISDController.get_gst_expense_account`

**Tests cited** `IntegrationTestISDRecipientInvoice.test_unregistered_recipient_books_taxes_to_gst_expense`

---

<a id="i-gstr3b-isd-092"></a>

### I-GSTR3B-ISD-092 · Expense unregistered receipt tax

`posting` · trigger `on_submit` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

The recipient uses the GST expense default for the entire numeric header tax and offsets it against provisional. This path ignores the expense distribution switch and does not post individual input accounts.

**Conditions**

- The receiving side is unregistered.

**Edge cases**

- The GST expense default is demanded before the amount is examined, so a missing default refuses submission even when `total_tax` is zero and no tax entry would be written.
- Distributed expense is still posted separately when expense sharing is enabled.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | GST expense | Provisional or party account | Total tax | Cancellation reverses the voucher entries. |

**Evidence** [isd_controller.py L549–564](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L549-L564) `ISDController.add_tax_gl_entries`; [isd_controller.py L480–481](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L480-L481) `ISDController.get_gl_entries`; [isd_controller.py L452–454](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L452-L454) `ISDController.on_cancel`

**Tests cited** `IntegrationTestISDRecipientInvoice.test_unregistered_recipient_books_taxes_to_gst_expense`, `IntegrationTestISDRecipientInvoice.test_unregistered_recipient_expenses_tax_when_expense_not_distributed`

---

<a id="i-gstr3b-isd-093"></a>

### I-GSTR3B-ISD-093 · Offset each input tax against clearing

`posting` · trigger `on_submit` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

Each tax account gets its signed row amount against provisional. A single opposite provisional row totals the individually rounded taxes and lists distinct tax accounts in encounter order. Distribution credits input taxes and receipt debits them.

**Conditions**

- The invoice is a distribution or a registered receipt.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Distribution provisional or receipt input tax | Distribution input tax or receipt provisional | Sum of signed tax rows rounded individually | Cancellation reverses the voucher entries. |

**Evidence** [isd_controller.py L565–581](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L565-L581) `ISDController.add_tax_gl_entries`; [isd_controller.py L480–481](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L480-L481) `ISDController.get_gl_entries`; [isd_controller.py L452–454](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L452-L454) `ISDController.on_cancel`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_eligible_distribution_gl_entries`, `IntegrationTestISDDistributionInvoice.test_inter_state_distribution_gl_entries`, `IntegrationTestISDDistributionInvoice.test_credit_note_gl_entries`, `IntegrationTestISDRecipientInvoice.test_manual_recipient_gl_entries`

---

<a id="i-gstr3b-isd-094"></a>

### I-GSTR3B-ISD-094 · Move the distributed expense

`posting` · trigger `on_submit` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

Each source expense head receives the signed distributed expense opposite a separate provisional posting. The expense side uses the source row while the provisional side takes header project and center. Disabled mode produces no expense pair.

**Conditions**

- GST Settings enables `distribute_expense_with_isd_credit`.

**Settings**

- GST Settings `distribute_expense_with_isd_credit` enables these pairs.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Distribution provisional or receipt expense | Distribution expense or receipt provisional | Signed distributed expense per row | Cancellation reverses the voucher entries. |

**Evidence** [isd_controller.py L583–604](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L583-L604) `ISDController.add_distributed_expense_gl_entries`; [isd_controller.py L480–481](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L480-L481) `ISDController.get_gl_entries`; [isd_controller.py L452–454](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L452-L454) `ISDController.on_cancel`; [isd.py L107–108](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L107-L108) `distribute_expense_with_isd_credit`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_eligible_distribution_gl_entries`, `IntegrationTestISDDistributionInvoice.test_against_party_gl_entries`, `IntegrationTestISDRecipientInvoice.test_expense_not_distributed_gl_entries`

---

<a id="i-gstr3b-isd-095"></a>

### I-GSTR3B-ISD-095 · Reconstruct local components of ineligible tax

`calculation` · trigger `called-by:get_gl_entries` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

Round distributed components to source precision. For an interstate distributor with either original local tax nonzero, replace CGST with rounded half the integrated amount, SGST with the rounded remainder and IGST with zero. Other rows retain their distributed heads.

**Conditions**

- The invoice is ineligible, has source rows and is not an unregistered receipt.

**Edge cases**

- The halving applies to the whole distributed integrated amount of the row, including any share that came from integrated tax on the source line.
- The halves are computed per row, while the tax table amounts were aggregated per source head, so the reversal can differ from the original credit by a rounding unit.
- A nonzero adjusted component whose tax type has no row in the tax table makes the later account lookup fail.

**Formula**

CGST = rounded(IGST ÷ 2). SGST = rounded(IGST − CGST).

**Evidence** [isd_controller.py L606–631](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L606-L631) `ISDController.add_ineligible_itc_gl_entries`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_ineligible_distribution_gl_entries`

---

<a id="i-gstr3b-isd-096"></a>

### I-GSTR3B-ISD-096 · Reverse ineligible input entries

`posting` · trigger `on_submit` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

For each ineligible source row the distributor debits the input tax accounts and the recipient credits them. Only nonzero adjusted components contribute. When expense sharing is disabled, the controller offsets their sum on the provisional account using source dimensions. Otherwise it routes the offset through GST expense.

**Conditions**

- An ineligible invoice has rows and is not an unregistered receipt.

**Steps**

1. Ignore unregistered receipts and invoices without ineligible source rows.
2. Resolve tax accounts by component and book each nonzero signed amount using its source row.
3. Accumulate each row's offset separately, retaining distinct counterpart accounts in first-seen order.

**Settings**

- GST Settings `distribute_expense_with_isd_credit` chooses the offset.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Distributor input tax accounts or recipient clearing account | Recipient input tax accounts or distributor clearing account | Signed component amount per row. Clearing uses provisional when sharing is disabled and GST expense otherwise. | Cancellation reverses the voucher entries. |

**Evidence** [isd_controller.py L606–632](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L606-L632) `ISDController.add_ineligible_itc_gl_entries`; [isd_controller.py L633–652](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L633-L652) `ISDController.add_ineligible_itc_gl_entries`; [isd_controller.py L480–481](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L480-L481) `ISDController.get_gl_entries`; [isd_controller.py L452–454](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L452-L454) `ISDController.on_cancel`; [isd.py L107–108](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L107-L108) `distribute_expense_with_isd_credit`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_ineligible_distribution_gl_entries`, `IntegrationTestISDRecipientInvoice.test_expense_off_ineligible_routes_to_provisional`

---

<a id="i-gstr3b-isd-097"></a>

### I-GSTR3B-ISD-097 · Transfer the reversal to expense

`posting` · trigger `on_submit` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

Offset each row reversal on GST expense on the credit side for distributions or debit side for receipts. Post that same side to the row expense head and the opposite side back to GST expense. The two GST expense movements net to zero.

**Conditions**

- The invoice is ineligible, has rows, is not an unregistered receipt and shares expense.

**Settings**

- GST Settings `distribute_expense_with_isd_credit` enables the transfer.

**Edge cases**

- The net effect on a distribution is a debit to the input tax accounts and a credit to the row expense head. On a receipt it is a credit to the input tax accounts and a debit to the row expense head.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Distributor input and GST expense or recipient GST expense and item expense | Distributor GST expense and item expense or recipient input and GST expense | Signed row reversal total | Cancellation reverses the voucher entries. |

**Evidence** [isd_controller.py L606–619](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L606-L619) `ISDController.add_ineligible_itc_gl_entries`; [isd_controller.py L641–680](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L641-L680) `ISDController.add_ineligible_itc_gl_entries`; [isd_controller.py L480–481](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L480-L481) `ISDController.get_gl_entries`; [isd_controller.py L452–454](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L452-L454) `ISDController.on_cancel`; [isd.py L107–108](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L107-L108) `distribute_expense_with_isd_credit`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_ineligible_distribution_gl_entries`, `IntegrationTestISDRecipientInvoice.test_recipient_ineligible_gl_entries`

---

<a id="i-gstr3b-isd-098"></a>

### I-GSTR3B-ISD-098 · Reserve one reversal per original

`validation` · trigger `validate` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item · India-specific · confidence high

Search the same type for another credit note with the same original and status below 2, excluding the current name or empty string. A draft reserves the original as effectively as a submitted note. Cancelled notes release it.

**Conditions**

- An invoice is being checked for an existing credit note.

**Refused when**

- A match rejects the new note with links to the original and existing reversal.

**Porting notes**

- This is an existence check without an explicit locking read.

**Evidence** [isd.py L38–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L38-L47) `get_existing_credit_note`; [isd.py L50–58](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L50-L58) `validate_single_credit_note`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_only_one_credit_note_per_distribution`, `IntegrationTestISDRecipientInvoice.test_only_one_credit_note_per_recipient_invoice`

---

<a id="i-gstr3b-isd-099"></a>

### I-GSTR3B-ISD-099 · Report component discrepancies together

`validation` · trigger `called-by:throw_row_table` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item · India-specific · confidence high

The validator converts the heading row and every data cell to text and raises one table-form validation error. Empty input returns silently.

**Conditions**

- A caller supplies a nonempty list of failing rows.

**Refused when**

- A populated discrepancy table stops processing with the caller’s title, columns and all reported rows.

**Evidence** [isd.py L61–66](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L61-L66) `throw_row_table`

**Tests cited** `IntegrationTestISDRecipientInvoice.test_reference_mismatch_rejected`

---

<a id="i-gstr3b-isd-100"></a>

### I-GSTR3B-ISD-100 · Report invalid source or account rows

`validation` · trigger `called-by:throw_invalid_rows` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item · India-specific · confidence high

The validator lists each row index and offending value under the caller’s explanation. It returns silently for an empty collection.

**Conditions**

- The validation caller supplies offending index and value pairs.

**Refused when**

- A nonempty list raises one validation failure displaying every supplied pair.

**Evidence** [isd.py L69–80](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L69-L80) `throw_invalid_rows`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_source_item_validations`

---

<a id="i-gstr3b-isd-101"></a>

### I-GSTR3B-ISD-101 · Choose interstate treatment

`calculation` · trigger `called-by:is_inter_state_distribution` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item · India-specific · confidence high

An Overseas or SEZ receiving address always makes the distribution interstate. Otherwise compare the complete company and party places of supply for inequality, even if one is missing.

**Conditions**

- An invoice needs its supply classification.

**Formula**

Interstate = import category or unequal places of supply.

**Evidence** [isd.py L83–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L83-L92) `is_inter_state_distribution`; [__init__.py L92–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L92-L92) `<module>`; [isd_controller.py L130–136](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L130-L136) `ISDController.get_distribution_and_recipient_address`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_intra_state_pi_inter_state_distribution_recipient_igst_only`, `IntegrationTestISDDistributionInvoice.test_inter_state_distribution_gl_entries`

---

<a id="i-gstr3b-isd-102"></a>

### I-GSTR3B-ISD-102 · Convert distributed components

`calculation` · trigger `called-by:calculate_distribution` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item · India-specific · confidence high

Compute each absolute tax component times signed turnover fraction separately and round at distributed IGST precision. Interstate rows add the three rounded GST shares into rounded integrated credit and clear both local heads. Local rows preserve all three types. Each cess always stays separate. The signed fraction is branch turnover over total turnover, negated for a credit note, and zero when total turnover is zero ([I-GSTR3B-ISD-072](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-072)). Only the distributing side derives shares from the original totals; the receiving side reads the stored distributed amounts, rounded to the precision passed in.

**Conditions**

- The distributor calculates each source row.

**Formula**

Interstate `distributed_igst` = rounded(sum of rounded IGST, CGST and SGST shares).

**Evidence** [isd.py L127–152](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L127-L152) `calculate_distribution`; [isd.py L111–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L111-L124) `get_row_itc`; [isd.py L95–104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L95-L104) `get_distribution_ratio`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_igst_pi_same_state_distribution_stays_igst`, `IntegrationTestISDDistributionInvoice.test_intra_state_pi_same_state_distribution_keeps_cgst_sgst`, `IntegrationTestISDDistributionInvoice.test_intra_state_pi_inter_state_distribution_recipient_igst_only`, `IntegrationTestISDDistributionInvoice.test_return_purchase_invoice_is_distributed_as_a_credit_note`

---

<a id="i-gstr3b-isd-103"></a>

### I-GSTR3B-ISD-103 · Allocate expense alongside credit

`calculation` · trigger `called-by:calculate_distribution` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item · India-specific · confidence high

When expense distribution is enabled multiply the absolute original expense by the signed ratio and round at child expense precision. Otherwise overwrite distributed expense with zero.

**Conditions**

- The distributor recalculates a source item.

**Settings**

- GST Settings `distribute_expense_with_isd_credit` controls this allocation.

**Formula**

`distributed_expense` = rounded(abs(`total_expense`) × signed ratio) when enabled, else zero.

**Evidence** [isd.py L127–135](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L127-L135) `calculate_distribution`; [isd.py L153–155](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L153-L155) `calculate_distribution`; [isd.py L107–108](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L107-L108) `distribute_expense_with_isd_credit`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_eligible_distribution_gl_entries`, `IntegrationTestISDRecipientInvoice.test_expense_not_distributed_gl_entries`

---

<a id="i-gstr3b-isd-104"></a>

### I-GSTR3B-ISD-104 · Read purchase lines for distribution

`permission` · trigger `api:india_compliance.gst_india.utils.isd.get_source_items_from_purchase_invoice` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item · India-specific · confidence high

The endpoint returns an empty list for an empty name. Otherwise it checks read permission on that Purchase Invoice and fetches source rows with the optional ineligibility filter.

**Conditions**

- The caller supplies a purchase name or an empty value, with an optional ineligibility filter.

**Refused when**

- Lack of document read access prevents retrieval.

**Evidence** [isd.py L158–164](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L158-L164) `get_source_items_from_purchase_invoice`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr3b-isd-105"></a>

### I-GSTR3B-ISD-105 · Populate distribution sources

`defaulting` · trigger `called-by:get_source_items_from_purchase_invoice` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item · India-specific · confidence high

Read purchase lines in index order. Map name to purchase line key, expense account to expense head, base net amount to total expense and the five GST amounts to their respective totals. Carry item code, name, HSN, cost center and project. An omitted eligibility filter includes both groups.

**Conditions**

- The parent purchase matches and any supplied eligibility value matches after integer conversion.

**Edge cases**

- The reader filters only on the parent purchase and the optional eligibility value; it does not itself check the status of the purchase or skip any line.

**Evidence** [isd.py L167–194](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L167-L194) `_get_source_items_from_purchase_invoice`; [isd.py L159–164](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L159-L164) `get_source_items_from_purchase_invoice`

**Tests cited** `IntegrationTestISDBulkDistribution.test_one_draft_per_row_carrying_its_own_source_items`

---

<a id="i-gstr3b-isd-106"></a>

### I-GSTR3B-ISD-106 · Identify the source purchase

`validation` · trigger `called-by:get_purchase_doc` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item · India-specific · confidence high

A purchase name is mandatory. Retrieve company, registration, date, billing address, status, applicability, ineligibility reason and return flag by that key.

**Conditions**

- A distribution or bulk operation requests purchase context.

**Refused when**

- A missing name stops the operation with a purchase requirement.

**Evidence** [isd.py L198–217](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L198-L217) `get_purchase_doc`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_purchase_invoice_validations`

---

<a id="i-gstr3b-isd-107"></a>

### I-GSTR3B-ISD-107 · Check source submission

`validation` · trigger `called-by:get_purchase_doc` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item · India-specific · confidence high

Only an existing purchase with submitted status 1 can supply distribution credit.

**Conditions**

- The named purchase has been looked up.

**Refused when**

- An absent or non-submitted purchase is identified as lacking submission.

**Evidence** [isd.py L219–222](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L219-L222) `get_purchase_doc`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_purchase_invoice_validations`

---

<a id="i-gstr3b-isd-108"></a>

### I-GSTR3B-ISD-108 · Check distributor applicability

`validation` · trigger `called-by:get_purchase_doc` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item · India-specific · confidence high

The source must have the `is_isd_applicable` flag set to enter distribution processing.

**Conditions**

- The purchase exists and is submitted.

**Refused when**

- A false flag identifies the purchase as outside ISD processing.

**Evidence** [isd.py L223–225](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L223-L225) `get_purchase_doc`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_purchase_invoice_validations`, `IntegrationTestISDDistributionInvoice.test_invoices_excluded_from_the_isd_pool`

---

<a id="i-gstr3b-isd-109"></a>

### I-GSTR3B-ISD-109 · Exclude place-restricted purchases

`validation` · trigger `called-by:get_purchase_doc` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item · India-specific · confidence high

A purchase whose ineligibility reason specifically records restriction by place of supply cannot be distributed. This condition does not exclude every other ineligibility reason.

**Conditions**

- The source has passed submission and applicability checks.

**Refused when**

- The error explains that the purchase’s supply location prevents distribution.

**Evidence** [isd.py L226–234](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L226-L234) `get_purchase_doc`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_pos_restricted_invoice_is_reported_but_not_distributed`, `IntegrationTestISDBulkDistribution.test_pos_restricted_invoice_is_refused`

---

<a id="i-gstr3b-isd-110"></a>

### I-GSTR3B-ISD-110 · Resolve an address for the browser

`permission` · trigger `api:india_compliance.gst_india.utils.isd.get_isd_place_of_supply` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item · India-specific · confidence high

The endpoint returns the GST state number joined to the state name by a hyphen. Its helper returns null without an address or state name.

**Conditions**

- The caller passes the address permission check.

**Refused when**

- A denied Address read check prevents resolution.

**Evidence** [isd.py L237–243](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L237-L243) `get_place_of_supply_for_address`; [isd.py L247–249](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L247-L249) `get_isd_place_of_supply`

---

<a id="i-gstr3b-isd-111"></a>

### I-GSTR3B-ISD-111 · Supply input account choices

`permission` · trigger `api:india_compliance.gst_india.utils.isd.get_input_gst_accounts` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item · India-specific · confidence high

After a company document permission check the endpoint returns that company’s Input GST account mapping.

**Conditions**

- The user may access the named company.

**Refused when**

- An inaccessible company prevents return of the account list.

**Evidence** [isd.py L252–255](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L252-L255) `get_input_gst_accounts`

---

<a id="i-gstr3b-isd-112"></a>

### I-GSTR3B-ISD-112 · Authorize ISD autofill

`permission` · trigger `api:india_compliance.gst_india.utils.isd.get_isd_autofill_values` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item · India-specific · confidence high

Only ISD Distribution Invoice and ISD Recipient Invoice are supported. The endpoint checks type access, parses the document, normalizes party mode to an integer and checks company access when supplied.

**Conditions**

- The browser passes document type, changed field and serialized or structured data.

**Refused when**

- Another type produces an unsupported ISD document error.
- Missing document-type permission blocks autofill.
- A supplied company without permission also blocks autofill.

**Evidence** [isd.py L30–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L30-L30) `<module>`; [isd.py L351–366](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L351-L366) `get_isd_autofill_values`

---

<a id="i-gstr3b-isd-113"></a>

### I-GSTR3B-ISD-113 · Cascade party defaults

`defaulting` · trigger `called-by:get_isd_autofill_values` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item · India-specific · confidence high

Recompute only downstream type and party fields. Party mode defaults the type to Customer when distributing or Supplier when receiving. With type and party mode set choose the first permitted enabled internal customer or supplier ordered by name. Return null for unavailable defaults.

**Conditions**

- The changed field is company, party mode, party type or party, in that order.

**Edge cases**

- Any party type other than Customer is searched with the internal supplier flag.

**Evidence** [isd.py L263–267](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L263-L267) `_resolve_isd_party_type`; [isd.py L270–282](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L270-L282) `_resolve_isd_party`; [isd.py L368–375](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L368-L375) `get_isd_autofill_values`

---

<a id="i-gstr3b-isd-114"></a>

### I-GSTR3B-ISD-114 · Resolve company and party addresses

`defaulting` · trigger `called-by:get_isd_autofill_values` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item · India-specific · confidence high

Select enabled owner-linked addresses, primary first and then by name, requiring the ISD category for the distributor and excluding it for the recipient. The company owns both sides unless party mode selects another owner. Missing company yields neither address and incomplete party data yields no party address. Return the company address only on company change.

**Conditions**

- An autofill change is in the party chain.

**Evidence** [isd.py L285–302](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L285-L302) `_fetch_isd_address`; [isd.py L321–338](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L321-L338) `_resolve_isd_addresses`; [isd.py L376–381](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L376-L381) `get_isd_autofill_values`; [__init__.py L93–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L93-L93) `<module>`

---

<a id="i-gstr3b-isd-115"></a>

### I-GSTR3B-ISD-115 · Choose an initial clearing account

`defaulting` · trigger `called-by:get_isd_autofill_values` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item · India-specific · confidence high

With no company return null. Use the company default outside party mode. In party mode return null without a type, otherwise request the party account using type, party and company.

**Conditions**

- A party-chain input changed.

**Settings**

- Company `default_isd_provisional_account` supplies the internal transfer account.

**Refused when**

- The lookup refuses a user who may not read the party account it resolves.

**Edge cases**

- In party mode with a party type of Customer or Supplier but no party, the result is the company's default receivable or payable account, not an empty value.

**Evidence** [isd.py L305–318](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L305-L318) `_resolve_isd_provisional_account`; [isd.py L375–375](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L375-L375) `get_isd_autofill_values`; [party.py L511–513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L511-L513) `get_party_account`; [party.py L534–539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L534-L539) `find_party_account`; [party.py L570–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L570-L576) `check_account_permission`

---

<a id="i-gstr3b-isd-116"></a>

### I-GSTR3B-ISD-116 · Look up the previous year’s branch turnover

`defaulting` · trigger `called-by:get_isd_autofill_values` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item · India-specific · confidence high

Without party address or company retain the supplied branch turnover. Otherwise look up the address GST state and return the company/state turnover amount overlapping the prior fiscal year. Shift both endpoints of the fiscal year containing posting date or today back one year and include touching intervals. No matching amount is synthesized.

**Conditions**

- The requested type is a distribution invoice.

**Edge cases**

- The looked-up value is returned on every distribution-side autofill, so a state with no matching Turnover Record replaces a typed branch turnover with an empty value.
- No ordering is specified when several records overlap the period.

**Evidence** [isd.py L341–348](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L341-L348) `_resolve_recipient_branch_turnover`; [isd.py L383–386](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L383-L386) `get_isd_autofill_values`; [turnover_record.py L56–75](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.py#L56-L75) `<module>`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_recipient_address_autofills_branch_turnover`

---

<a id="i-gstr3b-isd-117"></a>

### I-GSTR3B-ISD-117 · Authorize bulk recipient lookup

`permission` · trigger `api:india_compliance.gst_india.utils.isd.get_distribution_addresses` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item · India-specific · confidence high

The address endpoint checks read access to the specific party and general read access to Address and Turnover Record before computing the relevant period.

**Conditions**

- Party type and party must both be supplied.

**Refused when**

- An incomplete party selection prompts for both fields.
- Missing party read access blocks lookup.
- Missing Address read access blocks lookup.
- Missing Turnover Record read access blocks lookup.

**Edge cases**

- The `company` argument, which selects whose Turnover Record amounts are joined, is not itself permission-checked here; only the party is.

**Evidence** [isd.py L390–403](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L390-L403) `get_distribution_addresses`; [isd.py L409–437](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L409-L437) `get_distribution_addresses`

---

<a id="i-gstr3b-isd-118"></a>

### I-GSTR3B-ISD-118 · List address turnover candidates

`report` · trigger `api:india_compliance.gst_india.utils.isd.get_distribution_addresses` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item · India-specific · confidence high

The query optionally restricts address by name. It left joins company turnover by GST state with null states treated as empty and inclusive overlap with the previous fiscal year of the given date. It returns address name, GSTIN, state, category, amount defaulting to zero and both period bounds.

**Conditions**

- The dynamic link matches party type and name and the address category is not ISD.

**Edge cases**

- No disabled-address filter or distinct projection appears here.
- The join adds no overlap de-duplication, so an address with two Turnover Record rows overlapping the period is returned twice.
- The dialog sends its distribution posting date as `pi_posting_date`, so the period is the year before the distribution date, not before the purchase invoice date.

**Evidence** [isd.py L403–437](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L403-L437) `get_distribution_addresses`; [turnover_record.py L56–62](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.py#L56-L62) `<module>`; [isd.js L314–323](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L314-L323) `<module>`

---

<a id="i-gstr3b-isd-119"></a>

### I-GSTR3B-ISD-119 · Show available purchase credit

`calculation` · trigger `api:india_compliance.gst_india.utils.isd.get_purchase_invoice_distribution_summary` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item · India-specific · confidence high

Sum each invoice GST component across purchase lines with null sums treated as zero. Separately sum distributed components from source rows joined by parent name to submitted distributions for that purchase. Return purchase, posting date, supplier, both totals and the signed difference across eligibility classes.

**Conditions**

- The caller can read the purchase.

**Refused when**

- Without purchase read permission the summary is denied.

**Formula**

`available_tax` = `total_tax` − `distributed_tax`.

**Evidence** [isd.py L440–484](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L440-L484) `get_purchase_invoice_distribution_summary`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`

---

<a id="i-gstr3b-isd-120"></a>

### I-GSTR3B-ISD-120 · Authorize and parse bulk distribution

`permission` · trigger `api:india_compliance.gst_india.utils.isd.bulk_create_isd_distribution_invoices` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item · India-specific · confidence high

The endpoint checks distribution creation, read access to this purchase and Turnover Record creation. It decodes a string table and normalizes the requested posting date.

**Conditions**

- The caller requests multiple drafts.

**Refused when**

- A missing distribution create right stops the request.
- A missing purchase read right stops the request.
- A missing turnover create right stops the request.

**Evidence** [isd.py L487–500](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L487-L500) `bulk_create_isd_distribution_invoices`

---
