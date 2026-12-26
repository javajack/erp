---
title: "I-GSTR3B-ISD: rules 361 to 369"
description: "Rule catalogue for GSTR-3B, input service distribution, ITC-04, bill of entry and return export, part 4 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 4 for [GSTR-3B, input service distribution, ITC-04, bill of entry and return export](/kb/india-gst/i-gstr3b-isd/). Source: `resilient-tech/india-compliance` at `e5fa88154747`.

<a id="i-gstr3b-isd-361"></a>

### I-GSTR3B-ISD-361 · Apply legacy rounding to signed amounts

`calculation` · trigger `called-by:flt` · applies to Bill of Entry, GSTR 3B Report, ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

Scale the signed value by 10 raised to the precision and round to 8 decimal places. At precision zero, exact halves go to the even integer. At other precisions exact halves go to the next greater integer, including for negative amounts. Otherwise use the nearest integer. Undo the scale.

**Conditions**

- Legacy banker's rounding is selected or no method is configured.

**Formula**

Result = selected integer ÷ (10 raised to precision).

**Evidence** [bill_of_entry.py L64–65](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L64-L65) `BillofEntry.outstanding_amount`; [isd_controller.py L503–505](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L503-L505) `ISDController.add_gl_entry`; [gstr_3b_report.py L267–281](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L267-L281) `format_values`; [data.py L1246–1253](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1246-L1253) `<module>`; [data.py L1263–1280](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1263-L1280) `<module>`

---

<a id="i-gstr3b-isd-362"></a>

### I-GSTR3B-ISD-362 · Apply current banker's rounding

`calculation` · trigger `called-by:flt` · applies to Bill of Entry, GSTR 3B Report, ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

Scale the magnitude by 10 raised to precision and round to 12 decimals. Zero before or after scaling yields zero. If epsilon is below 0.5 and the fractional part differs from 0.5 by strictly less than epsilon, choose the even adjacent integer. Otherwise use native nearest integer rounding. Restore sign and divide by the scale.

**Conditions**

- The current banker's method is selected.

**Formula**

Epsilon = 2 raised to the difference between the binary logarithm of the scaled magnitude and 52.

**Evidence** [bill_of_entry.py L64–65](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L64-L65) `BillofEntry.outstanding_amount`; [isd_controller.py L503–505](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L503-L505) `ISDController.add_gl_entry`; [gstr_3b_report.py L267–281](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L267-L281) `format_values`; [data.py L1250–1251](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1250-L1251) `<module>`; [data.py L1316–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1316-L1337) `<module>`

---

<a id="i-gstr3b-isd-363"></a>

### I-GSTR3B-ISD-363 · Apply commercial rounding

`calculation` · trigger `called-by:flt` · applies to Bill of Entry, GSTR 3B Report, ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

Zero remains zero. Normally increase the magnitude by one floating-point unit in the last place and round to the requested decimal precision. For a finite value whose unit is at least a quarter of the rounding step, quantize the original binary value as an exact decimal with halfway cases away from zero and convert back to floating point.

**Conditions**

- Commercial rounding is selected.

**Formula**

Step = 10 raised to the negative precision. The exact-decimal threshold is step ÷ 4.

**Evidence** [bill_of_entry.py L64–65](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L64-L65) `BillofEntry.outstanding_amount`; [isd_controller.py L503–505](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L503-L505) `ISDController.add_gl_entry`; [gstr_3b_report.py L267–281](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L267-L281) `format_values`; [data.py L1254–1255](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1254-L1255) `<module>`; [data.py L1282–1288](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1288) `<module>`; [data.py L1304–1313](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1304-L1313) `<module>`

---

<a id="i-gstr3b-isd-364"></a>

### I-GSTR3B-ISD-364 · Resolve ISD posting dimensions and currencies

`posting` · trigger `on_submit` · applies to ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

The framework selects the fiscal year for the company and posting date. It takes scalar accounting dimensions from the invoice, preferring populated row dimensions, then applies explicit entry values. The supplied account must use company currency or the explicit invoice currency. The transaction currency defaults to company currency.

**Conditions**

- A rounded nonzero ISD entry needs a ledger row.

**Refused when**

- Multiple fiscal years on the date require the company assignment to be disambiguated.
- An incompatible account is rejected with the allowed currencies.

**Formula**

Transaction amount = account amount when account currency equals the document currency field, otherwise company amount divided by conversion rate with a missing rate default of 1.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Requested debit role | Requested credit role | Signed rounded invoice amount in company and account currency | Cancellation reverses the voucher entries. |

