---
title: "I-TXN: rules 242 to 332"
description: "Rule catalogue for GST on transactions: validation, tax determination, ineligible credit and overrides, part 3 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 3 for [GST on transactions: validation, tax determination, ineligible credit and overrides](/kb/india-gst/i-txn/). Source: `resilient-tech/india-compliance` at `e5fa88154747`.

<a id="i-txn-242"></a>

### I-TXN-242 · Require mode-specific movement data

`validation` · trigger `called-by:GSTTransactionData` · applies to e-Invoice, e-Waybill · India-specific · confidence high

Require a mode, then apply the vehicle and receipt requirements for that mode. A populated mode outside the listed checks passes, and valid input returns true. The waybill validation path calls the strict check when the transporter registration is absent. Payload preparation always probes silently. The other strict callers are the vehicle update, the validity extension and the check made before an extension is scheduled. Only Road, Ship, Rail and Air have requirements, so In Transit passes with no further field.

**Conditions**

- Transport validation defaults to throwing. A false throw switch returns no success value on failure.

**Refused when**

- In strict mode an absent mode prompts for a transporter ID or mode.
- Road without a vehicle number requires one.
- Ship missing either vehicle or receipt number requires both.
- Rail or Air without a receipt number requires it.

**Evidence** [transaction_data.py L194–194](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L194-L194) `GSTTransactionData.validate_mode_of_transport`; [transaction_data.py L195–201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L195-L201) `GSTTransactionData.validate_mode_of_transport._throw`; [transaction_data.py L203–217](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L203-L217) `GSTTransactionData.validate_mode_of_transport`; [e_waybill.py L1436–1437](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1436-L1437) `<module>`; [transaction_data.py L225–225](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L225-L225) `GSTTransactionData.set_transporter_details`; [e_waybill.py L1312–1316](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1312-L1316) `EWaybillData.get_update_vehicle_data`; [e_waybill.py L1340–1346](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1340-L1346) `EWaybillData.get_extend_validity_data`; [e_waybill.py L706–712](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L706-L712) `validate_data_before_schedule`

**Tests cited** `TestTransactionData.test_validate_mode_of_transport`

---

<a id="i-txn-243"></a>

### I-TXN-243 · Prepare full transport data

`defaulting` · trigger `called-by:GSTTransactionData` · applies to e-Invoice, e-Waybill · India-specific · confidence high

