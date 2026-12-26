---
title: "I-EINV-EWB: rules 241 to 361"
description: "Rule catalogue for E-invoice, e-way bill, GSTIN and PAN checks and the government API clients, part 3 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 4 for [E-invoice, e-way bill, GSTIN and PAN checks and the government API clients](/kb/india-gst/i-einv-ewb/). Source: `resilient-tech/india-compliance` at `e5fa88154747`.

<a id="i-einv-ewb-241"></a>

### I-EINV-EWB-241 · Payment mode output

`defaulting` · trigger `called-by:EInvoiceData.get_mode_of_payment` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

The builder deduplicates payment row modes and includes the invoice mode only for a paid invoice with a populated mode. No modes produce no value. Otherwise it joins the set with comma and space and sanitizes to at most 18 characters. Modes shorter than three characters after joining yield no value. No filter removes null row modes before joining, so a null member can fail.

**Conditions**

- The builder deduplicates payment row modes and includes the invoice mode only for a paid invoice with a populated mode.
- Otherwise it joins the set with comma and space and sanitizes to at most 18 characters.

**Steps**

1. The builder deduplicates payment row modes and includes the invoice mode only for a paid invoice with a populated mode.
2. No modes produce no value.
3. Otherwise it joins the set with comma and space and sanitizes to at most 18 characters.

**Edge cases**

- Otherwise it joins the set with comma and space and sanitizes to at most 18 characters.

**Porting notes**

- Set traversal gives no stable ordering.

**Evidence** [e_invoice.py L956–967](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L956-L967) `EInvoiceData.get_mode_of_payment`; [transaction_data.py L29–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L29-L33) `<module>`; [transaction_data.py L529–539](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L529-L539) `<module>`; [transaction_data.py L581–604](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L581-L604) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="i-einv-ewb-242"></a>

### I-EINV-EWB-242 · Supply code

`defaulting` · trigger `called-by:EInvoiceData.get_supply_type` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Self-invoices map Unregistered to `RCMDOM` and Overseas to `RCMIMP`. Otherwise regular and composition registrations, UIN holders, deductors, collectors and distributors map to `B2B`, Unregistered to `B2C`, SEZ to SEZ, Overseas to EXP and Deemed Export to `DEXP`. For SEZ or for sales with both Overseas category and 96-Other Countries the builder appends WP with export tax or `WOP` without. Both category mappings use direct lookup and have no default for unknown categories. Overseas with domestic sales supply retains the base code.

**Conditions**

- Otherwise regular and composition registrations, UIN holders, deductors, collectors and distributors map to `B2B`, Unregistered to `B2C`, SEZ to SEZ, Overseas to EXP and Deemed Export to `DEXP`.
- For SEZ or for sales with both Overseas category and 96-Other Countries the builder appends WP with export tax or `WOP` without.

**Steps**

1. Self-invoices map Unregistered to `RCMDOM` and Overseas to `RCMIMP`.
2. Otherwise regular and composition registrations, UIN holders, deductors, collectors and distributors map to `B2B`, Unregistered to `B2C`, SEZ to SEZ, Overseas to EXP and Deemed Export to `DEXP`.
3. For SEZ or for sales with both Overseas category and 96-Other Countries the builder appends WP with export tax or `WOP` without.

**Edge cases**

- Otherwise regular and composition registrations, UIN holders, deductors, collectors and distributors map to `B2B`, Unregistered to `B2C`, SEZ to SEZ, Overseas to EXP and Deemed Export to `DEXP`.