**Evidence** [isd_controller.py L33–38](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L33-L38) `<module>`; [isd_controller.py L503–522](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L503-L522) `ISDController.add_gl_entry`; [accounts_controller.py L1688–1745](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1688-L1745) `<module>`; [accounts_controller.py L1746–1782](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1746-L1782) `<module>`; [accounts_controller.py L1821–1825](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1821-L1825) `<module>`; [accounts_controller.py L1862–1872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1862-L1872) `<module>`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_eligible_distribution_gl_entries`, `IntegrationTestISDDistributionInvoice.test_credit_note_gl_entries`, `IntegrationTestISDRecipientInvoice.test_manual_recipient_gl_entries`

---

<a id="i-gstr3b-isd-365"></a>

### I-GSTR3B-ISD-365 · Process voucher batches before persistence

`posting` · trigger `on_submit` · applies to Bill of Entry, ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

The ledger runs the current budget validator unless legacy mode is selected, adds accounting dimension offsets and checks period and disabled accounts. It distributes cost centers, merges similar customs entries only, then normalizes negative sides. If multiple rows survive it invokes payment ledger processing with outstanding updates before saving the journal. An empty result stops without saving.

**Conditions**

- A nonempty customs or ISD batch is being posted normally.

**Steps**

1. Check budgets as configured and apply dimension offsets before validating the period and active accounts.
2. Distribute cost centers, merge when allowed and normalize signed sides.
3. For a valid nonempty result, invoke payment ledger processing before saving general ledger entries.

**Settings**

- Accounts Settings `use_legacy_budget_controller` skips the initial current budget check.

**Refused when**

- A single surviving row is rejected and the user is directed to review account selection.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Voucher debit accounts | Voucher credit accounts | Processed company currency amounts after allocation | Cancellation reverses the voucher entries. |

**Evidence** [bill_of_entry.py L82–86](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L82-L86) `BillofEntry.on_submit`; [isd_controller.py L467–472](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L467-L472) `ISDController.make_gl_entries`; [general_ledger.py L32–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L32-L68) `<module>`; [general_ledger.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L195-L207) `<module>`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_eligible_distribution_gl_entries`, `IntegrationTestISDDistributionInvoice.test_credit_note_gl_entries`, `IntegrationTestISDRecipientInvoice.test_manual_recipient_gl_entries`, `TestBillofEntry.test_create_bill_of_entry`

---

<a id="i-gstr3b-isd-366"></a>

### I-GSTR3B-ISD-366 · Normalize credit notes and negative movements

`posting` · trigger `on_submit` · applies to Bill of Entry, ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

Normalize each of company, account and transaction currency independently. If both sides are equal and negative, take their magnitudes. Otherwise subtract a negative debit from credit and clear debit, then subtract any negative credit from debit and clear credit. If both sides remain populated and `post_net_value` is set, retain only their difference on the larger side, clearing both for equality.

**Conditions**

- The posting service processes a batch after cost center allocation and any merging.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Original debit or magnitude of negative credit | Original credit or magnitude of negative debit | Independently normalized amounts in each currency | Cancellation reverses the voucher entries. |

**Evidence** [bill_of_entry.py L82–86](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L82-L86) `BillofEntry.on_submit`; [isd_controller.py L467–472](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L467-L472) `ISDController.make_gl_entries`; [general_ledger.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L195-L207) `<module>`; [general_ledger.py L401–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L401-L441) `<module>`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_eligible_distribution_gl_entries`, `IntegrationTestISDDistributionInvoice.test_credit_note_gl_entries`, `IntegrationTestISDRecipientInvoice.test_manual_recipient_gl_entries`, `TestBillofEntry.test_create_bill_of_entry`

---

<a id="i-gstr3b-isd-367"></a>

### I-GSTR3B-ISD-367 · Date and mark full voucher reversals

`posting` · trigger `on_cancel` · applies to Bill of Entry, ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

The ledger locks uncancelled voucher rows for update and stops if none exist. It requests payment reversal, checks accounting period, freezing date and period closing, then swaps debit and credit in company, account and transaction currencies on each copy. It posts a copy only when an original company or account side is nonzero.

**Conditions**

- The caller cancels by voucher type and number without supplying rows, a partial selection or a replacement date.

**Steps**

1. Lock active rows for the requested voucher and return if none remain.
2. Choose the cancellation date according to the ledger setting and invoke payment reversal.
3. Validate the period, freeze and closing constraints, then mark originals according to ledger mode.
4. Swap both sides independently for every currency and persist qualifying reversal rows.

**Settings**

- Accounts Settings `enable_immutable_ledger` leaves originals active and posts active reversals today. Otherwise both originals and copies are marked cancelled and the copies keep the original posting dates.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Original credited accounts | Original debited accounts | Original amounts swapped separately per currency | The reversal itself records cancellation. |

**Evidence** [bill_of_entry.py L91–94](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L91-L94) `BillofEntry.on_cancel`; [isd_controller.py L452–454](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L452-L454) `ISDController.on_cancel`; [general_ledger.py L728–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L775) `<module>`; [general_ledger.py L803–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L803-L846) `<module>`; [utils.py L2944–2945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2944-L2945) `<module>`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_cancel_reverses_gl_entries`, `IntegrationTestISDRecipientInvoice.test_recipient_cancel_reverses_gl_entries`

