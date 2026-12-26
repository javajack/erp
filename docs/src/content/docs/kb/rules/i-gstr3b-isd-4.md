---
title: "I-GSTR3B-ISD: rules 362 to 395"
description: "Rule catalogue for GSTR-3B, input service distribution, ITC-04, bill of entry and return export, part 4 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 4 for [GSTR-3B, input service distribution, ITC-04, bill of entry and return export](/kb/india-gst/i-gstr3b-isd/). Source: `resilient-tech/india-compliance` at `e5fa88154747`.

<a id="i-gstr3b-isd-362"></a>

### I-GSTR3B-ISD-362 · Apply current banker's rounding

`calculation` · trigger `called-by:flt` · applies to Bill of Entry, GSTR 3B Report, ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

Scale the magnitude by 10 raised to precision and round to 12 decimals. Zero before or after scaling yields zero. If epsilon is below 0.5 and the fractional part differs from 0.5 by strictly less than epsilon, choose the even adjacent integer. Otherwise use native nearest integer rounding. Restore sign and divide by the scale.

**Conditions**

- The current banker's method is selected.

**Formula**

Epsilon = 2 raised to the difference between the binary logarithm of the scaled magnitude and 52.

**Evidence** [bill_of_entry.py L64–65](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L64-L65) `BillofEntry.outstanding_amount`; [isd_controller.py L503–505](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L503-L505) `ISDController.add_gl_entry`; [gstr_3b_report.py L267–281](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L267-L281) `format_values`; [data.py L1250–1251](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1250-L1251) `<module>`; [data.py L1316–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1316-L1337) `<module>`

**Audit** round 3 (after the re-read): faithful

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

The ledger runs the current budget validator unless legacy mode is selected, adds accounting dimension offsets and checks period and disabled accounts. It distributes cost centers, merges similar rows for customs entries only, then normalizes negative sides. The merge also discards every row whose company-currency debit and credit both round to zero at ledger precision, so a zero customs-duty or zero tax row of a Bill of Entry is not posted and the two-row minimum applies to what remains. The later save step can still refuse the batch or add a rounding row ([I-GSTR3B-ISD-395](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-395)). If multiple rows survive it invokes payment ledger processing with outstanding updates before saving the journal. An empty result stops without saving.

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

**Edge cases**

- An ISD batch is posted without merging, so this zero-row removal does not apply to it; its zero amounts are skipped when the rows are built ([I-GSTR3B-ISD-090](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-090)).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Voucher debit accounts | Voucher credit accounts | Processed company currency amounts after allocation | Cancellation reverses the voucher entries. |

