---
title: "I-GSTR1: rules 001 to 121"
description: "Rule catalogue for GSTR-1: data, sections, books mapping, filing and logs, part 1 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 3 for [GSTR-1: data, sections, books mapping, filing and logs](/kb/india-gst/i-gstr1/). Source: `resilient-tech/india-compliance` at `e5fa88154747`.

<a id="i-gstr1-001"></a>

### I-GSTR1-001 · Select sales items for the books

`report` · trigger `called-by:GSTR1Invoices.get_invoices_for_item_wise_summary (books generation, GST Sales Register, HSN-wise report), GSTR3BOutwardInvoices.get_outward_invoices, get_turnover_from_sales_invoices` · applies to Sales Invoice, GSTR-1 · India-specific · confidence high

The books query joins each Sales Invoice to its items and optionally to its original invoice and grouped refund taxes. It returns quantity, HSN, unit, buyer and seller details, invoice number and date, supply, note, reverse charge, export and shipping fields and GST treatment. Null item codes use item names, null supply and operator identifiers become empty strings and null treatment becomes `Not Defined`. Additional invoice and item columns are appended on request. Results descend by posting date, invoice name and item code.

**Conditions**

- The invoice has `docstatus` equal to 1 and `is_out_of_scope_of_gst` equal to 0.
- The item parent matches the invoice name.

**Edge cases**

- Invoices marked as opening entries are not excluded from these sales figures.
- Draft and cancelled invoices are excluded, so a cancelled invoice leaves the figures and an amendment enters once submitted.
- An invoice without item rows does not appear.

**Porting notes**

- Rows tied on all sort keys have no further ordering guarantee.