Coerce distance to integer kilometres, keeping values below 4000 including negatives and replacing larger or equal values with zero. Map Road, Rail, Air, Ship and In Transit to one through five respectively. Map oversized cargo to O and default to R. Sanitize vehicle by profile one, receipt by profile two capped at 15 and supplied transporter name by profile three capped at 100. Format receipt date only with a receipt number and default absent name and transporter identifier to empty text. Integer conversion truncates toward zero with zero for absent or invalid input. A passing but unmapped mode yields null. Use [I-TXN-257](/kb/rules/i-txn-3/#i-txn-257) without error context and day/month/four-digit year for receipt dates, otherwise empty text.

**Conditions**

- Distance is always processed. Other fields here require a successful silent mode check.
- The e-waybill builder calls this for data generation, generation against an IRN, vehicle update and validity extension. The e-invoice builder calls it only when its own e-waybill conditions pass, otherwise the invoice payload gets no transport fields.

**Edge cases**

- A vehicle number, receipt number or transporter name shorter than three characters, before or after filtering, becomes empty without an error. The receipt date is still formatted when the raw receipt number was short.

**Evidence** [transaction_data.py L219–240](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L219-L240) `GSTTransactionData.set_transporter_details`; [e_waybill.py L114–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L114-L124) `<module>`; [transaction_data.py L37–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L37-L37) `<module>`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `<module>`; [transaction_data.py L531–537](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L531-L537) `GSTTransactionData.sanitize_value`; [e_waybill.py L1269–1281](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1269-L1281) `EWaybillData.get_data`; [e_waybill.py L1283–1286](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1283-L1286) `EWaybillData.get_data_with_irn`; [e_waybill.py L1316–1316](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1316-L1316) `EWaybillData.get_update_vehicle_data`; [e_waybill.py L1346–1346](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1346-L1346) `EWaybillData.get_extend_validity_data`; [e_invoice.py L979–997](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L979-L997) `EInvoiceData.set_transporter_details`

**Tests cited** `TestTransactionData.test_set_transporter_details`, `TestTransactionData.test_set_transporter_details_with_long_name`, `TestTransactionData.test_set_transporter_details_distance_is_coerced_to_int`

---

<a id="i-txn-244"></a>

### I-TXN-244 · Supply transporter-only data

`defaulting` · trigger `called-by:GSTTransactionData` · applies to e-Invoice, e-Waybill · India-specific · confidence high

Keep the identifier and unsanitized transporter name or empty text. Blank vehicle number, receipt number and receipt date. For `for_json` set mode one and vehicle type R, otherwise blank both. Without the identifier this branch leaves transport fields untouched. `for_json` is true only for the builder created by the downloadable e-waybill JSON generation.

**Conditions**

- The silent mode check fails but `gst_transporter_id` exists.

**Evidence** [transaction_data.py L225–226](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L225-L226) `GSTTransactionData.set_transporter_details`; [transaction_data.py L242–255](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L242-L255) `GSTTransactionData.set_transporter_details`; [e_waybill.py L1260–1262](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1260-L1262) `EWaybillData.__init__`; [e_waybill.py L103–103](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L103-L103) `generate_e_waybill_json`

**Tests cited** `TestTransactionData.test_set_transporter_details`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-245"></a>

### I-TXN-245 · Gate electronic requests

`validation` · trigger `called-by:GSTTransactionData` · applies to e-Invoice, e-Waybill · India-specific · confidence high

Reject docstatus above one before strictly checking the chosen document number, selected under [I-TXN-274](/kb/rules/i-txn-3/#i-txn-274). Prefer `posting_date` to `transaction_date`. Check against today and then receipt date only when both receipt number and date exist. Run the common HSN checker with lengths four, six and eight and a generation-specific message. This direct call bypasses the classification switch and minimum. Write each missing HSN as empty text and strip ordinary spaces from every code. On submission combine invalid lengths followed by missing indices into one refusal. Otherwise warn separately for missing codes then invalid lengths without stopping. A missing document date converts to today.

**Conditions**

- An electronic document request is being validated.
- Both the e-invoice and the e-waybill builders call this first and then add their own checks.

**Refused when**

- Cancelled transactions cannot generate electronic documents.
- Invalid document numbers are refused under [I-TXN-182](/kb/rules/i-txn-2/#i-txn-182).
- A date later than today blocks generation as future dated.
- A document dated after its populated transport receipt is refused when the receipt number is present.
- Defective submitted codes block generation with invalid and missing row indices under the fixed electronic length test.

**Evidence** [transaction_data.py L257–258](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L257-L258) `GSTTransactionData.get_doc_no_field`; [transaction_data.py L260–288](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L260-L288) `GSTTransactionData.validate_transaction`; [transaction_data.py L75–77](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L75-L77) `GSTTransactionData._document_date`; [__init__.py L1529–1529](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1529-L1529) `<module>`; [transaction.py L689–695](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L689-L695) `validate_hsn_codes`; [transaction.py L703–732](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L703-L732) `_validate_hsn_codes`; [transaction.py L734–752](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L734-L752) `_validate_hsn_codes`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `<module>`; [__init__.py L1245–1276](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1245-L1276) `<module>`; [__init__.py L1480–1485](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1480-L1485) `<module>`; [e_invoice.py L836–838](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L836-L838) `EInvoiceData.validate_transaction`; [e_waybill.py L1376–1388](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1376-L1388) `EWaybillData.validate_transaction`

**Tests cited** `TestTransactionData.test_validate_transaction`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="i-txn-246"></a>

### I-TXN-246 · Protect grouped classifications

`validation` · trigger `validate, called-by:GSTTransactionData.group_same_items` · applies to e-Invoice, e-Waybill · India-specific · confidence high

Walk items in order, tracking distinct units and HSN values independently by `item_code`. Check the unit or fallback stock unit before the HSN. No grouping means neither restriction applies. The uniqueness guard reads the document items table directly even though grouping itself uses the mapped collection, which is assets for Asset Movement. Sales Invoice validation also runs this check after its common GST validation succeeds, so the refusal can occur on save and not only when an upload payload is built.

**Conditions**

- The document sets `group_same_items`.

**Refused when**

- A second distinct unit or classification blocks grouping and identifies the row, differing field, value and item.

**Evidence** [transaction_data.py L607–616](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L607-L616) `validate_unique_hsn_and_uom`; [transaction_data.py L617–622](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L617-L622) `validate_unique_hsn_and_uom._throw`; [transaction_data.py L624–629](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L624-L629) `validate_unique_hsn_and_uom._validate_unique`; [transaction_data.py L631–636](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L631-L636) `validate_unique_hsn_and_uom`; [transaction_data.py L324–330](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L324-L330) `GSTTransactionData.group_same_items`; [transaction_data.py L70–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L70-L72) `GSTTransactionData._items`; [__init__.py L1528–1534](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1528-L1534) `<module>`; [sales_invoice.py L62–71](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L62-L71) `validate`

**Tests cited** `TestTransactionData.test_validate_unique_hsn_and_uom`

---

<a id="i-txn-247"></a>

### I-TXN-247 · Group repeated item codes

`calculation` · trigger `called-by:GSTTransactionData` · applies to e-Invoice, e-Waybill · India-specific · confidence high

Group by `item_code` in first-seen order including blank keys, retaining the first row’s other attributes. Renumber groups from one and accumulate quantities, individually rounded line values and each unrounded ordinary component amount.

**Conditions**

- Grouping is requested and classification and unit checks pass.

**Edge cases**

- Only unit and HSN uniqueness are enforced. Rows of one item that differ in tax rate, GST treatment, name or batch are merged silently and the first row supplies those values.

**Formula**

Group `taxable_value` = sum of rounded member taxable values. Group quantity and component amounts are simple signed sums.

**Evidence** [transaction_data.py L324–353](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L324-L353) `GSTTransactionData.group_same_items`; [transaction_data.py L631–636](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L631-L636) `validate_unique_hsn_and_uom`

**Tests cited** `TestTransactionData.test_grouped_items_total_matches_transaction_total`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-txn-248"></a>

### I-TXN-248 · Build portal line items

`defaulting` · trigger `called-by:GSTTransactionData` · applies to e-Invoice, e-Waybill · India-specific · confidence high

Reset component rounding errors and optionally group items. Keep the index, HSN and treatment. Use absolute quantity rounded to three places and assign the absolute rounded full line value to taxable amount for Taxable or Zero-Rated, otherwise to nontaxable amount, zeroing the other side. Sanitize name with profile three up to 300 characters and map unit or fallback stock unit. Add tax details before subclass enrichment and transform each line through the item formatter when setting the final list.

**Conditions**

- Electronic item details are requested.

**Edge cases**

- An item name shorter than three characters before or after filtering is sent as empty without an error. The HSN code is passed through unfiltered.
- An e-waybill builder with more than its item limit regroups these rows by HSN code, unit and combined rate.

**Porting notes**

- The base item formatter returns no data. A concrete builder must supply it.

**Evidence** [transaction_data.py L290–322](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L290-L322) `GSTTransactionData.get_all_item_details`; [transaction_data.py L355–356](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L355-L356) `GSTTransactionData.set_item_list`; [transaction_data.py L358–360](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L358-L360) `GSTTransactionData.update_item_details`; [transaction_data.py L495–496](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L495-L496) `GSTTransactionData.get_item_data`; [__init__.py L91–91](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L91-L91) `<module>`; [transaction_data.py L531–537](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L531-L537) `GSTTransactionData.sanitize_value`; [e_waybill.py L1546–1557](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1546-L1557) `EWaybillData.get_all_item_details`

**Tests cited** `TestTransactionData.test_get_all_item_details`, `TestTransactionData.test_grouped_items_total_matches_transaction_total`

---

<a id="i-txn-249"></a>

### I-TXN-249 · Translate reporting units

`defaulting` · trigger `called-by:GSTTransactionData` · applies to e-Invoice, e-Waybill · India-specific · confidence high

Use the first matching configured unit and trim the text before the first opening parenthesis. Otherwise uppercase the input and accept a known code, then try the first exact description match, falling back to OTH. An unmapped missing unit can fail at uppercase conversion. No whitespace trimming occurs on the dictionary input.

**Conditions**

- An item unit or stock unit is presented.

**Settings**

- GST Settings `gst_uom_map` takes priority over the unit dictionary.

**Evidence** [transaction_data.py L314–314](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L314-L314) `GSTTransactionData.get_all_item_details`; [__init__.py L1025–1037](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1025-L1037) `<module>`; [__init__.py L153–199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L153-L199) `<module>`

**Tests cited** `TestTransactionData.test_get_all_item_details`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-txn-250"></a>

### I-TXN-250 · Carry fractional tax across items

`calculation` · trigger `called-by:GSTTransactionData` · applies to e-Invoice, e-Waybill · India-specific · confidence high

Add the previous signed error to the current amount before rounding. Store the signed remainder for the next item and return the absolute rounded result. Grouping changes the sequence of inputs. Use [I-TXN-236](/kb/rules/i-txn-2/#i-txn-236) at two places. This addition assumes numeric input and does not convert an explicit null to zero.

**Conditions**

- Each ordinary component has a separate error initially zero.

**Porting notes**

- The header tax totals are summed from the source rows and rounded once, while item amounts carry the rounding remainder forward, so reproduce both and keep the same row order.

**Formula**

New error = input plus previous error minus rounded sum.

**Evidence** [transaction_data.py L390–401](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L390-L401) `GSTTransactionData.get_progressive_item_tax_amount`; [transaction_data.py L293–294](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L293-L294) `GSTTransactionData.get_all_item_details`; [transaction_data.py L523–526](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L523-L526) `GSTTransactionData.rounded`; [transaction_data.py L107–108](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L107-L108) `GSTTransactionData.set_transaction_details`; [transaction_data.py L143–144](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L143-L144) `GSTTransactionData.set_transaction_details`

**Tests cited** `TestEInvoice.test_progressive_item_tax_amount`, `TestTransactionData.test_get_all_item_details`

---

<a id="i-txn-251"></a>

### I-TXN-251 · Compute portal line value and rate

`calculation` · trigger `called-by:GSTTransactionData` · applies to e-Invoice, e-Waybill · India-specific · confidence high

On every output row, including grouped and zero rows, store all five progressive amounts from [I-TXN-250](/kb/rules/i-txn-3/#i-txn-250) and copy the five rates. Sum separately three-place-rounded central, state and integrated rates and enforce [I-TXN-252](/kb/rules/i-txn-3/#i-txn-252) before storing the sum. Only one value field receives the line magnitude and the other receives zero. Include both cess amounts in value and neither in the combined rate. Use two-place rounding under [I-TXN-236](/kb/rules/i-txn-2/#i-txn-236) for each amount and for the final sum. Taxable and Zero-Rated rows assign the magnitude to `taxable_amount`. All others assign it to `non_taxable_amount`.

**Conditions**

- The line builder has assigned both fields, whether wholly taxable, wholly nontaxable or zero.

**Refused when**

- Other rates block upload with row, item, percentage and a reference to the electronic invoice masters.

**Edge cases**

- The e-waybill item hook runs after this step and, for reverse charge, zeroes every component amount and rate without recomputing `total_value` or the combined rate.

**Formula**

Total value = absolute rounded sum of taxable amount, nontaxable amount and individually rounded component amounts.

**Evidence** [transaction_data.py L362–388](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L362-L388) `GSTTransactionData.update_item_tax_details`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`; [transaction_data.py L300–319](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L300-L319) `GSTTransactionData.get_all_item_details`; [transaction_data.py L639–653](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L639-L653) `validate_gst_tax_rate`; [transaction_data.py L523–526](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L523-L526) `GSTTransactionData.rounded`; [__init__.py L1431–1445](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1431-L1445) `<module>`; [__init__.py L91–91](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L91-L91) `<module>`; [transaction_data.py L293–299](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L293-L299) `GSTTransactionData.get_all_item_details`; [e_waybill.py L1583–1588](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1583-L1588) `EWaybillData.update_item_details`; [transaction_data.py L318–319](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L318-L319) `GSTTransactionData.get_all_item_details`

**Tests cited** `TestTransactionData.test_get_all_item_details`, `TestEInvoice.test_progressive_item_tax_amount`

**Audit** round 1 (before the re-read): inaccurate, then corrected

---

<a id="i-txn-252"></a>

### I-TXN-252 · Validate combined upload rate

`validation` · trigger `called-by:GSTTransactionData` · applies to e-Invoice, e-Waybill · India-specific · confidence high

Accept only 0.000, 0.100, 0.250, 1.000, 1.500, 3.000, 5.000, 6.000, 7.500, 12.000, 18.000, 28.000 or 40.000 percent. Membership is exact.

**Conditions**

- An item’s combined GST percentage has been computed.

**Refused when**

- Other rates block upload with row, item, percentage and a reference to the electronic invoice masters.

**Evidence** [transaction_data.py L639–653](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L639-L653) `validate_gst_tax_rate`; [__init__.py L1431–1445](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1431-L1445) `<module>`

**Tests cited** `TestTransactionData.test_get_all_item_details`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-txn-253"></a>

### I-TXN-253 · Choose payload registration by address

`defaulting` · trigger `called-by:GSTTransactionData` · applies to e-Invoice, e-Waybill · India-specific · confidence high

Index customer, company, supplier, billing, bill-from and bill-to links in that order by address name. Associate billing customer GSTIN, company GSTIN, supplier GSTIN, company GSTIN and the two respective bill-side GSTINs. Later duplicate links win. Prefer a truthy mapped registration then stored address GSTIN then URP. Apply this preference only after stored-field validation under [I-TXN-284](/kb/rules/i-txn-3/#i-txn-284).

**Conditions**

- The transaction address map has been built.

**Edge cases**

- A later link with the same address name and a blank registration overwrites an earlier filled one, so the lookup falls back to the stored GSTIN. The map must be built before any address is read; both upload builders do so first.

**Evidence** [transaction_data.py L498–501](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L498-L501) `GSTTransactionData.set_address_gstin_map`; [e_waybill.py L51–58](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L51-L58) `<module>`; [transaction_data.py L436–441](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L436-L441) `GSTTransactionData.get_address_details`; [transaction_data.py L429–440](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L429-L440) `GSTTransactionData.get_address_details`; [e_invoice.py L999–1001](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L999-L1001) `EInvoiceData.set_party_address_details`; [e_waybill.py L1702–1712](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1702-L1712) `EWaybillData.set_party_address_details`

**Tests cited** `TestTransactionData.test_get_address_details`

---

<a id="i-txn-254"></a>

### I-TXN-254 · Normalize and require upload addresses

`validation` · trigger `called-by:GSTTransactionData` · applies to e-Invoice, e-Waybill · India-specific · confidence high

For state number 97 substitute pincode 999999. Outside India force state number 96 and pincode 999999. Require address title, first line, city, pincode and state number in order, adding stored GSTIN only if `validate_gstin` is true, which defaults off. Require six digits starting with a nonzero digit in India. The projection lacks the state name needed for prefix checks, and foreign addresses skip postal validation.

**Conditions**

- A cached address is selected for upload.

**Refused when**

- The first absent required value stops generation with field label and address name.
- An Indian pincode with an invalid format stops generation and identifies the address and six-digit requirement.

**Edge cases**

- A blank `country` also counts as outside India, so state number 96 and pincode 999999 are substituted.

**Evidence** [transaction_data.py L403–429](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L403-L429) `GSTTransactionData.get_address_details`; [transaction_data.py L469–493](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L469-L493) `GSTTransactionData.check_missing_address_fields`; [__init__.py L465–485](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L465-L485) `<module>`; [document.py L4217–4219](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4217-L4219) `<module>`; [frappedict.py L22–22](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/types/frappedict.py#L22-L22) `<module>`; [__init__.py L1479–1479](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1479-L1479) `<module>`; [transaction_data.py L422–427](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L422-L427) `GSTTransactionData.get_address_details`

**Tests cited** `TestTransactionData.test_check_missing_address_fields`, `TestTransactionData.test_get_address_details`

**Audit** round 1 (before the re-read): inaccurate, then corrected

---

<a id="i-txn-255"></a>

### I-TXN-255 · Render upload address fields

`defaulting` · trigger `called-by:GSTTransactionData` · applies to e-Invoice, e-Waybill · India-specific · confidence high

Use profile two for title and profile three for both lines and city. Supply field and address error context for title, first line with minimum one and city with maximum 50. Line two has no such context. Convert postal code to an integer, retain state and category and omit the country code value for India. Otherwise uppercase the stored country code and require length two. Apply the length and error rules in [I-TXN-286](/kb/rules/i-txn-3/#i-txn-286). Country lookup checks length after uppercase conversion without a separate alphabetic test. The e-waybill builder additionally converts the state number to an integer.

**Conditions**

- Address completeness checks passed.

**Refused when**

- A missing foreign country code requires master setup.
- A foreign code of other length is refused with the offending country and code.

**Evidence** [transaction_data.py L431–467](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L431-L467) `GSTTransactionData.get_address_details`; [__init__.py L1085–1116](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1085-L1116) `<module>`; [e_waybill.py L1765–1769](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1765-L1769) `EWaybillData.get_address_details`

**Tests cited** `TestTransactionData.test_get_address_details`

---

<a id="i-txn-256"></a>

### I-TXN-256 · Remove empty payload values

`state` · trigger `called-by:GSTTransactionData` · applies to e-Invoice, e-Waybill · India-specific · confidence high

Recursively clean dictionary values and list elements. After cleaning retain truthy values or anything equal to zero, including false. Drop nulls, empty strings and containers emptied by recursion. Return scalar inputs unchanged. Zero and false survive because they compare equal to zero. Both the e-invoice payload and the e-waybill payloads pass through this cleaning.

**Conditions**

- A nested payload is being sanitized.

**Evidence** [transaction_data.py L504–520](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L504-L520) `GSTTransactionData.sanitize_data`; [transaction_data.py L507–508](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L507-L508) `GSTTransactionData.sanitize_data._is_truthy`; [e_invoice.py L828–834](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L828-L834) `EInvoiceData.get_data`; [e_waybill.py L1288–1300](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1288-L1300) `EWaybillData.get_data_with_irn`

**Tests cited** `TestTransactionData.test_set_transaction_details`

---

<a id="i-txn-257"></a>

### I-TXN-257 · Filter and bound portal text

`validation` · trigger `called-by:GSTTransactionData` · applies to e-Invoice, e-Waybill · India-specific · confidence high

Default minimum length is three and maximum 100. Check the raw minimum first. Profile one keeps ASCII alphanumerics. Profile two also allows hyphen, slash, period and space. Profile three additionally allows at sign, hash, comma, ampersand, parentheses and asterisk. Without a profile skip filtering. Check minimum again then truncate to maximum by default. If truncation is disabled an overlong value returns null. Minimum failures return null unless field name, reference type and reference name are all present.

**Conditions**

- A value is sanitized with optional profile and reference context.

**Refused when**

- With full context missing or originally short text is refused with the minimum and record link.
- With full context filtered text below minimum and non-ASCII original is refused with an ASCII requirement.
- With full context other filtered text below minimum is refused with distinct removed characters.

**Evidence** [transaction_data.py L529–562](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L529-L562) `GSTTransactionData.sanitize_value`; [transaction_data.py L563–579](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L563-L579) `GSTTransactionData.sanitize_value._throw`; [transaction_data.py L581–604](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L581-L604) `GSTTransactionData.sanitize_value`; [transaction_data.py L29–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L29-L33) `<module>`

**Tests cited** `TestTransactionData.test_get_address_details`, `TestTransactionData.test_set_transporter_details_with_long_name`

---

<a id="i-txn-258"></a>

### I-TXN-258 · Seed geographic transaction templates

`defaulting` · trigger `called-by:make_default_tax_templates` · applies to Company · India-specific · confidence high

The four default scenarios combine In-State or Out-State with ordinary or Reverse Charge. Registered Composition is a separate nondefault category. Local output rows are state then central, local inputs central then state, each at nine percent. Interstate uses integrated tax at eighteen percent. Reverse charge templates add corresponding rows in the same sequence, negative on sales and positive Deduct on purchases. Rate substitution follows [I-TXN-022](/kb/rules/i-txn-1/#i-txn-022). Ordinary input heads explicitly use the Asset root. Output heads and input reverse charge heads use the Liability default in [I-TXN-261](/kb/rules/i-txn-3/#i-txn-261).

**Conditions**

- Company setup loads the shipped settings. [I-TXN-022](/kb/rules/i-txn-1/#i-txn-022) through [I-TXN-024](/kb/rules/i-txn-1/#i-txn-024) adjust them before import.

**Evidence** [company.py L148–151](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L148-L151) `make_default_tax_templates`; [tax_defaults.json L2–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/data/tax_defaults.json#L2-L29) `<module>`; [tax_defaults.json L755–852](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/data/tax_defaults.json#L755-L852) `<module>`; [tax_defaults.json L853–959](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/data/tax_defaults.json#L853-L959) `<module>`

**Tests cited** `TestCompany.test_tax_defaults_setup`, `TestCompany.test_get_tax_defaults`, `TestTaxCategoryAutoSelection.test_shipped_tax_categories_match_default_flag`

---

<a id="i-txn-259"></a>

### I-TXN-259 · Seed independent item treatments

`defaulting` · trigger `called-by:make_default_tax_templates` · applies to Company · India-specific · confidence high

Create Taxable templates for 18, 5, 12 and 28 percent, then Nil-Rated, Exempted and Non-GST at zero. Each includes state, central and integrated accounts in that order for output, output reverse charge, output refund, input and input reverse charge. Use half for each local component and full for integrated, negating output reverse charge and refund only. Company rate adjustments affect sales and purchase templates only. Ordinary input and output refund accounts have Asset roots. Remaining groups use the default Liability root in [I-TXN-261](/kb/rules/i-txn-3/#i-txn-261).

**Conditions**

- The wildcard item templates are installed.

**Evidence** [company.py L148–151](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L148-L151) `make_default_tax_templates`; [company.py L225–235](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L225-L235) `modify_tax_defaults`; [tax_defaults.json L32–135](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/data/tax_defaults.json#L32-L135) `<module>`; [tax_defaults.json L136–238](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/data/tax_defaults.json#L136-L238) `<module>`; [tax_defaults.json L239–341](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/data/tax_defaults.json#L239-L341) `<module>`; [tax_defaults.json L342–444](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/data/tax_defaults.json#L342-L444) `<module>`; [tax_defaults.json L445–547](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/data/tax_defaults.json#L445-L547) `<module>`; [tax_defaults.json L548–650](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/data/tax_defaults.json#L548-L650) `<module>`; [tax_defaults.json L651–754](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/data/tax_defaults.json#L651-L754) `<module>`

**Tests cited** `TestCompany.test_tax_defaults_setup`

---

<a id="i-txn-260"></a>

### I-TXN-260 · Import remaining setup records

`defaulting` · trigger `called-by:make_default_tax_templates` · applies to Company · India-specific · confidence high

Use the company chart or its source company’s chart with wildcard fallback. Create missing categories by title then sales, purchase and item templates, skipping existing same-company titles in each type. Resolve embedded accounts and use their rates unless already supplied. Default transaction rows to Total, On Net Total, company cost center and Add on purchases. Insert templates ignoring links, validation, permissions and duplicates, skipping mandatory checks for sales and purchase templates. The existing title check includes disabled templates. An embedded transaction account also supplies a default description combining label and rate. Fill only absent row keys. Category insertion ignores permissions.

**Conditions**

- Tax defaults survived replacement and filtering.

**Evidence** [company.py L148–151](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L148-L151) `make_default_tax_templates`; [taxes_setup.py L88–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/setup_wizard/operations/taxes_setup.py#L88-L118) `<module>`; [taxes_setup.py L134–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/setup_wizard/operations/taxes_setup.py#L134-L174) `<module>`; [taxes_setup.py L177–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/setup_wizard/operations/taxes_setup.py#L177-L207) `<module>`; [taxes_setup.py L302–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/setup_wizard/operations/taxes_setup.py#L302-L310) `<module>`

**Tests cited** `TestCompany.test_tax_defaults_setup`, `TestCompany.test_tax_templates_use_existing_default_tax_category`

---

<a id="i-txn-261"></a>

### I-TXN-261 · Resolve embedded setup accounts

`defaulting` · trigger `called-by:make_default_tax_templates` · applies to Company · India-specific · confidence high

Default root to Liability. Reuse the first matching company and root account by name or supplied number. Otherwise use a company group of type Tax under that root, falling back to Duties and Taxes for liabilities or Tax Assets otherwise. If absent create the named Tax group beneath the first parentless Balance Sheet group of that root. Insert a nongroup Balance Sheet Tax account ignoring links, validation, permissions, mandatory fields and duplicates. The account match does not exclude groups or disabled accounts. The group creation itself ignores links, validation, permissions and duplicates. Only the leaf additionally bypasses mandatory checks.

**Conditions**

- Template import encounters an account definition.

**Edge cases**

- A missing root leaves no first group to select.

**Evidence** [company.py L150–150](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L150-L150) `make_default_tax_templates`; [taxes_setup.py L210–299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/setup_wizard/operations/taxes_setup.py#L210-L299) `<module>`

---

<a id="i-txn-262"></a>

### I-TXN-262 · Determine electronic applicability date

`defaulting` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Start with the general start date or use the first company row’s start when restricted to selected companies. A missing required date or unmatched restricted company prevents applicability. Purchases need their additional start date and use the later date. Only sandbox purchases bypass the posting date comparison after a date is resolved. Company restriction defaults off.

**Conditions**

- An enabled eligibility check has reached date selection.

**Settings**

- GST Settings `e_invoice_applicable_from`, `apply_e_invoice_only_for_selected_companies`, `e_invoice_applicable_companies` and `e_invoice_from_pi_applicable_from` determine the date.

**Porting notes**

- This path calls the eligibility check in nonthrowing mode.

**Evidence** [sales_invoice.py L70–70](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L70-L70) `validate`; [purchase_invoice.py L85–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L85-L85) `validate`; [gst_settings.py L556–578](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L556-L578) `<module>`; [e_invoice.py L608–624](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L608-L624) `<module>`; [gst_settings.json L330–337](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L330-L337) `<module>`

---

<a id="i-txn-263"></a>

### I-TXN-263 · Reassess submitted e-invoice status

`state` · trigger `on_update_after_submit` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

The adjacent invoice hook recalculates electronic eligibility and persists `einvoice_status` directly. If the new state would be Pending keep an earlier Failed or Auto-Retry instead. Other edits leave status alone.

**Conditions**

- A party address or place changed, GST validation applies, no IRN exists and status is neither Cancelled nor Manually Cancelled.

**Evidence** [sales_invoice.py L198–200](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L198-L200) `on_update_after_submit`; [purchase_invoice.py L104–110](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L104-L110) `before_update_after_submit`; [hooks.py L237–237](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L237-L237) `<module>`; [hooks.py L276–279](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L276-L279) `<module>`; [e_invoice.py L671–690](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L671-L690) `<module>`

**Tests cited** `TestTransaction.test_sync_persists_on_save_after_submit`

---

<a id="i-txn-264"></a>

### I-TXN-264 · Select automatic cancellation candidates

`automation` · trigger `before_cancel` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

An IRN needs enabled automatic invoice cancellation and an acknowledgement no more than one day old. A waybill needs enabled automatic waybill cancellation and a creation time no more than one day old. Include the boundary and reject missing times. Either candidate schedules joint handling. Each individual cancellation rechecks eligibility and uses the configured reason and blank remark. Both automatic cancellation switches default off and both reasons default to Data Entry Mistake. The window tests only the upper time limit, so a future timestamp also qualifies.

**Conditions**

- The API is available during electronic cancellation.

**Settings**

- GST Settings `enable_e_invoice`, `auto_cancel_e_invoice` and `reason_for_e_invoice_cancellation` govern invoices. `enable_e_waybill`, `auto_cancel_e_waybill` and `reason_for_e_waybill_cancellation` govern waybills.
- An active API check requires GST Settings `enable_api` and either `api_secret` or site `ic_api_secret`.

**Evidence** [sales_invoice.py L145–145](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L145-L145) `before_cancel`; [purchase_invoice.py L97–101](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L97-L101) `before_cancel`; [e_invoice.py L734–747](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L734-L747) `<module>`; [e_invoice.py L1271–1297](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1271-L1297) `<module>`; [e_waybill.py L1993–2020](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1993-L2020) `<module>`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `<module>`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `<module>`; [gst_settings.json L600–634](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L600-L634) `<module>`

**Tests cited** `TestEInvoice.test_auto_cancel_e_invoice`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-txn-265"></a>

### I-TXN-265 · Invalidate filing data and audit exceptions

`state` · trigger `called-by:validate_backdated_transaction` · applies to Sales Invoice, Payment Entry · India-specific · confidence high

For the GST Return Log identified by GSTR1, posting month and year and company GSTIN separated by hyphens set `is_latest_data` to zero and publish `is_not_latest_gstr1_data` with registration and period. When restriction is active and the posting date is at or before the converted cutoff add a comment identifying type, document link, action and user. A missing cutoff bypasses blocking but converts to today for this comment comparison. For a comment, load the log or create it from the split key. Creation requires Company read access. Prefer a company with matching registration, then one Company link joined to a matching Address by parent name with a limit of one and no explicit sort. With no GSTIN leave company unresolved.

**Conditions**

- A submitted, cancelled or edited transaction passed the date gate.

**Settings**

- GST Settings `restrict_changes_after_gstr_1` enables the comment branch.

**Refused when**

- If a new log needs company resolution and Company read access is denied, permission checking stops the operation.

**Edge cases**

- Saving a new return log and adding the comment go through the framework's normal insert, so a user without create permission on GST Return Log can be stopped; the insert does not bypass permissions.
- When no log exists for the period, marking the data stale updates nothing.

**Open questions**

- Which roles may create a GST Return Log at this step was not checked.

**Evidence** [transaction.py L679–680](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L679-L680) `validate_backdated_transaction`; [gst_settings.py L645–674](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L645-L674) `<module>`; [gstin.py L50–54](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L50-L54) `<module>`; [gst_return_log.py L298–318](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L298-L318) `<module>`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `<module>`; [gst_return_log.py L383–397](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L383-L397) `<module>`; [__init__.py L274–296](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L274-L296) `<module>`; [data.py L125–128](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L125-L128) `<module>`

**Tests cited** `TestSpecificTransactions.test_backdated_transaction_with_comment`, `TestSpecificTransactions.test_post_submit_edit_flags_gstr1_for_refresh`

---

<a id="i-txn-266"></a>

### I-TXN-266 · Authorize selected template rows

`permission` · trigger `called-by:get_gst_details` · applies to all transactions · India-specific · confidence high

Require select access to the named template. Validate the master type against the tax master list and load tax rows in order, stripping default framework fields and child table linkage fields. A blank name yields no rows. This delegated permission check also applies when automatic reverse charge replaces taxes.

**Conditions**

- A selected template name is passed to the tax row loader.

**Refused when**

- Lacking selection rights blocks tax row retrieval.
- A type outside the permitted tax masters causes a permission refusal.

**Evidence** [transaction.py L954–957](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L954-L957) `get_gst_details`; [transaction.py L963–970](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L963-L970) `get_gst_details`; [transaction.py L1686–1687](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1686-L1687) `set_reverse_charge`; [accounts_controller.py L3895–3902](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3895-L3902) `<module>`; [accounts_controller.py L3933–3959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3933-L3959) `<module>`

**Tests cited** `TestTaxCategoryAutoSelection.test_explicit_tax_category_overrides_auto_selection`

---

<a id="i-txn-267"></a>

### I-TXN-267 · Persist refreshed registration status

`automation` · trigger `called-by:get_and_validate_gstin_status` · applies to all transactions · India-specific · confidence high

Fetch registration data in nonthrowing mode. Skip a missing response. Update the matching GSTIN document or create one and save ignoring permissions. Invoke the queued validation callback using transaction date before posting date and without enabling throwing. Validate the GSTIN first. During a cached server failure skip nonthrowing retrieval. If e-invoicing is enabled use the first combined waybill and invoice credential registration, writing it into the worker document and requesting invoice status including blocking information. With no such registration use public lookup with the date and name conversion of [I-TXN-300](/kb/rules/i-txn-3/#i-txn-300). Invoice dates use non-day-first parsing. Log caught fetch failures and clear the last message, caching a server error for 60 seconds.

**Conditions**

- A queued registration lookup runs outside import.

**Evidence** [transaction.py L1690–1695](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1690-L1695) `validate_gstin_status`; [gstin.py L141–153](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L141-L153) `<module>`; [gstin.py L76–114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L76-L114) `<module>`; [gstin_info.py L217–264](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L217-L264) `<module>`; [gst_settings.py L163–181](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L163-L181) `<module>`; [__init__.py L920–940](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L920-L940) `<module>`

---

<a id="i-txn-268"></a>

### I-TXN-268 · Aggregate printable GST rows

`report` · trigger `called-by:get_gst_breakup_html` · applies to all transactions · India-specific · confidence high

Group in encounter order by item code or fallback name. When HSN reporting is enabled and the item type has `gst_hsn_code` group instead by code and first nonzero central, state or integrated rate, default zero. Show integrated tax interstate and central and state locally, adding both cess columns if either amount is ever nonzero. Retain first rates. Format amounts in INR with absolute values for returns. Show a percentage when rate is nonzero or amount is zero. HSN grouping defaults on.

**Conditions**

- The document has `place_of_supply` and `company_gstin` and GST validation is not bypassed.
- The breakup is built from the item rows (assets on Asset Movement); with no rows nothing is rendered.

**Steps**

1. Sum `taxable_value` and each component amount after rounding each input at the tax table’s `tax_amount` precision.

**Settings**

- GST Settings `hsn_wise_tax_breakup` requests code grouping.

**Evidence** [transaction.py L77–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L77-L85) `get_gst_breakup_html`; [jinja.py L187–251](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/jinja.py#L187-L251) `<module>`; [gst_breakup.html L1–50](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/templates/gst_breakup.html#L1-L50) `<module>`; [gst_settings.json L114–119](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L114-L119) `<module>`; [__init__.py L1528–1534](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1528-L1534) `<module>`

**Tests cited** `TestAssetMovementGST.test_hsn_wise_gst_breakup`, `TestTransaction.test_gst_tax_invoice_print`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-269"></a>

### I-TXN-269 · Reverse regional purchase ledger rows

`posting` · trigger `on_cancel` · applies to Purchase Invoice, Purchase Receipt, Bill of Entry · India-specific · confidence high

The regional adjustments are not rebuilt when a voucher is cancelled. Cancelling a Purchase Invoice, Purchase Receipt or Bill of Entry reverses the ledger rows already stored for that voucher, including the adjustment rows, by swapping debit and credit in company, account and transaction currency. Active rows of the voucher are read under a lock and the payment ledger effect is cancelled. Then three date guards run before any GL row is changed: the accounting period check, the account freeze check and the Period Closing Voucher check. The accounting period check uses the posting date of the first stored row. The other two use the reversal posting date, which is the cancellation day when the ledger is immutable and otherwise the first row's posting date. A receipt performs the reversal only if ledger rows exist for it.

**Conditions**

- A purchase voucher with regional adjustments is cancelled.

**Steps**

1. Read the active ledger rows of the voucher under a lock and cancel the payment ledger effect.
2. Refuse if an enabled Accounting Period of the company has the voucher type marked closed and its `start_date` to `end_date` range, inclusive, contains the first row's `posting_date`, unless the user holds the period's `exempted_role`.
3. Refuse if the reversal date is on or before the company's `accounts_frozen_till_date`, unless the user holds `role_allowed_for_frozen_entries` and is not Administrator.
4. If any row has `is_opening` equal to Yes, refuse when the company has any submitted Period Closing Voucher.
5. Refuse if the reversal date is on or before the latest `period_end_date` of the company's submitted Period Closing Vouchers.
6. Mark or keep the original rows according to the ledger mode and write the swapped rows.

**Refused when**

- A closed Accounting Period covering the original posting date blocks cancellation; the user is told that entries cannot be created or cancelled in that named period.
- A frozen date blocks cancellation; the user is told they are not authorized to add or update entries before that date.
- An opening entry cannot be reversed once a Period Closing Voucher is submitted; the user is told an opening entry can no longer be created.
- A reversal date inside closed books blocks cancellation; the user is told the books are closed up to the period end date.

**Edge cases**

- The asset values written under [I-TXN-152](/kb/rules/i-txn-2/#i-txn-152) are not reverted by this reversal.

**Porting notes**

- The payment ledger cancellation is written before the date guards, so the whole cancellation must be one transaction that rolls back when a guard refuses.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Former credit accounts | Former debit accounts | Existing GL row values in base, account and transaction currency. | Mutable ledgers flag originals and reversals cancelled. Immutable ledgers preserve active rows and post active opposites dated at cancellation. |

**Evidence** [ineligible_itc.py L505–512](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L505-L512) `update_regional_gl_entries`; [purchase_invoice.py L1048–1067](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1048-L1067) `<module>`; [purchase_invoice.py L1114–1131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1114-L1131) `<module>`; [purchase_receipt.py L422–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L422-L434) `<module>`; [purchase_receipt.py L463–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L463-L473) `<module>`; [stock_controller.py L376–378](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L376-L378) `<module>`; [stock_controller.py L1988–1996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1988-L1996) `<module>`; [bill_of_entry.py L82–94](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L82-L94) `<module>`; [general_ledger.py L742–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L742-L775) `<module>`; [general_ledger.py L804–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L804-L846) `<module>`; [general_ledger.py L849–899](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L849-L899) `<module>`; [general_ledger.py L160–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L160-L192) `<module>`

**Tests cited** `TestIneligibleITC.test_purchase_returns_with_update_stock`, `TestIneligibleITC.test_purchase_receipt_returns`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="i-txn-270"></a>

### I-TXN-270 · Cancel a taxed advance payment

`posting` · trigger `on_cancel` · applies to Payment Entry · India-specific · confidence medium

The payment controller builds the map with regional additions after tax rows and before rounding. The existing-entry check still applies. It processes the map using the configured merge choice and submits the batch for reversal with cancellation enabled, then cancels exchange differences and handles separate advances. This differs from unlinking a single invoice detail. Merging defaults off. In mutable mode a batch lacking any original entry name triggers voucher-wide cancellation marking. Otherwise mark only active rows in the named set. The shared reversal applies the accounting period, account freeze and Period Closing Voucher refusals described in [I-TXN-269](/kb/rules/i-txn-3/#i-txn-269).

**Conditions**

- Payment cancellation passes the date gate.

**Settings**

- Accounts Settings `merge_similar_account_heads` controls batch processing.

**Open questions**

- Can an already recorded regional row withheld by the duplicate check survive a payment cancellation in a customized posting flow?

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Accounts credited in the supplied batch | Accounts debited in the supplied batch | Swap original batch amounts in base, transaction and account currency. | Payment ledger cancellation accompanies reversal. Immutable reversals use the cancellation date. |

**Evidence** [payment_entry.py L162–170](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L162-L170) `update_gl_for_advance_gst_reversal`; [payment_entry.py L380–387](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L380-L387) `<module>`; [payment_entry.py L1506–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1506-L1544) `<module>`; [general_ledger.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L69-L70) `<module>`; [general_ledger.py L755–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L755-L775) `<module>`; [general_ledger.py L818–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L818-L846) `<module>`; [accounts_settings.json L403–408](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L403-L408) `<module>`; [general_ledger.py L803–816](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L803-L816) `<module>`

---

<a id="i-txn-271"></a>

### I-TXN-271 · Commit waybill cancellation before the invoice request

`automation` · trigger `called-by:auto_cancel_e_invoice_e_waybill` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Try automatic invoice cancellation first. When it is ineligible try independent waybill cancellation. For an eligible invoice recheck cancellability, cancel any linked waybill using the invoice cancellation values and commit that result. Refresh the prior snapshot before sending the IRN, reason code and remark or fallback reason to the portal. The deferred task reloads with cancellation permission, exits without either identifier and tests API access again before trying either path. The explicit commit is suppressed during tests.

**Conditions**

- A deferred cancellation reloads a document with cancel access, the API remains active and at least one electronic identifier remains.

**Refused when**

- An invoice outside the cancellation window fails the strict recheck before the portal request.

**Edge cases**

- A later invoice cancellation failure leaves the committed waybill cancellation intact. Retrying then addresses the remaining IRN alone.

**Evidence** [sales_invoice.py L145–145](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L145-L145) `before_cancel`; [purchase_invoice.py L97–101](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L97-L101) `before_cancel`; [e_invoice.py L1255–1268](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1255-L1268) `<module>`; [e_invoice.py L1282–1297](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1282-L1297) `<module>`; [e_invoice.py L432–449](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L432-L449) `<module>`; [__init__.py L189–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L189-L192) `<module>`

**Tests cited** `TestEInvoice.test_irn_cancel_failure_after_e_waybill_cancel_is_retryable`, `TestEInvoice.test_auto_cancel_e_invoice`

---

<a id="i-txn-272"></a>

### I-TXN-272 · Record the cancelled waybill

`state` · trigger `called-by:auto_cancel_e_invoice_e_waybill` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Use the invoice API only for a sandbox Sales Invoice carrying an IRN that is neither return nor debit note. Otherwise use the waybill API. Record cancellation using the mapped reason code and remark or reason. Use current time for response error 312, otherwise parse the cancellation date day-first except for Manually Cancelled. Clear ewaybill and for Sales Invoice set the returned status or Cancelled. Save a version and alert success. Send the waybill number, mapped reason and effective remark. Map Duplicate, Order Cancelled, Data Entry Mistake and Others to string codes one through four respectively. Compare the fallback error code as text. Refresh load data and defer attachment cleanup under [I-TXN-299](/kb/rules/i-txn-3/#i-txn-299).

**Conditions**

- An invoice cancellation invokes waybill cancellation and the portal responds.

**Settings**

- The sandbox choice affects which portal endpoint handles the waybill.

**Evidence** [sales_invoice.py L145–145](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L145-L145) `before_cancel`; [purchase_invoice.py L97–101](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L97-L101) `before_cancel`; [e_waybill.py L389–439](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L389-L439) `<module>`; [e_waybill.py L63–68](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L63-L68) `<module>`; [e_waybill.py L1302–1310](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1302-L1310) `<module>`; [e_waybill.py L1027–1035](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1027-L1035) `<module>`

**Tests cited** `TestEInvoice.test_irn_cancel_failure_after_e_waybill_cancel_is_retryable`

---

<a id="i-txn-273"></a>

### I-TXN-273 · Record the cancelled invoice registration

`state` · trigger `called-by:auto_cancel_e_invoice_e_waybill` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Send the current IRN, mapped reason code and remark falling back to the reason. Map Duplicate, Data Entry Mistake, Order Cancelled and Others to string codes one through four respectively. Find the log by IRN or create a new log after clearing the missing-record message. Save ignoring permissions with cancellation flag, original reason, effective remark and current time for the string error code 9999, otherwise the parsed cancellation date. Set or merge `e_invoice_info` on load, persist blank `irn` and returned `einvoice_status` or Cancelled, save a version and issue a green success alert.

**Conditions**

- The invoice cancellation passes the strict IRN and time checks, and any linked waybill cancellation succeeds. Log and document updates require a portal result.

**Edge cases**

- A missing cancellation date parses to null. Otherwise parse without day-first preference, convert India time to system time and remove timezone information. Invalid input can propagate a parsing error.

**Evidence** [sales_invoice.py L145–145](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L145-L145) `before_cancel`; [purchase_invoice.py L97–101](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L97-L101) `before_cancel`; [e_invoice.py L441–476](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L441-L476) `<module>`; [e_invoice.py L518–530](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L518-L530) `<module>`; [e_invoice.py L432–440](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L432-L440) `<module>`; [e_invoice.py L1–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_invoice.py#L1-L6) `<module>`; [__init__.py L96–106](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L96-L106) `<module>`; [__init__.py L920–940](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L920-L940) `<module>`; [__init__.py L6–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L6-L6) `<module>`

**Tests cited** `TestEInvoice.test_cancel_e_invoice`, `TestEInvoice.test_irn_cancel_failure_after_e_waybill_cancel_is_retryable`, `TestEInvoice.test_auto_cancel_e_invoice`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="i-txn-274"></a>

### I-TXN-274 · Choose the electronic document identifier

`defaulting` · trigger `called-by:GSTTransactionData.validate_transaction` · applies to Purchase Invoice · India-specific · confidence high

Default to the document name. A waybill for a nonreturn Purchase Invoice with `bill_no` uses that bill number. A return or missing bill number uses the name in this selector. The base selector always returns `name`, which the e-invoice builder keeps. Only the e-waybill builder replaces it.

**Conditions**

- Strict numbering checks request the reporting field.

**Evidence** [transaction_data.py L257–258](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L257-L258) `GSTTransactionData.get_doc_no_field`; [transaction_data.py L267–268](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L267-L268) `GSTTransactionData.validate_transaction`; [e_waybill.py L1469–1470](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1469-L1470) `<module>`; [e_waybill.py L847–851](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L847-L851) `<module>`; [e_waybill.py L1469–1470](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1469-L1470) `EWaybillData.get_doc_no_field`

**Tests cited** `TestEWaybillLookup.test_purchase_invoice_matches_on_bill_no`, `TestEWaybillLookup.test_purchase_return_matches_on_our_name`

---

<a id="i-txn-275"></a>

### I-TXN-275 · Limit taxable value reconstruction

`state` · trigger `validate, before_update_after_submit` · applies to Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice · India-specific · confidence high

Only Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice rebuild taxable values. Other types leave rows alone. Start with zero charges, allocations and withholding and with equal weighting off, even without taxes. Active validation runs this before the Actual check, while submitted child updates run it afterwards.

**Conditions**

- Shared validation reaches allocation or an active submitted order or quotation update follows the child path of [I-TXN-118](/kb/rules/i-txn-1/#i-txn-118).

**Evidence** [transaction.py L62–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L62-L72) `<module>`; [transaction.py L88–99](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L88-L99) `update_taxable_values`; [transaction.py L1874–1881](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1874-L1881) `validate_transaction`; [transaction.py L2108–2126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2108-L2126) `before_update_after_submit`

**Tests cited** `TestTransaction.test_taxable_value_with_charges`, `TestTransaction.test_taxable_value_with_charges_after_tax`, `TestTransaction.test_taxable_value_with_charges_before_and_after_tax`, `TestSpecificTransactions.test_taxable_value_excludes_tcs_without_gst_rows`

---

<a id="i-txn-276"></a>

### I-TXN-276 · Resolve the previous-total reference

`calculation` · trigger `validate, before_update_after_submit` · applies to Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice · India-specific · confidence high

For the selected GST row convert `row_id` to an integer, trying direct conversion then truncating a floating conversion toward zero. Failure or absence gives zero. Subtract one for the list position, so zero selects the last row and negative positions count back from the end. This differs from finding no qualifying row, which leaves charges at zero when GST rows exist.

**Conditions**

- A document in [I-TXN-275](/kb/rules/i-txn-3/#i-txn-275) has a qualifying previous-total row under [I-TXN-096](/kb/rules/i-txn-1/#i-txn-096).

**Refused when**

- A position outside the tax list can cause an indexing failure without a business validation message.

**Formula**

List position = converted reference minus one.

**Evidence** [transaction.py L97–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L97-L126) `update_taxable_values`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `<module>`

---

<a id="i-txn-277"></a>

### I-TXN-277 · Retain the party lookup field

`defaulting` · trigger `called-by:GSTTransactionData` · applies to e-Invoice, e-Waybill · India-specific · confidence high

Keep the input document, the selected party name field and the resolved value separately. For a Stock Entry with a blank `supplier_name` and a `subcontracting_inward_order`, read that order’s `customer_name` into the value alone. If the value is still empty when the header is prepared, query the current document type using that empty value as the record key and the selected field, `customer_name` or `supplier_name`, as the requested field.

**Conditions**

- The builder selects a party name under [I-TXN-235](/kb/rules/i-txn-2/#i-txn-235). The order fallback requires an inward order link and a missing supplier name.

**Open questions**

- What the framework returns for a value query with an empty record key was not established.

**Evidence** [transaction_data.py L39–67](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L39-L67) `GSTTransactionData.__init__`; [transaction_data.py L112–118](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L112-L118) `GSTTransactionData.set_transaction_details`

**Tests cited** `TestSubcontractingInwardEWaybill.test_e_waybill_data_for_subcontracting_delivery`, `TestSubcontractingInwardEWaybill.test_e_waybill_data_for_return_raw_material`

---

<a id="i-txn-278"></a>

### I-TXN-278 · Gate allocation changes on company summaries

`state` · trigger `called-by:erpnext.accounts.doctype.payment_reconciliation.payment_reconciliation.adjust_allocations_for_taxes` · applies to Payment Reconciliation, Payment Entry · India-specific · confidence high

Return immediately without a lookup for an empty allocation table. Otherwise obtain [I-TXN-172](/kb/rules/i-txn-2/#i-txn-172) summaries using the reconciliation document’s company and the entire allocation table. An empty result ends processing before any row is edited.

**Conditions**

- The India reconciliation adjustment hook runs.

**Evidence** [payment_entry.py L429–436](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L429-L436) `adjust_allocations_for_taxes_in_payment_reconciliation`; [payment_entry.py L497–507](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L497-L507) `get_taxes_summary`; [hooks.py L392–394](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L392-L394) `<module>`

**Tests cited** `TestRegionalOverrides.test_adjust_allocations_for_taxes`, `TestPaymentReconciliationMatrix.test_excl_payment_excl_invoice_via_reconcile_tool`, `TestPaymentReconciliationMatrix.test_excl_payment_incl_invoice_via_reconcile_tool`, `TestPaymentReconciliationMatrix.test_incl_payment_excl_invoice_via_reconcile_tool`, `TestPaymentReconciliationMatrix.test_incl_payment_incl_invoice_via_reconcile_tool`, `TestMultiCurrencyReconciliation.test_fx_excl_payment_via_reconcile_tool`

---

<a id="i-txn-279"></a>

### I-TXN-279 · Match reconciliation allocations by name alone

`state` · trigger `called-by:erpnext.accounts.doctype.payment_reconciliation.payment_reconciliation.adjust_allocations_for_taxes` · applies to Payment Reconciliation, Payment Entry · India-specific · confidence high

The summary query selects Payment Entry references only. Index the resulting summaries by payment name and look up each allocation by `reference_name` alone. Even a different reference type sharing a selected name takes the same adjustment. A miss preserves the row.

**Conditions**

- The lookup in [I-TXN-278](/kb/rules/i-txn-3/#i-txn-278) produced summaries.

**Evidence** [payment_entry.py L438–462](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L438-L462) `adjust_allocations_for_taxes_in_payment_reconciliation`; [payment_entry.py L502–507](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L502-L507) `get_taxes_summary`

**Tests cited** `TestRegionalOverrides.test_adjust_allocations_for_taxes`, `TestPaymentReconciliationMatrix.test_excl_payment_excl_invoice_via_reconcile_tool`, `TestPaymentReconciliationMatrix.test_excl_payment_incl_invoice_via_reconcile_tool`, `TestPaymentReconciliationMatrix.test_incl_payment_excl_invoice_via_reconcile_tool`, `TestPaymentReconciliationMatrix.test_incl_payment_incl_invoice_via_reconcile_tool`, `TestMultiCurrencyReconciliation.test_fx_excl_payment_via_reconcile_tool`

---

<a id="i-txn-280"></a>

### I-TXN-280 · Compute payment proportions before editing

`calculation` · trigger `called-by:erpnext.accounts.doctype.payment_reconciliation.payment_reconciliation.adjust_allocations_for_taxes` · applies to Payment Reconciliation, Payment Entry · India-specific · confidence high

Compute all taxable fractions without rounding before starting the allocation loop. Use total booked tax regardless of reversals. Multiply each matched allocation by its saved fraction and round once at that row’s allocation field precision under [I-TXN-289](/kb/rules/i-txn-3/#i-txn-289).

**Conditions**

- The reconciliation table has payment summaries under [I-TXN-278](/kb/rules/i-txn-3/#i-txn-278).

**Refused when**

- A zero denominator causes a division failure before any allocation changes, without a business warning.

**Formula**

Paid proportion = `taxable_amount` divided by the sum of `taxable_amount` and `tax_amount`.

**Evidence** [payment_entry.py L438–462](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L438-L462) `adjust_allocations_for_taxes_in_payment_reconciliation`; [payment_entry.py L515–521](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L515-L521) `get_taxes_summary`

**Tests cited** `TestRegionalOverrides.test_adjust_allocations_for_taxes`, `TestPaymentReconciliationMatrix.test_excl_payment_excl_invoice_via_reconcile_tool`, `TestPaymentReconciliationMatrix.test_excl_payment_incl_invoice_via_reconcile_tool`, `TestPaymentReconciliationMatrix.test_incl_payment_excl_invoice_via_reconcile_tool`, `TestPaymentReconciliationMatrix.test_incl_payment_incl_invoice_via_reconcile_tool`, `TestMultiCurrencyReconciliation.test_fx_excl_payment_via_reconcile_tool`

---

<a id="i-txn-281"></a>

### I-TXN-281 · Sanitize receipt search inputs

`validation` · trigger `api:india_compliance.gst_india.overrides.subcontracting_transaction.get_subcontracting_receipt_references` · applies to Subcontracting Receipt, Stock Entry · India-specific · confidence high

The receipt search is wrapped by the framework's search input check. It rejects a non-empty search field name containing any character other than letters, digits and underscore, converts the start and page length arguments to integers (zero when they cannot be converted), and returns an empty list at once when a non-empty document type is supplied that does not exist.

**Conditions**

- The exposed receipt search or its combined caller enters the decorated lookup.

**Refused when**

- An invalid search field raises a data error identifying that field.

**Edge cases**

- The wrapper reads the search field, start, page length and document type arguments by name, so a direct call that omits one of them fails with a key error before any query. The combined lookup passes all of them as empty.

**Evidence** [__init__.py L1585–1598](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1585-L1598) `<module>`; [search.py L24–29](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/search.py#L24-L29) `<module>`; [schema.py L9–9](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/schema.py#L9-L9) `<module>`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `<module>`; [subcontracting_transaction.py L313–314](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L313-L314) `<module>`; [subcontracting_transaction.py L315–324](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L315-L324) `get_subcontracting_receipt_references`; [subcontracting_transaction.py L297–304](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L297-L304) `get_relevant_references`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-txn-282"></a>

### I-TXN-282 · Distinguish structured receipt filters from text

`integration` · trigger `api:india_compliance.gst_india.overrides.subcontracting_transaction.get_subcontracting_receipt_references` · applies to Subcontracting Receipt, Stock Entry · India-specific · confidence high

Wrap the supplied receipt filters directly as a mapping. Only the combined reference method parses JSON text before passing filters on to both searches. The direct receipt method performs no JSON decoding and requires input suitable for mapping construction.

**Conditions**

- The receipt search passes its input wrapper.

**Refused when**

- An unsuitable mapping input can fail during construction before receipt filtering.

**Evidence** [subcontracting_transaction.py L315–324](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L315-L324) `get_subcontracting_receipt_references`; [subcontracting_transaction.py L291–291](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L291-L291) `<module>`; [subcontracting_transaction.py L292–305](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L292-L305) `get_relevant_references`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-txn-283"></a>

### I-TXN-283 · Return positional receipt references

`integration` · trigger `api:india_compliance.gst_india.overrides.subcontracting_transaction.get_subcontracting_receipt_references` · applies to Subcontracting Receipt, Stock Entry · India-specific · confidence high

A truthy search text limits receipt names by a contains pattern regardless of the requested search field. Return positional rows of name then posting date grouped by name in framework order, with no supplied paging applied. The combined method extracts only the first column. [I-TXN-301](/kb/rules/i-txn-3/#i-txn-301) normally returns newest creation first without a row cap. PostgreSQL leaves this grouped result unordered.

**Conditions**

- The permission-aware receipt search applies the supplier, status, return and child filters of [I-TXN-220](/kb/rules/i-txn-2/#i-txn-220).

**Evidence** [subcontracting_transaction.py L307–310](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L307-L310) `get_relevant_references`; [subcontracting_transaction.py L315–348](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L315-L348) `get_subcontracting_receipt_references`; [qb_query.py L26–41](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L26-L41) `<module>`; [qb_query.py L193–211](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L193-L211) `<module>`; [subcontracting_receipt.json L747–748](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.json#L747-L748) `<module>`

---

<a id="i-txn-284"></a>

### I-TXN-284 · Require stored registration before substitution

`validation` · trigger `called-by:GSTTransactionData` · applies to e-Invoice, e-Waybill · India-specific · confidence high

Stored GSTIN validation defaults off. When enabled, check the stored value after the other required address fields, before reading the transaction registration map. Even a populated mapping cannot supply a missing mandatory stored value. The e-invoice builder requires a stored GSTIN for the company address, and for the party address except on a self-invoice or an Overseas category. The e-waybill builder never requires it.

**Conditions**

- The requested address exists. The extra required field applies only when `validate_gstin` is true.

**Refused when**

- When the first required field missing is GSTIN, identify that field and address and stop the upload. Earlier omissions stop at their own label.

**Evidence** [transaction_data.py L403–420](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L403-L420) `GSTTransactionData.get_address_details`; [transaction_data.py L429–440](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L429-L440) `GSTTransactionData.get_address_details`; [transaction_data.py L469–493](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L469-L493) `GSTTransactionData.check_missing_address_fields`; [e_invoice.py L1003–1019](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1003-L1019) `EInvoiceData.set_party_address_details`; [e_waybill.py L1711–1712](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1711-L1712) `EWaybillData.set_party_address_details`

**Tests cited** `TestTransactionData.test_check_missing_address_fields`, `TestTransactionData.test_get_address_details`

---

<a id="i-txn-285"></a>

### I-TXN-285 · Limit postal checks to projected data

`validation` · trigger `called-by:GSTTransactionData` · applies to e-Invoice, e-Waybill · India-specific · confidence high

The cached field list includes GST state number but omits `state`. Only requested keys are returned and an absent attribute reads as null. For Indian uploads check format, then stop because the state name has no prefix mapping. Outside India skip postal validation.

**Conditions**

- The normalized address has passed the completeness check of [I-TXN-254](/kb/rules/i-txn-3/#i-txn-254).

**Refused when**

- Reject Indian postal text unless it consists of six digits with a nonzero first digit, identifying the address.

**Evidence** [transaction_data.py L404–420](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L404-L420) `GSTTransactionData.get_address_details`; [transaction_data.py L493–493](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L493-L493) `GSTTransactionData.check_missing_address_fields`; [document.py L4217–4219](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4217-L4219) `<module>`; [frappedict.py L22–22](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/types/frappedict.py#L22-L22) `<module>`; [__init__.py L473–485](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L473-L485) `<module>`; [__init__.py L1479–1479](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1479-L1479) `<module>`

**Tests cited** `TestTransactionData.test_check_missing_address_fields`, `TestTransactionData.test_get_address_details`

---

<a id="i-txn-286"></a>

### I-TXN-286 · Apply upload address text limits

`validation` · trigger `called-by:GSTTransactionData` · applies to e-Invoice, e-Waybill · India-specific · confidence high

Apply [I-TXN-257](/kb/rules/i-txn-3/#i-txn-257) with profile two for title and profile three for city and both address lines. Check lengths before and after filtering. Require three characters except for line one, which needs one. Truncate accepted city text to 50 characters and other accepted text to 100. Line two lacks error context and becomes null on minimum failure.

**Conditions**

- Address completeness and postal checks succeeded. Only title, city and first line carry full error context.

**Refused when**

- With full context missing or originally short text is refused with the minimum and record link.
- With full context filtered text below minimum and non-ASCII original is refused with an ASCII requirement.
- With full context other filtered text below minimum is refused with distinct removed characters.

**Evidence** [transaction_data.py L431–462](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L431-L462) `GSTTransactionData.get_address_details`; [transaction_data.py L529–539](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L529-L539) `GSTTransactionData.sanitize_value`; [transaction_data.py L563–604](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L563-L604) `GSTTransactionData.sanitize_value`; [transaction_data.py L29–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L29-L33) `<module>`

**Tests cited** `TestTransactionData.test_check_missing_address_fields`, `TestTransactionData.test_get_address_details`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-txn-287"></a>

### I-TXN-287 · Handle unresolved cached address links

`validation` · trigger `called-by:GSTTransactionData` · applies to e-Invoice, e-Waybill · India-specific · confidence high

A missing cached Address causes the framework lookup to clear its last message and return no record. The builder immediately accesses the GST state number, so it can fail before the labelled checks for missing fields.

**Conditions**

- The requested Address cannot be resolved.

**Refused when**

- A missing record can cause an attribute error instead of the upload’s missing-field message.

**Evidence** [transaction_data.py L403–429](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L403-L429) `GSTTransactionData.get_address_details`; [document.py L4203–4210](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4203-L4210) `<module>`

---

<a id="i-txn-288"></a>

### I-TXN-288 · Resolve company account links by label

`defaulting` · trigger `called-by:make_default_tax_templates` · applies to Company · India-specific · confidence high

Query Account by company and the twelve labels formed in [I-TXN-025](/kb/rules/i-txn-1/#i-txn-025). Use `account_name` as the dictionary key and the record name as the link. There is no disabled or group filter, explicit sort or row limit. Repeated labels resolve to the last returned link. The unrestricted lookup uses [I-TXN-301](/kb/rules/i-txn-3/#i-txn-301) with creation ascending by default.

**Conditions**

- Default tax setup attempts to register company accounts.

**Evidence** [company.py L238–272](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L238-L272) `update_gst_settings`; [company.py L326–346](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L326-L346) `add_accounts_in_gst_settings`; [account.json L320–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.json#L320-L321) `<module>`

**Tests cited** `TestCompany.test_tax_defaults_setup`

---

<a id="i-txn-289"></a>

### I-TXN-289 · Convert and round ordinary transaction amounts

`calculation` · trigger `called-by:flt` · applies to all transactions · India-specific · confidence high

For `flt` remove commas from text and convert to floating point. Nulls and conversion failures become zero. Without precision leave the numeric result unrounded. With precision use the system method directly on the signed number. In legacy mode scale by ten to the integer precision, round to eight decimal places, round to the nearest integer and rescale. Exact halves go to even at zero precision and toward positive infinity otherwise.

**Conditions**

- A transaction calculation calls ordinary numeric conversion. Native whole-unit rounding and the magnitude-first payload wrapper are separate operations.

**Settings**

- System Settings `rounding_method` falls back to legacy banker rounding. For commercial and current banker methods apply [I-TXN-237](/kb/rules/i-txn-2/#i-txn-237) to the signed input.

**Refused when**

- An unknown method raises an invalid rounding method error even inside conversion.

**Formula**

Scale factor = ten raised to the integer precision.

**Evidence** [transaction.py L1492–1506](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1492-L1506) `ItemGSTDetails.diffuse_rounding_error`; [data.py L1123–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1163) `<module>`; [data.py L1242–1280](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1280) `<module>`; [data.py L1282–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1337) `<module>`

**Tests cited** `TestTransaction.test_rounding_gst_details`, `TestTransaction.test_rounding_gst_details_across_many_items`

---

<a id="i-txn-290"></a>

### I-TXN-290 · Enumerate accepted places of supply

`validation` · trigger `validate, before_update_after_submit (address or place change), subcontracting and movement validate` · applies to all transactions · India-specific · confidence high

A place must match the entire number and state label, including leading zeros. The validation list in configuration order contains 35-Andaman and Nicobar Islands, 37-Andhra Pradesh, 12-Arunachal Pradesh, 18-Assam, 10-Bihar, 04-Chandigarh, 22-Chhattisgarh, 26-Dadra and Nagar Haveli and Daman and Diu, 07-Delhi, 30-Goa, 24-Gujarat, 06-Haryana, 02-Himachal Pradesh, 01-Jammu and Kashmir, 20-Jharkhand, 29-Karnataka, 32-Kerala, 38-Ladakh, 31-Lakshadweep Islands, 23-Madhya Pradesh, 27-Maharashtra, 14-Manipur, 17-Meghalaya, 15-Mizoram, 13-Nagaland, 21-Odisha, 96-Other Countries, 97-Other Territory, 34-Puducherry, 03-Punjab, 08-Rajasthan, 11-Sikkim, 33-Tamil Nadu, 36-Telangana, 16-Tripura, 09-Uttar Pradesh, 05-Uttarakhand, 19-West Bengal. The list form preserves this order while the text form sorts the options and joins them with newlines.

**Conditions**

- Validation checks a place of supply: an active transaction that already has one, or a submitted document whose party address or place of supply changed.

**Refused when**

- An unknown value blocks the transaction and prompts selection from the available places.

**Edge cases**

- An empty place of supply on a new validation is not checked here; it is derived instead. On the after-submit recheck an empty value is not in the list and is refused.

**Evidence** [transaction.py L579–590](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L579-L590) `validate_place_of_supply`; [__init__.py L1065–1074](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1065-L1074) `<module>`; [__init__.py L101–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L101-L140) `<module>`; [transaction.py L1822–1825](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1822-L1825) `validate_transaction`; [transaction.py L2198–2198](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2198-L2198) `sync_address_dependent_fields_after_submit`

---

<a id="i-txn-291"></a>

### I-TXN-291 · Select advance rows for regional enrichment

`integration` · trigger `called-by:erpnext.controllers.accounts_controller.get_advance_payment_entries_for_regional` · applies to Payment Reconciliation, Payment Entry · India-specific · confidence high

Use submitted payments for the exact party type and party. Receivable parties use Receive, paid-from account and source rate, others Pay, paid-to and target rate. Require membership in the supplied party accounts or the provided default advance account with separate advance booking enabled. Select the payment name, date, remarks, separate account flag, side account, currency and rate. Order each query by posting date ascending and apply a truthy limit separately.

**Conditions**

- The regional advance lookup calls the base payment query.

**Steps**

1. With an order list or all-orders selection, join reference children by parent and order type. Restrict to listed names when supplied. Return the allocated amount, reference row and order. Append positive unallocated balances separately when enabled.
2. With a condition require the given company, optional name substring and inclusive supplied posting bounds. Only with `get_payments` exactly true apply supplied cost center, accounting dimensions and truthy inclusive minimum and maximum bounds on unallocated amount.
3. Match scalar dimensions exactly and collection dimensions by membership. Allow blank or null values for collections only outside strict user permissions.

**Settings**

- System Settings `apply_strict_user_permissions` excludes blank dimension alternatives when enabled.

**Evidence** [payment_entry.py L358–389](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L358-L389) `get_advance_payment_entries_for_regional`; [accounts_controller.py L4183–4237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4183-L4237) `<module>`; [accounts_controller.py L4240–4335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4240-L4335) `<module>`

---

<a id="i-txn-292"></a>

### I-TXN-292 · Build ordinary buying valuation charges

`calculation` · trigger `before_save, before_submit` · applies to Purchase Invoice, Purchase Receipt · India-specific · confidence high

Use Valuation and Valuation and Total rows only. Convert discounted base tax numerically, negating Deduct. Pool On Net Total amounts and retain each account and sign. Spread each Actual charge marked for full stock allocation across coded stock and fixed assets only. Spread remaining non-itemized charges individually across all coded items, including nonstock shares that will be discarded.

**Conditions**

- Purchase Invoice or Purchase Receipt enters the valuation adapter before regional tax capitalization.

**Steps**

1. Use stock codes under [I-TXN-145](/kb/rules/i-txn-2/#i-txn-145) plus codes marked fixed asset on buying rows. For quantity charges and previous-row amount or total charges with `allocate_by_item_wise_tax` and a nonzero discounted base amount, use signed item details directly.
2. Prefer nonempty temporary details joined by tax index, otherwise stored rows joined by tax name and mapped from item name to index. Keep the last amount per item per tax. Sum these amounts with the shares under [I-TXN-293](/kb/rules/i-txn-3/#i-txn-293).

**Formula**

For each nonfinal coded row with quantity or rejected quantity, reduce the pool by the sum of signed base net amount times account rate divided by 100. With a sales incoming rate use quantity times that rate as the base. Parse item tax rates, skipping unavailable rates and treating missing keys as zero. The position matching the largest row index instead receives the remaining pool.

**Evidence** [transaction.py L1905–1907](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1905-L1907) `update_valuation_rate`; [buying_controller.py L902–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L902-L944) `<module>`; [buying_controller.py L1034–1119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1034-L1119) `<module>`; [buying_controller.py L2244–2254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2244-L2254) `<module>`; [buying_controller.py L49–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L49-L49) `<module>`; [buying_controller.py L772–776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L772-L776) `<module>`; [accounts_controller.py L2784–2792](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2784-L2792) `<module>`

**Tests cited** `TestIneligibleITC.test_purchase_invoice_with_update_stock`, `TestIneligibleITC.test_purchase_receipt_and_then_purchase_invoice`

---

<a id="i-txn-293"></a>

### I-TXN-293 · Spread each buying charge separately

`calculation` · trigger `before_save, before_submit` · applies to Purchase Invoice, Purchase Receipt · India-specific · confidence high

Skip zero charges and empty sets. Use numeric base net amounts keyed by index. If their sum is zero use numeric quantities. On noninternal Purchase Receipts valuing rejected materials use rejected quantity on zero-quantity rows except for returns linked to original receipt rows with nonzero accepted quantity or zero item tax. Fetch those originals by linked child names. Skip a zero denominator and omit rows with zero basis.

**Conditions**

- The buying valuation split in [I-TXN-292](/kb/rules/i-txn-3/#i-txn-292) requires a proportional charge.

**Settings**

- Buying Settings `set_valuation_rate_for_rejected_materials` defaults off.

**Formula**

For each participating row except the last, round its basis divided by total basis times this charge to its `item_tax_amount` precision under [I-TXN-289](/kb/rules/i-txn-3/#i-txn-289). Round the remaining amount at the last participating row’s precision.

**Evidence** [transaction.py L1905–1907](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1905-L1907) `update_valuation_rate`; [buying_controller.py L1121–1174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1121-L1174) `<module>`; [buying_settings.json L248–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L248-L254) `<module>`

**Tests cited** `TestIneligibleITC.test_purchase_invoice_with_update_stock`, `TestIneligibleITC.test_purchase_receipt_and_then_purchase_invoice`

---

<a id="i-txn-294"></a>

### I-TXN-294 · Set the rate before regional capitalization

`calculation` · trigger `before_save, before_submit` · applies to Purchase Invoice, Purchase Receipt · India-specific · confidence high

Set the initial rate to zero for uncoded rows, rows without quantity or rejected quantity and rows outside stock and assets. For remaining rows store the combined shares in `item_tax_amount` rounded at row precision, round row floats except the conversion factor and replace a numerically zero factor from item and unit or one. Compute the unit rate before regional selection.

**Conditions**

- The underlying buying valuation runs on a receipt or invoice.

**Steps**

1. Use base net amount. With a sales incoming rate use rounded stock quantity times that rate divided by the conversion factor, substituting rejected quantity for a zero quantity on an internal receipt. If the amount remains false and rejected valuation is enabled, use rejected quantity times base net rate.
2. Convert quantities by the factor and round each to stock quantity precision. Start with accepted quantity and add rejected quantity only for stock-updating invoices billing rejected material outside same-company internal supply. If zero, try converted rejected quantity then unrounded quantity times factor.
3. Under old subcontracting total matching supplied rows by reference name. Refresh stock input rates when reset is enabled by default, using supplier warehouse, posting date and time, negative consumption, row and serial or batch context. Accept only positive replacement rates. Write each consumed quantity times rate rounded to amount precision and store the sum in `rm_supp_cost`.

**Settings**

- Buying Settings `set_valuation_rate_for_rejected_materials` defaults off. Adding rejected quantity requires that setting and `bill_for_rejected_quantity_in_purchase_invoice`, which defaults on.

**Formula**

Initial valuation rate = (net amount plus row tax plus landed cost plus either old subcontract supplied cost or purchase invoice amount difference) divided by valued stock quantity without final rounding.

**Evidence** [transaction.py L1905–1907](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1905-L1907) `update_valuation_rate`; [buying_controller.py L926–989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L926-L989) `<module>`; [buying_controller.py L1026–1032](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1026-L1032) `<module>`; [buying_controller.py L1408–1414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L1408-L1414) `<module>`; [buying_controller.py L2257–2259](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2257-L2259) `<module>`; [buying_controller.py L2276–2278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L2276-L2278) `<module>`; [buying_settings.py L77–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.py#L77-L115) `<module>`; [buying_settings.json L140–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L140-L146) `<module>`; [buying_settings.json L248–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/buying_settings/buying_settings.json#L248-L254) `<module>`; [subcontracting_controller.py L1822–1849](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/subcontracting_controller.py#L1822-L1849) `<module>`

**Tests cited** `TestIneligibleITC.test_purchase_invoice_with_update_stock`, `TestIneligibleITC.test_purchase_receipt_and_then_purchase_invoice`

---

<a id="i-txn-295"></a>

### I-TXN-295 · Resolve stock accounts through warehouse hierarchy

`defaulting` · trigger `called-by:update_regional_gl_entries` · applies to Purchase Invoice, Purchase Receipt, Bill of Entry · India-specific · confidence high

Reuse the nonempty company warehouse cache outside tests. Otherwise query all company warehouses ordered by left then right tree bounds. Prefer the warehouse account, then a mapped parent. If the working map is empty and a parent exists, the helper attempts one containing same-company node with a populated account by descending left bound.

**Conditions**

- A marked stock destination under [I-TXN-151](/kb/rules/i-txn-2/#i-txn-151) needs the warehouse map.

**Steps**

1. Then try the company default inventory account, then the sole nongroup Stock account for that company. Omit unresolved warehouses without raising the missing account warning.
2. Cache resolved warehouses with account currency by name. An absent mapping leaves destination resolution to the row expense account.

**Edge cases**

- The containing-node fallback references tree bounds omitted from the warehouse projection.

**Evidence** [ineligible_itc.py L33–36](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L33-L36) `IneligibleITC.warehouse_account_map`; [ineligible_itc.py L281–293](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L281-L293) `IneligibleITC.get_item_expense_account`; [__init__.py L19–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L19-L96) `<module>`; [__init__.py L105–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/__init__.py#L105-L114) `<module>`

**Tests cited** `TestIneligibleITC.test_purchase_invoice_with_update_stock`, `TestIneligibleITC.test_purchase_receipt_and_then_purchase_invoice`

---

<a id="i-txn-296"></a>

### I-TXN-296 · Link customs valuation to landed cost rows

`calculation` · trigger `called-by:update_landed_cost_voucher_for_gst_expense` · applies to Bill of Entry, Landed Cost Voucher · India-specific · confidence high

Group purchase invoice items by parent from the customs source’s invoice and detail links. Index duty and customs row name by invoice detail, last match winning. For stock-updating invoices use the invoice rows directly. Otherwise if the first invoice item has a receipt, use submitted receipt rows by linked detail name. Else query submitted receipt items by invoice and prorate duty by quantity.

**Conditions**

- A Bill of Entry is mapped to Landed Cost Voucher.

**Steps**

1. Index selected rows by name. Date the voucher today, choose manual distribution, add each distinct parent reference and fetch receipt items. Assign duty and customs link by receipt detail.
2. Append total duty against the customs expense account and warn on a difference from source duty. Then run [I-TXN-158](/kb/rules/i-txn-2/#i-txn-158).

**Refused when**

- No selected items blocks mapping for lack of landed cost rows.
- Zero invoice quantity can cause unguarded division when prorating split receipts.

**Formula**

For receipts created from an invoice, multiply invoice detail duty by receipt row quantity and divide by invoice row quantity without rounding. The customs detail link remains the same across splits.

**Evidence** [ineligible_itc.py L515–516](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L515-L516) `update_landed_cost_voucher_for_gst_expense`; [bill_of_entry.py L605–667](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L605-L667) `<module>`; [bill_of_entry.py L671–733](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L671-L733) `<module>`; [bill_of_entry.py L736–763](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L736-L763) `<module>`

**Tests cited** `TestIneligibleITC.test_purchase_invoice_with_bill_of_entry`

---

<a id="i-txn-297"></a>

### I-TXN-297 · Rebase invoice schedules after gross advances

`calculation` · trigger `validate` · applies to Sales Invoice · India-specific · confidence high

A point-of-sale or opening invoice clears the payment terms template and returns from schedule processing. Otherwise use party account currency or resolve it from party and company. Take rounded totals falling back to grand totals separately in both currencies and deduct the corresponding write-offs. Deduct a nonzero gross advance in the party account currency and derive the opposite total.

**Conditions**

- [I-TXN-178](/kb/rules/i-txn-2/#i-txn-178) writes the gross advance after the ceiling check.

**Steps**

1. For an empty schedule prefer applicable automatic order terms under [I-TXN-298](/kb/rules/i-txn-3/#i-txn-298), then the terms template, otherwise append a 100 percent row using the adjusted amounts and due date or the first available bill, posting or transaction date.

**Settings**

- Accounts Settings `automatically_fetch_payment_terms` defaults off.

**Formula**

For company-currency receivables divide the remaining base amount by conversion rate and round at `grand_total` precision. Otherwise multiply the remaining invoice amount by conversion rate and round at `base_grand_total` precision.

**Evidence** [sales_invoice.py L284–286](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L284-L286) `set_and_validate_advances_with_gst`; [accounts_controller.py L3094–3161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3094-L3161) `<module>`; [accounts_settings.json L217–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L217-L223) `<module>`

**Tests cited** `TestAdvancePaymentEntry.test_payment_entry_allocation`, `TestAdvancePaymentEntry.test_payment_entry_allocation_with_inclusive_tax_invoice`, `TestPaymentReconciliationMatrix.test_multiple_advances_in_one_invoice`, `TestMultiCurrencyReconciliation.test_fx_excl_payment_via_advance_in_invoice`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-txn-298"></a>

### I-TXN-298 · Refresh payment term balances

`calculation` · trigger `validate` · applies to Sales Invoice · India-specific · confidence high

Automatic order terms require all items on the same linked sales order and an order template or schedule. If the invoice template allocates by terms and that order path applies, replace the schedule even if populated and suppress the default template. Otherwise recalculate each row and preserve settlements only on submitted edits outside submission.

**Conditions**

- Schedule processing continues beyond the early exit in [I-TXN-297](/kb/rules/i-txn-3/#i-txn-297).

**Steps**

1. When fetching order terms clear the schedule and copy template, term, dates, portion, payment mode, description and discount data. Recompute dates with configured bases against the invoice date, retaining credit days and months and discount validity. Discount dates require a nonzero discount.
2. For amount discounts on percentage rows scale by new versus original payment amount at payment precision, or zero when the old amount is zero. Copied outstanding balances start at the new payment amounts.

**Formula**

For a nonzero portion multiply each adjusted total by the percentage divided by 100 and round at its own payment amount precision. Otherwise retain the payment amount and round its conversion to base payment precision. Round each outstanding at its field precision after subtracting any preserved paid and discounted amounts, using base paid and converted discount for base outstanding.

**Evidence** [sales_invoice.py L284–286](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L284-L286) `set_and_validate_advances_with_gst`; [accounts_controller.py L3135–3210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3135-L3210) `<module>`; [accounts_controller.py L3220–3314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3220-L3314) `<module>`

**Tests cited** `TestAdvancePaymentEntry.test_payment_entry_allocation`, `TestAdvancePaymentEntry.test_payment_entry_allocation_with_inclusive_tax_invoice`, `TestPaymentReconciliationMatrix.test_multiple_advances_in_one_invoice`, `TestMultiCurrencyReconciliation.test_fx_excl_payment_via_advance_in_invoice`

---

<a id="i-txn-299"></a>

### I-TXN-299 · Validate and clean up cancelled waybills

`automation` · trigger `called-by:auto_cancel_e_invoice_e_waybill` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Before sending the request require the waybill and check the load timestamp plus one day against now. Unlike automatic candidate selection this strict check converts a missing timestamp to now. Update or create the log by number ignoring permissions, merge cancellation data into load information and defer cleanup under [I-TXN-196](/kb/rules/i-txn-2/#i-txn-196).

**Conditions**

- Joint or standalone cancellation reaches the waybill request. Cleanup requires a cancelled log.

**Steps**

1. Force-delete every File attached by document type and name whose filename begins with the waybill PDF stem and ends with the PDF extension, ignoring permissions. The stem uses e-Waybill followed by an underscore and the log number.
2. Refresh document information. Outside a pending response publish a realtime PDF deletion update for that document.

**Refused when**

- An absent waybill blocks cancellation for lack of a number.
- A timestamp more than one day old blocks cancellation as outside the allowed window.

**Evidence** [sales_invoice.py L144–145](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L144-L145) `before_cancel`; [purchase_invoice.py L97–101](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L97-L101) `before_cancel`; [e_waybill.py L1302–1310](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1302-L1310) `<module>`; [e_waybill.py L1480–1482](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1480-L1482) `<module>`; [e_waybill.py L1535–1544](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1535-L1544) `<module>`; [data.py L151–166](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L151-L166) `<module>`; [e_waybill.py L1027–1063](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1027-L1063) `<module>`; [e_waybill.py L924–959](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L924-L959) `<module>`

**Tests cited** `TestEWaybill.test_cancel_e_waybill`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-txn-300"></a>

### I-TXN-300 · Retrieve a party category from registration data

`integration` · trigger `validate` · applies to Company, Customer, Supplier, Address · India-specific · confidence high

Prefer one completed Integration Request for the public search endpoint whose request data contains the GSTIN and whose modification time is strictly newer than the configured cutoff. No explicit sort is requested. Use its decoded result. With no archive hit, missing output or malformed JSON, skip the public call during a cached server failure or fetch fresh data otherwise.

**Conditions**

- The autofill conditions in [I-TXN-002](/kb/rules/i-txn-1/#i-txn-002) hold and the validated number is present.

**Steps**

1. On fresh success enqueue a long-queue registration update with GSTIN, status, legal and trade names defaulting to empty text and registration and cancellation dates parsed day first without throwing. On a caught request failure log and clear the message, caching server errors for 60 seconds, then fall back to local inference.
2. Map regular and composition to their registered categories, distributor, deductor and electronic collector to their respective categories, both SEZ variants to SEZ and UN bodies and foreign missions to UIN Holders. Map the nonresident online provider category to Overseas and URP to Unregistered. Fall back to [I-TXN-003](/kb/rules/i-txn-1/#i-txn-003) for an unknown category.

**Settings**

- GST Settings `archive_party_info_days` defaults to seven. A false duration disables archive lookup.

**Evidence** [party.py L44–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/party.py#L44-L64) `fetch_or_guess_gst_category`; [gstin_info.py L27–39](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L27-L39) `<module>`; [gstin_info.py L62–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L62-L111) `<module>`; [gstin_info.py L114–144](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L114-L144) `<module>`; [gstin_info.py L266–279](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L266-L279) `<module>`; [gst_settings.json L369–375](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L369-L375) `<module>`

**Tests cited** `TestUtils.test_gstin_info_fetched_only_when_gstin_or_category_changes`, `TestUtils.test_validate_deemed_export_party`

---

<a id="i-txn-301"></a>

### I-TXN-301 · Resolve default list order and limits

`integration` · trigger `called-by:frappe.get_list` · applies to Account, Purchase Invoice, Item Tax Template Detail, Subcontracting Receipt, Stock Entry · confidence high

For ordinary list calls retain permission checks. The unrestricted list helper disables them and supplies a zero page length by default. With no requested limit, integer conversion gives zero and no row cap applies. Use the current document type’s sort fields and directions, falling back to creation descending. On PostgreSQL grouped or distinct selections skip this ordering with a warning. No secondary key resolves ties in the single-field defaults here. Account and template detail searches use the unrestricted helper. Reference searches for subcontracting and the purchase reconciliation lookup use the permission-aware helper.

**Conditions**

- A transaction lookup uses `get_list` or `get_all` without a custom sort or limit.

**Evidence** [__init__.py L1402–1404](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1402-L1404) `<module>`; [__init__.py L1426–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1426-L1429) `<module>`; [qb_query.py L26–41](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L26-L41) `<module>`; [qb_query.py L193–211](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L193-L211) `<module>`; [query.py L342–342](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L342-L342) `<module>`; [query.py L364–382](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L364-L382) `<module>`; [query.py L1336–1368](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1336-L1368) `<module>`; [utils.py L114–133](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/utils.py#L114-L133) `<module>`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `<module>`; [utils.py L20–20](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/utils.py#L20-L20) `<module>`; [__init__.py L1407–1407](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1407-L1407) `<module>`; [__init__.py L1384–1384](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1384-L1384) `<module>`; [company.py L259–272](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L259-L272) `update_gst_settings`; [taxes_controller.py L231–241](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L231-L241) `CustomTaxController.get_item_tax_map`; [subcontracting_transaction.py L342–348](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L342-L348) `get_subcontracting_receipt_references`; [subcontracting_transaction.py L384–391](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L384-L391) `get_stock_entry_references`; [payment_entry.py L51–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L51-L60) `get_reconciliation_status_for_invoice_list`

---

<a id="i-txn-302"></a>

### I-TXN-302 · Assemble outstanding references before GST enrichment

`integration` · trigger `api:india_compliance.gst_india.overrides.payment_entry.get_outstanding_reference_documents` · applies to Payment Entry · confidence high

Decode text arguments as JSON. After the access checks in [I-TXN-159](/kb/rules/i-txn-2/#i-txn-159), default to fetching invoices when neither invoices nor orders were requested. A Supplier on hold for Payments or All returns an empty list until the release date, indefinitely if no date exists. Assemble negative balances first, then outstanding invoices, then requested orders. An empty assembled list gives a notice identifying the party and requested kinds unless validation mode suppresses it. Filter for readable vouchers afterwards.

**Conditions**

- The Payment Entry override calls the standard lookup.

**Steps**

1. Apply supplied company, cost center, active dimension values and inclusive posting and due date bounds. For positive balances pass the outstanding bounds and voucher list, replacing that list with the exact voucher type and number when both are supplied. With separate advances replace a matching advance account with the primary party account for this search.
2. Split qualifying invoice and order rows by payment terms. For invoices start the exchange rate at one. For a different party account currency use the voucher conversion rate for registered invoice types or the journal rate for Journal Entry. Fetch the supplier bill number on Purchase Invoice.
3. When fetching invoices also request negative balances except for Employee, passing the original party account, shared conditions and supplied voucher type and number. Fetch orders only on request using the posting date, party, company, currencies and full filter arguments.

**Edge cases**

- Member exits the standard lookup before the party permission test with no collection. Iterating this result in the override can fail before enrichment.

**Evidence** [payment_entry.py L2511–2610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2511-L2610) `<module>`; [payment_entry.py L2611–2702](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2611-L2702) `<module>`; [payment_entry.py L2705–2725](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2705-L2725) `<module>`; [supplier.py L105–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L105-L111) `<module>`; [payment_entry.py L26–26](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L26-L26) `<module>`; [payment_entry.py L27–39](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L27-L39) `get_outstanding_reference_documents`

---

<a id="i-txn-303"></a>

### I-TXN-303 · Load waybill hints and details on a Delivery Note

`state` · trigger `onload` · applies to Delivery Note · India-specific · confidence high

When a Delivery Note without a waybill number is loaded and its `gst_category` is Overseas and a waybill would apply, the load response carries `shipping_address_in_india`, and nothing else is loaded. When the note has a waybill number, the waybill log details are attached as `e_waybill_info` only if the API is enabled, `enable_e_waybill` is on, either `enable_e_waybill_from_dn` or `auto_cancel_e_waybill` is on, and a log is found. This is the Delivery Note part of [I-TXN-185](/kb/rules/i-txn-2/#i-txn-185).

**Settings**

- GST Settings `enable_e_waybill`, `enable_e_waybill_from_dn` and `auto_cancel_e_waybill` control whether details are loaded.

**Edge cases**

- A note with a waybill never receives the shipping hint.

**Evidence** [delivery_note.py L15–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/delivery_note.py#L15-L29) `onload`; [hooks.py L189–190](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L189-L190) `<module>`

---

<a id="i-txn-304"></a>

### I-TXN-304 · Validate a Delivery Note and its export port

`validation` · trigger `validate` · applies to Delivery Note · India-specific · confidence high

Delivery Note validation first runs the shared transaction validation. If that returns false, meaning GST handling does not apply, nothing further is checked. Otherwise only the export port notice of [I-TXN-184](/kb/rules/i-txn-2/#i-txn-184) follows; the invoice-only checks of a Sales Invoice are not run. The delivery form restricts `port_address` to Indian addresses and, after saving a note to which waybills apply without a `customer_address`, shows an alert that a billing address is needed.

**Evidence** [delivery_note.py L32–36](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/delivery_note.py#L32-L36) `validate`; [hooks.py L198–198](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L198-L198) `<module>`; [delivery_note.js L4–26](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/delivery_note.js#L4-L26) `<module>`

---

<a id="i-txn-305"></a>

### I-TXN-305 · Fill item tax template rates in the form

`defaulting` · trigger `client` · applies to Item Tax Template · India-specific · confidence high

When the user changes `gst_rate` (and it is not null) the form recomputes every tax row: a zero rate sets 0 on every row, including non-GST accounts; otherwise the rate is negated for accounts in the negative-rate list, halved for intra-state accounts, kept whole for inter-state accounts, and rows of any other account are left unchanged. For a saved template whose treatment is not Non-GST, a banner lists the company GST accounts missing from the rows. The fetch button removes rows without an account and adds one row per missing account with its computed rate. The account lists come from [I-TXN-034](/kb/rules/i-txn-1/#i-txn-034) and are cached per company while the form stays open; a failed request is not cached.

**Edge cases**

- A missing account that is neither intra-state nor inter-state, such as a cess account, is added with an empty rate when the template rate is nonzero.
- The halving is not rounded.

**Evidence** [item_tax_template.js L4–50](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/item_tax_template.js#L4-L50) `<module>`; [item_tax_template.js L52–77](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/item_tax_template.js#L52-L77) `<module>`; [item_tax_template.js L79–94](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/item_tax_template.js#L79-L94) `<module>`; [item_tax_template.py L68–75](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/item_tax_template.py#L68-L75) `get_valid_gst_accounts`

---

<a id="i-txn-306"></a>

### I-TXN-306 · Copy HSN taxes onto an item in the form

`defaulting` · trigger `client` · applies to Item · India-specific · confidence high

When `gst_hsn_code` changes on an Item form whose tax table is empty, the browser loads the GST HSN Code record and adds one tax row per entry, copying only `item_tax_template`, `tax_category` and `valid_from`. It does not copy `minimum_net_rate` or `maximum_net_rate`, unlike the server default of [I-TXN-031](/kb/rules/i-txn-1/#i-txn-031), which then skips the item because the table is no longer empty. The item quick-entry form also sets the code from the chosen Item Group.

**Edge cases**

- An item filled through the form loses the net-rate ranges of the classification.

**Evidence** [item.js L6–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/item.js#L6-L18) `<module>`; [quick_entry.js L386–396](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/quick_entry.js#L386-L396) `<module>`; [item.py L33–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/item.py#L33-L49) `set_taxes_from_hsn_code`

---

<a id="i-txn-307"></a>

### I-TXN-307 · Default GST fields in the address and party forms

`defaulting` · trigger `client` · applies to Address, Customer, Supplier · India-specific · confidence high

On an Address form, choosing a `country` other than India sets the category to Overseas, and choosing India re-runs the GSTIN handler. A new unsaved Address with links and no GSTIN copies `gstin` and `gst_category` from its first link when that link is one of the GST party types. On Address, Customer and Supplier forms every GSTIN change sets `gst_category` from the browser inference: without GSTIN, Overseas for a foreign country and otherwise Unregistered; with GSTIN, in order Tax Deductor, Tax Collector, Registered Regular, UIN Holders, then Overseas. The browser version does not preserve Registered Composition, SEZ, Deemed Export or Input Service Distributor, and returns no value for an unmatched number.

**Edge cases**

- The server re-infers the category on save ([I-TXN-002](/kb/rules/i-txn-1/#i-txn-002) and [I-TXN-003](/kb/rules/i-txn-1/#i-txn-003)), so the browser value is only a proposal.

**Evidence** [address.js L9–50](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/address.js#L9-L50) `<module>`; [party.js L147–155](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/party.js#L147-L155) `<module>`; [utils.js L442–453](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L442-L453) `<module>`; [supplier.js L8–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/supplier.js#L8-L8) `<module>`; [customer.js L8–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/customer.js#L8-L8) `<module>`; [party.py L26–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/party.py#L26-L41) `set_gst_category`

---

<a id="i-txn-308"></a>

### I-TXN-308 · Offer and require the company GSTIN on a journal form

`defaulting` · trigger `client` · applies to Journal Entry · India-specific · confidence high

On a draft Journal Entry, or a submitted one whose `company_gstin` may be edited after submission, the form loads the company GSTINs as choices. For a new record, and whenever the company changes, a current value that is among the choices is kept; otherwise the field takes the only choice or is cleared. Changing or removing an account row makes `company_gstin` required exactly when some row uses one of the company GST accounts.

**Evidence** [journal_entry.js L1–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/journal_entry.js#L1-L22) `<module>`; [journal_entry.js L24–51](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/journal_entry.js#L24-L51) `<module>`; [journal_entry.py L33–39](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/journal_entry.py#L33-L39) `set_or_validate_company_gstin`

---

<a id="i-txn-309"></a>

### I-TXN-309 · Fill asset values and company address in the movement form

`defaulting` · trigger `client` · applies to Asset Movement · India-specific · confidence high

For an Indian registered company, picking an asset on a movement row sets `taxable_value` to its value after depreciation, and clearing the asset sets 0. When the company or purpose changes and waybills apply to asset movements, both `bill_from_address` and `bill_to_address` are cleared and the company default address is placed in `bill_to_address` for a Receipt and in `bill_from_address` otherwise. The address pickers offer only enabled Indian addresses. After saving a movement that needs a waybill, a missing party address raises an alert.

**Evidence** [asset_movement.js L100–116](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/asset_movement.js#L100-L116) `<module>`; [asset_movement.js L80–95](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/asset_movement.js#L80-L95) `<module>`; [asset_movement.js L21–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/asset_movement.js#L21-L23) `<module>`; [asset_movement.js L43–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/asset_movement.js#L43-L52) `<module>`; [asset_movement.py L49–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/asset_movement.py#L49-L60) `AssetMovementController.set_fields`

---

<a id="i-txn-310"></a>

### I-TXN-310 · Check GSTIN and PAN as typed on party forms

`validation` · trigger `client` · applies to Company, Customer, Supplier, Address · India-specific · confidence high

On these forms a typed GSTIN shorter than 15 characters is ignored and a longer one is refused. A 15 character value is checked in the browser for format and check digit, upper-cased and looked up for duplicates; where the form has a PAN field and characters 3 to 12 form a PAN, the PAN is filled. On Company, Customer and Supplier a PAN of 10 or more characters is trimmed, upper-cased, checked and looked up for duplicates. For Customer and Supplier the PAN fourth character sets the party type: F gives Partnership, C gives Company and anything else Individual. A transporter supplier with no transporter id receives the GSTIN as `gst_transporter_id`.

**Refused when**

- A GSTIN longer than 15 characters is refused as needing 15.
- A PAN that is not 10 characters or does not match the pattern is refused.
- An invalid 15 character GSTIN only shows a message saying it is invalid and yields no value.

**Edge cases**

- For an invalid GSTIN the script still assigns the empty result to the field before trying to read the PAN from it.

**Open questions**

- The effect of the browser script reading characters from the emptied GSTIN on forms with a PAN field was not run.

**Evidence** [party.js L42–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/party.js#L42-L93) `<module>`; [party.js L158–165](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/party.js#L158-L165) `<module>`; [supplier.js L12–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/supplier.js#L12-L22) `<module>`; [utils.js L401–440](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L401-L440) `<module>`; [customer.js L3–4](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/customer.js#L3-L4) `<module>`; [company.js L3–4](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/company.js#L3-L4) `<module>`; [address.js L3–3](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/address.js#L3-L3) `<module>`; [party.py L67–82](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/party.py#L67-L82) `validate_pan`

---

<a id="i-txn-311"></a>

### I-TXN-311 · Warn when a saved party needs overseas transactions enabled

`validation` · trigger `client` · applies to Company, Customer, Supplier, Address · India-specific · confidence high

After saving one of these records, if `enable_overseas_transactions` is off and the record's `gst_category` is one of the import categories, the form shows an orange warning that transactions for this party need the setting enabled. The save is not blocked.

**Settings**

- GST Settings `enable_overseas_transactions`.

**Evidence** [party.js L95–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/party.js#L95-L111) `<module>`; [address.js L5–5](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/address.js#L5-L5) `<module>`; [party.py L18–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/party.py#L18-L23) `validate_party`

---

<a id="i-txn-312"></a>

### I-TXN-312 · Autofill party and address from a GSTIN in quick entry

`integration` · trigger `client` · applies to Customer, Supplier, Address · India-specific · confidence high

In the quick-entry dialog a GSTIN entry sets the party type from its sixth character (F Partnership, C Company, otherwise Individual) for Customer and Supplier. When the API and `autofill_party_info` are on and `sandbox_mode` is off, a 15 character GSTIN is looked up and its category, business name (as party name or address title) and permanent address fill the dialog, with the other addresses selectable by postal code. Otherwise the state is derived from the GSTIN and the category is inferred in the browser.

**Settings**

- GST Settings `autofill_party_info` and `sandbox_mode`.

**Evidence** [quick_entry.js L88–122](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/quick_entry.js#L88-L122) `<module>`; [quick_entry.js L4–10](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/quick_entry.js#L4-L10) `<module>`; [quick_entry.js L402–421](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/quick_entry.js#L402-L421) `<module>`; [quick_entry.js L494–525](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/quick_entry.js#L494-L525) `<module>`; [party.py L152–169](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/party.py#L152-L169) `make_address`

---

<a id="i-txn-313"></a>

### I-TXN-313 · Flag unreconciled bills on the payment form

`integration` · trigger `client:refresh, client:reference_name, client:get_outstanding_documents` · applies to Payment Entry · India-specific · confidence high

Show a warning icon, titled as 2A/2B status Unreconciled, beside each Purchase Invoice reference whose status is exactly Unreconciled. The form takes statuses from the load map on refresh, from the outstanding lookup for a Supplier payment, and from a direct value read when one reference is picked. Other statuses show no icon and a row never gets a second icon. The warning does not block saving.

**Conditions**

- The payment form has Purchase Invoice reference rows and a status for them.

**Evidence** [payment_entry.py L65–73](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L65-L73) `onload`; [payment_entry.js L56–129](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/payment_entry.js#L56-L129) `<module>`; [payment_entry.js L1–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/payment_entry.js#L1-L9) `<module>`

---

<a id="i-txn-314"></a>

### I-TXN-314 · Refresh customer GST details on the payment form

`defaulting` · trigger `client:party, client:customer_address` · applies to Payment Entry · India-specific · confidence high

Only for a Customer party with no refresh already running, a party change replaces the address with the customer default and forces the place of supply to be derived again through `update_party_details`. A later change of `customer_address` calls the general detail lookup without `update_place_of_supply`. That lookup would keep a supplied `place_of_supply`, but the form sends no `place_of_supply` among its arguments, so the server derives it again. For Payment Entry the lookup is treated as a sales lookup and returns before any tax template or tax rows are chosen. It returns nothing when no company registration is passed and the company is not Indian registered.

**Conditions**

- `party_type` is Customer, a party is set and `__updating_gst_details` is not set.

**Steps**

1. Send the customer, address, billing registration, category and company registration to the server.
2. Write the returned values to the form. On a submitted document keep only `POST_SUBMIT_GST_FIELDS`.

**Evidence** [payment_entry.js L47–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/payment_entry.js#L47-L53) `<module>`; [payment_entry.js L131–150](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/payment_entry.js#L131-L150) `<module>`; [payment_entry.py L118–142](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L118-L142) `update_party_details`; [transaction.py L862–866](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L862-L866) `get_gst_details`; [transaction.py L884–906](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L884-L906) `get_gst_details`; [transaction.js L197–215](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L197-L215) `<module>`

---

<a id="i-txn-315"></a>

### I-TXN-315 · Choose payment form addresses

`defaulting` · trigger `client:company, client:customer_address query` · applies to Payment Entry · India-specific · confidence high

Changing the company fetches its default address into `company_address`. The customer address picker lists only addresses linked to the chosen party of the selected party type, and refuses to open before a party is chosen.

**Refused when**

- Opening the address picker without a party asks for the party first.

**Evidence** [payment_entry.js L13–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/payment_entry.js#L13-L45) `<module>`; [payment_entry.py L122–123](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L122-L123) `update_party_details`

---

<a id="i-txn-316"></a>

### I-TXN-316 · Move a draft claim period with the posting date

`defaulting` · trigger `client:posting_date` · applies to Purchase Invoice · India-specific · confidence high

When the posting date changes on a draft, the form overwrites `itc_claim_period` with the month and year of that date and shows a blue notice. A period of Deferred is kept, and an unchanged period writes nothing. The server validation on its own would keep an existing period, so this overwrite is a form behaviour only.

**Conditions**

- The document is a draft with a posting date and the period is not Deferred.

**Porting notes**

- A hand-chosen later period is lost when the posting date is edited. Documents saved without the form keep their period.

**Evidence** [purchase_invoice.js L39–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/purchase_invoice.js#L39-L41) `<module>`; [utils.js L492–510](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L492-L510) `<module>`; [itc_claim.py L45–46](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L45-L46) `set_or_validate_itc_claim_period`; [purchase_invoice.py L82–82](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L82-L82) `validate`

---

<a id="i-txn-317"></a>

### I-TXN-317 · Lock reverse charge for imported goods on the form

`validation` · trigger `client:gst_category, client:is_reverse_charge, client:items, client:refresh` · applies to Purchase Invoice · India-specific · confidence high

For an import supplier category with any coded item outside service prefix 99, make `is_reverse_charge` read only and clear it on a draft. Also make it read only when the invoice is marked out of scope for a reason other than Opening Entry. In other cases the field stays editable.

**Conditions**

- A purchase form event touches the category, scope flag, items or reverse charge.

**Evidence** [purchase_invoice.js L142–179](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/purchase_invoice.js#L142-L179) `<module>`; [purchase_invoice.py L382–386](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L382-L386) `validate_reverse_charge`; [boot.py L23–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/boot.py#L23-L23) `set_bootinfo`

---

<a id="i-txn-318"></a>

### I-TXN-318 · Stop uncoded import lines while editing

`validation` · trigger `client:gst_category, client:item_code, client:gst_hsn_code` · applies to Purchase Invoice · India-specific · confidence high

For an import supplier category and an Indian registered company, raise an error as soon as any named item row has no `gst_hsn_code`. Unlike the server check this form check does not consider the out of scope flag and does not test code length.

**Refused when**

- A named item without a code gets a message that the HSN code is mandatory for that supplier category.

**Evidence** [purchase_invoice.js L158–168](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/purchase_invoice.js#L158-L168) `<module>`; [purchase_invoice.js L125–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/purchase_invoice.js#L125-L139) `<module>`; [purchase_invoice.py L389–393](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L389-L393) `validate_hsn_codes`

---

<a id="i-txn-319"></a>

### I-TXN-319 · Offer follow-up documents from a purchase

`permission` · trigger `client:refresh` · applies to Purchase Invoice · India-specific · confidence high

Offer Bill of Entry creation on a submitted invoice with `is_boe_applicable` and pending quantity. Offer ISD Distribution Invoices on a submitted invoice with `is_isd_applicable` when the ineligibility reason is not the place of supply restriction, `isd_credit_distributed_percent` is below 100 and the user can create that document.

**Conditions**

- The purchase form is refreshed after submission.

**Evidence** [purchase_invoice.js L71–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/purchase_invoice.js#L71-L98) `<module>`; [purchase_invoice.py L41–46](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L41-L46) `onload`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-txn-320"></a>

### I-TXN-320 · Return a created purchase to reconciliation

`automation` · trigger `client:before_save, client:on_submit` · applies to Purchase Invoice · India-specific · confidence high

When the form was opened with an inward supply record, copy it onto the document before each save so the server comparison can run. After submit wait two seconds, go back to the source reconciliation screen and link the new invoice with that inward supply if the screen has reconciliation tabs.

**Conditions**

- The form carries `_inward_supply`.

**Porting notes**

- The link is made by the browser after submission, so a document submitted elsewhere is not linked by this path.

**Evidence** [purchase_invoice.js L101–122](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/purchase_invoice.js#L101-L122) `<module>`; [purchase_invoice.py L273–275](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L273-L275) `validate_with_inward_supply`

---

<a id="i-txn-321"></a>

### I-TXN-321 · Show the reconciliation status on the purchase form

`integration` · trigger `client:refresh` · applies to Purchase Invoice · India-specific · confidence high

When `reconciliation_status` is filled, describe the supplier bill number field with a coloured 2A/2B status line. Reconciled is green, Unreconciled red, Ignored and Not Applicable grey and Match Found yellow.

**Conditions**

- The document has a reconciliation status.

**Edge cases**

- The guard meant to skip unsubmitted documents negates the document status before comparing, so it never matches and drafts show the line too.

**Evidence** [purchase_invoice.js L64–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/purchase_invoice.js#L64-L64) `<module>`; [utils.js L518–535](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L518-L535) `<module>`; [purchase_invoice.py L126–132](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L126-L132) `set_reconciliation_status`

---

<a id="i-txn-322"></a>

### I-TXN-322 · Remind about missing waybill addresses after save

`validation` · trigger `client:after_save` · applies to Sales Invoice, Purchase Invoice, Purchase Receipt, Stock Entry, Subcontracting Receipt · India-specific · confidence high

Show a yellow ten second alert when a saved document would need a waybill but lacks an address. A Sales Invoice without `customer_address` that is neither return nor debit note asks for the billing address. A purchase invoice or receipt without `supplier_address`, from an Unregistered supplier or as a return, asks for the supplier address. These three also require the threshold to be met. A Stock Entry without `bill_to_address` asks for the party address and a Subcontracting Receipt without `supplier_address` asks for the supplier address, with no threshold test. Saving is not blocked.

**Conditions**

- The form-side waybill applicability test passes.

**Porting notes**

- The threshold comes from a server call. An undefined answer is treated as an unreachable threshold.

**Evidence** [sales_invoice.js L36–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/sales_invoice.js#L36-L53) `<module>`; [purchase_invoice.js L43–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/purchase_invoice.js#L43-L59) `<module>`; [purchase_receipt.js L26–42](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/purchase_receipt.js#L26-L42) `<module>`; [stock_entry.js L66–75](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/stock_entry.js#L66-L75) `<module>`; [subcontracting_receipt.js L68–77](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/subcontracting_receipt.js#L68-L77) `<module>`; [e_waybill_actions.js L1294–1314](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1294-L1314) `<module>`; [sales_invoice.py L168–185](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L168-L185) `is_e_waybill_applicable`

---

<a id="i-txn-323"></a>

### I-TXN-323 · Restrict sales form choices

`validation` · trigger `client:setup, client:refresh` · applies to Sales Invoice · India-specific · confidence high

The `port_address` picker lists only addresses in India. The waybill status choices are limited to Pending and Not Applicable plus whatever value the invoice already holds.

**Evidence** [sales_invoice.js L21–25](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/sales_invoice.js#L21-L25) `<module>`; [sales_invoice.js L70–76](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/sales_invoice.js#L70-L76) `<module>`; [sales_invoice.py L87–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L87-L93) `validate_port_address`

---

<a id="i-txn-324"></a>

### I-TXN-324 · Warn when a taxable sale charges no GST

`validation` · trigger `client:refresh` · applies to Sales Invoice · India-specific · confidence high

Add a red dashboard comment to a saved, unmodified sales invoice that has a company registration, is in scope, has a Taxable or Zero-Rated item and has no tax row with a `gst_tax_type`. If the first item is Zero-Rated the comment also needs `is_export_with_gst`. Nothing is blocked.

**Conditions**

- The form has no unsaved changes.

**Edge cases**

- The zero rated test looks only at the first item row.

**Evidence** [sales_invoice.js L56–88](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/sales_invoice.js#L56-L88) `<module>`; [sales_invoice.py L62–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L62-L64) `validate`

---

<a id="i-txn-325"></a>

### I-TXN-325 · Fill movement addresses on the stock form

`defaulting` · trigger `client:onload, client:supplier_address, client:source_warehouse_address, client:target_warehouse_address, client:company` · applies to Stock Entry · India-specific · confidence high

On a draft, copy a party or warehouse address into its movement role and make that role read only, or make it editable again when the source is blank. The supplier address fills bill-from on a returning Material Transfer and bill-to otherwise. Source and target warehouse addresses fill ship-from and ship-to. A company change fetches the default company address only for Send to Subcontractor, Subcontracting Delivery or Return Raw Material to Customer, into bill-from unless it is a returning Material Transfer. Ship address pickers list enabled Indian addresses.

**Conditions**

- The stock form is a draft.

**Porting notes**

- A missing bill-from on an outward movement, or bill-to on a return, makes the server skip GST validation entirely.

**Evidence** [stock_entry.js L139–152](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/stock_entry.js#L139-L152) `<module>`; [stock_entry.js L77–114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/stock_entry.js#L77-L114) `<module>`; [stock_entry.js L169–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/stock_entry.js#L169-L192) `<module>`; [stock_entry.js L22–24](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/stock_entry.js#L22-L24) `<module>`; [utils.js L59–63](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L59-L63) `<module>`; [stock_entry.py L21–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/stock_entry.py#L21-L29) `StockEntryController.ignore_gst_validations`

---

<a id="i-txn-326"></a>

### I-TXN-326 · Collect original movement references from the form

`integration` · trigger `client:fetch_original_doc_ref` · applies to Stock Entry, Subcontracting Receipt · India-specific · confidence high

On a Stock Entry, add every submitted Send to Subcontractor entry of the same subcontracting order that shares an item, skipping names already listed. On a Subcontracting Receipt, ask the server for related receipts and stock entries using supplier, supplied items, received items and order links, and add only new document type and name pairs. The manual pickers allow Stock Entry only on the former and Stock Entry or Subcontracting Receipt on the latter.

**Conditions**

- The user presses the fetch button.

**Edge cases**

- The stock form fetch does not filter by supplier, while its manual picker does.

**Evidence** [stock_entry.js L120–136](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/stock_entry.js#L120-L136) `<module>`; [stock_entry.js L156–163](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/stock_entry.js#L156-L163) `<module>`; [stock_entry.js L28–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/stock_entry.js#L28-L41) `<module>`; [subcontracting_receipt.js L79–108](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/subcontracting_receipt.js#L79-L108) `<module>`; [subcontracting_receipt.js L24–54](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/subcontracting_receipt.js#L24-L54) `<module>`; [subcontracting_transaction.py L291–310](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L291-L310) `get_relevant_references`

---

<a id="i-txn-327"></a>

### I-TXN-327 · Choose tax templates on subcontracting forms

`defaulting` · trigger `client:taxes_and_charges` · applies to Subcontracting Order, Subcontracting Receipt, Stock Entry · India-specific · confidence high

Offer only enabled tax templates of the document company. Selecting one rebuilds the tax rows in the browser through the shared tax controller. The total taxable field is `total` on orders and receipts and `total_taxable_value` on stock entries. On the server every subcontracting document other than a receipt is handled by the order controller, which clears the template and rows before save when waybill handling is off.

**Conditions**

- A subcontracting or stock form is open.

**Evidence** [subcontracting_order.js L3–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/subcontracting_order.js#L3-L19) `<module>`; [subcontracting_receipt.js L6–11](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/subcontracting_receipt.js#L6-L11) `<module>`; [stock_entry.js L8–13](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/stock_entry.js#L8-L13) `<module>`; [stock_entry.js L44–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/stock_entry.js#L44-L47) `<module>`; [subcontracting_transaction.py L248–252](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L248-L252) `get_transaction_controller`; [custom_transaction_controller.py L145–149](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L145-L149) `CustomEwaybillController.before_save`

---

<a id="i-txn-328"></a>

### I-TXN-328 · Refresh GST details from the form

`defaulting` · trigger `client` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Stock Entry, Subcontracting Order, Subcontracting Receipt, Asset Movement · India-specific · confidence high

In the browser, a change to `tax_category`, `company_gstin`, `place_of_supply`, `is_reverse_charge` or `is_out_of_scope_of_gst` asks the server for GST details ([I-TXN-082](/kb/rules/i-txn-1/#i-txn-082)). Sales types also react to `customer_address`, `shipping_address_name` and `is_export_with_gst`; Stock Entry to `bill_from_address` and `bill_to_address`; Asset Movement to those two plus `ship_to_address` and `purpose`; Subcontracting Order and Receipt to `supplier_gstin`; other types to `supplier_address`. The returned values are written to the form.

**Conditions**

- The form has a company and is not currently applying party details.
- A party is selected (`party_name` on Quotation), except on Asset Movement and on a non-return Stock Entry with purpose Material Transfer or Material Issue.

**Steps**

1. Ignore changes of `place_of_supply`, `bill_from_address`, `bill_to_address` and `ship_to_address` that are caused by applying a server result.
2. Ask for a recalculated place of supply when the change was to `company_gstin`, `bill_to_address`, `ship_to_address`, `customer_address`, `shipping_address_name` or `supplier_address`.
3. Combine changes made while a request is pending into one request, sent after other server calls finish.
4. On a submitted document apply only `gst_category`, `place_of_supply`, `billing_address_gstin` and `supplier_gstin` from the reply; otherwise apply every returned value.

**Edge cases**

- The form sends `gst_category` but not `bill_from_gst_category` or `bill_to_gst_category`, although the server reads those two for Stock Entry and Asset Movement when deciding interstate status and the source state.
- For a Quotation not addressed to a Customer no party name is sent to the server.

**Evidence** [transaction.js L5–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L5-L16) `<module>`; [transaction.js L27–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L27-L43) `<module>`; [transaction.js L57–84](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L57-L84) `<module>`; [transaction.js L86–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L86-L139) `<module>`; [transaction.js L143–195](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L143-L195) `<module>`; [transaction.js L197–216](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L197-L216) `<module>`; [transaction.js L18–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L18-L18) `<module>`; [transaction.py L629–635](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L629-L635) `is_inter_state_supply`; [transaction.py L655–661](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L655-L661) `get_source_state_code`

---

<a id="i-txn-329"></a>

### I-TXN-329 · Prefill transporter ID on the supplier form

`defaulting` · trigger `client` · applies to Supplier · India-specific · confidence high

On the supplier form, when the GSTIN is entered for a supplier marked `is_transporter` and `gst_transporter_id` is still empty, the browser copies the GSTIN into the transporter ID once the GSTIN is at least 15 characters long. Each change of the transporter ID also asks the server to validate it, but only when it is exactly 15 characters long. The save-time rules of [I-TXN-013](/kb/rules/i-txn-1/#i-txn-013) and [I-TXN-014](/kb/rules/i-txn-1/#i-txn-014) still apply.

**Conditions**

- The user edits the supplier form in the browser.

**Evidence** [supplier.js L11–27](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/supplier.js#L11-L27) `<module>`; [utils.js L281–290](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L281-L290) `<module>`; [supplier.py L20–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/supplier.py#L20-L33) `validate_gst_transporter_id`

---

<a id="i-txn-330"></a>

### I-TXN-330 · Block overseas category in the form when disabled

`validation` · trigger `client` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice · India-specific · confidence high

When the user changes `gst_category` on a transaction form, the browser refuses an overseas transaction if `enable_overseas_transactions` is off and the company is a registered Indian company. SEZ always counts as overseas. For Overseas the test depends on whether the page has a list of sales types loaded at all, not on the current document type; when it does, Overseas counts only with place of supply 96-Other Countries, so purchase forms follow the sales definition, unlike the server rule [I-TXN-058](/kb/rules/i-txn-1/#i-txn-058).

**Settings**

- GST Settings `enable_overseas_transactions` permits the selection.

**Refused when**

- An overseas selection with the setting off raises a message asking to enable SEZ and overseas transactions in GST Settings.

**Edge cases**

- The server check on save still applies to the cases the browser lets through.

**Evidence** [transaction.js L218–240](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L218-L240) `<module>`; [transaction.js L258–260](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L258-L260) `<module>`; [transaction.js L27–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L27-L29) `<module>`; [transaction.py L755–766](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L755-L766) `validate_overseas_gst_category`

---

<a id="i-txn-331"></a>

### I-TXN-331 · Preview marketplace supply type on the form

`defaulting` · trigger `client` · applies to Sales Invoice, Sales Order, Delivery Note · India-specific · confidence high

In the browser, a change to `ecommerce_gstin` or `is_reverse_charge` sets `ecommerce_supply_type`. Without an operator number the field is blanked. With one, reverse charge selects the section 9(5) payment category and otherwise the section 52 collection category. Nothing happens when GST Settings does not enable sales through e-commerce operators.

**Conditions**

- The form is a Sales Invoice, Sales Order or Delivery Note.

**Settings**

- GST Settings `enable_sales_through_ecommerce_operators` gates the browser preview.

**Edge cases**

- The server value in [I-TXN-125](/kb/rules/i-txn-2/#i-txn-125) does not read this switch but additionally requires `company_gstin` and active GST validation, so the form preview and the loaded or printed value can differ.

**Evidence** [transaction.js L49–51](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L49-L51) `<module>`; [transaction.js L384–392](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L384-L392) `set_e_commerce_ecommerce_supply_type`; [transaction.js L394–407](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L394-L407) `_set_e_commerce_ecommerce_supply_type`; [transaction.py L2228–2235](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2228-L2235) `get_ecommerce_supply_type`

---

<a id="i-txn-332"></a>

### I-TXN-332 · Check party GSTIN status on the form

`validation` · trigger `client` · applies to transaction forms · India-specific · confidence high

In the browser, a change to the party GSTIN (`billing_address_gstin` on sales, `supplier_gstin` otherwise), `posting_date` or `transaction_date` fetches the registration record and checks it against the document date. A refresh of the form only shows the status. The check needs GST Settings `validate_gstin_status` and an Indian registered company. It raises a message for a missing registration date, a date before registration, a cancelled registration on or after its cancellation date, or a status other than Active or Cancelled.

**Conditions**

- The GSTIN has 15 characters; a shorter or blank value only clears the status note.

**Steps**

1. Reuse the record already fetched for the same GSTIN on this form, otherwise ask the server.
2. When the server returns no record, substitute a status of Not Available and keep checking.
3. Use `posting_date` when the form has it, otherwise `transaction_date`.

**Settings**

- GST Settings `validate_gstin_status` enables the check.

**Refused when**

- A missing registration date or an earlier document date is reported as registered on the given date.
- A cancelled number on or after cancellation asks for an earlier date.
- Any other status is reported by name.

**Edge cases**

- A GSTIN with no stored record has no registration date, so the form reports a registration problem although the server check in [I-TXN-065](/kb/rules/i-txn-1/#i-txn-065) passes an absent record.
- These are form messages on field change; the save is governed by the server checks in [I-TXN-064](/kb/rules/i-txn-1/#i-txn-064) and [I-TXN-065](/kb/rules/i-txn-1/#i-txn-065).

**Evidence** [transaction.js L27–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L27-L32) `<module>`; [transaction.js L262–288](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L262-L288) `set_and_validate_gstin_status`; [transaction.js L297–314](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L297-L314) `_set_gstin_status`; [transaction.js L316–355](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L316-L355) `validate_gstin_status`; [utils.js L211–231](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L211-L231) `set_gstin_status`; [gstin.py L157–181](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L157-L181) `get_gstin_status`; [transaction.py L1690–1695](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1690-L1695) `validate_gstin_status`

---