**Evidence** [bill_of_entry.py L82–86](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L82-L86) `BillofEntry.on_submit`; [isd_controller.py L467–472](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L467-L472) `ISDController.make_gl_entries`; [general_ledger.py L32–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L32-L68) `<module>`; [general_ledger.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L195-L207) `<module>`; [general_ledger.py L343–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L343-L364) `merge_similar_entries`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_eligible_distribution_gl_entries`, `IntegrationTestISDDistributionInvoice.test_credit_note_gl_entries`, `IntegrationTestISDRecipientInvoice.test_manual_recipient_gl_entries`, `TestBillofEntry.test_create_bill_of_entry`

**Audit** round 3 (after the re-read): incomplete, then corrected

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

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr3b-isd-367"></a>

### I-GSTR3B-ISD-367 · Date and mark full voucher reversals

`posting` · trigger `on_cancel` · applies to Bill of Entry, ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

The ledger locks uncancelled voucher rows for update and stops if none exist. It requests payment reversal, checks accounting period, freezing date and period closing, then swaps debit and credit in company, account and transaction currencies on each copy. It posts a copy only when an original company or account side is nonzero. Every reversal row replaces the original remarks with the words On cancellation of followed by the voucher number.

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

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="i-gstr3b-isd-368"></a>

### I-GSTR3B-ISD-368 · Initialize the supply portion of the return

`data-model` · trigger `report:GSTR-3B` · applies to GSTR 3B Report · India-specific · confidence high

The supply object `sup_details` starts with zero taxable value (`txval`) in every row. The taxable row `osup_det` and reverse-charge row `isup_rev` also initialize integrated, central, state and cess amounts under `iamt`, `camt`, `samt` and `csamt`. The zero-rated row `osup_zero` adds only integrated and cess amounts, while `osup_nil_exmp` and `osup_nongst` hold only value. The interstate object `inter_sup` starts with empty lists for `unreg_details`, `comp_details` and `uin_details`. The template also starts the operator section `eco_dtls` with `eco_sup` holding zero `txval`, `iamt`, `camt`, `samt` and `csamt`, and `eco_reg_sup` holding only a zero `txval`.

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

<a id="i-gstr3b-isd-370"></a>

### I-GSTR3B-ISD-370 · Recompute customs tax rows in the browser

`calculation` · trigger `client` · applies to Bill of Entry · confidence high

When the total taxable value changes, the browser recomputes every tax row of the Bill of Entry that has a charge type. An `Actual` row keeps its typed `tax_amount`. Any other row sums over the items a multiplier times a rate: the multiplier is the quantity for `On Item Quantity` and otherwise the taxable value divided by 100, and the rate is the row's per-item rate, falling back to the tax row's own rate. That computed amount is rounded to a whole number when the row's account is in the round-off list. The sum of all row amounts is written to `total_taxes`, and each row's `base_total` becomes the running tax sum plus the total taxable value.

**Conditions**

- The form is a Bill of Entry and a recalculation was requested, for example by a change of `total_taxable_value`.

**Edge cases**

- A stored per-item rate of 0 is treated as missing by the fallback, so the preview applies the tax row's rate to that item.
- Apart from the optional whole-number rounding these steps apply no precision rounding, and an `Actual` amount is never rounded to a whole number here.
- The list of round-off accounts is requested once, when the form's controller is built for a draft with a company. A company chosen later does not request it again through this path.

**Formula**

row amount = sum over items of (qty, or taxable_value / 100) × (item rate, else row rate); total_taxes = sum of row amounts; base_total = running tax sum + total taxable value

**Evidence** [bill_of_entry.js L121–123](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.js#L121-L123) `<module>`; [bill_of_entry.js L164–169](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.js#L164-L169) `<module>`; [taxes_controller.js L21–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/taxes_controller.js#L21-L37) `<module>`; [taxes_controller.js L159–187](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/taxes_controller.js#L159-L187) `<module>`; [taxes_controller.js L203–224](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/taxes_controller.js#L203-L224) `<module>`

---

<a id="i-gstr3b-isd-371"></a>

### I-GSTR3B-ISD-371 · React to edits of customs tax rows

`calculation` · trigger `client` · applies to Bill of Entry · confidence high

Editing a tax row on the Bill of Entry drives these browser updates. Changing the rate of an `Actual` or untyped row resets the rate to 0; for other rows the new rate is copied to the per-item rates of items without an item tax template and amounts are recomputed. Typing a tax amount recomputes the rows. Changing the account fetches item rates from the server and recomputes. Changing the charge type to `Actual` or blank clears the rate and per-item rates, while any other type fetches item rates and recomputes. Removing a tax row only re-adds the remaining row amounts into `total_taxes`.

**Conditions**

- A row of the taxes table is edited or removed.

**Edge cases**

- Item rates are fetched from the server only when the document has at least one tax row.
- Items that have an item tax template keep their own rate when the row rate is copied down.
- The account change also runs the Bill of Entry's own charge-type switch; the cited lines do not fix the order of the two handlers.
- No quantity handler is registered for Bill of Entry items in these files, so editing a quantity alone does not recompute an `On Item Quantity` row.

**Evidence** [taxes_controller.js L54–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/taxes_controller.js#L54-L61) `<module>`; [taxes_controller.js L86–130](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/taxes_controller.js#L86-L130) `<module>`; [taxes_controller.js L198–201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/taxes_controller.js#L198-L201) `<module>`; [taxes_controller.js L263–292](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/taxes_controller.js#L263-L292) `<module>`; [bill_of_entry.js L134–162](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.js#L134-L162) `<module>`

---

<a id="i-gstr3b-isd-372"></a>

### I-GSTR3B-ISD-372 · Constrain customs tax and template pickers

`permission` · trigger `client` · applies to Bill of Entry · confidence high

On the Bill of Entry the tax-row account picker offers only non-group accounts of the selected company. The item tax template picker uses the standard transaction query for item tax templates. The item HSN code field uses the HSN code search, and the browser's option validation is switched off for it.

**Conditions**

- The Bill of Entry form builds its controllers.

**Evidence** [taxes_controller.js L39–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/taxes_controller.js#L39-L52) `<module>`; [utils.js L468–475](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L468-L475) `<module>`; [bill_of_entry.js L5–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.js#L5-L8) `<module>`

---

<a id="i-gstr3b-isd-373"></a>

### I-GSTR3B-ISD-373 · Offer bulk ISD distribution from a purchase

`permission` · trigger `client` · applies to Purchase Invoice, ISD Distribution Invoice · confidence high

A submitted Purchase Invoice offers the bulk distribution action only when it is marked ISD applicable, its ineligibility reason is not the place-of-supply restriction, its `isd_credit_distributed_percent` is below 100 and the user may create ISD Distribution Invoices. Choosing it opens the distribution dialog for that purchase. In every other case the action is not shown.

**Conditions**

- The Purchase Invoice form is refreshed.

**Evidence** [purchase_invoice.js L84–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/purchase_invoice.js#L84-L98) `<module>`; [isd.js L16–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L16-L20) `<module>`; [isd_distribution_invoice.py L29–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L29-L30) `<module>`

---

<a id="i-gstr3b-isd-374"></a>

### I-GSTR3B-ISD-374 · Pick branch addresses in the bulk dialog

`defaulting` · trigger `client` · applies to ISD Distribution Invoice · confidence high

In the bulk distribution dialog a row's address picker lists addresses linked to the row's party type and party, with no GST category filter. Choosing one asks the server for that single address for the dialog's posting date. If the server returns no row the dialog leaves the row's GSTIN, state and turnover as they were. Because the server query excludes Input Service Distributor addresses (see [I-GSTR3B-ISD-118](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-118)), picking such an address fills nothing.

**Conditions**

- An address is chosen in a distribution-table row.

**Edge cases**

- When the posting date changes and the new relevant period differs from the last one fetched, the refilled grid holds the company's own branches, even if the dialog is in against-party mode.
- A party of type Company is not restricted by the dialog's party query, whereas Customer and Supplier are limited to internal ones.

**Evidence** [isd.js L72–122](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L72-L122) `<module>`; [isd.js L314–341](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L314-L341) `<module>`; [isd.py L427–431](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L427-L431) `get_distribution_addresses`

---

<a id="i-gstr3b-isd-375"></a>

### I-GSTR3B-ISD-375 · Style generated GST spreadsheets

`report` · trigger `called-by:generate_excel` · applies to GST return Excel exports · confidence high

The shared spreadsheet builder defines these defaults. Data cells use Calibri 9, not bold, general alignment and number format, row height 20, vertically centred and unwrapped. Header and total cells use Calibri 9 bold, horizontally centred, column width 20, row height 30 and wrapped text. Filter cells are built from a copy of the data style with no background and bold. Amounts, dates and percentages use the shared formats `#,##0.00`, `dd-mmm-yy` and `0.00`, column width presets run XS 10, SM 15, MD 20, LG 25, XL 30 and XXL 35, and a shared palette names the fill colours.