---

<a id="i-gstr3b-isd-368"></a>

### I-GSTR3B-ISD-368 · Initialize the supply portion of the return

`data-model` · trigger `report:GSTR-3B` · applies to GSTR 3B Report · India-specific · confidence high

The supply object `sup_details` starts with zero taxable value (`txval`) in every row. The taxable row `osup_det` and reverse-charge row `isup_rev` also initialize integrated, central, state and cess amounts under `iamt`, `camt`, `samt` and `csamt`. The zero-rated row `osup_zero` adds only integrated and cess amounts, while `osup_nil_exmp` and `osup_nongst` hold only value. The interstate object `inter_sup` starts with empty lists for `unreg_details`, `comp_details` and `uin_details`.

**Conditions**

- A fresh GSTR-3B template is loaded for generation.

**Edge cases**

- The operator section `eco_dtls` initializes `eco_sup` with value and all taxes at zero. Its mapped category updates only `eco_reg_sup`, which holds value alone.

**Evidence** [gstr_3b_report.py L120–133](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L120-L133) `GSTR3BReport.get_data`; [gstr_3b_report.py L162–186](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L162-L186) `GSTR3BReport.update_outward_json`; [gstr_3b_report_template.json L18–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report_template.json#L18-L49) `<module>`; [gstr_3b_report_template.json L127–138](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report_template.json#L127-L138) `<module>`; [gstr3b_outward_data.py L17–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L17-L52) `<module>`

**Tests cited** `TestGSTR3BReport.test_eco_rc_to_composition_not_double_reported_in_section_3_2`, `TestGSTR3BReport.test_inward_reverse_charge_purchase_invoice_updates_isup_rev`, `TestGSTR3BReport.test_taxable_sales_invoice`, `TestGSTR3BReport.test_zero_rated_sales_invoice`, `TestGSTR3BReport.test_nil_rated_sales_invoice`, `TestGSTR3BReport.test_sales_ecommerce_9_5`

---

<a id="i-gstr3b-isd-369"></a>

### I-GSTR3B-ISD-369 · Initialize the credit and inward portions of the return

`data-model` · trigger `report:GSTR-3B` · applies to GSTR 3B Report · India-specific · confidence high

Inside `inward_sup`, initialize `isup_details` with GST followed by NONGST, each with zero `intra` and `inter` amounts. Inside `itc_elg`, use `ty` to identify available rows in `itc_avl` in the order IMPG, IMPS, ISRC, ISD and OTH. The `itc_rev` and `itc_inelg` lists each contain RUL followed by OTH. Initialize `iamt`, `camt`, `samt` and `csamt` to zero in every credit row and in the single untyped `itc_net` object. Preserve unused rows when serializing the result.

**Conditions**

- The report constructs the inward indexes from the template.

**Evidence** [gstr_3b_report.py L120–133](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L120-L133) `GSTR3BReport.get_data`; [gstr_3b_report.py L218–231](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L218-L231) `GSTR3BReport.update_inward_json`; [gstr_3b_report.py L233–246](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L233-L246) `GSTR3BReport._update_eligible_itc_section`; [gstr_3b_report_template.json L4–17](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report_template.json#L4-L17) `<module>`; [gstr_3b_report_template.json L50–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report_template.json#L50-L126) `<module>`; [gstr3b_inward_data.py L16–38](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L16-L38) `<module>`

**Tests cited** `TestGSTR3BReport.test_bill_of_entry_impg_itc_in_gstr3b`, `TestGSTR3BReport.test_itc_reversal_journal_entry_is_included_in_gstr_3b`, `TestGSTR3BReport.test_isd_recipient_invoice_in_itc_available`, `TestGSTR3BReport.test_ineligible_isd_recipient_invoice_nets_to_zero`

---