**Evidence** [gstr_1_data.py L73–79](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L73-L79) `GSTR1Query.__init__`; [gstr_1_data.py L81–114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L81-L114) `GSTR1Query.get_base_query`; [gstr_1_data.py L139–162](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L139-L162) `GSTR1Query.get_base_query`; [gstr_1_data.py L524–526](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L524-L526) `GSTR1Invoices.get_invoices_for_item_wise_summary`; [gstr3b_outward_data.py L141–143](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L141-L143) `GSTR3BOutwardInvoices.get_outward_invoices`; [turnover_record.py L125–132](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.py#L125-L132) `get_turnover_from_sales_invoices`

---

<a id="i-gstr1-002"></a>

### I-GSTR1-002 · Restrict books to the requested company and dates

`report` · trigger `called-by:GSTR1Query.get_base_query` · applies to Sales Invoice, GSTR-1 · India-specific · confidence high

The sales query applies each supplied company and company GSTIN as an equality filter. The date part of the posting date must fall on or after the parsed start and on or before the parsed end. Missing filters leave their respective dimensions unrestricted.

**Conditions**

- Each of `company`, `company_gstin`, `from_date` and `to_date` is tested independently for truth.

**Edge cases**

- No company address filter is applied to the sales item query, even when the caller passes one in its filters.
- For a quarterly filer at the quarter-closing month the books caller passes a range starting two months earlier, so the query covers the whole quarter.

**Evidence** [gstr_1_data.py L164–177](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L164-L177) `GSTR1Query.get_query_with_common_filters`; [gstr_1.py L504–513](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L504-L513) `get_gstr_1_from_and_to_date`

---

<a id="i-gstr1-003"></a>

### I-GSTR1-003 · Compute unrounded item values

`calculation` · trigger `called-by:GSTR1Query.get_base_query` · applies to Sales Invoice, GSTR-1 · India-specific · confidence high

For each eligible sales item the query adds the three GST rates and combines ad valorem and non-ad valorem cess. It adds both cess components and the three GST amounts to taxable value without currency conversion or rounding at this stage.

**Conditions**

- The invoice is submitted and within GST scope.

**Formula**

Rate = `cgst_rate` + `sgst_rate` + `igst_rate`. Tax = `cgst_amount` + `sgst_amount` + `igst_amount` + `cess_amount` + `cess_non_advol_amount`. Gross = `taxable_value` + tax.

**Evidence** [gstr_1_data.py L81–94](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L81-L94) `GSTR1Query.get_base_query`; [gstr_1_data.py L115–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L115-L140) `GSTR1Query.get_base_query`

**Tests cited** `TestGSTR1BooksData.test_b2b_regular_transaction`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-004"></a>

### I-GSTR1-004 · Deduct refund taxes from comparison totals

`calculation` · trigger `called-by:GSTR1Query.get_base_query` · applies to Sales Invoice, GSTR-1 · India-specific · confidence high

Sum base tax after discount by parent for GST refund types derived from central, state, integrated, cess and non-ad valorem cess account fields. For both the current invoice and the linked original, use its own nonzero base rounded total or otherwise base grand total. Subtract the current invoice’s joined refund sum from each, even for the linked original.

**Conditions**

- Only rows whose `gst_tax_type` belongs to `GST_REFUND_TAX_TYPES` contribute.
- The original is joined by `return_against`.

**Edge cases**

- An absent original can therefore produce a nonzero negative comparison total.
- Both totals are read from the base-currency fields, so the large-consumer test works on company-currency amounts.

**Formula**

Comparison total = chosen base total with null treated as zero minus `refund_amount` with null treated as zero.

**Evidence** [gstr_1_data.py L81–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L81-L92) `GSTR1Query.get_base_query`; [gstr_1_data.py L149–150](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L149-L150) `GSTR1Query.get_base_query`; [gstr_1_data.py L179–188](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L179-L188) `GSTR1Query.get_taxes_query`; [gstr_1_data.py L190–205](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L190-L205) `GSTR1Query.select_totals`; [__init__.py L15–27](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L27) `<module>`

---

<a id="i-gstr1-005"></a>

### I-GSTR1-005 · Convert and round return amounts

`calculation` · trigger `called-by:money` · applies to Sales Invoice, GSTR-1 · India-specific · confidence high

The money helper uses floating point conversion at two decimal places. Conversion removes commas from strings, returns zero on null or conversion failure, and rounds only if precision is supplied. In-place rounding skips absent fields, nulls, empty strings, empty objects and empty lists. Row and column sums substitute zero for false values and round once after adding.

**Conditions**

- Field rounding acts on nonblank selected values. The rounding method is consulted for explicit precision.

**Settings**

- System Settings `rounding_method` selects banker's, legacy banker's or commercial rounding, with legacy as fallback.

**Refused when**

- An unrecognised rounding method propagates an error identifying the unsupported method.

**Formula**

Money = `flt` of the value at precision 2.

**Evidence** [_shared.py L122–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L122-L124) `money`; [_shared.py L127–132](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L127-L132) `round_money`; [_shared.py L135–137](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L135-L137) `sum_money`; [_shared.py L140–142](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L140-L142) `sum_column`; [steps.py L47–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L47-L52) `convert`; [steps.py L125–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L125-L126) `is_blank`; [data.py L1123–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1163) `flt`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`

**Tests cited** `TestMoney.test_writing_rounds`, `TestBlanksFromThePortal.test_a_null_amount_is_not_turned_into_a_zero`, `TestTotalsStayExact.test_totalling_rows_is_exact`

---

<a id="i-gstr1-006"></a>

### I-GSTR1-006 · Resolve floating point rounding ties

`calculation` · trigger `called-by:money` · applies to Sales Invoice, GSTR-1 · India-specific · confidence high

Legacy rounding scales by the decimal multiplier and rounds to eight decimals. Exact halves go to the even integer at zero precision and toward positive infinity otherwise. Modern banker's rounding scales the magnitude, rounds to twelve decimals and takes the even neighbour when the fraction differs from half by less than epsilon and epsilon is below half. Both use nearest integer otherwise and reverse the scaling, restoring sign for the magnitude method. Commercial rounding shifts one floating point spacing away from zero before rounding to precision, except that finite inputs with spacing at least a quarter of the rounding step use exact decimal quantization with ties away from zero.

**Conditions**

- The selected `rounding_method` controls the branch. Modern and commercial rounding return zero directly for zero, and modern rounding also exits if scaling rounds to zero.

**Settings**

- System Settings `rounding_method` defaults to legacy banker's rounding.

**Formula**

Multiplier = 10 to the power of precision. Modern epsilon = 2 raised to the base-two logarithm of the scaled magnitude minus 52. Commercial step = reciprocal of multiplier.

**Evidence** [_shared.py L122–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L122-L124) `money`; [data.py L1263–1279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1263-L1279) `_bankers_rounding_legacy`; [data.py L1282–1313](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1313) `_round_away_from_zero`; [data.py L1316–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1316-L1337) `_bankers_rounding`; [data.py L1242–1255](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1255) `rounded`

---

<a id="i-gstr1-007"></a>

### I-GSTR1-007 · Allocate a signed rounded total in row order

`calculation` · trigger `called-by:GSTR1Invoices.settle_amounts` · applies to Sales Invoice, GSTR-1 · India-specific · confidence high

Find the last nonzero weight, using the final position if all weights are zero. Accumulate signed weights in order and round each cumulative value to two places until that position, where the supplied total takes precedence. Give each row the rounded difference from the previous cumulative target, starting at zero. Give trailing rows zero.

**Conditions**

- Weights are consumed in their original order, including negative and zero weights.

**Steps**

1. Find the last nonzero weight, using the final position if all weights are zero.
2. Accumulate signed weights in order and round each cumulative value to two places until that position, where the supplied total takes precedence.
3. Give each row the rounded difference from the previous cumulative target, starting at zero. Give trailing rows zero.

**Edge cases**

- An empty list yields no pieces. An all-zero nonempty list assigns the total to its final row.

**Formula**

Piece = money of current target minus preceding target, with the difference rounded as a whole.

**Evidence** [_shared.py L145–164](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L145-L164) `split`; [_shared.py L122–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L122-L124) `money`

**Tests cited** `TestSplit.test_pieces_add_back_to_the_total`, `TestSplit.test_no_piece_carries_everyone_elses_rounding`, `TestSplit.test_one_piece_takes_the_whole_total`, `TestSplit.test_credit_notes_share_out_a_negative_total`, `TestSplit.test_a_zero_weight_gets_nothing_and_the_total_still_holds`, `TestSplit.test_total_is_honoured_even_when_it_disagrees_with_the_weights`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-008"></a>

### I-GSTR1-008 · Settle amounts separately per invoice and rate

`calculation` · trigger `called-by:GSTR1Invoices.get_invoices_for_item_wise_summary` · applies to Sales Invoice, GSTR-1 · India-specific · confidence high

Run the item query and group rows by invoice number and floating GST rate. For each group settle taxable value, integrated, central and state tax and combined cess independently using [I-GSTR1-007](/kb/rules/i-gstr1-1/#i-gstr1-007). Replace missing or false weights with zero and write the pieces back to the same rows. Retain the signed sum of rounding losses per field as `rounding_difference`.

**Conditions**

- Rows share a pool only when both `invoice_no` and converted `gst_rate` match.

**Steps**

1. Run the item query and group rows by invoice number and floating GST rate.
2. For each group settle taxable value, integrated, central and state tax and combined cess independently using [I-GSTR1-007](/kb/rules/i-gstr1-1/#i-gstr1-007). Replace missing or false weights with zero and write the pieces back to the same rows.
3. Retain the signed sum of rounding losses per field as `rounding_difference`.

**Edge cases**

- Different treatments at the same rate share the pool. A credit can keep negative pieces.

**Porting notes**

- Which row absorbs a rounding remainder follows the row order of the query, which is descending by posting date, invoice and item code; keep that order to reproduce row-level figures.

**Formula**

Target = `flt` of the raw sum at precision 2. Loss per field = sum of raw sums minus their targets.

**Evidence** [gstr_1_data.py L524–529](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L524-L529) `GSTR1Invoices.get_invoices_for_item_wise_summary`; [gstr_1_data.py L470–495](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L470-L495) `GSTR1Invoices.settle_amounts`; [gstr_1_data.py L437–443](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L437-L443) `<module>`; [_shared.py L145–164](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L145-L164) `split`; [_shared.py L122–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L122-L124) `money`; [gstr_1_data.py L141–146](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L141-L146) `GSTR1Query.get_base_query`

**Tests cited** `TestSettleAmounts.test_rows_add_back_to_the_rate_total`, `TestSettleAmounts.test_the_same_rows_add_up_the_same_grouped_any_other_way`, `TestSettleAmounts.test_nil_buckets_still_add_up_settled_as_one_pool`, `TestSettleAmounts.test_each_rate_of_an_invoice_settles_on_its_own`, `TestSettleAmounts.test_no_row_carries_everyone_elses_rounding`, `TestSettleAmounts.test_credit_notes_settle_while_staying_negative`

---

<a id="i-gstr1-009"></a>

### I-GSTR1-009 · Rebuild settled tax and gross amounts

`calculation` · trigger `called-by:GSTR1Invoices.settle_amounts` · applies to Sales Invoice, GSTR-1 · India-specific · confidence high

After allocation each item receives a new tax total from all settled amount fields except taxable value. Gross then uses that rounded tax total. Missing or false amounts contribute zero.

**Conditions**

- The allocation pass has finished.

**Formula**

`total_tax` = sum of settled GST and cess rounded to 2 decimals. `total_amount` = sum of taxable value and `total_tax` rounded to 2 decimals.

**Evidence** [gstr_1_data.py L496–502](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L496-L502) `GSTR1Invoices.settle_amounts`; [gstr_1_data.py L437–443](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L437-L443) `<module>`

**Tests cited** `TestSettleAmounts.test_tax_survives_on_a_row_whose_taxable_value_rounds_away`

---

<a id="i-gstr1-010"></a>

### I-GSTR1-010 · Combine settled items for the HSN query

`calculation` · trigger `called-by:GSTR1Invoices.get_invoices_for_hsn_wise_summary (GST Sales Register, summary by HSN)` · applies to Sales Invoice, GSTR-1 · India-specific · confidence high

Group settled items by invoice number, HSN code, rate, GST treatment and unit, using the values as they stand on the rows. Keep the first row for each key in encounter order and add every later match into it: quantity, taxable value, the three GST amounts, combined cess, total tax and gross, counting missing or false values as zero. All other columns keep the first row's values.

**Conditions**

- All five key fields must match to merge rows.

**Edge cases**

- The separate `cess_amount` and `cess_non_advol_amount` columns are not added up, so on a merged row they still show the first item's figures while `total_cess_amount` is the sum.
- Grouping happens before unit normalisation, so two source units that later map to the same GST unit stay on separate rows.

**Formula**

New quantity = running quantity plus next quantity rounded together to 9 places. Each monetary sum is rounded to 2 places after every addition.

**Evidence** [gstr_1_data.py L531–557](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L531-L557) `GSTR1Invoices.get_invoices_for_hsn_wise_summary`; [_shared.py L122–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L122-L124) `money`; [gstr_1_data.py L120–122](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L120-L122) `GSTR1Query.get_base_query`; [gst_sales_register.py L38–39](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.py#L38-L39) `get_data`; [gst_sales_register.py L49–51](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.py#L49-L51) `get_data`

**Tests cited** `TestSettleAmounts.test_the_same_rows_add_up_the_same_grouped_any_other_way`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-011"></a>

### I-GSTR1-011 · Isolate cached category decisions

`automation` · trigger `called-by:GSTR1Invoices.process_invoices` · applies to Sales Invoice, GSTR-1 · India-specific · confidence high

Before classifying each row, clear the condition cache. Each decorated test reuses the result under its function name if that value is not null, including false. Otherwise the test runs and replaces that entry.

**Conditions**

- The cache is reset in both batch processing and category filtering.

**Porting notes**

- A caller testing unrelated rows directly must isolate this mutable cache.

**Evidence** [gstr_1_data.py L208–217](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L208-L217) `cache_invoice_condition`; [gstr_1_data.py L209–215](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L209-L215) `cache_invoice_condition.wrapped`; [gstr_1_data.py L445–455](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L445-L455) `GSTR1Invoices.process_invoices`; [gstr_1_data.py L559–566](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L559-L566) `GSTR1Invoices.get_filtered_invoices`

---

<a id="i-gstr1-012"></a>

### I-GSTR1-012 · Establish buyer, geography and treatment predicates

`validation` · trigger `called-by:GSTR1Invoices.process_invoices` · applies to Sales Invoice, GSTR-1 · India-specific · confidence high

An export requires both the overseas GST category and place of supply `96-Other Countries`. A registered buyer for classification requires a billing GSTIN and a nonexport. Interstate treatment requires a present place of supply whose first two characters differ from the seller GSTIN prefix. Either a return or a debit flag denotes a note. The special treatment predicate accepts nil-rated, exempted or non-GST items only outside exports, and operator reverse charge requires both an operator GSTIN and reverse charge.

**Conditions**

- The comparisons use `gst_category`, `place_of_supply` and `gst_treatment` as stored. Missing place of supply fails the interstate test.

**Edge cases**

- An invoice whose GST category is Overseas but whose place of supply is not `96-Other Countries` is not an export here; it is classified as a registered or unregistered domestic supply according to its billing GSTIN.
- A treatment of `Not Defined`, like any value other than the three named ones, counts as taxable.

**Evidence** [gstr_1_data.py L222–223](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L222-L223) `GSTR1Conditions.is_nil_rated`; [gstr_1_data.py L226–227](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L226-L227) `GSTR1Conditions.is_exempted`; [gstr_1_data.py L230–231](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L230-L231) `GSTR1Conditions.is_non_gst`; [gstr_1_data.py L234–237](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L234-L237) `GSTR1Conditions.is_nil_rated_exempted_or_non_gst`; [gstr_1_data.py L240–241](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L240-L241) `GSTR1Conditions.is_cn_dn`; [gstr_1_data.py L244–245](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L244-L245) `GSTR1Conditions.is_ecom_rcm`; [gstr_1_data.py L248–249](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L248-L249) `GSTR1Conditions.has_gstin_and_is_not_export`; [gstr_1_data.py L252–253](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L252-L253) `GSTR1Conditions.is_export`; [gstr_1_data.py L256–261](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L256-L261) `GSTR1Conditions.is_inter_state`; [gstr_1_data.py L114–114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L114-L114) `GSTR1Query.get_base_query`

**Tests cited** `TestGSTR1BooksData.test_b2cs_overseas_intra_state_credit_note`, `TestGSTR1BooksData.test_transaction_split_b2b_nil`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-013"></a>

### I-GSTR1-013 · Test large consumer supplies and linked notes

`calculation` · trigger `called-by:GSTR1Conditions.is_b2cl_inv` · applies to Sales Invoice, GSTR-1 · India-specific · confidence high

Parse string posting dates and use the first inclusive upper date that matches. The limit is 250,000 (`2_50_000`) through July 31 of 2024 and 100,000 (`1_00_000`) thereafter, retaining the last limit beyond March 31 of 2099. The ordinary invoice test uses its absolute total. The note test uses the greater absolute current or original total when linked, otherwise the absolute current total.

**Conditions**

- The supply must be interstate and the amount must strictly exceed the limit at the posting date.
- The original enters only when `return_against` is populated.

**Edge cases**

- Equality fails both size tests.
- A credit or debit note uses its own posting date to pick the limit, not the date of the original invoice.

**Formula**

Large = interstate and absolute comparison amount greater than `get_b2c_limit` at `posting_date`.

**Evidence** [__init__.py L27–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/__init__.py#L27-L30) `<module>`; [__init__.py L33–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/__init__.py#L33-L41) `get_b2c_limit`; [gstr_1_data.py L264–271](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L264-L271) `GSTR1Conditions.is_b2cl_cn_dn`; [gstr_1_data.py L274–277](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L274-L277) `GSTR1Conditions.is_b2cl_inv`; [gstr_1_data.py L256–261](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L256-L261) `GSTR1Conditions.is_inter_state`

**Tests cited** `TestGSTR1BooksData.test_b2cl_transaction`, `TestGSTR1BooksData.test_cdnur_credit_note_not_double_counted_in_b2cs`, `TestGSTR1BooksData.test_b2cs_credit_note_below_b2cl_limit_stays_in_b2cs`, `TestGSTR1BooksData.test_cdnur_full_value_b2cl_credit_note`, `TestGSTR1BooksData.test_cdnur_debit_note`

---

<a id="i-gstr1-014"></a>

### I-GSTR1-014 · Choose the first primary category and attach operator classification

`defaulting` · trigger `called-by:GSTR1Invoices.process_invoices` · applies to Sales Invoice, GSTR-1 · India-specific · confidence high

Unless an invoice subcategory is already present, test operator reverse charge, registered invoices, large consumer invoices, exports, other consumer sales, nil or exempt sales, registered notes, unregistered notes and operator sales in that order. Stop at the first match and run its configured subtype setter if present. The operator reverse charge category has no subtype setter. Independently fill a missing operator supply type with `SUPECOM_9_5` for reverse charge or `SUPECOM_52` otherwise.

**Conditions**

- Primary assignment requires a false `invoice_sub_category`. Operator assignment requires `ecommerce_gstin` and no `ecommerce_supply_type`.

**Edge cases**

- Each item row is classified on its own, so one invoice can be split across several sections, for example a nil-rated line into the nil section and a taxable line into the registered section.

**Evidence** [gstr_1_data.py L504–510](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L504-L510) `GSTR1Invoices.assign_categories`; [gstr_1_data.py L512–516](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L512-L516) `GSTR1Invoices.set_invoice_category`; [gstr_1_data.py L518–522](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L518-L522) `GSTR1Invoices.set_invoice_sub_category_and_type`; [gstr_1_data.py L32–69](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L32-L69) `<module>`; [gstr_1_data.py L244–245](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L244-L245) `GSTR1Conditions.is_ecom_rcm`; [gstr_1_data.py L339–340](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L339-L340) `GSTR1CategoryConditions.is_ecommerce_sales_invoice`; [gstr_1_data.py L392–397](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L392-L397) `GSTR1Subcategory.set_for_ecommerce_supply_type`; [gstr1.py L43–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L43-L44) `<module>`

**Tests cited** `TestGSTR1BooksData.test_ecommerce_invoices_aggregate_under_supecom`, `TestGSTR1BooksData.test_9_5_reported_only_in_supecom`, `TestGSTR1BooksData.test_52_reported_in_both_primary_and_supecom`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-015"></a>

### I-GSTR1-015 · Classify registered sales and notes

`defaulting` · trigger `called-by:GSTR1Invoices.process_invoices` · applies to Sales Invoice, GSTR-1 · India-specific · confidence high

A registered, non-export sale goes to the B2B category and a registered credit or debit note to CDNR. The invoice type and subtype are chosen in this order. A Deemed Export customer category gives type `Deemed Exp` and subtype `Deemed Exports`. A SEZ category gives, with the export-with-GST flag set, type `SEZ supplies with payment` and subtype `SEZ With Payment of Tax`, otherwise `SEZ supplies without payment` and `SEZ Without Payment of Tax`. All other cases get type `Regular B2B`, with subtype `B2B Reverse Charge` when the reverse charge flag is set and `B2B Regular` when not. A registered note keeps the chosen type, but its subtype is then replaced by `Credit/Debit Notes (Registered)`.

**Conditions**

- Exclude operator reverse charge and nil-rated, exempted or non-GST nonexports. A billing GSTIN is required outside exports. The note predicate distinguishes the two branches.

**Edge cases**

- A reverse-charge Deemed Export or SEZ invoice stays in its Deemed Export or SEZ subtype, not the reverse-charge one.
- A SEZ or Deemed Export customer without a billing GSTIN fails the registered test and is classified as an unregistered supply.

**Evidence** [gstr_1_data.py L286–292](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L286-L292) `GSTR1CategoryConditions.is_b2b_invoice`; [gstr_1_data.py L322–328](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L322-L328) `GSTR1CategoryConditions.is_cdnr_invoice`; [gstr_1_data.py L344–345](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L344-L345) `GSTR1Subcategory.set_for_b2b`; [gstr_1_data.py L375–377](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L375-L377) `GSTR1Subcategory.set_for_cdnr`; [gstr_1_data.py L399–419](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L399-L419) `GSTR1Subcategory._set_invoice_type_for_b2b_and_cdnr`; [gstr1.py L262–266](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L262-L266) `B2BInvoiceType`; [gstr1.py L25–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L25-L29) `SubCategory`; [gstr1.py L35–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L35-L35) `SubCategory`

**Tests cited** `TestGSTR1BooksData.test_b2b_regular_transaction`, `TestGSTR1BooksData.test_b2b_regular_transaction_with_gst_inclusive_price`, `TestGSTR1BooksData.test_b2b_rcm_transaction`, `TestGSTR1BooksData.test_sez_without_tax`, `TestGSTR1BooksData.test_sez_with_tax`, `TestGSTR1BooksData.test_deemed_export_transaction`

**Audit** round 1 (before the re-read): incomplete

---

<a id="i-gstr1-016"></a>

### I-GSTR1-016 · Classify export invoices

`defaulting` · trigger `called-by:GSTR1Invoices.process_invoices` · applies to Sales Invoice, GSTR-1 · India-specific · confidence high

Overseas invoices supplied to 96-Other Countries receive `EXPWP` with type WPAY when `is_export_with_gst` is true, otherwise `EXPWOP` with type WOPAY. The nonexport treatment exclusion does not disqualify exports.

**Conditions**

- The row must be an export, outside operator reverse charge, and neither a credit nor a debit note.

**Evidence** [gstr_1_data.py L294–300](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L294-L300) `GSTR1CategoryConditions.is_export_invoice`; [gstr_1_data.py L351–358](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L351-L358) `GSTR1Subcategory.set_for_exports`; [gstr_1_data.py L252–253](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L252-L253) `GSTR1Conditions.is_export`; [gstr_1_data.py L234–237](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L234-L237) `GSTR1Conditions.is_nil_rated_exempted_or_non_gst`

**Tests cited** `TestGSTR1BooksData.test_export_without_tax`, `TestGSTR1BooksData.test_export_with_tax`

---

<a id="i-gstr1-017"></a>

### I-GSTR1-017 · Separate large and other consumer sales

`defaulting` · trigger `called-by:GSTR1Invoices.process_invoices` · applies to Sales Invoice, GSTR-1 · India-specific · confidence high

Large consumer invoices require a non-note passing the ordinary size test. Other consumer sales require both size tests in [I-GSTR1-013](/kb/rules/i-gstr1-1/#i-gstr1-013) to fail and can include notes. Each setter assigns its matching consumer subcategory without supplying a separate invoice type.

**Conditions**

- Neither branch accepts operator reverse charge, nil-rated, exempt or non-GST nonexports, registered buyers or exports.

**Edge cases**

- Credit and debit notes to unregistered domestic buyers that are not large are reported in the other-consumer section, where their negative amounts net against sales.
- Large consumer rows get no invoice type from the classification, so their records carry none.

**Evidence** [gstr_1_data.py L302–310](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L302-L310) `GSTR1CategoryConditions.is_b2cl_invoice`; [gstr_1_data.py L312–320](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L312-L320) `GSTR1CategoryConditions.is_b2cs_invoice`; [gstr_1_data.py L347–349](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L347-L349) `GSTR1Subcategory.set_for_b2cl`; [gstr_1_data.py L360–362](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L360-L362) `GSTR1Subcategory.set_for_b2cs`; [gstr_1_data.py L264–271](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L264-L271) `GSTR1Conditions.is_b2cl_cn_dn`; [gstr_1_data.py L274–277](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L274-L277) `GSTR1Conditions.is_b2cl_inv`; [gstr_1_data.py L93–114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L93-L114) `GSTR1Query.get_base_query`

**Tests cited** `TestGSTR1BooksData.test_b2cl_transaction`, `TestGSTR1BooksData.test_b2cs_transaction`, `TestGSTR1BooksData.test_b2cs_overseas_intra_state_credit_note`, `TestGSTR1BooksData.test_cdnur_credit_note_not_double_counted_in_b2cs`, `TestGSTR1BooksData.test_b2cs_credit_note_below_b2cl_limit_stays_in_b2cs`

---

<a id="i-gstr1-018"></a>

### I-GSTR1-018 · Route unregistered and export notes

`defaulting` · trigger `called-by:GSTR1Invoices.process_invoices` · applies to Sales Invoice, GSTR-1 · India-specific · confidence high

A credit or debit note that does not have a registered non-export buyer goes to CDNUR when it is an export or passes the linked size test of [I-GSTR1-013](/kb/rules/i-gstr1-1/#i-gstr1-013). Export notes get type `EXPWP` when the export-with-GST flag is set and `EXPWOP` otherwise. Other qualifying notes get type `B2CL`. A smaller domestic unregistered note does not enter CDNUR and is classified as other consumer supply ([I-GSTR1-017](/kb/rules/i-gstr1-1/#i-gstr1-017)).

**Conditions**

- The note predicate must hold. Exclude operator reverse charge and nil, exempt or non-GST nonexports. Export type depends on `is_export_with_gst`.

**Evidence** [gstr_1_data.py L330–337](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L330-L337) `GSTR1CategoryConditions.is_cdnur_invoice`; [gstr_1_data.py L379–390](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L379-L390) `GSTR1Subcategory.set_for_cdnur`; [gstr_1_data.py L264–271](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L264-L271) `GSTR1Conditions.is_b2cl_cn_dn`; [gstr_1_data.py L312–320](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L312-L320) `GSTR1CategoryConditions.is_b2cs_invoice`

**Tests cited** `TestGSTR1BooksData.test_cdnur_transaction`, `TestGSTR1BooksData.test_cdnur_credit_note_not_double_counted_in_b2cs`, `TestGSTR1BooksData.test_cdnur_full_value_b2cl_credit_note`, `TestGSTR1BooksData.test_cdnur_debit_note`, `TestGSTR1BooksData.test_cdnur_export_credit_note_without_tax`

---

<a id="i-gstr1-019"></a>

### I-GSTR1-019 · Label nil, exempt and non-GST rows

`defaulting` · trigger `called-by:GSTR1Invoices.process_invoices` · applies to Sales Invoice, GSTR-1 · India-specific · confidence high

The nil category test looks only at the item treatment (nil-rated, exempted or non-GST) and excludes operator reverse charge; it has no export or note exclusion of its own, and it is tried before the two note categories. Export invoices are caught earlier by the export category, but export credit or debit notes and domestic notes on such items land in the nil category, not in CDNR or CDNUR. The invoice type is then built from two choices, inter-state or intra-state and registered or unregistered recipient, and the subtype is set to the single nil subcategory.

**Conditions**

- The treatment is nil-rated, exempted or non-GST. Registration requires a nonexport with billing GSTIN. Missing supply location counts as intrastate.

**Evidence** [gstr_1_data.py L281–284](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L281-L284) `GSTR1CategoryConditions.is_nil_rated_exempted_non_gst_invoice`; [gstr_1_data.py L364–373](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L364-L373) `GSTR1Subcategory.set_for_nil_exp_non_gst`; [gstr_1_data.py L248–249](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L248-L249) `GSTR1Conditions.has_gstin_and_is_not_export`; [gstr_1_data.py L256–261](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L256-L261) `GSTR1Conditions.is_inter_state`; [gstr_1_data.py L222–223](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L222-L223) `GSTR1Conditions.is_nil_rated`; [gstr_1_data.py L226–227](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L226-L227) `GSTR1Conditions.is_exempted`; [gstr_1_data.py L230–231](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L230-L231) `GSTR1Conditions.is_non_gst`; [gstr1.py L274–278](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L274-L278) `<module>`; [gstr_1_data.py L53–68](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L53-L68) `<module>`; [gstr_1_data.py L294–300](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L294-L300) `GSTR1CategoryConditions.is_export_invoice`

**Tests cited** `TestGSTR1BooksData.test_nil_exempt_transaction`, `TestGSTR1BooksData.test_transaction_split_b2b_nil`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-020"></a>

### I-GSTR1-020 · Date the split of HSN sections

`defaulting` · trigger `called-by:GSTR1Invoices.process_invoices (books generation, GST Sales Register, HSN-wise report, which passes its own checkbox value)` · applies to Sales Invoice, GSTR-1 · India-specific · confidence high

Use an explicit split choice when the caller gives one. Otherwise take the first day of the month named by `month_or_quarter` in the filter year when that filter is present, and else the `from_date`; a missing `from_date` is read as today. From May 1 of 2025 inclusive, lines of registered non-export buyers get `HSN_B2B` and all others `HSN_B2C`; before that date there is one HSN bucket. The choice applies to the whole run, not to each invoice date.

**Conditions**

- An operator reverse charge category bypasses HSN assignment. The default applies only to a null `bifurcate_hsn`.

**Edge cases**

- For a quarterly filer's closing month the date used is the first of that month, although the books cover the whole quarter, so earlier months of the quarter follow the closing month's choice.

**Open questions**

- How a quarter label such as a three-month range would parse in this date construction was not established.

**Evidence** [gstr_1_data.py L700–707](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L700-L707) `GSTR1Invoices.is_hsn_bifurcation_needed`; [__init__.py L23–25](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/__init__.py#L23-L25) `<module>`; [gstr_1_data.py L445–455](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L445-L455) `GSTR1Invoices.process_invoices`; [gstr_1_data.py L421–433](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L421-L433) `GSTR1Subcategory.set_hsn_sub_category`; [gstr_1_data.py L248–249](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L248-L249) `GSTR1Conditions.has_gstin_and_is_not_export`; [hsn_wise_summary_of_outward_supplies.py L139–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.py#L139-L140) `get_hsn_data`; [gstr_1.py L504–511](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L504-L511) `get_gstr_1_from_and_to_date`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

**Tests cited** `TestGSTR1BooksData.test_9_5_reported_only_in_supecom`, `TestGSTR1BooksData.test_hsn_summary_with_bifurcation`, `TestGSTR1BooksData.test_hsn_summary_without_bifurcation`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-021"></a>

### I-GSTR1-021 · Normalise service quantities and units

`defaulting` · trigger `called-by:GSTR1Invoices.process_invoices` · applies to Sales Invoice, GSTR-1 · India-specific · confidence high

An HSN beginning with 99 forces quantity to zero and unit to OTH-OTHERS. Otherwise cache each original unit’s conversion for the batch. The first matching configured unit supplies the trimmed text before the opening parenthesis. Failing that, uppercase the unit and accept a recognised code, then a matching description, then OTH. Join the selected code and mapped description with a hyphen.

**Conditions**

- The service override requires a present matching `gst_hsn_code`. Other units use cached results when available.

**Settings**

- GST Settings `gst_uom_map` takes precedence over built-in unit codes.

**Edge cases**

- A unit mapped in settings to a code that the built-in unit table does not list produces a label ending in the text None.
- A row with a null unit and no matching mapping row would fail when upper-casing it.

**Evidence** [gstr_1_data.py L445–468](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L445-L468) `GSTR1Invoices.process_invoices`; [__init__.py L1530–1530](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1530-L1530) `<module>`; [__init__.py L1020–1022](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1020-L1022) `get_full_gst_uom`; [__init__.py L1025–1037](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1025-L1037) `get_gst_uom`; [__init__.py L153–199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L153-L199) `<module>`

**Tests cited** `TestGSTR1BooksData.test_hsn_summary_with_bifurcation`, `TestGSTR1BooksData.test_hsn_summary_without_bifurcation`

---

<a id="i-gstr1-022"></a>

### I-GSTR1-022 · Select a category drill-down

`report` · trigger `called-by:GSTR1Invoices.get_filtered_invoices (GST Sales Register with an invoice category filter)` · applies to Sales Invoice, GSTR-1 · India-specific · confidence high

The drill-down applies only the requested category test to every row, clearing the condition cache first and ignoring the priority order of normal classification. A matching row gets that category and its subtype rule, and is kept when no subtype was asked for, or the asked value equals its subtype or its operator supply type. Afterwards the whole original list is processed as usual and only the kept rows are returned.

**Conditions**

- The caller supplies a recognised category. A failed predicate skips that invoice.

**Edge cases**

- An unrecognised category name is not handled and fails with a lookup error.
- The e-commerce category only sets the operator supply type, so the later processing assigns each kept row its primary category and subtype, and the rows show those.
- The nil category test has no export exclusion, so its drill-down also lists export invoice lines with nil-rated, exempted or non-GST treatment that normal classification puts under exports.
- Filtering by an operator supply type works only for the e-commerce category, because no other category test has set that value when it is compared.

**Porting notes**

- Rows outside the returned subset can also be mutated.

**Evidence** [gstr_1_data.py L559–583](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L559-L583) `GSTR1Invoices.get_filtered_invoices`; [gstr_1_data.py L518–522](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L518-L522) `GSTR1Invoices.set_invoice_sub_category_and_type`; [gst_sales_register.py L44–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_sales_register/gst_sales_register.py#L44-L47) `get_data`; [gstr_1_data.py L33–69](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L33-L69) `<module>`; [gstr_1_data.py L281–284](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L281-L284) `GSTR1CategoryConditions.is_nil_rated_exempted_non_gst_invoice`; [gstr_1_data.py L504–510](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L504-L510) `GSTR1Invoices.assign_categories`

---

<a id="i-gstr1-023"></a>

### I-GSTR1-023 · Build the item overview by subtype

`report` · trigger `called-by:GSTR1Invoices.get_overview (GST Sales Register, overview)` · applies to Sales Invoice, GSTR-1 · India-specific · confidence high

Start every subtype with zero amounts, indentation one and an empty invoice set. Add the settled taxable, integrated, central, state and cess amounts to any assigned invoice subtype and separately to the operator type when the row has an operator GSTIN. The updater falls back to the primary category for a missing key.

**Conditions**

- Ordinary accumulation requires a truthy invoice subtype. Operator accumulation requires `ecommerce_gstin`.

**Edge cases**

- The overview sums are not rounded after accumulation.
- Credit notes carry negative amounts and so reduce the totals of the subtype they fall in.

**Formula**

Record count = cardinality of distinct invoice numbers within that subtype.

**Evidence** [gstr_1_data.py L627–661](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L627-L661) `GSTR1Invoices.get_sub_category_summary`; [gstr_1_data.py L643–649](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L643-L649) `GSTR1Invoices.get_sub_category_summary._update_summary_row`; [gstr_1_data.py L437–443](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L437-L443) `<module>`

**Tests cited** `TestGSTR1BooksData.test_9_5_reported_only_in_supecom`, `TestGSTR1BooksData.test_52_reported_in_both_primary_and_supecom`

---

<a id="i-gstr1-024"></a>

### I-GSTR1-024 · Roll up the invoice overview

`report` · trigger `called-by:GSTR1Invoices.get_overview` · applies to Sales Invoice, GSTR-1 · India-specific · confidence high

Visit categories in configured order, omitting advances received and adjusted, document ranges and HSN. Show a zero-indent parent followed by its subtype rows and append the overlap correction when needed. Operator sales are omitted when the switch is off.

**Conditions**

- The cached operator sales setting determines inclusion of the operator category.

**Settings**

- GST Settings `enable_sales_through_ecommerce_operators` makes operator sales visible.

**Edge cases**

- Every shown category and subtype appears even with zero values.
- Because parent record counts add the subtype counts, an invoice split across two subtypes of one category is counted twice there.

**Formula**

Parent amount or count = sum of corresponding subtype amounts or counts.

**Evidence** [gstr_1_data.py L585–625](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L585-L625) `GSTR1Invoices.get_overview`; [gstr1.py L298–317](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L298-L317) `<module>`; [gstr_1_data.py L437–443](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L437-L443) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-025"></a>

### I-GSTR1-025 · Count pairwise invoice overlaps

`calculation` · trigger `called-by:GSTR1Invoices.get_overview` · applies to Sales Invoice, GSTR-1 · India-specific · confidence high

Construct separate sets for nil supplies, both operator groups together and all other subtypes together. Append a negative record correction only if at least one pair intersects. An invoice in all three sets contributes three times.

**Conditions**

- At least one intersection is nonempty for the correction row to appear.

**Edge cases**

- The correction row carries only a description and a record count, with no indentation or amounts.
- The operator sets are included in the calculation even when the operator sales category is hidden by settings, so the correction can deduct overlaps with rows that are not shown.

**Formula**

Correction = negative sum of the sizes of all pairwise intersections.

**Evidence** [gstr_1_data.py L663–698](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L663-L698) `GSTR1Invoices.update_overlaping_invoice_summary`; [gstr_1_data.py L596–600](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L596-L600) `GSTR1Invoices.get_overview`

---

<a id="i-gstr1-026"></a>

### I-GSTR1-026 · Assemble document ranges across four sources

`report` · trigger `called-by:GSTR1DocumentIssuedSummary.get_document_summary` · applies to GSTR-1 · India-specific · confidence high

Process Sales Invoice, Purchase Invoice, Stock Entry and Subcontracting Receipt in that order. For each, group and order by name, retain creation, status, amendment link and series with an empty fallback, and mark same-registration billing when the party GSTIN with null replaced by empty equals the seller registration. Reorder amendments, divide by nature and then by series, appending the resulting ranges.

**Conditions**

- Company must match and posting date must fall between the two endpoints inclusive. Apply company address and GSTIN equality when supplied and all source-specific filters. No status restriction is imposed.

**Steps**

1. Select each eligible source separately.
2. Move linked amendments into the required encounter order.
3. Resolve document nature before comparing neighbouring serials.
4. Append the ranges in source order.

**Evidence** [gstr_1_data.py L711–723](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L711-L723) `GSTR1DocumentIssuedSummary.__init__`; [gstr_1_data.py L725–726](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L725-L726) `GSTR1DocumentIssuedSummary.get_data`; [gstr_1_data.py L728–742](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L728-L742) `GSTR1DocumentIssuedSummary.get_document_summary`; [gstr_1_data.py L744–791](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L744-L791) `GSTR1DocumentIssuedSummary.build_query`

---

<a id="i-gstr1-027"></a>

### I-GSTR1-027 · Select invoice sources for issued ranges

`report` · trigger `called-by:GSTR1DocumentIssuedSummary.get_document_summary` · applies to GSTR-1 · India-specific · confidence high

For the issued-documents table, sales invoices are read through an inner join with their item rows, so an invoice without items is left out. A sales invoice counts as billed to the same registration when its billing GSTIN (`billing_address_gstin`, null read as empty) equals its company GSTIN, and the company address filter applies to `company_address`. The query also returns the return, debit note, opening and out-of-scope flags and one item's `gst_treatment`. Purchase invoices use the supplier GSTIN for the same-registration test and `billing_address` for the address filter, and return the opening and out-of-scope flags.

**Conditions**

- Both sources use the common company, inclusive period, address and registration restrictions of [I-GSTR1-026](/kb/rules/i-gstr1-1/#i-gstr1-026); no document status filter is applied.
- A purchase invoice is read only when `is_reverse_charge` equals 1 and `supplier_gstin` is null or empty.

**Porting notes**

- Each query groups by document name while selecting an item column, so which item supplies `gst_treatment` depends on the database. The classification in [I-GSTR1-030](/kb/rules/i-gstr1-1/#i-gstr1-030) does not read it.

**Evidence** [gstr_1_data.py L793–814](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L793-L814) `GSTR1DocumentIssuedSummary.get_query_for_sales_invoice`; [gstr_1_data.py L816–832](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L816-L832) `GSTR1DocumentIssuedSummary.get_query_for_purchase_invoice`; [gstr_1_data.py L744–791](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L744-L791) `GSTR1DocumentIssuedSummary.build_query`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-028"></a>

### I-GSTR1-028 · Select job work challans

`report` · trigger `called-by:GSTR1DocumentIssuedSummary.get_document_summary` · applies to GSTR-1 · India-specific · confidence high

Job work challans come from two sources. A Stock Entry counts as billed to the same registration when `bill_to_gstin` equals `bill_from_gstin`, and the company address and registration filters apply to `bill_from_address` and `bill_from_gstin`; it returns its opening flag. A Subcontracting Receipt compares `supplier_gstin` with `company_gstin` and filters the address on `billing_address`.

**Conditions**

- The common restrictions of [I-GSTR1-026](/kb/rules/i-gstr1-1/#i-gstr1-026) apply, with no document status filter.
- A Stock Entry needs purpose `Send to Subcontractor` and a `subcontracting_order` that is not empty (a null value also fails the database comparison).
- A Subcontracting Receipt needs `is_return` equal to 1, so only return receipts are counted.

**Edge cases**

- Neither source returns an out-of-scope flag, so that exclusion never applies to them.
- Subcontracting receipts return no opening flag, so the opening-entry exclusion never applies to them.

**Evidence** [gstr_1_data.py L834–850](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L834-L850) `GSTR1DocumentIssuedSummary.get_query_for_stock_entry`; [gstr_1_data.py L852–861](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L852-L861) `GSTR1DocumentIssuedSummary.get_query_for_subcontracting_receipt`; [gstr_1_data.py L744–791](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L744-L791) `GSTR1DocumentIssuedSummary.build_query`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr1-029"></a>

### I-GSTR1-029 · Move renamed amendments behind ordinary names

`state` · trigger `called-by:GSTR1DocumentIssuedSummary.get_document_summary` · applies to GSTR-1 · India-specific · confidence high

Index the ordered documents by name. When an amendment’s predecessor name differs in length from its own name, move it to a separate ordered collection. Also move any document whose predecessor is already there. Append this collection after the untouched documents in encounter order.

**Conditions**

- The length test requires `amended_from`. Same-length amendments stay in place unless their predecessor has already moved.

**Evidence** [gstr_1_data.py L988–1003](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L988-L1003) `GSTR1DocumentIssuedSummary.handle_amended_docs`

---

<a id="i-gstr1-030"></a>

### I-GSTR1-030 · Determine document nature and exclusions

`report` · trigger `called-by:GSTR1DocumentIssuedSummary.get_document_summary` · applies to GSTR-1 · India-specific · confidence high

Every call builds nine buckets and returns all of them, including empty ones, in this order: invalid number, same GSTIN billing, opening entry, out of GST scope (the four names that start with `Excluded from Report`), then `Invoices for outward supply`, `Debit Note`, `Credit Note`, `Invoices for inward supply from unregistered person` and `Delivery Challan for job work`. Each document goes into exactly one bucket, tested in this priority: invalid document number, `is_opening` equal to `Yes`, same GSTIN billing, then `is_out_of_scope_of_gst`. A remaining Purchase Invoice is inward supply from an unregistered person, and a remaining Stock Entry or Subcontracting Receipt is a job work challan. Any other document is a credit note if `is_return` is set, else a debit note if `is_debit_note` is set, else an outward supply invoice. A valid number has at most 16 characters, starts with a Unicode word character other than underscore and continues only with ASCII letters, digits, hyphens or slashes.

**Conditions**

- An absent name counts as an invalid number.
- There is no explicit check for Sales Invoice; the caller supplies only the four source types.

**Edge cases**

- Documents keep their incoming order within each bucket, whatever the bucket order.
- An excluded document is still counted in a range; only the filed table leaves those ranges out ([I-GSTR1-082](/kb/rules/i-gstr1-1/#i-gstr1-082)).

**Evidence** [gstr_1_data.py L951–986](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L951-L986) `GSTR1DocumentIssuedSummary.seperate_data_by_nature_of_document`; [__init__.py L1245–1247](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1245-L1247) `is_valid_invoice_number`; [__init__.py L1483–1483](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1483-L1483) `<module>`

---

<a id="i-gstr1-031"></a>

### I-GSTR1-031 · Recognise successive serial names

`naming` · trigger `called-by:GSTR1DocumentIssuedSummary.seperate_data_by_naming_series` · applies to GSTR-1 · India-specific · confidence high

Concatenate ASCII letter runs and digit runs separately in each name. Reject unequal letters or unequal digit lengths. Remove matching trailing digits from both sequences while leaving at least the first digit. Convert the remaining strings to integers and compare the increment.

**Conditions**

- Letter comparison is case sensitive. Separators do not participate.

**Edge cases**

- Names whose serials differ by 10 and share the trailing digit are wrongly treated as consecutive.
- Names that differ only in a month, with the same final serial, can be treated as consecutive.
- Names with no digits are never consecutive, and equal numbers are not consecutive.

**Formula**

Adjacent names share a range if the second remaining integer minus the first equals 1.

**Evidence** [gstr_1_data.py L899–949](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L899-L949) `GSTR1DocumentIssuedSummary.is_same_naming_series`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-032"></a>

### I-GSTR1-032 · Count each contiguous document range

`calculation` · trigger `called-by:GSTR1DocumentIssuedSummary.get_document_summary` · applies to GSTR-1 · India-specific · confidence high

Within one nature of document, the ordered list is cut wherever two neighbouring names fail the successive-serial test. Each range records `naming_series` (the first document's series with periods removed), `nature_of_document`, `from_serial_no` and `to_serial_no` (first and last names in list order), `total_submitted`, `cancelled`, `total_draft` and `total_issued`. An empty list returns no ranges.

**Conditions**

- A draft has `docstatus` 0, a submitted document 1 and a cancellation 2.

**Edge cases**

- Draft and cancelled documents take part in the range and in `total_issued`.
- Because renamed amendments are moved to the end first ([I-GSTR1-029](/kb/rules/i-gstr1-1/#i-gstr1-029)), they are compared there, away from the document they replace.

**Formula**

`total_issued` = drafts plus submitted documents plus cancellations.

**Evidence** [gstr_1_data.py L863–897](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L863-L897) `GSTR1DocumentIssuedSummary.seperate_data_by_naming_series`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-033"></a>

### I-GSTR1-033 · Isolate tax movements on advances

`calculation` · trigger `called-by:GSTR1BooksData.prepare_advances_received_or_adjusted_data, GSTR3BOutwardInvoices.get_advance_adjustment_invoices` · applies to GSTR-1 · India-specific · confidence high

Advance tax movements are read from GL Entry rows joined to Payment Entry by voucher number, returning the payment's place of supply. Advances received read strictly positive credit amounts in account currency, and adjustments read strictly positive debit amounts in account currency. Amounts on the configured cess account are summed as `cess_amount`; amounts on every other selected GST account, including a non-advalorem cess account if one is configured, are summed as `tax_amount`. Nothing is rounded.

**Conditions**

- The GL row is not cancelled, has voucher type `Payment Entry`, belongs to the filter company and uses one of the non-empty configured GST accounts.
- The GL posting date lies in the inclusive filter interval.
- The GL company GSTIN matches only when a company GSTIN filter is supplied.

**Porting notes**

- Percent signs in the cess account name are doubled for the query builder, and an absent cess account is compared as an empty string.

**Formula**

Cess = sum on the cess account. Tax = sum on every other qualifying account.

**Evidence** [gstr_1_data.py L1007–1013](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L1007-L1013) `GSTR11A11BData.__init__`; [gstr_1_data.py L1048–1078](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L1048-L1078) `GSTR11A11BData.get_query`; [gstr_1_data.py L1080–1096](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L1080-L1096) `GSTR11A11BData.get_conditions`; [__init__.py L772–782](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L772-L782) `get_escaped_name`; [gstr3b_outward_data.py L160–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L160-L192) `GSTR3BOutwardInvoices.get_advance_adjustment_invoices`

---

<a id="i-gstr1-034"></a>

### I-GSTR1-034 · Exclude included taxes from advances received

`calculation` · trigger `called-by:GSTR1BooksData.prepare_advances_received_or_adjusted_data, GSTR3BOutwardInvoices.get_advance_adjustment_invoices` · applies to GSTR-1 · India-specific · confidence high

Group the qualifying advance credits from [I-GSTR1-033](/kb/rules/i-gstr1-1/#i-gstr1-033) by payment. Left join the payment’s advance tax rows aggregated by parent and subtract only included base taxes from the base payment. A payment with exclusive taxes retains its entire base amount.

**Conditions**

- The tax row must have `included_in_paid_amount` equal to 1 and an account among the nonempty supplied GST accounts.

**Edge cases**

- The taxable value is the whole base payment less all its included taxes. It is not apportioned to the GL rows that fall inside the period.
- No rounding is applied by the query.

**Formula**

`taxable_value` = `base_paid_amount` minus the sum of included `base_tax_amount`, substituting zero for a missing sum.

**Evidence** [gstr_1_data.py L1015–1033](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L1015-L1033) `GSTR11A11BData.get_11A_query`; [payment_entry.py L465–486](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L465-L486) `get_included_taxes_query`; [gstr3b_outward_data.py L160–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L160-L192) `GSTR3BOutwardInvoices.get_advance_adjustment_invoices`

---

<a id="i-gstr1-035"></a>

### I-GSTR1-035 · Value advance allocations at the party rate

`calculation` · trigger `called-by:GSTR1BooksData.prepare_advances_received_or_adjusted_data, GSTR3BOutwardInvoices.get_advance_adjustment_invoices` · applies to GSTR-1 · India-specific · confidence high

For qualifying adjustment debits in [I-GSTR1-033](/kb/rules/i-gstr1-1/#i-gstr1-033) join the payment reference by voucher detail number and group on that number. Multiply the reference allocation by the source exchange rate on receipts or the target exchange rate otherwise. Unmatched references drop out.

**Conditions**

- The reference name must equal `voucher_detail_no`. The source rate applies when `payment_type` is Receive.

**Edge cases**

- The query subtracts no included tax from the allocation, unlike the received-advance value in [I-GSTR1-034](/kb/rules/i-gstr1-1/#i-gstr1-034).
- The product is not rounded.

**Formula**

`taxable_value` = `allocated_amount` times the payment exchange rate.

**Evidence** [gstr_1_data.py L1035–1046](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L1035-L1046) `GSTR11A11BData.get_11B_query`; [payment_entry.py L489–494](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L489-L494) `get_payment_exchange_rate`; [gstr3b_outward_data.py L160–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L160-L192) `GSTR3BOutwardInvoices.get_advance_adjustment_invoices`

---

<a id="i-gstr1-036"></a>

### I-GSTR1-036 · Label the transaction type and default record amounts

`defaulting` · trigger `called-by:GSTR1BooksData.prepare_mapped_data` · applies to GSTR-1 · India-specific · confidence high

A row flagged as a debit note is labelled Debit Note even if also flagged as a return; a return alone is Credit Note; otherwise Invoice. New books records start their taxable value, integrated, central and state tax and combined cess from an amount helper; every current caller passes no invoice, so all five start at zero. A second helper maps a subtype name to the first category that lists it, returning nothing when none does; no caller of it was found.

**Edge cases**

- The legacy single HSN subtype is not listed under any category in the mapping, so that lookup yields no category for it.

**Evidence** [gstr_1_books_map.py L38–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L38-L44) `BooksDataMapper.get_transaction_type`; [gstr_1_books_map.py L46–50](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L46-L50) `BooksDataMapper.get_category_from_subcategory`; [gstr1.py L298–317](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L298-L317) `<module>`; [gstr_1_books_map.py L367–377](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L367-L377) `BooksDataMapper.get_invoice_values`; [gstr1.py L47–67](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L47-L67) `<module>`; [gstr_1_books_map.py L107–107](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L107-L107) `BooksDataMapper.process_data_for_invoice_no_key`; [gstr1.py L298–320](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L298-L320) `<module>`

**Tests cited** `TestGSTR1BooksData.test_cdnr_transaction`, `TestGSTR1BooksData.test_cdnur_debit_note`

---

<a id="i-gstr1-037"></a>

### I-GSTR1-037 · Organise books generation and HSN inputs

`data-model` · trigger `called-by:GenerateGSTR1.get_books_gstr1_data; GSTR1BooksData.prepare_hsn_data from the HSN-wise report` · applies to GSTR-1 · India-specific · confidence high

Books generation fetches the settled sales item rows, classifies them, and splits them. Every row with an HSN subtype is put in a bucket for that subtype, keyed inside it by HSN code, unit and floating rate joined by spaced hyphens, so business and consumer rows with the same code stay apart. Invoice-level, nil, other-consumer and operator records are built next, then advances received, advances adjusted and issued document ranges, and finally the HSN records. Only non-empty advance, adjustment, document and HSN sections are added. Quarterly handling runs before the rounding difference is added.

**Conditions**

- The HSN path precedes amount filtering. The `only_for_hsn` flag or absence of any nonzero amount ends further routing for that item.

**Steps**

1. Fetch and settle the item rows, then classify them.
2. Build the invoice, nil, other-consumer and operator records.
3. Compute advances received, advances adjusted and document ranges, then add the HSN summary.
4. Apply quarterly handling, then record the rounding difference.

**Edge cases**

- The HSN-only path returns just the per-subtype HSN mapping, without advances, documents, quarterly handling or a rounding entry.
- Operator reverse-charge rows get no HSN subtype and are left out of the HSN summary.
- A row without an HSN code is grouped under the text of the empty value.

**Evidence** [gstr_1_books_map.py L403–435](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L403-L435) `GSTR1BooksData.prepare_mapped_data`; [gstr_1_books_map.py L437–443](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L437-L443) `GSTR1BooksData.prepare_hsn_data`; [gstr_1_books_map.py L445–471](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L445-L471) `GSTR1BooksData.get_structured_data`; [gstr_1_data.py L437–443](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L437-L443) `<module>`; [generate_gstr_1.py L740–744](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L740-L744) `GenerateGSTR1.get_books_gstr1_data`; [hsn_wise_summary_of_outward_supplies.py L160–160](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_outward_supplies/hsn_wise_summary_of_outward_supplies.py#L160-L160) `process_hsn_data`; [gstr_1_data.py L421–423](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L421-L423) `GSTR1Subcategory.set_hsn_sub_category`

**Tests cited** `TestSettleAmounts.test_tax_survives_on_a_row_whose_taxable_value_rounds_away`, `TestGSTR1BooksData.test_hsn_summary_with_bifurcation`, `TestGSTR1BooksData.test_hsn_summary_without_bifurcation`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-038"></a>

### I-GSTR1-038 · Route nonempty settled rows

`data-model` · trigger `called-by:GSTR1BooksData.prepare_mapped_data` · applies to GSTR-1 · India-specific · confidence high

Group by subtype and invoice number, then floating rate. Registered invoices, exports, large consumer sales and both note sections share a document pool. Nil and other consumer sales have separate pools. Independently group operator items by operator supply type then invoice number.

**Conditions**

- Skip non-HSN work for `only_for_hsn` or if taxable value, each GST amount and combined cess are all false. Operator grouping requires both operator GSTIN and supply type.

**Edge cases**

- Tax can survive when taxable value rounds to zero.
- A line whose taxable value, taxes and cess are all zero appears in no invoice, nil, consumer or operator record, only in the HSN summary.
- Operator reverse-charge rows enter only the operator records, because their category is in none of the three invoice pools.

**Evidence** [gstr_1_books_map.py L463–496](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L463-L496) `GSTR1BooksData.get_structured_data`; [gstr_1_data.py L437–443](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L437-L443) `<module>`; [gstr_1_data.py L33–36](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L33-L36) `<module>`

**Tests cited** `TestGSTR1BooksData.test_9_5_reported_only_in_supecom`, `TestGSTR1BooksData.test_52_reported_in_both_primary_and_supecom`, `TestGSTR1BooksData.test_transaction_split_b2b_nil`, `TestSettleAmounts.test_tax_survives_on_a_row_whose_taxable_value_rounds_away`

---

<a id="i-gstr1-039"></a>

### I-GSTR1-039 · Populate invoice-number records

`data-model` · trigger `called-by:GSTR1BooksData.prepare_mapped_data` · applies to GSTR-1 · India-specific · confidence high

Use the first item across rate groups for the invoice header, replacing the existing entry under subtype and number. Carry transaction label, buyer GSTIN and name, posting date, number, invoice total, place of supply, reverse charge as Y or N, invoice type and shipping fields. Start the differential percentage and amounts at zero and the item list empty.

**Conditions**

- An empty grouped input changes nothing. Each supplied group needs a first item.

**Evidence** [gstr_1_books_map.py L76–115](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L76-L115) `BooksDataMapper.process_data_for_invoice_no_key`; [gstr_1_books_map.py L38–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L38-L44) `BooksDataMapper.get_transaction_type`; [gstr_1_books_map.py L367–377](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L367-L377) `BooksDataMapper.get_invoice_values`; [gstr1.py L47–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L47-L72) `<module>`

**Tests cited** `TestGSTR1BooksData.test_b2b_regular_transaction`, `TestGSTR1BooksData.test_export_without_tax`, `TestGSTR1BooksData.test_cdnr_transaction`

---

<a id="i-gstr1-040"></a>

### I-GSTR1-040 · Sum invoice amounts through rate lines

`calculation` · trigger `called-by:GSTR1BooksData.prepare_mapped_data` · applies to GSTR-1 · India-specific · confidence high

Create one tax item per encountered rate. Sum settled taxable value and each GST component, mapping combined cess to item cess. Append the rate and compute the corresponding document totals from the new list. The invoice face value is independent of these sums.

**Conditions**

- Each rate belongs to a single invoice group.

**Formula**

Each rate amount = column sum rounded to 2 decimals. Each invoice amount = sum of that item field rounded to 2 decimals.

**Evidence** [gstr_1_books_map.py L117–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L117-L126) `BooksDataMapper.process_data_for_invoice_no_key`; [gstr_1_books_map.py L52–66](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L52-L66) `<module>`; [_shared.py L140–142](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L140-L142) `sum_column`; [gstr1.py L97–105](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L97-L105) `<module>`

**Tests cited** `TestGSTR1BooksData.test_b2b_regular_transaction`, `TestGSTR1BooksData.test_b2b_regular_transaction_with_gst_inclusive_price`, `TestGSTR1BooksData.test_b2b_rounding_adjustment`, `TestGSTR1BooksData.test_transaction_split_b2b_nil`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-041"></a>

### I-GSTR1-041 · Retain invoice detail in nil buckets

`calculation` · trigger `called-by:GSTR1BooksData.prepare_mapped_data` · applies to GSTR-1 · India-specific · confidence high

Append one invoice under the first item’s supply and registration description. Keep the transaction type, buyer identifier and name, number, date, face value, place, reverse charge flag as Y or N and document type. Sum taxable value across all its rates and separately across each of nil-rated, exempted and non-GST lines.

**Conditions**

- Empty grouped input does nothing. Only matching `gst_treatment` contributes to each component.

**Edge cases**

- Nil records carry no tax or cess fields.
- Records are listed under their invoice type, one per invoice and subtype group.

**Formula**

Each amount = sum of applicable `taxable_value` entries rounded to 2 places, empty sums giving zero.

**Evidence** [gstr_1_books_map.py L128–176](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L128-L176) `BooksDataMapper.process_data_for_nil_exempt`; [gstr_1_books_map.py L30–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L30-L34) `<module>`; [_shared.py L140–142](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L140-L142) `sum_column`

**Tests cited** `TestGSTR1BooksData.test_nil_exempt_rounding_adjustment`, `TestGSTR1BooksData.test_nil_exempt_transaction`, `TestGSTR1BooksData.test_transaction_split_b2b_nil`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-042"></a>

### I-GSTR1-042 · Keep other consumer detail by place and rate

`calculation` · trigger `called-by:GSTR1BooksData.prepare_mapped_data` · applies to GSTR-1 · India-specific · confidence high

Other consumer records are kept in one mapping under the B2C (Others) category, keyed by the place of supply and the floating rate joined by a spaced hyphen; an existing list for a key is extended. One record is appended per invoice and rate. All its header fields come from the first item of that group: posting date, number, whole invoice value, customer name, transaction type (debit note, then credit note, else invoice), place of supply, the stored rate and the operator GSTIN. The type is always OE. Its five amounts start at zero and are replaced by the column sums of that invoice's items at that rate, each rounded to 2 places with blanks as zero.

**Conditions**

- An empty grouped input adds nothing, not even the empty category.

**Formula**

Each taxable, GST or combined cess total = sum of corresponding invoice items at this rate rounded to 2 places.

**Evidence** [gstr_1_books_map.py L188–221](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L188-L221) `BooksDataMapper.process_data_for_b2cs`; [gstr_1_books_map.py L38–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L38-L44) `BooksDataMapper.get_transaction_type`; [gstr_1_books_map.py L68–74](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L68-L74) `BooksDataMapper`; [gstr_1_books_map.py L367–377](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L367-L377) `BooksDataMapper.get_invoice_values`; [_shared.py L140–142](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L140-L142) `sum_column`

**Tests cited** `TestGSTR1BooksData.test_b2c_rounding_adjustment`, `TestGSTR1BooksData.test_b2cs_transaction`, `TestGSTR1BooksData.test_b2cs_overseas_intra_state_credit_note`, `TestGSTR1BooksData.test_b2cs_credit_note_below_b2cl_limit_stays_in_b2cs`

---

<a id="i-gstr1-043"></a>

### I-GSTR1-043 · Derive HSN totals and description

`calculation` · trigger `called-by:GSTR1BooksData.prepare_mapped_data` · applies to GSTR-1 · India-specific · confidence high

Fetch descriptions from GST HSN Code for the codes before the first spaced hyphen in the group keys, once per subtype. Use the first item’s HSN, unit and rate with the subtype as document type. Sum quantity and the five monetary columns independently. Compute document value from the resulting monetary columns only.

**Conditions**

- Each key needs at least one item. An absent description yields null.

**Formula**

Each sum including quantity is rounded to 2 decimals. Document value = rounded sum of taxable value, integrated, central and state taxes and combined cess at 2 decimals.

**Evidence** [gstr_1_books_map.py L223–274](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L223-L274) `BooksDataMapper.process_data_for_hsn_summary`; [gstr_1_books_map.py L68–74](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L68-L74) `<module>`; [_shared.py L135–137](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L135-L137) `sum_money`; [_shared.py L140–142](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L140-L142) `sum_column`

**Tests cited** `TestGSTR1BooksData.test_hsn_summary_with_bifurcation`, `TestGSTR1BooksData.test_hsn_summary_without_bifurcation`, `TestHsnRowsAddUp.test_document_value_equals_the_sum_of_its_own_parts`

---

<a id="i-gstr1-044"></a>

### I-GSTR1-044 · Resolve party names by GSTIN

`permission` · trigger `called-by:GSTR1BooksData.prepare_mapped_data` · applies to GSTR-1 · India-specific · confidence high

Require read access to the requested party type even before checking for a blank GSTIN. For a present registration try a directly matching party name first and otherwise the first matching address link for that type. Cache results per registration. Books operator records use Supplier with empty fallback and downloaded buyers use Customer with the fallback `Unknown`.

**Conditions**

- Only uncached identifiers trigger lookup. Empty GSTIN skips database matching.

**Refused when**

- Read access failure stops lookup and reports insufficient permission for that party type.

**Porting notes**

- The address fallback limits results without ordering them.

**Evidence** [gstr_1_books_map.py L293–297](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L293-L297) `BooksDataMapper.process_data_for_supecom.get_party_name_for_gstin`; [__init__.py L274–296](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L274-L296) `get_party_for_gstin`; [_shared.py L111–116](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L111-L116) `customer_name`

---

<a id="i-gstr1-045"></a>

### I-GSTR1-045 · Aggregate operator supplies

`calculation` · trigger `called-by:GSTR1BooksData.prepare_mapped_data` · applies to GSTR-1 · India-specific · confidence high

Operator records are aggregated per supply type and operator GSTIN, taken from the first line of each invoice and defaulting to an empty key. The operator name is looked up as a Supplier: read permission on Supplier is required even for a blank GSTIN, a supplier holding the GSTIN is taken first, then one linked to an address with it, and an empty name is stored when neither exists. The lookup result is cached per GSTIN across supply types. An existing record is reused, else one is created with zero totals. Each invoice column sum is rounded to 2 places, added to the running total and rounded to 2 places again.

**Conditions**

- Empty grouped data leaves the destination unchanged.

**Refused when**

- The user lacks read permission on Supplier: the permission check raises and books generation stops.

**Edge cases**

- No record count or HSN detail is kept on these records.

**Formula**

New total = previous total plus this invoice’s column sum, rounded together to 2 places after the column sum itself rounds to 2 places.

**Evidence** [gstr_1_books_map.py L276–317](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L276-L317) `BooksDataMapper.process_data_for_supecom`; [gstr_1_books_map.py L68–74](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L68-L74) `<module>`; [_shared.py L140–142](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L140-L142) `sum_column`; [gstr_1_books_map.py L293–297](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L293-L297) `BooksDataMapper.process_data_for_supecom.get_party_name_for_gstin`; [__init__.py L274–296](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L274-L296) `get_party_for_gstin`

**Tests cited** `TestGSTR1BooksData.test_ecommerce_invoices_aggregate_under_supecom`, `TestGSTR1BooksData.test_9_5_reported_only_in_supecom`, `TestGSTR1BooksData.test_52_reported_in_both_primary_and_supecom`, `TestGSTR1BooksData.test_supecom_rounding_at_invoice_level`

**Audit** round 1 (before the re-read): incomplete

---

<a id="i-gstr1-046"></a>

### I-GSTR1-046 · Preserve the first issued range

`data-model` · trigger `called-by:GSTR1BooksData.prepare_mapped_data` · applies to GSTR-1 · India-specific · confidence high

Index document summaries by nature and first serial separated by a spaced hyphen. Retain nature, first and last serial, issued, draft and cancelled counts and use total submissions for net issue. Later collisions leave the first range untouched.

**Conditions**

- The key must be absent to insert a range.

**Evidence** [gstr_1_books_map.py L498–505](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L498-L505) `GSTR1BooksData.prepare_document_issued_data`; [gstr_1_books_map.py L319–333](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L319-L333) `BooksDataMapper.process_data_for_document_issued_summary`

---

<a id="i-gstr1-047"></a>

### I-GSTR1-047 · Load output accounts and advance detail

`integration` · trigger `called-by:GSTR1BooksData.prepare_mapped_data` · applies to GSTR-1 · India-specific · confidence high

Set the shared business filter to receipts or adjustments. Take the first matching Output row in GST Settings for the company and pass its central, state, integrated and both cess accounts to the advance queries. Receipts select payment name, party, posting date and company GSTIN and use multiplier 1. Adjustments add the referenced name and use multiplier -1.

**Conditions**

- The receipt branch requires the Advances choice. The other branch handles adjustments. The lookup uses the default throwing mode.

**Settings**

- GST Settings `gst_accounts` supplies the company-specific output accounts.

**Refused when**

- A missing company stops processing with a request to select one.
- A missing Output configuration stops processing and identifies the company and account type.

**Edge cases**

- Advances are computed on every books generation, so a company with no Output account row in GST Settings cannot generate books at all.

**Evidence** [gstr_1_books_map.py L507–508](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L507-L508) `GSTR1BooksData.prepare_advances_received_data`; [gstr_1_books_map.py L510–511](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L510-L511) `GSTR1BooksData.prepare_advances_adjusted_data`; [gstr_1_books_map.py L513–546](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L513-L546) `GSTR1BooksData.prepare_advances_received_or_adjusted_data`; [__init__.py L785–815](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L785-L815) `get_gst_accounts_by_type`; [__init__.py L15–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L21) `<module>`; [gstr_1_books_map.py L419–421](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L419-L421) `GSTR1BooksData.prepare_mapped_data`

---

<a id="i-gstr1-048"></a>

### I-GSTR1-048 · Sign and distribute advances

`calculation` · trigger `called-by:GSTR1BooksData.prepare_advances_received_or_adjusted_data` · applies to GSTR-1 · India-specific · confidence high

Each advance row from the query of [I-GSTR1-047](/kb/rules/i-gstr1-1/#i-gstr1-047) is listed under a key made of its place of supply and the floating form of its rate, joined by a spaced hyphen. The rate is 100 times the tax amount over the taxable value, rounded to a whole number with ties to even. The record keeps the party, payment number and date, place, rate, and the taxable value and cess times the sign (1 for receipts, -1 for adjustments); a referenced voucher is added only when present. When the first two characters of the place of supply equal those of the company GSTIN, half the signed tax goes to central and half to state with zero integrated tax; otherwise all of it is integrated and the other two are zero. None of these amounts is rounded.

**Conditions**

- The taxable value must be non-zero; no guard exists and a zero divisor fails books generation.

**Edge cases**

- These rows bypass the invoice settlement of [I-GSTR1-008](/kb/rules/i-gstr1-1/#i-gstr1-008) and are not part of the recorded rounding difference.
- Several payments with the same place and rate stay as separate records under one key.

**Formula**

Rate = round(tax_amount / taxable_value × 100); signed value = amount × multiplier; intra-state central = state = tax_amount / 2 × multiplier

**Evidence** [gstr_1_books_map.py L335–363](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L335-L363) `BooksDataMapper.process_data_for_advances_received_or_adjusted`; [gstr_1_books_map.py L513–546](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L513-L546) `GSTR1BooksData.prepare_advances_received_or_adjusted_data`

**Audit** round 1 (before the re-read): incomplete

---

<a id="i-gstr1-049"></a>

### I-GSTR1-049 · Expose residuals under invoice field names

`calculation` · trigger `called-by:GSTR1BooksData.prepare_mapped_data` · applies to GSTR-1 · India-specific · confidence high

Translate each rounding loss to its corresponding document total name, leaving unknown names intact. Retain zero amounts and nest the resulting object twice under `rounding_difference`.

**Conditions**

- Every supplied loss is included.

**Settings**

- The database default `currency_precision` sets the number of places.

**Edge cases**

- The loss covers all queried sales item rows, including those later moved aside by quarterly handling; advances are not included.

**Formula**

Reported residual = `flt` of loss at integer currency precision, falling back to 2 when false.

**Evidence** [gstr_1_books_map.py L379–394](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L379-L394) `BooksDataMapper.update_rounding_difference`; [gstr_1_books_map.py L68–74](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L68-L74) `<module>`; [gstr1.py L61–66](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L61-L66) `<module>`; [gstr_1_data.py L524–529](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L524-L529) `GSTR1Invoices.get_invoices_for_item_wise_summary`

**Tests cited** `TestRoundingDifferenceReport.test_reported_under_the_invoice_total_names`, `TestRoundingDifferenceReport.test_no_query_column_names_leak_through`, `TestRoundingDifferenceReport.test_every_amount_is_reported_even_when_it_did_not_move`, `TestRoundingDifferenceReport.test_the_residual_is_carried_through`, `TestRoundingDifferenceReport.test_float_dust_is_not_a_residual`, `TestRoundingDifferenceReport.test_an_amount_with_no_invoice_total_still_reports`

---

<a id="i-gstr1-050"></a>

### I-GSTR1-050 · Choose quarterly treatment

`state` · trigger `called-by:GSTR1BooksData.prepare_mapped_data` · applies to GSTR-1 · India-specific · confidence high

Resolve the supplied month name to its one-based calendar position. For quarterly returns identify regular and reverse-charge registered invoices, both SEZ subtypes, deemed exports and registered notes as the interim sections. Use the inclusion path for months divisible by three and the exclusion path for the others.

**Conditions**

- Month lookup runs only for a present `month_or_quarter`. A `filing_preference` other than Quarterly leaves all data alone.

**Porting notes**

- Quarterly processing expects a recognised month name even though the filter can also describe quarters.

**Evidence** [gstr_1_books_map.py L398–401](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L398-L401) `GSTR1BooksData.__init__`; [gstr_1_books_map.py L548–565](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L548-L565) `GSTR1BooksData.process_for_quarterly`; [__init__.py L1431–1452](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1431-L1452) `get_month_or_quarter_dict`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-051"></a>

### I-GSTR1-051 · Set aside non-interim sections

`state` · trigger `called-by:GSTR1BooksData.process_for_quarterly` · applies to GSTR-1 · India-specific · confidence high

In the first two months of a quarterly cycle keep the interim sections from [I-GSTR1-050](/kb/rules/i-gstr1-1/#i-gstr1-050) intact. Remove all HSN variants and issued documents entirely. For every other section label each dictionary or each list member with its source subtype, append to `excluded_docs_for_quarterly` in encounter order and delete the original section.

**Conditions**

- Quarterly filing and a month not divisible by three are required. Empty or nondictionary input is ignored.

**Steps**

1. Preserve each interim section.
2. Discard commodity summaries and serial ranges.
3. Tag each other record with its section before moving it to the excluded list.

**Evidence** [gstr_1_books_map.py L589–621](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L589-L621) `GSTR1BooksData.process_excluded_docs_for_quarterly`; [gstr_1_books_map.py L548–565](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L548-L565) `GSTR1BooksData.process_for_quarterly`

---

<a id="i-gstr1-052"></a>

### I-GSTR1-052 · Collect prior quarterly keys

`integration` · trigger `called-by:GSTR1BooksData.process_included_docs_for_quarterly` · applies to GSTR-1 · India-specific · confidence high

At a quarter-closing month, the logs of the two preceding months are opened by the name made of GSTR1, the two-digit month and year, and the GSTIN. A log that does not exist is created and saved, with the company, filing preference, period and GSTIN. When a log has no filed attachment, the full GSTR-1 generation is run for that month, with copied filters and that month's name, which can recompute books and fetch portal data. The filed content is then read, and the keys of the interim subtypes are pooled into one set; a month with no filed content contributes nothing.

**Conditions**

- Quarterly filing and a month divisible by three select this path. Empty filed content and non-interim sections contribute nothing.

**Porting notes**

- Generating the closing month's books therefore writes other periods' logs and files. The lookup keeps the supplied year and other copied filters.

**Evidence** [gstr_1_books_map.py L623–663](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L623-L663) `GSTR1BooksData.get_already_filed_docs`; [gstr_1_books_map.py L548–565](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L548-L565) `GSTR1BooksData.process_for_quarterly`; [gst_return_log.py L384–397](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L384-L397) `get_gst_return_log`; [generate_gstr_1.py L620–640](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L620-L640) `GenerateGSTR1.generate_gstr1_data`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-053"></a>

### I-GSTR1-053 · Partition quarter-end invoice rows

`state` · trigger `called-by:GSTR1BooksData.process_for_quarterly` · applies to GSTR-1 · India-specific · confidence medium

For each interim subtype present in the closing month's data, a record whose key is found in the set filed for the two earlier months stays where it is. A record whose key is not found is tagged with its subtype, appended to `already_included_docs_for_quarterly` and removed from its subtype. The closing month's books cover the whole quarter, so as written the invoices not found as filed, including new ones of the closing month, are the ones set aside; this is the opposite of what the list name suggests.

**Conditions**

- Require quarterly filing at a month divisible by three and nonempty dictionary input. With no interim categories no list is created.

**Steps**

1. Take the union of prior filed keys from [I-GSTR1-052](/kb/rules/i-gstr1-1/#i-gstr1-052).
2. For every current interim section, leave prior keys in place.
3. Tag and move the remaining entries while deleting their original keys.

**Edge cases**

- The side list is created, possibly empty, whenever at least one interim subtype is present.
- Records in the side list are not part of the upload payload ([I-GSTR1-301](/kb/rules/i-gstr1-3/#i-gstr1-301)).

**Open questions**

- Whether setting aside the records not found in earlier filings is intended; no test of this path was found.

**Evidence** [gstr_1_books_map.py L567–587](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L567-L587) `GSTR1BooksData.process_included_docs_for_quarterly`; [gstr_1_books_map.py L548–565](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_books_map.py#L548-L565) `GSTR1BooksData.process_for_quarterly`; [gstr_1.py L504–511](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L504-L511) `get_gstr_1_from_and_to_date`

---

<a id="i-gstr1-054"></a>

### I-GSTR1-054 · Dispatch portal sections

`integration` · trigger `called-by:download_gstr1_json_data, save_gstr_1, GenerateGSTR1.process_upload_gstr1, GenerateGSTR1.fetch_and_compare_summary, GenerateGSTR1.get_amendment_data` · applies to GSTR-1 · India-specific · confidence high

A portal payload is converted by visiting registered invoices, large consumer, exports, other consumer, nil, registered notes, unregistered notes, HSN, issued documents, advances received, advances adjusted, e-commerce operator sales and the portal summary, in that order. Each reader's subcategory entries are merged into one mapping, a later entry replacing an earlier one with the same name. A section whose key is absent or empty is skipped and any other top-level key of the payload is ignored. Unless `for_errors` is set, the mapping is returned.

**Conditions**

- Only known truthy sections run. Normal mode requires `for_errors` to be false.

**Evidence** [gstr_1_json_map.py L20–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_json_map.py#L20-L31) `convert_to_internal_data_format`; [__init__.py L24–38](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/__init__.py#L24-L38) `<module>`; [gstr1.py L219–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L219-L233) `<module>`; [gstr_1_download.py L92–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_download.py#L92-L93) `download_gstr1_json_data`; [gstr_1_download.py L130–133](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_download.py#L130-L133) `save_gstr_1`

**Tests cited** `TestKeyTables.test_every_category_is_registered`, `TestRoundTrip.test_every_category`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-055"></a>

### I-GSTR1-055 · Extract rejected rows

`integration` · trigger `called-by:convert_to_internal_data_format` · applies to GSTR-1 · India-specific · confidence high

In error mode visit each converted category and each value within it. Expand lists by one level and treat other values as single rows. Attach the category to each row with a truthy error code or message and return only those rows as a list.

**Conditions**

- The caller sets `for_errors`. Rows without either indicator are omitted.

**Edge cases**

- Issued-document ranges and e-commerce operator rows carry no error fields, so their rejections are never listed ([I-GSTR1-302](/kb/rules/i-gstr1-3/#i-gstr1-302)).

**Evidence** [gstr_1_json_map.py L20–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_json_map.py#L20-L43) `convert_to_internal_data_format`; [gstr1.py L90–91](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L90-L91) `<module>`

**Tests cited** `TestUploadErrorReport.test_a_rejected_invoice_is_reported`, `TestUploadErrorReport.test_a_rejected_row_in_a_list_category_is_reported`, `TestUploadErrorReport.test_rows_without_an_error_are_left_out`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr1-056"></a>

### I-GSTR1-056 · Recombine subtypes for upload

`integration` · trigger `called-by:convert_to_gov_data_format, the GSTR-1 JSON export and Excel export` · applies to GSTR-1 · India-specific · confidence high

Rows stored by subcategory are regrouped under portal keys, walking the subcategory mapping in its order and concatenating each non-empty sequence. The five registered-invoice variants share one key, as do the two export variants, the three HSN variants and the two e-commerce operator variants. Each section with a writer and at least one row is then written in registry order, the writer receiving the sequence and the seller GSTIN. Subcategories not in the mapping are not exported, and the portal summary has no writer. Blank values are left in place here; the JSON export removes them from dictionaries recursively afterwards ([I-GSTR1-057](/kb/rules/i-gstr1-1/#i-gstr1-057)).

**Conditions**

- Use the supplied mapping for regrouping if present. Ignore missing or empty subtypes, absent writers and empty sections. The summary is read-only.

**Evidence** [gstr_1_json_map.py L46–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_json_map.py#L46-L61) `get_category_wise_data`; [gstr_1_json_map.py L64–75](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_json_map.py#L64-L75) `convert_to_gov_data_format`; [__init__.py L24–38](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/__init__.py#L24-L38) `<module>`; [gstr1.py L219–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L219-L233) `<module>`; [gstr1.py L322–343](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L322-L343) `<module>`; [gstr_1_export.py L2295–2296](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1_export.py#L2295-L2296) `get_gstr_1_json`

**Tests cited** `TestKeyTables.test_every_category_table_is_reversible`, `TestKeyTables.test_summary_table_is_not_reversible_and_does_not_have_to_be`, `TestRoundTrip.test_every_category`, `TestWritingLeavesStoredRowsAlone.test_no_writer_changes_the_rows_it_was_given`

---

<a id="i-gstr1-057"></a>

### I-GSTR1-057 · Preserve presence and group order during conversion

`data-model` · trigger `called-by:convert_to_internal_data_format` · applies to GSTR-1 · India-specific · confidence high

The shared mapping steps read or write only the listed keys that are present in the input row, in mapping-table order, and keep explicit blanks. `with_defaults` puts default fields under the row, keeping only defaults that are truthy or equal to zero (so False is kept), and the row's own values win. `convert` skips blank or absent fields, and `remap` leaves a code that the table does not know unchanged. `groups_from_rows` groups in first-seen key order and takes each group header from its first row, and `rows_from_groups` passes each group's header to the reader of every child. When cleanup (`strip_empty`) runs, it recursively removes dictionary entries whose value is null, an empty string, an empty mapping or an empty list; list positions, zeros, False and containers that only become empty through the recursion stay. `invert` raises an error rather than reverse a key table in which two keys share one target.

**Conditions**

- Groups with no child rows produce no flattened rows. Cleanup acts only when invoked.

**Steps**

1. Select only fields present in the input.
2. Overlay selected values on applicable defaults.
3. Apply the requested conversions and group or expand the rows.
4. When requested, clean dictionary entries recursively.

**Evidence** [_shared.py L20–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L20-L33) `<module>`; [steps.py L13–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L13-L20) `pick`; [steps.py L42–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L42-L44) `with_defaults`; [steps.py L47–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L47-L52) `convert`; [steps.py L55–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L55-L60) `remap`; [steps.py L94–102](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L94-L102) `groups_from_rows`; [steps.py L105–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L105-L111) `rows_from_groups`; [steps.py L114–122](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L114-L122) `strip_empty`; [steps.py L125–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L125-L126) `is_blank`; [steps.py L33–39](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L33-L39) `invert`

**Tests cited** `TestPick.test_emits_in_table_order_not_source_order`, `TestPick.test_drops_keys_not_in_table`, `TestPick.test_keeps_a_blank_the_portal_sent`, `TestPick.test_reads_back_the_other_way`, `TestGrouping.test_rows_group_under_their_key`, `TestGrouping.test_first_row_of_a_key_writes_the_header`

---

<a id="i-gstr1-058"></a>

### I-GSTR1-058 · Translate portal locations, dates and markers

`integration` · trigger `called-by:the GSTR-1 section readers and writers` · applies to GSTR-1 · India-specific · confidence high

Section readers and writers share five value transformations, each called separately. Reading expands a known state number to number, hyphen and state name, leaving an unknown number unchanged, converts a day-month-year date to year-month-day, and removes the row's `flag` marker where the reader asks for it. Writing keeps the part of the place of supply before the first hyphen, converts the date back to day-month-year, and removes `diff_percent` when it is missing or false, including zero.

**Conditions**

- Date conversion parses strictly, so a date in any other format raises an error.

**Evidence** [_shared.py L73–76](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L73-L76) `drop_flag`; [_shared.py L79–84](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L79-L84) `drop_zero_diff`; [_shared.py L90–94](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L90-L94) `pos_from_gov`; [_shared.py L97–99](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L97-L99) `pos_to_gov`; [_shared.py L102–104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L102-L104) `date_from_gov`; [_shared.py L107–108](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L107-L108) `date_to_gov`; [_shared.py L50–51](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L50-L51) `<module>`; [__init__.py L101–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L101-L140) `<module>`; [gstr1.py L117–117](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L117-L117) `<module>`

**Tests cited** `TestPlaceOfSupply.test_portal_number_becomes_the_stored_format`, `TestPlaceOfSupply.test_stored_format_goes_back_as_a_number`, `TestPlaceOfSupply.test_round_trips`, `TestFlag.test_never_reaches_canonical`, `TestFlag.test_survives_to_the_portal_when_the_export_sets_it`, `TestFlag.test_absent_when_not_set`

**Audit** round 1 (before the re-read): inaccurate

---

<a id="i-gstr1-059"></a>

### I-GSTR1-059 · Require a seller to determine supply type

`validation` · trigger `called-by:the other-consumer and advance writers` · applies to GSTR-1 · India-specific · confidence high

When a portal row is written, its supply type is INTRA if the shortened place of supply equals the first two characters of the seller GSTIN, and INTER otherwise, including for a blank place.

**Conditions**

- A non-empty `company_gstin` is required.

**Refused when**

- Without a company GSTIN the operation stops and explains that the seller registration is needed to determine the supply type.

**Evidence** [_shared.py L187–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L187-L192) `supply_type`

**Tests cited** `TestSupplyType.test_reads_the_seller_state_off_the_gstin`, `TestSupplyType.test_refuses_a_missing_seller`

---

<a id="i-gstr1-060"></a>

### I-GSTR1-060 · Map item wrappers and accumulate totals

`calculation` · trigger `called-by:the section readers (item reading and totals) and writers (item writing)` · applies to GSTR-1 · India-specific · confidence high

On reading, each item is taken from the nested `itm_det` object (wrapped sections) or from the item itself (flat sections), keeping only mapped keys and laying them over zero defaults, so an explicit null or blank from the portal replaces the zero. A missing or null item list is read as empty. The document totals then add every non-blank item amount, without rounding, to the existing total or zero: taxable value, integrated tax and cess always, and central and state tax only where the full five-amount table is used. On writing, items are mapped back and the named money fields rounded, and only wrapped items get a consecutive number starting at one.

**Conditions**

- A blank item amount adds nothing and does not create a total.

**Edge cases**

- A nested `itm_det` that is present but null fails the read.

**Formula**

New field total = existing amount or zero plus every applicable nonblank line amount.

**Evidence** [_shared.py L54–67](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L54-L67) `<module>`; [_shared.py L198–200](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L198-L200) `wrapped_items_from_gov`; [_shared.py L203–210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L203-L210) `wrapped_items_to_gov`; [_shared.py L213–215](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L213-L215) `flat_items_from_gov`; [_shared.py L218–219](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L218-L219) `flat_items_to_gov`; [steps.py L73–80](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L73-L80) `add_item_totals`; [gstr1.py L97–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L97-L126) `<module>`

**Tests cited** `TestItemTotals.test_item_amounts_pair_with_prefixed_invoice_totals`, `TestItemTotals.test_accumulates_rather_than_resets`, `TestItemTotals.test_tolerates_no_items`, `TestMoney.test_reading_does_not_round`, `TestMoney.test_writing_rounds`, `TestBlanksFromThePortal.test_a_null_amount_is_not_turned_into_a_zero`

**Audit** round 1 (before the re-read): inaccurate

---

<a id="i-gstr1-061"></a>

### I-GSTR1-061 · Transform selected signs

`calculation` · trigger `called-by:the credit and debit note and advance readers and writers` · applies to GSTR-1 · India-specific · confidence high

Sign conversion changes only nonblank selected fields, leaving other fields untouched. A multiplier of one returns the original row immediately. The unsigned helper uses absolute values on the same nonblank basis.

**Conditions**

- The field must be present and neither null nor empty. Zero is a real amount.

**Formula**

Transformed amount = amount times multiplier, or absolute amount for unsigned conversion.

**Evidence** [_shared.py L167–176](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L167-L176) `flip_signs`; [_shared.py L179–184](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L179-L184) `abs_amounts`; [steps.py L47–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L47-L52) `convert`; [steps.py L125–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/steps.py#L125-L126) `is_blank`

**Tests cited** `TestCreditNoteSigns.test_stored_negative`, `TestCreditNoteSigns.test_filed_unsigned`, `TestCreditNoteSigns.test_a_note_value_is_made_unsigned_before_it_is_rounded`, `TestCreditNoteSigns.test_debit_note_stays_positive`, `TestRoundTrip.test_adjusted_advances_are_stored_negative`

---

<a id="i-gstr1-062"></a>

### I-GSTR1-062 · Decode registered invoice types

`integration` · trigger `called-by:convert_to_internal_data_format` · applies to GSTR-1 · India-specific · confidence high

Give SEWP, SEWOP and DE precedence for paid SEZ, unpaid SEZ and deemed exports. Otherwise choose reverse-charge B2B for reverse flag Y and regular B2B for every other value. The separate type translation recognises R as regular along with the three special codes.

**Conditions**

- The special type must match exactly to override reverse charge.

**Evidence** [b2b.py L52–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/b2b.py#L52-L60) `subcategory_of`; [b2b.py L30–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/b2b.py#L30-L44) `<module>`; [gstr1.py L262–266](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L262-L266) `<module>`

**Tests cited** `TestB2B.test_convert_to_internal_data_format`

---

<a id="i-gstr1-063"></a>

### I-GSTR1-063 · Read registered invoices by buyer

`integration` · trigger `called-by:convert_to_internal_data_format` · applies to GSTR-1 · India-specific · confidence high

Copy buyer GSTIN, cached customer name and group errors to each invoice. Drop its marker, convert date and supply place, translate the type and read wrapped items with zero defaults for all five amounts. Accumulate full totals and index by the subtype from [I-GSTR1-062](/kb/rules/i-gstr1-1/#i-gstr1-062) and document number.

**Conditions**

- Only present nonblank values undergo conversion. Repeated numbers in a subtype overwrite earlier rows.

**Edge cases**

- An invoice with no items gets no totals.
- A portal field that is not in the registered-invoice key table is dropped on reading ([I-GSTR1-057](/kb/rules/i-gstr1-1/#i-gstr1-057)), so it is not sent back on writing.

**Evidence** [b2b.py L63–90](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/b2b.py#L63-L90) `to_canonical`; [b2b.py L67–74](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/b2b.py#L67-L74) `to_canonical.buyer`; [b2b.py L76–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/b2b.py#L76-L85) `to_canonical.read`; [b2b.py L11–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/b2b.py#L11-L49) `<module>`

**Tests cited** `TestMoney.test_reading_does_not_round`, `TestBlanksFromThePortal.test_a_null_amount_is_not_turned_into_a_zero`, `TestBlanksFromThePortal.test_an_invoice_with_no_items_still_reads`, `TestFlag.test_never_reaches_canonical`, `TestB2B.test_convert_to_internal_data_format`

---

<a id="i-gstr1-064"></a>

### I-GSTR1-064 · Write registered invoices

`integration` · trigger `called-by:convert_to_gov_data_format` · applies to GSTR-1 · India-specific · confidence high

Group invoices by customer GSTIN, sending that identifier as header. Encode dates, places and invoice types in reverse, wrap and number items and round face value, differential percentage and all five item amounts to two decimals. Remove a false rounded differential and preserve an explicitly supplied marker.

**Conditions**

- Only fields present in the mapping are exported.

**Edge cases**

- A stored invoice type that is not one of the four known labels is sent unchanged; unlike the note writer ([I-GSTR1-070](/kb/rules/i-gstr1-1/#i-gstr1-070)), the older deemed-export label is not translated here.
- A row without a customer GSTIN field fails, because the group key reads it directly.

**Evidence** [b2b.py L93–110](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/b2b.py#L93-L110) `to_gov`; [b2b.py L94–102](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/b2b.py#L94-L102) `to_gov.write`; [b2b.py L11–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/b2b.py#L11-L49) `<module>`; [_shared.py L122–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L122-L124) `money`

**Tests cited** `TestMoney.test_writing_rounds`, `TestFlag.test_survives_to_the_portal_when_the_export_sets_it`, `TestFlag.test_absent_when_not_set`, `TestZeroDifference.test_dropped_by_every_category_that_maps_it`, `TestB2B.test_convert_to_gov_data_format`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr1-065"></a>

### I-GSTR1-065 · Read large consumer invoices

`integration` · trigger `called-by:convert_to_internal_data_format` · applies to GSTR-1 · India-specific · confidence high

Expand the group’s supply place, add the large consumer type and group errors, discard the invoice flag and convert its date. Read wrapped items with zero defaults for taxable amount, integrated tax and cess. Add only these three totals and index by invoice number.

**Conditions**

- Empty invoice groups contribute nothing. Duplicate numbers overwrite.

**Evidence** [b2cl.py L32–55](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/b2cl.py#L32-L55) `to_canonical`; [b2cl.py L35–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/b2cl.py#L35-L41) `to_canonical.state`; [b2cl.py L43–50](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/b2cl.py#L43-L50) `to_canonical.read`; [b2cl.py L10–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/b2cl.py#L10-L29) `<module>`

**Tests cited** `TestB2CL.test_convert_to_internal_data_format`

---

<a id="i-gstr1-066"></a>

### I-GSTR1-066 · Write large consumer invoices

`integration` · trigger `called-by:convert_to_gov_data_format` · applies to GSTR-1 · India-specific · confidence high

Group by stored place and send the number in the group header. Translate dates and wrap numbered items. Round document amount, differential, taxable value, integrated tax and cess to two places and remove a false differential.

**Conditions**

- Only mapped fields are emitted. The item table omits central and state taxes.

**Evidence** [b2cl.py L58–73](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/b2cl.py#L58-L73) `to_gov`; [b2cl.py L59–65](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/b2cl.py#L59-L65) `to_gov.write`; [b2cl.py L10–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/b2cl.py#L10-L29) `<module>`; [_shared.py L122–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L122-L124) `money`

**Tests cited** `TestZeroDifference.test_dropped_by_every_category_that_maps_it`, `TestB2CL.test_convert_to_gov_data_format`

---

<a id="i-gstr1-067"></a>

### I-GSTR1-067 · Read other consumer totals

`integration` · trigger `called-by:convert_to_internal_data_format` · applies to GSTR-1 · India-specific · confidence high

Each other-consumer entry keeps only the marker, taxable value, type, differential percentage, place, rate, four tax amounts and the two error fields. The marker is then removed and a non-blank place code expanded. The row is appended to a list keyed by place (empty string if missing) and the rate as a floating number, joined with a spaced hyphen, under the other-consumer subcategory.

**Conditions**

- Repeated keys append instead of overwriting.

**Edge cases**

- Other portal fields, such as the supply type, are dropped; the writer derives the supply type again.
- A missing rate is keyed as zero.

**Evidence** [b2cs.py L43–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/b2cs.py#L43-L52) `to_canonical`; [b2cs.py L38–40](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/b2cs.py#L38-L40) `group_key`; [b2cs.py L11–26](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/b2cs.py#L11-L26) `<module>`

**Tests cited** `TestBlanksFromThePortal.test_a_null_place_of_supply_still_reads`, `TestB2CS.test_convert_to_internal_data_format`

---

<a id="i-gstr1-068"></a>

### I-GSTR1-068 · Write other consumer totals

`integration` · trigger `called-by:convert_to_gov_data_format` · applies to GSTR-1 · India-specific · confidence high

One flat portal row is written for each stored row; rows with the same place and rate are not added together. Taxable value, differential percentage and the four tax amounts are rounded to two places (the rate is not), the place is shortened, a false differential is removed and the supply type is derived as in [I-GSTR1-059](/kb/rules/i-gstr1-1/#i-gstr1-059). Stored error fields and the marker are copied if present.

**Conditions**

- The seller must be present for supply classification.

**Refused when**

- A missing seller GSTIN stops the export with the supply-type message of [I-GSTR1-059](/kb/rules/i-gstr1-1/#i-gstr1-059).
- A row with no place of supply field at all fails with a missing-key error.

**Evidence** [b2cs.py L55–66](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/b2cs.py#L55-L66) `to_gov`; [b2cs.py L56–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/b2cs.py#L56-L64) `to_gov.write`; [b2cs.py L13–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/b2cs.py#L13-L35) `<module>`; [_shared.py L122–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L122-L124) `money`; [_shared.py L187–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L187-L192) `supply_type`

**Tests cited** `TestZeroDifference.test_dropped_by_every_category_that_maps_it`, `TestB2CS.test_convert_to_gov_data_format`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr1-069"></a>

### I-GSTR1-069 · Read signed registered notes

`integration` · trigger `called-by:convert_to_internal_data_format` · applies to GSTR-1 · India-specific · confidence high

Use buyer GSTIN, resolved name and group errors as defaults. Remove the flag and translate C and D to credit and debit, invoice type to its registered label, date to internal order and place to its full form. Negate face value and all five wrapped item amounts for C only, then accumulate the signed amounts and index by note number.

**Conditions**

- A note type is required for the sign test. Missing items produce an empty list. Other type codes keep their sign.

**Evidence** [cdnr.py L58–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/cdnr.py#L58-L92) `to_canonical`; [cdnr.py L62–69](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/cdnr.py#L62-L69) `to_canonical.buyer`; [cdnr.py L71–87](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/cdnr.py#L71-L87) `to_canonical.read`; [cdnr.py L14–50](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/cdnr.py#L14-L50) `<module>`; [cdnr.py L53–55](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/cdnr.py#L53-L55) `sign`; [b2b.py L31–36](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/b2b.py#L31-L36) `<module>`

**Tests cited** `TestCreditNoteSigns.test_stored_negative`, `TestCreditNoteSigns.test_registered_and_unregistered_notes_share_one_note_type_table`, `TestCreditNoteSigns.test_debit_note_stays_positive`, `TestCDNR.test_convert_to_internal_data_format`

---

<a id="i-gstr1-070"></a>

### I-GSTR1-070 · File registered notes unsigned

`integration` · trigger `called-by:convert_to_gov_data_format` · applies to GSTR-1 · India-specific · confidence high

Group by customer registration. Map transaction and invoice types back to codes, accepting the legacy deemed-export subtype as DE as well. Convert date and place. Take absolute face and item amounts before rounding to two places, round the differential without taking its absolute value and omit it if false. Wrap and number the copied items.

**Conditions**

- Every input must supply a buyer identifier and item collection.

**Evidence** [cdnr.py L95–115](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/cdnr.py#L95-L115) `to_gov`; [cdnr.py L96–107](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/cdnr.py#L96-L107) `to_gov.write`; [cdnr.py L14–50](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/cdnr.py#L14-L50) `<module>`; [b2b.py L31–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/b2b.py#L31-L37) `<module>`; [_shared.py L122–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L122-L124) `money`

**Tests cited** `TestCreditNoteSigns.test_filed_unsigned`, `TestCreditNoteSigns.test_deemed_export_note_files_the_portal_code`, `TestCreditNoteSigns.test_a_note_value_is_made_unsigned_before_it_is_rounded`, `TestCreditNoteSigns.test_a_note_stored_with_the_old_label_still_files_the_portal_code`, `TestWritingLeavesStoredRowsAlone.test_no_writer_changes_the_rows_it_was_given`, `TestCDNR.test_convert_to_gov_data_format`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-071"></a>

### I-GSTR1-071 · Read unregistered notes

`integration` · trigger `called-by:convert_to_internal_data_format` · applies to GSTR-1 · India-specific · confidence high

Remove the marker, keep row errors and translate note type, date and place on individual notes. A C credit negates document value and each wrapped item’s taxable amount, integrated tax and cess. Other notes keep their signs. Accumulate those three totals and index by document number.

**Conditions**

- The sign test requires note type. Missing items become an empty list.

**Evidence** [cdnur.py L44–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/cdnur.py#L44-L64) `to_canonical`; [cdnur.py L14–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/cdnur.py#L14-L41) `<module>`; [cdnr.py L38–50](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/cdnr.py#L38-L50) `<module>`; [cdnr.py L53–55](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/cdnr.py#L53-L55) `sign`

**Tests cited** `TestCreditNoteSigns.test_registered_and_unregistered_notes_share_one_note_type_table`, `TestCDNUR.test_convert_to_internal_data_format`

---

<a id="i-gstr1-072"></a>

### I-GSTR1-072 · Write unregistered and export notes

`integration` · trigger `called-by:convert_to_gov_data_format` · applies to GSTR-1 · India-specific · confidence high

Emit individual notes with coded note type and translated date and place. Remove the place entirely for EXPWP and EXPWOP. Take absolute document value and taxable amount, integrated tax and cess on copied items before rounding to two decimals. Wrap items, round the differential and omit it if false.

**Conditions**

- Only the two export types suppress place. The writer expects items.

**Evidence** [cdnur.py L67–83](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/cdnur.py#L67-L83) `to_gov`; [cdnur.py L68–81](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/cdnur.py#L68-L81) `to_gov.write`; [cdnur.py L14–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/cdnur.py#L14-L41) `<module>`; [_shared.py L122–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L122-L124) `money`

**Tests cited** `TestCreditNoteSigns.test_a_note_value_is_made_unsigned_before_it_is_rounded`, `TestCategoryRules.test_an_export_credit_note_reports_no_place_of_supply`, `TestCDNUR.test_convert_to_gov_data_format`

---

<a id="i-gstr1-073"></a>

### I-GSTR1-073 · Read export groups

`integration` · trigger `called-by:convert_to_internal_data_format` · applies to GSTR-1 · India-specific · confidence high

For each group, create the bucket for its export type before reading its invoices, so an empty group still leaves a bucket. WPAY and WOPAY map to paid and unpaid export subtypes while the original code remains the document type. Carry group errors, discard markers, translate document and shipping dates, retain port and shipping number and read flat items. Accumulate taxable amount, integrated tax and cess, indexing by invoice number.

**Conditions**

- Unknown types use their original key. Groups without invoices retain empty buckets.

**Evidence** [exports.py L45–71](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/exports.py#L45-L71) `to_canonical`; [exports.py L13–42](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/exports.py#L13-L42) `<module>`

**Tests cited** `TestCategoryRules.test_an_export_type_with_no_invoices_still_gets_a_bucket`, `TestExports.test_convert_to_internal_data_format`

---

<a id="i-gstr1-074"></a>

### I-GSTR1-074 · Write export groups

`integration` · trigger `called-by:convert_to_gov_data_format` · applies to GSTR-1 · India-specific · confidence high

Group by stored document type and use its code as the export header. Convert invoice and shipping dates to day-first form. Keep the items flat and round face value, taxable value, integrated tax and cess to two places.

**Conditions**

- Only present mapped fields are sent.

**Evidence** [exports.py L74–90](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/exports.py#L74-L90) `to_gov`; [exports.py L75–82](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/exports.py#L75-L82) `to_gov.write`; [exports.py L13–42](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/exports.py#L13-L42) `<module>`; [_shared.py L122–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L122-L124) `money`

**Tests cited** `TestExports.test_convert_to_gov_data_format`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr1-075"></a>

### I-GSTR1-075 · Expand advance items into signed records

`integration` · trigger `called-by:convert_to_internal_data_format` · applies to GSTR-1 · India-specific · confidence high

Drop the entry marker, expand the supply location and remove the item list from the header. Read flat lines with zero defaults for advance and four taxes. Combine each with the header, letting item fields win. Store a singleton list under place or empty string and floating rate separated by a spaced hyphen.

**Conditions**

- Receipts have multiplier 1 and adjustments -1 for the five amounts. A repeated place and rate replaces the previous list. No items produce no rows.

**Evidence** [advances.py L63–76](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/advances.py#L63-L76) `to_canonical`; [advances.py L58–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/advances.py#L58-L60) `group_key`; [advances.py L97–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/advances.py#L97-L98) `received_to_canonical`; [advances.py L105–106](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/advances.py#L105-L106) `adjusted_to_canonical`; [advances.py L16–36](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/advances.py#L16-L36) `<module>`

**Tests cited** `TestBlanksFromThePortal.test_a_null_place_of_supply_still_reads`, `TestRoundTrip.test_adjusted_advances_are_stored_negative`, `TestAT.test_convert_to_internal_data_format`, `TestTXPD.test_convert_to_internal_data_format`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-076"></a>

### I-GSTR1-076 · Regroup advances by supply place

`integration` · trigger `called-by:convert_to_gov_data_format` · applies to GSTR-1 · India-specific · confidence high

Each stored advance row is copied and multiplied by the sign for its table (advances received keep their sign, adjustments are negated). Advance amount, four taxes and differential percentage are rounded to two places, a false differential is removed, the place is shortened and the supply type derived as in [I-GSTR1-059](/kb/rules/i-gstr1-1/#i-gstr1-059). The integrated, cess, central, state, advance and rate fields are moved into an item, and the rows are grouped by stored place of supply under the header of the first row of that place (see [I-GSTR1-303](/kb/rules/i-gstr1-3/#i-gstr1-303)). The stored row is not changed.

**Conditions**

- All six item fields must be extractable. Receipt and adjustment writers use opposite multipliers.

**Refused when**

- A missing seller GSTIN stops the export under [I-GSTR1-059](/kb/rules/i-gstr1-1/#i-gstr1-059).
- A row without a place of supply field, or lacking any of the six item fields, fails with a missing-key error.

**Evidence** [advances.py L79–94](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/advances.py#L79-L94) `to_gov`; [advances.py L101–102](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/advances.py#L101-L102) `received_to_gov`; [advances.py L109–110](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/advances.py#L109-L110) `adjusted_to_gov`; [advances.py L16–55](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/advances.py#L16-L55) `<module>`; [_shared.py L122–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L122-L124) `money`; [_shared.py L187–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L187-L192) `supply_type`

**Tests cited** `TestRoundTrip.test_every_category`, `TestZeroDifference.test_dropped_by_every_category_that_maps_it`, `TestWritingLeavesStoredRowsAlone.test_no_writer_changes_the_rows_it_was_given`, `TestAT.test_convert_to_gov_data_format`, `TestTXPD.test_convert_to_gov_data_format`

---

<a id="i-gstr1-077"></a>

### I-GSTR1-077 · Read nonempty nil supplies

`calculation` · trigger `called-by:convert_to_internal_data_format` · applies to GSTR-1 · India-specific · confidence high

Attach header errors and translate supply codes INTRB2B and INTRB2C to interstate registered and unregistered, and INTRAB2B and INTRAB2C to the corresponding intrastate descriptions. Append survivors under their type, keeping unknown codes unchanged.

**Conditions**

- Omit rows where exempt, nil and non-GST amounts are all false.

**Formula**

Taxable total = sum of the three amounts with blanks as zero rounded to 2 decimals.

**Evidence** [nil_rated.py L33–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/nil_rated.py#L33-L53) `to_canonical`; [nil_rated.py L9–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/nil_rated.py#L9-L30) `<module>`; [_shared.py L135–137](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L135-L137) `sum_money`

**Tests cited** `TestCategoryRules.test_a_nil_rated_line_with_nothing_in_it_is_dropped`, `TestNilRated.test_convert_to_internal_data_format`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-078"></a>

### I-GSTR1-078 · Write nil supplies

`integration` · trigger `called-by:convert_to_gov_data_format` · applies to GSTR-1 · India-specific · confidence high

Under the invoice list translate the four supply descriptions back to codes and round exempt, nil and non-GST amounts to two decimals. Omit the calculated taxable total and header errors.

**Conditions**

- Every supplied row is mapped without repeating the empty-row test.

**Evidence** [nil_rated.py L56–63](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/nil_rated.py#L56-L63) `to_gov`; [nil_rated.py L57–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/nil_rated.py#L57-L61) `to_gov.write`; [nil_rated.py L9–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/nil_rated.py#L9-L30) `<module>`; [_shared.py L122–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L122-L124) `money`

**Tests cited** `TestNilRated.test_convert_to_gov_data_format`

---

<a id="i-gstr1-079"></a>

### I-GSTR1-079 · Read operator sections

`integration` · trigger `called-by:convert_to_internal_data_format` · applies to GSTR-1 · India-specific · confidence high

Map `clttx` to the collection subtype and `paytx` to the payment subtype. Use the subtype as document type, keep operator registration, net supply and the four named taxes, and discard flags. Key each record by operator GSTIN with an empty fallback.

**Conditions**

- Unknown section names pass through. Repeated registrations overwrite within the section.

**Evidence** [supecom.py L30–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/supecom.py#L30-L43) `to_canonical`; [supecom.py L9–27](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/supecom.py#L9-L27) `<module>`; [gstr1.py L109–131](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L109-L131) `<module>`; [gstr1.py L164–171](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L164-L171) `<module>`

**Tests cited** `TestSUPECOM.test_convert_to_internal_data_format`

---

<a id="i-gstr1-080"></a>

### I-GSTR1-080 · Write operator sections

`integration` · trigger `called-by:convert_to_gov_data_format` · applies to GSTR-1 · India-specific · confidence high

Each stored operator row is placed under `clttx` or `paytx` according to its document type, an unrecognised type becoming its own key. Only mapped fields that the row has are sent: operator GSTIN, net supply value, the four tax amounts and the `flag` marker, which carries a delete instruction. Only the net supply value is rounded, to two places.

**Conditions**

- An unrecognised document type becomes its own section key.

**Refused when**

- A row without a document type fails with a missing-key error.

**Edge cases**

- Tax amounts are sent with their stored precision.

**Evidence** [supecom.py L46–55](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/supecom.py#L46-L55) `to_gov`; [supecom.py L9–27](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/supecom.py#L9-L27) `<module>`; [_shared.py L122–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L122-L124) `money`

**Tests cited** `TestSUPECOM.test_convert_to_gov_data_format`

**Audit** round 1 (before the re-read): incomplete

---

<a id="i-gstr1-081"></a>

### I-GSTR1-081 · Read serial ranges by nature

`integration` · trigger `called-by:convert_to_internal_data_format` · applies to GSTR-1 · India-specific · confidence high

Issued-document groups are read from `doc_det`, each with its range list `docs`. Numeric codes 1 to 12 become, in order, outward supply invoices, unregistered inward invoices, revised invoice, debit note, credit note, receipt voucher, payment voucher, refund voucher, job work challan, supply-on-approval challan, liquid gas challan and other challan; any other value is kept as it is, and a missing code is an empty string. Each range keeps first and last serial, total, cancelled and net counts, is keyed by nature and first serial joined with a spaced hyphen, and replaces an earlier range with the same key.

**Conditions**

- Both the nature and the first serial must be strings to build the key.

**Refused when**

- An unknown integer nature code, or a missing or non-string first serial, makes the read fail.
- A payload without `doc_det`, or a group without `docs`, fails.

**Edge cases**

- An empty nature is dropped from the stored row, so writing that row back fails.

**Evidence** [doc_issue.py L40–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/doc_issue.py#L40-L52) `to_canonical`; [doc_issue.py L11–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/doc_issue.py#L11-L34) `<module>`; [gstr1.py L149–151](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L149-L151) `<module>`

**Tests cited** `TestDOC_ISSUE.test_convert_to_internal_data_format`

**Audit** round 1 (before the re-read): inaccurate

---

<a id="i-gstr1-082"></a>

### I-GSTR1-082 · Send reportable document ranges

`integration` · trigger `called-by:convert_to_gov_data_format` · applies to GSTR-1 · India-specific · confidence high

Skip rows whose document type starts with the report exclusion prefix. Group others by nature in encounter order, reverse the nature code mapping and number ranges from one within each group. Send the endpoints and counts recalculated by [I-GSTR1-083](/kb/rules/i-gstr1-1/#i-gstr1-083).

**Conditions**

- Only nonexcluded rows enter the groups. Unrecognised nature values are sent unchanged.

**Edge cases**

- If every range is excluded the section is still written, with an empty `doc_det` list.
- A range number restarts at one for each nature.
- Draft counts and the series name are not sent.

**Evidence** [doc_issue.py L55–75](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/doc_issue.py#L55-L75) `to_gov`; [doc_issue.py L11–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/doc_issue.py#L11-L37) `<module>`; [gstr1.py L149–151](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L149-L151) `<module>`

**Tests cited** `TestCategoryRules.test_a_range_excluded_from_the_report_is_not_filed`, `TestDOC_ISSUE.test_convert_to_gov_data_format`

---

<a id="i-gstr1-083"></a>

### I-GSTR1-083 · Treat drafts as cancellations for filing

`calculation` · trigger `called-by:convert_to_gov_data_format` · applies to GSTR-1 · India-specific · confidence high

Return a fresh range record with drafts added to cancellations and net issue recomputed. The input remains unchanged so a repeated export of that input does not double count drafts.

**Conditions**

- False or absent draft and cancellation counts are zero. Total count is required.

**Formula**

Reported cancellations = cancellations plus drafts. Net issue = total count minus reported cancellations.

**Evidence** [doc_issue.py L78–86](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/doc_issue.py#L78-L86) `net_issued`

**Tests cited** `TestWritingLeavesStoredRowsAlone.test_a_draft_is_counted_as_cancelled_once`, `TestWritingLeavesStoredRowsAlone.test_no_writer_changes_the_rows_it_was_given`

---

<a id="i-gstr1-084"></a>

### I-GSTR1-084 · Read old and split HSN payloads

`calculation` · trigger `called-by:convert_to_internal_data_format` · applies to GSTR-1 · India-specific · confidence high

The HSN payload may be one object or a sequence of objects. Only the `hsn_b2b`, `hsn_b2c` and older `data` lists are read, as their three subcategories. Each entry keeps its mapped fields over the payload-level error code, error message and subcategory, a non-blank unit is converted ([I-GSTR1-086](/kb/rules/i-gstr1-1/#i-gstr1-086)), and the document value is computed. When there is a trimmed error message and an HSN code, the code is put in front of the message. Rows are keyed by HSN code, converted unit and floating rate joined with spaced hyphens; a later row with the same key replaces the earlier one, also across repeated payloads, without adding amounts.

**Conditions**

- Other keys of a payload are ignored.
- A missing or empty unit is keyed as the Other unit but stays absent or empty in the row.

**Refused when**

- An explicit null HSN code or unit fails while the key is built.

**Edge cases**

- Error fields on individual entries are not kept; only the payload-level ones are.

**Formula**

Document value = taxable amount plus integrated, central, state and cess amounts, treating false values as zero and rounding the sum to 2 places.

**Evidence** [hsn.py L63–94](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/hsn.py#L63-L94) `to_canonical`; [hsn.py L52–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/hsn.py#L52-L60) `group_key`; [hsn.py L18–40](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/hsn.py#L18-L40) `<module>`; [_shared.py L135–137](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L135-L137) `sum_money`; [gstr1.py L137–141](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L137-L141) `<module>`; [gstr1.py L173–174](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L173-L174) `<module>`

**Tests cited** `TestCategoryRules.test_a_repeated_hsn_section_merges_instead_of_replacing`, `TestHSNSUM.test_convert_to_internal_data_format`, `TestHSNSUM_With_Bifurcation.test_convert_to_internal_data_format`, `TestHSNSUMError.test_convert_to_internal_data_format`

**Audit** round 1 (before the re-read): incomplete

---

<a id="i-gstr1-085"></a>

### I-GSTR1-085 · Write HSN section counters and descriptions

`integration` · trigger `called-by:convert_to_gov_data_format` · applies to GSTR-1 · India-specific · confidence high

Resolve the output section from the row’s document type, defaulting to legacy HSN and passing unknown names through. Increment a separate one-based counter per section. Round quantity and the five monetary fields to two places and convert units. Strip surrounding whitespace from nonblank descriptions, retain the first 30 characters and trim trailing whitespace again.

**Conditions**

- Missing or false type selects the legacy section. Unit and description conversion skip blanks.

**Evidence** [hsn.py L97–113](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/hsn.py#L97-L113) `to_gov`; [hsn.py L18–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/hsn.py#L18-L49) `<module>`; [__init__.py L44–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/__init__.py#L44-L45) `truncate_hsn_description`; [__init__.py L25–25](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/__init__.py#L25-L25) `<module>`; [_shared.py L122–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L122-L124) `money`

**Tests cited** `TestCategoryRules.test_a_service_hsn_reports_no_unit`, `TestCategoryRules.test_an_hsn_description_is_trimmed_then_capped_at_thirty`, `TestCategoryRules.test_each_hsn_section_numbers_its_rows_from_one`, `TestHSNSUM.test_convert_to_gov_data_format`, `TestHSNSUM_With_Bifurcation.test_convert_to_gov_data_format`

---

<a id="i-gstr1-086"></a>

### I-GSTR1-086 · Translate HSN units in both directions

`integration` · trigger `called-by:the HSN reader and writer` · applies to GSTR-1 · India-specific · confidence high

Uppercase the unit. A hyphenated value normally becomes the part before the first hyphen, while a recognised bare code becomes code and description joined by a hyphen. An unknown bare value becomes the full OTH unit. On output only, a hyphenated unit and a present HSN starting with 99 yield NA instead.

**Conditions**

- The service override requires both a hyphen and the matching HSN prefix. An absent unit in the grouping key is converted from an empty string.

**Evidence** [hsn.py L97–113](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/hsn.py#L97-L113) `to_gov`; [hsn.py L52–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/hsn.py#L52-L60) `group_key`; [__init__.py L1040–1042](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1040-L1042) `uom_from_gov`; [__init__.py L1045–1050](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1045-L1050) `uom_to_gov`; [__init__.py L1053–1062](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1053-L1062) `_uom`; [__init__.py L1530–1530](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1530-L1530) `<module>`; [__init__.py L153–199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L153-L199) `<module>`

**Tests cited** `TestCategoryRules.test_a_service_hsn_reports_no_unit`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr1-088"></a>

### I-GSTR1-088 · Correct document and nil summary measures

`calculation` · trigger `called-by:read_row` · applies to GSTR-1 · India-specific · confidence high

For issued documents override record count with net documents issued or zero if missing. For nil supplies reconstruct taxable value from the exempt, nil and non-GST figures. Leave other sections’ mapped totals alone.

**Conditions**

- The section code must be `DOC_ISSUE` or NIL for the corresponding override.

**Formula**

Nil taxable amount = sum of `ttl_expt_amt`, `ttl_nilsup_amt` and `ttl_ngsup_amt` rounded to 2 decimals with blanks as zero.

**Evidence** [summary.py L132–146](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/summary.py#L132-L146) `read_row`; [summary.py L20–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/summary.py#L20-L47) `<module>`; [_shared.py L135–137](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L135-L137) `sum_money`

**Tests cited** `TestSummary.test_document_ranges_count_what_was_issued`, `TestRETSUM.test_nil_section_summarized_without_records`, `TestRETSUM.test_empty_nil_section_excluded`, `TestRETSUM.test_convert_to_internal_data_format`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-089"></a>

### I-GSTR1-089 · Require export and operator summary breakdowns

`integration` · trigger `called-by:to_canonical` · applies to GSTR-1 · India-specific · confidence high

Each portal summary line is indexed by the translated name of its section. For `EXP`, `EXPA`, `SUPECOM` and `SUPECOMA` each entry of `sub_sections` is also read and indexed, its name coming from its line type or else its section name. Export breakdowns `EXPWP` and `EXPWOP` mean paid and unpaid; operator breakdowns `SUPECOM_14A` and `SUPECOM_14B` mean collection and payment, and the amended operator parent also accepts the `SUPECOMA_14A` and `SUPECOMA_14B` spellings. If any of these four sections has no or an empty breakdown, the reader returns an empty result for the whole summary, discarding all other sections. Under `EXPA` and `SUPECOMA` the breakdown names are marked as amended.

**Conditions**

- Only EXP, EXPA, SUPECOM and SUPECOMA require `sub_sections`. Unknown child names pass through.

**Edge cases**

- The rule applies even to a breakdown-carrying section with zero records.
- An unknown breakdown code is used as its name.
- With the summary discarded, a filed return's overview is computed from the stored subcategory rows instead.

**Evidence** [summary.py L149–171](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/summary.py#L149-L171) `to_canonical`; [summary.py L99–119](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/summary.py#L99-L119) `<module>`; [summary.py L17–24](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/summary.py#L17-L24) `<module>`; [generate_gstr_1.py L55–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L55-L60) `SummarizeGSTR1.get_summarized_data`

**Tests cited** `TestSummary.test_an_amended_ecommerce_section_names_its_subsections`, `TestSummary.test_a_summary_without_subsections_falls_back_to_our_own`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-090"></a>

### I-GSTR1-090 · Render portal summary hierarchy

`report` · trigger `called-by:to_overview, reached through summarize_retsum_data for the filed overview, the pre-filing comparison and amendment liability` · applies to GSTR-1 · India-specific · confidence high

The summary rows are indexed by description, a later row winning. Categories are visited in this order: registered invoices, large consumer, exports, other consumer, nil, registered notes, unregistered notes, advances received, advances adjusted, documents issued, HSN and e-commerce operator. A present category whose measure is not zero is emitted at depth 0, followed by each of its present, non-zero subcategories at depth 1, even where category and subcategory share a name. Only the depth-1 rows carry inclusion flags: HSN, documents issued and operator collection are excluded from both the taxable and tax totals, and registered reverse charge and operator payment from the tax total only. The amendment line of [I-GSTR1-091](/kb/rules/i-gstr1-1/#i-gstr1-091) is added at the end.

**Conditions**

- No input rows gives an empty overview.
- A missing or zero category also skips its subcategories.
- The measure is the sum of record count, taxable value and four taxes, blanks as zero, rounded to two places.

**Edge cases**

- Values that offset one another in that sum make a row count as empty.

**Evidence** [summary.py L179–216](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/summary.py#L179-L216) `to_overview`; [summary.py L174–176](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/summary.py#L174-L176) `total_of`; [summary.py L121–129](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/summary.py#L121-L129) `<module>`; [gstr_1_json_map.py L78–79](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_json_map.py#L78-L79) `summarize_retsum_data`; [gstr1.py L298–317](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L298-L317) `<module>`; [gstr1.py L367–379](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L367-L379) `<module>`; [_shared.py L135–137](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L135-L137) `sum_money`

**Tests cited** `TestSummary.test_overview_indents_subcategories_under_their_category`, `TestRETSUM.test_nil_section_summarized_without_records`, `TestRETSUM.test_empty_nil_section_excluded`

**Audit** round 1 (before the re-read): incomplete

---

<a id="i-gstr1-091"></a>

### I-GSTR1-091 · Collapse amendment liability in the portal overview

`calculation` · trigger `called-by:to_overview` · applies to GSTR-1 · India-specific · confidence high

Amendments are not listed per category. For every base category that is present, even one whose own measure is zero, the fields of its amended parent row are added to one accumulator. If the accumulator's measure is not zero, a closing row for net amendment liability is appended at depth 0, flagged to count in both the taxable and tax totals, with its record count reset to 0.

**Conditions**

- A missing base category prevents that amendment from contributing. A zero combined test suppresses the closing row.

**Edge cases**

- The measure includes the record count, so amendments that carry records but no amounts still produce a zero-value line.
- Amended subcategory rows are not added separately; only the amended parent rows are.

**Formula**

Sum each of record count, taxable value and four taxes independently with false values as zero. The test is their combined sum rounded to 2 places.

**Evidence** [summary.py L179–230](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/summary.py#L179-L230) `to_overview`; [summary.py L121–129](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/summary.py#L121-L129) `<module>`; [summary.py L174–176](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/summary.py#L174-L176) `total_of`; [_shared.py L135–137](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/sections/_shared.py#L135-L137) `sum_money`

**Tests cited** `TestSummary.test_amendments_collapse_into_one_closing_line`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr1-092"></a>

### I-GSTR1-092 · Initialise the general government mapper

`defaulting` · trigger `called-by:ITC04DataMapper` · applies to ITC-04 data mappings · India-specific · confidence high

A new government data mapper builds one zero total per default item amount, named `total_` plus the item field, starts with empty value formatters and ignore tests for both directions, and reverses the state table so a state number gives the state name. The base class declares no default amounts, so only subclasses such as ITC-04 have totals.

**Evidence** [gstr_mapper_utils.py L15–25](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_mapper_utils.py#L15-L25) `GovDataMapper.__init__`; [gstr_mapper_utils.py L103–104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_mapper_utils.py#L103-L104) `GovDataMapper.set_total_defaults`; [gstr_mapper_utils.py L106–107](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_mapper_utils.py#L106-L107) `GovDataMapper.reverse_dict`; [gstr_mapper_utils.py L9–13](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_mapper_utils.py#L9-L13) `<module>`; [itc_04_json_map.py L19–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_json_map.py#L19-L32) `<module>`

**Audit** round 1 (before the re-read): inaccurate

---

<a id="i-gstr1-093"></a>

### I-GSTR1-093 · Apply the general mapper’s directional rules

`integration` · trigger `called-by:ITC04DataMapper conversion methods` · applies to ITC-04 data mappings · India-specific · confidence high

The general mapper converts one record. It first copies the caller's defaults that are truthy or equal to zero. It then walks the key table, reversed when writing for the government, and uses that direction's value formatters and ignore tests. A key is skipped when its ignore test returns true, when it is `flag` while reading into the internal form (the flag is kept when writing), when it is a discard-if-zero field with a false value, or when the value is missing, null or otherwise empty (zero and False are kept). Otherwise the value is passed with the whole record to the formatter if there is one, else copied, and destination fields listed as float fields are rounded to two places.

**Conditions**

- `for_gov` is false unless the caller sets it.
- A missing input field reads as an empty string and so leaves any default in place.

**Edge cases**

- The ITC-04 float fields are portal field names, so this rounding takes effect when writing for the government, not when reading.
- Defaults are not rounded.

**Evidence** [gstr_mapper_utils.py L27–91](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_mapper_utils.py#L27-L91) `GovDataMapper.format_data`; [gstr_mapper_utils.py L106–107](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_mapper_utils.py#L106-L107) `GovDataMapper.reverse_dict`; [itc_04_json_map.py L34–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_json_map.py#L34-L41) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-094"></a>

### I-GSTR1-094 · Accumulate configured general mapper totals

`calculation` · trigger `called-by:RMSent.convert_to_internal_data_format` · applies to ITC-04 data mappings · India-specific · confidence high

After a raw-materials-sent record is mapped, each field of each of its items is added, without rounding, to the record's `total_` field of the same name when that total is one of the configured ones (for ITC-04: taxable value, the three tax fields and cess amount). Repeated calls keep accumulating.

**Conditions**

- A missing or empty item list leaves the record unchanged.

**Edge cases**

- An item value that is present but null makes the addition fail.

**Formula**

Total = previous total (0 if absent) + item value

**Evidence** [gstr_mapper_utils.py L95–101](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_mapper_utils.py#L95-L101) `GovDataMapper.update_totals`; [gstr_mapper_utils.py L103–104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_mapper_utils.py#L103-L104) `GovDataMapper.set_total_defaults`; [itc_04_json_map.py L26–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_json_map.py#L26-L32) `<module>`; [itc_04_json_map.py L193–198](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_04/itc_04_json_map.py#L193-L198) `RMSent.convert_to_internal_data_format`

---

<a id="i-gstr1-095"></a>

### I-GSTR1-095 · Identify a return log

`naming` · trigger `called-by:get_gst_return_log` · applies to GST Return Log · India-specific · confidence high

A GST Return Log uses required read-only return type, return period and GSTIN joined by hyphens as its name. Return an existing document unchanged and ignore any supplied overrides. Otherwise split the name into exactly those three parts, resolve Company by registration, apply caller overrides and insert. Company, filing status and preference, filing date and acknowledgement are optional read-only fields.

**Conditions**

- Overrides apply only on creation. The name must split into three components.

**Refused when**

- A new log’s company lookup requires Company read permission and rejects a caller without it.
- The new log is saved with an ordinary insert, so the framework’s create permission check applies to the caller.

**Edge cases**

- An existing log is returned by the lookup without an explicit permission check.
- A registration with no matching Company leaves the company field empty.

**Porting notes**

- Existence testing and insertion are separate, so competing creators may race.

**Evidence** [gst_return_log.py L383–397](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L383-L397) `get_gst_return_log`; [gst_return_log.json L1–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.json#L1-L44) `<module>`; [gst_return_log.json L51–103](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.json#L51-L103) `<module>`; [gst_return_log.json L197–210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.json#L197-L210) `<module>`; [__init__.py L274–296](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L274-L296) `get_party_for_gstin`; [gst_return_log.json L262–264](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.json#L262-L264) `<module>`

**Tests cited** `TestGSTReturnLog.test_add_comment_creates_log_when_missing`

---

<a id="i-gstr1-096"></a>

### I-GSTR1-096 · Persist generation state and attachments

`data-model` · trigger `called-by:GSTReturnLog.status` · applies to GST Return Log · India-specific · confidence high

The status accessor exposes the hidden read-only generation selection. The updater writes it directly, committing only on request. The schema offers blank, In Progress, Generated and Failed. It also holds read-only attachments for filed, unfiled, books and reconciliation detail and summaries, raw government data, upload errors and authenticated summary. Latest and nil checks default off. The action table uses GSTR Action, the hidden section cache does not copy and Integration Request links by reference document name.

**Conditions**

- All listed fields are read-only in the schema.

**Edge cases**

- A government download that leaves requests queued writes the status Queued, which is not one of the listed options; the direct database write does not validate it.

**Evidence** [gst_return_log.py L40–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L40-L41) `GSTReturnLog.status`; [gst_return_log.py L43–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L43-L44) `GSTReturnLog.update_status`; [gst_return_log.json L96–222](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.json#L96-L222) `<module>`; [gst_return_log.json L223–258](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.json#L223-L258) `<module>`; [gst_return_log.json L1–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.json#L1-L44) `<module>`; [gstr_1_download.py L95–96](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_download.py#L95-L96) `download_gstr1_json_data`

---

<a id="i-gstr1-097"></a>

### I-GSTR1-097 · Authorise return logs

`permission` · trigger `called-by:get_gst_return_log` · applies to GST Return Log · India-specific · confidence high

System Manager, Accounts Manager, Accounts User and Auditor can create, read, write, email, export, print, report and share logs. Only the two manager roles receive delete permission in this definition. The log uses ordinary records sorted by most recently modified first and declares no submission workflow.

**Conditions**

- The listed role permissions apply to GST Return Log.

**Edge cases**

- The definition sets `in_create`, so logs are meant to be created by the application and not by a user from the list view.

**Evidence** [gst_return_log.py L383–397](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L383-L397) `get_gst_return_log`; [gst_return_log.json L251–316](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.json#L251-L316) `<module>`

---

<a id="i-gstr1-098"></a>

### I-GSTR1-098 · Download log attachments by POST

`automation` · trigger `client` · applies to GST Return Log · India-specific · confidence high

On form load intercept clicks on the displayed attachment links for filed and unfiled detail and summaries, upload error, authenticated summary, books and reconciliation detail and summaries. Suppress normal navigation and POST the current field URL to the framework file download method.

**Conditions**

- The event must target a link in one of the registered field controls.

**Edge cases**

- The raw portal payload field (`raw_gov_data`) is not in the intercepted list, so its link keeps the framework's normal behaviour.

**Evidence** [gst_return_log.js L4–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.js#L4-L29) `<module>`; [gst_return_log.json L120–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.json#L120-L126) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-099"></a>

### I-GSTR1-099 · Open the matching return from a log

`automation` · trigger `client` · applies to GST Return Log · India-specific · confidence high

On refresh of a GST Return Log the browser derives the month name and year from the return period (`return_period`): the first two characters are the month number and the rest is the year. Only for return type GSTR1 it adds a button that opens the GSTR-1 form. When the button is clicked, the browser checks every 200 milliseconds until the current form is GSTR-1 and reports that its setup is complete, then sets company, company GSTIN, year, month and the log's filing preference and saves the form.

**Conditions**

- Other return types get no navigation button.

**Porting notes**

- The wait has no timeout.
- The values are set together while the GSTR-1 form's own change handlers (which pick a default registration and re-read the preference) can run afterwards; the final field values therefore depend on asynchronous ordering.

**Evidence** [gst_return_log.js L30–58](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.js#L30-L58) `<module>`; [utils.js L78–90](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L78-L90) `<module>`

---

<a id="i-gstr1-100"></a>

### I-GSTR1-100 · Recover attached JSON

`integration` · trigger `called-by:GSTReturnLog.get_json_for` · applies to GST Return Log · India-specific · confidence high

Look up a File by attached document type, name and field and read its binary content. Decompress gzip, decode and parse JSON. If the File row is absent clear the framework’s last message and return nothing. If the physical file is missing clear the attachment field in the database.

**Conditions**

- Only an existing File triggers content reading. The field reset specifically catches a missing file exception.

**Edge cases**

- When the File record is missing, the attachment pointer on the log is left set, so checks that only test the pointer still treat the data as present.

**Evidence** [gst_return_log.py L64–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L64-L72) `GSTReturnLog.get_json_for`; [gst_return_log.py L321–334](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L321-L334) `get_file_doc`; [gst_return_log.py L343–344](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L343-L344) `get_decompressed_data`

**Tests cited** `TestGSTReturnLog.test_portal_data_roundtrip`

---

<a id="i-gstr1-101"></a>

### I-GSTR1-101 · Invalidate derived attachments before detail updates

`state` · trigger `called-by:GSTReturnLog.update_json_for` · applies to GST Return Log · India-specific · confidence high

`update_json_for` treats a field as derived-data source when its name lacks the word summary and is not `raw_gov_data`. For such a field it writes the current date-time into the caller's own data object under `creation` and removes the matching summary attachment; with `reset_reconcile` it also removes the reconciliation attachment (and so its summary). Raw payload and summary fields skip all of this.

**Conditions**

- The field name must lack the summary substring and differ from the raw field. Reconciliation reset defaults off.

**Edge cases**

- Passing an empty value instead of an object for a non-summary field fails, because the creation time cannot be written into it.

**Evidence** [gst_return_log.py L74–82](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L74-L82) `GSTReturnLog.update_json_for`; [gst_return_log.py L35–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L35-L35) `<module>`; [gst_return_log.py L116–127](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L116-L127) `GSTReturnLog.remove_json_for`

**Tests cited** `TestGSTReturnLog.test_filed_gstr1_stores_raw`, `TestGSTR1.test_recompute_replaces_stored_books`

---

<a id="i-gstr1-102"></a>

### I-GSTR1-102 · Write private compressed return data

`state` · trigger `called-by:GSTReturnLog.update_json_for` · applies to GST Return Log · India-specific · confidence high

Serialise compact JSON using the framework fallback encoder and gzip the encoded bytes. For an empty attachment create a private File linked to the log and field with a scrubbed log-and-field filename ending in .json.gz. Otherwise replace content by default or decompress and shallowly overlay incoming keys on existing data when overwrite is false. Save over the file bypassing the existing-file check and persist its URL.

**Conditions**

- A truthy current field takes the update path. The merge branch requires overwrite disabled.

**Steps**

1. Resolve creation versus update from the existing field.
2. For a merge, read the prior payload first and overlay incoming values.
3. Encode and compress the final payload.
4. Persist the private file and its URL.

**Porting notes**

- An existing URL without a File row is not handled by the update branch.

**Evidence** [gst_return_log.py L83–114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L83-L114) `GSTReturnLog.update_json_for`; [gst_return_log.py L337–340](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L337-L340) `get_compressed_data`; [gst_return_log.py L343–344](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L343-L344) `get_decompressed_data`

**Tests cited** `TestGSTReturnLog.test_portal_data_roundtrip`, `TestGSTReturnLog.test_filed_gstr1_stores_raw`

---

<a id="i-gstr1-103"></a>

### I-GSTR1-103 · Cascade attachment deletion

`state` · trigger `called-by:GSTReturnLog.remove_json_for` · applies to GST Return Log · India-specific · confidence high

Return immediately for an empty field. Otherwise resolve the File, clear the field and delete the File if found, bypassing permissions. Removing a nonsummary field recursively removes its matching summary. Removing filed data also removes unfiled data and its summary.

**Conditions**

- The cascade runs only if the initial field was set.

**Steps**

1. Locate the attachment through the populated field.
2. Clear its reference, then delete the underlying file if present.
3. Follow the dependent summary and government attachment relationships.

**Evidence** [gst_return_log.py L116–130](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L116-L130) `GSTReturnLog.remove_json_for`

**Tests cited** `TestGSTR1.test_recompute_replaces_stored_books`, `TestGSTR1.test_mark_as_filed_before_portal_lists_the_return`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr1-104"></a>

### I-GSTR1-104 · Synchronise raw portal storage

`state` · trigger `called-by:store_raw_return_data` · applies to GST Return Log · India-specific · confidence high

Use a scrubbed lock name derived from return type, period and GSTIN for both reading and writing. Reads return null for a missing log. Writes get or create the log, preserve requested existing keys when available, overlay the new payload, apply the overwrite choice and invalidate `section_summary`. With `overwrite` off the new top-level keys are merged over the stored object, otherwise they replace it. The raw field receives no creation stamp and does not reset reconciliation.

**Conditions**

- Preservation needs a nonempty keep collection and stored data. Incoming keys win. Overwrite defaults on.

**Edge cases**

- A requested kept key that is absent from the stored payload is ignored.
- The direct GSTR1 download replaces the stored filed payload, while the queued-response saver calls with `overwrite` false and merges into it.

**Porting notes**

- The existence check on reads precedes the file lock. Merges are shallow.

**Evidence** [gst_return_log.py L347–356](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L347-L356) `store_raw_return_data`; [gst_return_log.py L359–366](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L359-L366) `get_raw_return_data`; [gst_return_log.py L35–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L35-L35) `<module>`; [gst_return_log.py L74–81](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L74-L81) `GSTReturnLog.update_json_for`; [gst_return_log.py L101–114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L101-L114) `GSTReturnLog.update_json_for`; [gstr_1_download.py L89–90](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_download.py#L89-L90) `download_gstr1_json_data`; [gstr_1_download.py L127–128](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_download.py#L127-L128) `save_gstr_1`

**Tests cited** `TestGSTReturnLog.test_portal_data_roundtrip`, `TestGSTReturnLog.test_filed_gstr1_stores_raw`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-105"></a>

### I-GSTR1-105 · Enable portal access per registration

`validation` · trigger `called-by:GSTReturnLog.get_applicable_file_fields` · applies to GST Return Log · India-specific · confidence high

Portal comparison requires the general API switch, a settings or site secret, production mode, the return API switch and a credential matching the GSTIN and Returns service. Any failed test disables it. If only credentials are missing and the caller asks for a warning, publish a missing-credentials event to that user.

**Conditions**

- All API prerequisites must hold. The credential warning defaults off.

**Settings**

- GST Settings `enable_api` and `enable_gstr_1_api` must be on, `sandbox_mode` off, and `api_secret` or site `ic_api_secret` present. The `credentials` table supplies registration and service.

**Evidence** [gst_return_log.py L197–210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L197-L210) `GSTReturnLog.get_applicable_file_fields`; [gst_settings.py L441–463](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L441-L463) `GSTSettings.is_gstr1_api_enabled`; [gst_settings.py L426–432](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L426-L432) `GSTSettings.has_valid_credentials`; [__init__.py L992–996](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L992-L996) `is_production_api_enabled`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `is_api_enabled`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `can_enable_api`

**Tests cited** `TestGSTR1.test_login_only_when_portal_data_is_downloaded`

---

<a id="i-gstr1-106"></a>

### I-GSTR1-106 · Select and load applicable snapshots

`state` · trigger `called-by:GSTR1.generate_gstr1, GSTReturnLog.load_data, GSTReturnLog.has_all_files, GSTR-1 export classes` · applies to GST Return Log · India-specific · confidence high

Always require books and books summary. When portal access is enabled add reconciliation and its summary plus filed detail and summary for Filed status, or the unfiled pair for other statuses only when comparison is enabled. Cache completeness requires the latest flag and truthy pointers to every applicable file. Load explicit fields if supplied, otherwise applicable fields, omitting empty JSON and normalising only nonsummaries.

**Conditions**

- The cache check fails immediately when `is_latest_data` is off. Supplied settings override cached settings.

**Settings**

- GST Settings `compare_unfiled_data` controls comparison before filing.

**Edge cases**

- When explicit fields are requested, such as `books` and `books_summary`, a field with no readable content is simply absent from the result.

**Evidence** [gst_return_log.py L176–181](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L176-L181) `GSTReturnLog.has_all_files`; [gst_return_log.py L197–210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L197-L210) `GSTReturnLog.get_applicable_file_fields`; [gst_return_log.py L47–62](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L47-L62) `GSTReturnLog.load_data`

**Tests cited** `TestGSTR1.test_login_only_when_portal_data_is_downloaded`

---

<a id="i-gstr1-107"></a>

### I-GSTR1-107 · Decide whether a session key is needed

`validation` · trigger `called-by:GSTR1.generate_gstr1` · applies to GST Return Log · India-specific · confidence high

`is_sek_needed` answers whether a portal login is needed before generation. It is false when portal access is not enabled for the registration. For Quarterly filing when the period's month end is a quarter end, the logs of the first two months of the quarter are also inspected, and login is needed if fewer than two of them exist. An earlier month with filed data is skipped. For every other inspected log, login is needed when filing status or filing preference is unknown, when the status is Filed but there is no filed data, or when the status is not Filed, there is no unfiled data and unfiled comparison is enabled. When the answer is true, `generate_gstr1` validates the auth token before queueing generation.

**Conditions**

- API access must pass [I-GSTR1-105](/kb/rules/i-gstr1-1/#i-gstr1-105). Earlier months participate only when the last day of this period equals the quarter end and preference is Quarterly.

**Steps**

1. Check the registration's portal eligibility.
2. Extend the inspection to earlier periods only at a quarterly close.
3. Test required status, preference and attachment availability before requesting authentication.

**Settings**

- GST Settings `compare_unfiled_data` makes missing unfiled data relevant.

**Refused when**

- A missing period or a length other than six is rejected with a request for month followed by four-digit year.

**Evidence** [gst_return_log.py L132–174](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L132-L174) `GSTReturnLog.is_sek_needed`; [__init__.py L1482–1488](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1482-L1488) `period_to_date`; [gstr_1.py L143–144](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L143-L144) `GSTR1.generate_gstr1`; [gstr_1.py L75–82](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_1/gstr_1.py#L75-L82) `GSTR1.generate_gstr1`

**Tests cited** `TestGSTR1.test_login_only_when_portal_data_is_downloaded`

---

<a id="i-gstr1-108"></a>

### I-GSTR1-108 · Fetch and cache filing status

`state` · trigger `called-by:GenerateGSTR1.generate_gstr1_data` · applies to GST Return Log · India-specific · confidence high

`get_return_status` returns the stored filing status if there is one. Otherwise it queries the public returns list for the financial year of the period, takes the status of the first GSTR1 entry for the period, uses Not Filed when the returned list has no match, and writes it to the log. A truthy public response also queues processing of the returned list (GSTR1 then GSTR3B) after commit. In test mode or when the public response is falsy, the lookup helper returns nothing, the status lookup then fails with an error while iterating, and nothing is stored.

**Conditions**

- A cached status suppresses lookup. The request-cached public helper exits during tests or without a response.

**Refused when**

- A public API failure is passed on to the caller and stops status retrieval.
- A falsy public response (or test mode) causes an iteration error instead of a Not Filed result.

**Edge cases**

- For January through March the year label uses the preceding year and the last two characters of the given year. Later months use the given year and its last two digits converted to an integer and incremented without padding.

**Porting notes**

- The public helper is cached per request.

**Evidence** [gst_return_log.py L183–195](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L183-L195) `GSTReturnLog.get_return_status`; [gstin_info.py L343–351](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L343-L351) `get_gstr_1_return_status`; [gstin_info.py L354–391](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L354-L391) `update_gstr_returns_info`; [gst_return_log.py L218–220](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L218-L220) `process_gstr_returns_info`; [gstin_info.py L507–513](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L507-L513) `get_fy`

**Tests cited** `TestGSTR1.test_login_only_when_portal_data_is_downloaded`, `TestGSTR1.test_mark_as_filed_before_portal_lists_the_return`, `TestGstinInfo.test_march_gstr_1_is_found_in_its_own_financial_year`, `TestGstinInfo.test_failed_returns_lookup_is_logged_once_per_request`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-109"></a>

### I-GSTR1-109 · Identify an outstanding action

`state` · trigger `called-by:FileGSTR1.process_reset_gstr1, process_upload_gstr1, process_proceed_to_file_gstr1 and the Invoice Management System action processing` · applies to GST Return Log · India-specific · confidence high

Return the first action child whose request type matches and whose status is empty. If the table is absent or every matching request already has a status, return nothing.

**Conditions**

- The requested action and empty status must match on the same row.

**Evidence** [gst_return_log.py L212–215](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L212-L215) `GSTReturnLog.get_unprocessed_action`; [gst_invoice_management_system.py L512–512](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L512-L512) `<module>`

---

<a id="i-gstr1-110"></a>

### I-GSTR1-110 · Synchronise return acknowledgements

`state` · trigger `called-by:process_gstr_returns_info` · applies to GST Return Log · India-specific · confidence high

From the public returns list, only GSTR1 entries are kept, keyed by type, period and GSTIN, with a later duplicate replacing an earlier one. For each key the filing date (`dof`, day-month-four-digit year) is parsed before anything else, together with status and acknowledgement number (`arn`). A missing log is inserted with type, company, GSTIN, period and those details. An existing log is updated only when its stored acknowledgement differs from the incoming one; the update writes return type, status, acknowledgement and date directly to the database and leaves company, GSTIN and period as they are.

**Conditions**

- Only GSTR1 entries participate. With identical acknowledgement even a changed status or date is ignored.

**Steps**

1. Keep and deduplicate the GSTR1 entries by log name.
2. Read the stored acknowledgement numbers of the logs that exist.
3. For each entry parse the date, then update a changed log or insert a missing one.

**Refused when**

- A missing or wrongly formatted filing date stops the whole batch, even for a log whose acknowledgement is unchanged, before the filing cutoff is processed.

**Evidence** [gst_return_log.py L223–265](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L223-L265) `process_gstr_1_returns_info`

**Tests cited** `TestGSTReturnLog.test_filed_gstr1_moves_the_filed_upto_lock`, `TestGSTR1.test_mark_as_filed_before_portal_lists_the_return`

---

<a id="i-gstr1-111"></a>

### I-GSTR1-111 · Advance the filing lock even on repeat sync

`state` · trigger `called-by:process_gstr_1_returns_info` · applies to GST Return Log · India-specific · confidence high

Find the latest Filed period by comparing year before month. Lock the GSTIN row for update and compute that month’s end. Create a missing registration as Active with the cutoff ignoring permissions. Otherwise directly raise an absent or earlier cutoff, preserving an equal or later one.

**Conditions**

- At least one incoming Filed period is required. This runs even for unchanged acknowledgements.

**Steps**

1. Compare filed periods chronologically.
2. Lock the registration and derive the last day of the latest month.
3. Insert the registration or advance an earlier cutoff.

**Refused when**

- Missing or incorrectly sized periods are refused with guidance to supply a six-character month and year.

**Evidence** [gst_return_log.py L267–270](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L267-L270) `process_gstr_1_returns_info`; [__init__.py L1491–1493](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1491-L1493) `period_sort_key`; [gstin.py L57–73](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L57-L73) `update_gstr_1_filed_upto`; [__init__.py L1482–1488](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1482-L1488) `period_to_date`

**Tests cited** `TestGSTReturnLog.test_filed_gstr1_moves_the_filed_upto_lock`, `TestGSTR1.test_mark_as_filed_before_portal_lists_the_return`, `TestGstinInfo.test_march_gstr_1_is_found_in_its_own_financial_year`, `TestGSTReturnLog.test_filed_gstr1_moves_the_filed_upto_lock`

---

<a id="i-gstr1-112"></a>

### I-GSTR1-112 · Synchronise filed GSTR3B records

`state` · trigger `called-by:process_gstr_returns_info` · applies to GST Return Log · India-specific · confidence high

For each Filed GSTR3B entry load its named log or initialise a new one. Populate period, company, registration, type, filed status, acknowledgement and the filing date parsed day first. Save ignoring permissions even if the acknowledgement is unchanged.

**Conditions**

- Skip other types and statuses.

**Evidence** [gst_return_log.py L273–295](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L273-L295) `process_gstr_3b_returns_info`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr1-113"></a>

### I-GSTR1-113 · Invalidate books and annotate allowed backdating

`state` · trigger `called-by:restrict_gstr_1_transaction_for` · applies to GST Return Log, Sales Invoice, Payment Entry · India-specific · confidence high

Derive the log period from the posting month and year. Clear `is_latest_data` and broadcast `is_not_latest_gstr1_data` with GSTIN and period. With restrictions disabled the caller stops here. With restrictions enabled the caller permits dates after the cutoff, missing cutoffs, the configured role or Administrator. For permitted dates on or before the converted cutoff, get or create the log and add a comment identifying document link, action and session user.

**Conditions**

- Restricted dates at or before an existing cutoff require the override role or Administrator. The comment comparison runs after invalidation only on the enabled path.

**Steps**

1. Check applicable restrictions and exemptions before changing the log.
2. Invalidate the permitted posting month and notify listeners.
3. On the restricted path compare the posting date with the converted cutoff before adding the comment.

**Settings**

- GST Settings `restrict_changes_after_gstr_1` enables the guard and `role_allowed_to_modify` grants an exception.

**Refused when**

- A restricted change is refused before invalidation and identifies the action, document type and filed-through date.

**Edge cases**

- With restrictions enabled a missing cutoff permits the operation, but date conversion of that missing cutoff returns today. A posting dated today or earlier therefore also triggers the comment.

**Evidence** [gst_return_log.py L298–305](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L298-L305) `add_comment_to_gst_return_log`; [gst_return_log.py L308–318](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L308-L318) `update_is_not_latest_gstr1_data`; [gst_settings.py L640–674](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L640-L674) `restrict_gstr_1_transaction_for`; [transaction.py L679–686](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L679-L686) `validate_backdated_transaction`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

**Tests cited** `TestGSTReturnLog.test_add_comment_creates_log_when_missing`, `TestGSTReturnLog.test_add_comment_creates_log_when_missing`

**Audit** round 1 (before the re-read): faithful

---

<a id="i-gstr1-114"></a>

### I-GSTR1-114 · Create the all-period IMS log once

`state` · trigger `called-by:create_ims_return_log` · applies to GST Return Log · India-specific · confidence high

Resolve the company from its registration first. If the IMS log for ALL and this GSTIN already exists leave it unchanged. Otherwise insert a log with that company, registration, IMS type and ALL period.

**Conditions**

- Insertion requires the composite name to be absent.

**Refused when**

- The company lookup runs before the existence test and refuses a caller without Company read permission, even when the log already exists.
- The ordinary insert applies the framework’s create permission check.

**Edge cases**

- A registration linked to no Company yields an empty company value and the insert is still attempted.

**Evidence** [gst_return_log.py L369–380](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L369-L380) `create_ims_return_log`; [__init__.py L274–296](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L274-L296) `get_party_for_gstin`

---

<a id="i-gstr1-115"></a>

### I-GSTR1-115 · Choose portal download requests

`integration` · trigger `called-by:GenerateGSTR1.get_gov_gstr1_data` · applies to GST Return Log, GSTR Import Log · India-specific · confidence high

Government data is downloaded only when the log has no stored, non-empty data for its filing status. The portal client is built for the log's GSTIN and each section is requested for the log's return period. For a filed return the summary `RETSUM` is fetched first, merged whole into the payload, and used to choose the sections. Otherwise the data is treated as unfiled and `B2B`, `B2CL`, `B2CS`, `CDNR`, `CDNUR`, `EXP`, `NIL`, `AT`, `TXP`, `SUPECO`, `HSNSUM` and `DOCISS` are requested in that order.

**Conditions**

- Only the exact filing status `Filed` uses the summary-first route and the return type `GSTR1`; any other status uses `Unfiled GSTR1`.

**Refused when**

- A log without a company GSTIN is refused before any request, and the user is told the registration is needed.

**Edge cases**

- The summary response is merged without looking at its error type, so error fields of a no-data response also enter the payload.

**Evidence** [gstr_1_download.py L30–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_download.py#L30-L60) `download_gstr1_json_data`; [gstr_1_download.py L14–27](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_download.py#L14-L27) `<module>`; [taxpayer_returns.py L119–130](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L119-L130) `GSTR1API.setup`; [taxpayer_returns.py L132–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L132-L140) `GSTR1API.get_gstr_1_data`; [generate_gstr_1.py L695–709](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L695-L709) `GenerateGSTR1.get_gov_gstr1_data`

**Tests cited** `TestGSTReturnLog.test_filed_gstr1_stores_raw`, `TestGSTR1.test_login_only_when_portal_data_is_downloaded`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr1-116"></a>

### I-GSTR1-116 · Select distinct filed sections

`integration` · trigger `called-by:download_gstr1_json_data` · applies to GST Return Log, GSTR Import Log · India-specific · confidence medium

A truthy `isnil` yields no section calls. Otherwise scan `sec_sum` for recognised names. Preserve B2B, B2CL, B2CS, CDNR, CDNUR, EXP, NIL and AT, translate TXPD to TXP, HSN to HSNSUM and `DOC_ISSUE` to DOCISS. Return unique actions without fixed ordering.

**Conditions**

- Skip rows with `ttl_rec` equal to numeric zero, including NIL. Missing counts pass. Unmapped names including operator sales are ignored.

**Edge cases**

- Any non-empty `isnil` text, including N, is truthy and yields no section calls.
- A recognised section whose record count is missing is still requested.
- E-commerce operator sales and amendment section names are not in the map, so they are never requested for a filed return from the summary.
- A summary without `sec_sum` yields no section calls.

**Open questions**

- Which values can the portal send for a non-nil summary?

**Evidence** [gstr_1_download.py L145–175](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_download.py#L145-L175) `get_sections_to_download`; [gstr1.py L219–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L219-L233) `<module>`

---

<a id="i-gstr1-117"></a>

### I-GSTR1-117 · Separate errors, pending downloads and successful data

`integration` · trigger `called-by:GenerateGSTR1.get_gov_gstr1_data` · applies to GST Return Log, GSTR Import Log · India-specific · confidence high

Skip responses classified as no documents. Next collect each token with action and integer estimated minutes. Skip remaining responses carrying an error type and shallowly merge successful responses. Create import logs only after the entire request loop completes.

**Conditions**

- No documents takes precedence over a token. Any token takes precedence over other returned error types.

**Steps**

1. Discard empty responses indicating no documents.
2. Collect deferred tokens before testing other error categories.
3. Merge successful responses.
4. Register deferred imports after the loop succeeds.

**Refused when**

- An unrecognised failure with zero status aborts the loop with the portal message or response body. No deferred logs are then inserted.

**Edge cases**

- A response whose error type is queued but which carries no token is skipped silently, like any other returned error type, and the section is missing from the saved data.
- No-document responses are skipped.

**Evidence** [gstr_1_download.py L59–84](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_download.py#L59-L84) `download_gstr1_json_data`; [taxpayer_returns.py L12–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_returns.py#L12-L34) `<module>`; [taxpayer_base.py L451–460](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L451-L460) `TaxpayerBaseAPI.handle_error_response`

**Tests cited** `TestGSTReturnLog.test_portal_system_failure_stops_gstr1_download`, `TestGSTR1APIErrorHandling.test_no_invoices_found_is_ignored`, `TestGSTR1APIErrorHandling.test_unknown_error_code_raises`

---

<a id="i-gstr1-118"></a>

### I-GSTR1-118 · Save partial and complete portal snapshots

`state` · trigger `called-by:GenerateGSTR1.get_gov_gstr1_data` · applies to GST Return Log, GSTR Import Log · India-specific · confidence high

After the requests, the log's `is_nil` is set to whether the collected payload has `isnil` equal to Y. For a filed return the raw payload then replaces the stored raw data ([I-GSTR1-104](/kb/rules/i-gstr1-1/#i-gstr1-104)). The payload is converted and written to the `filed` or `unfiled` attachment, replacing it and discarding the reconciliation result ([I-GSTR1-101](/kb/rules/i-gstr1-1/#i-gstr1-101), [I-GSTR1-102](/kb/rules/i-gstr1-1/#i-gstr1-102)). If any section was queued, the generation status is set to Queued and the event `gstr1_queued` with GSTIN and period is published to the session user. The converted data and the queued indicator are returned.

**Conditions**

- Raw storage happens only for return type `GSTR1`.
- One queued section is enough for the Queued status, even if other sections arrived.

**Steps**

1. Evaluate the nil indicator and preserve eligible raw data.
2. Convert and save the available detail.
3. Record the queued state and notify the user if any section is deferred.
4. Return the mapping and queue indicator.

**Edge cases**

- The saved attachment holds only the sections received so far; queued ones are merged in later ([I-GSTR1-119](/kb/rules/i-gstr1-1/#i-gstr1-119)).

**Porting notes**

- Queued is written directly despite being absent from the generation selection.

**Evidence** [gstr_1_download.py L81–104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_download.py#L81-L104) `download_gstr1_json_data`; [gstr_1_download.py L45–56](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_download.py#L45-L56) `download_gstr1_json_data`; [gst_return_log.json L96–103](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.json#L96-L103) `<module>`; [gst_return_log.py L347–356](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L347-L356) `store_raw_return_data`

**Tests cited** `TestGSTReturnLog.test_filed_gstr1_stores_raw`, `TestGSTReturnLog.test_portal_system_failure_stops_gstr1_download`

---

<a id="i-gstr1-119"></a>

### I-GSTR1-119 · Append queued portal results

`state` · trigger `called-by:_download_queued_request (scheduled job download_queued_request, every 5 minutes)` · applies to GST Return Log, GSTR Import Log · India-specific · confidence high

When a queued download arrives, `GSTR1` data goes to the `filed` attachment and `Unfiled GSTR1` data to `unfiled`. A filed payload is first merged into the stored raw data without overwriting unrelated keys. The payload is converted and merged one level deep into the existing attachment of the log named `GSTR1-` period `-` GSTIN, so each subcategory present in the new file replaces the stored one. The log is then marked Generated.

**Conditions**

- The caller dispatches here only for a response with no error type, after clearing the import log's request token ([I-GSTR1-128](/kb/rules/i-gstr1-2/#i-gstr1-128)).
- An empty payload is refused before anything is stored.

**Refused when**

- An empty payload is rejected as invalid portal output with advice to retry or contact support.

**Porting notes**

- Each arriving file marks the log Generated even if other queued files are still outstanding, and no reconciliation reset is requested.
- The raw payload is merged under a file lock; the converted attachment is not.

**Evidence** [gstr_1_download.py L107–134](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_download.py#L107-L134) `save_gstr_1`; [gstr_1_download.py L137–138](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_download.py#L137-L138) `save_gstr_1_filed_data`; [gstr_1_download.py L141–142](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_download.py#L141-L142) `save_gstr_1_unfiled_data`; [gstr_utils.py L175–182](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L175-L182) `_download_queued_request`; [hooks.py L504–508](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L504-L508) `<module>`; [gst_return_log.py L350–356](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L350-L356) `store_raw_return_data`

**Tests cited** `TestGSTReturnLog.test_filed_gstr1_stores_raw`

---

<a id="i-gstr1-120"></a>

### I-GSTR1-120 · Register queued imports and wake the poller

`automation` · trigger `called-by:download_gstr1_json_data, _download_queued_request` · applies to GST Return Log, GSTR Import Log · India-specific · confidence high

Find or create the import log by registration, type, period and classification when supplied. If estimated minutes are truthy set request time relative to now. Set request token, absence and redownload flags and current update time, saving without permission checks. A token reactivates the scheduled poller if registered.

**Conditions**

- Missing classification does not restrict lookup. The two boolean flags default off and zero delay leaves request time unchanged.

**Evidence** [gstr_1_download.py L82–83](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_download.py#L82-L83) `download_gstr1_json_data`; [gstr_import_log.py L13–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_import_log/gstr_import_log.py#L13-L47) `create_import_log`; [gstr_import_log.py L50–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_import_log/gstr_import_log.py#L50-L59) `toggle_scheduled_jobs`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr1-121"></a>

### I-GSTR1-121 · Guard OTP endpoints by company

`permission` · trigger `called-by:validate_gstin_permission` · applies to GST Credential, GSTR-1 · India-specific · confidence high

Three one-time-code endpoints bind their `company_gstin` argument and check company access before doing anything. A GSTIN other than empty or All is resolved to a Company: resolving requires read permission on Company, takes a Company whose own `gstin` matches, and otherwise a Company linked to an Address with that GSTIN. The user must then pass a read-permission check on a local unsaved record of the guard document type for that company. `request_otp` and `authenticate_otp` use GST Inward Supply as that type; `generate_evc_otp` uses GST Return Log and additionally demands write access on GSTR-1.

**Conditions**

- An empty registration bypasses the company lookup. All requires a company argument or bound document company, absent on these endpoints.

**Refused when**

- An incompatible decorated signature lacks either registration field and raises a configuration error.
- All without a company is refused because company access cannot be checked.
- An unlinked GSTIN is rejected as lacking a company.
- Missing read access to company-scoped data raises a permission error naming the company.
- Missing GSTR-1 write access prevents electronic verification.
- A user without read permission on Company cannot have the registration resolved and is refused.

**Evidence** [gstr_utils.py L38–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_utils.py#L38-L60) `request_otp`; [__init__.py L299–312](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L299-L312) `validate_company_access`; [__init__.py L315–327](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L315-L327) `validate_company_gstin_access`; [__init__.py L330–368](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L330-L368) `validate_gstin_permission`; [__init__.py L274–296](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L274-L296) `get_party_for_gstin`

**Tests cited** `TestGstinPermission.test_decorator_gates_the_method`, `TestGstinPermission.test_decorator_honours_doctype_override`, `TestGstinPermission.test_all_sentinel_validates_company_argument`, `TestGstinPermission.test_all_sentinel_resolves_company_from_bound_method`, `TestGstinPermission.test_all_sentinel_fails_closed_without_company`, `TestGstinPermission.test_decorator_requires_gstin_parameter`

---