**Conditions**

- A GST export uses the shared exporter module.

**Edge cases**

- The default style dictionaries are shared class attributes, and `Worksheet.create` updates them in place with a caller's overrides, so an override can carry into later sheets built by the same server process.

**Porting notes**

- The filter style relies on the framework dictionary's `update` returning the dictionary; with a plain dictionary it would be empty.

**Open questions**

- The colour palette is applied by callers outside this module; which export uses which colour is not established here.

**Evidence** [exporter.py L12–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L12-L37) `<module>`; [exporter.py L113–146](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L113-L146) `<module>`; [exporter.py L167–171](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L167-L171) `Worksheet.create`

---

<a id="i-gstr3b-isd-376"></a>

### I-GSTR3B-ISD-376 · Link related documents on the form connections

`data-model` · trigger `client` · applies to Bill of Entry, ISD Distribution Invoice, ISD Recipient Invoice · confidence high

The form connections are declared as follows. A Bill of Entry lists Journal Entries that reference it through `reference_name` and GST Inward Supply records linked through `link_name`. An ISD Distribution Invoice lists ISD Recipient Invoices pointing at it through `isd_distribution_invoice_reference` and other distributions pointing at it through `credit_note_against`. An ISD Recipient Invoice lists receipts pointing at it through `credit_note_against` and GST Inward Supply records linked through `link_name`. Separately from these connections, each of the three document types sorts its own records newest created first.