**Evidence** [e_invoice.py L969–977](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L969-L977) `EInvoiceData.get_supply_type`; [e_invoice.py L13–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_invoice.py#L13-L16) `<module>`; [__init__.py L56–67](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L56-L67) `<module>`; [__init__.py L86–89](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L86-L89) `<module>`; [__init__.py L580–591](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L580-L591) `<module>`; [__init__.py L604–609](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L604-L609) `<module>`

**Tests cited** `TestEInvoice.test_request_data_for_foreign_transactions`, `TestPurchaseInvoiceEInvoice.test_rcm_domestic_e_invoice_workflow`, `TestPurchaseInvoiceEInvoice.test_rcm_import_of_services`

---

<a id="i-einv-ewb-243"></a>

### I-EINV-EWB-243 · Combined transport gate

`validation` · trigger `called-by:EInvoiceData.set_transporter_details` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

The invoice attempts transport composition only for a non-self-invoice with a defined threshold, grand total at least that threshold, `generate_e_waybill_with_e_invoice` enabled and no existing waybill. Otherwise the builder skips transport composition. The threshold is resolved before the self-invoice exit under [I-EINV-EWB-338](/kb/rules/i-einv-ewb-3/#i-einv-ewb-338) and [I-EINV-EWB-339](/kb/rules/i-einv-ewb-3/#i-einv-ewb-339). This compares the adjusted base grand total, without a separate goods or standalone waybill enablement test.

**Conditions**

- The invoice attempts transport composition only for a non-self-invoice with a defined threshold, grand total at least that threshold, `generate_e_waybill_with_e_invoice` enabled and no existing waybill.
- Otherwise the builder skips transport composition.

**Settings**

- GST Settings — The invoice attempts transport composition only for a non-self-invoice with a defined threshold, grand total at least that threshold, `generate_e_waybill_with_e_invoice` enabled and no existing waybill.

**Edge cases**

- Otherwise the builder skips transport composition.

**Evidence** [e_invoice.py L979–997](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L979-L997) `EInvoiceData.set_transporter_details`; [e_waybill.py L2036–2043](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L2036-L2043) `_get_e_waybill_threshold`; [e_waybill.py L2046–2061](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L2046-L2061) `get_intrastate_threshold`; [e_waybill.py L2064–2078](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L2064-L2078) `get_state_code_wise_config`; [transaction_data.py L153–164](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L153-L164) `<module>`

**Tests cited** `TestEInvoice.test_generate_e_invoice_with_goods_item`, `TestPurchaseInvoiceEInvoice.test_rcm_domestic_e_invoice_workflow`

---

<a id="i-einv-ewb-244"></a>

### I-EINV-EWB-244 · Seller and buyer roles

`defaulting` · trigger `called-by:EInvoiceData.set_party_address_details` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

The company always requires an address registration. The party requires one except on self-invoices or Overseas invoices. For self-invoices the party sells and the company buys and the builder stops after billing addresses. Otherwise the company sells and the party buys. Both receive their transaction legal names.

**Steps**

1. Map the transaction GSTIN values.
2. Decide which side sells and which checks a registration.
3. Load the billing destination as buyer and the billing source as seller.
4. Stop for a self-invoice.

**Edge cases**

- The e-invoice keeps seller and buyer as on the original for returns and credit notes; the addresses are not swapped as they are for an e-Waybill.

**Evidence** [e_invoice.py L999–1026](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L999-L1026) `EInvoiceData.set_party_address_details`; [e_waybill.py L1210–1216](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1210-L1216) `get_address_map`; [e_waybill.py L1247–1249](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1247-L1249) `get_billing_shipping_address_map`

**Tests cited** `TestPurchaseInvoiceEInvoice.test_rcm_domestic_e_invoice_workflow`, `TestPurchaseInvoiceEInvoice.test_rcm_import_of_services`

---

<a id="i-einv-ewb-245"></a>

### I-EINV-EWB-245 · Additional invoice addresses

`defaulting` · trigger `called-by:EInvoiceData.set_party_address_details` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Initialize shipping and dispatch as absent and leave both absent on self-invoices. Otherwise prefer a populated port only for Overseas with place of supply 96-Other Countries, falling back to the shipping address. Load a nonempty destination only if different from the customer address. In sandbox or from 2099-12-31 inclusive in Indian time, suppress equal buyer and shipping GSTINs unless shipping is URP. Independently load any dispatch address differing from the company address.

**Conditions**

- Only non-self-invoices evaluate additional addresses.
- The port requires foreign supply. Both additional addresses require a populated distinct link.
- Shipping suppression requires a matching non-URP registration and active rollout.

**Steps**

1. Initialize shipping and dispatch as absent and leave both absent on self-invoices.
2. Otherwise prefer a populated port only for Overseas with place of supply 96-Other Countries, falling back to the shipping address.
3. Load a nonempty destination only if different from the customer address.
4. In sandbox or from 2099-12-31 inclusive in Indian time, suppress equal buyer and shipping GSTINs unless shipping is URP.
5. Independently load any dispatch address differing from the company address.

**Settings**

- GST Settings sandbox mode activates the shipping registration comparison before the rollout date.

**Evidence** [e_invoice.py L1028–1046](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1028-L1046) `EInvoiceData.set_party_address_details`; [__init__.py L594–609](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L594-L609) `<module>`; [__init__.py L11–11](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L11-L11) `<module>`; [e_invoice.py L1021–1026](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1021-L1026) `EInvoiceData.set_party_address_details`; [e_invoice.py L808–811](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L808-L811) `EInvoiceData.__init__`; [e_invoice.py L544–550](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L544-L550) `is_rcm_self_invoice`; [__init__.py L943–953](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L943-L953) `<module>`; [__init__.py L6–11](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L6-L11) `<module>`

**Tests cited** `TestEInvoice.test_request_data_for_different_shipping_dispatch_address`, `TestEInvoice.test_e_invoice_ship_to_gstin_outside_sandbox`, `TestEInvoice.test_e_invoice_for_same_buyer_and_ship_to_gstin`, `TestEInvoice.test_e_invoice_ship_to_gstin_in_sandbox`, `TestUtils.test_is_ship_to_gstin_applicable_rolls_over_in_ist`

**Audit** round 1: incomplete, then corrected

---

<a id="i-einv-ewb-246"></a>

### I-EINV-EWB-246 · Invoice header envelope

`integration` · trigger `called-by:EInvoiceData.get_invoice_data` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Sandbox replaces the number with a random six-character string stripped of leading zeros or `test_invoice_no` in tests, then applies the matching identity routine. Version 1.1 groups scheme, supply, reverse charge and commerce registration under `TranDtls` and type, number and date under `DocDtls`. `SellerDtls` and `BuyerDtls` repeat legal name as trade name and carry registration, both lines, city, postal and state codes. Buyer also receives place of supply. Outside tests the sandbox draws each character independently from upper and lower case ASCII letters and digits. Removing leading zeros can shorten the transmitted number.

**Conditions**

- Sandbox replaces the number with a random six-character string stripped of leading zeros or `test_invoice_no` in tests, then applies the matching identity routine.

**Steps**

1. Sandbox replaces the number with a random six-character string stripped of leading zeros or `test_invoice_no` in tests, then applies the matching identity routine.
2. Version 1.1 groups scheme, supply, reverse charge and commerce registration under `TranDtls` and type, number and date under `DocDtls`.
3. `SellerDtls` and `BuyerDtls` repeat legal name as trade name and carry registration, both lines, city, postal and state codes.
4. Buyer also receives place of supply.

**Settings**

- GST Settings sandbox mode enables test identities and number substitution.

**Edge cases**

- Sandbox replaces the number with a random six-character string stripped of leading zeros or `test_invoice_no` in tests, then applies the matching identity routine.
- Outside tests the transmitted sandbox number is random on every build, so it does not match the invoice name stored in the system.

**Evidence** [e_invoice.py L1048–1093](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1048-L1093) `EInvoiceData.get_invoice_data`; [__init__.py L377–383](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/__init__.py#L377-L383) `<module>`; [transaction_data.py L39–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L39-L49) `<module>`

**Tests cited** `TestEInvoice.test_generate_e_invoice_with_goods_item`, `TestPurchaseInvoiceEInvoice.test_rcm_domestic_e_invoice_workflow`

---

<a id="i-einv-ewb-247"></a>

### I-EINV-EWB-247 · Invoice value blocks

`calculation` · trigger `called-by:EInvoiceData.get_invoice_data` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

`ValDtls` contains assessable, central, state and integrated amounts, combined cess, discount, rounding, other charges and base and foreign totals. `PayDtls` carries payee, mode, terms, paid, due and days. `RefDtls` holds preceding number and date. `EwbDtls` contains transporter ID and name, mode as text, distance, receipt number and date and vehicle number and type. A null transport mode converts to blank and is removed by generation cleanup. Numeric modes become text. The combined cess amount is rounded to two places after adding both rounded components under [I-EINV-EWB-219](/kb/rules/i-einv-ewb-2/#i-einv-ewb-219).

**Steps**

1. `ValDtls` contains assessable, central, state and integrated amounts, combined cess, discount, rounding, other charges and base and foreign totals.
2. `PayDtls` carries payee, mode, terms, paid, due and days.
3. `RefDtls` holds preceding number and date.
4. `EwbDtls` contains transporter ID and name, mode as text, distance, receipt number and date and vehicle number and type.

**Edge cases**

- Before transmission, `sanitize_data` removes every value that is empty (null, blank text, empty object or list) while keeping numeric zero. A preceding-document block, transport block or payment field with no values is therefore omitted entirely, and `TotInvValFc` is omitted when it is blank.

**Formula**

`CesVal` is the two-place rounded sum of cess and non-ad-valorem cess.

**Evidence** [e_invoice.py L1094–1135](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1094-L1135) `EInvoiceData.get_invoice_data`; [transaction_data.py L523–526](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L523-L526) `<module>`; [data.py L1213–1215](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1213-L1215) `<module>`; [data.py L2956–2965](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2956-L2965) `<module>`; [transaction_data.py L503–526](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L503-L526) `<module>`; [transaction_data.py L142–145](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L142-L145) `<module>`; [transaction_data.py L503–520](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L503-L520) `GSTTransactionData.sanitize_data`; [e_invoice.py L828–834](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L828-L834) `EInvoiceData.get_data`

**Tests cited** `TestEInvoice.test_generate_e_invoice_with_goods_item`, `TestEInvoice.test_refund_transaction_invoice_total`

**Audit** round 1: faithful, then none-needed

---

<a id="i-einv-ewb-248"></a>

### I-EINV-EWB-248 · Optional invoice blocks

`integration` · trigger `called-by:EInvoiceData.get_invoice_data` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Dispatch adds `DispDtls` with address title and postal details. Shipping adds `ShipDtls` with GSTIN, title as both names and postal details. Only foreign non-self-invoices add `ExpDtls`. `RCMIMP` puts the seller country code in `OrgCntry` on every line.

**Conditions**

- Dispatch adds `DispDtls` with address title and postal details.
- Shipping adds `ShipDtls` with GSTIN, title as both names and postal details.
- Only foreign non-self-invoices add `ExpDtls`.
- `RCMIMP` puts the seller country code in `OrgCntry` on every line.

**Steps**

1. Dispatch adds `DispDtls` with address title and postal details.
2. Shipping adds `ShipDtls` with GSTIN, title as both names and postal details.
3. Only foreign non-self-invoices add `ExpDtls`.
4. `RCMIMP` puts the seller country code in `OrgCntry` on every line.

**Evidence** [e_invoice.py L1137–1166](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1137-L1166) `EInvoiceData.get_invoice_data`; [e_invoice.py L13–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_invoice.py#L13-L16) `<module>`; [__init__.py L604–609](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L604-L609) `<module>`

**Tests cited** `TestEInvoice.test_request_data_for_different_shipping_dispatch_address`, `TestEInvoice.test_request_data_for_foreign_transactions`, `TestPurchaseInvoiceEInvoice.test_rcm_import_of_services`

---

<a id="i-einv-ewb-249"></a>

### I-EINV-EWB-249 · Sandbox sales identities

`defaulting` · trigger `called-by:EInvoiceData.set_sandbox_details` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

For a non-self-invoice the sandbox overwrites seller and any dispatch with 02AMBPG7773M002, state 02 and postal code 171001. Overseas invoices with supply place 96-Other Countries stop there. Otherwise the buyer becomes 36AMBPG7773M002 in state 36 with postal code 500055. A non-`URP` shipping address uses the seller identity with postal code 173212. Positive integrated tax selects buyer state for supply, otherwise seller state.

**Conditions**

- For a non-self-invoice the sandbox overwrites seller and any dispatch with 02AMBPG7773M002, state 02 and postal code 171001.
- Otherwise the buyer becomes 36AMBPG7773M002 in state 36 with postal code 500055.
- A non-`URP` shipping address uses the seller identity with postal code 173212.
- Positive integrated tax selects buyer state for supply, otherwise seller state.
- This branch requires sandbox mode and a non-self-invoice. The foreign branch skips buyer and shipping substitutions.

**Steps**

1. For a non-self-invoice the sandbox overwrites seller and any dispatch with 02AMBPG7773M002, state 02 and postal code 171001.
2. Overseas invoices with supply place 96-Other Countries stop there.
3. Otherwise the buyer becomes 36AMBPG7773M002 in state 36 with postal code 500055.
4. A non-`URP` shipping address uses the seller identity with postal code 173212.
5. Positive integrated tax selects buyer state for supply, otherwise seller state.

**Settings**

- GST Settings sandbox mode enables test identities and number substitution.

**Edge cases**

- For a non-self-invoice the sandbox overwrites seller and any dispatch with 02AMBPG7773M002, state 02 and postal code 171001.
- Otherwise the buyer becomes 36AMBPG7773M002 in state 36 with postal code 500055.
- Positive integrated tax selects buyer state for supply, otherwise seller state.

**Evidence** [e_invoice.py L1168–1184](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1168-L1184) `EInvoiceData.set_sandbox_details`; [e_waybill.py L4–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L4-L18) `<module>`; [e_invoice.py L1048–1057](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1048-L1057) `EInvoiceData.get_invoice_data`; [__init__.py L604–609](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L604-L609) `<module>`; [transaction_data.py L39–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L39-L49) `<module>`

**Tests cited** `TestEInvoice.test_e_invoice_ship_to_gstin_in_sandbox`

---

<a id="i-einv-ewb-250"></a>

### I-EINV-EWB-250 · Sandbox self-invoice identities

`defaulting` · trigger `called-by:EInvoiceData.set_sandbox_self_invoice_details` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

On a sandbox self-invoice the buyer becomes 02AMBPG7773M002 with state and supply place 02 and postal code 171001. Only `RCMDOM` changes seller state and postal code, retaining seller GSTIN. Positive integrated tax selects 36 and 500055, otherwise 02 and 171001.

**Conditions**

- On a sandbox self-invoice the buyer becomes 02AMBPG7773M002 with state and supply place 02 and postal code 171001.
- Only `RCMDOM` changes seller state and postal code, retaining seller GSTIN.
- Positive integrated tax selects 36 and 500055, otherwise 02 and 171001.
- This branch requires a self-invoice and sandbox mode.

**Steps**

1. On a sandbox self-invoice the buyer becomes 02AMBPG7773M002 with state and supply place 02 and postal code 171001.
2. Only `RCMDOM` changes seller state and postal code, retaining seller GSTIN.
3. Positive integrated tax selects 36 and 500055, otherwise 02 and 171001.

**Settings**

- GST Settings sandbox mode enables test identities and number substitution.

**Edge cases**

- Positive integrated tax selects 36 and 500055, otherwise 02 and 171001.

**Evidence** [e_invoice.py L1186–1197](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1186-L1197) `EInvoiceData.set_sandbox_self_invoice_details`; [e_waybill.py L4–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L4-L18) `<module>`; [e_invoice.py L13–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_invoice.py#L13-L16) `<module>`; [e_invoice.py L1048–1057](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1048-L1057) `EInvoiceData.get_invoice_data`; [transaction_data.py L39–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L39-L49) `<module>`

**Tests cited** `TestPurchaseInvoiceEInvoice.test_rcm_domestic_e_invoice_workflow`, `TestPurchaseInvoiceEInvoice.test_rcm_domestic_inter_state_with_goods_and_services`, `TestPurchaseInvoiceEInvoice.test_rcm_import_of_services`

---

<a id="i-einv-ewb-251"></a>

### I-EINV-EWB-251 · Invoice line envelope

`integration` · trigger `called-by:EInvoiceData.get_item_data` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

`SlNo` is the row number as text. The builder sends description, service flag, HSN, barcode, unit, quantity, price, discount and serial. Both `TotAmt` and `AssAmt` receive taxable amount. It includes aggregate GST rate, three component amounts, cess rate and both cess amounts, non-taxable value as `OthChrg`, total item value and batch name and expiry.

**Steps**

1. `SlNo` is the row number as text.
2. The builder sends description, service flag, HSN, barcode, unit, quantity, price, discount and serial.
3. Both `TotAmt` and `AssAmt` receive taxable amount.
4. It includes aggregate GST rate, three component amounts, cess rate and both cess amounts, non-taxable value as `OthChrg`, total item value and batch name and expiry.

**Edge cases**

- Empty values are removed afterwards by `sanitize_data`, so a line with no batch number or expiry carries no `BchDtls` block and a blank barcode or serial number is not sent; numeric zeros are kept.

**Evidence** [e_invoice.py L1199–1226](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1199-L1226) `EInvoiceData.get_item_data`; [transaction_data.py L503–520](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L503-L520) `GSTTransactionData.sanitize_data`

**Tests cited** `TestEInvoice.test_batch_details_in_item_list`, `TestEInvoice.test_generate_e_invoice_with_goods_item`, `TestEInvoice.test_request_data_with_nil_exempted_item_as_line_item`

---

<a id="i-einv-ewb-252"></a>

### I-EINV-EWB-252 · Export particulars

`integration` · trigger `called-by:EInvoiceData.get_export_details` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence medium

The export block starts with buyer country code. It includes uppercase currency only if recognized in `CURRENCY_CODES` and different from INR. Only a nonzero quantity with populated HSN outside prefix 99 adds shipping bill number and formatted date. Port is included only for membership in `PORT_CODES`. No goods means an early return even for a recognized port. A missing shipping date becomes blank before cleanup. The export block requires Overseas supply to 96-Other Countries and excludes self-invoices.

**Conditions**

- The export block starts with buyer country code.
- It includes uppercase currency only if recognized in `CURRENCY_CODES` and different from INR.
- Only a nonzero quantity with populated HSN outside prefix 99 adds shipping bill number and formatted date.
- Port is included only for membership in `PORT_CODES`.

**Steps**

1. The export block starts with buyer country code.
2. It includes uppercase currency only if recognized in `CURRENCY_CODES` and different from INR.
3. Only a nonzero quantity with populated HSN outside prefix 99 adds shipping bill number and formatted date.
4. Port is included only for membership in `PORT_CODES`.

**Open questions**

- Which external master revision should replace the pinned currency and port membership lists when they change?

**Evidence** [e_invoice.py L1228–1244](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1228-L1244) `EInvoiceData.get_export_details`; [__init__.py L1077–1082](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1077-L1082) `<module>`; [__init__.py L1530–1530](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1530-L1530) `<module>`; [__init__.py L241–379](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L241-L379) `<module>`; [__init__.py L380–519](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L380-L519) `<module>`; [__init__.py L520–659](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L520-L659) `<module>`; [__init__.py L660–799](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L660-L799) `<module>`; [__init__.py L800–939](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L800-L939) `<module>`; [__init__.py L940–1079](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L940-L1079) `<module>`; [__init__.py L1080–1219](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1080-L1219) `<module>`; [__init__.py L1220–1247](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1220-L1247) `<module>`; [__init__.py L1249–1389](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1249-L1389) `<module>`; [__init__.py L1390–1429](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1390-L1429) `<module>`; [e_invoice.py L1159–1160](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1159-L1160) `EInvoiceData.get_invoice_data`; [__init__.py L604–609](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L604-L609) `<module>`; [data.py L711–739](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L711-L739) `<module>`

**Tests cited** `TestEInvoice.test_request_data_for_foreign_transactions`

---

<a id="i-einv-ewb-253"></a>

### I-EINV-EWB-253 · Amendment isolation

`state` · trigger `before_insert` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Before an amended document is inserted (`amended_from` is set), the hook `clear_e_invoice_e_waybill_on_amend` empties `ewaybill`, `e_waybill_status`, `irn` and `einvoice_status`, touching only those fields that the document type actually has, because amending copies them from the cancelled original. A new document without `amended_from` keeps its values. The logs of the cancelled document are not changed by this hook.

**Conditions**

- The document is being inserted and `amended_from` is set.

**Steps**

1. Return if `amended_from` is empty.
2. Set each of the four fields that exists on the document type to empty.

**Evidence** [transaction.py L1745–1756](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1745-L1756) `clear_e_invoice_e_waybill_on_amend`; [hooks.py L174–175](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L174-L175) `<module>`; [hooks.py L196–197](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L196-L197) `<module>`; [hooks.py L232–232](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L232-L232) `<module>`; [hooks.py L262–263](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L262-L263) `<module>`; [hooks.py L280–281](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L280-L281) `<module>`; [hooks.py L299–300](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L299-L300) `<module>`; [hooks.py L316–317](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L316-L317) `<module>`; [e_waybill.py L1179–1190](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1179-L1190) `get_e_waybill_info`; [e_invoice.py L798–804](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L798-L804) `get_e_invoice_info`

**Audit** round 1: faithful, then none-needed

---

<a id="i-einv-ewb-254"></a>

### I-EINV-EWB-254 · Offline export

`integration` · trigger `api:india_compliance.gst_india.utils.e_waybill.generate_e_waybill_json` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The endpoint parses a list only when the input starts with an opening square bracket. Otherwise it handles one name. Each submit-authorized document receives any supplied parsed transaction changes and, for truthy inputs, requests document delivery even without a difference. It appends each offline payload in order to `billLists` and returns JSON version 1.0.0621 with indentation 4. Delivery only appends a previously unsent document to a pending web response after applying field permissions and collecting document information.

**Conditions**

- The caller has submit permission on each named document.

**Steps**

1. Parse the names.
2. For each document load it with submit permission and run load hooks.
3. Apply supplied transaction changes and request document delivery.
4. Build the offline payload and append it.
5. Return the versioned JSON.

**Refused when**

- A missing submit right prevents export.

**Evidence** [e_waybill.py L87–105](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L87-L105) `generate_e_waybill_json`; [__init__.py L109–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L109-L111) `<module>`; [__init__.py L195–203](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L195-L203) `<module>`; [__init__.py L79–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L79-L85) `<module>`

**Tests cited** `TestEWaybill.test_get_data`

---

<a id="i-einv-ewb-255"></a>

### I-EINV-EWB-255 · Bulk transport access

`permission` · trigger `api:india_compliance.gst_india.utils.e_waybill.bulk_update_transporter_in_docs` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The caller needs submit access to the selected type. The endpoint parses bracket-led input as a list or wraps one name, parses transport values and delegates to local bulk updating.

**Conditions**

- The caller has type-level submit permission.

**Refused when**

- Missing type-level submit permission prevents updates.

**Evidence** [e_waybill.py L113–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L113-L120) `bulk_update_transporter_in_docs`

**Audit** round 1: faithful, then none-needed

---

<a id="i-einv-ewb-256"></a>

### I-EINV-EWB-256 · Bulk transport changes

`state` · trigger `called-by:_bulk_update_transporter_in_docs` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Only requested names with status other than 2 and no waybill qualify. The worker resolves supplier name from the transporter or clears it, then directly writes transporter, name, GST ID, vehicle, receipt number and date, mode, vehicle type and supplied distance. It requests versioning for every updated document. The selection uses all matches with no explicit order, including drafts. It takes the distance and vehicle exactly as supplied without the individual update conversions. The query bypasses list permissions and uses the document type’s default ordering. The seven movement types in this package sort by creation descending. The worker loads each qualifying name without another submit check. It resolves the supplier even if no matches remain.

**Conditions**

- Only requested names with status other than 2 and no waybill qualify.
- The public entry point requires submit permission on the selected type. The query excludes cancelled documents and existing waybills.

**Steps**

1. Only requested names with status other than 2 and no waybill qualify.
2. The worker resolves supplier name from the transporter or clears it, then directly writes transporter, name, GST ID, vehicle, receipt number and date, mode, vehicle type and supplied distance.
3. It requests versioning for every updated document.

**Edge cases**

- All nine fields are always written. A value the caller leaves out is written as empty, so a blank entry in the bulk dialog clears that field on every updated document.
- Unlike the individual update, the values are not stripped of spaces or converted to an integer, the GST transporter ID is not format-checked, and the direct write bypasses the after-submit transport guard of [I-EINV-EWB-427](/kb/rules/i-einv-ewb-4/#i-einv-ewb-427).

**Porting notes**

- Version requests are subject to the framework guards in [I-EINV-EWB-444](/kb/rules/i-einv-ewb-4/#i-einv-ewb-444).

**Evidence** [e_waybill.py L509–547](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L509-L547) `_bulk_update_transporter_in_docs`; [e_waybill.py L113–113](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L113-L113) `<module>`; [e_waybill.py L114–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L114-L120) `bulk_update_transporter_in_docs`; [document.py L1932–1955](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1932-L1955) `<module>`; [__init__.py L1402–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1402-L1429) `<module>`; [qb_query.py L26–47](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L26-L47) `<module>`; [qb_query.py L156–181](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L156-L181) `<module>`; [qb_query.py L194–213](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L194-L213) `<module>`; [query.py L342–345](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L342-L345) `<module>`; [query.py L358–371](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L358-L371) `<module>`; [query.py L1336–1369](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1336-L1369) `<module>`; [utils.py L114–132](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/utils.py#L114-L132) `<module>`; [sales_invoice.json L2420–2421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2420-L2421) `<module>`; [purchase_invoice.json L1789–1790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1789-L1790) `<module>`; [delivery_note.json L1569–1570](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/delivery_note/delivery_note.json#L1569-L1570) `<module>`; [stock_entry.json L846–847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L846-L847) `<module>`; [purchase_receipt.json L1396–1397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.json#L1396-L1397) `<module>`; [asset_movement.json L158–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_movement/asset_movement.json#L158-L159) `<module>`; [subcontracting_receipt.json L747–748](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/subcontracting/doctype/subcontracting_receipt/subcontracting_receipt.json#L747-L748) `<module>`

---

<a id="i-einv-ewb-257"></a>

### I-EINV-EWB-257 · Bulk transport feedback

`automation` · trigger `called-by:_bulk_update_transporter_in_docs` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The service links every requested name omitted from the update in an orange notice attributing exclusion to existing waybills. It also reports success when any row changed, so a partial update produces both notices. The difference is a set, so repeats collapse and order is unspecified. Cancelled and nonexistent names also fall into the warning.

**Conditions**

- It also reports success when any row changed, so a partial update produces both notices.

**Evidence** [e_waybill.py L549–564](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L549-L564) `_bulk_update_transporter_in_docs`; [e_waybill.py L514–525](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L514-L525) `_bulk_update_transporter_in_docs`

---

<a id="i-einv-ewb-258"></a>

### I-EINV-EWB-258 · Queue bulk waybills

`automation` · trigger `api:india_compliance.gst_india.utils.e_waybill.enqueue_bulk_e_waybill_generation` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The endpoint checks type submit access before API and `enable_e_waybill`. It parses bracket-led names as a list and wraps other strings as one name. The worker always uses the long queue with 240 seconds per name. The caller receives the job ID.

**Conditions**

- The caller has type-level submit permission.
- API access is enabled and `enable_e_waybill` is on.

**Steps**

1. Check permission and settings.
2. Parse the names.
3. Queue the job on the long queue and return its ID.

**Settings**

- GST Settings `enable_e_waybill` and API access must be on.

**Refused when**

- Missing submit permission blocks scheduling.
- Disabled API or waybill access prompts activation.

**Evidence** [e_waybill.py L123–143](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L123-L143) `enqueue_bulk_e_waybill_generation`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `<module>`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `<module>`

---

<a id="i-einv-ewb-259"></a>

### I-EINV-EWB-259 · Independent bulk waybills

`automation` · trigger `called-by:generate_e_waybills (long-queue job of the bulk endpoint in I-EINV-EWB-258, and the retry scan of I-EINV-EWB-282)` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Set bulk mode and independently load each name with submit permission, running strict waybill generation. The wrapper logs unhandled failures with reference and traceback and reloads the document to request a red alert. Bulk delivery suppresses per-document messages and direct form pushes. The finalizer commits every attempt outside tests and iteration continues if reporting and commit succeed. Outside a pending response the document update notification still runs even in bulk. Failure to reload a document for reporting can interrupt iteration.

**Conditions**

- The worker enters bulk mode before iteration. Each attempt requires submit access. Only escaping exceptions reach reporting.
- Tests leave transactions to the test runner.

**Steps**

1. A fresh load retrieves the document, checks the requested permission and then runs load hooks.
2. Set bulk mode and independently load each name with submit permission, running strict waybill generation.
3. The wrapper logs unhandled failures with reference and traceback and reloads the document to request a red alert.
4. Bulk delivery suppresses per-document messages and direct form pushes.
5. The finalizer commits every attempt outside tests and iteration continues if reporting and commit succeed.
6. Outside a pending response the document update notification still runs even in bulk.
7. Failure to reload a document for reporting can interrupt iteration.

**Refused when**

- An unauthorized document fails its individual attempt with a permission error.

**Edge cases**

- The bulk flag is set and is not reset by this function.
- Because the generator is called in its strict mode, an already generated waybill, an inapplicable document and a validation failure all escape to the per-document failure report; an outage of the portal is handled inside the generator and does not escape.

**Evidence** [e_waybill.py L146–158](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L146-L158) `generate_e_waybills`; [__init__.py L166–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L166-L192) `<module>`; [__init__.py L206–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L206-L233) `<module>`; [e_waybill.py L174–178](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L174-L178) `_generate_e_waybill`; [__init__.py L79–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L79-L85) `<module>`; [e_waybill.py L282–302](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L282-L302) `_generate_e_waybill`

**Tests cited** `TestBulkGeneration.test_ewaybill_bulk_all_succeed`, `TestBulkGeneration.test_ewaybill_bulk_first_fails_second_succeeds`, `TestBulkGeneration.test_ewaybill_bulk_all_fail`, `TestBulkGeneration.test_ewaybill_bulk_gsp_error_continues`, `TestBulkGeneration.test_ewaybill_bulk_runtime_error_continues`

**Audit** round 1: inaccurate, then corrected

---

<a id="i-einv-ewb-260"></a>

### I-EINV-EWB-260 · Interactive waybill generation

`integration` · trigger `api:india_compliance.gst_india.utils.e_waybill.generate_e_waybill; client Generate dialog; Sales Invoice on_submit automation; queued retry when the portal is busy` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The endpoint loads the document with submit permission. When `values` are supplied, it parses them, writes the transport details to the document, commits (except in tests), reloads the before-save image and then generates in strict mode, so errors are raised to the caller. Without values it generates in non-strict mode, so most failures become warnings. The details are committed before any generation check, so they stay saved when generation fails. The endpoint returns nothing of the generator result. Sales Invoice submission queues this endpoint without values when `auto_generate_e_waybill` is on, the status is Pending, the invoice is neither a return nor a debit note, API access is enabled and automatic e-invoice generation did not take over.

**Conditions**

- The caller has submit permission on the document.
- Automatic submission path: `auto_generate_e_waybill` is on, `e_waybill_status` is Pending and the invoice is not a return or debit note.

**Steps**

1. A fresh load retrieves the document, checks the requested permission and then runs load hooks.
2. The endpoint loads with submit access.
3. Truthy supplied values trigger a parsed transaction update, a commit outside tests and prior-image reload before strict generation.
4. Without values it invokes non-strict generation.
5. Committed transport details survive a later failure.

**Settings**

- GST Settings `auto_generate_e_waybill` enables the submission automation.

**Refused when**

- Missing submit access prevents generation.

**Edge cases**

- Because the transport details are written and committed before the already-generated check, calling the endpoint with values for a document that already has a waybill overwrites its transport fields without informing the portal, then raises the duplicate error.
- Committed transport details survive a later failure.

**Evidence** [e_waybill.py L162–171](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L162-L171) `generate_e_waybill`; [__init__.py L189–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L189-L192) `<module>`; [e_waybill.py L174–178](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L174-L178) `_generate_e_waybill`; [__init__.py L79–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L79-L85) `<module>`; [sales_invoice.py L115–141](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L115-L141) `on_submit`; [e_waybill.py L174–184](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L174-L184) `_generate_e_waybill`; [e_waybill.py L1150–1171](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1150-L1171) `update_transaction`

**Tests cited** `TestEWaybillWorkflow.test_ui_manual_already_generated_raises`, `TestEWaybillWorkflow.test_auto_gen_already_generated_skips_silently`

---

<a id="i-einv-ewb-261"></a>

### I-EINV-EWB-261 · Select waybill channel

`integration` · trigger `called-by:_generate_e_waybill` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Only a Sales Invoice with IRN and exclusively Taxable or Zero-Rated rows uses the invoice API, excluding returns, debit notes and Overseas invoices with place 96-Other Countries. All other cases build a direct waybill payload. The builder receives the same route choice. Item retrieval defaults to an empty list, which passes the universal treatment test but cannot satisfy the subsequent goods requirement.

**Conditions**

- Only a Sales Invoice with IRN and exclusively Taxable or Zero-Rated rows uses the invoice API, excluding returns, debit notes and Overseas invoices with place 96-Other Countries.

**Steps**

1. Only a Sales Invoice with IRN and exclusively Taxable or Zero-Rated rows uses the invoice API, excluding returns, debit notes and Overseas invoices with place 96-Other Countries.
2. All other cases build a direct waybill payload.
3. The builder receives the same route choice.

**Refused when**

- An existing waybill stops generation first and identifies the document.
- A list without goods fails applicability.

**Edge cases**

- Only a Sales Invoice with IRN and exclusively Taxable or Zero-Rated rows uses the invoice API, excluding returns, debit notes and Overseas invoices with place 96-Other Countries.

**Evidence** [e_waybill.py L174–201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L174-L201) `_generate_e_waybill`; [__init__.py L91–91](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L91-L91) `<module>`; [__init__.py L604–609](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L604-L609) `<module>`; [__init__.py L1528–1534](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1528-L1534) `<module>`; [e_waybill.py L1424–1434](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1424-L1434) `EWaybillData.validate_applicability`

**Tests cited** `TestEWaybillWorkflow.test_ui_manual_already_generated_raises`, `TestEWaybillWorkflow.test_auto_gen_already_generated_skips_silently`, `TestEWaybill.test_credit_note_e_waybill`, `TestEWaybill.test_e_waybill_for_non_taxable_items`, `TestEWaybill.test_generate_e_waybill_with_irn_ignores_e_waybill_outage`

---

<a id="i-einv-ewb-262"></a>

### I-EINV-EWB-262 · Dispatch waybill request

`integration` · trigger `called-by:_generate_e_waybill` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

After building data, check the selected portal outage flag except in non-test sandbox. An outage enters waybill server handling, requesting a yellow notice and requesting a version for Failed where supported, or Auto-Retry with retry pending only for a Sales Invoice with retries enabled outside sandbox or in tests. A pending web response with a shared slow flag or a site call aged at least 5 but under 60 seconds instead defers a healthy-channel request. The probe removes stale entries and treats Redis errors in the in-flight check as no slow call. Alert AJAX users and enqueue the failure wrapper after commit on gst when configured or short otherwise. It calls public generation by type and name without input values, hence non-strictly. Otherwise create the chosen client and generate immediately.

**Conditions**

- The payload passed validation. Only the selected portal outage is checked.
- Deferral requires no outage and a pending response with either busy indicator.
- The queued call omits input values and runs after commit.
- There must be a request outside after-response processing for the busy check to defer work.

**Steps**

1. After building data, check the selected portal outage flag except in non-test sandbox.
2. An outage enters waybill server handling, requesting a yellow notice and requesting a version for Failed where supported, or Auto-Retry with retry pending only for a Sales Invoice with retries enabled outside sandbox or in tests.
3. A pending web response with a shared slow flag or a site call aged at least 5 but under 60 seconds instead defers a healthy-channel request.
4. The probe removes stale entries and treats Redis errors in the in-flight check as no slow call.
5. Alert AJAX users and enqueue the failure wrapper after commit on gst when configured or short otherwise.
6. It calls public generation by type and name without input values, hence non-strictly.
7. Otherwise create the chosen client and generate immediately.

**Settings**

- GST Settings sandbox mode suppresses the outage check outside tests. The retry switch `enable_retry_einv_ewb_generation` permits automatic retries.

**Refused when**

- A marked outage of the selected service raises the server-down signal.

**Porting notes**

- Version requests are subject to the framework guards in [I-EINV-EWB-444](/kb/rules/i-einv-ewb-4/#i-einv-ewb-444).

**Evidence** [e_waybill.py L203–217](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L203-L217) `_generate_e_waybill`; [__init__.py L109–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L109-L140) `<module>`; [e_waybill.py L193–201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L193-L201) `_generate_e_waybill`; [e_waybill.py L282–284](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L282-L284) `_generate_e_waybill`; [e_waybill.py L162–162](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L162-L162) `<module>`; [e_waybill.py L163–171](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L163-L171) `generate_e_waybill`; [__init__.py L1286–1299](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1286-L1299) `<module>`; [__init__.py L1314–1328](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1314-L1328) `<module>`; [__init__.py L1341–1344](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1341-L1344) `<module>`; [__init__.py L1379–1394](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1379-L1394) `<module>`; [__init__.py L166–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L166-L192) `<module>`; [__init__.py L206–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L206-L233) `<module>`; [__init__.py L1397–1428](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1397-L1428) `<module>`; [__init__.py L1302–1311](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1302-L1311) `<module>`; [__init__.py L1355–1357](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1355-L1357) `<module>`; [document.py L1932–1955](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1932-L1955) `<module>`

**Tests cited** `TestEWaybill.test_generate_e_waybill_with_irn_ignores_e_waybill_outage`

**Audit** round 1: incomplete, then corrected

---

<a id="i-einv-ewb-263"></a>

### I-EINV-EWB-263 · Synchronize rejected waybill party

`integration` · trigger `called-by:_generate_e_waybill` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Only 3028 or 3029 initiates a `GSTIN_FORMAT` search in the message. The client synchronizes the matched registration and retries unchanged data once only for `ACT`. The first matching substring has the structure given in [I-EINV-EWB-181](/kb/rules/i-einv-ewb-2/#i-einv-ewb-181). Missing message text can fail the search before the no-match diagnostic.

**Conditions**

- Only 3028 or 3029 initiates a `GSTIN_FORMAT` search in the message.
- The client synchronizes the matched registration and retries unchanged data once only for `ACT`.

**Refused when**

- An unrecognizable registration reports extraction failure with available text.
- Any status other than `ACT` reports the portal error.

**Edge cases**

- The client synchronizes the matched registration and retries unchanged data once only for `ACT`.

**Evidence** [e_waybill.py L219–237](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L219-L237) `_generate_e_waybill`; [__init__.py L1464–1464](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1464-L1464) `<module>`

**Tests cited** `TestEWaybill.test_generate_e_waybill_with_irn_with_cancelled_gstin_error_3029_enriched`, `TestEWaybill.test_generate_e_waybill_with_cancelled_gstin_error_3029_standard`

---

<a id="i-einv-ewb-264"></a>

### I-EINV-EWB-264 · IRN fallback

`integration` · trigger `called-by:_generate_e_waybill` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

On 4002 the service retrieves the existing waybill by invoice IRN. If the resulting or initial code is 2148 it switches off `with_irn`, rebuilds direct data and generates through the waybill client. Other codes leave the current result alone.

**Conditions**

- On 4002 the service retrieves the existing waybill by invoice IRN.
- If the resulting or initial code is 2148 it switches off `with_irn`, rebuilds direct data and generates through the waybill client.

**Steps**

1. On 4002 the service retrieves the existing waybill by invoice IRN.
2. If the resulting or initial code is 2148 it switches off `with_irn`, rebuilds direct data and generates through the waybill client.
3. Other codes leave the current result alone.

**Evidence** [e_waybill.py L239–245](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L239-L245) `_generate_e_waybill`

---

<a id="i-einv-ewb-265"></a>

### I-EINV-EWB-265 · Recover a duplicate waybill

`integration` · trigger `called-by:_generate_e_waybill` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Only 604 initiates recovery. The worker tries nonempty posting date, transaction date and today as dates in insertion order without repeats. It stops on the first linked match and sends a green alert. On total failure it defers a reference-specific error log to survive rollback. A successful link returns the notifier result immediately, subject to bulk suppression. Matching uses [I-EINV-EWB-287](/kb/rules/i-einv-ewb-3/#i-einv-ewb-287).

**Conditions**

- Only 604 initiates recovery.
- The worker tries nonempty posting date, transaction date and today as dates in insertion order without repeats.
- It stops on the first linked match and sends a green alert.
- On total failure it defers a reference-specific error log to survive rollback.

**Steps**

1. Only 604 initiates recovery.
2. The worker tries nonempty posting date, transaction date and today as dates in insertion order without repeats.
3. It stops on the first linked match and sends a green alert.
4. On total failure it defers a reference-specific error log to survive rollback.

**Refused when**

- No match raises the provider detail and suggests searching active waybills by date.

**Edge cases**

- The refusal raised after all dates fail is an ordinary validation error, so it goes through the failed-generation handling of [I-EINV-EWB-268](/kb/rules/i-einv-ewb-3/#i-einv-ewb-268): the transaction is rolled back, the status is set to Failed where the field exists, and a non-strict call shows a warning instead of raising.

**Evidence** [e_waybill.py L247–277](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L247-L277) `_generate_e_waybill`; [__init__.py L224–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L224-L233) `<module>`; [e_waybill.py L854–873](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L854-L873) `link_matching_e_waybill`; [e_waybill.py L304–320](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L304-L320) `_generate_e_waybill`

**Tests cited** `TestEWaybill604Recovery.test_linked_e_waybill_is_reported_as_success`, `TestEWaybill604Recovery.test_searches_the_doc_date_and_today`, `TestEWaybill604Recovery.test_no_match_is_logged_and_raised`, `TestEWaybill604Recovery.test_no_match_is_swallowed_on_the_auto_retry_path`

---

<a id="i-einv-ewb-266"></a>

### I-EINV-EWB-266 · Outage and missing identifier

`state` · trigger `called-by:_generate_e_waybill` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Generation needs `ewayBillNo` for direct or `EwbNo` for invoice-based responses. Provider server failures are handled without propagation. Only Sales Invoice with `enable_retry_einv_ewb_generation` outside sandbox or in tests sets the pending retry flag without changing modification time and chooses Auto-Retry. Other cases choose Failed. The handler writes supported status fields and requests versioning. Then a yellow notice explains the retry choice. A final exception-marked message is cleared first. The title distinguishes exact timeout and server exceptions. Automatic retry feedback specifies five minutes, subject to bulk suppression under [I-EINV-EWB-401](/kb/rules/i-einv-ewb-4/#i-einv-ewb-401).

**Conditions**

- Generation needs `ewayBillNo` for direct or `EwbNo` for invoice-based responses.
- Provider server failures are handled without propagation.
- Only Sales Invoice with `enable_retry_einv_ewb_generation` outside sandbox or in tests sets the pending retry flag without changing modification time and chooses Auto-Retry.
- A missing expected number raises generation failure.

**Steps**

1. Generation needs `ewayBillNo` for direct or `EwbNo` for invoice-based responses.
2. Provider server failures are handled without propagation.
3. Only Sales Invoice with `enable_retry_einv_ewb_generation` outside sandbox or in tests sets the pending retry flag without changing modification time and chooses Auto-Retry.
4. Other cases choose Failed.
5. The handler writes supported status fields and requests versioning. Then a yellow notice explains the retry choice.

**Settings**

- GST Settings — Only Sales Invoice with `enable_retry_einv_ewb_generation` outside sandbox or in tests sets the pending retry flag without changing modification time and chooses Auto-Retry.

**Refused when**

- A missing expected number raises generation failure.

**Edge cases**

- Only Sales Invoice with `enable_retry_einv_ewb_generation` outside sandbox or in tests sets the pending retry flag without changing modification time and chooses Auto-Retry.

**Porting notes**

- Version requests are subject to the framework guards in [I-EINV-EWB-444](/kb/rules/i-einv-ewb-4/#i-einv-ewb-444).

**Evidence** [e_waybill.py L279–284](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L279-L284) `_generate_e_waybill`; [__init__.py L1397–1428](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1397-L1428) `<module>`; [__init__.py L224–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L224-L233) `<module>`; [document.py L1932–1955](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1932-L1955) `<module>`

**Tests cited** `TestEWaybillWorkflow.test_ui_manual_gsp_server_error_never_raises`, `TestEWaybillWorkflow.test_auto_gen_gsp_error_sets_status`, `TestEWaybill.test_gst_error_retry_enabled`, `TestEWaybill.test_gst_error_retry_disabled`, `TestServerErrorFeedback.test_other_doctypes_are_told_too`

---

<a id="i-einv-ewb-267"></a>

### I-EINV-EWB-267 · Duplicate and eligibility failures

`state` · trigger `called-by:_generate_e_waybill` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Already-generated errors leave status unchanged. Inapplicability rolls back outside tests, sets Not Applicable where supported and requests a version. Non-strict handling clears the last message and issues a duplicate warning or an inapplicability notice. The helper checks field existence after rollback, stopping without a version or helper commit if absent. A status write requests update notification only during a pending web response. Individual messages are suppressed in bulk. For supported fields the helper requests versioning even in tests, then commits only outside tests. The version guards are in [I-EINV-EWB-444](/kb/rules/i-einv-ewb-4/#i-einv-ewb-444).

**Conditions**

- Inapplicability rolls back outside tests, sets Not Applicable where supported and requests a version.
- Strict mode rethrows the existing-waybill error.
- Strict mode propagates the applicability reason.
- Tests skip rollback and commit. A missing field prevents the status and version writes.

**Steps**

1. Already-generated errors leave status unchanged.
2. Inapplicability rolls back outside tests, sets Not Applicable where supported and requests a version.
3. Non-strict handling clears the last message and issues a duplicate warning or an inapplicability notice.

**Refused when**

- Strict mode rethrows the existing-waybill error.
- Strict mode propagates the applicability reason.

**Edge cases**

- Already-generated errors leave status unchanged.
- The waybill data builder is constructed inside the protected block and raises the same inapplicability signal when waybills are disabled in GST Settings or the document type is unsupported, so those cases also mark the document Not Applicable.

**Evidence** [e_waybill.py L286–302](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L286-L302) `_generate_e_waybill`; [__init__.py L1759–1775](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1759-L1775) `<module>`; [__init__.py L109–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L109-L111) `<module>`; [__init__.py L189–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L189-L192) `<module>`; [__init__.py L224–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L224-L233) `<module>`; [document.py L1932–1955](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1932-L1955) `<module>`; [e_waybill.py L201–201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L201-L201) `_generate_e_waybill`; [e_waybill.py L1390–1395](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1390-L1395) `EWaybillData.validate_settings`; [e_waybill.py L1472–1478](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1472-L1478) `EWaybillData.validate_doctype_for_e_waybill`

**Tests cited** `TestEWaybillWorkflow.test_ui_manual_already_generated_raises`, `TestEWaybillWorkflow.test_ui_manual_not_applicable_raises`, `TestEWaybillWorkflow.test_auto_gen_already_generated_skips_silently`, `TestEWaybillWorkflow.test_auto_gen_not_applicable_skips_silently`

---

<a id="i-einv-ewb-268"></a>

### I-EINV-EWB-268 · Failed waybill state

`state` · trigger `called-by:_generate_e_waybill` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Validation, mandatory and unexpected errors roll back outside tests, set Failed where supported and request a version. Only non-strict validation and mandatory errors clear the last message and send a yellow warning to correct and retry manually. The helper checks field existence after rollback, stopping without a version or helper commit if absent. A status write requests update notification only during a pending web response. Individual messages are suppressed in bulk. For supported fields the helper requests versioning even in tests, then commits only outside tests. The version guards are in [I-EINV-EWB-444](/kb/rules/i-einv-ewb-4/#i-einv-ewb-444).

**Conditions**

- Validation, mandatory and unexpected errors roll back outside tests, set Failed where supported and request a version.
- Only non-strict validation and mandatory errors clear the last message and send a yellow warning to correct and retry manually.
- Strict validation or missing data propagates the original error.
- Tests skip rollback and commit. A missing field prevents the status and version writes.

**Refused when**

- Strict validation or missing data propagates the original error.
- Unexpected failures always propagate from the generator.

**Evidence** [e_waybill.py L304–324](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L304-L324) `_generate_e_waybill`; [__init__.py L1759–1775](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1759-L1775) `<module>`; [__init__.py L109–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L109-L111) `<module>`; [__init__.py L189–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L189-L192) `<module>`; [__init__.py L224–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L224-L233) `<module>`; [document.py L1932–1955](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1932-L1955) `<module>`

**Tests cited** `TestEWaybillWorkflow.test_ui_manual_validation_error_raises`, `TestEWaybillWorkflow.test_ui_manual_mandatory_error_raises`, `TestEWaybillWorkflow.test_ui_manual_unhandled_exception_raises`, `TestEWaybillWorkflow.test_auto_gen_validation_error_sets_failed`, `TestEWaybillWorkflow.test_auto_gen_mandatory_error_sets_failed`, `TestEWaybillWorkflow.test_auto_gen_unhandled_exception_logs_and_sets_failed`

---

<a id="i-einv-ewb-269"></a>

### I-EINV-EWB-269 · Persist generated waybill

`state` · trigger `called-by:_generate_e_waybill, log_and_process_e_invoice_generation (IRN generated with a waybill), link_matching_e_waybill, mark_e_waybill_as_generated` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The service stores the direct `ewayBillNo` or invoice `EwbNo` as text, adds supplied `e_waybill_status` or Generated only for Sales Invoice, and replaces distance only on a truthy returned distance. It requests a version. After processing, `validUpto` or `EwbValidTill` yields a full success alert, otherwise success is for Part A. The ordinary success write and notification are outside generation exception handling. The helper defaults to direct mode. Bulk delivery follows [I-EINV-EWB-401](/kb/rules/i-einv-ewb-4/#i-einv-ewb-401).

**Conditions**

- The service stores the direct `ewayBillNo` or invoice `EwbNo` as text, adds supplied `e_waybill_status` or Generated only for Sales Invoice, and replaces distance only on a truthy returned distance.
- After processing, `validUpto` or `EwbValidTill` yields a full success alert, otherwise success is for Part A.

**Steps**

1. The service stores the direct `ewayBillNo` or invoice `EwbNo` as text, adds supplied `e_waybill_status` or Generated only for Sales Invoice, and replaces distance only on a truthy returned distance.
2. It requests a version.
3. After processing, `validUpto` or `EwbValidTill` yields a full success alert, otherwise success is for Part A.

**Refused when**

- Unexpected protected failures record Failed where supported and propagate before normal success.

**Edge cases**

- After processing, `validUpto` or `EwbValidTill` yields a full success alert, otherwise success is for Part A.

**Porting notes**

- Version requests are subject to the framework guards in [I-EINV-EWB-444](/kb/rules/i-einv-ewb-4/#i-einv-ewb-444).

**Evidence** [e_waybill.py L326–334](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L326-L334) `_generate_e_waybill`; [e_waybill.py L337–351](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L337-L351) `log_and_process_e_waybill_generation`; [e_waybill.py L322–326](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L322-L326) `_generate_e_waybill`; [__init__.py L224–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L224-L233) `<module>`; [document.py L1932–1955](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1932-L1955) `<module>`; [e_invoice.py L414–416](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L414-L416) `log_and_process_e_invoice_generation`; [e_waybill.py L872–872](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L872-L872) `link_matching_e_waybill`; [e_waybill.py L888–888](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L888-L888) `mark_e_waybill_as_generated`

**Tests cited** `TestEWaybill.test_generate_e_waybill`, `TestEWaybill.test_mark_e_waybill_as_generated`

---

<a id="i-einv-ewb-270"></a>

### I-EINV-EWB-270 · Waybill generation log

`state` · trigger `called-by:log_and_process_e_waybill_generation` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The log records number, creation, validity, reference, current `sandbox_mode` and cancellation zero. Invoice generation reads `EwbDt` and `EwbValidTill`, direct generation `ewayBillDate` and `validUpto`. Only direct non-manual dates parse day first. Only non-manual generation with `fetch_e_waybill_data` requests follow-up retrieval. Time parsing follows [I-EINV-EWB-271](/kb/rules/i-einv-ewb-3/#i-einv-ewb-271) in strict mode. This process reads the current settings even on manually linked waybills.

**Conditions**

- Only direct non-manual dates parse day first.
- Only non-manual generation with `fetch_e_waybill_data` requests follow-up retrieval.

**Steps**

1. The log records number, creation, validity, reference, current `sandbox_mode` and cancellation zero.
2. Invoice generation reads `EwbDt` and `EwbValidTill`, direct generation `ewayBillDate` and `validUpto`.
3. Only direct non-manual dates parse day first.
4. Only non-manual generation with `fetch_e_waybill_data` requests follow-up retrieval.

**Settings**

- GST Settings — The log records number, creation, validity, reference, current `sandbox_mode` and cancellation zero.
- GST Settings — Only non-manual generation with `fetch_e_waybill_data` requests follow-up retrieval.

**Refused when**

- Malformed nonempty times can fail logging after the transaction update.

**Edge cases**

- The log records number, creation, validity, reference, current `sandbox_mode` and cancellation zero.

**Evidence** [e_waybill.py L353–377](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L353-L377) `log_and_process_e_waybill_generation`; [__init__.py L920–940](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L920-L940) `<module>`; [__init__.py L6–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L6-L6) `<module>`; [e_waybill.py L337–351](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L337-L351) `log_and_process_e_waybill_generation`

**Tests cited** `TestEWaybill.test_generate_e_waybill`, `TestEWaybill.test_mark_e_waybill_as_generated`

**Audit** round 1: faithful, then none-needed

---

<a id="i-einv-ewb-271"></a>

### I-EINV-EWB-271 · Portal clock conversion

`defaulting` · trigger `called-by:log_and_process_e_waybill_generation, log_and_process_e_waybill_cancellation, update_vehicle_info, update_e_waybill_log_for_extention, _fetch_e_waybill_data, log_and_process_e_invoice_generation` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The portal time parser `parse_datetime` returns nothing for a missing value. Otherwise it parses the text with the requested day-first preference, treats the result as Indian time, converts it to the system time zone when that differs and returns it without time zone information. By default parsing errors are raised and the day is not assumed to come first. Day-first parsing is used for direct waybill generation that is not manual, portal cancellation dates that are not manual, the new validity after a vehicle update, the update time and validity after an extension, and the validity returned by a data fetch. IRN-based generation, manual entry and the e-invoice acknowledgement date use the default order.

**Conditions**

- Missing portal date input yields no value.
- It converts to system time if different and discards timezone metadata.
- Strict parsing propagates the original malformed time error.

**Steps**

1. Missing portal date input yields no value.
2. The parser takes the requested day-first choice and treats times as Indian local time.
3. It converts to system time if different and discards timezone metadata.
4. Non-strict parse errors return nothing.

**Refused when**

- Strict parsing propagates the original malformed time error.

**Edge cases**

- Missing portal date input yields no value.

**Evidence** [e_waybill.py L361–370](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L361-L370) `log_and_process_e_waybill_generation`; [e_invoice.py L402–409](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L402-L409) `log_and_process_e_invoice_generation`; [__init__.py L920–940](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L920-L940) `<module>`; [e_waybill.py L353–370](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L353-L370) `log_and_process_e_waybill_generation`; [__init__.py L6–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L6-L6) `<module>`; [e_waybill.py L422–429](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L422-L429) `log_and_process_e_waybill_cancellation`; [e_waybill.py L500–500](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L500-L500) `update_vehicle_info`; [e_waybill.py L1114–1127](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1114-L1127) `update_e_waybill_log_for_extention`; [e_waybill.py L818–818](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L818-L818) `_fetch_e_waybill_data`

**Tests cited** `TestEWaybill.test_generate_e_waybill`, `TestEWaybill.test_mark_e_waybill_as_generated`

---

<a id="i-einv-ewb-272"></a>

### I-EINV-EWB-272 · Waybill cancellation route

`integration` · trigger `api:india_compliance.gst_india.utils.e_waybill.cancel_e_waybill; called-by:_cancel_e_invoice, auto_cancel_e_waybill; client Cancel action` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The endpoint loads the document with cancel permission, parses the values and hands them to `_cancel_e_waybill`, which the e-invoice cancellation and the automatic cancellation also call. The waybill builder is constructed first, so disabled waybills or an unsupported type refuse the operation. The invoice API client is used only for a sandbox Sales Invoice that has an `irn` and is neither a return nor a debit note; every other case uses the waybill API client. Building the request requires a linked waybill and refuses when its recorded creation time plus one day is earlier than now. The reason is sent as its code and a blank remark is replaced by the reason text. After the portal call the local cancellation is recorded and a green success alert is shown.

**Conditions**

- The endpoint requires cancel access and parses cancellation values.
- Only sandbox Sales Invoice with IRN that is neither return nor debit note uses the invoice client.
- Missing cancel permission blocks the operation.

**Steps**

1. Construct the waybill builder and choose the client.
2. Require a linked waybill number and the one-day window.
3. Send the waybill number, reason code and remark.
4. Apply the cancellation locally ([I-EINV-EWB-273](/kb/rules/i-einv-ewb-3/#i-einv-ewb-273)) and notify.

**Refused when**

- Missing cancel permission blocks the endpoint.
- A document without a waybill is refused.
- A waybill created more than one day ago is refused.
- Disabled waybills or an unsupported document type are refused.

**Edge cases**

- The one-day test uses the creation time loaded with the document; when that information is absent the time defaults to now and the test passes locally.
- The portal reply for an already cancelled waybill (code 312) is treated as a successful cancellation.

**Evidence** [e_waybill.py L381–381](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L381-L381) `<module>`; [e_waybill.py L382–386](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L382-L386) `cancel_e_waybill`; [e_waybill.py L389–411](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L389-L411) `_cancel_e_waybill`; [__init__.py L79–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L79-L85) `<module>`; [e_waybill.py L1302–1310](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1302-L1310) `EWaybillData.get_data_for_cancellation`; [e_waybill.py L1535–1544](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1535-L1544) `EWaybillData.validate_if_ewaybill_can_be_cancelled`; [e_waybill.py L1480–1482](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1480-L1482) `EWaybillData.validate_if_e_waybill_is_set`; [e_waybill.py L1390–1395](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1390-L1395) `EWaybillData.validate_settings`; [e_waybill.py L1472–1478](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1472-L1478) `EWaybillData.validate_doctype_for_e_waybill`; [e_waybill.py L423–425](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L423-L425) `log_and_process_e_waybill_cancellation`; [e_waybill.py L2018–2018](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L2018-L2018) `auto_cancel_e_waybill`; [e_invoice.py L435–436](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L435-L436) `_cancel_e_invoice`

**Tests cited** `TestEWaybill.test_cancel_e_waybill`

---

<a id="i-einv-ewb-273"></a>

### I-EINV-EWB-273 · Cancelled waybill state

`state` · trigger `called-by:log_and_process_e_waybill_cancellation` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Use the old waybill number to mark the log cancelled. Map Duplicate, Order Cancelled, Data Entry Mistake and Others to string codes one through four respectively. Default remark to reason and use now for code 312, otherwise parse `cancelDate` day first except for Manually Cancelled. Merge log details into onload information and schedule cleanup after commit even with fetching off. Clear the number, set only Sales Invoice status to the supplied status or Cancelled and request versioning.

**Conditions**

- Default remark to reason and use now for code 312, otherwise parse `cancelDate` day first except for Manually Cancelled.
- Merge log details into onload information and schedule cleanup after commit even with fetching off.
- Clear the number, set only Sales Invoice status to the supplied status or Cancelled and request versioning.

**Steps**

1. The deferred worker forcibly deletes files attached to that document matching the numbered waybill filename stem and PDF suffix, ignoring permissions.
2. Refresh document information. Outside a pending web response publish a realtime PDF update with deletion true. With fetching off, stop there.

**Refused when**

- Malformed cancellation time propagates on the parsing branch.

**Porting notes**

- Version requests are subject to the framework guards in [I-EINV-EWB-444](/kb/rules/i-einv-ewb-4/#i-einv-ewb-444).

**Evidence** [e_waybill.py L414–439](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L414-L439) `log_and_process_e_waybill_cancellation`; [e_waybill.py L63–68](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L63-L68) `<module>`; [e_waybill.py L1027–1035](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1027-L1035) `log_and_process_e_waybill`; [e_waybill.py L1038–1053](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1038-L1053) `log_e_waybill`; [__init__.py L96–106](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L96-L106) `<module>`; [e_waybill.py L909–921](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L909-L921) `attach_e_waybill_pdf`; [e_waybill.py L924–937](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L924-L937) `delete_file`; [e_waybill.py L940–955](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L940-L955) `publish_pdf_update`; [e_waybill.py L958–959](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L958-L959) `get_pdf_filename`; [e_waybill.py L1056–1064](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1056-L1064) `_process_e_waybill`; [__init__.py L122–163](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L122-L163) `<module>`; [__init__.py L109–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L109-L111) `<module>`; [__init__.py L920–940](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L920-L940) `<module>`; [__init__.py L6–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L6-L6) `<module>`; [document.py L1932–1955](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1932-L1955) `<module>`

**Tests cited** `TestEWaybill.test_cancel_e_waybill`, `TestEWaybill.test_mark_e_waybill_as_cancelled`

**Audit** round 1: incomplete, then corrected

---

<a id="i-einv-ewb-274"></a>

### I-EINV-EWB-274 · Vehicle update order

`state` · trigger `api:india_compliance.gst_india.utils.e_waybill.update_vehicle_info` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

After submit-authorized load the service snapshots vehicle, receipt, mode and vehicle type with dash placeholders for place and state. It parses values and directly writes vehicle number without spaces defaulting empty, receipt number and date, mode and GST vehicle type. It requests versioning before building and sending the vehicle request.

**Conditions**

- The caller has submit permission on the document.

**Steps**

1. Load the document with submit permission.
2. Snapshot the old transport values.
3. Write the new values and save a version.
4. Build and send the vehicle request.

**Refused when**

- Missing submit permission blocks vehicle changes.

**Edge cases**

- A missing vehicle number is stored as empty text, while a key present with a null value would fail when spaces are removed.
- The local fields are written before the payload is built and sent.

**Porting notes**

- Version requests are subject to the framework guards in [I-EINV-EWB-444](/kb/rules/i-einv-ewb-4/#i-einv-ewb-444).

**Evidence** [e_waybill.py L443–472](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L443-L472) `update_vehicle_info`; [__init__.py L79–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L79-L85) `<module>`; [document.py L1932–1955](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1932-L1955) `<module>`

**Tests cited** `TestEWaybill.test_update_vehicle_info`

---

<a id="i-einv-ewb-275"></a>

### I-EINV-EWB-275 · Vehicle update audit

`state` · trigger `api:india_compliance.gst_india.utils.e_waybill.update_vehicle_info` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Compare the supplied values against stored vehicle, receipt number and date, mode and vehicle type plus dash placeholders for place and state. Limit comparison to those seven labels and normalize truthy receipt dates to year-month-day first. Only differences generate an HTML table with the current user, translated labels, null placeholders and escaped old and new values. Mark the numbered log stale and parse new validity day first. Forward the comment and `update_e_waybill_data` fetch choice, then request a green alert and return the notifier result.

**Conditions**

- The submit-authorized vehicle update reached the portal and returned. Only differing labelled fields generate comment rows.

**Steps**

1. Compare the supplied values against stored vehicle, receipt number and date, mode and vehicle type plus dash placeholders for place and state.
2. Limit comparison to those seven labels and normalize truthy receipt dates to year-month-day first.
3. Only differences generate an HTML table with the current user, translated labels, null placeholders and escaped old and new values.
4. Mark the numbered log stale and parse new validity day first.
5. Forward the comment and `update_e_waybill_data` fetch choice, then request a green alert and return the notifier result.

**Refused when**

- Invalid nonempty validity input raises a parsing error.

**Edge cases**

- The reason and remark of the vehicle change are not among the compared labels, so they do not appear in the comment.
- Place of change and state are compared against a dash, so they appear as changed whenever a value other than a dash is supplied.
- A portal reply without `validUpto` clears the validity stored on the log.

**Porting notes**

- Set iteration gives no fixed comment row order. Comparison uses the supplied vehicle string even though storage removes spaces.

**Evidence** [e_waybill.py L474–506](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L474-L506) `update_vehicle_info`; [e_waybill.py L448–472](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L448-L472) `update_vehicle_info`; [change_log_utils.py L176–261](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/utils/change_log_utils.py#L176-L261) `<module>`; [data.py L675–679](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L675-L679) `<module>`; [data.py L67–69](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L67-L69) `<module>`; [e_waybill.py L1027–1035](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1027-L1035) `log_and_process_e_waybill`; [e_waybill.py L1038–1053](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1038-L1053) `log_e_waybill`; [__init__.py L96–106](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L96-L106) `<module>`; [__init__.py L920–940](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L920-L940) `<module>`; [__init__.py L6–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L6-L6) `<module>`

**Tests cited** `TestEWaybill.test_update_vehicle_info`

**Audit** round 1: incomplete, then corrected

---

<a id="i-einv-ewb-276"></a>

### I-EINV-EWB-276 · Reassign carrier

`state` · trigger `api:india_compliance.gst_india.utils.e_waybill.update_transporter` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

With submit access the service retains the old transporter registration, parses input, builds the request and updates the portal before local changes. It obtains supplier name from the selected transporter or uses null and writes transporter, name and GST transporter ID, then requests versioning.

**Conditions**

- The caller has submit permission on the document.

**Steps**

1. Load the document and keep the old transporter registration.
2. Build the request and send it to the portal.
3. Write the transporter fields and save a version.

**Refused when**

- Missing submit permission blocks reassignment.

**Porting notes**

- Version requests are subject to the framework guards in [I-EINV-EWB-444](/kb/rules/i-einv-ewb-4/#i-einv-ewb-444).

**Evidence** [e_waybill.py L568–590](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L568-L590) `update_transporter`; [__init__.py L79–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L79-L85) `<module>`; [document.py L1932–1955](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1932-L1955) `<module>`

**Tests cited** `TestEWaybill.test_update_transporter`

---

<a id="i-einv-ewb-277"></a>

### I-EINV-EWB-277 · Carrier change history

`automation` · trigger `api:india_compliance.gst_india.utils.e_waybill.update_transporter` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The comment names the current user and escaped old and new transporter identifiers with empty placeholders. It marks the log stale, optionally fetches according to `update_e_waybill_data` and sends a green alert. Every completed action supplies this comment even when the two IDs agree. The helper uses a placeholder for any falsy ID and bolds the full name and both escaped values.

**Conditions**

- The comment names the current user and escaped old and new transporter identifiers with empty placeholders.

**Edge cases**

- The comment names the current user and escaped old and new transporter identifiers with empty placeholders.

**Evidence** [e_waybill.py L592–611](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L592-L611) `update_transporter`; [e_waybill.py L1027–1035](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1027-L1035) `log_and_process_e_waybill`; [e_waybill.py L1038–1053](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1038-L1053) `log_e_waybill`; [__init__.py L96–106](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L96-L106) `<module>`

**Tests cited** `TestEWaybill.test_update_transporter`

**Audit** round 1: faithful, then none-needed

---

<a id="i-einv-ewb-278"></a>

### I-EINV-EWB-278 · Execute extension

`state` · trigger `api:india_compliance.gst_india.utils.e_waybill.extend_validity` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The endpoint loads with submit access and parses values. Scheduled mode defaults off. Unless scheduled it first writes the space-stripped vehicle number defaulting empty, receipt number, mode and receipt date. After a successful extension request, convert remaining distance to integer, trying truncation through floating point and falling back to zero, store it as distance and request versioning. Log completion with fetching forced for scheduled execution or selected by `update_e_waybill_data`. It returns the document delivery helper result, which appends a permission-filtered document only once during a pending web response.

**Conditions**

- The caller has submit permission on the document.

**Steps**

1. A fresh load retrieves the document, checks the requested permission and then runs load hooks.
2. The endpoint loads with submit access and parses values.
3. Scheduled mode defaults off.
4. Unless scheduled it first writes the space-stripped vehicle number defaulting empty, receipt number, mode and receipt date.
5. After a successful extension request, convert remaining distance to integer, trying truncation through floating point and falling back to zero, store it as distance and request versioning.
6. Log completion with fetching forced for scheduled execution or selected by `update_e_waybill_data`.
7. It returns the document delivery helper result, which appends a permission-filtered document only once during a pending web response.

**Refused when**

- Missing submit permission prevents extension.

**Edge cases**

- A scheduled run does not rewrite the transport fields.

**Porting notes**

- Version requests are subject to the framework guards in [I-EINV-EWB-444](/kb/rules/i-einv-ewb-4/#i-einv-ewb-444).

**Evidence** [e_waybill.py L615–651](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L615-L651) `extend_validity`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [__init__.py L109–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L109-L111) `<module>`; [__init__.py L195–203](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L195-L203) `<module>`; [__init__.py L79–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L79-L85) `<module>`; [document.py L1932–1955](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1932-L1955) `<module>`

**Tests cited** `TestEWaybill.test_get_extend_validity_data`, `TestEWaybill.test_schedule_e_waybill_for_extension`

---

<a id="i-einv-ewb-279"></a>

### I-EINV-EWB-279 · Expired extension candidates

`automation` · trigger `scheduler:daily at 01:00` · applies to e-Waybill Log · India-specific · confidence high

At the scheduled run the query selects uncancelled logs with `extension_scheduled` set and `valid_upto` inclusively between one day before now and now. It retrieves both reference fields, number, extension data and log name. A user-supplied scheduled time is not a query filter. There is no ordering, row limit or check against the narrower execution window. The datetime string boundaries include microseconds.

**Conditions**

- At the scheduled run the query selects uncancelled logs with `extension_scheduled` set and `valid_upto` inclusively between one day before now and now.

**Steps**

1. At the scheduled run the query selects uncancelled logs with `extension_scheduled` set and `valid_upto` inclusively between one day before now and now.
2. It retrieves both reference fields, number, extension data and log name.
3. A user-supplied scheduled time is not a query filter.

**Evidence** [e_waybill.py L654–675](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L654-L675) `get_e_waybills_to_extend`; [hooks.py L519–519](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L519-L519) `<module>`; [data.py L67–69](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L67-L69) `<module>`; [data.py L668–672](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L668-L672) `<module>`

**Tests cited** `TestEWaybill.test_schedule_e_waybill_for_extension`

---

<a id="i-einv-ewb-280"></a>

### I-EINV-EWB-280 · Consume scheduled extensions

`automation` · trigger `scheduler:daily at 01:00` · applies to e-Waybill Log · India-specific · confidence medium

At one in the morning select all uncancelled logs with extension scheduled and validity expiring from one day ago through now inclusive, without sorting or limiting. Stop on an empty batch. For each candidate clear the scheduling flag by log name before the protected block. Decode its JSON and request scheduled extension by reference type and name. Log decode or execution failures with waybill number and traceback, then continue without restoring the flag, even beyond the eight-hour extension window. The query evaluates its two bounds separately, formatting local times to microsecond precision. It returns reference name and type, number, serialized extension data and log name.

**Conditions**

- The daily job selects only uncancelled scheduled logs whose expiry is inside the inclusive one-day lookback.
- Only JSON decoding and scheduled execution are inside the per-row handler.

**Steps**

1. At one in the morning select all uncancelled logs with extension scheduled and validity expiring from one day ago through now inclusive, without sorting or limiting.
2. Stop on an empty batch.
3. For each candidate clear the scheduling flag by log name before the protected block.
4. Decode its JSON and request scheduled extension by reference type and name.
5. Log decode or execution failures with waybill number and traceback, then continue without restoring the flag, even beyond the eight-hour extension window.
6. The query evaluates its two bounds separately, formatting local times to microsecond precision.
7. It returns reference name and type, number, serialized extension data and log name.

**Refused when**

- An extension outside the eight-hour window is refused and logged.
- Failure clearing the flag is outside the per-record exception handler and can stop the batch.
- The worker catches invalid stored JSON and execution failures and logs the affected number and traceback.

**Edge cases**

- Only waybills whose validity has already ended (within the past day) are selected, so an extension is executed after expiry at the next daily run, never before it.
- No commit or rollback is issued between records; writes made before a failure in one record are not undone by this loop.
- Scheduled execution does not rewrite the transport fields on the document and always requests a data refresh.

**Porting notes**

- Selection and clearing are separate and the clear precedes the exception handler.

**Open questions**

- How should an operator recover a missed or failed scheduled extension after the scheduling flag has been cleared?

**Evidence** [e_waybill.py L678–703](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L678-L703) `extend_scheduled_e_waybills`; [hooks.py L519–519](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L519-L519) `<module>`; [e_waybill.py L654–675](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L654-L675) `get_e_waybills_to_extend`; [e_waybill.py L615–615](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L615-L615) `<module>`; [e_waybill.py L616–639](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L616-L639) `extend_validity`; [e_waybill.py L1340–1342](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1340-L1342) `EWaybillData.get_extend_validity_data`; [e_waybill.py L1491–1506](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1491-L1506) `EWaybillData.validate_if_e_waybill_can_be_extend`; [data.py L67–69](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L67-L69) `<module>`; [data.py L668–672](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L668-L672) `<module>`; [e_waybill.py L627–648](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L627-L648) `extend_validity`

**Tests cited** `TestEWaybill.test_schedule_e_waybill_for_extension`

**Audit** round 1: incomplete, then corrected

---

<a id="i-einv-ewb-281"></a>

### I-EINV-EWB-281 · Schedule extension

`automation` · trigger `api:india_compliance.gst_india.utils.e_waybill.schedule_ewaybill_for_extension` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Empty parsed values return before loading. With submit access the service writes space-stripped vehicle, receipt number, mode and receipt date and requests versioning. It validates linked number, mode, transit type and distance in order, then records scheduling without fetching and displays the supplied `scheduled_time`. No extension window check runs at scheduling. Scheduling also skips the assigned-transporter check. Unlike immediate extension, space removal here has no default for a missing vehicle. The supplied time goes to feedback and the comment, without controlling worker selection.

**Conditions**

- Empty parsed values return before loading.
- With submit access the service writes space-stripped vehicle, receipt number, mode and receipt date and requests versioning.
- It validates linked number, mode, transit type and distance in order, then records scheduling without fetching and displays the supplied `scheduled_time`.
- A supported document and enabled waybills are required under [I-EINV-EWB-303](/kb/rules/i-einv-ewb-3/#i-einv-ewb-303). Scheduling checks transport, transit and distance under [I-EINV-EWB-451](/kb/rules/i-einv-ewb-4/#i-einv-ewb-451) through [I-EINV-EWB-455](/kb/rules/i-einv-ewb-4/#i-einv-ewb-455).

**Steps**

1. A fresh load retrieves the document, checks the requested permission and then runs load hooks.
2. Empty parsed values return before loading.
3. With submit access the service writes space-stripped vehicle, receipt number, mode and receipt date and requests versioning.
4. It validates linked number, mode, transit type and distance in order, then records scheduling without fetching and displays the supplied `scheduled_time`.
5. No extension window check runs at scheduling.

**Refused when**

- A user without submit permission cannot schedule.
- A missing vehicle value can fail space removal before validation.
- A missing waybill number prevents the operation.
- Missing mode prompts for transport details.
- Road requires a vehicle number.
- Ship requires a vehicle and receipt number.
- Rail or Air requires a receipt number.
- In Transit without a type prompts for a transit choice.
- A missing or numeric zero distance requires an entry.
- A distance above a truthy original distance reports the upper limit.
- Scheduling also refuses disabled waybills and unsupported types under [I-EINV-EWB-303](/kb/rules/i-einv-ewb-3/#i-einv-ewb-303).

**Edge cases**

- Empty parsed values return before loading.
- Scheduling again overwrites the stored extension data, reason and remark on the log.
- The stored data is the submitted values, including the unstripped vehicle number; execution reads the vehicle number and mode from the document as they are at that time.

**Porting notes**

- Version requests are subject to the framework guards in [I-EINV-EWB-444](/kb/rules/i-einv-ewb-4/#i-einv-ewb-444).

**Evidence** [e_waybill.py L715–755](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L715-L755) `schedule_ewaybill_for_extension`; [e_waybill.py L706–712](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L706-L712) `validate_data_before_schedule`; [e_waybill.py L654–675](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L654-L675) `get_e_waybills_to_extend`; [e_waybill.py L1100–1110](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1100-L1110) `update_e_waybill_log_for_extention`; [e_waybill.py L1491–1513](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1491-L1513) `EWaybillData.validate_if_e_waybill_can_be_extend`; [__init__.py L79–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L79-L85) `<module>`; [document.py L1932–1955](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1932-L1955) `<module>`; [e_waybill.py L1480–1482](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1480-L1482) `EWaybillData.validate_if_e_waybill_is_set`; [transaction_data.py L194–217](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L194-L217) `<module>`; [e_waybill.py L1515–1524](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1515-L1524) `EWaybillData.validate_remaining_distance`; [e_waybill.py L1526–1533](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1526-L1533) `EWaybillData.validate_transit_type`; [e_waybill.py L1100–1110](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1100-L1110) `update_e_waybill_log_for_extention`; [e_waybill.py L1348–1357](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1348-L1357) `EWaybillData.get_extend_validity_data`; [e_waybill.py L627–636](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L627-L636) `extend_validity`

**Tests cited** `TestEWaybill.test_schedule_e_waybill_for_extension`

---

<a id="i-einv-ewb-282"></a>

### I-EINV-EWB-282 · Retry waybill batch

`automation` · trigger `called-by:generate_pending_e_waybills` · applies to Sales Invoice · India-specific · confidence high

The retry helper reads only submitted Sales Invoice names with `e_waybill_status` Auto-Retry. It passes a nonempty list to bulk generation and does nothing for an empty result. The five-minute retry dispatcher calls this scan only after clearing the pending flag and both portal markers and processing invoices. It specifies no per-run cap. The scan bypasses list permissions and uses the default creation-descending order with no row limit. Each attempt still loads its document with submit permission.

**Conditions**

- The retry helper reads only submitted Sales Invoice names with `e_waybill_status` Auto-Retry.
- It passes a nonempty list to bulk generation and does nothing for an empty result.
- The retry job requires enabled retries, a pending marker and production mode or testing.

**Steps**

1. The retry helper reads only submitted Sales Invoice names with `e_waybill_status` Auto-Retry.
2. It passes a nonempty list to bulk generation and does nothing for an empty result.
3. The five-minute retry dispatcher calls this scan only after clearing the pending flag and both portal markers and processing invoices.
4. It specifies no per-run cap.
5. The scan bypasses list permissions and uses the default creation-descending order with no row limit.
6. Each attempt still loads its document with submit permission.

**Edge cases**

- It passes a nonempty list to bulk generation and does nothing for an empty result.
- Each retried document goes through bulk generation: a new outage sets it to Auto-Retry and raises the pending marker again, while a validation failure sets Failed and it is not selected again.

**Evidence** [e_waybill.py L758–771](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L758-L771) `generate_pending_e_waybills`; [e_invoice.py L767–783](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L767-L783) `retry_e_invoice_e_waybill_generation`; [hooks.py L504–508](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L504-L508) `<module>`; [__init__.py L1402–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1402-L1429) `<module>`; [qb_query.py L26–47](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L26-L47) `<module>`; [qb_query.py L156–181](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L156-L181) `<module>`; [qb_query.py L194–213](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L194-L213) `<module>`; [query.py L342–345](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L342-L345) `<module>`; [query.py L358–371](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L358-L371) `<module>`; [query.py L1336–1369](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1336-L1369) `<module>`; [sales_invoice.json L2420–2421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2420-L2421) `<module>`; [__init__.py L79–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L79-L85) `<module>`; [e_waybill.py L146–158](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L146-L158) `generate_e_waybills`; [utils.py L114–132](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/utils.py#L114-L132) `<module>`; [e_waybill.py L304–305](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L304-L305) `_generate_e_waybill`; [__init__.py L1397–1421](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1397-L1421) `handle_server_errors`

**Tests cited** `TestEWaybill.test_gst_error_retry_enabled`

---

<a id="i-einv-ewb-283"></a>

### I-EINV-EWB-283 · Fetch or attach

`permission` · trigger `api:india_compliance.gst_india.utils.e_waybill.fetch_e_waybill_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Attachment and force default off. Require write access for attachment or print access otherwise, a linked number and an existing log. Only stale or forced retrieval calls the direct API, stores the reply as JSON indented four spaces, marks it current and updates validity day first. Return without attaching unless requested. For attachment render the log without letterhead, forcibly delete this document’s matching numbered filename-prefix PDFs ignoring permissions, and save a private replacement. Refresh document information, publish an update with deletion false outside a pending web response and show green success.

**Conditions**

- Require write access for attachment or print access otherwise, a linked number and an existing log.
- Only stale or forced retrieval calls the direct API, stores the reply as JSON indented four spaces, marks it current and updates validity day first.
- Return without attaching unless requested.
- For attachment render the log without letterhead, forcibly delete this document’s matching numbered filename-prefix PDFs ignoring permissions, and save a private replacement.
- Refresh document information, publish an update with deletion false outside a pending web response and show green success.

**Steps**

1. A fresh load retrieves the document, checks the requested permission and then runs load hooks.
2. Attachment and force default off.
3. Require write access for attachment or print access otherwise, a linked number and an existing log.
4. Only stale or forced retrieval calls the direct API, stores the reply as JSON indented four spaces, marks it current and updates validity day first.
5. Return without attaching unless requested.
6. For attachment render the log without letterhead, forcibly delete this document’s matching numbered filename-prefix PDFs ignoring permissions, and save a private replacement.
7. Refresh document information, publish an update with deletion false outside a pending web response and show green success.

**Refused when**

- Insufficient document permission denies retrieval or attachment.
- Missing waybill number identifies the unlinked document.
- A missing log reports the missing waybill record.
- Invalid nonempty portal validity raises a date parsing error.

**Edge cases**

- Printing can itself refresh a log whose data is empty even when its current flag is set.

**Evidence** [e_waybill.py L780–809](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L780-L809) `fetch_e_waybill_data`; [e_waybill.py L812–820](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L812-L820) `_fetch_e_waybill_data`; [e_waybill.py L909–921](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L909-L921) `attach_e_waybill_pdf`; [e_waybill.py L924–937](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L924-L937) `delete_file`; [e_waybill.py L940–955](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L940-L955) `publish_pdf_update`; [e_waybill.py L958–959](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L958-L959) `get_pdf_filename`; [__init__.py L109–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L109-L111) `<module>`; [__init__.py L79–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L79-L85) `<module>`; [__init__.py L920–940](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L920-L940) `<module>`; [__init__.py L6–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L6-L6) `<module>`; [e_waybill_log.py L13–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.py#L13-L20) `eWaybillLog.before_print`

**Tests cited** `TestEWaybill.test_fetch_e_waybill_data`

**Audit** round 1: incomplete, then corrected

---

<a id="i-einv-ewb-284"></a>

### I-EINV-EWB-284 · Update cached portal data

`state` · trigger `called-by:_fetch_e_waybill_data (from fetch_e_waybill_data, _process_e_waybill, e-Waybill Log before_print and fetch_latest_data)` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The direct client fetches the log number. It writes JSON with indentation 4, sets `is_latest_data` to one and parses `validUpto` day first, including a missing validity value. Missing validity clears the stored value. Nonempty invalid timestamps propagate under strict parsing in [I-EINV-EWB-271](/kb/rules/i-einv-ewb-3/#i-einv-ewb-271).

**Conditions**

- It writes JSON with indentation 4, sets `is_latest_data` to one and parses `validUpto` day first, including a missing validity value.

**Refused when**

- Malformed nonempty validity fails before the log write.

**Edge cases**

- It writes JSON with indentation 4, sets `is_latest_data` to one and parses `validUpto` day first, including a missing validity value.

**Evidence** [e_waybill.py L812–820](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L812-L820) `_fetch_e_waybill_data`; [__init__.py L920–940](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L920-L940) `<module>`; [__init__.py L6–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L6-L6) `<module>`; [e_waybill_log.py L13–28](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.py#L13-L28) `eWaybillLog.before_print`; [e_waybill.py L1066–1066](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1066-L1066) `_process_e_waybill`

**Tests cited** `TestEWaybill.test_fetch_e_waybill_data`

---

<a id="i-einv-ewb-285"></a>

### I-EINV-EWB-285 · Find by date

`integration` · trigger `api:india_compliance.gst_india.utils.e_waybill.find_matching_e_waybill` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

After submit-authorized loading the service tries linking by the selected date. Failure produces a yellow advisory showing that date without an update. Success requests delivery of the updated transaction. Delivery appends the field-filtered document and collects information only for a pending response where it is not already included.

**Conditions**

- The caller has submit permission on the document.

**Steps**

1. Load the document with submit permission.
2. Try to link a portal e-waybill for the selected date.
3. Show the advisory on failure, otherwise deliver the updated document.

**Refused when**

- Missing submit permission denies lookup.

**Evidence** [e_waybill.py L824–839](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L824-L839) `find_matching_e_waybill`; [__init__.py L109–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L109-L111) `<module>`; [__init__.py L195–203](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L195-L203) `<module>`; [__init__.py L79–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L79-L85) `<module>`

**Tests cited** `TestEWaybillLookup.test_links_the_row_for_this_doc`, `TestEWaybillLookup.test_nothing_on_the_portal_that_day`

---

<a id="i-einv-ewb-286"></a>

### I-EINV-EWB-286 · Portal document identifier

`defaulting` · trigger `called-by:get_e_waybill_doc_no` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Only a non-return Purchase Invoice with a populated `bill_no` uses that field for portal numbering. All other documents use name. The builder uses the same selection for validation.

**Conditions**

- Only a non-return Purchase Invoice with a populated `bill_no` uses that field for portal numbering.
- The builder uses the same selection for validation.

**Steps**

1. Only a non-return Purchase Invoice with a populated `bill_no` uses that field for portal numbering.
2. All other documents use name.
3. The builder uses the same selection for validation.

**Evidence** [e_waybill.py L842–844](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L842-L844) `get_e_waybill_doc_no`; [e_waybill.py L847–851](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L847-L851) `get_e_waybill_doc_no_field`; [e_waybill.py L1469–1470](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1469-L1470) `EWaybillData.get_doc_no_field`

**Tests cited** `TestEWaybill.test_purchase_invoice_doc_no_is_the_bill_no`, `TestEWaybill.test_unregistered_purchase_without_bill_no_checks_the_name`, `TestEWaybillLookup.test_purchase_invoice_matches_on_bill_no`, `TestEWaybillLookup.test_purchase_return_matches_on_our_name`

---

<a id="i-einv-ewb-287"></a>

### I-EINV-EWB-287 · Match active document

`integration` · trigger `called-by:link_matching_e_waybill` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Query the direct API for the supplied day formatted as day/month/year. Compare `docNo` to the populated supplier bill number on a non-return Purchase Invoice or the document name in every other case. Select the first exact match with status ACT in response order. Return false on a miss, including the empty list for string error code 418. Copy `ewbNo` and `ewbDate` into `ewayBillNo` and `ewayBillDate`, persist as direct generation under [I-EINV-EWB-269](/kb/rules/i-einv-ewb-3/#i-einv-ewb-269) and [I-EINV-EWB-270](/kb/rules/i-einv-ewb-3/#i-einv-ewb-270) and return true.

**Conditions**

- Query the direct API for the supplied day formatted as day/month/year.
- Select the first exact match with status ACT in response order.
- Return false on a miss, including the empty list for string error code 418.

**Steps**

1. Query the direct API for the supplied day formatted as day/month/year.
2. Compare `docNo` to the populated supplier bill number on a non-return Purchase Invoice or the document name in every other case.
3. Select the first exact match with status ACT in response order.
4. Return false on a miss, including the empty list for string error code 418.
5. Copy `ewbNo` and `ewbDate` into `ewayBillNo` and `ewayBillDate`, persist as direct generation under [I-EINV-EWB-269](/kb/rules/i-einv-ewb-3/#i-einv-ewb-269) and [I-EINV-EWB-270](/kb/rules/i-einv-ewb-3/#i-einv-ewb-270) and return true.

**Edge cases**

- The whole matched portal row is passed on, so a `validUpto` present on the row is stored as the validity; the status defaults to Generated.
- No check is made here for an existing waybill, the document status or the document type; a match replaces whatever number the document held.

**Evidence** [e_waybill.py L854–873](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L854-L873) `link_matching_e_waybill`; [e_waybill.py L842–844](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L842-L844) `get_e_waybill_doc_no`; [e_waybill.py L847–851](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L847-L851) `get_e_waybill_doc_no_field`; [e_waybill.py L109–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L109-L111) `EWaybillAPI.get_e_waybills_by_date`; [e_waybill.py L337–377](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L337-L377) `log_and_process_e_waybill_generation`; [data.py L711–739](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L711-L739) `<module>`; [e_waybill.py L337–342](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L337-L342) `log_and_process_e_waybill_generation`; [e_waybill.py L367–370](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L367-L370) `log_and_process_e_waybill_generation`; [e_waybill.py L824–839](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L824-L839) `find_matching_e_waybill`

**Tests cited** `TestEWaybillLookup.test_links_the_row_for_this_doc`, `TestEWaybillLookup.test_ignores_a_cancelled_e_waybill`, `TestEWaybillLookup.test_ignores_another_docs_e_waybill`, `TestEWaybillLookup.test_nothing_on_the_portal_that_day`, `TestEWaybillLookup.test_purchase_invoice_matches_on_bill_no`, `TestEWaybillLookup.test_purchase_return_matches_on_our_name`

**Audit** round 1: incomplete, then corrected

---

<a id="i-einv-ewb-288"></a>

### I-EINV-EWB-288 · Manual waybill link

`state` · trigger `api:india_compliance.gst_india.utils.e_waybill.mark_e_waybill_as_generated` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Submit access is required. The service parses supplied values, validates the number and passes it with supplied creation date, validity and Manually Generated status to normal persistence, then requests document delivery. Delivery appends the field-filtered document and collects information only for a pending response where it is not already included.

**Conditions**

- The service parses supplied values, validates the number and passes it with supplied creation date, validity and Manually Generated status to normal persistence, then requests document delivery.
- Delivery appends the field-filtered document and collects information only for a pending response where it is not already included.

**Steps**

1. A fresh load retrieves the document, checks the requested permission and then runs load hooks.
2. Submit access is required.
3. The service parses supplied values, validates the number and passes it with supplied creation date, validity and Manually Generated status to normal persistence, then requests document delivery.
4. Delivery appends the field-filtered document and collects information only for a pending response where it is not already included.

**Refused when**

- Missing submit permission blocks linking.
- Lengths other than 12 or 14 prompt for those permitted sizes.
- A remaining non-digit produces a numeric-only error.

**Edge cases**

- Apart from permission and the number format, nothing is checked: an existing waybill number is overwritten, and there is no test of document status, document type, GST Settings or portal access.
- No portal call is made. The dates are read in the default order (not day-first), no data fetch or print is requested, and the log takes the current `sandbox_mode` value.

**Evidence** [e_waybill.py L876–890](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L876-L890) `mark_e_waybill_as_generated`; [__init__.py L109–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L109-L111) `<module>`; [__init__.py L195–203](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L195-L203) `<module>`; [e_waybill.py L1193–1202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1193-L1202) `get_validated_e_waybill_number`; [__init__.py L79–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L79-L85) `<module>`; [e_waybill.py L353–377](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L353-L377) `log_and_process_e_waybill_generation`

**Tests cited** `TestEWaybill.test_mark_e_waybill_as_generated`

---

<a id="i-einv-ewb-289"></a>

### I-EINV-EWB-289 · Manual waybill cancellation

`state` · trigger `api:india_compliance.gst_india.utils.e_waybill.mark_e_waybill_as_cancelled` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The endpoint loads with cancel permission and parses input. It uses `cancelled_on` as `cancelDate` and Manually Cancelled status in local cancellation processing and requests document delivery. No document-status check appears here. Delivery appends the field-filtered document and collects information only for a pending response where it is not already included. Cancellation cleanup and status changes follow [I-EINV-EWB-273](/kb/rules/i-einv-ewb-3/#i-einv-ewb-273).

**Conditions**

- The endpoint loads with cancel permission and parses input.
- Delivery appends the field-filtered document and collects information only for a pending response where it is not already included.

**Steps**

1. A fresh load retrieves the document, checks the requested permission and then runs load hooks.
2. The endpoint loads with cancel permission and parses input.
3. It uses `cancelled_on` as `cancelDate` and Manually Cancelled status in local cancellation processing and requests document delivery.
4. No document-status check appears here.
5. Delivery appends the field-filtered document and collects information only for a pending response where it is not already included.
6. Cancellation cleanup and status changes follow [I-EINV-EWB-273](/kb/rules/i-einv-ewb-3/#i-einv-ewb-273).

**Refused when**

- Missing cancel permission prevents this change.

**Edge cases**

- There is no portal call, no age limit and no check that the document currently has a waybill. The reason must be one of the four known reasons and a blank remark is replaced by it.
- The `cancelled_on` value is read in the default order, and Sales Invoice status becomes Manually Cancelled.

**Evidence** [e_waybill.py L893–906](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L893-L906) `mark_e_waybill_as_cancelled`; [__init__.py L109–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L109-L111) `<module>`; [__init__.py L195–203](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L195-L203) `<module>`; [e_waybill.py L414–439](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L414-L439) `log_and_process_e_waybill_cancellation`; [__init__.py L79–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L79-L85) `<module>`

**Tests cited** `TestEWaybill.test_mark_e_waybill_as_cancelled`

---

<a id="i-einv-ewb-290"></a>

### I-EINV-EWB-290 · Replace waybill print

`automation` · trigger `called-by:attach_e_waybill_pdf` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The service renders the log as a PDF without letterhead. It constructs the filename from e-Waybill, an underscore, number and PDF suffix. Before saving privately on the source it forcibly deletes without permission checks every file on that source whose name starts with the same stem and ends with the extension, then publishes the update. The filename comparison uses SQL pattern matching. Document information is refreshed but a realtime event is emitted only without a pending response.

**Conditions**

- The service renders the log as a PDF without letterhead.
- Before saving privately on the source it forcibly deletes without permission checks every file on that source whose name starts with the same stem and ends with the extension, then publishes the update.

**Steps**

1. The service renders the log as a PDF without letterhead.
2. It constructs the filename from e-Waybill, an underscore, number and PDF suffix.
3. Before saving privately on the source it forcibly deletes without permission checks every file on that source whose name starts with the same stem and ends with the extension, then publishes the update.

**Porting notes**

- Prefix matching also removes longer filenames sharing the stem.

**Evidence** [e_waybill.py L909–921](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L909-L921) `attach_e_waybill_pdf`; [e_waybill.py L924–937](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L924-L937) `delete_file`; [e_waybill.py L958–959](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L958-L959) `get_pdf_filename`; [e_waybill.py L940–955](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L940-L955) `publish_pdf_update`; [__init__.py L109–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L109-L111) `<module>`

---

<a id="i-einv-ewb-291"></a>

### I-EINV-EWB-291 · Publish print changes

`automation` · trigger `called-by:publish_pdf_update` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The helper refreshes document information first. With a pending response it relies on automatic synchronization. Otherwise it emits `e_waybill_pdf_update` for the document with current metadata and `pdf_deleted` defaulting false.

**Conditions**

- With a pending response it relies on automatic synchronization.
- Otherwise it emits `e_waybill_pdf_update` for the document with current metadata and `pdf_deleted` defaulting false.

**Steps**

1. The helper refreshes document information first.
2. With a pending response it relies on automatic synchronization.
3. Otherwise it emits `e_waybill_pdf_update` for the document with current metadata and `pdf_deleted` defaulting false.

**Edge cases**

- Otherwise it emits `e_waybill_pdf_update` for the document with current metadata and `pdf_deleted` defaulting false.

**Evidence** [e_waybill.py L940–955](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L940-L955) `publish_pdf_update`

---

<a id="i-einv-ewb-292"></a>

### I-EINV-EWB-292 · Batch print selection

`validation` · trigger `api:india_compliance.gst_india.utils.e_waybill.get_valid_and_invalid_e_waybill_log` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The endpoint requires waybill log print access and parses serialized lists. It preloads number and log maps and evaluates requested names in input order. Missing numbers and missing logs become separate invalid reasons with links. Fresh logs qualify immediately. Stale ones qualify only on successful fetch without attachment. It returns valid numbers and invalid entries together. The preload reads all requested names and waybill numbers and all referenced logs with freshness flags. Repeated names remain repeated. A missing document counts as missing number. Only stale retrieval requests source print permission and any fetch exception becomes an invalid linked entry.

**Conditions**

- The endpoint requires waybill log print access and parses serialized lists.
- Missing numbers and missing logs become separate invalid reasons with links.
- Stale ones qualify only on successful fetch without attachment.
- Missing log print permission denies the operation.
- When no valid number remains the endpoint reports that no printable log qualified.

**Steps**

1. The endpoint requires waybill log print access and parses serialized lists.
2. It preloads number and log maps and evaluates requested names in input order.
3. Missing numbers and missing logs become separate invalid reasons with links.
4. Fresh logs qualify immediately.
5. Stale ones qualify only on successful fetch without attachment.
6. It returns valid numbers and invalid entries together.
7. The preload reads all requested names and waybill numbers and all referenced logs with freshness flags.
8. Repeated names remain repeated.
9. A missing document counts as missing number.
10. Only stale retrieval requests source print permission and any fetch exception becomes an invalid linked entry.

**Refused when**

- Missing log print permission denies the operation.
- When no valid number remains the endpoint reports that no printable log qualified.

**Edge cases**

- Missing numbers and missing logs become separate invalid reasons with links.
- It returns valid numbers and invalid entries together.
- Print permission is checked once for the log type. Numbers are read with a query that does not apply document-level permissions, so for a log marked current the source document is never permission-checked here.
- The browser action lists the rejected documents only when there is more than one of them, so a single rejected document is left out of the download without a message.

**Evidence** [e_waybill.py L962–1019](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L962-L1019) `get_valid_and_invalid_e_waybill_log`; [e_waybill.py L780–780](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L780-L780) `<module>`; [e_waybill.py L781–784](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L781-L784) `fetch_e_waybill_data`; [sales_invoice_list.js L89–108](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/sales_invoice_list.js#L89-L108) `<module>`

---

<a id="i-einv-ewb-293"></a>

### I-EINV-EWB-293 · Waybill log upsert

`state` · trigger `called-by:log_and_process_e_waybill` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The logger removes explicit name or defaults to `e_waybill_number`. It loads the log or creates one after clearing a missing-record message, applies fields and saves ignoring permissions. It adds any comment and updates `e_waybill_info` load metadata. Only cancellation or requested fetching dispatches deferred processing. The metadata update merges into existing nonempty details. Fetch defaults off. The wrapper passes document, saved log and fetch choice under the after-commit routing in [I-EINV-EWB-208](/kb/rules/i-einv-ewb-2/#i-einv-ewb-208).

**Conditions**

- It loads the log or creates one after clearing a missing-record message, applies fields and saves ignoring permissions.
- Only cancellation or requested fetching dispatches deferred processing.

**Steps**

1. The logger removes explicit name or defaults to `e_waybill_number`.
2. It loads the log or creates one after clearing a missing-record message, applies fields and saves ignoring permissions.
3. It adds any comment and updates `e_waybill_info` load metadata.
4. Only cancellation or requested fetching dispatches deferred processing.

**Edge cases**

- It loads the log or creates one after clearing a missing-record message, applies fields and saves ignoring permissions.
- A log created for an operation that passes only `name` (cancellation, vehicle or transporter update, completed extension) has no `e_waybill_number`, and the log type derives its name from that field, so when no log exists for the number the save is refused even though the portal call has already succeeded.
- Deferred maintenance is triggered whenever the saved log is cancelled, not only by the cancelling operation.

**Evidence** [e_waybill.py L1027–1035](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1027-L1035) `log_and_process_e_waybill`; [e_waybill.py L1038–1053](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1038-L1053) `log_e_waybill`; [__init__.py L96–106](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L96-L106) `<module>`; [__init__.py L122–163](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L122-L163) `<module>`; [e_waybill_log.json L1–5](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.json#L1-L5) `<module>`; [naming.py L218–225](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L218-L225) `set_name_from_naming_options`

**Tests cited** `TestEWaybill.test_generate_e_waybill`, `TestEWaybill.test_update_vehicle_info`

---

<a id="i-einv-ewb-294"></a>

### I-EINV-EWB-294 · Deferred print maintenance

`automation` · trigger `called-by:_process_e_waybill` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

For cancellation the worker deletes the numbered print and reports deletion. Without fetch it stops. Otherwise it refreshes portal data and commits before checking `attach_e_waybill_print`. Only enabled attachment creates a replacement PDF. The fetch commit is skipped in tests. Cancellation does not prevent a separately requested fetch or replacement.

**Conditions**

- For cancellation the worker deletes the numbered print and reports deletion.
- Without fetch it stops.
- Otherwise it refreshes portal data and commits before checking `attach_e_waybill_print`.
- Only enabled attachment creates a replacement PDF.

**Steps**

1. For cancellation the worker deletes the numbered print and reports deletion.
2. Without fetch it stops.
3. Otherwise it refreshes portal data and commits before checking `attach_e_waybill_print`.
4. Only enabled attachment creates a replacement PDF.

**Settings**

- GST Settings — Otherwise it refreshes portal data and commits before checking `attach_e_waybill_print`.

**Edge cases**

- Otherwise it refreshes portal data and commits before checking `attach_e_waybill_print`.

**Evidence** [e_waybill.py L1056–1074](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1056-L1074) `_process_e_waybill`; [__init__.py L189–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L189-L192) `<module>`; [e_waybill.py L909–921](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L909-L921) `attach_e_waybill_pdf`; [e_waybill.py L924–937](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L924-L937) `delete_file`; [e_waybill.py L940–955](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L940-L955) `publish_pdf_update`; [e_waybill.py L958–959](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L958-L959) `get_pdf_filename`

**Tests cited** `TestEWaybill.test_fetch_e_waybill_data`, `TestEWaybill.test_cancel_e_waybill`

---

<a id="i-einv-ewb-295"></a>

### I-EINV-EWB-295 · Store extension plan

`state` · trigger `called-by:update_e_waybill_log_for_extention` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The extension logger starts with no result, not scheduled, no scheduled time and no data fetch. It does nothing without a document or with empty values; a result is needed only when not scheduling. When scheduling, it serializes the submitted values as JSON with indentation 4 and writes `extension_scheduled`, that data, the reason (the reason label itself) and the remark to the log found by the document waybill number (`e_waybill_number`). The comment states the scheduled time and the current user and lists the truthy details. It is passed to the common log processor with fetching off.

**Conditions**

- A document and non-empty values are supplied.
- Scheduling is requested.

**Steps**

1. Missing document or values skip logging.
2. Scheduling serializes values with indentation 4, stores waybill number, `extension_scheduled`, reason and remark and includes the supplied time in the comment.
3. The comment identifies the user and includes only truthy transit, vehicle, receipt, mode, distance, current place, postal code, consignment, reason and remark values.

**Edge cases**

- Missing document or values skip logging.
- Scheduling does not touch the validity, the freshness flag or the portal.

**Evidence** [e_waybill.py L1077–1111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1077-L1111) `update_e_waybill_log_for_extention`; [e_waybill.py L1133–1147](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1133-L1147) `update_e_waybill_log_for_extention`; [e_waybill.py L1077–1084](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1077-L1084) `update_e_waybill_log_for_extention`; [e_waybill.py L1142–1147](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1142-L1147) `update_e_waybill_log_for_extention`; [e_waybill.py L740–746](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L740-L746) `schedule_ewaybill_for_extension`; [e_waybill.py L1038–1042](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1038-L1042) `log_e_waybill`

**Tests cited** `TestEWaybill.test_schedule_e_waybill_for_extension`

---

<a id="i-einv-ewb-296"></a>

### I-EINV-EWB-296 · Record completed extension

`state` · trigger `called-by:update_e_waybill_log_for_extention` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence medium

Completion of an extension requires a document, non-empty values and a truthy portal result. The log is addressed by name equal to the current document waybill. It receives the new validity and the portal update time (both parsed day-first), and its freshness flag and scheduling flag are cleared. The comment names the user and lists the truthy details, replacing the submitted receipt number and date with those stored on the document and adding the submitted vehicle type and the new validity. Fetching is forced for a scheduled execution and otherwise follows `update_e_waybill_data`; a cancelled log independently triggers deferred maintenance.

**Conditions**

- A document, non-empty values and a truthy result exist, and scheduling is not requested.

**Steps**

1. Completion requires a document, nonempty values and a truthy result.
2. Use the current waybill as log name and submit day-first parsed `updated_on` and `valid_upto`, clearing freshness and scheduling.
3. The comment names the user and includes only truthy details, replacing supplied receipt number and date with stored values and adding supplied vehicle type and parsed validity.
4. Forward the comment and fetch choice, default false.
5. The base log definition does not declare the update timestamp.

**Refused when**

- Malformed nonempty validity or update time propagates before completion logging.

**Edge cases**

- An immediate extension records the reason and remark only in the comment; the log fields for extension reason, remark and data are not written on completion.
- A reply without `validUpto` clears the stored validity.
- Malformed non-empty times propagate before anything is logged.

**Porting notes**

- The log schema does not declare updated_on.

**Open questions**

- Does the deployed document schema persist the additional update timestamp that is absent from the log definition?

**Evidence** [e_waybill.py L1077–1098](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1077-L1098) `update_e_waybill_log_for_extention`; [e_waybill.py L1112–1147](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1112-L1147) `update_e_waybill_log_for_extention`; [e_waybill_log.json L9–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.json#L9-L32) `<module>`; [e_waybill.py L1038–1053](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1038-L1053) `log_e_waybill`; [__init__.py L920–940](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L920-L940) `<module>`; [__init__.py L6–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L6-L6) `<module>`; [e_waybill.py L1027–1035](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1027-L1035) `log_and_process_e_waybill`; [e_waybill.py L1077–1084](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1077-L1084) `update_e_waybill_log_for_extention`; [e_waybill.py L644–649](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L644-L649) `extend_validity`

**Audit** round 1: incomplete, then corrected

---

<a id="i-einv-ewb-297"></a>

### I-EINV-EWB-297 · Apply generation inputs

`state` · trigger `called-by:generate_e_waybill and generate_e_waybill_json when values are supplied` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The service derives carrier name from Supplier or null and writes transporter, name, registration, vehicle, integer distance, receipt number and date, mode and type. Sales Invoice and Delivery Note also write `port_address`. After requesting versioning, Delivery Note, Stock Entry, Subcontracting Receipt and Asset Movement receive the mapped transient sub-supply code. All except Subcontracting Receipt also receive the transient description. Distance conversion tries integer conversion, then truncation via floating point and finally zero. The vehicle is stored as supplied. A missing or unknown subtype can fail the direct lookup after the write and version request.

**Conditions**

- After requesting versioning, Delivery Note, Stock Entry, Subcontracting Receipt and Asset Movement receive the mapped transient sub-supply code.
- All except Subcontracting Receipt also receive the transient description.

**Steps**

1. The service derives carrier name from Supplier or null and writes transporter, name, registration, vehicle, integer distance, receipt number and date, mode and type.
2. Sales Invoice and Delivery Note also write `port_address`.
3. After requesting versioning, Delivery Note, Stock Entry, Subcontracting Receipt and Asset Movement receive the mapped transient sub-supply code.
4. All except Subcontracting Receipt also receive the transient description.

**Edge cases**

- Every listed field is written even when the caller omits it: missing text values are stored as empty and a missing distance becomes 0.
- Neither the document status nor an existing waybill is checked here, and the direct write bypasses the after-submit transport guard.

**Porting notes**

- Version requests are subject to the framework guards in [I-EINV-EWB-444](/kb/rules/i-einv-ewb-4/#i-einv-ewb-444).

**Evidence** [e_waybill.py L1150–1176](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1150-L1176) `update_transaction`; [e_waybill.py L98–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L98-L111) `<module>`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [document.py L1932–1955](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1932-L1955) `<module>`

**Tests cited** `TestEWaybill.test_e_waybill_for_asset_movement`, `TestSubcontractingInwardEWaybill.test_e_waybill_data_for_subcontracting_delivery`

---

<a id="i-einv-ewb-298"></a>

### I-EINV-EWB-298 · Load waybill metadata

`integration` · trigger `called-by:get_e_waybill_info` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The lookup returns creation and expiry, sandbox marker and extension scheduling flag from the log keyed by the document's waybill number. The single-record query returns a mapping or no result for an absent log. The invoice load conditions are in [I-EINV-EWB-212](/kb/rules/i-einv-ewb-2/#i-einv-ewb-212).

**Edge cases**

- The lookup returns creation and expiry, sandbox marker and extension scheduling flag from the log keyed by the document's waybill number.

**Evidence** [e_waybill.py L1179–1190](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1179-L1190) `get_e_waybill_info`; [database.py L590–619](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L590-L619) `<module>`

---

<a id="i-einv-ewb-299"></a>

### I-EINV-EWB-299 · Manual number validation

`validation` · trigger `called-by:get_validated_e_waybill_number` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The validator removes ordinary spaces before testing length and then digit content. It returns the cleaned string, retaining leading zeros. The digit test accepts Unicode digits. Other whitespace remains and cannot pass the digit check.

**Conditions**

- The validator removes ordinary spaces before testing length and then digit content.

**Refused when**

- Lengths other than 12 or 14 prompt for those permitted sizes.
- A remaining non-digit produces a numeric-only error.

**Edge cases**

- It returns the cleaned string, retaining leading zeros.

**Evidence** [e_waybill.py L1193–1202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1193-L1202) `get_validated_e_waybill_number`

**Tests cited** `TestEWaybill.test_mark_e_waybill_as_generated`

---

<a id="i-einv-ewb-300"></a>

### I-EINV-EWB-300 · Address field selection

`defaulting` · trigger `called-by:get_billing_shipping_address_map, EInvoiceData.set_party_address_details` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Sales Invoice and Delivery Note map billing from `company_address` to `customer_address` and shipping from `dispatch_address_name` to `shipping_address_name`. Purchase Invoice, Purchase Receipt and Subcontracting Receipt use `supplier_address`, `billing_address`, `dispatch_address` and `shipping_address` respectively. Stock Entry and Asset Movement use `bill_from_address`, `bill_to_address`, `ship_from_address` and `ship_to_address`. Unknown types yield an empty map.

**Steps**

1. Sales Invoice and Delivery Note map billing from `company_address` to `customer_address` and shipping from `dispatch_address_name` to `shipping_address_name`.
2. Purchase Invoice, Purchase Receipt and Subcontracting Receipt use `supplier_address`, `billing_address`, `dispatch_address` and `shipping_address` respectively.
3. Stock Entry and Asset Movement use `bill_from_address`, `bill_to_address`, `ship_from_address` and `ship_to_address`.
4. Unknown types yield an empty map.

**Edge cases**

- Unknown types yield an empty map.

**Evidence** [e_waybill.py L1205–1216](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1205-L1216) `get_address_map`; [e_waybill.py L20–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L20-L49) `<module>`; [e_invoice.py L999–1001](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L999-L1001) `EInvoiceData.set_party_address_details`

**Tests cited** `TestEWaybill.test_get_source_destination_address_for_stock_entry`

---

<a id="i-einv-ewb-301"></a>

### I-EINV-EWB-301 · Route address lookup

`permission` · trigger `api:india_compliance.gst_india.utils.e_waybill.get_source_destination_address` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The service loads with read access and load hooks. For `source_address` it prefers `ship_from` over `bill_from` and for `destination_address` it prefers `ship_to` over `bill_to`. It returns the chosen Address document. Mapping applies a foreign port substitution before swapping both pairs on returns under [I-EINV-EWB-302](/kb/rules/i-einv-ewb-3/#i-einv-ewb-302).

**Conditions**

- The service loads with read access and load hooks.
- For `source_address` it prefers `ship_from` over `bill_from` and for `destination_address` it prefers `ship_to` over `bill_to`.
- Missing source-document read access denies lookup.

**Steps**

1. A fresh load retrieves the document, checks the requested permission and then runs load hooks.
2. The service loads with read access and load hooks.
3. For `source_address` it prefers `ship_from` over `bill_from` and for `destination_address` it prefers `ship_to` over `bill_to`.
4. It returns the chosen Address document.
5. Mapping applies a foreign port substitution before swapping both pairs on returns under [I-EINV-EWB-302](/kb/rules/i-einv-ewb-3/#i-einv-ewb-302).

**Refused when**

- Missing source-document read access denies lookup.
- An unknown address selector is rejected as invalid.

**Edge cases**

- It returns the chosen Address document.
- Only the source document is permission-checked; the returned Address record is loaded without a separate permission check.
- When neither address of the selected pair is set, loading the Address fails.

**Evidence** [e_waybill.py L1219–1234](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1219-L1234) `get_source_destination_address`; [__init__.py L79–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L79-L85) `<module>`; [e_waybill.py L1237–1251](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1237-L1251) `get_billing_shipping_address_map`; [__init__.py L604–609](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L604-L609) `<module>`

**Tests cited** `TestEWaybill.test_get_source_destination_address_for_stock_entry`

---

<a id="i-einv-ewb-302"></a>

### I-EINV-EWB-302 · Reverse movement addresses

`defaulting` · trigger `called-by:get_billing_shipping_address_map` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Overseas transactions with 96-Other Countries replace `ship_to` with `port_address` if populated. After that substitution returns swap the billing pair and the shipping pair independently. Other transactions keep the selected direction.

**Conditions**

- Overseas transactions with 96-Other Countries replace `ship_to` with `port_address` if populated.
- After that substitution returns swap the billing pair and the shipping pair independently.

**Steps**

1. Overseas transactions with 96-Other Countries replace `ship_to` with `port_address` if populated.
2. After that substitution returns swap the billing pair and the shipping pair independently.
3. Other transactions keep the selected direction.

**Edge cases**

- After that substitution returns swap the billing pair and the shipping pair independently.
- The swap depends only on `is_return`, so a document without that field keeps its direction.

**Evidence** [e_waybill.py L1237–1251](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1237-L1251) `get_billing_shipping_address_map`; [__init__.py L604–609](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L604-L609) `<module>`

**Tests cited** `TestEWaybill.test_e_waybill_overseas_customer_with_domestic_shipping`, `TestEWaybill.test_e_waybill_for_inter_state_sales_return`

---

<a id="i-einv-ewb-303"></a>

### I-EINV-EWB-303 · Waybill builder entry

`validation` · trigger `called-by:EWaybillData.__init__, EWaybillData.get_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The builder defaults `for_json` off and excludes reverse-charge tax. It checks `enable_e_waybill` then permits Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement and Subcontracting Receipt. After validation the IRN route branches early. Direct output builds totals, items, transport and addresses then checks same-postal-code distance.

**Conditions**

- After validation the IRN route branches early.

**Settings**

- GST Settings — It checks `enable_e_waybill` then permits Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement and Subcontracting Receipt.

**Refused when**

- Disabled waybills prompt activation.
- An unsupported document type is named and rejected.

**Evidence** [e_waybill.py L1259–1259](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1259-L1259) `<module>`; [e_waybill.py L1260–1267](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1260-L1267) `EWaybillData.__init__`; [e_waybill.py L1269–1281](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1269-L1281) `EWaybillData.get_data`; [e_waybill.py L1390–1395](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1390-L1395) `EWaybillData.validate_settings`; [e_waybill.py L1472–1478](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1472-L1478) `EWaybillData.validate_doctype_for_e_waybill`; [e_waybill.py L41–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L41-L59) `<module>`

**Tests cited** `TestEWaybill.test_validate_doctype_for_e_waybill`

---

<a id="i-einv-ewb-304"></a>

### I-EINV-EWB-304 · IRN transport payload

`integration` · trigger `called-by:EWaybillData.get_data_with_irn` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The IRN route prepares transport and addresses and checks same-postal-code distance. It sanitizes a payload containing only IRN, distance, mode converted to text, transporter ID and name, transport date and number and vehicle number and type. Ordinary string conversion here turns an unmapped null mode into the text None, which survives cleanup. A blank text mode is removed.

**Conditions**

- It sanitizes a payload containing only IRN, distance, mode converted to text, transporter ID and name, transport date and number and vehicle number and type.

**Steps**

1. The IRN route prepares transport and addresses and checks same-postal-code distance.
2. It sanitizes a payload containing only IRN, distance, mode converted to text, transporter ID and name, transport date and number and vehicle number and type.
3. Ordinary string conversion here turns an unmapped null mode into the text None, which survives cleanup.
4. A blank text mode is removed.

**Edge cases**

- This route builds no item list, so the item limit and line tax rate checks of the direct route do not run.
- A distance of zero is kept in the payload.

**Evidence** [e_waybill.py L1283–1300](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1283-L1300) `EWaybillData.get_data_with_irn`; [transaction_data.py L503–520](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L503-L520) `<module>`; [transaction_data.py L219–255](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L219-L255) `<module>`; [e_waybill.py L1269–1281](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1269-L1281) `EWaybillData.get_data`

**Tests cited** `TestEWaybill.test_generate_e_waybill_with_irn_ignores_e_waybill_outage`

---

<a id="i-einv-ewb-305"></a>

### I-EINV-EWB-305 · Cancellation data

`integration` · trigger `called-by:EWaybillData.get_data_for_cancellation` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The builder checks linkage and cancellation time before returning number, reason code and remark defaulting to reason. Duplicate, order cancellation, data entry mistake and other reasons map to string codes one through four respectively. Creation time comes from loaded metadata, defaulting to now if null. Exactly one day still passes.

**Conditions**

- The builder checks linkage and cancellation time before returning number, reason code and remark defaulting to reason.
- Creation time comes from loaded metadata, defaulting to now if null.

**Refused when**

- A missing waybill number prevents the operation.
- A deadline strictly before now prevents cancellation and reports the 24-hour limit.

**Edge cases**

- The remark is sent as entered, without character filtering or length limits.
- A reason outside the four listed values fails the direct code lookup.

**Evidence** [e_waybill.py L1302–1310](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1302-L1310) `EWaybillData.get_data_for_cancellation`; [e_waybill.py L63–68](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L63-L68) `<module>`; [e_waybill.py L1480–1482](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1480-L1482) `EWaybillData.validate_if_e_waybill_is_set`; [e_waybill.py L1535–1544](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1535-L1544) `EWaybillData.validate_if_ewaybill_can_be_cancelled`; [data.py L151–166](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L151-L166) `<module>`

**Tests cited** `TestEWaybill.test_get_e_waybill_cancel_data`

---

<a id="i-einv-ewb-306"></a>

### I-EINV-EWB-306 · Vehicle request

`integration` · trigger `called-by:EWaybillData.get_update_vehicle_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Require a linked waybill and reject a known expiry strictly before now. Require transport mode, vehicle for Road, both vehicle and receipt for Ship, and receipt for Rail or Air. Prepare transport under [I-EINV-EWB-234](/kb/rules/i-einv-ewb-2/#i-einv-ewb-234) and send waybill number, vehicle, integer state and reason, receipt number and date, mode and vehicle type. Use integer codes one for breakdown, two for transshipment, three for others and four for first entry. Apply filter three to the change place and remark, requiring three characters before and after filtering or returning null. Truncate place at 50 and remark at 100. Missing expiry and exact equality with the current time both pass the ordinary validity check. An unrecognized state or reason cannot be mapped.

**Conditions**

- Vehicle update has written the transport data and requires a linked number. Missing expiry or equality with now passes.
- Transport mode is mandatory even with a carrier. Road and Ship require a vehicle, while Ship, Air and Rail require a receipt.

**Steps**

1. Require a linked waybill and reject a known expiry strictly before now.
2. Require transport mode, vehicle for Road, both vehicle and receipt for Ship, and receipt for Rail or Air.
3. Prepare transport under [I-EINV-EWB-234](/kb/rules/i-einv-ewb-2/#i-einv-ewb-234) and send waybill number, vehicle, integer state and reason, receipt number and date, mode and vehicle type.
4. Use integer codes one for breakdown, two for transshipment, three for others and four for first entry.
5. Apply filter three to the change place and remark, requiring three characters before and after filtering or returning null.
6. Truncate place at 50 and remark at 100.

**Refused when**

- A missing waybill number prevents the operation.
- A known expiry strictly before now prevents modification.
- Missing mode prompts for transport details.
- Road requires a vehicle number.
- Ship requires a vehicle and receipt number.
- Rail or Air requires a receipt number.
- An unknown change state or reason fails direct code lookup.

**Evidence** [e_waybill.py L1312–1329](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1312-L1329) `EWaybillData.get_update_vehicle_data`; [e_waybill.py L70–75](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L70-L75) `<module>`; [e_waybill.py L460–472](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L460-L472) `update_vehicle_info`; [e_waybill.py L1480–1482](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1480-L1482) `EWaybillData.validate_if_e_waybill_is_set`; [e_waybill.py L1484–1489](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1484-L1489) `EWaybillData.check_e_waybill_validity`; [transaction_data.py L194–217](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L194-L217) `<module>`; [transaction_data.py L219–255](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L219-L255) `<module>`; [__init__.py L101–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L101-L140) `<module>`; [transaction_data.py L29–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L29-L33) `<module>`; [transaction_data.py L529–539](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L529-L539) `<module>`; [transaction_data.py L581–604](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L581-L604) `<module>`

**Tests cited** `TestEWaybill.test_get_update_vehicle_data`

**Audit** round 1: incomplete, then corrected

---

<a id="i-einv-ewb-307"></a>

### I-EINV-EWB-307 · Transporter request

`integration` · trigger `called-by:EWaybillData.get_update_transporter_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Carrier reassignment requires a linked waybill. A missing expiry or one equal to now passes, but a known earlier expiry blocks the change. Send only the waybill number and supplied `gst_transporter_id` as `transporterId`.

**Conditions**

- Carrier reassignment requires a linked waybill.
- Send only the waybill number and supplied `gst_transporter_id` as `transporterId`.

**Refused when**

- A missing waybill number prevents the operation.
- A known expiry strictly before now prevents modification.

**Edge cases**

- The new registration is not checked for format here and may be sent empty.
- Transport mode and vehicle details are neither required nor sent.

**Evidence** [e_waybill.py L1331–1338](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1331-L1338) `EWaybillData.get_update_transporter_data`; [e_waybill.py L1480–1482](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1480-L1482) `EWaybillData.validate_if_e_waybill_is_set`; [e_waybill.py L1484–1489](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1484-L1489) `EWaybillData.check_e_waybill_validity`

**Tests cited** `TestEWaybill.test_get_update_transporter_data`

---

<a id="i-einv-ewb-308"></a>

### I-EINV-EWB-308 · Extension request

`integration` · trigger `called-by:EWaybillData.get_extend_validity_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Extension requires a linked number, an instant within eight hours either side of expiry inclusive, no assigned transporter other than the company registration and complete transport details. Clear transit type on In Movement and require it on In Transit. Reject falsy remaining distance and, with a truthy original distance, any larger input before conversion. Prepare transport and send integer bill and PIN, converted remaining distance, mapped state text, vehicle, receipt number and date, mode, status, transit code, reason, current place and remark. Return the mapping directly, retaining empty fields. In Transit sends three address lines and overrides the mode. See [I-EINV-EWB-449](/kb/rules/i-einv-ewb-4/#i-einv-ewb-449) through [I-EINV-EWB-461](/kb/rules/i-einv-ewb-4/#i-einv-ewb-461) for the exact conversions and empty-value cases.

**Conditions**

- The document passes feature and type validation under [I-EINV-EWB-303](/kb/rules/i-einv-ewb-3/#i-einv-ewb-303) and has a linked bill.
- The eight-hour window and transporter checks apply at execution. Mode is required even with a transporter.
- In Transit requires a choice. In Movement erases it. A truthy original distance imposes an inclusive maximum.

**Steps**

1. Use now for a null expiry. Road requires a vehicle, Ship both vehicle and receipt, Rail or Air a receipt.
2. Encode movement as M with empty transit type and transit as T with R for Road, W for Warehouse or O for Others. For status T the client adds three address lines and replaces the mode with In Transit.
3. Map natural calamity, law and order, transshipment, accident and others to 1, 2, 4, 5 and 99 respectively. Convert distance directly to integer or truncate via floating point, defaulting to zero on conversion failure.
4. Apply filter three under [I-EINV-EWB-231](/kb/rules/i-einv-ewb-2/#i-einv-ewb-231) to current place, remark or fallback reason and transit address lines. Fewer than three characters before or after filtering yields null. Limit place to 50 and the others to 100.

**Refused when**

- A missing waybill number prevents the operation.
- Outside the window the user is directed to scheduling.
- A different assigned transporter must perform the extension.
- Missing mode prompts for transport details.
- Road requires a vehicle number.
- Ship requires a vehicle and receipt number.
- Rail or Air requires a receipt number.
- Missing transit type lists Road, Warehouse and Others as options.
- Missing or numeric zero remaining distance prompts for a value.
- An excess reports the original-distance limit.
- An unmapped status, state, reason or nonempty transit type fails direct lookup.

**Evidence** [e_waybill.py L1340–1374](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1340-L1374) `EWaybillData.get_extend_validity_data`; [e_waybill.py L77–83](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L77-L83) `<module>`; [e_waybill.py L126–127](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L126-L127) `<module>`; [e_waybill.py L1480–1482](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1480-L1482) `EWaybillData.validate_if_e_waybill_is_set`; [e_waybill.py L1491–1513](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1491-L1513) `EWaybillData.validate_if_e_waybill_can_be_extend`; [e_waybill.py L1515–1524](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1515-L1524) `EWaybillData.validate_remaining_distance`; [e_waybill.py L1526–1533](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1526-L1533) `EWaybillData.validate_transit_type`; [transaction_data.py L194–217](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L194-L217) `<module>`; [transaction_data.py L219–255](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L219-L255) `<module>`; [data.py L151–166](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L151-L166) `<module>`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [__init__.py L101–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L101-L140) `<module>`; [transaction_data.py L29–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L29-L33) `<module>`; [transaction_data.py L529–539](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L529-L539) `<module>`; [transaction_data.py L581–604](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L581-L604) `<module>`

**Tests cited** `TestEWaybill.test_get_extend_validity_data`

**Audit** round 1: inaccurate, then corrected

---

<a id="i-einv-ewb-309"></a>

### I-EINV-EWB-309 · Generation check order

`validation` · trigger `called-by:EWaybillData.validate_transaction` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

After shared transaction checks the builder requires an unlinked document, checks applicability and finally checks the purchase bill number.

**Conditions**

- After shared transaction checks the builder requires an unlinked document, checks applicability and finally checks the purchase bill number.
- Before any of these checks, constructing the builder requires waybills to be enabled and the document type to be one of the supported ones, as in [I-EINV-EWB-303](/kb/rules/i-einv-ewb-3/#i-einv-ewb-303).

**Refused when**

- An existing waybill produces an already-generated error identifying the document.
- A document type outside the supported list is rejected and named.

**Evidence** [e_waybill.py L1376–1388](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1376-L1388) `EWaybillData.validate_transaction`; [e_waybill.py L1472–1478](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1472-L1478) `EWaybillData.validate_doctype_for_e_waybill`; [e_waybill.py L1260–1267](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1260-L1267) `EWaybillData.__init__`

**Tests cited** `TestEWaybill.test_validate_transaction`

---

<a id="i-einv-ewb-310"></a>

### I-EINV-EWB-310 · Scope and billing addresses

`validation` · trigger `called-by:EWaybillData.validate_applicability` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

An in-scope transaction needs both mapped billing addresses. The builder checks `bill_from` before `bill_to` and stops on the first missing value.

**Conditions**

- The builder checks `bill_from` before `bill_to` and stops on the first missing value.
- A missing billing address identifies the required field.

**Refused when**

- An out-of-scope transaction reports the scope reason as inapplicable.
- A missing billing address identifies the required field.

**Edge cases**

- The builder checks `bill_from` before `bill_to` and stops on the first missing value.

**Evidence** [e_waybill.py L1408–1422](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1408-L1422) `EWaybillData.validate_applicability`

**Tests cited** `TestEWaybill.test_validate_applicability`

---

<a id="i-einv-ewb-311"></a>

### I-EINV-EWB-311 · Goods and transport gate

`validation` · trigger `called-by:EWaybillData.validate_applicability` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Require at least one HSN that does not start with 99 regardless of quantity. Without a transporter GSTIN require a mode, a vehicle for Road, vehicle and receipt number for Ship or receipt number for Rail or Air. Delivery Note, Asset Movement and non-return Material Transfer or Material Issue Stock Entry permit equal registrations. Otherwise reject company GSTIN equal to billing GSTIN on sales or supplier GSTIN on other documents. The equality check can reject even two blank registrations. It follows the scope and mapped billing address checks of [I-EINV-EWB-310](/kb/rules/i-einv-ewb-3/#i-einv-ewb-310).

**Conditions**

- Generation passed the shared checks and the scope and billing address gates. An empty transporter registration activates mode validation.
- Equality is checked except on Delivery Note, Asset Movement and the two exempt non-return stock purposes.
- Both direct and IRN generation reach this step after scope and billing validation. The strict mode check runs only without a transporter registration.

**Steps**

1. Require at least one HSN that does not start with 99 regardless of quantity.
2. Without a transporter GSTIN require a mode, a vehicle for Road, vehicle and receipt number for Ship or receipt number for Rail or Air.
3. Delivery Note, Asset Movement and non-return Material Transfer or Material Issue Stock Entry permit equal registrations.
4. Otherwise reject company GSTIN equal to billing GSTIN on sales or supplier GSTIN on other documents.

**Refused when**

- An empty or service-only item list is rejected for lack of goods.
- Missing mode prompts for transport details.
- Road requires a vehicle number.
- Ship requires a vehicle and receipt number.
- Rail or Air requires a receipt number.
- Matching registrations outside the exceptions are rejected as the same party.
- The earlier generation check rejects an existing waybill.
- Submitted rows with missing codes fail the shared check before goods classification.

**Edge cases**

- On drafts, a missing code normalized to empty does not start with the service prefix and can pass this particular check.

**Evidence** [e_waybill.py L1424–1440](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1424-L1440) `EWaybillData.validate_applicability`; [__init__.py L1530–1530](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1530-L1530) `<module>`; [e_waybill.py L1439–1440](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1439-L1440) `EWaybillData.validate_applicability`; [e_waybill.py L1442–1454](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1442-L1454) `EWaybillData.validate_same_gstin`; [__init__.py L1537–1544](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1537-L1544) `<module>`; [__init__.py L1558–1564](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1558-L1564) `<module>`; [get_item_details.py L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L41-L41) `<module>`; [transaction_data.py L194–217](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L194-L217) `<module>`; [__init__.py L1528–1534](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1528-L1534) `<module>`; [transaction.py L703–723](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L703-L723) `<module>`; [e_waybill.py L1376–1388](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1376-L1388) `EWaybillData.validate_transaction`; [transaction_data.py L284–288](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L284-L288) `<module>`; [e_waybill.py L1269–1277](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1269-L1277) `EWaybillData.get_data`; [e_waybill.py L1387–1388](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1387-L1388) `EWaybillData.validate_transaction`

**Tests cited** `TestEWaybill.test_validate_applicability`

**Audit** round 1: incomplete, then corrected

---

<a id="i-einv-ewb-312"></a>

### I-EINV-EWB-312 · Same registration exceptions

`validation` · trigger `called-by:EWaybillData.validate_applicability` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Asset Movement, Delivery Note and non-return Stock Entry for Material Transfer or Material Issue bypass equality rejection. Otherwise the company GSTIN is compared to `billing_address_gstin` for sales and `supplier_gstin` for other documents. The comparison itself does not require either side to be populated, so two equal blank values can also reject.

**Conditions**

- Asset Movement, Delivery Note and non-return Stock Entry for Material Transfer or Material Issue bypass equality rejection.
- Otherwise the company GSTIN is compared to `billing_address_gstin` for sales and `supplier_gstin` for other documents.

**Refused when**

- Matching registrations outside the exceptions are rejected as the same party.

**Edge cases**

- Otherwise the company GSTIN is compared to `billing_address_gstin` for sales and `supplier_gstin` for other documents.

**Evidence** [e_waybill.py L1439–1440](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1439-L1440) `EWaybillData.validate_applicability`; [e_waybill.py L1442–1454](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1442-L1454) `EWaybillData.validate_same_gstin`; [__init__.py L1537–1544](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1537-L1544) `<module>`; [__init__.py L1558–1564](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1558-L1564) `<module>`; [get_item_details.py L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L41-L41) `<module>`

**Tests cited** `TestEWaybill.test_e_waybill_for_dn_with_different_gstin`, `TestEWaybill.test_e_waybill_for_dn_with_same_gstin`, `TestEWaybill.test_e_waybill_for_stock_entry`, `TestEWaybill.test_e_waybill_for_stock_entry_same_gstin`

---

<a id="i-einv-ewb-313"></a>

### I-EINV-EWB-313 · Supplier bill requirement

`validation` · trigger `called-by:EWaybillData.validate_bill_no_for_purchase` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Only Purchase Invoice outside returns and outside Unregistered category requires `bill_no`. Returns and unregistered purchases skip this check.

**Conditions**

- Only Purchase Invoice outside returns and outside Unregistered category requires `bill_no`.
- Returns and unregistered purchases skip this check.
- A missing required supplier bill number stops waybill creation.

**Refused when**

- A missing required supplier bill number stops waybill creation.

**Edge cases**

- Only Purchase Invoice outside returns and outside Unregistered category requires `bill_no`.
- Returns and unregistered purchases skip this check.

**Evidence** [e_waybill.py L1456–1467](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1456-L1467) `EWaybillData.validate_bill_no_for_purchase`

**Tests cited** `TestEWaybill.test_e_waybill_for_pi_with_unregistered_supplier`, `TestEWaybill.test_e_waybill_for_registered_purchase`

---

<a id="i-einv-ewb-314"></a>

### I-EINV-EWB-314 · Modification prerequisites

`validation` · trigger `called-by:EWaybillData.validate_if_e_waybill_is_set, EWaybillData.check_e_waybill_validity` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Operations checking linkage require a populated waybill. The separate modification check reads `valid_upto` from loaded metadata. A missing expiry or one equal to now passes the validity check. Vehicle and transporter edits use both checks. Cancellation and validity extension use the linkage check and their own time limits.

**Conditions**

- Operations checking linkage require a populated waybill.
- A missing expiry or one equal to now passes the validity check.
- Missing linkage reports no waybill for the transaction.

**Refused when**

- Missing linkage reports no waybill for the transaction.
- Expiry strictly before now blocks modification.

**Edge cases**

- A missing expiry or one equal to now passes the validity check.

**Evidence** [e_waybill.py L1480–1482](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1480-L1482) `EWaybillData.validate_if_e_waybill_is_set`; [e_waybill.py L1484–1489](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1484-L1489) `EWaybillData.check_e_waybill_validity`; [e_waybill.py L1302–1310](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1302-L1310) `EWaybillData.get_data_for_cancellation`; [e_waybill.py L1312–1316](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1312-L1316) `EWaybillData.get_update_vehicle_data`; [e_waybill.py L1331–1338](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1331-L1338) `EWaybillData.get_update_transporter_data`; [e_waybill.py L1340–1345](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1340-L1345) `EWaybillData.get_extend_validity_data`

**Tests cited** `TestEWaybill.test_validate_if_e_waybill_is_set`, `TestEWaybill.test_check_e_waybill_validity`

---

<a id="i-einv-ewb-315"></a>

### I-EINV-EWB-315 · Extension authority and window

`validation` · trigger `called-by:EWaybillData.validate_if_e_waybill_can_be_extend` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The service compares now against loaded expiry minus and plus eight hours, including both endpoints. A null expiry converts to now. Only an empty transporter GSTIN or one equal to company GSTIN passes the subsequent assignment check.

**Conditions**

- Only an empty transporter GSTIN or one equal to company GSTIN passes the subsequent assignment check.

**Refused when**

- Outside the window the user is directed to scheduling.
- A different assigned transporter must perform the extension.

**Edge cases**

- Only an empty transporter GSTIN or one equal to company GSTIN passes the subsequent assignment check.

**Porting notes**

- The framework converts a null timestamp into the current local time.

**Evidence** [e_waybill.py L1491–1513](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1491-L1513) `EWaybillData.validate_if_e_waybill_can_be_extend`; [data.py L151–166](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L151-L166) `<module>`

**Tests cited** `TestEWaybill.test_get_extend_validity_data`

---

<a id="i-einv-ewb-316"></a>

### I-EINV-EWB-316 · Remaining distance

`validation` · trigger `called-by:EWaybillData.validate_remaining_distance` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The input must be truthy. A truthy existing distance is an inclusive maximum. A zero existing value skips that cap and this comparison supplies no positive lower bound for negative input.

**Conditions**

- The input must be truthy.
- A zero existing value skips that cap and this comparison supplies no positive lower bound for negative input.
- Missing or numeric zero remaining distance prompts for a value.

**Refused when**

- Missing or numeric zero remaining distance prompts for a value.
- An excess reports the original-distance limit.

**Edge cases**

- A zero existing value skips that cap and this comparison supplies no positive lower bound for negative input.
- The entered value is compared with the stored distance before conversion, so a text value against a stored number raises a type error instead of the intended message.

**Porting notes**

- Convert the entered distance to a number before comparing it with the stored distance.

**Evidence** [e_waybill.py L1515–1524](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1515-L1524) `EWaybillData.validate_remaining_distance`

**Tests cited** `TestEWaybill.test_get_extend_validity_data`

---

<a id="i-einv-ewb-317"></a>

### I-EINV-EWB-317 · Transit category

`validation` · trigger `called-by:EWaybillData.validate_transit_type` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

In Movement clears any transit choice. In Transit requires a populated choice. This check does not independently test membership of a nonempty value.

**Conditions**

- In Transit requires a populated choice.
- Missing transit type lists Road, Warehouse and Others as options.

**Refused when**

- Missing transit type lists Road, Warehouse and Others as options.

**Evidence** [e_waybill.py L1526–1533](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1526-L1533) `EWaybillData.validate_transit_type`; [e_waybill.py L126–127](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L126-L127) `<module>`

**Tests cited** `TestEWaybill.test_get_extend_validity_data`

---

<a id="i-einv-ewb-318"></a>

### I-EINV-EWB-318 · Waybill cancellation deadline

`validation` · trigger `called-by:EWaybillData.validate_if_ewaybill_can_be_cancelled` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The builder adds one day to the converted creation time in loaded metadata. Equality with now remains eligible and null creation time converts to now.

**Conditions**

- Equality with now remains eligible and null creation time converts to now.

**Refused when**

- A deadline before now prevents cancellation and explains the 24-hour limit.

**Porting notes**

- The framework converts a null timestamp into the current local time.

**Evidence** [e_waybill.py L1535–1544](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1535-L1544) `EWaybillData.validate_if_ewaybill_can_be_cancelled`; [data.py L151–166](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L151-L166) `<module>`

**Tests cited** `TestEWaybill.test_get_e_waybill_cancel_data`

---

<a id="i-einv-ewb-319"></a>

### I-EINV-EWB-319 · Compact oversized lists

`calculation` · trigger `called-by:EWaybillData.get_all_item_details` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Up to 250 source rows use the shared line result directly. Above that count the service groups prepared lines by HSN, mapped unit and aggregate tax rate. Each group keeps the first row number and component rates, uses an empty description and totals quantity and both line value portions without further rounding. The threshold is evaluated before optional same-item grouping. Above the threshold the second pass consumes the already prepared, possibly grouped magnitudes in first-seen order.

**Conditions**

- Each group keeps the first row number and component rates, uses an empty description and totals quantity and both line value portions without further rounding.

**Steps**

1. Up to 250 source rows use the shared line result directly.
2. Above that count the service groups prepared lines by HSN, mapped unit and aggregate tax rate.
3. Each group keeps the first row number and component rates, uses an empty description and totals quantity and both line value portions without further rounding.

**Refused when**

- More than 250 resulting groups is refused with the classification limit.

**Edge cases**

- Each group keeps the first row number and component rates, uses an empty description and totals quantity and both line value portions without further rounding.

**Formula**

Each group quantity and each value portion equal the respective sum across matching prepared lines.

**Evidence** [e_waybill.py L1546–1581](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1546-L1581) `EWaybillData.get_all_item_details`; [e_waybill.py L129–129](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L129-L129) `<module>`; [transaction_data.py L290–322](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L290-L322) `<module>`

**Tests cited** `TestEWaybill.test_get_all_item_details`

---

<a id="i-einv-ewb-320"></a>

### I-EINV-EWB-320 · Reverse-charge components

`defaulting` · trigger `called-by:EWaybillData.update_item_details` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

For reverse charge the waybill builder zeros amounts and rates for central, state, integrated and both cess components. It leaves them untouched for other transactions. This runs after progressive rounding and rate validation. It leaves the previously computed aggregate rate intact for grouping above the row ceiling.

**Conditions**

- For reverse charge the waybill builder zeros amounts and rates for central, state, integrated and both cess components.
- It leaves them untouched for other transactions.

**Evidence** [e_waybill.py L1583–1588](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1583-L1588) `EWaybillData.update_item_details`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`; [transaction_data.py L318–319](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L318-L319) `<module>`; [transaction_data.py L362–388](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L362-L388) `<module>`; [e_waybill.py L1546–1568](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1546-L1568) `EWaybillData.get_all_item_details`

**Tests cited** `TestEWaybill.test_e_waybill_for_registered_purchase`

**Audit** round 1: faithful, then none-needed

---

<a id="i-einv-ewb-321"></a>

### I-EINV-EWB-321 · Invoice and receipt classifications

`defaulting` · trigger `called-by:EWaybillData.update_transaction_details` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The first goods code outside prefix 99 supplies `main_hsn_code`. Normal Sales Invoice uses outward O, subtype 1 and `INV`, while a return uses inward I, subtype 7 and `CHL`. Purchase Invoice and Purchase Receipt use I, subtype 1 and `INV` normally. Their returns use O and subtype 8 with Purchase Return description, using `OTH` for the invoice and `CHL` for the receipt.

**Conditions**

- The first goods code outside prefix 99 supplies `main_hsn_code`.
- Their returns use O and subtype 8 with Purchase Return description, using `OTH` for the invoice and `CHL` for the receipt.
- These values are defaults; the foreign and Bill of Supply overrides in [I-EINV-EWB-323](/kb/rules/i-einv-ewb-3/#i-einv-ewb-323) are applied afterwards.

**Steps**

1. The first goods code outside prefix 99 supplies `main_hsn_code`.
2. Normal Sales Invoice uses outward O, subtype 1 and `INV`, while a return uses inward I, subtype 7 and `CHL`.
3. Purchase Invoice and Purchase Receipt use I, subtype 1 and `INV` normally.
4. Their returns use O and subtype 8 with Purchase Return description, using `OTH` for the invoice and `CHL` for the receipt.

**Edge cases**

- Their returns use O and subtype 8 with Purchase Return description, using `OTH` for the invoice and `CHL` for the receipt.

**Evidence** [e_waybill.py L1590–1647](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1590-L1647) `EWaybillData.update_transaction_details`; [e_waybill.py L1684–1686](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1684-L1686) `EWaybillData.update_transaction_details`; [__init__.py L1546–1555](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1546-L1555) `<module>`; [__init__.py L1530–1530](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1530-L1530) `<module>`

**Tests cited** `TestEWaybill.test_credit_note_e_waybill`, `TestEWaybill.test_e_waybill_for_inter_state_sales_return`

---

<a id="i-einv-ewb-322"></a>

### I-EINV-EWB-322 · Challan movement direction

`defaulting` · trigger `called-by:EWaybillData.update_transaction_details` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Delivery Note and Stock Entry use CHL and O normally or I on return. Subcontracting Receipt uses CHL with I normally and O on return. Asset Movement uses CHL with I only for Receipt and O otherwise. Use the transient subtype or blank. Only Delivery Note, Asset Movement and non-return Stock Entry use the transient description, defaulting blank. Overseas with place of supply 96-Other Countries overrides subtype to 3 and also sets BIL if exporting without GST.

**Conditions**

- Subcontracting Receipt uses CHL with I normally and O on return.
- Asset Movement uses CHL with I only for Receipt and O otherwise.
- Only Delivery Note, Asset Movement and non-return Stock Entry use the transient description, defaulting blank.
- Overseas with place of supply 96-Other Countries overrides subtype to 3 and also sets BIL if exporting without GST.

**Steps**

1. Delivery Note and Stock Entry use CHL and O normally or I on return.
2. Subcontracting Receipt uses CHL with I normally and O on return.
3. Asset Movement uses CHL with I only for Receipt and O otherwise.
4. Use the transient subtype or blank.
5. Only Delivery Note, Asset Movement and non-return Stock Entry use the transient description, defaulting blank.
6. Overseas with place of supply 96-Other Countries overrides subtype to 3 and also sets BIL if exporting without GST.

**Edge cases**

- The transient subtype and description exist only when generation inputs were supplied; otherwise the subtype is blank and the online payload drops it.

**Evidence** [e_waybill.py L1614–1625](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1614-L1625) `EWaybillData.update_transaction_details`; [e_waybill.py L1648–1686](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1648-L1686) `EWaybillData.update_transaction_details`; [__init__.py L1546–1555](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1546-L1555) `<module>`; [e_waybill.py L1597–1600](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1597-L1600) `EWaybillData.update_transaction_details`; [e_waybill.py L1688–1691](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1688-L1691) `EWaybillData.update_transaction_details`; [__init__.py L604–609](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L604-L609) `<module>`; [e_waybill.py L1173–1176](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1173-L1176) `update_transaction`; [e_waybill.py L1924–1939](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1924-L1939) `EWaybillData.get_transaction_data`

**Tests cited** `TestEWaybill.test_e_waybill_for_asset_movement`, `TestEWaybill.test_e_waybill_for_stock_entry`, `TestSubcontractingInwardEWaybill.test_e_waybill_data_for_subcontracting_delivery`, `TestSubcontractingInwardEWaybill.test_e_waybill_data_for_return_raw_material`

**Audit** round 1: incomplete, then corrected

---

<a id="i-einv-ewb-323"></a>

### I-EINV-EWB-323 · Override document classification

`defaulting` · trigger `called-by:EWaybillData.update_transaction_details` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Overseas with 96-Other Countries always forces subtype 3, and also BIL if export tax is off. Independently, a non-return Sales Invoice or Purchase Invoice without any Taxable or Zero-Rated lines becomes BIL. Finally use a populated supplier bill number on non-return Purchase Invoice and the document name otherwise.

**Conditions**

- Overseas with 96-Other Countries always forces subtype 3, and also BIL if export tax is off.
- Independently, a non-return Sales Invoice or Purchase Invoice without any Taxable or Zero-Rated lines becomes BIL.
- Finally use a populated supplier bill number on non-return Purchase Invoice and the document name otherwise.

**Evidence** [e_waybill.py L1688–1700](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1688-L1700) `EWaybillData.update_transaction_details`; [__init__.py L604–609](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L604-L609) `<module>`; [__init__.py L91–91](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L91-L91) `<module>`; [e_waybill.py L842–844](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L842-L844) `get_e_waybill_doc_no`; [e_waybill.py L847–851](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L847-L851) `get_e_waybill_doc_no_field`

**Tests cited** `TestEWaybill.test_e_waybill_for_non_taxable_items`, `TestEWaybill.test_e_waybill_overseas_customer_with_domestic_shipping`

---

<a id="i-einv-ewb-324"></a>

### I-EINV-EWB-324 · Separate physical states

`defaulting` · trigger `called-by:EWaybillData.set_party_address_details` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The builder converts state numbers to integers. It copies billing addresses into shipping roles before forcing SEZ billing states to 96. Consequently physical states retain their actual values unless replaced by distinct shipping addresses.

**Conditions**

- It copies billing addresses into shipping roles before forcing SEZ billing states to 96.
- Consequently physical states retain their actual values unless replaced by distinct shipping addresses.

**Steps**

1. The builder converts state numbers to integers.
2. It copies billing addresses into shipping roles before forcing SEZ billing states to 96.
3. Consequently physical states retain their actual values unless replaced by distinct shipping addresses.

**Evidence** [e_waybill.py L1702–1727](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1702-L1727) `EWaybillData.set_party_address_details`; [e_waybill.py L1765–1769](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1765-L1769) `EWaybillData.get_address_details`

**Tests cited** `TestEWaybill.test_e_waybill_for_sez_outward_invoice`, `TestEWaybill.test_e_waybill_for_sez_sales_return`, `TestEWaybill.test_e_waybill_for_sez_stock_entry`, `TestEWaybill.test_e_waybill_for_sez_purchase_invoice`, `TestEWaybill.test_e_waybill_for_sez_purchase_return`

---

<a id="i-einv-ewb-325"></a>

### I-EINV-EWB-325 · Transaction type

`defaulting` · trigger `called-by:EWaybillData.set_party_address_details` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

A distinct shipping destination loads its own address. In sandbox or from Indian date 2099-12-31 it counts as distinct only for different GSTINs or `URP`. An actual distinct dispatch address counts independently. Neither difference gives type 1, destination only 2, dispatch only 3 and both 4. Suppression of the destination difference does not replace the already loaded address.

**Conditions**

- In sandbox or from Indian date 2099-12-31 it counts as distinct only for different GSTINs or `URP`.
- Neither difference gives type 1, destination only 2, dispatch only 3 and both 4.
- The address map first uses `port_address` as the destination for foreign documents and swaps both pairs on returns.

**Steps**

1. A distinct shipping destination loads its own address.
2. In sandbox or from Indian date 2099-12-31 it counts as distinct only for different GSTINs or `URP`.
3. An actual distinct dispatch address counts independently.
4. Neither difference gives type 1, destination only 2, dispatch only 3 and both 4.
5. Suppression of the destination difference does not replace the already loaded address.

**Edge cases**

- In sandbox or from Indian date 2099-12-31 it counts as distinct only for different GSTINs or `URP`.

**Evidence** [e_waybill.py L1725–1745](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1725-L1745) `EWaybillData.set_party_address_details`; [e_waybill.py L1705–1709](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1705-L1709) `EWaybillData.set_party_address_details`; [__init__.py L594–601](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L594-L601) `<module>`; [__init__.py L11–11](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L11-L11) `<module>`; [e_waybill.py L1237–1251](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1237-L1251) `get_billing_shipping_address_map`

**Tests cited** `TestEWaybill.test_e_waybill_ship_to_gstin_for_transaction_type_4`, `TestEWaybill.test_e_waybill_for_same_bill_to_and_ship_to_gstin`, `TestEWaybill.test_e_waybill_for_same_bill_to_and_ship_to_gstin_with_dispatch_from`, `TestEWaybill.test_e_waybill_ship_to_gstin_for_unregistered_bill_to_and_ship_to`, `TestEWaybill.test_ship_to_gstin_gated_by_rollout_date`, `TestEWaybill.test_same_bill_to_and_ship_to_gstin_gated_by_rollout_date`

**Audit** round 1: faithful, then none-needed

---

<a id="i-einv-ewb-326"></a>

### I-EINV-EWB-326 · Trade names

`defaulting` · trigger `called-by:EWaybillData.set_party_address_details` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The builder starts with company as sender and party as recipient. It swaps for buying types and swaps again on returns or Asset Movement Receipt. Each missing billing name falls back to its address title. Shipping uses the billed recipient name for equal GSTINs and its own title otherwise.

**Conditions**

- The builder starts with company as sender and party as recipient.
- It swaps for buying types and swaps again on returns or Asset Movement Receipt.
- Each missing billing name falls back to its address title.
- Shipping uses the billed recipient name for equal GSTINs and its own title otherwise.

**Steps**

1. The builder starts with company as sender and party as recipient.
2. It swaps for buying types and swaps again on returns or Asset Movement Receipt.
3. Each missing billing name falls back to its address title.
4. Shipping uses the billed recipient name for equal GSTINs and its own title otherwise.

**Edge cases**

- It swaps for buying types and swaps again on returns or Asset Movement Receipt.
- Each missing billing name falls back to its address title.
- Shipping uses the billed recipient name for equal GSTINs and its own title otherwise.

**Evidence** [e_waybill.py L1747–1763](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1747-L1763) `EWaybillData.set_party_address_details`; [e_waybill.py L41–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L41-L61) `<module>`; [__init__.py L1546–1555](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1546-L1555) `<module>`

**Tests cited** `TestEWaybill.test_e_waybill_ship_to_gstin_urp_for_unregistered_consignee`, `TestEWaybill.test_e_waybill_for_inter_state_sales_return`

---

<a id="i-einv-ewb-327"></a>

### I-EINV-EWB-327 · Local distance

`defaulting` · trigger `called-by:EWaybillData.validate_distance_for_same_pincode` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Different dispatch and delivery postal codes leave distance unchanged. With matching codes zero becomes 1 kilometre and exactly 100 is accepted. This check leaves negative values alone. This runs after distance conversion and the reset of distances at least 4000 to zero and before direct sandbox identity changes. The IRN generation path also invokes it.

**Conditions**

- With matching codes zero becomes 1 kilometre and exactly 100 is accepted.

**Steps**

1. Different dispatch and delivery postal codes leave distance unchanged.
2. With matching codes zero becomes 1 kilometre and exactly 100 is accepted.
3. This check leaves negative values alone.

**Refused when**

- Distance above 100 kilometres for equal postal codes produces a local-distance warning that blocks generation.

**Edge cases**

- Different dispatch and delivery postal codes leave distance unchanged.
- With matching codes zero becomes 1 kilometre and exactly 100 is accepted.
- This check leaves negative values alone.

**Evidence** [e_waybill.py L1771–1792](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1771-L1792) `EWaybillData.validate_distance_for_same_pincode`; [transaction_data.py L219–224](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L219-L224) `<module>`; [e_waybill.py L1269–1281](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1269-L1281) `EWaybillData.get_data`; [e_waybill.py L1283–1286](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1283-L1286) `EWaybillData.get_data_with_irn`; [e_waybill.py L1794–1799](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1794-L1799) `EWaybillData.get_transaction_data`

---

<a id="i-einv-ewb-328"></a>

### I-EINV-EWB-328 · Sandbox waybill references

`defaulting` · trigger `called-by:EWaybillData.get_transaction_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Sandbox uses company 05AAACG2115R1ZN and counterparty 05AAACG2140A1ZL with a six-character random name stripped of leading zeros or `test_invoice_no` in tests. The company normally sends except on purchases and subcontracting receipts. Returns or Asset Movement Receipt reverse the pair. Subject to the URP exception in [I-EINV-EWB-329](/kb/rules/i-einv-ewb-3/#i-einv-ewb-329), equal billing GSTINs use company on both sides for Delivery Note, Asset Movement and non-return Stock Entry. Outside tests the sandbox draws each character independently from upper and lower case ASCII letters and digits. Removing leading zeros can shorten the transmitted number.

**Conditions**

- Sandbox uses company 05AAACG2115R1ZN and counterparty 05AAACG2140A1ZL with a six-character random name stripped of leading zeros or `test_invoice_no` in tests.
- The company normally sends except on purchases and subcontracting receipts.
- Subject to the URP exception in [I-EINV-EWB-329](/kb/rules/i-einv-ewb-3/#i-einv-ewb-329), equal billing GSTINs use company on both sides for Delivery Note, Asset Movement and non-return Stock Entry.

**Steps**

1. Sandbox uses company 05AAACG2115R1ZN and counterparty 05AAACG2140A1ZL with a six-character random name stripped of leading zeros or `test_invoice_no` in tests.
2. The company normally sends except on purchases and subcontracting receipts.
3. Returns or Asset Movement Receipt reverse the pair.
4. Subject to the URP exception in [I-EINV-EWB-329](/kb/rules/i-einv-ewb-3/#i-einv-ewb-329), equal billing GSTINs use company on both sides for Delivery Note, Asset Movement and non-return Stock Entry.

**Settings**

- GST Settings sandbox mode enables test identities and number substitution.

**Edge cases**

- Sandbox uses company 05AAACG2115R1ZN and counterparty 05AAACG2140A1ZL with a six-character random name stripped of leading zeros or `test_invoice_no` in tests.
- Returns or Asset Movement Receipt reverse the pair.

**Evidence** [e_waybill.py L1794–1836](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1794-L1836) `EWaybillData.get_transaction_data`; [__init__.py L1546–1555](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1546-L1555) `<module>`; [__init__.py L377–383](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/__init__.py#L377-L383) `<module>`; [transaction_data.py L39–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L39-L49) `<module>`; [e_waybill.py L1838–1851](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1838-L1851) `EWaybillData.get_transaction_data`

**Tests cited** `TestEWaybill.test_e_waybill_for_dn_with_same_gstin`, `TestEWaybill.test_e_waybill_for_stock_entry_same_gstin`

---

<a id="i-einv-ewb-329"></a>

### I-EINV-EWB-329 · Sandbox registration overrides

`defaulting` · trigger `called-by:EWaybillData.get_transaction_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The sandbox selector preserves `URP`. An SEZ counterparty otherwise assigned the other registration gets 27AAJCS5738D1Z6. For type 2 or 4 a non-`URP` shipping registration becomes 02AMBPG7773M002.

**Conditions**

- An SEZ counterparty otherwise assigned the other registration gets 27AAJCS5738D1Z6.
- For type 2 or 4 a non-`URP` shipping registration becomes 02AMBPG7773M002.
- Only the sandbox branch of direct waybill output substitutes registrations.

**Steps**

1. The sandbox selector preserves `URP`.
2. An SEZ counterparty otherwise assigned the other registration gets 27AAJCS5738D1Z6.
3. For type 2 or 4 a non-`URP` shipping registration becomes 02AMBPG7773M002.

**Settings**

- GST Settings sandbox mode enables test identities and number substitution.

**Edge cases**

- The sandbox selector preserves `URP`.
- An SEZ counterparty otherwise assigned the other registration gets 27AAJCS5738D1Z6.

**Evidence** [e_waybill.py L1838–1857](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1838-L1857) `EWaybillData.get_transaction_data`; [e_waybill.py L1838–1848](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1838-L1848) `EWaybillData.get_transaction_data._get_sandbox_gstin`; [e_waybill.py L1794–1799](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1794-L1799) `EWaybillData.get_transaction_data`; [e_waybill.py L5–12](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L5-L12) `<module>`; [e_waybill.py L122–123](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L122-L123) `<module>`; [transaction_data.py L39–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L39-L49) `<module>`

**Tests cited** `TestEWaybill.test_e_waybill_ship_to_gstin_urp_for_unregistered_consignee`, `TestEWaybill.test_e_waybill_ship_to_gstin_for_transaction_type_4`, `TestEWaybill.test_e_waybill_for_sez_outward_invoice`

---

<a id="i-einv-ewb-330"></a>

### I-EINV-EWB-330 · Waybill header

`integration` · trigger `called-by:EWaybillData.get_transaction_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Returns and SEZ recipients use the billing destination state, otherwise the integer place-of-supply code. The header carries user GSTIN, classification, number, date and type. Names, registrations and origin state use billing, while address lines, cities, postal codes and actual states use shipping. The builder sends transport details, items and main HSN. Only active ship-to rules with type 2 or 4 add `shipToGSTIN` and `shipToTradeName`.

**Conditions**

- Returns and SEZ recipients use the billing destination state, otherwise the integer place-of-supply code.
- Only active ship-to rules with type 2 or 4 add `shipToGSTIN` and `shipToTradeName`.

**Steps**

1. Returns and SEZ recipients use the billing destination state, otherwise the integer place-of-supply code.
2. The header carries user GSTIN, classification, number, date and type.
3. Names, registrations and origin state use billing, while address lines, cities, postal codes and actual states use shipping.
4. The builder sends transport details, items and main HSN.
5. Only active ship-to rules with type 2 or 4 add `shipToGSTIN` and `shipToTradeName`.

**Edge cases**

- Returns and SEZ recipients use the billing destination state, otherwise the integer place-of-supply code.
- A special economic zone recipient gives destination state code 96.
- An Asset Movement receipt is not a return flag, so its destination state comes from place of supply unless the recipient is SEZ.

**Evidence** [e_waybill.py L1859–1888](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1859-L1888) `EWaybillData.get_transaction_data`; [e_waybill.py L1901–1922](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1901-L1922) `EWaybillData.get_transaction_data`; [e_waybill.py L122–123](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L122-L123) `<module>`; [__init__.py L594–609](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L594-L609) `<module>`; [__init__.py L943–953](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L943-L953) `<module>`; [__init__.py L6–11](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L6-L11) `<module>`; [e_waybill.py L1721–1723](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1721-L1723) `EWaybillData.set_party_address_details`

**Tests cited** `TestEWaybill.test_e_waybill_ship_to_gstin_for_transaction_type_4`, `TestEWaybill.test_ship_to_gstin_gated_by_rollout_date`, `TestEWaybill.test_e_waybill_for_inter_state_sales_return`, `TestEWaybill.test_e_waybill_for_sez_outward_invoice`

**Audit** round 1: faithful, then none-needed

---

<a id="i-einv-ewb-331"></a>

### I-EINV-EWB-331 · Waybill charges

`calculation` · trigger `called-by:EWaybillData.get_transaction_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The header sends total line value, central, state and integrated tax, both cess totals and grand total independently. It computes `otherValue` without another rounding step.

**Conditions**

- It computes `otherValue` without another rounding step.

**Formula**

Other value is rounding adjustment plus other charges minus discount.

**Evidence** [e_waybill.py L1889–1900](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1889-L1900) `EWaybillData.get_transaction_data`

**Tests cited** `TestEWaybill.test_get_data`, `TestEWaybill.test_e_waybill_for_non_taxable_items`

**Audit** round 1: faithful, then none-needed

---

<a id="i-einv-ewb-332"></a>

### I-EINV-EWB-332 · Offline field names

`integration` · trigger `called-by:EWaybillData.get_transaction_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Offline JSON renames `transactionType` to `transType`, `actFromStateCode` and `actToStateCode` to `actualFromStateCode` and `actualToStateCode`, `otherValue` to `OthValue` and `cessNonAdvolValue` to `TotNonAdvolVal`. It returns immediately without recursive pruning. Online payloads are sanitized.

**Conditions**

- It returns immediately without recursive pruning.

**Steps**

1. Offline JSON renames `transactionType` to `transType`, `actFromStateCode` and `actToStateCode` to `actualFromStateCode` and `actualToStateCode`, `otherValue` to `OthValue` and `cessNonAdvolValue` to `TotNonAdvolVal`.
2. It returns immediately without recursive pruning.
3. Online payloads are sanitized.

**Edge cases**

- It returns immediately without recursive pruning.

**Evidence** [e_waybill.py L1924–1939](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1924-L1939) `EWaybillData.get_transaction_data`

**Tests cited** `TestEWaybill.test_get_data`

---

<a id="i-einv-ewb-333"></a>

### I-EINV-EWB-333 · Waybill item value

`calculation` · trigger `called-by:EWaybillData.get_item_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The builder emits row number, blank product name, item description, classification, unit and quantity. It sends individual state, central, integrated and both cess rates and combines both value portions into the single `taxableAmount` slot.

**Formula**

Reported line amount is `taxable_amount` plus `non_taxable_amount`.

**Evidence** [e_waybill.py L1941–1957](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1941-L1957) `EWaybillData.get_item_data`

**Tests cited** `TestEWaybill.test_e_waybill_for_non_taxable_items`

**Audit** round 1: faithful, then none-needed

---

<a id="i-einv-ewb-334"></a>

### I-EINV-EWB-334 · Non-invoice cancellation hook

`automation` · trigger `before_cancel` · applies to Asset Movement, Delivery Note, Purchase Receipt, Stock Entry, Subcontracting Receipt · India-specific · confidence high

The hook requires a linked number and active API. It runs load hooks then checks automatic cancellation eligibility. Only a qualifying transaction dispatches cancellation by type and name through the after-response or queue path. It needs a linked number, both waybill switches and creation time within one day inclusive. Only after commit does responsive AJAX run after the response, with other calls queued under [I-EINV-EWB-208](/kb/rules/i-einv-ewb-2/#i-einv-ewb-208). The document cancellation is not undone if the portal call later fails; the failure is logged against the document and the user is alerted.

**Conditions**

- The hook requires a linked number and active API.
- Only a qualifying transaction dispatches cancellation by type and name through the after-response or queue path.

**Steps**

1. The hook requires a linked number and active API.
2. It runs load hooks then checks automatic cancellation eligibility.
3. Only a qualifying transaction dispatches cancellation by type and name through the after-response or queue path.

**Edge cases**

- A failed portal cancellation leaves the waybill active on the portal while the document is cancelled.

**Evidence** [e_waybill.py L1965–1981](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1965-L1981) `before_cancel`; [hooks.py L169–175](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L169-L175) `<module>`; [hooks.py L190–198](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L190-L198) `<module>`; [hooks.py L256–264](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L256-L264) `<module>`; [hooks.py L293–301](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L293-L301) `<module>`; [hooks.py L309–318](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L309-L318) `<module>`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `<module>`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `<module>`; [e_waybill.py L1993–2002](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1993-L2002) `can_auto_cancel_e_waybill`; [__init__.py L122–163](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L122-L163) `<module>`; [__init__.py L166–183](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L166-L183) `<module>`

**Tests cited** `TestEWaybill.test_portal_cancel_is_deferred_to_after_commit`, `TestEWaybill.test_portal_cancel_is_enqueued_outside_the_desk`, `TestEWaybill.test_no_auto_cancel_when_setting_disabled`, `TestEWaybill.test_auto_cancel_e_waybill_on_dn_cancel`, `TestEWaybill.test_auto_cancel_e_waybill_on_pr_cancel`, `TestEWaybill.test_auto_cancel_e_waybill_on_se_cancel`

---

<a id="i-einv-ewb-335"></a>

### I-EINV-EWB-335 · Reload for automatic cancellation

`automation` · trigger `called-by:auto_cancel_e_waybill_for_doc` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The deferred worker reloads the source with cancel permission and stops if its number has already disappeared. Otherwise it invokes automatic cancellation. It rechecks the feature, automatic cancellation and inclusive one-day creation limit. The helper does not separately repeat the outer API switch check.

**Conditions**

- The deferred worker reloads the source with cancel permission and stops if its number has already disappeared.
- Otherwise it invokes automatic cancellation.
- Missing cancel permission prevents the deferred operation.

**Steps**

1. A fresh load retrieves the document, checks the requested permission and then runs load hooks.
2. The deferred worker reloads the source with cancel permission and stops if its number has already disappeared.
3. Otherwise it invokes automatic cancellation.
4. It rechecks the feature, automatic cancellation and inclusive one-day creation limit.
5. The helper does not separately repeat the outer API switch check.

**Refused when**

- Missing cancel permission prevents the deferred operation.

**Edge cases**

- Otherwise it invokes automatic cancellation.

**Evidence** [e_waybill.py L1984–1990](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1984-L1990) `auto_cancel_e_waybill_for_doc`; [e_waybill.py L1993–2002](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1993-L2002) `can_auto_cancel_e_waybill`; [e_waybill.py L2005–2020](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L2005-L2020) `auto_cancel_e_waybill`; [__init__.py L79–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L79-L85) `<module>`

**Tests cited** `TestEWaybill.test_auto_cancel_e_waybill_on_dn_cancel`, `TestEWaybill.test_auto_cancel_e_waybill_on_pr_cancel`, `TestEWaybill.test_auto_cancel_e_waybill_on_se_cancel`, `TestEWaybill.test_auto_cancel_e_waybill_on_asset_movement_cancel`

---

<a id="i-einv-ewb-336"></a>

### I-EINV-EWB-336 · Automatic waybill gate

`automation` · trigger `called-by:auto_cancel_e_waybill` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Automatic cancellation requires `ewaybill`, `enable_e_waybill` and `auto_cancel_e_waybill`. It uses supplied information or loaded metadata and requires a creation time no more than one day ago including equality. On success it invokes cancellation with `reason_for_e_waybill_cancellation` and an empty remark and returns true. Ineligible records remain untouched.

**Conditions**

- Automatic cancellation requires `ewaybill`, `enable_e_waybill` and `auto_cancel_e_waybill`.
- It uses supplied information or loaded metadata and requires a creation time no more than one day ago including equality.
- On success it invokes cancellation with `reason_for_e_waybill_cancellation` and an empty remark and returns true.

**Steps**

1. Automatic cancellation requires `ewaybill`, `enable_e_waybill` and `auto_cancel_e_waybill`.
2. It uses supplied information or loaded metadata and requires a creation time no more than one day ago including equality.
3. On success it invokes cancellation with `reason_for_e_waybill_cancellation` and an empty remark and returns true.
4. Ineligible records remain untouched.

**Settings**

- GST Settings — Automatic cancellation requires `ewaybill`, `enable_e_waybill` and `auto_cancel_e_waybill`.
- GST Settings — On success it invokes cancellation with `reason_for_e_waybill_cancellation` and an empty remark and returns true.

**Edge cases**

- On success it invokes cancellation with `reason_for_e_waybill_cancellation` and an empty remark and returns true.
- A missing creation time blocks automatic cancellation, whereas the manual cancellation check treats it as now and allows it.
- The empty remark makes the portal request carry the reason text as remark.

**Evidence** [e_waybill.py L1993–2002](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1993-L2002) `can_auto_cancel_e_waybill`; [e_waybill.py L2005–2020](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L2005-L2020) `auto_cancel_e_waybill`; [e_waybill.py L1302–1310](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1302-L1310) `EWaybillData.get_data_for_cancellation`; [e_waybill.py L1535–1544](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1535-L1544) `EWaybillData.validate_if_ewaybill_can_be_cancelled`; [gst_settings.json L617–626](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L617-L626) `<module>`

**Tests cited** `TestEWaybill.test_auto_cancel_e_waybill_on_si_cancel`, `TestEWaybill.test_no_auto_cancel_when_setting_disabled`, `TestEWaybill.test_auto_cancel_e_waybill_on_pi_cancel`

**Audit** round 1: faithful, then none-needed

---

<a id="i-einv-ewb-337"></a>

### I-EINV-EWB-337 · Threshold access

`permission` · trigger `api:india_compliance.gst_india.utils.e_waybill.get_e_waybill_threshold` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The endpoint requires read permission on the named record. It loads the document and returns `e_waybill_threshold` for interstate supply or delegates to the intrastate resolver.

**Conditions**

- The endpoint requires read permission on the named record.
- It loads the document and returns `e_waybill_threshold` for interstate supply or delegates to the intrastate resolver.

**Settings**

- GST Settings `e_waybill_threshold` is the default limit, shipped as 50000, used for interstate supply and for states without an override.

**Refused when**

- No read access denies the threshold request.

**Edge cases**

- It loads the document and returns `e_waybill_threshold` for interstate supply or delegates to the intrastate resolver.
- When the state is exempt the server returns no value and the browser treats the limit as infinite.

**Evidence** [e_waybill.py L2028–2028](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L2028-L2028) `<module>`; [e_waybill.py L2029–2033](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L2029-L2033) `get_e_waybill_threshold`; [e_waybill.py L2036–2043](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L2036-L2043) `_get_e_waybill_threshold`; [gst_settings.json L226–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L226-L233) `<module>`; [e_waybill_actions.js L1294–1314](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_waybill_actions.js#L1294-L1314) `<module>`

**Tests cited** `TestEWaybillThreshold.test_inter_state_supply_returns_default_threshold`

---

<a id="i-einv-ewb-338"></a>

### I-EINV-EWB-338 · Supply state comparison

`defaulting` · trigger `called-by:_get_e_waybill_threshold` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

SEZ always counts as interstate. Stock Entry and Asset Movement use bill-from category on returns or Receipt movements and bill-to otherwise. Other documents use party category. Without place of supply non-SEZ is intrastate, otherwise its first two characters must differ from source for interstate. Source is company GSTIN prefix for sales, bill-from then bill-to GSTIN prefix for custom-address movements and supplier then company prefix for purchases. Unregistered sources with an address use bill-from or supplier address state instead and Overseas purchases use 96. Payment Entry, if supplied, also uses the company prefix. The unregistered address fallback applies to custom bill-from or purchase supplier addresses, never overriding a sales company prefix.

**Conditions**

- Stock Entry and Asset Movement use bill-from category on returns or Receipt movements and bill-to otherwise.
- Without place of supply non-SEZ is intrastate, otherwise its first two characters must differ from source for interstate.
- Source is company GSTIN prefix for sales, bill-from then bill-to GSTIN prefix for custom-address movements and supplier then company prefix for purchases.
- Unregistered sources with an address use bill-from or supplier address state instead and Overseas purchases use 96.

**Steps**

1. SEZ always counts as interstate.
2. Stock Entry and Asset Movement use bill-from category on returns or Receipt movements and bill-to otherwise.
3. Other documents use party category.
4. Without place of supply non-SEZ is intrastate, otherwise its first two characters must differ from source for interstate.
5. Source is company GSTIN prefix for sales, bill-from then bill-to GSTIN prefix for custom-address movements and supplier then company prefix for purchases.
6. Unregistered sources with an address use bill-from or supplier address state instead and Overseas purchases use 96.

**Edge cases**

- Stock Entry and Asset Movement use bill-from category on returns or Receipt movements and bill-to otherwise.
- Without place of supply non-SEZ is intrastate, otherwise its first two characters must differ from source for interstate.
- Unregistered sources with an address use bill-from or supplier address state instead and Overseas purchases use 96.

**Evidence** [e_waybill.py L2036–2043](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L2036-L2043) `_get_e_waybill_threshold`; [e_waybill.py L2046–2050](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L2046-L2050) `get_intrastate_threshold`; [transaction.py L628–676](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L628-L676) `<module>`; [__init__.py L1496–1496](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1496-L1496) `<module>`; [__init__.py L1546–1555](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1546-L1555) `<module>`; [get_item_details.py L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L41-L41) `<module>`

**Tests cited** `TestEWaybillThreshold.test_inter_state_supply_returns_default_threshold`, `TestEWaybillThreshold.test_intra_state_no_state_config_returns_default_threshold`

---

<a id="i-einv-ewb-339"></a>

### I-EINV-EWB-339 · Intrastate override

`defaulting` · trigger `called-by:get_intrastate_threshold` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The mapper indexes `e_waybill_threshold_for_intrastate` by recognized state codes, skipping unknown states and keeping the last row per code. A missing source state entry returns `e_waybill_threshold`. A matched row without `intrastate_applicable` returns no threshold and otherwise supplies `intrastate_threshold` even if zero.

**Conditions**

- A missing source state entry returns `e_waybill_threshold`.
- A matched row without `intrastate_applicable` returns no threshold and otherwise supplies `intrastate_threshold` even if zero.

**Steps**

1. The mapper indexes `e_waybill_threshold_for_intrastate` by recognized state codes, skipping unknown states and keeping the last row per code.
2. A missing source state entry returns `e_waybill_threshold`.
3. A matched row without `intrastate_applicable` returns no threshold and otherwise supplies `intrastate_threshold` even if zero.

**Settings**

- GST Settings — The mapper indexes `e_waybill_threshold_for_intrastate` by recognized state codes, skipping unknown states and keeping the last row per code.
- GST Settings — A missing source state entry returns `e_waybill_threshold`.
- A new state-wise row has `intrastate_applicable` on by default.

**Edge cases**

- A missing source state entry returns `e_waybill_threshold`.
- A matched row without `intrastate_applicable` returns no threshold and otherwise supplies `intrastate_threshold` even if zero.
- GST Settings refuses the same state twice, so the last-row rule matters only for data written outside that check.

**Evidence** [e_waybill.py L2046–2061](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L2046-L2061) `get_intrastate_threshold`; [e_waybill.py L2064–2078](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L2064-L2078) `get_state_code_wise_config`; [__init__.py L101–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L101-L140) `<module>`; [state_wise_e_waybill_threshold.json L1–40](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/state_wise_e_waybill_threshold/state_wise_e_waybill_threshold.json#L1-L40) `<module>`; [gst_settings.py L116–127](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L116-L127) `GSTSettings.validate_unique_states`

**Tests cited** `TestEWaybillThreshold.test_intra_state_no_state_config_returns_default_threshold`, `TestEWaybillThreshold.test_intra_state_with_custom_threshold`, `TestEWaybillThreshold.test_intra_state_not_applicable_returns_none`

---

<a id="i-einv-ewb-340"></a>

### I-EINV-EWB-340 · Initial waybill status

`state` · trigger `validate` · applies to Sales Invoice · India-specific · confidence high

Only submitted sales without existing waybill status are classified. A linked number yields Manually Generated. Otherwise Pending requires `enable_e_waybill`, GST scope, a nonzero quantity with a populated non-service HSN outside prefix 99 and absolute `base_grand_total` at least the defined threshold. Other cases become Not Applicable. The sales validator runs this setter only after transaction validation continues and the earlier invoice, grouping, port and advance checks complete. The goods test compares quantity directly to numeric zero, so a negative or missing quantity can qualify. Resolve the threshold using [I-EINV-EWB-338](/kb/rules/i-einv-ewb-3/#i-einv-ewb-338) and [I-EINV-EWB-339](/kb/rules/i-einv-ewb-3/#i-einv-ewb-339).

**Conditions**

- Only submitted sales without existing waybill status are classified.
- Otherwise Pending requires `enable_e_waybill`, GST scope, a nonzero quantity with a populated non-service HSN outside prefix 99 and absolute `base_grand_total` at least the defined threshold.
- Earlier sales validations have passed. Only an unlinked transaction needs the goods and threshold checks.

**Steps**

1. Only submitted sales without existing waybill status are classified.
2. A linked number yields Manually Generated.
3. Otherwise Pending requires `enable_e_waybill`, GST scope, a nonzero quantity with a populated non-service HSN outside prefix 99 and absolute `base_grand_total` at least the defined threshold.
4. Other cases become Not Applicable.

**Settings**

- GST Settings — Otherwise Pending requires `enable_e_waybill`, GST scope, a nonzero quantity with a populated non-service HSN outside prefix 99 and absolute `base_grand_total` at least the defined threshold.

**Edge cases**

- Otherwise Pending requires `enable_e_waybill`, GST scope, a nonzero quantity with a populated non-service HSN outside prefix 99 and absolute `base_grand_total` at least the defined threshold.

**Evidence** [e_waybill.py L2036–2043](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L2036-L2043) `_get_e_waybill_threshold`; [sales_invoice.py L168–185](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L168-L185) `<module>`; [sales_invoice.py L219–231](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L219-L231) `<module>`; [__init__.py L1077–1082](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1077-L1082) `<module>`; [__init__.py L1530–1530](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1530-L1530) `<module>`; [sales_invoice.py L62–74](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L62-L74) `<module>`

**Tests cited** `TestEWaybillThreshold.test_is_e_waybill_applicable_intra_state_threshold_met`, `TestEWaybillThreshold.test_is_e_waybill_applicable_intra_state_threshold_not_met`, `TestEWaybillThreshold.test_is_e_waybill_not_applicable_intra_state_disabled`, `TestEWaybillThreshold.test_is_e_waybill_applicable_inter_state_threshold_met`, `TestEWaybillThreshold.test_inter_state_supply_returns_default_threshold`, `TestEWaybillThreshold.test_intra_state_no_state_config_returns_default_threshold`

---

<a id="i-einv-ewb-341"></a>

### I-EINV-EWB-341 · GST Credential identity

`data-model` · trigger `called-by:DocType` · applies to GST Credential · India-specific · confidence high

GST Credential is a child table without submission. It receives a random hash name.

**Evidence** [gst_credential.py L8–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_credential/gst_credential.py#L8-L8) `<module>`; [gst_credential.json L1–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_credential/gst_credential.json#L1-L8) `<module>`; [gst_credential.json L90–107](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_credential/gst_credential.json#L90-L107) `<module>`

---

<a id="i-einv-ewb-342"></a>

### I-EINV-EWB-342 · GST Credential access

`permission` · trigger `called-by:DocType` · applies to GST Credential · India-specific · confidence high

GST Credential declares no separate role grants. It is defined as a child table.

**Evidence** [gst_credential.py L8–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_credential/gst_credential.py#L8-L8) `<module>`; [gst_credential.json L1–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_credential/gst_credential.json#L1-L8) `<module>`; [gst_credential.json L90–107](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_credential/gst_credential.json#L90-L107) `<module>`

---

<a id="i-einv-ewb-343"></a>

### I-EINV-EWB-343 · GST Credential fields from company

`data-model` · trigger `called-by:DocType` · applies to GST Credential · India-specific · confidence high

These GST Credential fields are optional unless marked required. `company` has type Link (Company) and is required. `service` has type Select and is required. Its choices are `e-Waybill / e-Invoice`, `Returns`. It defaults to `e-Waybill / e-Invoice`. `gstin` has type Autocomplete and is required. `username` has type Data and is required.

**Evidence** [gst_credential.py L8–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_credential/gst_credential.py#L8-L8) `<module>`; [gst_credential.json L21–51](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_credential/gst_credential.json#L21-L51) `<module>`

---

<a id="i-einv-ewb-344"></a>

### I-EINV-EWB-344 · GST Credential fields from password

`data-model` · trigger `called-by:DocType` · applies to GST Credential · India-specific · confidence high

The child schema marks none of these fields mandatory. The settings controller separately enforces the password and generates the Returns application key under [I-EINV-EWB-103](/kb/rules/i-einv-ewb-1/#i-einv-ewb-103). `password` has type Password. `session_key` has type Data and is read-only, hidden. `auth_token` has type Data and is read-only, hidden. `app_key` has type Data and is hidden.

**Evidence** [gst_credential.py L8–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_credential/gst_credential.py#L8-L8) `<module>`; [gst_credential.json L52–78](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_credential/gst_credential.json#L52-L78) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="i-einv-ewb-345"></a>

### I-EINV-EWB-345 · GST Credential fields from session_expiry

`data-model` · trigger `called-by:DocType` · applies to GST Credential · India-specific · confidence high

These GST Credential fields are optional unless marked required. `session_expiry` has type Datetime and is read-only, hidden. `session_ip` has type Data and is read-only, hidden.

**Evidence** [gst_credential.py L8–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_credential/gst_credential.py#L8-L8) `<module>`; [gst_credential.json L79–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_credential/gst_credential.json#L79-L92) `<module>`

---

<a id="i-einv-ewb-346"></a>

### I-EINV-EWB-346 · GST HSN Code identity

`data-model` · trigger `called-by:DocType` · applies to GST HSN Code · India-specific · confidence high

GST HSN Code is a standalone document without submission. Its name comes from `hsn_code`. It tracks changes. It displays `hsn_code` as its title. Quick entry is enabled. Searches use the code and description.

**Evidence** [gst_hsn_code.py L15–15](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_hsn_code/gst_hsn_code.py#L15-L15) `<module>`; [gst_hsn_code.json L1–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_hsn_code/gst_hsn_code.json#L1-L8) `<module>`; [gst_hsn_code.json L30–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_hsn_code/gst_hsn_code.json#L30-L85) `<module>`

---

<a id="i-einv-ewb-347"></a>

### I-EINV-EWB-347 · GST HSN Code access

`permission` · trigger `called-by:DocType` · applies to GST HSN Code · India-specific · confidence high

The GST HSN Code schema grants permissions by role. Users with the All role receive the following rights — read. Users with the Accounts Manager or Accounts User or System Manager or Item Manager or Stock Manager role receive the following rights — create, read, write.

**Evidence** [gst_hsn_code.py L15–15](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_hsn_code/gst_hsn_code.py#L15-L15) `<module>`; [gst_hsn_code.json L1–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_hsn_code/gst_hsn_code.json#L1-L8) `<module>`; [gst_hsn_code.json L30–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_hsn_code/gst_hsn_code.json#L30-L85) `<module>`

---

<a id="i-einv-ewb-348"></a>

### I-EINV-EWB-348 · GST HSN Code fields from hsn_code

`data-model` · trigger `called-by:DocType` · applies to GST HSN Code · India-specific · confidence high

These GST HSN Code fields are optional unless marked required. `hsn_code` has type Data and is required, unique. `description` has type Small Text. `taxes` has type Table (Item Tax).

**Evidence** [gst_hsn_code.py L15–15](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_hsn_code/gst_hsn_code.py#L15-L15) `<module>`; [gst_hsn_code.json L14–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_hsn_code/gst_hsn_code.json#L14-L33) `<module>`

---

<a id="i-einv-ewb-349"></a>

### I-EINV-EWB-349 · GST Settings identity

`data-model` · trigger `called-by:DocType` · applies to GST Settings · India-specific · confidence high

GST Settings holds one change-tracked record, supports quick entry and has no submission lifecycle. Accounts Manager, Accounts User and System Manager can each create, read and write it.

**Evidence** [gst_settings.py L44–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L44-L44) `<module>`; [gst_settings.json L1–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L1-L8) `<module>`; [gst_settings.json L699–738](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L699-L738) `<module>`

**Audit** round 1: incomplete, then corrected

---

<a id="i-einv-ewb-351"></a>

### I-EINV-EWB-351 · GST Settings fields from gst_accounts

`data-model` · trigger `called-by:DocType` · applies to GST Settings · India-specific · confidence high

These GST Settings fields are optional unless marked required. `gst_accounts` has type Table (GST Account). `round_off_gst_values` has type Check. It defaults to `0`. `hsn_wise_tax_breakup` has type Check. It defaults to `1`. `api_secret` has type Password and is hidden.

**Evidence** [gst_settings.py L44–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L44-L44) `<module>`; [gst_settings.json L101–129](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L101-L129) `<module>`

---

<a id="i-einv-ewb-352"></a>

### I-EINV-EWB-352 · GST Settings fields from validate_hsn_code

`data-model` · trigger `called-by:DocType` · applies to GST Settings · India-specific · confidence high

These GST Settings fields are optional unless marked required. `validate_hsn_code` has type Check. It defaults to `1`. `min_hsn_digits` has type Select. Its choices are `4`, `6`, `8`. It defaults to `6`. It is visible when `validate_hsn_code` is on. It is required when `validate_hsn_code` is on. `credentials_tab` has type Tab Break. It is visible when API access is active. `credentials` has type Table (GST Credential). The browser allows activation with a settings secret or the boot configuration flag. Active access also requires the API switch.

**Evidence** [gst_settings.py L44–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L44-L44) `<module>`; [gst_settings.json L130–162](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L130-L162) `<module>`; [utils.js L378–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L378-L385) `<module>`

---

<a id="i-einv-ewb-353"></a>

### I-EINV-EWB-353 · GST Settings fields from keep_gst_login_till_api_access_ends

`data-model` · trigger `called-by:DocType` · applies to GST Settings · India-specific · confidence high

These GST Settings fields are optional unless marked required. `keep_gst_login_till_api_access_ends` has type Check. It defaults to `0`. It is visible when API access is active. It is read-only when `enable_auto_reconciliation` is on. `enable_e_waybill` has type Check. It defaults to `1`. `attach_e_waybill_print` has type Check. It defaults to `1`. It is visible when API access is active and `enable_e_waybill` is on. `enable_api` has type Check. It defaults to `0`. It is visible when API activation is available. The browser allows activation with a settings secret or the boot configuration flag. Active access also requires the API switch.

**Evidence** [gst_settings.py L44–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L44-L44) `<module>`; [gst_settings.json L163–207](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L163-L207) `<module>`; [utils.js L378–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L378-L385) `<module>`

---

<a id="i-einv-ewb-354"></a>

### I-EINV-EWB-354 · GST Settings fields from e_invoice_section

`data-model` · trigger `called-by:DocType` · applies to GST Settings · India-specific · confidence high

These GST Settings fields are optional unless marked required. `e_invoice_section` has type Section Break. It is visible when API access is active. `e_invoice_applicable_from` has type Date. It is visible when `enable_e_invoice` is on and `apply_e_invoice_only_for_selected_companies` is off. It is required when `enable_e_invoice` is on and `apply_e_invoice_only_for_selected_companies` is off. `e_waybill_threshold` has type Currency. It defaults to `50000`. It is visible when `enable_e_waybill` is on. `auto_generate_e_waybill` has type Check. It defaults to `1`. It is visible when API access is active and `enable_e_waybill` is on. It is read-only when `enable_e_invoice` is on. The browser allows activation with a settings secret or the boot configuration flag. Active access also requires the API switch.

**Evidence** [gst_settings.py L44–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L44-L44) `<module>`; [gst_settings.json L208–242](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L208-L242) `<module>`; [utils.js L378–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L378-L385) `<module>`

---

<a id="i-einv-ewb-355"></a>

### I-EINV-EWB-355 · GST Settings fields from fetch_e_waybill_data

`data-model` · trigger `called-by:DocType` · applies to GST Settings · India-specific · confidence high

These GST Settings fields are optional unless marked required. `fetch_e_waybill_data` has type Check. It defaults to `1`. It is visible when API access is active and `enable_e_waybill` is on. It is read-only when `attach_e_waybill_print` is on. `auto_generate_e_invoice` has type Check. It defaults to `1`. It is visible when `enable_e_invoice` is on. `enable_e_invoice` has type Check. It defaults to `0`. `enable_reverse_charge_in_sales` has type Check. It defaults to `0`. The browser allows activation with a settings secret or the boot configuration flag. Active access also requires the API switch.

**Evidence** [gst_settings.py L44–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L44-L44) `<module>`; [gst_settings.json L243–271](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L243-L271) `<module>`; [utils.js L378–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L378-L385) `<module>`

---

<a id="i-einv-ewb-356"></a>

### I-EINV-EWB-356 · GST Settings fields from enable_e_waybill_from_dn

`data-model` · trigger `called-by:DocType` · applies to GST Settings · India-specific · confidence high

These GST Settings fields are optional unless marked required. `enable_e_waybill_from_dn` has type Check. It defaults to `0`. It is visible when `enable_e_waybill` is on. `enable_overseas_transactions` has type Check. It defaults to `0`. `other_apis_section` has type Section Break. It is visible when API access is active. `autofill_party_info` has type Check. It defaults to `1`. The browser allows activation with a settings secret or the boot configuration flag. Active access also requires the API switch. The autofill control belongs to the section for other APIs.

**Evidence** [gst_settings.py L44–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L44-L44) `<module>`; [gst_settings.json L272–298](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L272-L298) `<module>`; [utils.js L378–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L378-L385) `<module>`; [gst_settings.json L67–68](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L67-L68) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="i-einv-ewb-357"></a>

### I-EINV-EWB-357 · GST Settings fields from enable_e_waybill_from_pi

`data-model` · trigger `called-by:DocType` · applies to GST Settings · India-specific · confidence high

These fields have no required flag in the schema. The settings controller separately requires company rows under [I-EINV-EWB-102](/kb/rules/i-einv-ewb-1/#i-einv-ewb-102). `enable_e_waybill_from_pi` has type Check. It defaults to `0`. It is visible when `enable_e_waybill` is on. `sandbox_mode` has type Check. It defaults to `0`. It is visible when API access is active. `apply_e_invoice_only_for_selected_companies` has type Check. It defaults to `0`. It is visible when `enable_e_invoice` is on. `e_invoice_applicable_companies` has type Table (e-Invoice Applicable Company). It is visible when `enable_e_invoice` is on and `apply_e_invoice_only_for_selected_companies` is on. The browser allows activation with a settings secret or the boot configuration flag. Active access also requires the API switch.

**Evidence** [gst_settings.py L44–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L44-L44) `<module>`; [gst_settings.json L299–343](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L299-L343) `<module>`; [utils.js L378–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L378-L385) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="i-einv-ewb-358"></a>

### I-EINV-EWB-358 · GST Settings fields from e_invoice_from_pi_applicable_from

`data-model` · trigger `called-by:DocType` · applies to GST Settings · India-specific · confidence high

These GST Settings fields are optional unless marked required. `e_invoice_from_pi_applicable_from` has type Date. It is visible when `enable_e_invoice` is on. `gst_uom_map` has type Table (GST UOM Map). `generate_e_waybill_with_e_invoice` has type Check. It defaults to `1`. It is visible when `enable_e_invoice` is on. `archive_party_info_days` has type Int. It defaults to `7`. It is visible when `autofill_party_info` is on.

**Evidence** [gst_settings.py L44–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L44-L44) `<module>`; [gst_settings.json L344–375](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L344-L375) `<module>`

---

<a id="i-einv-ewb-359"></a>

### I-EINV-EWB-359 · GST Settings fields from gstin_status_refresh_interval

`data-model` · trigger `called-by:DocType` · applies to GST Settings · India-specific · confidence high

These GST Settings fields are optional unless marked required. `gstin_status_refresh_interval` has type Int. It defaults to `30`. It is visible when `validate_gstin_status` is on. `rcm_threshold` has type Currency. It defaults to `5000`. It is visible when `enable_rcm_for_unregistered_supplier` is on. `distribute_expense_with_isd_credit` has type Check. It defaults to `1`. `auto_create_isd_recipient_invoice` has type Check. It defaults to `1`.

**Evidence** [gst_settings.py L44–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L44-L44) `<module>`; [gst_settings.json L376–404](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L376-L404) `<module>`

---

<a id="i-einv-ewb-360"></a>

### I-EINV-EWB-360 · GST Settings fields from enable_rcm_for_unregistered_supplier

`data-model` · trigger `called-by:DocType` · applies to GST Settings · India-specific · confidence high

These GST Settings fields are optional unless marked required. `enable_rcm_for_unregistered_supplier` has type Check. It defaults to `0`. `require_supplier_invoice_no` has type Check. It defaults to `1`. `validate_gstin_status` has type Check. It defaults to `1`. `gstn_public_certificate` has type Code and is hidden.

**Evidence** [gst_settings.py L44–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L44-L44) `<module>`; [gst_settings.json L405–431](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L405-L431) `<module>`

---

<a id="i-einv-ewb-361"></a>

### I-EINV-EWB-361 · GST Settings fields from nic_public_key

`data-model` · trigger `called-by:DocType` · applies to GST Settings · India-specific · confidence high

These GST Settings fields are optional unless marked required. `nic_public_key` has type Code and is hidden. `enable_e_waybill_from_pr` has type Check. It defaults to `0`. It is visible when `enable_e_waybill` is on. `enable_auto_reconciliation` has type Check. It defaults to `0`. `purchase_reconciliation_tab` has type Tab Break. It is visible when API access is active. The browser allows activation with a settings secret or the boot configuration flag. Active access also requires the API switch. The automatic reconciliation switch belongs to the purchase reconciliation tab.

**Evidence** [gst_settings.py L44–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L44-L44) `<module>`; [gst_settings.json L432–464](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L432-L464) `<module>`; [utils.js L378–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L378-L385) `<module>`; [gst_settings.json L77–79](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L77-L79) `<module>`

**Audit** round 1: faithful, then none-needed

---
