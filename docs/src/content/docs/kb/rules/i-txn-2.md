---
title: "I-TXN: rules 122 to 241"
description: "Rule catalogue for GST on transactions: validation, tax determination, ineligible credit and overrides, part 2 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 3 for [GST on transactions: validation, tax determination, ineligible credit and overrides](/kb/india-gst/i-txn/). Source: `resilient-tech/india-compliance` at `e5fa88154747`.

<a id="i-txn-122"></a>

### I-TXN-122 · Recheck tax consequences after submission

`validation` · trigger `before_update_after_submit` · applies to Quotation, Sales Order, Supplier Quotation, Purchase Order, Delivery Note, Sales Invoice, Purchase Invoice, Purchase Receipt · India-specific · confidence high

On Sales Invoice enforce the filing gate for update first. Validate place, overseas eligibility and sales OIDAR restrictions. Validate status for a populated billing GSTIN on sales or supplier GSTIN otherwise, then category compatibility and directional GST accounts. This path does not install a replacement template.

**Conditions**

- The submitted transaction has active GST checks, a changed billing party address or place and no electronic lock under [I-TXN-121](/kb/rules/i-txn-1/#i-txn-121).
- Orders and quotations reach this path only without the child change marker in [I-TXN-118](/kb/rules/i-txn-1/#i-txn-118).

**Refused when**

- A protected filed period prevents the sales change before tax checks run.

**Evidence** [transaction.py L2192–2208](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2192-L2208) `sync_address_dependent_fields_after_submit`; [hooks.py L189–194](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L189-L194) `<module>`; [hooks.py L250–260](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L250-L260) `<module>`; [hooks.py L266–273](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L266-L273) `<module>`; [transaction.py L2108–2114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2108-L2114) `before_update_after_submit`; [purchase_invoice.py L104–105](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L104-L105) `before_update_after_submit`

**Tests cited** `TestTransaction.test_block_tax_changing_address_after_submit`, `TestTransaction.test_block_pos_change_to_different_state_after_submit`, `TestTransaction.test_allow_tax_neutral_pos_change_after_submit`, `TestTransaction.test_block_gst_category_change_after_submit`, `TestTransaction.test_sales_to_oidar_is_blocked_after_submit`

---

<a id="i-txn-123"></a>

### I-TXN-123 · Resolve computed transaction fields

`state` · trigger `onload, before_print` · applies to Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Stock Entry, Asset Movement · India-specific · confidence high

Invoke configured resolvers in order and merge returned mappings with later keys winning. On load store them under `ic_virtual_fields`. Before printing update the in-memory document directly. An empty resolver list produces an empty mapping. Resolve breakup first on Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice. Follow with ecommerce supply type on Sales Order, Delivery Note and Sales Invoice or credit ineligibility on Purchase Receipt. Stock Entry and Asset Movement receive address displays. In the browser, each refresh copies the loaded `ic_virtual_fields` values into the form fields and redraws them; with no loaded values nothing changes.

**Conditions**

- A document belongs to a registered resolver group.

**Evidence** [virtual_fields.py L11–17](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/virtual_fields.py#L11-L17) `get_virtual_field_values`; [virtual_fields.py L20–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/virtual_fields.py#L20-L21) `onload`; [virtual_fields.py L24–25](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/virtual_fields.py#L24-L25) `before_print`; [hooks.py L130–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L130-L161) `<module>`; [transaction.js L370–382](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L370-L382) `set_virtual_fields`; [transaction.js L53–55](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L53-L55) `<module>`

**Tests cited** `TestTransaction.test_gst_tax_invoice_print`, `TestTransaction.test_ecommerce_supply_type_virtual_field`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="i-txn-124"></a>

### I-TXN-124 · Render transaction GST breakdown

`report` · trigger `onload, before_print` · applies to Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice · India-specific · confidence high

For the nine breakup subscriptions in [I-TXN-123](/kb/rules/i-txn-2/#i-txn-123), render the GST breakup template with the document when all prerequisites pass. Remove newline characters and then nonoverlapping groups of four spaces, retaining shorter remainders. Always return `gst_breakup_table`, with null for failed prerequisites or an empty raw render and the cleaned value otherwise.

**Conditions**

- The document has `place_of_supply` and `company_gstin` and GST validation is active.

**Evidence** [virtual_fields.py L28–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/virtual_fields.py#L28-L29) `resolve_gst_breakup`; [transaction.py L77–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L77-L85) `get_gst_breakup_html`; [hooks.py L130–141](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L130-L141) `<module>`; [hooks.py L152–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L152-L161) `<module>`

**Tests cited** `TestTransaction.test_gst_tax_invoice_print`

**Audit** round 1 (before the re-read): inaccurate, then corrected

---

<a id="i-txn-125"></a>

### I-TXN-125 · Classify marketplace liability

`defaulting` · trigger `onload, before_print` · applies to Sales Order, Delivery Note, Sales Invoice · India-specific · confidence high

Return the section 9(5) payment category under reverse charge and the section 52 collection category otherwise. If a gate fails `ecommerce_supply_type` has no value.

**Conditions**

- Sales Order, Delivery Note or Sales Invoice has `ecommerce_gstin` and `company_gstin` with GST validation active.

**Evidence** [virtual_fields.py L32–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/virtual_fields.py#L32-L33) `resolve_ecommerce_supply_type`; [transaction.py L2228–2235](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2228-L2235) `get_ecommerce_supply_type`; [gstr1.py L43–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_returns/fields/gstr1.py#L43-L44) `<module>`; [hooks.py L142–144](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L142-L144) `<module>`

**Tests cited** `TestTransaction.test_ecommerce_supply_type_virtual_field`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-txn-126"></a>

### I-TXN-126 · Render movement addresses

`defaulting` · trigger `onload, before_print` · applies to Stock Entry, Asset Movement · India-specific · confidence high

Render each distinct populated bill-from, bill-to, ship-from and ship-to address once. Return display fields for all four roles with null for missing links. Each named address is loaded from cache, checked for permission and rendered with restricted globals using the address template. Choose one matching country template or fall back to the default.

**Conditions**

- Stock Entry or Asset Movement virtual fields are requested.

**Refused when**

- Missing access blocks display of a linked address.
- A template syntax failure identifies the faulty address template.
- An absent country template with no default requires default template setup.

**Evidence** [virtual_fields.py L36–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/virtual_fields.py#L36-L41) `resolve_address_displays`; [hooks.py L145–148](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L145-L148) `<module>`; [address.py L164–183](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L164-L183) `<module>`; [address.py L269–290](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L269-L290) `<module>`

**Tests cited** `TestAssetMovementGST.test_address_display_in_print`

---

<a id="i-txn-127"></a>

### I-TXN-127 · Expose receipt credit reason

`defaulting` · trigger `onload, before_print` · applies to Purchase Receipt · India-specific · confidence high

Use the purchase invoice ineligibility calculation on the receipt and expose the result as `ineligibility_reason`.

**Conditions**

- Purchase Receipt virtual fields are requested.

**Evidence** [virtual_fields.py L44–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/virtual_fields.py#L44-L45) `resolve_ineligibility_reason`; [hooks.py L149–149](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L149-L149) `<module>`

**Tests cited** `TestIneligibleITC.test_purchase_receipt_and_then_purchase_invoice_for_ineligible_pos`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-128"></a>

### I-TXN-128 · Sequence purchase validation

`validation` · trigger `validate` · applies to Purchase Invoice · India-specific · confidence high

Stop on explicit false from shared validation. Check import codes, set ineligibility, credit class, customs and distributor flags and issue distributor notices. Check reverse charge, supplier bill and inward match, then clear the claim period on exclusion or fill a missing period and validate under [I-TXN-138](/kb/rules/i-txn-2/#i-txn-138) and [I-TXN-139](/kb/rules/i-txn-2/#i-txn-139). Set reconciliation and pending quantities before applying [I-TXN-194](/kb/rules/i-txn-2/#i-txn-194). That helper sets Not Applicable when disabled or ineligible and Pending on eligible submission without an IRN. On cancellation it marks Pending Cancellation only with an IRN and returns. Applicable self-invoices face strict numbering before the final warning-only check for reverse charge without a supplier registration.

**Conditions**

- Shared validation did not return false.

**Steps**

1. Use [I-TXN-129](/kb/rules/i-txn-2/#i-txn-129) through [I-TXN-137](/kb/rules/i-txn-2/#i-txn-137) for the purchase-specific checks and [I-TXN-140](/kb/rules/i-txn-2/#i-txn-140) and [I-TXN-132](/kb/rules/i-txn-2/#i-txn-132) for the writes immediately before electronic checks.

**Refused when**

- An applicable self-invoice that violates [I-TXN-182](/kb/rules/i-txn-2/#i-txn-182) is refused during electronic validation, before the warning path.

**Evidence** [purchase_invoice.py L68–88](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L68-L88) `validate`; [itc_claim.py L37–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L37-L48) `<module>`; [e_invoice.py L627–668](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L627-L668) `<module>`; [e_invoice.py L544–550](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L544-L550) `<module>`

**Tests cited** `TestPurchaseInvoice.test_itc_classification`, `TestPurchaseInvoice.test_validate_invoice_length`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="i-txn-129"></a>

### I-TXN-129 · Require import classifications

`validation` · trigger `validate` · applies to Purchase Invoice · India-specific · confidence high

Use the strict row checker even for drafts, with a category-specific prefix and allowed lengths four, six and eight. Other purchases skip this additional check. Bypass the settings minimum and enable switch. Write codes without spaces, default missing codes to empty, combine both defect lists at submitted status and otherwise fail on missing codes before invalid lengths.

**Conditions**

- The category is Overseas or SEZ and the purchase is in scope.

**Refused when**

- Submitted defects require valid codes for all listed invalid and missing rows.
- Outside submission, missing codes block saving with row indices.
- If none are missing, wrong lengths block saving with row indices and allowed lengths.

**Evidence** [purchase_invoice.py L389–399](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L389-L399) `validate_hsn_codes`; [__init__.py L92–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L92-L92) `<module>`; [__init__.py L1529–1529](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1529-L1529) `<module>`; [transaction.py L703–732](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L703-L732) `_validate_hsn_codes`; [transaction.py L734–752](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L734-L752) `_validate_hsn_codes`

**Tests cited** `TestPurchaseInvoice.test_validate_hsn_code_for_overseas`

---

<a id="i-txn-130"></a>

### I-TXN-130 · Classify purchase credit

`state` · trigger `validate` · applies to Purchase Invoice · India-specific · confidence high

Clear `itc_classification` for an exclusion. Otherwise use the first applicable class in order Import Of Goods, Import Of Service, ITC on Reverse Charge, Input Service Distributor for that supplier category and All Other ITC. The goods test takes priority in mixed imports. For the goods and service tests see [I-TXN-099](/kb/rules/i-txn-1/#i-txn-099).

**Conditions**

- The invoice passed shared validation.

**Evidence** [purchase_invoice.py L178–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L178-L192) `set_itc_classification`; [__init__.py L93–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L93-L93) `<module>`; [__init__.py L612–629](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L612-L629) `<module>`

**Tests cited** `TestPurchaseInvoice.test_itc_classification`, `TestPurchaseInvoice.test_oidar_supplier_itc_classification`, `TestPurchaseInvoice.test_service_and_goods_import_invoice_itc_classification`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-131"></a>

### I-TXN-131 · Toggle customs document availability

`state` · trigger `validate` · applies to Purchase Invoice · India-specific · confidence high

Enable `is_boe_applicable` exactly for Import Of Goods with no tax type in `TAX_TYPES`. Even a zero-rate recognized row prevents the flag. Only a transition writes the flag and shows a blue availability notice.

**Conditions**

- The classification has been calculated.

**Evidence** [purchase_invoice.py L140–156](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L140-L156) `set_boe_applicability`; [__init__.py L1778–1779](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1778-L1779) `<module>`

**Tests cited** `TestPurchaseInvoice.test_boe_applicability_auto_set_without_gst_taxes`, `TestPurchaseInvoice.test_boe_applicability_auto_set_with_gst_taxes`, `TestPurchaseInvoice.test_sez_goods_import_with_zero_gst_rates`, `TestPurchaseInvoice.test_boe_applicability_auto_uncheck_when_not_import_of_goods`

---

<a id="i-txn-132"></a>

### I-TXN-132 · Track customs quantity

`state` · trigger `validate, onload` · applies to Purchase Invoice · India-specific · confidence high

Set each `pending_boe_qty` to the signed item quantity when applicable and zero otherwise. On eligible form loads expose `has_pending_boe_qty` when any pending quantity is strictly positive, otherwise expose false.

**Conditions**

- Validation resets quantities. Load checks pending work only for submitted applicable invoices.

**Evidence** [purchase_invoice.py L135–137](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L135-L137) `set_pending_boe_qty`; [purchase_invoice.py L41–46](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L41-L46) `onload`

**Tests cited** `TestPurchaseInvoice.test_boe_applicability_auto_set_without_gst_taxes`, `TestPurchaseInvoice.test_boe_applicability_auto_uncheck_when_not_import_of_goods`

---

<a id="i-txn-133"></a>

### I-TXN-133 · Identify distributor purchases

`state` · trigger `validate` · applies to Purchase Invoice · India-specific · confidence high

Always clear `is_isd_applicable` first. Enable it only for an eligible purchase whose billing address category is Input Service Distributor. This test uses the receiving address. Reverse charge or exclusion stops processing after the reset and before the address lookup.

**Conditions**

- The purchase reaches distributor classification after shared validation continues under [I-TXN-128](/kb/rules/i-txn-2/#i-txn-128).

**Evidence** [purchase_invoice.py L159–167](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L159-L167) `set_is_isd_applicable`; [__init__.py L93–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L93-L93) `<module>`; [purchase_invoice.py L68–79](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L68-L79) `validate`

---

<a id="i-txn-134"></a>

### I-TXN-134 · Advise on distributor credit

`validation` · trigger `validate` · applies to Purchase Invoice · India-specific · confidence high

For a new distributor supplier invoice direct the user to an ISD Recipient Invoice for credit. Independently, when `is_isd_applicable` is true list indices, names and codes of coded items outside the 99 service prefix even at zero quantity. Both notices are orange and neither blocks saving.

**Conditions**

- A new purchase has a distributor supplier or the receiving distributor flag is active.

**Evidence** [purchase_invoice.py L195–208](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L195-L208) `notify_isd_invoice_creation`; [purchase_invoice.py L211–231](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L211-L231) `notify_goods_in_isd_invoice`; [__init__.py L93–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L93-L93) `<module>`; [__init__.py L1530–1530](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1530-L1530) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-135"></a>

### I-TXN-135 · Disallow reverse charge on imported goods

`validation` · trigger `validate` · applies to Purchase Invoice · India-specific · confidence high

Reject a reverse charge selection on that class. This check does not reject imported services.

**Conditions**

- The credit class is Import Of Goods.

**Refused when**

- The user must remove reverse charge for imported goods.

**Evidence** [purchase_invoice.py L382–386](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L382-L386) `validate_reverse_charge`

**Tests cited** `TestPurchaseInvoice.test_itc_classification`

---

<a id="i-txn-136"></a>

### I-TXN-136 · Require supplier bill number

`validation` · trigger `validate` · applies to Purchase Invoice · India-specific · confidence high

Require a populated `bill_no`. A generated draft with mandatory checks suppressed can omit it, but submission loses that exemption. The setting defaults on and the draft exemption tests only status and flag, regardless of origin.

**Conditions**

- The setting is active, the supplier category is not Unregistered and the invoice is not a draft with `ignore_mandatory`.

**Settings**

- GST Settings `require_supplier_invoice_no` activates this check.

**Refused when**

- An absent supplier number under these conditions blocks saving as mandatory.

**Evidence** [purchase_invoice.py L234–247](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L234-L247) `validate_supplier_invoice_number`; [gst_settings.json L412–417](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L412-L417) `<module>`

**Tests cited** `TestPurchaseInvoice.test_bill_no_required_on_submit_of_generated_draft`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-137"></a>

### I-TXN-137 · Compare imported inward record

`calculation` · trigger `validate` · applies to Purchase Invoice · India-specific · confidence high

Compare the company, both company and supplier GSTINs, bill number, bill date, reverse charge and place exactly. Compare the summed item taxable values rounded at inward taxable value precision. Compare ordinary GST components at inward integrated-tax precision, folding quantity cess into cess. Display all differences with inward values without blocking. A full match produces a green alert only on submit. Use the metadata resolution in [I-TXN-103](/kb/rules/i-txn-1/#i-txn-103) without the final component fallback. Apply [I-TXN-289](/kb/rules/i-txn-3/#i-txn-289) to each discounted tax input without precision and to the sums with precision. The inward comparison values are left untouched.

**Conditions**

- The invoice carries an `_inward_supply` record.

**Edge cases**

- The component helper explicitly returns zero if both inputs are absent.
- The exact comparison has no tolerance, and a tax value missing from the inward record differs from a computed zero, so it is listed as a mismatch.

**Formula**

Component = sum of numeric `base_tax_amount_after_discount_amount` for matching `gst_tax_type`, adding `cess_non_advol` before rounding cess.

**Evidence** [purchase_invoice.py L273–328](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L273-L328) `validate_with_inward_supply`; [purchase_invoice.py L331–337](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L331-L337) `get_tax_amount`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`; [meta.py L940–954](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L940-L954) `<module>`

---

<a id="i-txn-138"></a>

### I-TXN-138 · Default the input credit claim period

`state` · trigger `validate` · applies to Purchase Invoice · India-specific · confidence high

An exclusion clears `itc_claim_period` to null and ends period handling. Otherwise preserve an existing period, including Deferred, or use posting month and year as two then four digits. This call supplies no matching or action data and does not advance past a filed month. Validate the result.

**Conditions**

- A purchase reaches period handling.

**Evidence** [purchase_invoice.py L82–83](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L82-L83) `validate`; [itc_claim.py L34–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L34-L48) `<module>`; [itc_claim.py L155–156](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L155-L156) `<module>`; [itc_claim.py L281–288](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L281-L288) `<module>`

**Tests cited** `TestPurchaseInvoice.test_itc_claim_period_for_unregistered_rcm`, `TestPurchaseInvoice.test_itc_claim_period_deferred`, `TestITCClaim.test_calc_default_is_posting_period_even_if_filed`

---

<a id="i-txn-139"></a>

### I-TXN-139 · Validate claim changes and warn on filing

`validation` · trigger `validate, before_update_after_submit` · applies to Purchase Invoice · India-specific · confidence high

On submitted edits synchronize address fields first. Skip period revalidation when bypassed, unchanged or lacking the prior snapshot. Require the period under normal mandatory rules and accept Deferred or a valid two-digit month followed by four year digits. For a Filed GSTR3B log matching company registration and period show an orange navigable warning only. Empty and Deferred periods skip the log query. Use the first log matching registration, return type and period without a separate sort. Compare its filing status after selection. A suppressed missing period skips the format refusal too.

**Conditions**

- Normal period validation is requested or a submitted purchase passes GST checks and its period changed from a previous snapshot.
- A normal excluded invoice clears its period under [I-TXN-138](/kb/rules/i-txn-2/#i-txn-138) before the format check.

**Refused when**

- Missing required period fails the mandatory check unless suppressed.
- A populated invalid period blocks saving and requests month then year.

**Evidence** [purchase_invoice.py L104–110](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L104-L110) `before_update_after_submit`; [purchase_invoice.py L82–82](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L82-L82) `validate`; [itc_claim.py L200–205](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L200-L205) `<module>`; [itc_claim.py L232–238](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L232-L238) `<module>`; [itc_claim.py L291–319](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L291-L319) `<module>`

**Tests cited** `TestPurchaseInvoice.test_itc_claim_period_invalid_format`, `TestPurchaseInvoice.test_itc_claim_period_change_unfiled_to_unfiled`, `TestPurchaseInvoice.test_itc_claim_period_change_deferred_to_unfiled`, `TestPurchaseInvoice.test_itc_claim_period_change_to_filed_period_warns`, `TestPurchaseInvoice.test_itc_claim_period_unchanged_update_after_submit_allowed_even_if_filed`, `TestPurchaseInvoice.test_submit_warns_if_draft_period_gets_filed_before_submit`

---

<a id="i-txn-140"></a>

### I-TXN-140 · Initialize reconciliation

`state` · trigger `validate` · applies to Purchase Invoice · India-specific · confidence high

Set `reconciliation_status` to Unreconciled for an in-scope supplier with a nonempty GSTIN and category outside Registered Composition, Unregistered and Overseas. Set Not Applicable otherwise. Only empty text and null are treated as absent supplier registrations in this predicate.

**Conditions**

- Shared purchase validation succeeded.

**Evidence** [purchase_invoice.py L126–132](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L126-L132) `set_reconciliation_status`; [purchase_invoice.py L170–175](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L170-L175) `is_b2b_invoice`

---

<a id="i-txn-141"></a>

### I-TXN-141 · Release linked inward supply

`state` · trigger `on_cancel` · applies to Purchase Invoice · India-specific · confidence high

For GST Inward Supply records linked by that document type and name blank `match_status`, `link_name` and `link_doctype` and reset action to No Action. Other links remain intact.

**Conditions**

- A Purchase Invoice is cancelled.

**Evidence** [purchase_invoice.py L113–123](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L113-L123) `on_cancel`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-txn-142"></a>

### I-TXN-142 · Determine credit restriction reason

`state` · trigger `validate, called-by:resolve_ineligibility_reason, PurchaseReceipt.is_eligibility_restricted_due_to_pos` · applies to Purchase Invoice, Purchase Receipt · India-specific · confidence high

Return empty text if any prerequisite fails. An item marked `is_ineligible_for_itc` gives a section 17(5) reason. Override that with the place restriction when the first two place characters differ from company registration except at 96-Other Countries or 97-Other Territory. Store the reason on invoices. During validation both invoice and receipt show an orange alert only for a nonempty reason after shared validation succeeds. A Purchase Receipt does not store the reason here. `resolve_ineligibility_reason` recomputes it as a virtual value.

**Conditions**

- The document is in scope, GST checks are active and `company_gstin`, `place_of_supply` and `gst_category` are present.
- An invoice or receipt runs the alert only after shared validation continues.

**Evidence** [purchase_invoice.py L340–342](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L340-L342) `set_ineligibility_reason`; [purchase_invoice.py L345–353](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L345-L353) `show_ineligibility_alert`; [purchase_invoice.py L356–379](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L356-L379) `get_ineligibility_reason`; [purchase_receipt.py L50–54](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_receipt.py#L50-L54) `validate`; [virtual_fields.py L44–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/virtual_fields.py#L44-L45) `resolve_ineligibility_reason`

**Tests cited** `TestIneligibleITC.test_purchase_invoice_with_update_stock`, `TestIneligibleITC.test_purchase_invoice_with_ineligible_pos`, `TestIneligibleITC.test_purchase_receipt_and_then_purchase_invoice_for_ineligible_pos`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-143"></a>

### I-TXN-143 · Refresh buying valuation

`integration` · trigger `before_save, before_submit` · applies to Purchase Invoice, Purchase Receipt · India-specific · confidence high

Before save and again before submission invoke the document’s valuation method. Other types do not pass this adapter. Compute the underlying rate under [I-TXN-292](/kb/rules/i-txn-3/#i-txn-292) through [I-TXN-294](/kb/rules/i-txn-3/#i-txn-294) before applying the regional increment. The adapter itself does not test registration, opening or tax status.

**Conditions**

- The document is Purchase Invoice or Purchase Receipt.

**Porting notes**

- The buying controller calls the regional valuation override during its own processing.

**Evidence** [transaction.py L1905–1907](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1905-L1907) `update_valuation_rate`; [hooks.py L225–227](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L225-L227) `<module>`; [hooks.py L255–257](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L255-L257) `<module>`; [buying_controller.py L985–989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L985-L989) `<module>`

**Tests cited** `TestIneligibleITC.test_purchase_invoice_with_update_stock`, `TestIneligibleITC.test_purchase_receipt_and_then_purchase_invoice`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-144"></a>

### I-TXN-144 · Dispatch regional credit adjustments

`state` · trigger `called-by:update_valuation_rate, update_regional_gl_entries` · applies to Purchase Invoice, Purchase Receipt, Bill of Entry · India-specific · confidence high

Select the invoice, receipt or customs handler for valuation or ledger processing. Preserve the incoming ledger list even when skipped. Use the document cost center then company default, conversion rate or one, and swap debit and credit roles on returns. Perpetual inventory defaults on. The buying valuation hook runs after normal rates. The invoice ledger hook precedes merging, the receipt hook precedes ledger processing and the customs document calls both adapters directly during validation and submission respectively.

**Conditions**

- The document is mapped, registered Indian and `is_opening` differs from Yes.
- Valuation reaches the adapter from the buying valuation step of Purchase Invoice and Purchase Receipt (during their validation, again before save and before submit under [I-TXN-143](/kb/rules/i-txn-2/#i-txn-143), and whenever ERPNext recomputes valuation, for example for a landed cost voucher or reposting) and from Bill of Entry validation.
- Receipt ledger entries are only built when the receipt has stock items under perpetual inventory, a fixed asset row, or provisional accounting for non-stock items; otherwise no ledger adjustment happens.

**Settings**

- Company `enable_perpetual_inventory` controls stock recognition.

**Edge cases**

- A Bill of Entry has no `conversion_rate`, so 1 is used. Cancellation does not call either adapter.
- ERPNext recomputes each valuation rate from the row amounts before the adapter runs, so repeating the pass does not accumulate the increase.

**Evidence** [ineligible_itc.py L490–494](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L490-L494) `<module>`; [ineligible_itc.py L497–502](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L497-L502) `update_valuation_rate`; [ineligible_itc.py L505–512](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L505-L512) `update_regional_gl_entries`; [ineligible_itc.py L21–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L21-L30) `IneligibleITC.__init__`; [hooks.py L389–391](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L389-L391) `<module>`; [hooks.py L395–400](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L395-L400) `<module>`; [company.json L494–499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L494-L499) `<module>`; [buying_controller.py L985–989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L985-L989) `<module>`; [purchase_invoice.py L1114–1125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1114-L1125) `<module>`; [purchase_receipt.py L463–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L463-L473) `<module>`; [bill_of_entry.py L73–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L73-L85) `<module>`; [buying_controller.py L96–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L96-L98) `<module>`; [buying_controller.py L980–989](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/buying_controller.py#L980-L989) `<module>`; [landed_cost_voucher.py L521–521](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/landed_cost_voucher/landed_cost_voucher.py#L521-L521) `<module>`; [stock_controller.py L386–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L386-L396) `<module>`

**Tests cited** `TestIneligibleITC.test_purchase_invoice_with_update_stock`, `TestIneligibleITC.test_purchase_invoice_with_update_stock_for_non_perpetual`, `TestIneligibleITC.test_purchase_returns_with_update_stock`, `TestIneligibleITC.test_purchase_invoice_with_bill_of_entry`

---

<a id="i-txn-145"></a>

### I-TXN-145 · Mark restricted rows

`state` · trigger `called-by:update_valuation_rate, update_regional_gl_entries, update_landed_cost_voucher_for_gst_expense` · applies to Purchase Invoice, Purchase Receipt, Bill of Entry · India-specific · confidence high

Reset the document marker and index typed tax rows by type, last account winning. Use the invoice’s stored place restriction, recompute it for receipts and never apply it on customs entries. Compute selected rows’ taxes. Any nonzero result activates the document marker. Mark stock only for perpetual inventory and membership in the document’s cached stock items. Repeat this selection independently for valuation and ledger preparation. Landed cost preparation also invokes customs valuation directly without the regional adapter guard. Clear the document flag even with no typed rows, then stop if the map is empty. Apply [I-TXN-142](/kb/rules/i-txn-2/#i-txn-142) for receipts. For stock membership query Item by distinct document codes and `is_stock_item` equal to one, caching names and skipping an empty collection. If any row activates the document, the subsequent loop can also consume stale nonzero amounts on skipped rows.

**Conditions**

- The regional paths require [I-TXN-144](/kb/rules/i-txn-2/#i-txn-144) or the direct customs landed cost path runs. Recompute a row only with a nonempty type map and either the place restriction or explicit item ineligibility.

**Edge cases**

- The pass resets the document marker but does not explicitly clear previously computed flags on skipped items.
- On an invoice the valuation pass made inside ERPNext validation reads the `ineligibility_reason` stored by the previous save, because the invoice validation hook sets it afterwards; the repeated valuation before save and before submit ([I-TXN-143](/kb/rules/i-txn-2/#i-txn-143)) uses the current value.
- When a place restriction applies it replaces the section 17(5) reason, and then every row is restricted, not only rows marked ineligible.

**Evidence** [ineligible_itc.py L87–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L87-L111) `IneligibleITC.update_item_ineligibility`; [ineligible_itc.py L348–349](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L348-L349) `IneligibleITC.is_eligibility_restricted_due_to_pos`; [ineligible_itc.py L353–354](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L353-L354) `PurchaseReceipt.is_eligibility_restricted_due_to_pos`; [ineligible_itc.py L486–487](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L486-L487) `BillOfEntry.is_eligibility_restricted_due_to_pos`; [ineligible_itc.py L39–40](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L39-L40) `IneligibleITC.stock_items`; [ineligible_itc.py L42–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L42-L53) `IneligibleITC.update_valuation_rate`; [ineligible_itc.py L66–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L66-L72) `IneligibleITC.update_gl_entries`; [ineligible_itc.py L458–460](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L458-L460) `BillOfEntry.update_landed_cost_voucher`; [ineligible_itc.py L515–516](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L515-L516) `update_landed_cost_voucher_for_gst_expense`; [ineligible_itc.py L497–502](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L497-L502) `update_valuation_rate`; [ineligible_itc.py L505–512](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L505-L512) `update_regional_gl_entries`; [accounts_controller.py L2784–2792](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2784-L2792) `<module>`; [bill_of_entry.py L379–390](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L379-L390) `<module>`; [ineligible_itc.py L54–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L54-L64) `IneligibleITC.update_valuation_rate`; [ineligible_itc.py L81–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L81-L85) `IneligibleITC.update_gl_entries`; [ineligible_itc.py L21–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L21-L30) `IneligibleITC.__init__`; [purchase_invoice.py L373–377](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L373-L377) `get_ineligibility_reason`; [purchase_invoice.py L73–73](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L73-L73) `validate`; [hooks.py L225–227](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L225-L227) `<module>`; [purchase_invoice.py L368–371](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L368-L371) `get_ineligibility_reason`

**Tests cited** `TestIneligibleITC.test_purchase_invoice_with_update_stock`, `TestIneligibleITC.test_purchase_invoice_with_ineligible_pos`, `TestIneligibleITC.test_purchase_receipt_and_then_purchase_invoice_for_ineligible_pos`, `TestIneligibleITC.test_purchase_receipt_and_then_purchase_invoice_for_non_perpetual_stock`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="i-txn-146"></a>

### I-TXN-146 · Accumulate restricted input by head

`calculation` · trigger `called-by:update_valuation_rate, update_regional_gl_entries, update_landed_cost_voucher_for_gst_expense` · applies to Purchase Invoice, Purchase Receipt, Bill of Entry · India-specific · confidence high

For each ordinary component take the absolute numeric item amount and skip zero. Sum by mapped account into `_ineligible_taxes` and store the combined `_ineligible_tax_amount`. Exclude reverse charge and refund suffixes. Repeat this selection independently for valuation and ledger preparation. Landed cost preparation also invokes customs valuation directly without the regional adapter guard. Apply [I-TXN-289](/kb/rules/i-txn-3/#i-txn-289) without precision, counting missing or invalid amounts as zero. Replace both row values even when the map is empty and the total zero.

**Conditions**

- [I-TXN-145](/kb/rules/i-txn-2/#i-txn-145) selects an item because a typed tax map exists and either place or item restrictions apply.

**Edge cases**

- A nonzero component without a map entry can produce a null account key.
- The amounts are used unchanged as company-currency ledger amounts. Negative row amounts on returns become positive here, and the sign is applied later by each consumer.

**Formula**

Restricted amount = sum of absolute central, state, integrated and both cess amounts.

**Evidence** [ineligible_itc.py L298–326](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L298-L326) `IneligibleITC.update_ineligible_taxes`; [__init__.py L15–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L29) `<module>`; [ineligible_itc.py L42–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L42-L53) `IneligibleITC.update_valuation_rate`; [ineligible_itc.py L66–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L66-L72) `IneligibleITC.update_gl_entries`; [ineligible_itc.py L87–105](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L87-L105) `IneligibleITC.update_item_ineligibility`; [ineligible_itc.py L458–460](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L458-L460) `BillOfEntry.update_landed_cost_voucher`; [ineligible_itc.py L515–516](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L515-L516) `update_landed_cost_voucher_for_gst_expense`; [ineligible_itc.py L497–502](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L497-L502) `update_valuation_rate`; [ineligible_itc.py L505–512](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L505-L512) `update_regional_gl_entries`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `<module>`

**Tests cited** `TestIneligibleITC.test_purchase_invoice_with_update_stock`, `TestIneligibleITC.test_purchase_invoice_with_ineligible_pos`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="i-txn-147"></a>

### I-TXN-147 · Capitalize restricted GST

`calculation` · trigger `called-by:update_valuation_rate` · applies to Purchase Invoice, Purchase Receipt · India-specific · confidence high

Receipt and invoice handlers first set per-item remarks from document remarks or an asset or stock accounting description. For qualifying items increase the valuation rate by signed restricted tax per stock unit without rounding. Returns negate the numerator. Expense rows do not change valuation. Remarks are written to every row before selection, even if none qualifies. The per-unit calculation requires the document marker and nonzero row amount from [I-TXN-145](/kb/rules/i-txn-2/#i-txn-145).

**Conditions**

- A registered nonopening purchase invoice or receipt reaches valuation. Only marked stock or fixed asset rows with nonzero restricted amounts on an activated document receive rate changes.
- A stock row qualifies only under perpetual inventory (`_is_stock_item`); without it only fixed asset rows receive the increase.

**Edge cases**

- There is no zero stock quantity guard.
- The divisor is `stock_qty`, so a restricted row with zero `stock_qty` (for example a row that only has rejected quantity) fails on division by zero.
- The text of the remarks is Accounting Entry for Asset or for Stock when the document has no remarks of its own.

**Formula**

New `valuation_rate` = old `valuation_rate` plus signed restricted amount divided by `stock_qty`.

**Evidence** [ineligible_itc.py L42–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L42-L64) `IneligibleITC.update_valuation_rate`; [ineligible_itc.py L328–330](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L328-L330) `IneligibleITC.update_item_valuation_rate`; [ineligible_itc.py L356–362](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L356-L362) `PurchaseReceipt.update_valuation_rate`; [ineligible_itc.py L380–386](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L380-L386) `PurchaseInvoice.update_valuation_rate`; [ineligible_itc.py L110–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L110-L111) `IneligibleITC.update_item_ineligibility`

**Tests cited** `TestIneligibleITC.test_purchase_invoice_with_update_stock`, `TestIneligibleITC.test_purchase_invoice_with_update_stock_for_fractional_tax_per_unit`, `TestIneligibleITC.test_purchase_returns_with_update_stock`, `TestIneligibleITC.test_purchase_receipt_returns`

---

<a id="i-txn-148"></a>

### I-TXN-148 · Require the expense bridge account

`validation` · trigger `called-by:update_regional_gl_entries` · applies to Purchase Invoice, Purchase Receipt, Bill of Entry · India-specific · confidence high

Recompute ineligibility before posting. With no marked items leave the entries unchanged. Otherwise require the company expense account before dispatching each nonzero row to its document handler. On an activated document dispatch even receipt rows for which the handler ultimately creates no entry. The base handler alone performs no item posting.

**Conditions**

- Ledger preparation found at least one nonzero restricted item.

**Settings**

- Company `default_gst_expense_account` supplies the bridge.

**Refused when**

- An absent GST expense account blocks posting with a link to company setup.

**Edge cases**

- The account is required even when the restricted rows would produce no ledger leg, for example receipt rows that are neither marked stock nor fixed asset.

**Evidence** [ineligible_itc.py L66–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L66-L85) `IneligibleITC.update_gl_entries`; [ineligible_itc.py L113–114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L113-L114) `IneligibleITC.update_item_gl_entries`

**Tests cited** `TestRegionalOverrides.test_make_regional_gl_entries`, `TestRegionalOverrides.test_update_regional_gl_entries`

---

<a id="i-txn-149"></a>

### I-TXN-149 · Remove restricted credit from input

`posting` · trigger `called-by:update_regional_gl_entries` · applies to Purchase Invoice, Bill of Entry · India-specific · confidence high

For each restricted row of a Purchase Invoice or Bill of Entry, `reverse_input_taxes_entry` appends one debit to the company GST expense account for the whole restricted amount and one credit to each tax account for that account's share. All legs use the document cost center (or the company cost center), carry the amount as both the company-currency and account-currency value, and give the transaction-currency value as the amount divided by the conversion rate without rounding. On a return the sides are swapped. The legs carry no item, `against` or remarks of their own.

**Conditions**

- An invoice or customs item has a nonzero restricted amount.
- Regional processing requires an eligible voucher and restricted items as described in [I-TXN-144](/kb/rules/i-txn-2/#i-txn-144) and [I-TXN-145](/kb/rules/i-txn-2/#i-txn-145).

**Edge cases**

- For a Bill of Entry the ledger builder recomputes the transaction-currency values from the document currency and conversion rate, which gives the same figures; a Purchase Invoice keeps the supplied ones and merges similar entries afterwards.
- Stock and fixed asset rows of a Bill of Entry leave the amount in the GST expense account until a landed cost voucher moves it ([I-TXN-158](/kb/rules/i-txn-2/#i-txn-158)).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Company GST expense | Mapped input heads | Restricted base total against its component shares, transaction values divided by conversion rate or one. | The helper builds no separate cancellation rows. Returns swap sides. For voucher cancellation see I-TXN-269. |

**Evidence** [ineligible_itc.py L116–152](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L116-L152) `IneligibleITC.reverse_input_taxes_entry`; [ineligible_itc.py L21–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L21-L30) `IneligibleITC.__init__`; [ineligible_itc.py L388–392](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L388-L392) `PurchaseInvoice.update_item_gl_entries`; [ineligible_itc.py L452–456](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L452-L456) `BillOfEntry.update_item_gl_entries`; [accounts_controller.py L1769–1782](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1769-L1782) `<module>`; [purchase_invoice.py L1122–1124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L1122-L1124) `<module>`

**Tests cited** `TestIneligibleITC.test_purchase_invoice_with_update_stock`, `TestIneligibleITC.test_purchase_invoice_in_foreign_currency_for_asset_expense_account`, `TestIneligibleITC.test_purchase_returns_with_update_stock`, `TestIneligibleITC.test_purchase_invoice_with_bill_of_entry`

---

<a id="i-txn-150"></a>

### I-TXN-150 · Transfer GST expense to destination

`posting` · trigger `called-by:update_regional_gl_entries` · applies to Purchase Invoice, Purchase Receipt, Bill of Entry · India-specific · confidence high

First append a GST expense credit at the common cost center. Only when an additional debit is required and an expense destination resolves append the debit with item context, remarks, item cost center or common fallback and the handler’s against account, normally empty. A skipped debit does not remove the credit. Swap sides on returns.

**Conditions**

- The document handler requests a transfer for this item.
- Regional processing requires an eligible voucher and restricted items as described in [I-TXN-144](/kb/rules/i-txn-2/#i-txn-144) and [I-TXN-145](/kb/rules/i-txn-2/#i-txn-145).

**Edge cases**

- For a Purchase Receipt the ledger builder overwrites the supplied transaction-currency values with its own: the account-currency amount when the account is in the receipt currency, otherwise the company amount divided by the conversion rate.
- When the destination account cannot be determined (an empty item expense account) only the GST expense credit is appended and no error is raised here.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Resolved asset, stock or item expense when required | Company GST expense | Full restricted value in base and account currency, divided by conversion rate or one for transaction currency. | Returns swap sides. Cancellation is outside this builder. For voucher cancellation see I-TXN-269. |

**Evidence** [ineligible_itc.py L154–203](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L154-L203) `IneligibleITC.make_gst_expense_entry`; [ineligible_itc.py L21–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L21-L30) `IneligibleITC.__init__`; [ineligible_itc.py L332–333](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L332-L333) `IneligibleITC.is_debit_entry_required`; [ineligible_itc.py L295–296](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L295-L296) `IneligibleITC.get_against_account`; [accounts_controller.py L1769–1782](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1769-L1782) `<module>`; [accounts_controller.py L1821–1825](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1821-L1825) `<module>`

**Tests cited** `TestIneligibleITC.test_purchase_invoice_with_update_stock`, `TestIneligibleITC.test_purchase_invoice_in_foreign_currency_for_asset_expense_account`, `TestIneligibleITC.test_purchase_receipt_and_then_purchase_invoice`

---

<a id="i-txn-151"></a>

### I-TXN-151 · Resolve the capitalization destination

`defaulting` · trigger `called-by:update_regional_gl_entries` · applies to Purchase Invoice, Purchase Receipt, Bill of Entry · India-specific · confidence high

Fixed assets take the company and category fixed asset account or capital work in progress account when that category enables it. Replace the item expense account and call the asset updater. Otherwise marked stock with a warehouse mapping takes its account and all other rows use the item expense account. Read the category work-in-progress flag as an integer. Take one matching Asset Category Account for that parent category and company and fall back to the same field on Company. For warehouse resolution use [I-TXN-295](/kb/rules/i-txn-3/#i-txn-295).

**Conditions**

- The handler needs an item destination.
- Regional processing requires an eligible voucher and restricted items as described in [I-TXN-144](/kb/rules/i-txn-2/#i-txn-144) and [I-TXN-145](/kb/rules/i-txn-2/#i-txn-145).

**Refused when**

- If no asset account resolves without a category, request the account in Company.
- If a category exists but the account remains absent, request setup in that category or Company.

**Edge cases**

- The asset valuation update and the replacement of the row expense account happen only when this lookup runs, that is only when a destination debit or a stock adjustment is actually needed.
- No asset record is consulted for the account; only the asset category of the row and the company.

**Porting notes**

- Load the company warehouse map lazily and reuse it.

**Evidence** [ineligible_itc.py L281–293](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L281-L293) `IneligibleITC.get_item_expense_account`; [ineligible_itc.py L519–524](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L519-L524) `_get_asset_account`; [ineligible_itc.py L33–36](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L33-L36) `IneligibleITC.warehouse_account_map`; [asset.py L1587–1588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1587-L1588) `<module>`; [asset.py L1486–1509](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1486-L1509) `<module>`; [asset_category.py L204–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_category/asset_category.py#L204-L225) `<module>`

**Tests cited** `TestIneligibleITC.test_purchase_invoice_with_update_stock`, `TestIneligibleITC.test_purchase_receipt_and_then_purchase_invoice`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-txn-152"></a>

### I-TXN-152 · Persist asset valuation

`state` · trigger `called-by:update_regional_gl_entries` · applies to Purchase Invoice, Purchase Receipt, Bill of Entry · India-specific · confidence high

Match Asset by item code and the document name in the field obtained by normalizing the document type. Write numeric `valuation_rate` to both `purchase_amount` and `net_purchase_amount`. Bill of Entry overrides this operation to do nothing. The filtered write is independent of quantity and does not multiply the rate or round it again.

**Conditions**

- Destination selection invokes asset valuation for a fixed asset.
- Regional processing requires an eligible voucher and restricted items as described in [I-TXN-144](/kb/rules/i-txn-2/#i-txn-144) and [I-TXN-145](/kb/rules/i-txn-2/#i-txn-145).

**Edge cases**

- In practice the write happens for fixed asset rows of a Purchase Receipt, and of a stock-updating Purchase Invoice when perpetual inventory is off. A stock-updating invoice under perpetual inventory skips the destination lookup, and an invoice that does not update stock makes no transfer for assets, so neither writes the asset here.
- The value written is the rate per unit of the row, not the row total, and it applies to every Asset matching the item and source document. Cancellation does not restore the earlier value.

**Evidence** [ineligible_itc.py L335–346](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L335-L346) `IneligibleITC.update_asset_valuation_rate`; [ineligible_itc.py L449–450](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L449-L450) `BillOfEntry.update_asset_valuation_rate`; [ineligible_itc.py L178–181](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L178-L181) `IneligibleITC.make_gst_expense_entry`; [ineligible_itc.py L388–400](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L388-L400) `PurchaseInvoice.update_item_gl_entries`; [ineligible_itc.py L365–366](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L365-L366) `PurchaseReceipt.update_item_gl_entries`

**Tests cited** `TestIneligibleITC.test_purchase_invoice_with_update_stock`, `TestIneligibleITC.test_purchase_receipt_and_then_purchase_invoice`

---

<a id="i-txn-153"></a>

### I-TXN-153 · Choose invoice transfer legs

`state` · trigger `called-by:update_regional_gl_entries` · applies to Purchase Invoice · India-specific · confidence high

Transfer GST expense first when `update_stock` is set or the item is an expense. Fixed assets, marked stock and expense accounts rooted in Asset, Liability or Equity do not qualify as expenses. Skip the transfer debit only when updating stock under perpetual accounting for stock or fixed assets. Always remove the input credit afterward. An absent root also passes the expense test after the fixed asset and stock exclusions. A missing destination can still suppress the transfer debit under [I-TXN-150](/kb/rules/i-txn-2/#i-txn-150).

**Conditions**

- An ineligible invoice item reaches ledger processing.
- Regional processing requires an eligible voucher and restricted items as described in [I-TXN-144](/kb/rules/i-txn-2/#i-txn-144) and [I-TXN-145](/kb/rules/i-txn-2/#i-txn-145).

**Edge cases**

- Without perpetual inventory no row is marked stock, so on a stock-updating invoice the destination debit goes to the row expense account for stock rows.
- When `update_stock` is set the expense-account root is not looked up.

**Evidence** [ineligible_itc.py L388–392](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L388-L392) `PurchaseInvoice.update_item_gl_entries`; [ineligible_itc.py L394–400](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L394-L400) `PurchaseInvoice.is_debit_entry_required`; [ineligible_itc.py L402–420](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L402-L420) `PurchaseInvoice.is_expense_item`

**Tests cited** `TestIneligibleITC.test_purchase_invoice_with_update_stock`, `TestIneligibleITC.test_purchase_invoice_with_update_stock_for_non_perpetual`, `TestIneligibleITC.test_purchase_invoice_in_foreign_currency_for_asset_expense_account`, `TestIneligibleITC.test_purchase_receipt_and_then_purchase_invoice`, `TestIneligibleITC.test_purchase_receipt_and_then_purchase_invoice_for_non_perpetual_stock`, `TestIneligibleITC.test_purchase_receipt_and_then_purchase_invoice_for_provisional_expense`

---

<a id="i-txn-154"></a>

### I-TXN-154 · Choose receipt transfer legs

`posting` · trigger `called-by:update_regional_gl_entries` · applies to Purchase Receipt · India-specific · confidence high

Make the expense transfer with a debit against `asset_received_but_not_billed` for fixed assets or `stock_received_but_not_billed` for stock. Then reverse the stock adjustment for marked stock only. Other receipt items generate no legs here and the receipt does not reverse input accounts.

**Conditions**

- A restricted receipt row is marked stock or fixed asset.
- Regional posting requires [I-TXN-144](/kb/rules/i-txn-2/#i-txn-144), [I-TXN-145](/kb/rules/i-txn-2/#i-txn-145) and [I-TXN-148](/kb/rules/i-txn-2/#i-txn-148).

**Refused when**

- An empty `asset_received_but_not_billed` or `stock_received_but_not_billed` company default, when read for the against account of the debit, stops posting with a request to set it in the company.

**Edge cases**

- Without perpetual inventory no row is marked stock, so only fixed asset rows get legs and there is no stock adjustment.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Asset or stock destination | GST expense | Restricted amount using the transfer currency rules of I-TXN-150. | Return sides swap. This handler has no cancel branch. For voucher cancellation see I-TXN-269. |

**Evidence** [ineligible_itc.py L364–369](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L364-L369) `PurchaseReceipt.update_item_gl_entries`; [ineligible_itc.py L371–376](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L371-L376) `PurchaseReceipt.get_against_account`; [ineligible_itc.py L332–333](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L332-L333) `IneligibleITC.is_debit_entry_required`; [ineligible_itc.py L21–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L21-L30) `IneligibleITC.__init__`; [utils.py L1292–1302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1292-L1302) `<module>`; [ineligible_itc.py L110–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L110-L111) `IneligibleITC.update_item_ineligibility`

**Tests cited** `TestIneligibleITC.test_purchase_receipt_and_then_purchase_invoice`, `TestIneligibleITC.test_purchase_receipt_returns`, `TestIneligibleITC.test_purchase_receipt_and_then_purchase_invoice_for_non_perpetual_stock`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-155"></a>

### I-TXN-155 · Offset stock adjustment in receipt entries

`posting` · trigger `called-by:update_regional_gl_entries` · applies to Purchase Receipt · India-specific · confidence high

Find the first stock account row at the exact item cost center and subtract restricted tax from its debit, or append a stock credit if absent. Then add the amount to the first matching default expense debit at that center or append a debit against stock, falling back to stock received but not billed for the account. New rows use item or common center and item remarks. Swap debit and credit on returns.

**Conditions**

- A marked receipt stock row followed the transfer step.
- Regional processing requires an eligible voucher and restricted items as described in [I-TXN-144](/kb/rules/i-txn-2/#i-txn-144) and [I-TXN-145](/kb/rules/i-txn-2/#i-txn-145).

**Edge cases**

- The match requires the ledger row cost center to equal the row cost center exactly; a row without a cost center matches only ledger rows without one, and otherwise new fallback legs are appended at the common cost center.
- An existing row is reduced even below zero. The receipt then merges similar entries and moves a negative debit or credit to the other side.
- The changes made to existing rows are applied to the transaction-currency value as the amount divided by the conversion rate, without rounding.
- The appended fallback legs are built without passing the item row to `get_gl_dict`, so their accounting dimensions come from the document and not from the item, unlike the expense debit of `make_gst_expense_entry`, which passes the item. The appended stock leg also has no `against` account.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Default expense or stock received but not billed | Stock destination by debit reduction or credit | Absolute restricted tax in base and account currency, divided by conversion rate or one for transaction currency. | Returns reduce stock credit or add stock debit and increase expense credit. No cancellation branch exists. For voucher cancellation see I-TXN-269. |

**Evidence** [ineligible_itc.py L205–279](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L205-L279) `IneligibleITC.reverse_stock_adjustment_entry`; [ineligible_itc.py L21–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L21-L30) `IneligibleITC.__init__`; [purchase_receipt.py L471–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/purchase_receipt.py#L471-L473) `<module>`; [general_ledger.py L418–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L418-L424) `<module>`; [ineligible_itc.py L154–201](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L154-L201) `IneligibleITC.make_gst_expense_entry`; [accounts_controller.py L1729–1741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1729-L1741) `<module>`

**Tests cited** `TestIneligibleITC.test_purchase_receipt_and_then_purchase_invoice`, `TestIneligibleITC.test_purchase_receipt_returns`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-156"></a>

### I-TXN-156 · Prepare customs valuation

`calculation` · trigger `called-by:update_valuation_rate, update_landed_cost_voucher_for_gst_expense` · applies to Bill of Entry · India-specific · confidence high

Flag codes returned by the document asset lookup as fixed assets. Load expense accounts for items of all referenced purchase invoices and copy by `pi_detail` when found. Run the shared selection, replacing valuation on qualifying stock and assets with the full signed amount instead of adding a unit increment. Collect distinct codes, skip an empty collection and fetch cached Item names with `is_fixed_asset` equal to one. Existing flags and expense accounts remain on unmatched rows. This preparation runs before testing for typed taxes, including for landed cost.

**Conditions**

- Bill of Entry valuation is requested.

**Edge cases**

- A Bill of Entry row has no stored field for the valuation rate, the fixed asset mark or the expense account; these exist only on the loaded document. Submission posting relies on the values set by validation earlier in the same request.
- Rows without a restricted amount keep no valuation, so a later landed cost pass adds nothing for them.

**Formula**

Customs `valuation_rate` = restricted tax, negated for a return.

**Evidence** [ineligible_itc.py L424–444](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L424-L444) `BillOfEntry.update_valuation_rate`; [ineligible_itc.py L446–447](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L446-L447) `BillOfEntry.update_item_valuation_rate`; [ineligible_itc.py L42–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L42-L64) `IneligibleITC.update_valuation_rate`; [bill_of_entry.py L392–403](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L392-L403) `<module>`; [ineligible_itc.py L458–460](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L458-L460) `BillOfEntry.update_landed_cost_voucher`; [bill_of_entry.py L73–86](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L73-L86) `<module>`

**Tests cited** `TestIneligibleITC.test_purchase_invoice_with_bill_of_entry`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-157"></a>

### I-TXN-157 · Choose customs posting legs

`state` · trigger `called-by:update_regional_gl_entries` · applies to Bill of Entry · India-specific · confidence high

Make the expense transfer only for rows that are neither stock nor fixed assets. Reverse input taxes for every selected row afterward.

**Conditions**

- The customs item has restricted input credit.
- Regional processing requires an eligible voucher and restricted items as described in [I-TXN-144](/kb/rules/i-txn-2/#i-txn-144) and [I-TXN-145](/kb/rules/i-txn-2/#i-txn-145).

**Edge cases**

- For stock and fixed asset rows the GST expense debit stays in that account at submission; [I-TXN-158](/kb/rules/i-txn-2/#i-txn-158) moves it into cost through a landed cost voucher. Without perpetual inventory stock rows are not marked stock and are therefore kept in the row expense account immediately.

**Evidence** [ineligible_itc.py L452–456](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L452-L456) `BillOfEntry.update_item_gl_entries`; [ineligible_itc.py L110–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L110-L111) `IneligibleITC.update_item_ineligibility`

**Tests cited** `TestIneligibleITC.test_purchase_invoice_with_bill_of_entry`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-158"></a>

### I-TXN-158 · Add customs GST to landed cost

`calculation` · trigger `called-by:update_landed_cost_voucher_for_gst_expense` · applies to Bill of Entry, Landed Cost Voucher · India-specific · confidence high

Recalculate source valuations and index by row name. For each target `boe_detail` with a matching nonzero valuation add that valuation to `applicable_charges`. Only for a nonzero sum append one Customs Duty tax row using the company GST expense account. The direct customs handler bypasses the regional opening and registration gate. Each matching target takes the full value even on split receipts. The mapping caller sets initial duty and detail links before this pass under [I-TXN-296](/kb/rules/i-txn-3/#i-txn-296).

**Conditions**

- A customs source and landed cost target are supplied.

**Edge cases**

- Opposing charges may cancel in aggregate after individual rows have changed.
- The added tax row carries the fixed description Customs Duty, the same as the customs duty row already present.

**Formula**

Added charge total = sum of matching nonzero valuation rates over target rows.

**Evidence** [ineligible_itc.py L458–484](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L458-L484) `BillOfEntry.update_landed_cost_voucher`; [ineligible_itc.py L515–516](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/ineligible_itc.py#L515-L516) `update_landed_cost_voucher_for_gst_expense`; [bill_of_entry.py L632–654](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L632-L654) `<module>`

**Tests cited** `TestIneligibleITC.test_purchase_invoice_with_bill_of_entry`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-159"></a>

### I-TXN-159 · Enrich outstanding references

`integration` · trigger `api:india_compliance.gst_india.overrides.payment_entry.get_outstanding_reference_documents` · applies to Payment Entry · India-specific · confidence high

Pass the reference arguments and validation flag to the standard outstanding lookup under [I-TXN-302](/kb/rules/i-txn-3/#i-txn-302). Without Purchase Invoice results return unchanged. Otherwise query visible invoices by name and assign `reconciliation_status` to every returned voucher by number, default empty even on other types. The base lookup requires create access to Payment Entry and access to any supplied company. It checks party read rights for nonmembers when both party values exist, using type-level access for an ignored party link. It filters the assembled list to readable voucher type and name pairs with unrestricted page size. The status lookup parses the names and uses permission-filtered results in framework order. The status lookup uses [I-TXN-301](/kb/rules/i-txn-3/#i-txn-301) with creation descending by default.

**Conditions**

- The caller supplies reference arguments and an optional validate flag defaulting to false.

**Refused when**

- Missing payment creation, company or required party access blocks retrieval with a permission error.

**Porting notes**

- Type is not part of the final key and the list query has no explicit page size.

**Evidence** [payment_entry.py L26–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L26-L45) `get_outstanding_reference_documents`; [payment_entry.py L48–62](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L48-L62) `get_reconciliation_status_for_invoice_list`; [hooks.py L668–671](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L668-L671) `<module>`; [payment_entry.py L2511–2549](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L2511-L2549) `<module>`; [qb_query.py L26–41](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L26-L41) `<module>`; [qb_query.py L193–211](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L193-L211) `<module>`; [purchase_invoice.json L1789–1790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1789-L1790) `<module>`

---

<a id="i-txn-160"></a>

### I-TXN-160 · Expose invoice reconciliation map

`defaulting` · trigger `onload` · applies to Payment Entry · India-specific · confidence high

Collect Purchase Invoice reference names and return visible invoice names mapped to reconciliation status under `reconciliation_status_dict`. With references but no purchases the helper returns null. Without references no load value is added. The permission-aware status query and name matching follow [I-TXN-159](/kb/rules/i-txn-2/#i-txn-159).

**Conditions**

- Payment references exist.

**Evidence** [payment_entry.py L65–73](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L65-L73) `onload`; [payment_entry.py L48–62](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L48-L62) `get_reconciliation_status_for_invoice_list`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-txn-161"></a>

### I-TXN-161 · Validate advance GST by party

`validation` · trigger `validate` · applies to Payment Entry · India-specific · confidence high

For a Customer force `is_export_with_gst` on and run shared advance validation. Otherwise classify tax rows and test each recognized type for `tax_amount` unequal to zero. Payments without taxes bypass both paths. Shared validation is called even if no row has a recognized GST type. Its false return is ignored. For other parties a missing amount compares unequal to zero.

**Conditions**

- The payment has taxes.

**Refused when**

- A noncustomer advance with such a row is refused as a supplier advance carrying GST.

**Edge cases**

- For a party other than a customer the classification step blanks every tax type when the company is not Indian registered or the entry has `is_opening` Yes, so such a payment is never refused here.

**Evidence** [payment_entry.py L76–89](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L76-L89) `validate`; [payment_entry.py L20–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L20-L22) `<module>`; [transaction.py L292–300](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L292-L300) `set_gst_tax_type`; [transaction.py L2032–2033](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2032-L2033) `ignore_gst_validations`

**Tests cited** `TestAdvancePaymentEntry.test_receipt_from_oidar_party_without_gst_is_allowed`, `TestAdvancePaymentEntry.test_advance_from_oidar_party_with_gst_is_blocked`

---

<a id="i-txn-162"></a>

### I-TXN-162 · Apply filed-period restrictions to payments

`validation` · trigger `on_submit, before_cancel` · applies to Payment Entry · India-specific · confidence high

On the first recognized GST component with amount unequal to zero call the shared backdate gate for submit or cancel and stop scanning. Without such a component no filing check occurs. A missing amount compares unequal to zero. Cancellation applies to any party when taxes exist. Use [I-TXN-112](/kb/rules/i-txn-1/#i-txn-112) for the filing cutoff and exemptions.

**Conditions**

- A customer submits a payment or a taxed payment is about to be cancelled.

**Evidence** [payment_entry.py L92–95](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L92-L95) `on_submit`; [payment_entry.py L104–108](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L104-L108) `before_cancel`; [payment_entry.py L111–115](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L111-L115) `validate_backdated_transaction`

---

<a id="i-txn-163"></a>

### I-TXN-163 · Resolve payment customer address

`defaulting` · trigger `api:india_compliance.gst_india.overrides.payment_entry.update_party_details, client: party change on a customer Payment Entry` · applies to Payment Entry · India-specific · confidence high

When the party of a customer payment changes, the system picks the default address of the `Customer` (first enabled linked address, primary ones first, or empty) as `customer_address`, replacing any address sent. If there is one, the GSTIN of that address is taken as `billing_address_gstin` for the lookup. The reply contains `customer_address` first, followed by the result of the GST lookup with the place of supply recalculated; for a `Payment Entry` that lookup ends after the place of supply and returns no tax template. Customer GST details are looked up only when no address was found, and nothing is added when neither a company GSTIN nor an Indian registered company is present.

**Conditions**

- The browser calls it only when `party_type` is Customer, a party is set and no earlier update is running.
- The method itself performs no permission check.

**Edge cases**

- The address GSTIN is used for the lookup but is not itself part of the reply.
- Without an address the registration sent by the browser is left as it is in the input.

**Evidence** [payment_entry.py L118–142](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L118-L142) `update_party_details`; [address.py L143–160](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L143-L160) `<module>`; [payment_entry.js L132–147](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/payment_entry.js#L132-L147) `<module>`; [transaction.py L862–863](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L862-L863) `get_gst_details`; [transaction.py L876–906](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L876-L906) `get_gst_details`

**Tests cited** `TestPlaceOfSupply.test_pos_payment_entry_for_overseas_customer`

---

<a id="i-txn-164"></a>

### I-TXN-164 · Dispatch advance reversals

`automation` · trigger `on_submit, on_update_after_submit, called-by:add_regional_gl_entries` · applies to Payment Entry, Payment Entry Reference · India-specific · confidence high

On submit collect ledger adjustments in ordinary mode. On update after submission use `via_reconciliation`. Without taxes collect nothing. Process Sales Invoice and Journal Entry references in order, also supporting the regional ledger extension. Send only a nonempty new batch through normal ledger processing with merging and outstanding updates enabled. A processed batch with multiple rows creates payment ledger entries before general ledger persistence. The document submission hook reaches this step for all parties after any customer filing check. The regional extension also runs during core map construction before round-off, including cancellation, with reconciliation off by default.

**Conditions**

- Submission or update after submission reaches reversal processing.

**Refused when**

- A processed batch reduced to exactly one row is refused as an invalid ledger count.

**Evidence** [payment_entry.py L92–96](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L92-L96) `on_submit`; [payment_entry.py L99–101](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L99-L101) `on_update_after_submit`; [payment_entry.py L145–159](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L145-L159) `make_gst_revesal_entry_from_advance_payment`; [payment_entry.py L162–170](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L162-L170) `update_gl_for_advance_gst_reversal`; [general_ledger.py L30–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L30-L70) `<module>`; [hooks.py L401–403](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L401-L403) `<module>`; [payment_entry.py L1506–1525](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1506-L1525) `<module>`

**Tests cited** `TestAdvancePaymentEntry.test_advance_payment_entry`, `TestAdvancePaymentEntry.test_first_sales_then_payment_entry`, `TestAdvancePaymentEntry.test_preview_gl_entries`, `TestAdvancePaymentEntry.test_single_invoice_reconciled_in_parts`

---

<a id="i-txn-165"></a>

### I-TXN-165 · Group advance taxes by account

`calculation` · trigger `called-by:update_gl_for_advance_gst_reversal` · applies to Payment Entry, Payment Entry Reference · India-specific · confidence high

Sum `base_tax_amount` by matching head without sign changes. Absent configuration or no matches yields no reversal. Only when `unallocated_amount` is false and this index equals the last reference index use residual balancing. All other references use proportional allocation. Use every populated component across matching company settings rows. A zero sum still leaves the account in the mapping.

**Conditions**

- Payment tax heads match configured GST accounts for the company.

**Refused when**

- A missing company blocks the account query and requests company selection.

**Formula**

Account tax = sum of matching base tax amounts, including repeated heads.

**Evidence** [payment_entry.py L289–314](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L289-L314) `get_proportionate_taxes_for_reversal`; [__init__.py L898–917](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L898-L917) `<module>`; [__init__.py L15–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L21) `<module>`

**Tests cited** `TestAdvancePaymentEntry.test_advance_payment_entry`, `TestAdvancePaymentEntry.test_payment_entry_allocation_with_rounding_off`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-166"></a>

### I-TXN-166 · Prorate against the net paid base

`calculation` · trigger `called-by:get_proportionate_taxes_for_reversal` · applies to Payment Entry, Payment Entry Reference · India-specific · confidence high

Subtract all included taxes from `base_paid_amount`, counting Add positively and other included rows negatively. Convert `allocated_amount` at source rate for Receive, target rate for Pay or one otherwise, rounding to `base_paid_amount` precision. For nonadvance reference types default a null reference rate to one and set `exchange_gain_loss` to converted allocation minus allocation rounded at the reference rate. Advance types are the combined receivable and payable hook lists, initially Sales Order and Purchase Order. Both conversions use base paid precision and the numeric conversions and rounding in [I-TXN-289](/kb/rules/i-txn-3/#i-txn-289). The reference rate and gain or loss writes apply only outside those lists.

**Conditions**

- An ordinary allocation needs a reversal share.

**Formula**

Share per head = round(head tax times converted allocation divided by net paid base, `base_tax_amount` precision), or zero for a false base.

**Evidence** [payment_entry.py L317–319](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L317-L319) `get_taxable_base_amount`; [payment_entry.py L322–327](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L322-L327) `get_proportionate_tax`; [payment_entry.py L330–337](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L330-L337) `get_proportionate_taxes_for_row`; [payment_entry.py L1237–1276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1237-L1276) `<module>`; [payment_entry.py L1402–1413](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1402-L1413) `<module>`; [utils.py L2808–2817](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2817) `<module>`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`

**Tests cited** `TestAdvancePaymentEntry.test_payment_entry_allocation_with_rounding_off`, `TestPaymentReconciliationMatrix.test_incl_payment_excl_invoice_via_reconcile_tool`, `TestMultiCurrencyReconciliation.test_fx_excl_payment_via_reconcile_tool`, `TestMultiCurrencyReconciliation.test_fx_invoice_booked_at_a_different_rate`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-167"></a>

### I-TXN-167 · Balance the last fully allocated reference

`calculation` · trigger `called-by:get_proportionate_taxes_for_reversal` · applies to Payment Entry, Payment Entry Reference · India-specific · confidence high

For each head start with its original tax and subtract individually rounded proportional shares for every reference with a different row name. Include other reference types in that subtraction. Do not round the remainder again. Recompute each other row’s converted amount as in [I-TXN-166](/kb/rules/i-txn-2/#i-txn-166) for every head, including the reference field writes.

**Conditions**

- No unallocated balance remains and this is the last indexed reference.

**Edge cases**

- When the net base is zero the other shares vanish, leaving the original tax.
- Only Sales Invoice and Journal Entry rows are ever processed, while the residual goes to the row whose index matches the last reference. If another reference type sits last, no processed row receives the residual and every share is rounded independently.

**Formula**

Last share = original head tax minus sum of other shares at `base_tax_amount` precision.

**Evidence** [payment_entry.py L340–355](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L340-L355) `balance_taxes`; [payment_entry.py L311–314](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L311-L314) `get_proportionate_taxes_for_reversal`; [payment_entry.py L322–327](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L322-L327) `get_proportionate_tax`; [payment_entry.py L317–319](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L317-L319) `get_taxable_base_amount`; [payment_entry.py L166–170](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L166-L170) `update_gl_for_advance_gst_reversal`

**Tests cited** `TestAdvancePaymentEntry.test_payment_entry_allocation_with_rounding_off`, `TestAdvancePaymentEntry.test_single_invoice_reconciled_in_parts`, `TestMultiCurrencyReconciliation.test_fx_three_invoices_against_one_advance`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-txn-168"></a>

### I-TXN-168 · Date and convert advance adjustments

`calculation` · trigger `called-by:update_gl_for_advance_gst_reversal` · applies to Payment Entry, Payment Entry Reference · India-specific · confidence high

Use the later payment or voucher posting date, taking the voucher value on equality. Attach `voucher_detail_no` and remarks identifying payment and reference. Use the source exchange rate for receipts or target otherwise, default one if false. Convert the rate under [I-TXN-289](/kb/rules/i-txn-3/#i-txn-289) before the unit fallback. Resolve metadata precision as in [I-TXN-103](/kb/rules/i-txn-1/#i-txn-103) without the component-specific final fallback.

**Conditions**

- The reference produced a nonempty tax mapping.

**Formula**

Party currency tax = round(sum of base shares divided by exchange rate, `allocated_amount` field precision for `party_account_currency`).

**Evidence** [payment_entry.py L173–205](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L173-L205) `_get_gl_for_advance_gst_reversal`; [payment_entry.py L1960–1961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1960-L1961) `<module>`; [meta.py L940–954](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L940-L954) `<module>`

**Tests cited** `TestMultiCurrencyReconciliation.test_fx_excl_payment_via_reconcile_tool`, `TestMultiCurrencyReconciliation.test_fx_invoice_booked_at_a_different_rate`, `TestMultiCurrencyReconciliation.test_fx_invoice_at_a_higher_rate`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-txn-169"></a>

### I-TXN-169 · Repair a delinked advance adjustment

`posting` · trigger `called-by:update_gl_for_advance_gst_reversal` · applies to Payment Entry, Payment Entry Reference · India-specific · confidence medium

When a Payment Ledger Entry also matches with delinked zero do nothing. Otherwise recreate payment ledger impact from the reference account credit alone, enabling advance adjustment and disabling cancellation and outstanding update. Neither case builds fresh GL rows.

**Conditions**

- A GL Entry matches posting date, voucher detail and remarks.

**Porting notes**

- The existence probes do not lock or filter cancelled general ledger rows.
- The source queries use the posting date, detail key and generated remarks. Reproduce equivalent stable matching if user-visible text is localized.

**Open questions**

- Which integration guarantees prevent simultaneous attempts from recreating the same payment link?

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | No separate debit in this repair | Reference account for the party | Existing tax reversal credit in base and translated account currency. | This operation restores a missing payment link only. |

**Evidence** [payment_entry.py L200–230](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L200-L230) `_get_gl_for_advance_gst_reversal`

**Tests cited** `TestAdvancePaymentEntry.test_advance_payment_entry`, `TestAdvancePaymentEntry.test_single_invoice_reconciled_in_parts`

---

<a id="i-txn-170"></a>

### I-TXN-170 · Guard reference outstanding

`validation` · trigger `called-by:update_gl_for_advance_gst_reversal` · applies to Payment Entry, Payment Entry Reference · India-specific · confidence high

If `outstanding_amount` is null resolve reference details by type, name, party currency, type and party without adding allocation back. Otherwise add `allocated_amount` back only in reconciliation mode. Compare the allocation plus converted GST against that outstanding in party currency. Excess up to and including one is allowed. Fallback requires read access to the reference. Take the Sales Invoice outstanding directly. For a submitted Journal Entry sum linked Payment Ledger Entry `amount_in_account_currency` by matching `against_voucher_no`, party type and party with `delinked` zero. Convert the returned outstanding numerically, making null or an unsubmitted journal’s unset value zero.

**Conditions**

- No matching prior GL exists.

**Refused when**

- An excess strictly above one blocks posting and reports outstanding, gross allocation, currency and target.
- A missing reference read permission blocks the fallback lookup.

**Evidence** [payment_entry.py L232–266](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L232-L266) `_get_gl_for_advance_gst_reversal`; [payment_entry.py L3076–3100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3076-L3100) `<module>`; [payment_entry.py L3140–3144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3140-L3144) `<module>`; [payment_entry.py L3153–3167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3153-L3167) `<module>`; [payment_entry.py L3043–3058](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3043-L3058) `<module>`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `<module>`

**Tests cited** `TestAdvancePaymentEntry.test_over_allocated_advance_payment_raises`, `TestMultiCurrencyReconciliation.test_fx_over_allocated_advance_payment_raises`, `TestMultiCurrencyReconciliation.test_fx_invoice_booked_at_a_different_rate`

---

<a id="i-txn-171"></a>

### I-TXN-171 · Post reference GST reversal

`posting` · trigger `called-by:update_gl_for_advance_gst_reversal` · applies to Payment Entry, Payment Entry Reference · India-specific · confidence high

Credit the reference account for the party against the referenced voucher. Follow with one debit per tax head against the payment, using the same detail, date and explanatory reference. The debit account currency amount equals the base share.

**Conditions**

- The adjustment is new and passes the outstanding check.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | GST heads from the advance | Reference receivable account | Sum of base shares, translated on the party leg per I-TXN-168. | Invoice cancellation and unreconciliation use reference-specific partial reversal. For payment cancellation see I-TXN-270. |

**Evidence** [payment_entry.py L200–220](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L200-L220) `_get_gl_for_advance_gst_reversal`; [payment_entry.py L268–286](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L268-L286) `_get_gl_for_advance_gst_reversal`

**Tests cited** `TestAdvancePaymentEntry.test_advance_payment_entry`, `TestAdvancePaymentEntry.test_advance_payment_entry_with_returns`, `TestAdvancePaymentEntry.test_first_sales_then_payment_entry`, `TestAdvancePaymentEntry.test_advance_payment_entry_with_seperate_account`, `TestMultiCurrencyReconciliation.test_fx_excl_payment_via_reconcile_tool`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-172"></a>

### I-TXN-172 · Summarize booked and reversed advance tax

`calculation` · trigger `called-by:get_advance_payment_entries_for_regional, adjust_allocations_for_taxes_in_payment_reconciliation, set_and_validate_advances_with_gst` · applies to Payment Entry · India-specific · confidence medium

Join noncancelled company GL rows of those payment vouchers on mapped GST heads to payments with nonzero `total_taxes_and_charges`. Group by voucher and retain base paid amount, unallocated balance and source rate for Receive or target rate otherwise. Return an empty map when no inputs qualify. Use all populated configured heads as in [I-TXN-165](/kb/rules/i-txn-2/#i-txn-165). No sort or limit applies to the grouped query. Subtract included tax under [I-TXN-173](/kb/rules/i-txn-2/#i-txn-173) before returning the indexed summaries.

**Conditions**

- Configured GST accounts and Payment Entry references both exist.

**Edge cases**

- A GST deduction can still enter this query when other taxes keep the total nonzero.

**Open questions**

- How should a replacement distinguish deduction-only GST postings when unrelated taxes make the payment total nonzero?

**Formula**

Tax = sum of `credit_in_account_currency`. Reversed tax = sum of `debit_in_account_currency`.

**Evidence** [payment_entry.py L497–539](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L497-L539) `get_taxes_summary`; [payment_entry.py L489–494](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L489-L494) `get_payment_exchange_rate`

**Tests cited** `TestRegionalOverrides.test_get_advance_payment_entries_for_regional`, `TestRegionalOverrides.test_get_advance_payment_entries_for_regional_with_gst_accounts_in_deduction_table`, `TestRegionalOverrides.test_get_advance_payment_entries_for_regional_grosses_up_once_per_payment`

---

<a id="i-txn-173"></a>

### I-TXN-173 · Extract embedded GST for reconciliation

`calculation` · trigger `called-by:get_taxes_summary` · applies to Payment Entry · India-specific · confidence high

Sum Advance Taxes and Charges `base_tax_amount` by parent for configured GST heads marked `included_in_paid_amount`. Restrict parents if the optional list is supplied. Subtract these sums without an add or deduct adjustment and default missing sums to zero. The caller supplies only payment names returned by the ledger query. Convert the paid amount and each aggregate under [I-TXN-289](/kb/rules/i-txn-3/#i-txn-289) without rounding.

**Conditions**

- The tax summary contains payments.

**Formula**

Summary `taxable_amount` = base paid amount minus embedded GST.

**Evidence** [payment_entry.py L465–486](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L465-L486) `get_included_taxes_query`; [payment_entry.py L541–550](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L541-L550) `get_taxes_summary`

**Tests cited** `TestPaymentReconciliationMatrix.test_incl_payment_excl_invoice_via_reconcile_tool`, `TestPaymentReconciliationMatrix.test_incl_payment_incl_invoice_via_reconcile_tool`, `TestMultiCurrencyReconciliation.test_fx_incl_payment_via_reconcile_tool`

---

<a id="i-txn-174"></a>

### I-TXN-174 · Display available advances gross of pending GST

`calculation` · trigger `called-by:erpnext.controllers.accounts_controller.get_advance_payment_entries_for_regional` · applies to Payment Reconciliation, Payment Entry · India-specific · confidence high

Forward all standard query filters, defaulting `include_unallocated` on and `against_all_orders` off. Group by `reference_name`. Skip missing summaries and zero group totals. Convert unreversed tax at the summary exchange rate and round at Sales Invoice outstanding precision for the first row currency. Walk original amounts cumulatively to distribute tax once per payment. Use the row selection in [I-TXN-291](/kb/rules/i-txn-3/#i-txn-291). An empty condition or result returns those rows unchanged before the account company lookup. No summaries also leaves the rows unchanged. Apply [I-TXN-289](/kb/rules/i-txn-3/#i-txn-289) separately to the converted pending total and each cumulative share.

**Conditions**

- The standard query returned rows, condition is truthy and the party account company has summary data.

**Edge cases**

- The exchange rate division has no zero fallback.
- The pending amount is booked tax less reversed tax and is not clamped at zero, so reversals above bookings lower the listed advance amounts.

**Formula**

Added share = rounded(pending tax times cumulative original amount divided by group total) minus previous rounded share, initially zero.

**Evidence** [payment_entry.py L358–426](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L358-L426) `get_advance_payment_entries_for_regional`; [hooks.py L386–388](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L386-L388) `<module>`

**Tests cited** `TestRegionalOverrides.test_get_advance_payment_entries_for_regional`, `TestRegionalOverrides.test_get_advance_payment_entries_for_regional_with_gst_accounts_in_deduction_table`, `TestRegionalOverrides.test_get_advance_payment_entries_for_regional_grosses_up_once_per_payment`, `TestMultiCurrencyReconciliation.test_fx_excl_payment_via_reconcile_tool`

---

<a id="i-txn-175"></a>

### I-TXN-175 · Convert gross reconciliation allocations to net

`calculation` · trigger `called-by:erpnext.accounts.doctype.payment_reconciliation.payment_reconciliation.adjust_allocations_for_taxes` · applies to Payment Reconciliation, Payment Entry · India-specific · confidence high

Set both amount and `unreconciled_amount` to the payment’s `unallocated_amount`. Scale `allocated_amount`, defaulting a missing value to zero, at the row field precision. Keep unmatched rows unchanged. Compute every proportion under [I-TXN-280](/kb/rules/i-txn-3/#i-txn-280) before any row changes, then match by name alone under [I-TXN-279](/kb/rules/i-txn-3/#i-txn-279). Only an absent allocation key defaults to zero. An explicit null can fail at multiplication before numeric rounding.

**Conditions**

- Allocations exist with a matching payment summary.

**Edge cases**

- A zero gross denominator is unguarded.

**Formula**

Net allocation = round(gross allocation times the precomputed ratio of `taxable_amount` to the sum of `taxable_amount` and `tax_amount`, allocation precision).

**Evidence** [payment_entry.py L429–462](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L429-L462) `adjust_allocations_for_taxes_in_payment_reconciliation`; [hooks.py L392–394](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L392-L394) `<module>`; [payment_entry.py L497–507](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L497-L507) `get_taxes_summary`

**Tests cited** `TestRegionalOverrides.test_adjust_allocations_for_taxes`, `TestPaymentReconciliationMatrix.test_excl_payment_excl_invoice_via_reconcile_tool`, `TestPaymentReconciliationMatrix.test_excl_payment_incl_invoice_via_reconcile_tool`, `TestPaymentReconciliationMatrix.test_incl_payment_excl_invoice_via_reconcile_tool`, `TestPaymentReconciliationMatrix.test_incl_payment_incl_invoice_via_reconcile_tool`, `TestMultiCurrencyReconciliation.test_fx_excl_payment_via_reconcile_tool`

---

<a id="i-txn-176"></a>

### I-TXN-176 · Gross up invoice advances

`calculation` · trigger `validate` · applies to Sales Invoice · India-specific · confidence high

Resolve outstanding field precision directly using `party_account_currency`. Skip zero allocations. For each advance use its payment summary or zero tax and unit base. Accumulate both the rounded tax and allocation plus that tax in party currency. Use [I-TXN-172](/kb/rules/i-txn-2/#i-txn-172) for all advances together. Match by reference name alone with no second type test. Use booked tax without subtracting reversals. For each row add the rounded share to the gross accumulator before adding the allocation itself, without rounding that accumulator.

**Conditions**

- The invoice has advances.

**Formula**

Tax share = round(summary tax times `allocated_amount` divided by `taxable_amount`, outstanding precision), zero for a false base.

**Evidence** [sales_invoice.py L234–260](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L234-L260) `set_and_validate_advances_with_gst`; [payment_entry.py L322–327](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L322-L327) `get_proportionate_tax`

**Tests cited** `TestAdvancePaymentEntry.test_payment_entry_allocation`, `TestAdvancePaymentEntry.test_payment_entry_allocation_with_inclusive_tax_invoice`, `TestPaymentReconciliationMatrix.test_excl_payment_excl_invoice_via_advance_in_invoice`, `TestPaymentReconciliationMatrix.test_incl_payment_excl_invoice_via_advance_in_invoice`, `TestPaymentReconciliationMatrix.test_multiple_advances_in_one_invoice`, `TestMultiCurrencyReconciliation.test_fx_excl_payment_via_advance_in_invoice`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-177"></a>

### I-TXN-177 · Limit invoice allocations in receivable currency

`validation` · trigger `validate` · applies to Sales Invoice · India-specific · confidence high

When `party_account_currency` equals `company_currency` use `base_rounded_total` or `base_grand_total`. Otherwise use `rounded_total` or `grand_total`. Round the gross allocation first and round its excess over that ceiling again at outstanding precision.

**Conditions**

- The invoice has advances and their gross allocation is known.

**Refused when**

- Any positive rounded excess blocks saving with the formatted party currency difference. Below one the user also gets rounding advice.

**Evidence** [sales_invoice.py L262–282](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L262-L282) `set_and_validate_advances_with_gst`

**Tests cited** `TestAdvancePaymentEntry.test_over_allocated_advance_payment_raises`, `TestMultiCurrencyReconciliation.test_fx_over_allocated_advance_payment_raises`, `TestMultiCurrencyReconciliation.test_fx_invoice_at_a_different_rate_via_advance_in_invoice`

---

<a id="i-txn-178"></a>

### I-TXN-178 · Apply invoice advance totals

`state` · trigger `validate` · applies to Sales Invoice · India-specific · confidence high

Store the accumulated gross amount as `total_advance`, rebuild the payment schedule and then reduce `outstanding_amount` by the accumulated GST share. No advances means no changes here. Store the unrounded running sum even if the rounded comparison differed. Apply [I-TXN-297](/kb/rules/i-txn-3/#i-txn-297) and [I-TXN-298](/kb/rules/i-txn-3/#i-txn-298) to the schedule and subtract the accumulated share without a further rounding pass.

**Conditions**

- The invoice has advances and passed the gross ceiling.

**Evidence** [sales_invoice.py L284–286](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L284-L286) `set_and_validate_advances_with_gst`; [sales_invoice.py L234–246](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L234-L246) `set_and_validate_advances_with_gst`

**Tests cited** `TestAdvancePaymentEntry.test_payment_entry_allocation`, `TestAdvancePaymentEntry.test_payment_entry_allocation_with_inclusive_tax_invoice`, `TestPaymentReconciliationMatrix.test_multiple_advances_in_one_invoice`, `TestMultiCurrencyReconciliation.test_fx_excl_payment_via_advance_in_invoice`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-179"></a>

### I-TXN-179 · Locate payment adjustments to unwind

`automation` · trigger `before_submit, before_cancel` · applies to Unreconcile Payment, Sales Invoice · India-specific · confidence high

For each unreconciliation allocation find submitted Payment Entry Reference names by parent payment and referenced type and name. On invoice cancellation find submitted references by invoice type and name across payments. Invoke reversal per detail and parent. A missing match produces no work. On sales cancellation require active GST validation and the cancellation filing gate in [I-TXN-190](/kb/rules/i-txn-2/#i-txn-190). Unreconciliation has neither check.

**Conditions**

- The unreconciliation voucher is Payment Entry or a Sales Invoice is undergoing eligible cancellation.

**Evidence** [unreconcile_payment.py L5–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/unreconcile_payment.py#L5-L22) `before_submit`; [sales_invoice.py L151–165](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L151-L165) `before_cancel`; [sales_invoice.py L144–150](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L144-L150) `before_cancel`

**Tests cited** `TestAdvancePaymentEntry.test_advance_payment_entry`

---

<a id="i-txn-180"></a>

### I-TXN-180 · Partially reverse payment detail entries

`posting` · trigger `before_submit, before_cancel` · applies to Unreconcile Payment, Sales Invoice · India-specific · confidence high

Fetch every matching Payment Entry ledger row without a cancellation filter. If present mark matches cancelled and request partial reversal including payment ledger cancellation. The ledger service validates accounting dates, swaps sides in base, account and transaction currencies and inserts compensating rows for nonzero base or account values. Immutable ledgers date active reversals at cancellation. Otherwise the reverse rows are marked cancelled and retain the original dates. Payment ledger cancellation precedes the accounting period, freeze and closing checks. Partial reversal also stamps modification time and user on matches by company, account, party type and party, voucher and opposing voucher types and names, and voucher detail. Only mutable mode adds a cancellation mark in that secondary update.

**Conditions**

- The payment voucher number and `voucher_detail_no` match general ledger rows.

**Edge cases**

- Matching original rows are flagged `is_cancelled` by a direct update before the reversal service runs, so on an immutable ledger the originals are still marked cancelled while the new reversing rows are not.

**Porting notes**

- Repeated execution can select previously cancelled rows. The explicit row fetch lacks the ledger service’s fallback lock.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Previously credited accounts | Previously debited accounts | Full original row values in all three currency representations. | This is the cancellation path itself. |

**Evidence** [unreconcile_payment.py L25–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/unreconcile_payment.py#L25-L37) `reverse_gst_adjusted_against_payment_entry`; [general_ledger.py L728–802](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L802) `<module>`; [general_ledger.py L818–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L818-L846) `<module>`

**Tests cited** `TestAdvancePaymentEntry.test_advance_payment_entry`

---

<a id="i-txn-181"></a>

### I-TXN-181 · Sequence sales invoice controls

`validation` · trigger `validate` · applies to Sales Invoice · India-specific · confidence high

Check document number and incompatible note flags, then e-invoice fields and status, distinct HSN and unit combinations, port details, advance allocation and finally waybill status. A shared stop skips this sequence.

**Conditions**

- Shared validation did not return false.

**Refused when**

- Simultaneous `is_return` and `is_debit_note` block saving and require a single choice.

**Evidence** [sales_invoice.py L62–74](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L62-L74) `validate`; [sales_invoice.py L77–84](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L77-L84) `validate_credit_debit_note`

**Tests cited** `TestSalesInvoice.test_validate_invoice_number`

---

<a id="i-txn-182"></a>

### I-TXN-182 · Validate GST numbering

`validation` · trigger `validate, called-by:GSTTransactionData.validate_transaction` · applies to Sales Invoice, Purchase Invoice, Stock Entry, Subcontracting Receipt, Asset Movement, Delivery Note, Purchase Receipt · India-specific · confidence high

Use the document name by default. Require at most 16 characters starting with an alphanumeric Unicode character and continuing with ASCII letters, digits, hyphens or slashes. Collect length and format defects together. The purchase warning call alone does not throw. A missing number becomes empty text and fails format. Eligible purchase self-invoices first face strict name validation. Custom movement warnings use the same constraints under [I-TXN-200](/kb/rules/i-txn-2/#i-txn-200) and electronic requests check the field in [I-TXN-274](/kb/rules/i-txn-3/#i-txn-274) strictly.

**Conditions**

- Sales validation, eligible self-invoice checks and electronic requests run strictly. The final purchase check for reverse charge without supplier GSTIN and qualifying movement validations use warning mode.

**Refused when**

- Strict validation rejects excessive length or invalid characters with each applicable constraint.

**Evidence** [sales_invoice.py L68–68](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L68-L68) `validate`; [purchase_invoice.py L87–88](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L87-L88) `validate`; [__init__.py L1245–1277](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1245-L1277) `<module>`; [__init__.py L1481–1483](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1481-L1483) `<module>`; [e_invoice.py L644–648](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L644-L648) `<module>`; [custom_transaction_controller.py L134–135](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L134-L135) `CustomEwaybillController.validate`; [transaction_data.py L267–268](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L267-L268) `GSTTransactionData.validate_transaction`

**Tests cited** `TestPurchaseInvoice.test_validate_invoice_length`, `TestSalesInvoice.test_validate_invoice_number`

---

<a id="i-txn-183"></a>

### I-TXN-183 · Test waybill applicability

`validation` · trigger `validate, onload` · applies to Sales Invoice, Delivery Note · India-specific · confidence high

Use the default threshold interstate or when the origin lacks a local override. Index valid state names by code with the last override winning. Local disablement or a null threshold means inapplicable. Otherwise require absolute `base_grand_total` at least the selected threshold, including equality. The switch defaults on and the general threshold to 50000. Use [I-TXN-089](/kb/rules/i-txn-1/#i-txn-089) and [I-TXN-090](/kb/rules/i-txn-1/#i-txn-090) even when the destination is missing. This test also runs for overseas load hints without testing API access.

**Conditions**

- Waybills are enabled, the transaction is in scope, no waybill exists and some nonzero quantity has a code outside service prefix 99.

**Settings**

- GST Settings `enable_e_waybill` gates eligibility. `e_waybill_threshold` is overridden by `e_waybill_threshold_for_intrastate` rows through `intrastate_applicable` and `intrastate_threshold`.

**Evidence** [sales_invoice.py L168–185](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L168-L185) `is_e_waybill_applicable`; [__init__.py L1077–1082](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1077-L1082) `<module>`; [__init__.py L1530–1530](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1530-L1530) `<module>`; [e_waybill.py L2036–2078](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L2036-L2078) `<module>`; [gst_settings.json L181–187](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L181-L187) `<module>`; [gst_settings.json L226–232](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L226-L232) `<module>`; [sales_invoice.py L42–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L42-L48) `onload`; [delivery_note.py L15–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/delivery_note.py#L15-L20) `onload`

**Tests cited** `TestEWaybillThreshold.test_inter_state_supply_returns_default_threshold`, `TestEWaybillThreshold.test_intra_state_no_state_config_returns_default_threshold`, `TestEWaybillThreshold.test_intra_state_with_custom_threshold`, `TestEWaybillThreshold.test_intra_state_not_applicable_returns_none`, `TestEWaybillThreshold.test_is_e_waybill_applicable_intra_state_threshold_met`, `TestEWaybillThreshold.test_is_e_waybill_applicable_intra_state_threshold_not_met`

---

<a id="i-txn-184"></a>

### I-TXN-184 · Warn about missing export port

`validation` · trigger `validate` · applies to Sales Invoice, Delivery Note · India-specific · confidence high

Suppress the notice for a shipping link whose address country is India. Otherwise show a yellow notice that the port is needed for waybill generation. It does not prevent saving.

**Conditions**

- An Overseas delivery or sale passed shared validation, needs a waybill and lacks `port_address`.

**Evidence** [sales_invoice.py L87–105](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L87-L105) `validate_port_address`; [sales_invoice.py L108–112](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L108-L112) `is_shipping_address_in_india`; [delivery_note.py L32–36](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/delivery_note.py#L32-L36) `validate`

**Tests cited** `TestEWaybill.test_e_waybill_overseas_customer_with_domestic_shipping`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-185"></a>

### I-TXN-185 · Load outbound electronic references

`state` · trigger `onload` · applies to Sales Invoice, Delivery Note · India-specific · confidence high

For qualifying missing waybills expose `shipping_address_in_india` as true for Indian shipping, otherwise unset in value. Delivery Note then stops, and Sales Invoice continues only with an IRN or waybill. Attach available waybill creation, validity, sandbox and extension information and invoice sandbox and acknowledgement data to the load response. Waybills default on. API access, e-invoicing, Delivery Note generation and automatic cancellation default off.

**Conditions**

- Overseas shipping hints need an applicable missing waybill. Log details require active API and a corresponding enabled feature and reference.

**Settings**

- GST Settings `enable_e_waybill` and `enable_e_invoice` control each lookup. Delivery Note further needs `enable_e_waybill_from_dn` or `auto_cancel_e_waybill` for a waybill log.
- An active API check requires GST Settings `enable_api` and either `api_secret` or site `ic_api_secret`.

**Evidence** [sales_invoice.py L42–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L42-L59) `onload`; [delivery_note.py L15–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/delivery_note.py#L15-L29) `onload`; [sales_invoice.py L108–112](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L108-L112) `is_shipping_address_in_india`; [e_invoice.py L798–804](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L798-L804) `<module>`; [e_waybill.py L1179–1190](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1179-L1190) `<module>`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `<module>`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `<module>`; [gst_settings.json L181–187](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L181-L187) `<module>`; [gst_settings.json L201–207](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L201-L207) `<module>`; [gst_settings.json L259–264](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L259-L264) `<module>`; [gst_settings.json L272–277](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L272-L277) `<module>`; [gst_settings.json L600–607](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L600-L607) `<module>`

**Tests cited** `TestEWaybill.test_e_waybill_overseas_customer_with_domestic_shipping`

---

<a id="i-txn-186"></a>

### I-TXN-186 · Initialize waybill status

`state` · trigger `validate` · applies to Sales Invoice · India-specific · confidence high

Set Not Applicable by default, Pending when applicable and Manually Generated whenever a waybill exists. Preserve populated statuses and skip drafts.

**Conditions**

- The invoice is submitted and `e_waybill_status` is empty.

**Evidence** [sales_invoice.py L219–231](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L219-L231) `set_e_waybill_status`

**Tests cited** `TestEWaybillThreshold.test_is_e_waybill_applicable_intra_state_threshold_met`, `TestEWaybillThreshold.test_is_e_waybill_applicable_intra_state_threshold_not_met`

---

<a id="i-txn-187"></a>

### I-TXN-187 · Prioritize invoice generation

`automation` · trigger `on_submit` · applies to Sales Invoice · India-specific · confidence high

Stop on GST bypass, enforce the filing gate and repeat shared validation, stopping on explicit false. Require API access with a settings or site secret. For enabled automatic invoicing with Pending invoice status, defer generation by document type and name with throwing disabled and stop whether scheduled after the response or queued. Otherwise defer an enabled automatic Pending waybill only for a nonreturn that is not a debit note. Both automatic switches default on. Dispatch follows [I-TXN-196](/kb/rules/i-txn-2/#i-txn-196).

**Conditions**

- GST checks are active, the filing gate permits submission, shared validation succeeds again and the API is enabled.

**Settings**

- GST Settings `auto_generate_e_invoice` takes priority over `auto_generate_e_waybill`.
- An active API check requires GST Settings `enable_api` and either `api_secret` or site `ic_api_secret`.

**Evidence** [sales_invoice.py L115–141](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L115-L141) `on_submit`; [e_invoice.py L717–731](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L717-L731) `<module>`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `<module>`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `<module>`; [__init__.py L143–163](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L143-L163) `<module>`; [gst_settings.json L235–241](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L235-L241) `<module>`; [gst_settings.json L253–258](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L253-L258) `<module>`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="i-txn-188"></a>

### I-TXN-188 · Protect shipping declarations

`validation` · trigger `before_update_after_submit` · applies to Sales Invoice · India-specific · confidence high

Apply the submitted sales filing gate for update. Unchanged shipping declarations cause no filing work from this check.

**Conditions**

- Validation is active and `port_code`, `shipping_bill_number` or `shipping_bill_date` changed.

**Refused when**

- A restricted filed period prevents editing under [I-TXN-112](/kb/rules/i-txn-1/#i-txn-112).

**Evidence** [sales_invoice.py L188–195](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L188-L195) `validate_shipping_fields_after_submit`

**Tests cited** `TestSpecificTransactions.test_post_submit_edit_flags_gstr1_for_refresh`, `TestSpecificTransactions.test_block_post_submit_edit_after_gstr1_filed`

---

<a id="i-txn-189"></a>

### I-TXN-189 · Warn about regrouped printed items

`state` · trigger `on_update_after_submit` · applies to Sales Invoice · India-specific · confidence high

If a waybill or IRN exists give an orange warning about possible differences between print grouping and electronic item details. Otherwise stay silent and allow the change.

**Conditions**

- GST checks are active and `group_same_items` changed after submission.

**Evidence** [sales_invoice.py L198–210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L198-L210) `on_update_after_submit`

---

<a id="i-txn-190"></a>

### I-TXN-190 · Order invoice cancellation

`automation` · trigger `before_cancel` · applies to Sales Invoice · India-specific · confidence high

Invoke the electronic cancellation routine first, even on bypass. When GST checks are active enforce the filing cutoff for cancellation, then unwind each submitted payment reference. Without references no payment reversal runs.

**Conditions**

- A Sales Invoice is about to be cancelled.

**Refused when**

- The filed-period gate blocks restricted cancellations with the cutoff date.

**Evidence** [sales_invoice.py L144–165](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L144-L165) `before_cancel`

**Tests cited** `TestAdvancePaymentEntry.test_advance_payment_entry`

---

<a id="i-txn-191"></a>

### I-TXN-191 · Load purchase electronic references

`state` · trigger `onload` · applies to Purchase Invoice · India-specific · confidence high

Expose available invoice log information only for enabled e-invoicing with an IRN. Expose available waybill information only with a waybill, enabled waybills and either purchase generation or automatic cancellation. Missing logs add nothing. Read log records by IRN and waybill number into `e_invoice_info` and `e_waybill_info` with the fields of [I-TXN-185](/kb/rules/i-txn-2/#i-txn-185). Waybills default on and purchase generation, automatic cancellation and e-invoicing default off.

**Conditions**

- An IRN or waybill exists and the API is active.

**Settings**

- GST Settings `enable_e_invoice`, `enable_e_waybill`, `enable_e_waybill_from_pi` and `auto_cancel_e_waybill` gate these lookups.
- An active API check requires GST Settings `enable_api` and either `api_secret` or site `ic_api_secret`.

**Evidence** [purchase_invoice.py L48–65](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L48-L65) `onload`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `<module>`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `<module>`; [e_invoice.py L798–804](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L798-L804) `<module>`; [e_waybill.py L1179–1190](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1179-L1190) `<module>`; [gst_settings.json L181–187](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L181-L187) `<module>`; [gst_settings.json L259–264](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L259-L264) `<module>`; [gst_settings.json L299–305](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L299-L305) `<module>`; [gst_settings.json L600–607](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L600-L607) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-txn-192"></a>

### I-TXN-192 · Load receipt waybill

`state` · trigger `onload` · applies to Purchase Receipt · India-specific · confidence high

Require enabled waybills and receipt generation or automatic cancellation before attaching available `e_waybill_info`. Missing mandatory fields silently skip this lookup. Read the log by waybill number with the fields in [I-TXN-185](/kb/rules/i-txn-2/#i-txn-185). Waybills default on, receipt generation and automatic cancellation off.

**Conditions**

- A Purchase Receipt passes GST checks, has `company_gstin`, `place_of_supply`, `gst_category` and a waybill and the API is active.

**Settings**

- GST Settings `enable_e_waybill` requires `enable_e_waybill_from_pr` or `auto_cancel_e_waybill` here.
- An active API check requires GST Settings `enable_api` and either `api_secret` or site `ic_api_secret`.

**Evidence** [purchase_receipt.py L25–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_receipt.py#L25-L47) `onload`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `<module>`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `<module>`; [e_waybill.py L1179–1190](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1179-L1190) `<module>`; [gst_settings.json L181–187](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L181-L187) `<module>`; [gst_settings.json L438–444](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L438-L444) `<module>`; [gst_settings.json L600–607](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L600-L607) `<module>`

---

<a id="i-txn-193"></a>

### I-TXN-193 · Queue purchase self-invoice

`automation` · trigger `on_submit` · applies to Purchase Invoice · India-specific · confidence high

Request electronic generation by document type and name with throwing disabled. Other purchases schedule no generation here. Automatic invoice generation defaults on. Use either dispatch path in [I-TXN-196](/kb/rules/i-txn-2/#i-txn-196). This handler has no separate bypass or filing test.

**Conditions**

- API access is active, automatic e-invoicing enabled and `einvoice_status` Pending.

**Settings**

- GST Settings `auto_generate_e_invoice` controls submission generation.
- An active API check requires GST Settings `enable_api` and either `api_secret` or site `ic_api_secret`.

**Evidence** [purchase_invoice.py L91–94](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L91-L94) `on_submit`; [e_invoice.py L717–731](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L717-L731) `<module>`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `<module>`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `<module>`; [gst_settings.json L253–258](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L253-L258) `<module>`; [__init__.py L143–163](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L143-L163) `<module>`

---

<a id="i-txn-194"></a>

### I-TXN-194 · Initialize e-invoice state

`state` · trigger `validate, before_cancel, on_update_after_submit` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

At cancelled status mark Pending Cancellation only with an IRN and return. Otherwise use Not Applicable for disabled or failed eligibility. Exclude existing IRNs and out-of-scope documents. Purchases require reverse charge without supplier GSTIN, sales require a billing GSTIN or 96-Other Countries. Require a company applicability date no later than posting, waiving the date comparison for sandbox purchases. Use the supplier address on self-invoices and customer address on sales. Run the direct code check under [I-TXN-245](/kb/rules/i-txn-3/#i-txn-245), with invoice-specific context. Use [I-TXN-255](/kb/rules/i-txn-3/#i-txn-255) for country codes. Eligible drafts retain their status. E-invoicing and sandbox default off, and the initial nil or exempt policy is Do Not Generate.

**Conditions**

- The invoice reaches electronic checks after shared validation, or cancellation reassesses an active document under [I-TXN-195](/kb/rules/i-txn-2/#i-txn-195), or the submitted edit qualifies under [I-TXN-263](/kb/rules/i-txn-3/#i-txn-263).

**Steps**

1. For eligible purchases validate the self-invoice number strictly. Require the party address and run standard classification length checks.
2. Validate the party country code on foreign sales or Overseas self-invoices. Set Pending on submitted eligible invoices lacking IRN.

**Settings**

- GST Settings `enable_e_invoice` gates the process. `nil_exempt_e_invoice_treatment` set to Do Not Generate requires a Taxable or Zero-Rated item. `sandbox_mode` relaxes purchase date comparison.

**Refused when**

- An invalid self-invoice number fails strict numbering.
- An absent required party address fails mandatory validation unless suppressed.
- Invalid submitted classifications prevent generation.
- An unsupported required country code fails country validation.

**Porting notes**

- The applicability probe requests nonthrowing behavior, so individual eligibility failures select Not Applicable.

**Evidence** [sales_invoice.py L70–70](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L70-L70) `validate`; [purchase_invoice.py L85–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L85-L85) `validate`; [e_invoice.py L546–556](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L546-L556) `<module>`; [e_invoice.py L559–624](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L559-L624) `<module>`; [e_invoice.py L627–668](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L627-L668) `<module>`; [__init__.py L91–91](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L91-L91) `<module>`; [__init__.py L1529–1529](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1529-L1529) `<module>`; [e_waybill.py L20–50](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L20-L50) `<module>`; [gst_settings.json L259–264](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L259-L264) `<module>`; [gst_settings.json L322–328](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L322-L328) `<module>`; [gst_settings.json L687–694](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L687-L694) `<module>`; [e_invoice.py L693–701](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L693-L701) `<module>`; [e_invoice.py L682–689](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L682-L689) `<module>`; [__init__.py L605–609](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L605-L609) `<module>`

**Tests cited** `TestEInvoice.test_do_not_generate_for_nil_only_invoice`, `TestEInvoice.test_generate_e_invoice_with_nil_exempted_item`, `TestEInvoice.test_request_data_for_nil_only_invoice_with_other_charges`

---

<a id="i-txn-195"></a>

### I-TXN-195 · Coordinate portal cancellation

`automation` · trigger `before_cancel` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Reload onload data. For an IRN treat missing acknowledgement or an acknowledgement more than a day old as outside cancellation eligibility. When permitted and API access is active, defer joint cancellation if either automatic cancellation predicate succeeds. Reassess electronic status when GST checks are active. The final-invoice restriction defaults off. A disabled API or missing log can leave the acknowledgement absent even when an IRN exists.

**Conditions**

- Sales always enter the routine. Purchases enter only with IRN or waybill.

**Settings**

- GST Settings `restrict_cancel_if_e_invoice_final` blocks cancellation outside the eligible window.
- An active API check requires GST Settings `enable_api` and either `api_secret` or site `ic_api_secret`.

**Refused when**

- A protected noncancellable e-invoice requires a return instead of cancelling.

**Evidence** [sales_invoice.py L144–145](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L144-L145) `before_cancel`; [purchase_invoice.py L97–101](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L97-L101) `before_cancel`; [e_invoice.py L693–714](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L693-L714) `<module>`; [e_invoice.py L734–747](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L734-L747) `<module>`; [e_invoice.py L754–762](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L754-L762) `<module>`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `<module>`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `<module>`; [gst_settings.json L653–659](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L653-L659) `<module>`

**Tests cited** `TestEInvoice.test_cancel_e_invoice`, `TestEInvoice.test_auto_cancel_e_invoice`, `TestEInvoice.test_cancellation_when_e_invoice_not_cancellable`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-txn-196"></a>

### I-TXN-196 · Defer portal work until commit

`automation` · trigger `called-by:run_after_response_or_enqueue` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Queue after commit for non-AJAX work or when a waiting request sees a slow portal or slow in-flight call. Alert queued AJAX users. Otherwise schedule after the response on commit, setting the after-response flag only during execution. Log failures against the reference, notify the user in red and invoke the commit helper in cleanup. Use the gst queue when configured and short otherwise. A pending response requires a request outside the after-response flag. Read the shared slow marker without local caching with a 600 second lifetime. For site-specific in-flight checks discard records at least 60 seconds old, then count calls at least five seconds old. Redis failure in this check counts as no slow call. Skip the cleanup commit during tests.

**Conditions**

- Generation or cancellation requested deferred execution.

**Evidence** [sales_invoice.py L139–141](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L139-L141) `on_submit`; [__init__.py L110–186](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L110-L186) `<module>`; [__init__.py L1392–1394](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1392-L1394) `<module>`; [__init__.py L189–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L189-L192) `<module>`; [__init__.py L1290–1299](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1290-L1299) `<module>`; [__init__.py L1341–1349](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1341-L1349) `<module>`; [__init__.py L1355–1376](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1355-L1376) `<module>`; [__init__.py L1379–1389](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1379-L1389) `<module>`

**Tests cited** `TestPortalRouting.test_desk_healthy_runs_after_response`, `TestPortalRouting.test_desk_slow_portal_goes_to_queue`, `TestPortalRouting.test_desk_slow_inflight_call_goes_to_queue`, `TestPortalRouting.test_outside_desk_goes_to_queue`, `TestPortalRouting.test_desk_user_is_told_it_was_queued`, `TestPortalRouting.test_dedicated_queue_when_the_bench_has_one`

---

<a id="i-txn-197"></a>

### I-TXN-197 · Link invoice and delivery dashboards

`integration` · trigger `called-by:get_dashboard_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt · India-specific · confidence high

Add Bill of Entry and ISD Distribution Invoice to the purchase invoice Reference group, creating it if absent. Always map electronic logs by `reference_name`, requests by `reference_docname` and inward supplies by `link_name`, with dynamic type links for the first two keys. With API access insert GST Logs in third position or append if shorter. Include waybill logs and requests for all, e-invoice logs for invoices and inward supplies for purchase invoices.

**Conditions**

- A dashboard override receives its existing data.

**Settings**

- An active API check requires GST Settings `enable_api` and either `api_secret` or site `ic_api_secret`.

**Evidence** [sales_invoice.py L213–216](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L213-L216) `get_dashboard_data`; [delivery_note.py L39–40](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/delivery_note.py#L39-L40) `get_dashboard_data`; [purchase_invoice.py L250–270](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L250-L270) `get_dashboard_data`; [purchase_receipt.py L16–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_receipt.py#L16-L22) `get_dashboard_data`; [__init__.py L1496–1525](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1496-L1525) `<module>`; [hooks.py L437–447](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L437-L447) `<module>`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `<module>`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `<module>`

---

<a id="i-txn-198"></a>

### I-TXN-198 · Select movement controller and eligibility

`state` · trigger `validate, before_save, onload, called-by:is_e_waybill_applicable` · applies to Stock Entry, Asset Movement, Subcontracting Order, Subcontracting Receipt · India-specific · confidence high

Require API and waybill flags directly. Subcontracting Receipt selects the receipt controller, other subcontracting documents the order controller. Both and Stock Entry require the subcontracting switch. Stock Entry also requires Material Transfer, Material Issue, Send to Subcontractor, Subcontracting Delivery or Return Raw Material to Customer. Asset Movement uses its own switch. The API switch and both document-specific switches default off. The waybill switch defaults on. This test does not check for a secret. The standalone Stock Entry and Asset Movement eligibility checks construct their respective controllers on the supplied document.

**Conditions**

- The custom controller is asked whether waybill handling applies.

**Settings**

- GST Settings `enable_api` and `enable_e_waybill` are prerequisites. `enable_e_waybill_for_sc` and `enable_e_waybill_from_asset_movement` gate their respective controllers.

**Evidence** [custom_transaction_controller.py L109–112](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L109-L112) `CustomEwaybillController.is_e_waybill_applicable`; [subcontracting_transaction.py L231–234](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L231-L234) `SubcontractingController.is_e_waybill_applicable`; [subcontracting_transaction.py L248–252](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L248-L252) `get_transaction_controller`; [subcontracting_transaction.py L255–256](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L255-L256) `is_e_waybill_applicable`; [stock_entry.py L16–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/stock_entry.py#L16-L19) `StockEntryController.is_e_waybill_applicable`; [asset_movement.py L30–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/asset_movement.py#L30-L33) `AssetMovementController.is_e_waybill_applicable`; [__init__.py L33–40](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L33-L40) `<module>`; [gst_settings.json L181–187](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L181-L187) `<module>`; [gst_settings.json L201–207](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L201-L207) `<module>`; [gst_settings.json L578–591](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L578-L591) `<module>`; [asset_movement.py L70–71](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/asset_movement.py#L70-L71) `is_e_waybill_applicable`; [stock_entry.py L32–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/stock_entry.py#L32-L33) `is_e_waybill_applicable`; [custom_transaction_controller.py L79–80](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L79-L80) `CustomEwaybillController.__init__`

**Tests cited** `TestSubcontractingInwardOrder.test_e_waybill_applicable_for_inward_purposes`, `TestSubcontractingInwardOrder.test_e_waybill_not_applicable_when_sc_disabled`

---

<a id="i-txn-199"></a>

### I-TXN-199 · Bypass custom validation on incomplete movements

`validation` · trigger `validate` · applies to Stock Entry, Asset Movement, Subcontracting Order, Subcontracting Receipt · India-specific · confidence high

Additionally skip validation for a nonreturn Material Transfer or Material Issue without `bill_from_address`, or any returning Stock Entry without `bill_to_address`. Asset Movement additionally skips only when taxes and both billing links are absent. Use [I-TXN-040](/kb/rules/i-txn-1/#i-txn-040) for common bypass. Bypass still computes totals under [I-TXN-200](/kb/rules/i-txn-2/#i-txn-200).

**Conditions**

- The common bypass applies or the type-specific omissions apply.

**Evidence** [custom_transaction_controller.py L114–115](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L114-L115) `CustomEwaybillController.ignore_gst_validations`; [stock_entry.py L21–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/stock_entry.py#L21-L29) `StockEntryController.ignore_gst_validations`; [asset_movement.py L43–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/asset_movement.py#L43-L47) `AssetMovementController.ignore_gst_validations`; [__init__.py L1537–1543](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1537-L1543) `<module>`

**Tests cited** `TestAssetMovementGST.test_gst_validations_skipped_without_taxes_or_addresses`, `TestSubcontractingTransaction.test_for_unregistered_company`, `TestSubcontractingTransaction.test_stock_entry_for_material_receipt`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-200"></a>

### I-TXN-200 · Sequence custom movement validation

`state` · trigger `validate` · applies to Stock Entry, Asset Movement, Subcontracting Order, Subcontracting Receipt · India-specific · confidence high

Movement validation constructs the tax controller with the type field map. A bypass, or waybill handling being inapplicable, still runs taxes and totals and then stops. Otherwise it sets type-specific fields first and calculates totals. Only Asset Movement supplies extra row defaults here under [I-TXN-208](/kb/rules/i-txn-2/#i-txn-208) and [I-TXN-209](/kb/rules/i-txn-2/#i-txn-209). It then warns about the document number only where `VALIDATES_TRANSACTION_NAME` is set ([I-TXN-182](/kb/rules/i-txn-2/#i-txn-182)), classifies tax rows ([I-TXN-051](/kb/rules/i-txn-1/#i-txn-051)), restricts charges to GST accounts with `validate_taxes` ([I-TXN-232](/kb/rules/i-txn-2/#i-txn-232)) and runs the movement detail checks of `validate_gst_details` ([I-TXN-205](/kb/rules/i-txn-2/#i-txn-205)), including the custom account checks. If those checks return false it stops. Otherwise `update_gst_details` finally sets item GST treatments and then item GST details. Totals follow [I-TXN-225](/kb/rules/i-txn-2/#i-txn-225).

**Conditions**

- A movement, order or receipt enters custom validation.

**Steps**

1. Warn on invalid names for receipts, stock and asset movements, skipping this warning on orders.
2. Classify GST heads, check allowed accounts and validate GST details. Only when the last check did not return false update treatment and component details.

**Evidence** [custom_transaction_controller.py L120–143](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L120-L143) `CustomEwaybillController.validate`; [custom_transaction_controller.py L74–77](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L74-L77) `<module>`; [subcontracting_transaction.py L237–245](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L237-L245) `<module>`; [stock_entry.py L11–14](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/stock_entry.py#L11-L14) `<module>`; [asset_movement.py L25–28](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/asset_movement.py#L25-L28) `<module>`; [stock_entry.py L36–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/stock_entry.py#L36-L37) `validate`; [asset_movement.py L74–75](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/asset_movement.py#L74-L75) `validate`; [subcontracting_transaction.py L259–260](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L259-L260) `validate`; [custom_transaction_controller.py L117–118](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L117-L118) `CustomEwaybillController.set_fields`; [asset_movement.py L49–67](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/asset_movement.py#L49-L67) `AssetMovementController.set_fields`; [taxes_controller.py L85–88](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L85-L88) `update_gst_details`

**Tests cited** `TestAssetMovementGST.test_gst_validations_skipped_without_taxes_or_addresses`, `TestAssetMovementGST.test_taxes_populate_from_template_and_flow_to_asset_rows`, `TestSubcontractingTransaction.test_create_and_update_stock_entry`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-201"></a>

### I-TXN-201 · Clear disabled movement taxes or reject Actual

`validation` · trigger `before_save` · applies to Stock Entry, Asset Movement, Subcontracting Order, Subcontracting Receipt · India-specific · confidence high

When waybill handling is inapplicable clear `taxes_and_charges` and all taxes and stop without recalculating totals here. Otherwise scan all rows including zero amounts, even if validation was bypassed.

**Conditions**

- The custom document reaches the pre-save hook.

**Refused when**

- Any Actual charge prevents save with its index and guidance to use net value or quantity.

**Evidence** [custom_transaction_controller.py L145–158](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L145-L158) `CustomEwaybillController.before_save`; [asset_movement.py L78–79](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/asset_movement.py#L78-L79) `before_save`; [stock_entry.py L40–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/stock_entry.py#L40-L41) `before_save`; [subcontracting_transaction.py L263–264](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L263-L264) `before_save`

**Tests cited** `TestSubcontractingTransaction.test_subcontracting_validations`

---

<a id="i-txn-202"></a>

### I-TXN-202 · Project billing roles for movement data

`defaulting` · trigger `onload, validate` · applies to Stock Entry, Asset Movement, Subcontracting Order, Subcontracting Receipt · India-specific · confidence high

For ordinary subcontracting use `billing_address`, `company_gstin`, `supplier_gstin` and `gst_category`. For a returned Stock Entry or Asset Movement Receipt use bill-to as company address and registration and bill-from for party registration and category. Reverse these custom roles otherwise. On movement load copy mapped values to `company_gstin`, `supplier_gstin` and `gst_category` before reading waybill details. Use this same map in active validation under [I-TXN-205](/kb/rules/i-txn-2/#i-txn-205).

**Conditions**

- The field map is requested or a Stock Entry or Asset Movement is loaded.

**Porting notes**

- A bare document fetch need not run load hooks.

**Evidence** [custom_transaction_controller.py L36–63](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L36-L63) `get_field_map`; [custom_transaction_controller.py L66–71](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L66-L71) `set_gstin_fields_for_e_waybill`; [__init__.py L1546–1555](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1546-L1555) `<module>`; [__init__.py L1496–1496](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1496-L1496) `<module>`; [stock_entry.py L44–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/stock_entry.py#L44-L49) `onload`; [asset_movement.py L82–87](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/asset_movement.py#L82-L87) `onload`; [custom_transaction_controller.py L160–168](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L160-L168) `CustomEwaybillController.validate_gst_details`; [custom_transaction_controller.py L83–84](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L83-L84) `CustomEwaybillController._field_map`

**Tests cited** `TestAddressMappingAfterMapping.test_onload_gstins_for_material_transfer_return`, `TestAddressMappingAfterMapping.test_onload_gstins_for_send_to_subcontractor`, `TestAssetMovementGST.test_inward_movement_bills_the_company`

---

<a id="i-txn-203"></a>

### I-TXN-203 · Read movement waybill logs

`integration` · trigger `onload` · applies to Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Attach a found waybill record as `e_waybill_info` in the load response. Disabled generation alone therefore need not prevent cancellation information from being displayed. The fallback cancellation switch defaults off. Read the log by waybill name for creation, validity, sandbox and scheduled extension fields. A missing log leaves load data alone.

**Conditions**

- A waybill exists and either type eligibility holds or the API is active with waybills and automatic cancellation enabled.

**Settings**

- GST Settings `enable_e_waybill` and `auto_cancel_e_waybill` allow the cancellation fallback.
- An active API check requires GST Settings `enable_api` and either `api_secret` or site `ic_api_secret`.

**Evidence** [custom_transaction_controller.py L90–107](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L90-L107) `CustomEwaybillController.set_e_waybill_info`; [asset_movement.py L82–87](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/asset_movement.py#L82-L87) `onload`; [stock_entry.py L44–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/stock_entry.py#L44-L49) `onload`; [subcontracting_transaction.py L221–222](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L221-L222) `onload`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `<module>`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `<module>`; [e_waybill.py L1179–1190](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1179-L1190) `<module>`; [gst_settings.json L601–607](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L601-L607) `<module>`

---

<a id="i-txn-204"></a>

### I-TXN-204 · Provide movement dashboard counts

`integration` · trigger `called-by:get_dashboard_data` · applies to Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Request e-Waybill Log and Integration Request links using the dashboard behavior in [I-TXN-197](/kb/rules/i-txn-2/#i-txn-197). For Asset Movement set the dashboard fieldname to name only if absent.

**Conditions**

- The asset, stock or subcontracting receipt dashboard requests data.

**Evidence** [custom_transaction_controller.py L87–88](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L87-L88) `CustomEwaybillController.get_dashboard_data`; [asset_movement.py L36–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/asset_movement.py#L36-L41) `AssetMovementController.get_dashboard_data`; [asset_movement.py L90–91](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/asset_movement.py#L90-L91) `get_dashboard_data`; [stock_entry.py L52–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/stock_entry.py#L52-L53) `get_dashboard_data`; [subcontracting_transaction.py L217–218](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L217-L218) `get_dashboard_data`; [hooks.py L437–447](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L437-L447) `<module>`

---

<a id="i-txn-205"></a>

### I-TXN-205 · Validate mapped movement details

`validation` · trigger `validate` · applies to Stock Entry, Asset Movement, Subcontracting Order, Subcontracting Receipt · India-specific · confidence high

Check repeated items. Validate a supplied place or derive one. Require the mapped company address, company registration and place, then the mapped category when the address exists. A suppressed mandatory failure returns false. A still-empty category on the alternative branch becomes Unregistered. Check party status, transporter, category compatibility and custom accounts in sales mode. Follow [I-TXN-052](/kb/rules/i-txn-1/#i-txn-052) for repeated rows, [I-TXN-290](/kb/rules/i-txn-3/#i-txn-290) and [I-TXN-085](/kb/rules/i-txn-1/#i-txn-085) for place, [I-TXN-053](/kb/rules/i-txn-1/#i-txn-053) for mandatory fields and [I-TXN-064](/kb/rules/i-txn-1/#i-txn-064) through [I-TXN-066](/kb/rules/i-txn-1/#i-txn-066) and [I-TXN-004](/kb/rules/i-txn-1/#i-txn-004) for identifiers. The required address normally prevents reaching the alternative category default.

**Conditions**

- Full custom validation reaches detail checks.

**Refused when**

- A missing company address requires the link to obtain registration.
- Missing company registration or place triggers the shared required-field error.
- Missing required category directs the user to party or address configuration.

**Evidence** [custom_transaction_controller.py L160–203](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L160-L203) `CustomEwaybillController.validate_gst_details`; [custom_transaction_controller.py L205–216](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L205-L216) `CustomEwaybillController.validate_company_address_field`

**Tests cited** `TestSubcontractingTransaction.test_subcontracting_validations`, `TestSubcontractingTransaction.test_validation_when_gstin_field_empty`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-txn-206"></a>

### I-TXN-206 · Narrow custom account checks

`validation` · trigger `validate` · applies to Stock Entry, Asset Movement, Subcontracting Order, Subcontracting Receipt · India-specific · confidence high

Use standard account defaults in sales mode. Check account direction, same-party restriction and local versus interstate accounts in that order. Charge validation runs only the quantity cess checks on those rows. No additional ordinary sales, purchase or item-template checks run here. Apply [I-TXN-068](/kb/rules/i-txn-1/#i-txn-068) through [I-TXN-069](/kb/rules/i-txn-1/#i-txn-069), then [I-TXN-207](/kb/rules/i-txn-2/#i-txn-207), [I-TXN-075](/kb/rules/i-txn-1/#i-txn-075) and [I-TXN-077](/kb/rules/i-txn-1/#i-txn-077). The inherited geography check uses sales company address selection even on subcontracting orders and receipts, independently of the mandatory billing address.

**Conditions**

- Taxes include a typed nonzero row.

**Evidence** [custom_transaction_controller.py L224–238](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L224-L238) `CustomGSTAccounts.validate`; [custom_transaction_controller.py L256–259](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L256-L259) `CustomGSTAccounts.validate_for_charge_type`; [custom_transaction_controller.py L160–168](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L160-L168) `CustomEwaybillController.validate_gst_details`; [custom_transaction_controller.py L203–203](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L203-L203) `CustomEwaybillController.validate_gst_details`; [transaction.py L308–312](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L308-L312) `GSTAccounts._company_address_field`; [transaction.py L437–450](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L437-L450) `GSTAccounts.validate_for_invalid_account_type`; [custom_transaction_controller.py L219–219](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L219-L219) `<module>`; [custom_transaction_controller.py L220–222](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L220-L222) `CustomGSTAccounts.__init__`

**Tests cited** `TestSubcontractingTransaction.test_subcontracting_validations`

---

<a id="i-txn-207"></a>

### I-TXN-207 · Allow qualifying self movements

`validation` · trigger `validate` · applies to Stock Entry, Asset Movement, Subcontracting Order, Subcontracting Receipt · India-specific · confidence high

Permit identical numbers on Asset Movement and nonreturn Material Transfer or Material Issue. Otherwise compare mapped company and party values only when the latter is populated.

**Conditions**

- A custom account comparison has nonzero GST rows.

**Refused when**

- Equal values without the exception block GST at the first GST row.

**Evidence** [custom_transaction_controller.py L240–254](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L240-L254) `CustomGSTAccounts.validate_for_same_party_gstin`; [__init__.py L1537–1564](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1537-L1564) `<module>`

**Tests cited** `TestEWaybill.test_e_waybill_for_stock_entry_same_gstin`

---

<a id="i-txn-208"></a>

### I-TXN-208 · Value each selected asset

`calculation` · trigger `validate` · applies to Asset Movement · India-specific · confidence high

Force quantity to one and replace taxable value with the current depreciated value. Use the numeric header value when depreciation is disabled or the first finance book’s value rounded at `net_purchase_amount` precision otherwise. Unlinked rows are skipped. Use [I-TXN-289](/kb/rules/i-txn-3/#i-txn-289) for both conversions. A depreciating asset requires a first finance book because this lookup passes no book.

**Conditions**

- Full validation runs and an asset link is present.
- The controller calls this step only when the movement is not bypassed ([I-TXN-199](/kb/rules/i-txn-2/#i-txn-199)) and waybill handling applies ([I-TXN-198](/kb/rules/i-txn-2/#i-txn-198)).
- An Asset Movement is bypassed by the common test, or when it has no `taxes`, no `bill_from_address` and no `bill_to_address`.

**Refused when**

- Without write access to any of Asset Value Adjustment, Asset Capitalization or Asset Repair the value request is refused.
- The specific Asset requires select access for select-only users or read access otherwise.

**Edge cases**

- Any value typed by the user is overwritten on each such validation. The form also fetches the value when an asset is picked, and sets zero when it is cleared ([I-TXN-309](/kb/rules/i-txn-3/#i-txn-309)).

**Formula**

Taxable value = depreciated value rounded at `taxable_value` precision for assets.

**Evidence** [asset_movement.py L49–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/asset_movement.py#L49-L60) `AssetMovementController.set_fields`; [asset.py L1592–1615](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1592-L1615) `<module>`; [asset.py L989–996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L989-L996) `<module>`; [custom_transaction_controller.py L123–132](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L123-L132) `CustomEwaybillController.validate`; [asset_movement.py L43–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/asset_movement.py#L43-L47) `AssetMovementController.ignore_gst_validations`

**Tests cited** `TestAssetMovementGST.test_taxable_value_always_follows_the_asset`

---

<a id="i-txn-209"></a>

### I-TXN-209 · Resolve missing movement item template

`defaulting` · trigger `validate, after_mapping` · applies to Asset Movement, Stock Entry, Subcontracting Order · India-specific · confidence high

Use company and tax category to search item taxes then successive item groups up to root. Keep enabled same-company templates effective by the context date, treating undated as earliest. With a nonzero maximum require the base rate inside the inclusive minimum and maximum. Prefer newest effective date then positive maximum per parent and category. Take the first matching category and stop at the first successful level, otherwise leave the result empty. These lookups supply no effective date or base rate, so use today and zero. Compare category text exactly and preserve original order among equal priorities. Assign the result to the child even when no match supplies a value.

**Conditions**

- An asset or mapped subcontracting item has an item code and no template. Asset rows also need an asset link.

**Porting notes**

- These callers supply no date or base rate and depend on framework defaults.

**Evidence** [asset_movement.py L49–67](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/asset_movement.py#L49-L67) `AssetMovementController.set_fields`; [subcontracting_transaction.py L54–66](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L54-L66) `update_item_tax_template`; [get_item_details.py L987–1008](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L987-L1008) `<module>`; [get_item_details.py L1029–1103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L1029-L1103) `<module>`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `<module>`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `<module>`

**Tests cited** `TestAssetMovementGST.test_item_tax_template_is_resolved_from_the_item`, `TestSubcontractingTransaction.test_item_tax_template_set_on_sco_items_from_po`, `TestSubcontractingTransaction.test_item_tax_template_not_overwritten_on_sco_items`, `TestSubcontractingTransaction.test_item_tax_template_set_on_se_items_from_sco`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-210"></a>

### I-TXN-210 · Shorten untouched asset series

`naming` · trigger `called-by:update_custom_fields` · applies to Asset Movement · India-specific · confidence high

Require Expression naming with ACC-ASM, four-digit year and five-digit sequence separated by hyphens. Install a system-generated autoname setter using ASM, two-digit year and five-digit sequence separated by hyphens without field validation. Announce the change in orange. Leave customized or existing document names alone.

**Conditions**

- GST Settings switches asset waybills on, no Property Setter exists for autoname or `naming_rule` and both metadata values still match the shipped defaults.

**Settings**

- GST Settings `enable_e_waybill_from_asset_movement` must change to enabled.

**Evidence** [asset_movement.py L94–123](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/asset_movement.py#L94-L123) `set_naming_for_e_waybill`; [asset_movement.py L14–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/asset_movement.py#L14-L22) `<module>`; [gst_settings.py L264–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L264-L269) `<module>`

---

<a id="i-txn-211"></a>

### I-TXN-211 · Replace purchase order taxes

`state` · trigger `after_mapping` · applies to Subcontracting Order · India-specific · confidence high

Clear template and rows even if GST validation is bypassed. If active install output taxes and then resolve missing item templates. Other sources are untouched.

**Conditions**

- The source is a Purchase Order.

**Evidence** [subcontracting_transaction.py L27–38](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L27-L38) `after_mapping_subcontracting_order`

**Tests cited** `TestSubcontractingTransaction.test_item_tax_template_set_on_sco_items_from_po`, `TestSubcontractingTransaction.test_item_tax_template_not_overwritten_on_sco_items`

---

<a id="i-txn-212"></a>

### I-TXN-212 · Derive subcontract output rates

`calculation` · trigger `after_mapping` · applies to Subcontracting Order · India-specific · confidence high

Find an enabled sales template tax row on its integrated account with the correct template parent type. Prefer default then most recently modified template and use the first rate or zero. Append On Net Total taxes using each account as its description and the corresponding component as GST type. Missing output configuration skips all additions. Use the first Output group per [I-TXN-048](/kb/rules/i-txn-1/#i-txn-048) without a separate template company filter. Use [I-TXN-089](/kb/rules/i-txn-1/#i-txn-089) for geography. The append loop does not skip a missing component account.

**Conditions**

- An active Purchase Order mapping under [I-TXN-211](/kb/rules/i-txn-2/#i-txn-211) finds an Output group.

**Formula**

Interstate integrated rate = selected rate. Local central and state rates each equal half that rate with no specified rounding.

**Evidence** [subcontracting_transaction.py L174–213](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L174-L213) `set_taxes`; [subcontracting_transaction.py L27–38](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L27-L38) `after_mapping_subcontracting_order`

**Tests cited** `TestSubcontractingTransaction.test_create_and_update_stock_entry`

---

<a id="i-txn-213"></a>

### I-TXN-213 · Fill only missing mapped templates

`defaulting` · trigger `after_mapping` · applies to Subcontracting Order, Stock Entry · India-specific · confidence high

Prefer source `tax_category`. Otherwise start with supplier category and use a populated supplier address category in preference when address determination uses billing. Pass target company and resolved category to cached item lookup only for coded rows without a template. The address basis defaults to Billing Address. The Stock Entry path has no GST bypass gate. Use [I-TXN-209](/kb/rules/i-txn-2/#i-txn-209) for template selection.

**Conditions**

- Items exist and the mapping requests item defaults. Stock targets require a Subcontracting Order or Purchase Order source.

**Settings**

- Accounts Settings `determine_address_tax_category_from` set to Shipping Address leaves supplier category because this call supplies no shipping address.

**Evidence** [subcontracting_transaction.py L41–66](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L41-L66) `update_item_tax_template`; [subcontracting_transaction.py L160–164](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L160-L164) `set_item_tax_template`; [party.py L836–857](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L836-L857) `<module>`; [accounts_settings.json L124–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L124-L130) `<module>`; [subcontracting_transaction.py L69–75](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L69-L75) `after_mapping_stock_entry`

**Tests cited** `TestSubcontractingTransaction.test_item_tax_template_set_on_sco_items_from_po`, `TestSubcontractingTransaction.test_item_tax_template_not_overwritten_on_sco_items`, `TestSubcontractingTransaction.test_item_tax_template_set_on_se_items_from_sco`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-214"></a>

### I-TXN-214 · Prepare mapped stock movement

`state` · trigger `after_mapping` · applies to Stock Entry · India-specific · confidence high

Clear taxes and template unless the source is Subcontracting Order. Consider item defaults next. For Subcontracting Inward Order fill only blank bill-from and bill-to addresses from company and customer defaults. Use address mapping for other sources. Finally replace `place_of_supply` only when derivation succeeds. For defaults use enabled dynamic links ordered by primary flag descending, taking one per party or null. Apply [I-TXN-085](/kb/rules/i-txn-1/#i-txn-085) after the address writes even on unsupported source types.

**Conditions**

- The target is a mapped Stock Entry.

**Evidence** [subcontracting_transaction.py L69–83](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L69-L83) `after_mapping_stock_entry`; [subcontracting_transaction.py L100–106](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L100-L106) `set_address_for_subcontracting_inward`; [address.py L143–160](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L143-L160) `<module>`

**Tests cited** `TestAddressMappingAfterMapping.test_sco_to_se_place_of_supply_follows_bill_to`, `TestSubcontractingInwardOrder.test_subcontracting_delivery_address_mapping`, `TestSubcontractingInwardOrder.test_return_raw_material_address_mapping`

---

<a id="i-txn-215"></a>

### I-TXN-215 · Orient mapped billing and shipping

`defaulting` · trigger `after_mapping` · applies to Stock Entry · India-specific · confidence high

Use company, customer, dispatch and shipping addresses for Sales Invoice and Delivery Note. Use supplier, billing, dispatch and shipping for purchase invoices, receipts and subcontracting orders or receipts. Stock Entry and Asset Movement supply their four direct roles. Copy the two associated billing GSTINs as well. Swap billing sides with registrations and shipping sides only for Subcontracting Order or Purchase Receipt mapped to Material Transfer or Send to Subcontractor with `is_return` equal to zero. Unsupported sources leave roles alone. For sales the shipping fields are `dispatch_address_name` and `shipping_address_name`. For buying use `dispatch_address` and `shipping_address`. Copy all six values even when blank.

**Conditions**

- The source has a supported address mapping.

**Evidence** [subcontracting_transaction.py L86–97](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L86-L97) `update_address_fields`; [subcontracting_transaction.py L109–157](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L109-L157) `get_mapped_address`; [e_waybill.py L20–58](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L20-L58) `<module>`

**Tests cited** `TestAddressMappingAfterMapping.test_sco_to_se_send_to_subcontractor`, `TestAddressMappingAfterMapping.test_sco_to_se_material_transfer_return`, `TestAddressMappingAfterMapping.test_pr_to_se_material_transfer`, `TestAddressMappingAfterMapping.test_se_to_se_material_transfer`

---

<a id="i-txn-216"></a>

### I-TXN-216 · Carry custom tax children

`defaulting` · trigger `before_mapping` · applies to Subcontracting Receipt · India-specific · confidence high

Install a same-type mapping for India Compliance Taxes and Charges with `add_if_empty` enabled. This requests addition only when the target collection is empty.

**Conditions**

- A receipt table mapping is being prepared.

**Evidence** [subcontracting_transaction.py L167–171](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L167-L171) `before_mapping_subcontracting_receipt`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-217"></a>

### I-TXN-217 · Enforce original references

`validation` · trigger `before_save, before_submit` · applies to Subcontracting Receipt, Stock Entry · India-specific · confidence high

Deduplicate populated `doc_references`. Missing references produce a yellow ITC-04 reminder only on a receipt. Other purposes and return combinations skip the check. Use [I-TXN-040](/kb/rules/i-txn-1/#i-txn-040) directly, independently of the movement address or waybill eligibility tests.

**Conditions**

- Shared GST validation is active and this is a returning Material Transfer Stock Entry before submission or a nonreturn Subcontracting Receipt before save.

**Refused when**

- A returning material transfer without references cannot submit until an original document is selected for ITC-04.

**Evidence** [subcontracting_transaction.py L267–288](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L267-L288) `validate_doc_references`; [hooks.py L294–299](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L294-L299) `<module>`; [hooks.py L308–314](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L308-L314) `<module>`

**Tests cited** `TestSubcontractingTransaction.test_validation_for_doc_references`

---

<a id="i-txn-218"></a>

### I-TXN-218 · Remove duplicate reference pairs

`state` · trigger `before_save, before_submit` · applies to Subcontracting Receipt, Stock Entry · India-specific · confidence high

When reference validation finds entries in `doc_references`, it collects the unique pairs of `link_doctype` and `link_name` in first-occurrence order. Only if a pair occurred more than once is the table rebuilt, one row per unique pair, keeping only those two fields and dropping all other row data. A table without duplicates is left untouched.

**Conditions**

- GST validation is not bypassed.
- The document is a return Stock Entry with purpose Material Transfer, or a Subcontracting Receipt that is not a return ([I-TXN-217](/kb/rules/i-txn-2/#i-txn-217)).

**Evidence** [subcontracting_transaction.py L394–409](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L394-L409) `remove_duplicates`; [subcontracting_transaction.py L267–282](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L267-L282) `validate_doc_references`; [hooks.py L293–298](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L293-L298) `<module>`; [hooks.py L308–314](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L308-L314) `<module>`; [subcontracting_transaction.py L267–277](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L267-L277) `validate_doc_references`

**Tests cited** `TestSubcontractingTransaction.test_validation_for_doc_references`

---

<a id="i-txn-219"></a>

### I-TXN-219 · Suggest original movements

`integration` · trigger `api:india_compliance.gst_india.overrides.subcontracting_transaction.get_relevant_references, client: fetch_original_doc_ref on Subcontracting Receipt` · applies to Subcontracting Receipt, Stock Entry · India-specific · confidence high

This method proposes the original movements to reference for ITC-04 reporting. It parses text filters and runs two searches: submitted return receipts ([I-TXN-220](/kb/rules/i-txn-2/#i-txn-220)) and dispatches to the subcontractor restricted to the listed subcontracting orders ([I-TXN-221](/kb/rules/i-txn-2/#i-txn-221)). It returns only the first column, the document names, grouped under `Subcontracting Receipt` and `Stock Entry`. Visibility comes from the permission checks of the two list searches. The browser sends the supplier, supplied items, received items and subcontracting orders, then appends each returned document to `doc_references` unless that type and name are already there.

**Conditions**

- Filters may arrive as JSON text or structured data.

**Evidence** [subcontracting_transaction.py L291–310](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L291-L310) `get_relevant_references`; [subcontracting_receipt.js L80–105](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/subcontracting_receipt.js#L80-L105) `<module>`

---

<a id="i-txn-220"></a>

### I-TXN-220 · Search returned receipts

`integration` · trigger `api:india_compliance.gst_india.overrides.subcontracting_transaction.get_subcontracting_receipt_references, client: link_name search in doc_references on Subcontracting Receipt, called-by:get_relevant_references` · applies to Subcontracting Receipt, Stock Entry · India-specific · confidence high

Use a sanitized permission-aware list of submitted returns for that supplier with receipt items in both requested sets. Optionally constrain name by a contains pattern. Group by name and return name and posting date. The supplied start and page length are not forwarded. Apply [I-TXN-281](/kb/rules/i-txn-3/#i-txn-281) through [I-TXN-283](/kb/rules/i-txn-3/#i-txn-283) for the search wrapper, mapping requirement and positional output.

**Conditions**

- The supplied filters identify supplier, received items and subcontracting orders.

**Edge cases**

- The browser builds the filters from the form: the supplier, the unique `subcontracting_order` values of the item rows and the unique item codes of those rows.

**Evidence** [subcontracting_transaction.py L315–348](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L315-L348) `get_subcontracting_receipt_references`; [subcontracting_transaction.py L313–314](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L313-L314) `<module>`; [subcontracting_receipt.js L30–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/subcontracting_receipt.js#L30-L53) `<module>`; [subcontracting_receipt.js L132–138](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/subcontracting_receipt.js#L132-L138) `<module>`; [subcontracting_transaction.py L297–304](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L297-L304) `get_relevant_references`

---

<a id="i-txn-221"></a>

### I-TXN-221 · Search subcontract dispatches

`integration` · trigger `api:india_compliance.gst_india.overrides.subcontracting_transaction.get_stock_entry_references, client: link_name search in doc_references on Stock Entry and Subcontracting Receipt` · applies to Subcontracting Receipt, Stock Entry · India-specific · confidence high

This search lists submitted stock entries with purpose Send to Subcontractor for the given supplier that contain any of the supplied item codes, optionally filtered by part of the name (`txt`). When `only_linked_references` is true the entry must belong to one of the given subcontracting orders; otherwise an entry with no subcontracting order is also accepted. Rows are grouped by name and returned positionally as name, posting date and subcontracting order, limited by the permission-aware list call. The search field, start and page length arguments are ignored, so there is no pagination. The default ordering and row limit are in [I-TXN-301](/kb/rules/i-txn-3/#i-txn-301).

**Conditions**

- The supplied filters identify supplier, supplied items and subcontracting orders.
- `only_linked_references` is off by default; the reference proposal of [I-TXN-219](/kb/rules/i-txn-2/#i-txn-219) turns it on.

**Edge cases**

- Unlike the receipt search, this method has no input-sanitizing wrapper and converts the filters directly to a mapping.
- The Stock Entry form passes its own single `subcontracting_order` as the order list.

**Porting notes**

- The query accepts start and page length but does not pass either value to the database. Only the combined method explicitly parses a text filter before the lookup.

**Evidence** [subcontracting_transaction.py L351–391](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L351-L391) `get_stock_entry_references`; [stock_entry.json L846–847](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.json#L846-L847) `<module>`; [stock_entry.js L32–40](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/stock_entry.js#L32-L40) `<module>`

---

<a id="i-txn-222"></a>

### I-TXN-222 · Reset inward material additions

`state` · trigger `validate` · applies to Stock Entry · India-specific · confidence high

Zero `additional_taxable_value` on every item first. Recompute it only for Subcontracting Delivery or Return Raw Material to Customer. All other purposes keep zero. The reset runs from the movement controller even when GST validation is ignored or the e-waybill feature is off, because all three paths of `validate` call `set_taxes_and_totals`.

**Conditions**

- A Stock Entry has items.

**Evidence** [taxes_controller.py L173–185](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L173-L185) `CustomTaxController.set_additional_taxable_value`; [subcontracting_transaction.py L412–418](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L412-L418) `set_subcontracting_inward_taxable_value`; [custom_transaction_controller.py L120–143](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L120-L143) `CustomEwaybillController.validate`

**Tests cited** `TestSubcontractingInwardOrder.test_additional_taxable_value_only_for_inward_purposes`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-223"></a>

### I-TXN-223 · Allocate consumed customer materials

`calculation` · trigger `validate` · applies to Stock Entry · India-specific · confidence high

On a Stock Entry with purpose Subcontracting Delivery, the value of customer-supplied materials consumed in each finished good is added to the delivered row's `additional_taxable_value`. The system collects the distinct `scio_detail` links of the item rows, reads the customer-provided received-item rows of the Subcontracting Inward Order that reference them, and sums `rate` times `consumed_qty` for each link. It reads `produced_qty` for each link from the order item. Each delivered row gets that material cost divided by `produced_qty` and multiplied by its `transfer_qty`, rounded to the field's precision. The item's taxable value later becomes its amount plus this addition.

**Conditions**

- The Stock Entry purpose is Subcontracting Delivery.
- At least one item row has `scio_detail` and at least one customer-provided received row references those links.
- It runs on every validation of the Stock Entry, including when GST validation is bypassed or no e-Waybill applies.

**Steps**

1. Stop if no item row has a link, or if no customer-provided received rows exist for the links.
2. Sum material cost per link.
3. For each item row skip it when its link has no material cost; if the cost is nonzero but nothing has been produced, leave the addition at zero and remember the row.
4. After the loop show one yellow alert listing the remembered rows.

**Edge cases**

- Rows without a link, rows for secondary items with no customer materials and links with zero consumption keep zero without a message.
- The queries do not filter by document status.
- Several delivery rows for the same finished good each receive a share proportional to their own quantity.

**Formula**

Addition = round(sum of rate x consumed_qty for the link / produced_qty x transfer_qty).

**Evidence** [subcontracting_transaction.py L421–482](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L421-L482) `_set_subcontracting_delivery_additional_value`; [stock_entry.py L36–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/stock_entry.py#L36-L37) `validate`; [custom_transaction_controller.py L120–132](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L120-L132) `CustomEwaybillController.validate`; [taxes_controller.py L119–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L119-L124) `CustomTaxController.set_taxes_and_totals`; [taxes_controller.py L163–171](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L163-L171) `CustomTaxController.update_item_taxable_value`; [taxes_controller.py L173–185](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L173-L185) `CustomTaxController.set_additional_taxable_value`; [subcontracting_transaction.py L412–418](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L412-L418) `set_subcontracting_inward_taxable_value`

**Tests cited** `TestSubcontractingInwardOrder.test_subcontracting_delivery_taxable_value`, `TestSubcontractingInwardOrder.test_subcontracting_delivery_multi_rate_receipts`, `TestSubcontractingInwardOrder.test_subcontracting_delivery_partial_no_double_count`

---

<a id="i-txn-224"></a>

### I-TXN-224 · Restore declared material return value

`calculation` · trigger `validate` · applies to Stock Entry · India-specific · confidence high

On a Stock Entry with purpose Return Raw Material to Customer, each row linked to a customer-provided received item of the Subcontracting Inward Order is valued at the declared rate of that order row. The system sets `additional_taxable_value` to rate times `transfer_qty` minus the row `amount`, rounded to the field's precision. The amount added may be negative. Since taxable value is amount plus addition, the row's taxable value becomes the declared value.

**Conditions**

- The purpose is Return Raw Material to Customer.
- An item row's `scio_detail` equals the name of a received-item row with `is_customer_provided_item` set.
- It runs on every validation of the Stock Entry, including when GST validation is bypassed or no e-Waybill applies.

**Edge cases**

- The whole step is skipped when no item has a link or no linked customer-provided row is found.
- Rows for self-procured material (no matching rate row) keep zero.
- A matching row whose rate is empty or zero gives an addition of minus the amount, so the taxable value becomes zero.

**Formula**

Addition = round(rate x transfer_qty - amount).

**Evidence** [subcontracting_transaction.py L485–515](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L485-L515) `_set_return_raw_material_additional_value`; [stock_entry.py L36–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/stock_entry.py#L36-L37) `validate`; [custom_transaction_controller.py L120–132](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L120-L132) `CustomEwaybillController.validate`; [taxes_controller.py L119–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L119-L124) `CustomTaxController.set_taxes_and_totals`; [taxes_controller.py L163–171](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L163-L171) `CustomTaxController.update_item_taxable_value`; [taxes_controller.py L173–185](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L173-L185) `CustomTaxController.set_additional_taxable_value`; [subcontracting_transaction.py L412–418](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L412-L418) `set_subcontracting_inward_taxable_value`

**Tests cited** `TestSubcontractingInwardOrder.test_return_raw_material_taxable_value_is_declared_value`, `TestSubcontractingInwardOrder.test_valuation_uses_weighted_average_of_receipts`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-225"></a>

### I-TXN-225 · Run mapped movement totals

`state` · trigger `validate` · applies to Subcontracting Order, Subcontracting Receipt, Asset Movement, Stock Entry · India-specific · confidence high

Default to identity field names and zero for absent keys. Read asset amount from `taxable_value`. The order and receipt `total_taxable_value` mapping points to total and the stock mapping keeps its name. Refresh rates, additional values, taxable values, tax amounts and base grand total in that order. The `total_taxable_value` mapping is never read by this controller, which only looks up `amount`, `total_taxes` and `base_grand_total`. A default applies only when the key is absent, so a key that is present with no value is returned as empty.

**Conditions**

- The custom tax controller receives a document and optional field map.

**Porting notes**

- The total taxable calculation itself sums rows and does not assign the mapped total field.

**Evidence** [taxes_controller.py L103–113](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L103-L113) `CustomTaxController.__init__`; [taxes_controller.py L119–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L119-L124) `CustomTaxController.set_taxes_and_totals`; [taxes_controller.py L274–280](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L274-L280) `CustomTaxController.get_value`; [taxes_controller.py L282–283](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L282-L283) `CustomTaxController.get_fieldname`; [custom_transaction_controller.py L33–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L33-L33) `<module>`; [stock_entry.py L8–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/stock_entry.py#L8-L8) `<module>`; [asset_movement.py L12–12](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/asset_movement.py#L12-L12) `<module>`; [stock_entry.py L8–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/stock_entry.py#L8-L8) `<module>`; [asset_movement.py L12–12](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/asset_movement.py#L12-L12) `<module>`; [custom_transaction_controller.py L33–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L33-L33) `<module>`; [taxes_controller.py L204–204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L204-L204) `CustomTaxController.update_tax_amount`

**Tests cited** `TestAssetMovementGST.test_taxes_populate_from_template_and_flow_to_asset_rows`, `TestCustomTaxController.test_taxes_calculation_when_item_is_null`

---

<a id="i-txn-226"></a>

### I-TXN-226 · Refresh selected custom rates

`integration` · trigger `api:india_compliance.gst_india.utils.taxes_controller.set_item_wise_tax_rates` · applies to Subcontracting Order, Subcontracting Receipt, Asset Movement, Stock Entry · India-specific · confidence high

Decode the document and select assets for Asset Movement or items otherwise, defaulting missing item and tax tables to empty. Independently restrict each collection by exact row name when supplied. Refresh rates and append the changed document to the response without saving or an explicit permission check. The browser calls this method only when the tax table has rows: for one item row when its `item_tax_template` is set, for one tax row when its `account_head` changes or its `charge_type` changes to a type other than Actual, and for everything after a tax template is loaded. A tax name that matches no row leaves no account heads, so nothing is changed.

**Conditions**

- A caller provides document JSON and optionally `item_name` or `tax_name`.

**Porting notes**

- The method trusts the client-supplied document and reads template rates with the unrestricted list helper, so any signed-in caller can obtain the rates of a named template and account.

**Evidence** [taxes_controller.py L91–99](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L91-L99) `set_item_wise_tax_rates`; [taxes_controller.py L243–258](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L243-L258) `CustomTaxController.get_rows_to_update`; [taxes_controller.py L116–117](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L116-L117) `CustomTaxController._items`; [__init__.py L1528–1534](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1528-L1534) `<module>`; [taxes_controller.js L111–130](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/taxes_controller.js#L111-L130) `<module>`; [taxes_controller.js L241–287](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/taxes_controller.js#L241-L287) `<module>`; [taxes_controller.js L75–80](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/taxes_controller.js#L75-L80) `<module>`; [taxes_controller.py L130–133](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L130-L133) `CustomTaxController.set_item_wise_tax_rates`; [taxes_controller.py L231–238](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L231-L238) `CustomTaxController.get_item_tax_map`

**Tests cited** `TestCustomTaxController.test_get_rows_to_update_defaults_empty_items_to_list`, `TestCustomTaxController.test_get_rows_to_update_filters_by_name`, `TestCustomTaxController.test_get_items_fieldname_defaults_to_items`, `TestCustomTaxController.test_get_items_fieldname_for_asset_movement`, `TestCustomTaxController.test_get_rows_to_update_reads_assets_for_asset_movement`

---

<a id="i-txn-227"></a>

### I-TXN-227 · Index template rate overrides

`defaulting` · trigger `validate, before_validate, api:india_compliance.gst_india.utils.taxes_controller.set_item_wise_tax_rates` · applies to Subcontracting Order, Subcontracting Receipt, Asset Movement, Stock Entry, Bill of Entry · India-specific · confidence high

Parse distinct template and account collections. With no templates return an empty map. Otherwise select Item Tax Template Detail records matching both sets and index rates by template and account joined with a comma. Later duplicates win. No heads stops rate updating. Run for movement validation even on bypass, for the rate refresh API using only the optional item and tax name selections in [I-TXN-226](/kb/rules/i-txn-2/#i-txn-226), and for Bill of Entry before validation after its template check. The distinct sets retain empty values. The detail query specifies no order or limit. An empty account set returns before template lookup. The unrestricted lookup uses [I-TXN-301](/kb/rules/i-txn-3/#i-txn-301) with creation descending by default.

**Conditions**

- The controller is refreshing rates for the selected rows. Only a nonempty account set proceeds to the index.

**Evidence** [taxes_controller.py L126–137](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L126-L137) `CustomTaxController.set_item_wise_tax_rates`; [taxes_controller.py L211–241](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L211-L241) `CustomTaxController.get_item_tax_map`; [taxes_controller.py L119–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L119-L124) `CustomTaxController.set_taxes_and_totals`; [taxes_controller.py L243–258](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L243-L258) `CustomTaxController.get_rows_to_update`; [bill_of_entry.py L67–68](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L67-L68) `<module>`; [bill_of_entry.py L131–136](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L131-L136) `<module>`; [custom_transaction_controller.py L120–132](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L120-L132) `CustomEwaybillController.validate`; [item_tax_template_detail.json L47–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/item_tax_template_detail/item_tax_template_detail.json#L47-L48) `<module>`; [taxes_controller.py L91–91](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L91-L91) `<module>`; [taxes_controller.py L92–99](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L92-L99) `set_item_wise_tax_rates`

**Tests cited** `TestAssetMovementGST.test_item_tax_template_is_resolved_from_the_item`, `TestAssetMovementGST.test_taxes_populate_from_template_and_flow_to_asset_rows`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="i-txn-228"></a>

### I-TXN-228 · Maintain per-item rate JSON

`state` · trigger `validate, before_validate, api:india_compliance.gst_india.utils.taxes_controller.set_item_wise_tax_rates` · applies to Subcontracting Order, Subcontracting Receipt, Asset Movement, Stock Entry, Bill of Entry · India-specific · confidence high

For Actual force rate zero and preserve manual `item_wise_tax_rates`, supplying an empty JSON object only when absent. For other rows without selected items clear the entire map. Otherwise parse the current map or start empty, replace selected item-name keys with template overrides or tax row rate when missing and serialize, retaining other keys. Run for movement validation even on bypass, for the rate refresh API using only the optional item and tax name selections in [I-TXN-226](/kb/rules/i-txn-2/#i-txn-226), and for Bill of Entry before validation after its template check. An unmatched item filter therefore clears every selected nonactual map. A blank name filter selects all rows. A template entry wins over the row rate even when the template rate is zero. An item without a template, or whose template has no entry for the account head, receives the row `rate`. Keys for item rows that no longer exist are not removed.

**Conditions**

- Selected tax rows exist.

**Evidence** [taxes_controller.py L138–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L138-L161) `CustomTaxController.set_item_wise_tax_rates`; [taxes_controller.py L119–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L119-L124) `CustomTaxController.set_taxes_and_totals`; [taxes_controller.py L243–258](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L243-L258) `CustomTaxController.get_rows_to_update`; [bill_of_entry.py L67–68](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L67-L68) `<module>`; [bill_of_entry.py L131–136](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L131-L136) `<module>`; [custom_transaction_controller.py L120–132](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L120-L132) `CustomEwaybillController.validate`; [taxes_controller.py L91–91](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L91-L91) `<module>`; [taxes_controller.py L92–99](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L92-L99) `set_item_wise_tax_rates`; [taxes_controller.py L231–241](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L231-L241) `CustomTaxController.get_item_tax_map`

**Tests cited** `TestAssetMovementGST.test_taxes_populate_from_template_and_flow_to_asset_rows`, `TestCustomTaxController.test_taxes_calculation_when_item_is_null`

---

<a id="i-txn-229"></a>

### I-TXN-229 · Compute movement taxable value

`calculation` · trigger `validate` · applies to Subcontracting Order, Subcontracting Receipt, Asset Movement, Stock Entry · India-specific · confidence high

Read the mapped amount and optional `additional_taxable_value` as numbers with null or missing values treated as zero. Round each separately at the item table’s `taxable_value` precision and store their sum. Apply [I-TXN-289](/kb/rules/i-txn-3/#i-txn-289) before addition with no final rerounding. The `amount` name is `amount` on stock and subcontracting rows and is mapped to `taxable_value` on asset rows. An `additional_taxable_value` already on a row of a document other than a Stock Entry is added as it stands, because only Stock Entry rows are reset.

**Conditions**

- Each movement item is being totaled.

**Formula**

Taxable value = rounded amount plus rounded additional value.

**Evidence** [taxes_controller.py L163–171](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L163-L171) `CustomTaxController.update_item_taxable_value`; [taxes_controller.py L274–280](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L274-L280) `CustomTaxController.get_value`; [asset_movement.py L12–12](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/asset_movement.py#L12-L12) `<module>`; [taxes_controller.py L173–178](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L173-L178) `CustomTaxController.set_additional_taxable_value`

**Tests cited** `TestAssetMovementGST.test_taxable_value_always_follows_the_asset`, `TestCustomTaxController.test_taxes_calculation_when_item_is_null`, `TestSubcontractingInwardOrder.test_subcontracting_delivery_taxable_value`

---

<a id="i-txn-230"></a>

### I-TXN-230 · Calculate movement taxes

`calculation` · trigger `validate, before_validate` · applies to Subcontracting Order, Subcontracting Receipt, Asset Movement, Stock Entry, Bill of Entry · India-specific · confidence high

Use numeric `tax_amount` directly for Actual. Otherwise parse per-item rates, using zero for missing names, and sum across items. Round nonactual amounts on regional round-off accounts to whole units using native nearest-even rounding. Accumulate signed `total_taxes` without a separate deduction branch and write each `base_total` as all item values plus tax so far. Start with no rounding heads. Only for India with GST rounding enabled and no nonzero numeric conversion rate other than one, append the company’s configured GST heads under [I-TXN-111](/kb/rules/i-txn-1/#i-txn-111). Use [I-TXN-289](/kb/rules/i-txn-3/#i-txn-289) without precision for Actual and rate conversions. Bill of Entry also uses this calculation after setting each taxable value to assessable value plus customs duty, then adds total duties and total taxes for the payable amount. The customs calculation also stores total customs duty and the sum of taxable values on the header. Every charge type other than Actual and On Item Quantity is computed from the taxable value, including types that in other documents build on a previous row. An item with no entry in the map contributes zero on the server. Neither the running total nor `base_total` is rounded again. The browser copy of this calculation differs: it falls back to the row `rate` when an item has no entry and rounds with `Math.round`, so halves can differ from the server result.

**Conditions**

- Movement validation computes totals even on bypass, or Bill of Entry reaches tax calculation before validation. Only nonactual rows on qualifying regional accounts round to whole units.

**Settings**

- GST Settings `round_off_gst_values` defaults off. A numeric `conversion_rate` other than zero or one prevents rounding even when enabled.

**Refused when**

- The account list helper refuses an empty company and asks for one to be selected. It is reached only after the company country lookup has returned India, so a company is present in practice.

**Formula**

Item contribution = rate times `qty` for On Item Quantity, otherwise rate times (`taxable_value` divided by 100).

**Evidence** [taxes_controller.py L187–204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L187-L204) `CustomTaxController.update_tax_amount`; [taxes_controller.py L260–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L260-L269) `CustomTaxController.get_tax_amount`; [taxes_controller.py L271–272](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L271-L272) `CustomTaxController.calculate_total_taxable_value`; [taxes_and_totals.py L1487–1492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1487-L1492) `<module>`; [hooks.py L378–382](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L378-L382) `<module>`; [transaction.py L785–801](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L785-L801) `get_regional_round_off_accounts`; [transaction.py L804–809](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L804-L809) `_is_multicurrency_doc`; [__init__.py L898–917](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L898-L917) `<module>`; [gst_settings.json L108–113](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L108-L113) `<module>`; [bill_of_entry.py L67–68](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L67-L68) `<module>`; [bill_of_entry.py L131–153](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L131-L153) `<module>`; [taxes_controller.py L282–283](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L282-L283) `CustomTaxController.get_fieldname`; [custom_transaction_controller.py L120–132](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L120-L132) `CustomEwaybillController.validate`; [taxes_controller.js L163–181](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/taxes_controller.js#L163-L181) `<module>`; [taxes_controller.js L203–216](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/taxes_controller.js#L203-L216) `<module>`

**Tests cited** `TestAssetMovementGST.test_taxes_populate_from_template_and_flow_to_asset_rows`, `TestCustomTaxController.test_taxes_calculation_when_item_is_null`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="i-txn-231"></a>

### I-TXN-231 · Set movement grand total

`calculation` · trigger `validate` · applies to Subcontracting Order, Subcontracting Receipt, Asset Movement, Stock Entry · India-specific · confidence high

Sum every item taxable value and add mapped total taxes. Store the result in the mapped base grand total field without additional rounding or exchange conversion.

**Conditions**

- Movement taxes have been calculated.

**Edge cases**

- With no tax rows the total tax is zero and the grand total is the sum of taxable values.
- When the e-waybill is not applicable, the later save step clears the tax rows but does not recompute these stored totals, so they can still include the removed taxes.

**Formula**

`base_grand_total` = sum of `taxable_value` plus `total_taxes`.

**Evidence** [taxes_controller.py L206–208](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L206-L208) `CustomTaxController.update_base_grand_total`; [taxes_controller.py L271–272](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L271-L272) `CustomTaxController.calculate_total_taxable_value`; [taxes_controller.py L274–280](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L274-L280) `CustomTaxController.get_value`; [taxes_controller.py L282–283](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L282-L283) `CustomTaxController.get_fieldname`; [custom_transaction_controller.py L145–149](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L145-L149) `CustomEwaybillController.before_save`; [taxes_controller.py L188–204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L188-L204) `CustomTaxController.update_tax_amount`

**Tests cited** `TestAssetMovementGST.test_taxes_populate_from_template_and_flow_to_asset_rows`, `TestCustomTaxController.test_taxes_calculation_when_item_is_null`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-232"></a>

### I-TXN-232 · Restrict custom charges to GST

`validation` · trigger `validate` · applies to Stock Entry, Asset Movement, Subcontracting Order, Subcontracting Receipt · India-specific · confidence high

Check each such head against the company’s entire configured GST account list. Zero amounts bypass this test. Fetch all populated component accounts for the company before scanning, even on an empty table.

**Conditions**

- Custom tax validation is active and the row amount is nonzero.
- The movement controller reaches this check only on Stock Entry, Asset Movement, Subcontracting Order and Subcontracting Receipt validation when GST validation is not ignored and the e-waybill is applicable, which needs `enable_api` and `enable_e_waybill` (a Stock Entry also restricts the purpose). It runs after GST tax types are set and tests the amounts just computed, so a row that rounded to zero passes.

**Refused when**

- An unconfigured head stops saving with the row and document type and requires a GST account.
- Missing company blocks account lookup and requires a selection.

**Evidence** [taxes_controller.py L286–293](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L286-L293) `validate_taxes`; [__init__.py L898–917](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L898-L917) `<module>`; [__init__.py L15–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L21) `<module>`; [custom_transaction_controller.py L120–143](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L120-L143) `CustomEwaybillController.validate`; [custom_transaction_controller.py L109–112](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L109-L112) `CustomEwaybillController.is_e_waybill_applicable`; [stock_entry.py L16–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/stock_entry.py#L16-L19) `StockEntryController.is_e_waybill_applicable`

**Tests cited** `TestSubcontractingTransaction.test_subcontracting_validations`

---

<a id="i-txn-233"></a>

### I-TXN-233 · Expand live rate maps

`state` · trigger `validate` · applies to Subcontracting Order, Subcontracting Receipt, Asset Movement, Stock Entry, Bill of Entry · India-specific · confidence high

Set ordinary item treatments before updating custom components. Use `tax_amount` as the row total and `item_wise_tax_rates` as the rate source. Lookup by item name has no fallback. Reset temporary details and expand each typed row’s map to item, tax and rate triples, skipping missing item names. Bill of Entry also calls this after its invoice and tax checks and reconciliation reset. Follow [I-TXN-099](/kb/rules/i-txn-1/#i-txn-099) through [I-TXN-109](/kb/rules/i-txn-1/#i-txn-109) for treatment and live arithmetic with the custom row total. The temporary list starts empty. Duplicate row names select the last item.

**Conditions**

- Full movement validation passes the detail checks or Bill of Entry validation reaches item updates.

**Evidence** [taxes_controller.py L85–88](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L85-L88) `update_gst_details`; [taxes_controller.py L23–24](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L23-L24) `CustomItemGSTDetails.tax_amount_field`; [taxes_controller.py L27–28](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L27-L28) `CustomItemGSTDetails.tax_details_field`; [taxes_controller.py L30–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L30-L35) `CustomItemGSTDetails.get_item_tax_rate`; [taxes_controller.py L37–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L37-L59) `CustomItemGSTDetails.set_temp_item_wise_tax_detail_object`; [bill_of_entry.py L73–79](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L73-L79) `<module>`

**Tests cited** `TestAssetMovementGST.test_taxes_populate_from_template_and_flow_to_asset_rows`

---

<a id="i-txn-234"></a>

### I-TXN-234 · Expand stored movement rates

`state` · trigger `called-by:ItemGSTDetails.get` · applies to Subcontracting Order, Subcontracting Receipt, Asset Movement, Stock Entry, Bill of Entry · India-specific · confidence high

Replace `item_wise_tax_details` with one `item_row`, `tax_row` and rate triple per map entry on typed rows. Preserve unresolved item names here for the later bulk join to discard. Use the custom `tax_amount` basis and [I-TXN-108](/kb/rules/i-txn-1/#i-txn-108) for the join and allocation.

**Conditions**

- Bulk reconstruction reads custom taxes.

**Porting notes**

- The migration caller compiles rows in batches, skips empty results and commits each populated batch independently.

**Evidence** [taxes_controller.py L61–82](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L61-L82) `CustomItemGSTDetails.build_item_wise_tax_detail_from_data`; [taxes_controller.py L27–28](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L27-L28) `CustomItemGSTDetails.tax_details_field`; [update_item_gst_details_and_gst_trearment_in_bill_of_entry.py L62–82](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/v14/update_item_gst_details_and_gst_trearment_in_bill_of_entry.py#L62-L82) `update_gst_details`; [taxes_controller.py L23–24](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L23-L24) `CustomItemGSTDetails.tax_amount_field`

**Tests cited** `TestAssetMovementGST.test_hsn_wise_gst_breakup`

---

<a id="i-txn-235"></a>

### I-TXN-235 · Initialize electronic transaction context

`defaulting` · trigger `called-by:GSTTransactionData` · applies to e-Invoice, e-Waybill · India-specific · confidence high

Load cached GST Settings and sandbox mode and start an empty detail mapping. Use `customer_name` except on Purchase Invoice, Purchase Receipt, Subcontracting Receipt and Stock Entry where `supplier_name` is preferred. A Stock Entry missing that name with a `subcontracting_inward_order` uses its customer name. Use assets for Asset Movement and items otherwise, and `posting_date` before `transaction_date`. Sandbox mode defaults off. The retained lookup field follows [I-TXN-277](/kb/rules/i-txn-3/#i-txn-277).

**Conditions**

- An electronic transaction builder is constructed.

**Settings**

- GST Settings `sandbox_mode` is captured when the builder is created.

**Evidence** [transaction_data.py L39–67](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L39-L67) `GSTTransactionData.__init__`; [transaction_data.py L70–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L70-L72) `GSTTransactionData._items`; [transaction_data.py L75–77](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L75-L77) `GSTTransactionData._document_date`; [__init__.py L1528–1534](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1528-L1534) `<module>`; [gst_settings.json L322–328](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L322-L328) `<module>`

**Tests cited** `TestSubcontractingInwardEWaybill.test_e_waybill_data_for_subcontracting_delivery`, `TestSubcontractingInwardEWaybill.test_e_waybill_data_for_return_raw_material`

---

<a id="i-txn-236"></a>

### I-TXN-236 · Round payload values symmetrically

`calculation` · trigger `called-by:GSTTransactionData` · applies to e-Invoice, e-Waybill · India-specific · confidence high

Round the absolute value by the system method then negate only a nonzero result for negative input. See [I-TXN-237](/kb/rules/i-txn-2/#i-txn-237) for alternative methods. Legacy rounding scales by a power of ten, rounds to eight decimals, then rounds to an integer and rescales. Exact halves go to even at zero precision and upward otherwise.

**Conditions**

- A numeric payload field is rounded, normally to two places.

**Settings**

- System Settings `rounding_method` defaults to legacy banker rounding and can select banker or commercial rounding.

**Refused when**

- An unknown rounding method raises an invalid method error.

**Formula**

Result = sign of input times rounded magnitude, with unsigned zero.

**Evidence** [transaction_data.py L523–526](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L523-L526) `GSTTransactionData.rounded`; [data.py L1242–1279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1279) `<module>`

**Tests cited** `TestTransactionData.test_rounded_is_symmetric_about_zero`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-237"></a>

### I-TXN-237 · Apply configured numeric alternatives

`calculation` · trigger `called-by:GSTTransactionData` · applies to e-Invoice, e-Waybill · India-specific · confidence high

Commercial rounding adjusts by one floating point spacing away from zero before native rounding. For finite values with spacing at least a quarter of a rounding step instead quantize the exact floating value in decimal with half up. Banker rounding scales magnitude, rounds to 12 places and chooses the even neighbor for near halves within epsilon when epsilon is below half, otherwise native nearest integer. Rescale and restore sign. Both handle zero directly.

**Conditions**

- The selected system method is commercial or banker rounding.

**Porting notes**

- Ordinary numeric conversion removes commas, maps null and conversion failures to zero, applies rounding only at specified precision and propagates an invalid method.

**Formula**

Banker epsilon = two raised to (binary logarithm of scaled magnitude minus 52).

**Evidence** [transaction_data.py L523–526](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L523-L526) `GSTTransactionData.rounded`; [data.py L1282–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1337) `<module>`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `<module>`

**Tests cited** `TestTransactionData.test_rounded_is_symmetric_about_zero`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-238"></a>

### I-TXN-238 · Build rounded transaction totals

`calculation` · trigger `called-by:GSTTransactionData` · applies to e-Invoice, e-Waybill · India-specific · confidence high

Round each signed `taxable_value` before accumulating the full line sum and the Taxable or Zero-Rated subset. Take absolute rounded totals for both and their difference. Initialize ordinary tax totals to zero and add absolute item amounts unless reverse charge and `exclude_reverse_charge_tax` both apply. Round each component total and run the extension hook before balancing. Use two-place symmetric rounding under [I-TXN-236](/kb/rules/i-txn-2/#i-txn-236). The exclusion flag defaults false in this check and is set true by the waybill builder. Missing component keys contribute zero. The base extension hook changes nothing.

**Conditions**

- A portal payload is being prepared.

**Edge cases**

- Component tax totals add the absolute value of each row, so rows of opposite sign in one document are added together and not netted, while the line value totals are netted before the absolute value is taken.
- A document without `place_of_supply` fails when the state prefix is taken, after the line loop.

**Formula**

Nontaxable total = absolute rounded difference between full and taxable sums. Base grand total = absolute rounded `base_grand_total` when `disable_rounded_total` is true or absent, otherwise absolute rounded `base_rounded_total`.

**Evidence** [transaction_data.py L79–110](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L79-L110) `GSTTransactionData.set_transaction_details`; [transaction_data.py L120–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L120-L124) `GSTTransactionData.set_transaction_details`; [transaction_data.py L142–147](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L142-L147) `GSTTransactionData.set_transaction_details`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`; [__init__.py L91–91](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L91-L91) `<module>`; [transaction_data.py L149–151](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L149-L151) `GSTTransactionData.update_transaction_details`; [transaction_data.py L523–526](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L523-L526) `GSTTransactionData.rounded`; [e_waybill.py L1259–1263](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1259-L1263) `<module>`; [transaction_data.py L107–112](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L107-L112) `GSTTransactionData.set_transaction_details`

**Tests cited** `TestTransactionData.test_set_transaction_details`, `TestTransactionData.test_transaction_total_equals_sum_of_rounded_item_values`, `TestTransactionData.test_grouped_items_total_matches_transaction_total`

---

<a id="i-txn-239"></a>

### I-TXN-239 · Populate portal header

`defaulting` · trigger `called-by:GSTTransactionData` · applies to e-Invoice, e-Waybill · India-specific · confidence high

Sanitize company and party names, formatting the date as day/month/four-digit year. Pass through document name and company GSTIN and take the place prefix before the hyphen. Return absolute rounded `grand_total` for a currency outside INR and empty text otherwise. Use absolute rounded base discount only for a cash or nontrade discount. Initialize other charges to zero and negate the rounded base rounding adjustment on returns. Use [I-TXN-257](/kb/rules/i-txn-3/#i-txn-257) without a profile or error context for both names. Absent currency defaults to INR, a false adjustment defaults to zero and nonqualifying discounts are zero. See [I-TXN-277](/kb/rules/i-txn-3/#i-txn-277) for the fallback key.

**Conditions**

- The builder has transaction totals.

**Edge cases**

- The fallback party lookup uses the empty party name as the record key.
- A company or party name shorter than three characters is sent as empty without any error, and a longer one is cut at 100 characters.

**Evidence** [transaction_data.py L79–87](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L79-L87) `GSTTransactionData.set_transaction_details`; [transaction_data.py L110–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L110-L140) `GSTTransactionData.set_transaction_details`; [transaction_data.py L37–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L37-L37) `<module>`; [transaction_data.py L531–537](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L531-L537) `GSTTransactionData.sanitize_value`; [transaction_data.py L581–587](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L581-L587) `GSTTransactionData.sanitize_value`

**Tests cited** `TestTransactionData.test_set_transaction_details`, `TestTransactionData.test_set_transaction_details_with_other_charges`

---

<a id="i-txn-240"></a>

### I-TXN-240 · Adjust refunds in electronic totals

`calculation` · trigger `called-by:GSTTransactionData` · applies to e-Invoice, e-Waybill · India-specific · confidence high

After the transaction extension hook and before computing the residual, walk the tax table in order and subtract each refund component’s signed discounted base amount from the payload grand total. Ignore all other types. Always apply two-place symmetric rounding under [I-TXN-236](/kb/rules/i-txn-2/#i-txn-236) after the loop, including for an empty table. The component types treated as refunds are the five GST components with the refund suffix. The subtraction uses the signed row amount against a grand total that has already been made positive, so a negative refund row increases the total and a positive one reduces it.

**Conditions**

- The builder reaches totals reconciliation, regardless of the number of tax rows.

**Open questions**

- On a return the refund rows may carry the opposite sign from an ordinary invoice while the payload total is positive; whether that yields the intended total could not be established from this code.

**Formula**

Starting with the payload grand total, subtract each refund `base_tax_amount_after_discount_amount` successively and round once at the end.

**Evidence** [transaction_data.py L153–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L153-L161) `GSTTransactionData.update_totals_for_refund`; [transaction_data.py L146–147](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L146-L147) `GSTTransactionData.set_transaction_details`; [transaction_data.py L163–164](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L163-L164) `GSTTransactionData.update_discount_and_other_charges`; [__init__.py L15–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L29) `<module>`; [transaction_data.py L523–526](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L523-L526) `GSTTransactionData.rounded`

**Tests cited** `TestTransactionData.test_set_transaction_details`

**Audit** round 1 (before the re-read): inaccurate, then corrected

---

<a id="i-txn-241"></a>

### I-TXN-241 · Reconcile other charges or discount

`calculation` · trigger `called-by:GSTTransactionData` · applies to e-Invoice, e-Waybill · India-specific · confidence high

Include line total and rounding adjustment, add ordinary tax totals except for reverse charge and subtract discount. A negative residual strictly above minus 0.1 adjusts rounding. A positive residual sets other charges. Zero or any residual at or below minus 0.1 adds its absolute value to discount. Round the affected field. Add a small negative residual directly to the previous rounding adjustment before rounding. All three branches use [I-TXN-236](/kb/rules/i-txn-2/#i-txn-236).

**Conditions**

- The refund-adjusted payload is ready.

**Edge cases**

- The residual is compared without first being rounded, so floating-point noise can select a branch: a tiny positive value yields zero other charges and a tiny negative value adjusts the rounding adjustment by nothing visible. The boundary of minus 0.1 itself goes to the discount branch.
- For a reverse-charge document the tax totals are left out of the residual even when the builder did accumulate them into the payload, as the e-invoice builder does.

**Formula**

Residual = adjusted grand total minus (line total plus rounding adjustment plus included taxes minus discount).

**Evidence** [transaction_data.py L163–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L163-L192) `GSTTransactionData.update_discount_and_other_charges`; [transaction_data.py L103–105](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L103-L105) `GSTTransactionData.set_transaction_details`; [e_waybill.py L1261–1262](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1261-L1262) `EWaybillData.__init__`

**Tests cited** `TestTransactionData.test_set_transaction_details`, `TestTransactionData.test_set_transaction_details_with_other_charges`

**Audit** round 1 (before the re-read): faithful, then none-needed

---