**Evidence** [bill_of_entry.json L309–323](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.json#L309-L323) `<module>`; [bill_of_entry.json L376–377](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.json#L376-L377) `<module>`; [isd_distribution_invoice.json L451–464](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.json#L451-L464) `<module>`; [isd_distribution_invoice.json L517–518](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.json#L517-L518) `<module>`; [isd_recipient_invoice.json L460–473](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.json#L460-L473) `<module>`; [isd_recipient_invoice.json L526–527](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.json#L526-L527) `<module>`; [bill_of_entry.py L37–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L37-L41) `<module>`; [isd_distribution_invoice.py L29–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L29-L30) `<module>`; [isd_recipient_invoice.py L18–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L18-L19) `<module>`

---

<a id="i-gstr3b-isd-377"></a>

### I-GSTR3B-ISD-377 · Copy, edit and optional-field rules of ISD headers

`data-model` · trigger `validate` · applies to ISD Distribution Invoice, ISD Recipient Invoice · confidence high

This adds to [I-GSTR3B-ISD-193](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-193). On both invoices `posting_date`, `total_tax` and `remarks` are not copied to a new document, and `remarks` is hidden from print. The distribution's `taxes` table is also excluded from copies, but the receipt's `taxes` table is not. The distribution does not require `taxes`, `purchase_invoice`, `credit_note_against`, `cost_center`, `project` or `isd_provisional_account`, and no field of the distribution cited here is flagged as editable after submission. The GST state fields `company_pos` and `party_pos` and both address displays are read-only, the address copies are virtual read-only fields, and `total_expense` is read-only.

**Edge cases**

- The distribution form shows `party_type` and `party` only in against-party mode. On the receipt the whole party section is conditional on that flag while the two fields themselves carry only the conditional mandatory flag.

**Evidence** [isd_distribution_invoice.json L94–147](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.json#L94-L147) `<module>`; [isd_distribution_invoice.json L148–230](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.json#L148-L230) `<module>`; [isd_distribution_invoice.json L244–293](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.json#L244-L293) `<module>`; [isd_distribution_invoice.json L373–448](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.json#L373-L448) `<module>`; [isd_recipient_invoice.json L99–175](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.json#L99-L175) `<module>`; [isd_recipient_invoice.json L246–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.json#L246-L269) `<module>`; [isd_recipient_invoice.json L350–373](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.json#L350-L373) `<module>`; [isd_distribution_invoice.py L29–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L29-L30) `<module>`; [isd_recipient_invoice.py L18–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L18-L19) `<module>`

---

<a id="i-gstr3b-isd-378"></a>

### I-GSTR3B-ISD-378 · Optional fields and period choices of GSTR 3B Report

`data-model` · trigger `validate` · applies to GSTR 3B Report · confidence high

This adds to [I-GSTR3B-ISD-198](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-198). None of company, company GSTIN, year or `month_or_quarter` is marked mandatory in the definition. The period field offers the four quarter labels from April-June through January-March and the twelve month names; the year field has no stored options. The definition is not submittable and grants no delete right to any of its three roles.

**Edge cases**

- The report name is built from period, year and GSTIN, so the company itself is not part of the name.

**Evidence** [gstr_3b_report.json L3–4](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.json#L3-L4) `<module>`; [gstr_3b_report.json L25–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.json#L25-L41) `<module>`; [gstr_3b_report.json L85–118](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.json#L85-L118) `<module>`; [gstr_3b_report.json L127–147](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.json#L127-L147) `<module>`; [gstr_3b_report.py L40–42](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L40-L42) `<module>`

---

<a id="i-gstr3b-isd-379"></a>

### I-GSTR3B-ISD-379 · Stamp the common properties of customs ledger rows

`posting` · trigger `on_submit` · applies to Bill of Entry · confidence high

Every ledger row of a Bill of Entry is built with the shared accounting builder. It takes the bill's `posting_date` and the fiscal year of that date for the company, the voucher type and number, and no party. The duty rows take each accounting dimension from the item row when it has one and otherwise from the bill header. The tax rows and the customs payable row pass no item, so they take dimensions from the header only. Every row's account must then pass the bill's rupee-only currency check. For ISD invoices see [I-GSTR3B-ISD-364](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-364).

**Conditions**

- The bill is building its general ledger rows.

**Refused when**

- A posting date that falls in more than one fiscal year for the company stops posting.

**Edge cases**

- Rows carry the fixed placeholder remark set by the bill, and the header `project` is used unless the row supplies its own.

**Evidence** [bill_of_entry.py L320–370](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L320-L370) `BillofEntry.get_gl_entries`; [accounts_controller.py L1691–1741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1691-L1741) `<module>`; [accounts_controller.py L1746–1754](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1746-L1754) `<module>`

---

<a id="i-gstr3b-isd-380"></a>

### I-GSTR3B-ISD-380 · Fetched purchase lines are not saved by the request

`state` · trigger `api:india_compliance.gst_india.doctype.bill_of_entry.bill_of_entry.BillofEntry.get_items_from_purchase_invoice` · applies to Bill of Entry · confidence high

This adds to [I-GSTR3B-ISD-025](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-025) and [I-GSTR3B-ISD-026](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-026). Fetching purchase lines changes only the document held for the request: the method appends rows and applies defaults but never saves the bill. The rows persist only if the user saves afterwards, and fetching them does not itself reduce any purchase line's pending quantity.

**Conditions**

- A caller runs the item fetch on a draft bill.

**Refused when**

- A bill that is not a draft is refused with a message that items can be fetched only on a draft.
- An empty purchase selection shows a notice and returns without changing the bill.

**Evidence** [bill_of_entry.py L405–427](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L405-L427) `BillofEntry.get_items_from_purchase_invoice`

---

<a id="i-gstr3b-isd-381"></a>

### I-GSTR3B-ISD-381 · What the pending-purchase search honours

`report` · trigger `api:india_compliance.gst_india.doctype.bill_of_entry.bill_of_entry.fetch_pending_boe_invoices` · applies to Bill of Entry, Purchase Invoice · confidence high

This adds to [I-GSTR3B-ISD-028](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-028). Filters sent by the caller, such as company and company GSTIN, are applied together with the fixed conditions, but the fixed conditions on document status, GST category, applicability and pending quantity replace any caller value for the same field. The search text is matched only against the invoice name, the `searchfield` argument is not used and the endpoint sets no sort order of its own.

**Conditions**

- The multi-select dialog or another caller searches for purchases.

**Evidence** [bill_of_entry.py L795–829](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L795-L829) `fetch_pending_boe_invoices`

---

<a id="i-gstr3b-isd-382"></a>

### I-GSTR3B-ISD-382 · Portal month bounds are not tied to a registration

`permission` · trigger `api:india_compliance.gst_india.doctype.gst_return_export.gst_return_export.GSTReturnExport.get_period_bounds` · applies to GST Return Export · confidence high

This adds to [I-GSTR3B-ISD-268](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-268). The month-bounds request takes only the return type, so unlike the sync, summary and status requests it has no company or GSTIN access check. Its latest month is the first day of the month given by the server's current date rule for that return type.

**Conditions**

- The caller has export permission on GST Return Export.

**Refused when**

- A return type with no registered exporter is refused as not supported for export.

**Evidence** [gst_return_export.py L126–134](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L126-L134) `GSTReturnExport.get_period_bounds`; [gst_return_export.py L150–154](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L150-L154) `get_exporter`

---

<a id="i-gstr3b-isd-383"></a>

### I-GSTR3B-ISD-383 · A summary request can write the month cache

`report` · trigger `api:india_compliance.gst_india.doctype.gst_return_export.gst_return_export.GSTReturnExport.get_summary` · applies to GST Return Export, GST Return Log · confidence high

This adds to [I-GSTR3B-ISD-272](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-272) and [I-GSTR3B-ISD-292](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-292). Although it is a read request that requires only export permission, the range summary builds any missing month summary from stored raw data and writes it to the GST Return Log. The write leaves the log's modification time unchanged, so it does not make an already built export file stale.

**Conditions**

- The range contains a month with raw data and no cached summary.

**Evidence** [gst_return_export.py L108–114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L108-L114) `GSTReturnExport.get_summary`; [return_adapters.py L131–135](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L131-L135) `ReturnAdapter.get_summaries`; [return_adapters.py L147–154](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L147-L154) `ReturnAdapter.build_and_store_summary`; [gst_return_export.py L364–372](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L364-L372) `get_reusable_export`

---

<a id="i-gstr3b-isd-384"></a>

### I-GSTR3B-ISD-384 · Sync status is a pure read of stored data

`report` · trigger `api:india_compliance.gst_india.doctype.gst_return_export.gst_return_export.GSTReturnExport.get_sync_status` · applies to GST Return Export, GST Return Log · confidence high

This adds to [I-GSTR3B-ISD-273](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-273) and [I-GSTR3B-ISD-297](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-297). The status request reads only the names and modification times of logs that hold raw data. It contacts no portal, needs no portal sign-in and writes nothing, and a range with no synced month is answered normally with every month marked unsynced.

**Conditions**

- The caller passes the registration and export permission checks.

**Evidence** [gst_return_export.py L116–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L116-L124) `GSTReturnExport.get_sync_status`; [return_adapters.py L193–216](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L193-L216) `ReturnAdapter.get_sync_status`

---

<a id="i-gstr3b-isd-385"></a>

### I-GSTR3B-ISD-385 · A download link is re-resolved on the day it is opened

`integration` · trigger `api:india_compliance.gst_india.doctype.gst_return_export.gst_return_export.download_export_file` · applies to GST Return Export · confidence high

This adds to [I-GSTR3B-ISD-287](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-287). The download request is not restricted to POST, so the link carried by a notification can be opened directly. It clips the requested dates to the supported months again at the time of opening. If the latest available month has moved since the file was built, the period list, and so the file tag and name searched for, differ and the earlier file is not returned.

**Conditions**

- The link asks for a range that reaches the latest available month.

**Refused when**

- A user without export permission on GST Return Export is refused.
- When no fresh file matches the re-derived request the user is told the export is no longer available and must export again.

**Evidence** [gst_return_export.py L384–404](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L384-L404) `download_export_file`; [gst_return_export.py L139–143](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L139-L143) `_periods`; [gst_return_export.py L344–346](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L344-L346) `export_key`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr3b-isd-386"></a>

### I-GSTR3B-ISD-386 · Store the raw statement payload for each month

`integration` · trigger `called-by:download_gstr_2a, download_gstr_2b` · applies to GST Return Log, GST Return Export · India-specific · confidence high

A downloaded statement is accepted only if its registration matches the requested GSTIN, and for GSTR-2A also its period under `fp`. The raw payload is then stored on the return log of that type, period and GSTIN, replacing the earlier payload, and the cached section summary is cleared. For GSTR-2A the stored copy keeps the portal's action keys, and blocks of categories that are still queued are carried over from the previous payload. The write happens under a file lock named after the log.

**Conditions**

- A month's statement data was received from the portal.

**Refused when**

- A GSTR-2A payload that is empty or carries a different GSTIN or period is refused as an invalid portal response.
- A GSTR-2B payload that is empty or carries a different GSTIN is refused as an invalid portal response.

**Edge cases**

- A previously stored category that is neither returned nor queued in a new GSTR-2A download is dropped from the raw payload.
- The GSTR-2B storage does not compare the period inside the payload.

**Evidence** [__init__.py L375–400](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L375-L400) `save_gstr_2a`; [__init__.py L403–415](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_2/__init__.py#L403-L415) `save_gstr_2b`; [gst_return_log.py L347–356](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L347-L356) `store_raw_return_data`; [return_adapters.py L231–232](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L231-L232) `GSTR2AAdapter.download`; [return_adapters.py L245–246](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/return_adapters.py#L245-L246) `GSTR2BAdapter.download`

---

<a id="i-gstr3b-isd-387"></a>

### I-GSTR3B-ISD-387 · Style cells of a formatted report sheet

`report` · trigger `called-by:add_data, add_merged_header` · applies to GST Return Export, GSTR 3B Report · confidence high

Each written cell starts from the class style for its role: header and total rows use the header style, data rows the data style and filter rows the filter style. The column's header definition may override any of these attributes. A total row then takes the horizontal alignment and row height of the data style. The cell receives font, alignment with wrapping, number format, a solid fill only when a background colour is set, and the column width only when the style has a width; the row height is always set.

**Conditions**

- The role flag passed for the cell is true.

**Edge cases**

- A cell written with a false role flag is left unstyled.
- The column override is taken from the header at the cell's column position, so filter and merged-header cells pick up that column's override.
- Filter styles are copied from the data style when the class is defined, so a data style override applied later does not reach filter rows.
- A filter row with more columns than there are headers fails when its style is looked up.

**Evidence** [exporter.py L263–288](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L263-L288) `Worksheet.apply_format`; [exporter.py L290–308](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L290-L308) `Worksheet.apply_style`; [exporter.py L139–146](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L139-L146) `Worksheet`; [exporter.py L113–125](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/exporter.py#L113-L125) `Worksheet`

---

<a id="i-gstr3b-isd-388"></a>

### I-GSTR3B-ISD-388 · Fill every duplicate tax row with the full head amount

`calculation` · trigger `validate` · applies to ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence medium

The controller gives each tax row the whole calculated amount of its tax type. Two or more rows carrying the same tax type are not merged or refused by the account check, so each of them receives the full amount. At posting each of those rows produces its own input tax entry, and the single provisional entry totals them all. The credit moved through the ledger then exceeds `total_tax`.

**Conditions**

- The invoice follows the regular tax path and the tax table holds the same input account, or the same tax type, more than once.

**Porting notes**

- A re-implementation should decide whether to reproduce this or to refuse duplicate tax types.

**Open questions**

- It is not established whether this is intended.

**Evidence** [isd_controller.py L371–380](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L371-L380) `ISDController.set_tax_accounts`; [isd_controller.py L397–416](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L397-L416) `ISDController.set_tax_totals`; [isd_controller.py L339–343](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L339-L343) `ISDController.validate_gst_tax_rows`; [isd_controller.py L567–581](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L567-L581) `ISDController.add_tax_gl_entries`; [isd_controller.py L449–449](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L449-L449) `ISDController.set_provisional_values`

---

<a id="i-gstr3b-isd-389"></a>

### I-GSTR3B-ISD-389 · Abort the ITC-04 export when an original challan has no date

`validation` · trigger `called-by:process_table_5a_data` · applies to Stock Entry, Subcontracting Receipt · India-specific · confidence high

The Table 5A conversion skips only rows with an empty original challan number. A row that has a number but no original challan date is still formatted, and formatting the empty date fails, so the whole export stops with a technical error. The date is found only for references of type Stock Entry or Subcontracting Receipt whose target exists.

**Conditions**

- A receipt row carries an original challan number whose date lookup returns nothing.

**Refused when**

- The export fails when the original challan date is empty.

**Evidence** [itc_04_export.py L150–158](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_export.py#L150-L158) `process_table_5a_data`; [itc_04_data.py L224–232](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_data.py#L224-L232) `ITC04Query.get_challan_date_query`; [data.py L675–679](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L675-L679) `get_date_str`

---

<a id="i-gstr3b-isd-390"></a>

### I-GSTR3B-ISD-390 · Use different years to read and to store branch turnover

`data-model` · trigger `called-by:get_isd_autofill_values, on_submit and api:india_compliance.gst_india.utils.isd.bulk_create_isd_distribution_invoices` · applies to ISD Distribution Invoice, Turnover Record · India-specific · confidence high

Turnover is read and written for the financial year preceding a given date, but the date differs by path. Form autofill and submission use the distribution posting date (`posting_date`). Bulk creation queues the purchase invoice posting date instead. A distribution in a later financial year than its purchase invoice therefore stores bulk turnover one year earlier than the year the screens read.

**Conditions**

- Branch turnover is looked up or saved.

**Evidence** [isd.py L346–348](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L346-L348) `_resolve_recipient_branch_turnover`; [isd.py L524–524](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L524-L524) `bulk_create_isd_distribution_invoices`; [isd_distribution_invoice.py L56–62](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L56-L62) `ISDDistributionInvoice.on_submit`; [isd.py L575–581](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L575-L581) `_upsert_turnover_records`

---

<a id="i-gstr3b-isd-391"></a>

### I-GSTR3B-ISD-391 · Refuse deletion while cancelled repost entries refer to the invoice

`validation` · trigger `on_trash` · applies to ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

Deleting an ISD invoice first looks for rows of Repost Payment Ledger Items and Repost Accounting Ledger Items that name this voucher and are cancelled. If any exist, deletion is refused and the user is told to delete those repost entries first. Otherwise the matching rows are removed from their repost documents, which are saved with permission checks bypassed.

**Conditions**

- An ISD invoice is being deleted.

**Refused when**

- Deletion is refused while a cancelled repost entry refers to the invoice.

**Evidence** [isd_controller.py L457–458](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L457-L458) `ISDController.on_trash`; [accounts_controller.py L547–568](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L547-L568) `AccountsController._remove_references_in_repost_doctypes`; [accounts_controller.py L585–596](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L585-L596) `AccountsController._remove_references_in_repost_doctypes`

---

<a id="i-gstr3b-isd-392"></a>

### I-GSTR3B-ISD-392 · Confirm an ITC-04 download that skips receipts

`integration` · trigger `client, on the report action that calls api:india_compliance.gst_india.utils.itc_04.itc_04_export.download_itc_04_json` · applies to GST Job Work Stock Movement · India-specific · confidence high

The report sends its current filters to the export method. When the response carries `has_invalid_data`, the browser asks the user to confirm before downloading, because Table 5A entries without an original challan number were skipped. Otherwise it downloads the returned data at once. The server method does not check that `company_gstin` was supplied, and uses whatever value it receives in the return data and the file name. The package and permission are described by [I-GSTR3B-ISD-255](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-255).

**Conditions**

- The user starts the JSON export from the report.

**Evidence** [gst_job_work_stock_movement.js L73–90](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_job_work_stock_movement/gst_job_work_stock_movement.js#L73-L90) `<module>`; [itc_04_export.py L24–40](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_export.py#L24-L40) `download_itc_04_json`

---

<a id="i-gstr3b-isd-393"></a>

### I-GSTR3B-ISD-393 · Return nothing from recipient autofill outside the party chain

`defaulting` · trigger `api:india_compliance.gst_india.utils.isd.get_isd_autofill_values` · applies to ISD Recipient Invoice, ISD Distribution Invoice · India-specific · confidence high

A changed field outside company, party mode, party type and party leaves the account, addresses and party fields untouched. A distribution invoice still gets a branch turnover in the reply, while a recipient invoice gets an empty reply. The browser makes no request without a company, and ignores an empty reply. The access rules of the endpoint are described by [I-GSTR3B-ISD-112](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-112).

**Conditions**

- The autofill endpoint is called.

**Refused when**

- A document type other than the two ISD invoice types is refused.

**Evidence** [isd.py L354–355](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L354-L355) `get_isd_autofill_values`; [isd.py L368–386](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L368-L386) `get_isd_autofill_values`; [isd.py L260–260](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L260-L260) `<module>`; [isd.js L536–557](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L536-L557) `<module>`

---

<a id="i-gstr3b-isd-394"></a>

### I-GSTR3B-ISD-394 · Prefill the bulk dialog from company addresses only

`defaulting` · trigger `client, calling api:india_compliance.gst_india.utils.isd.get_distribution_addresses` · applies to ISD Distribution Invoice, Address · India-specific · confidence high

The bulk dialog's prefill always asks for addresses of the purchase invoice's company, with party type Company, even when party mode is ticked. The server refuses a lookup that lacks a party type or a party. The query, its turnover join and its permission checks are described by [I-GSTR3B-ISD-117](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-117) and [I-GSTR3B-ISD-118](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-118).

**Conditions**

- The dialog opens or its posting date changes.

**Refused when**

- A lookup without both party type and party is refused.

**Evidence** [isd.js L316–323](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L316-L323) `<module>`; [isd.py L396–397](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L396-L397) `get_distribution_addresses`

---

<a id="i-gstr3b-isd-395"></a>

### I-GSTR3B-ISD-395 · Gate and balance the voucher batch before writing it

`posting` · trigger `on_submit` · applies to Bill of Entry, ISD Distribution Invoice, ISD Recipient Invoice · confidence high

Before writing the general ledger rows of a customs or ISD voucher, `save_entries` checks the batch. Company debit and credit are rounded to ledger precision and summed as debit less credit. An absolute difference above the allowance, which is 0.5 of company currency for these voucher types, refuses submission. A difference within the allowance but of at least one precision unit is absorbed into a round-off row, and the totals are tested again. The company freeze date and period closing restrictions are then applied to the first row's posting date, each row's accounting dimensions are checked against the allowed values, and each row is submitted and followed by expense budget validation. The details are in [E-ACC-GL-067](/kb/rules/e-acc-gl-1/#e-acc-gl-067), [E-ACC-GL-071](/kb/rules/e-acc-gl-1/#e-acc-gl-071) to [E-ACC-GL-079](/kb/rules/e-acc-gl-1/#e-acc-gl-079), [E-ACC-GL-085](/kb/rules/e-acc-gl-1/#e-acc-gl-085) to [E-ACC-GL-087](/kb/rules/e-acc-gl-1/#e-acc-gl-087) and [E-ACC-GL-034](/kb/rules/e-acc-gl-1/#e-acc-gl-034).

**Conditions**

- More than one row remains after processing the batch ([I-GSTR3B-ISD-365](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-365)).

**Steps**

1. Measure the imbalance, refuse it or add the round-off row, and test the totals again.
2. Apply the freeze date and period closing checks.
3. Check the allowed dimensions, submit each row and validate the expense budget.

**Refused when**

- The company debit and credit totals differ by more than the allowance before correction.
- The totals still differ by more than the allowance after the correction.

**Edge cases**

- The round-off account and cost center come from the company and the voucher; their refusals are in [E-ACC-GL-074](/kb/rules/e-acc-gl-1/#e-acc-gl-074).

**Porting notes**

- A replacement ledger must keep the gates ahead of the first row write.

**Formula**

allowance = 0.5; round-off row when 1 / 10^precision &lt;= abs(total debit − total credit) &lt;= allowance

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Round-off account when credits exceed debits | Round-off account when debits exceed credits | The company-currency imbalance within the allowance | Cancellation swaps the round-off row with the other rows. |

**Evidence** [isd_controller.py L467–472](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L467-L472) `ISDController.make_gl_entries`; [bill_of_entry.py L82–86](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L82-L86) `BillofEntry.on_submit`; [general_ledger.py L444–459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L444-L459) `save_entries`; [general_ledger.py L462–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L462-L480) `make_entry`; [general_ledger.py L510–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L510-L540) `process_debit_credit_difference`; [general_ledger.py L567–573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L567-L573) `get_debit_credit_allowance`

---
