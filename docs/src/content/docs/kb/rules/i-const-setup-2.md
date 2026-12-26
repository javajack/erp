---
title: "I-CONST-SETUP: rules 121 to 240"
description: "Rule catalogue for GST constants, custom fields, setup and shared utilities, part 2 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 5 for [GST constants, custom fields, setup and shared utilities](/kb/india-gst/i-const-setup/). Source: `resilient-tech/india-compliance` at `e5fa88154747`.

<a id="i-const-setup-121"></a>

### I-CONST-SETUP-121 · Assemble field groups

`automation` · trigger `after_install, and a migration patch (create_custom_fields)` · applies to GST Settings · India-specific · confidence high

Merge core fields, sales and purchase reverse charge, scope exclusions, e-Invoice then e-Waybill definitions. Wrap single descriptors as lists and extend lists under identical document keys without deduplication. Assign module GST India and request field creation ignoring validation, allowing existing custom fields to update and core name collisions to pass.

**Conditions**

- The main field set precedes optional app fields.

**Edge cases**

- A migration runs the same creation again whenever its patch line changes, so definitions are re-applied to existing sites.

**Evidence** [__init__.py L336–353](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L336-L353) `get_all_custom_fields`; [__init__.py L47–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L47-L61) `create_custom_fields`; [__init__.py L30–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L30-L31) `<module>`; [custom_fields.py L80–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/utils/custom_fields.py#L80-L92) `<module>`; [__init__.py L34–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L34-L44) `<module>`; [patches.txt L8–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches.txt#L8-L8) `<module>`

---

<a id="i-const-setup-122"></a>

### I-CONST-SETUP-122 · Companion application fields

`automation` · trigger `after_install, create_custom_fields migration patch, and after_app_install` · applies to GST Settings · India-specific · confidence high

Create the matching GST India fields with validation ignored for each installed hrms, education and healthcare app. The `after_app_install` hook also creates just the matching set when one is installed later.

**Conditions**

- Skip unrelated or absent apps.

**Evidence** [__init__.py L64–65](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L64-L65) `create_hrms_custom_fields`; [__init__.py L68–69](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L68-L69) `create_education_custom_fields`; [__init__.py L72–73](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L72-L73) `create_healthcare_custom_fields`; [__init__.py L52–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L52-L61) `create_custom_fields`; [install.py L111–119](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/install.py#L111-L119) `<module>`; [hooks.py L33–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L33-L34) `<module>`; [custom_fields.py L80–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/utils/custom_fields.py#L80-L92) `<module>`

---

<a id="i-const-setup-123"></a>

### I-CONST-SETUP-123 · Extend accounting dimensions

`automation` · trigger `after_install, and a migration patch` · applies to GST Settings · India-specific · confidence high

Load every Accounting Dimension by name, disabled ones included. For each, add missing administrator-owned links using the dimension name field, label and linked type on Bill of Entry, Bill of Entry Item, ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item and ISD Tax Item. Insert after `dimension_col_break` when the count of enabled dimensions is odd, otherwise after `accounting_dimensions_section`. Permit post-submit edits for repostable types only, skip validation, then, whether or not a link was added, publish progress as types processed times 100 divided by target count and clear that type's cache. Then set section hiding across all dimension hooks to the inverse of `enable_accounting_dimensions`.

**Conditions**

- Use uncached metadata to skip existing field names.
- Repostable types comprise distinct document types in Repost Allowed Types plus their child tables when that list is nonempty.

**Settings**

- Accounts Settings `enable_accounting_dimensions` controls section visibility.

**Formula**

Progress percent = types processed for current dimension × 100 / target count.

**Evidence** [__init__.py L76–88](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L76-L88) `create_accounting_dimension_fields`; [hooks.py L460–467](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L460-L467) `<module>`; [accounting_dimension.py L142–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L142-L176) `<module>`; [accounts_settings.py L229–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L229-L232) `<module>`; [accounts_settings.py L261–266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L261-L266) `<module>`; [__init__.py L34–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L34-L44) `<module>`; [accounting_dimension.py L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L301-L315) `<module>`; [repost_accounting_ledger.py L443–467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L443-L467) `<module>`; [patches.txt L20–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches.txt#L20-L20) `<module>`; [accounting_dimension.py L173–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L173-L176) `make_dimension_in_accounting_doctypes`

---

<a id="i-const-setup-124"></a>

### I-CONST-SETUP-124 · Indian address rendering

`defaulting` · trigger `called-by:after_install` · applies to Address Template · India-specific · confidence high

Skip an existing India Address Template. Otherwise read `address_template.html` from GST India data and insert it as India’s default ignoring permissions. Render first address line, optional second, city, optional GST state and optional comma-prefixed state number, optional PIN, country, then optional phone, fax, email and GSTIN. Break lines after each printed component except the state name, which relies on the number for its break.

**Conditions**

- Creation requires no existing India template.

**Refused when**

- Missing template file aborts installation.

**Evidence** [__init__.py L100–113](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L100-L113) `create_address_template`; [__init__.py L554–555](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L554-L555) `get_data_file_path`; [address_template.html L1–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/data/address_template.html#L1-L9) `<module>`; [__init__.py L34–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L34-L44) `<module>`

---

<a id="i-const-setup-125"></a>

### I-CONST-SETUP-125 · Reconciliation email

`defaulting` · trigger `after_install, and a migration patch` · applies to Email Template · India-specific · confidence high

If Purchase Reconciliation already exists leave it alone. Otherwise insert that Email Template ignoring permissions with a 2A/2B reconciliation subject identifying `supplier_name` and `supplier_gstin` and a body covering `from_date` through `to_date`, the company, requested portal corrections and an attachment reference.

**Conditions**

- The template is created only on a name miss.

**Evidence** [__init__.py L130–134](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L130-L134) `create_email_template`; [__init__.py L116–127](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L116-L127) `<module>`; [__init__.py L34–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L34-L44) `<module>`; [patches.txt L35–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches.txt#L35-L35) `<module>`

---

<a id="i-const-setup-126"></a>

### I-CONST-SETUP-126 · Follow email template changes

`state` · trigger `after_rename or on_trash` · applies to Email Template, Purchase Reconciliation Tool · India-specific · confidence high

On Email Template rename use the original and replacement names. On trash use the document name and null. Only if a Property Setter for Purchase Reconciliation Tool has `default_email_template` equal to the old name, update matching values and clear that tool’s cache.

**Conditions**

- A missing matching setter leaves metadata unchanged.

**Evidence** [__init__.py L137–153](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L137-L153) `update_default_email_template`; [email_template.py L1–12](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/email_template.py#L1-L12) `<module>`; [hooks.py L201–204](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L201-L204) `<module>`

---

<a id="i-const-setup-127"></a>

### I-CONST-SETUP-127 · Bootstrap HSN data

`automation` · trigger `after_install; _create_hsn_codes is also used by the update_hsn_code patch` · applies to GST HSN Code · India-specific · confidence high

Skip the entire load if any GST HSN Code exists. Otherwise read `hsn_codes.json` from GST India data, use each `hsn_code` as both name and code and take its description. Set creation and modification to the same captured time and owner and modifier to the session user. Bulk insert in chunks of 20000 ignoring duplicates and set `hsn_codes_corrected` to 1 afterwards.

**Conditions**

- Partial preexisting tables are not completed.

**Edge cases**

- Partial preexisting tables are not completed.
- The process flag set after seeding makes the HSN correction patch skip itself when it runs in the same process.

**Porting notes**

- The seed file is a separate data dependency.

**Evidence** [__init__.py L156–160](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L156-L160) `create_hsn_codes`; [__init__.py L163–198](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L163-L198) `_create_hsn_codes`; [__init__.py L554–555](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L554-L555) `get_data_file_path`; [__init__.py L34–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L34-L44) `<module>`; [update_hsn_code.py L9–11](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/post_install/update_hsn_code.py#L9-L11) `<module>`

---

<a id="i-const-setup-128"></a>

### I-CONST-SETUP-128 · Variant inheritance

`defaulting` · trigger `after_install, and a migration patch` · applies to Item Variant Settings · India-specific · confidence high

Subtract the existing Item Variant Settings `field_name` values from the singleton set containing `gst_hsn_code`. Append missing entries to fields and save even if no row was added.

**Conditions**

- Do not add an existing mapping.

**Evidence** [__init__.py L201–208](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L201-L208) `add_fields_to_item_variant_settings`; [__init__.py L30–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L30-L30) `<module>`; [__init__.py L34–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L34-L44) `<module>`; [patches.txt L19–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches.txt#L19-L19) `<module>`

---

<a id="i-const-setup-129"></a>

### I-CONST-SETUP-129 · Install tax controls

`defaulting` · trigger `called-by:after_install` · applies to GST Settings · India-specific · confidence high

On GST initialization write `hsn_wise_tax_breakup`, `require_supplier_invoice_no`, `validate_hsn_code` and `enable_e_waybill` on. Set `enable_reverse_charge_in_sales` off, `min_hsn_digits` to 6 and `e_waybill_threshold` to 50000. The write does not test old values.

**Edge cases**

- On installation where an Indian company already exists, a later post-install patch adjusts some settings from history dated after 2019-04-01: it turns `enable_reverse_charge_in_sales` on and unhides those fields if a reverse charge Sales Invoice exists, and turns `enable_e_waybill_from_dn` on unless some Delivery Note already carries a waybill number.

**Evidence** [__init__.py L211–220](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L211-L220) `set_default_gst_settings`; [__init__.py L255–255](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L255-L255) `set_default_gst_settings`; [__init__.py L34–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L34-L44) `<module>`; [set_default_gst_settings.py L8–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/post_install/set_default_gst_settings.py#L8-L33) `<module>`; [set_default_gst_settings.py L45–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/post_install/set_default_gst_settings.py#L45-L53) `<module>`; [install.py L86–97](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/install.py#L86-L97) `<module>`

---

<a id="i-const-setup-130"></a>

### I-CONST-SETUP-130 · Install portal defaults

`defaulting` · trigger `called-by:after_install` · applies to GST Settings · India-specific · confidence high

Enable `enable_api`, `fetch_e_waybill_data`, `attach_e_waybill_print`, `auto_generate_e_waybill`, `auto_generate_e_invoice`, `generate_e_waybill_with_e_invoice`, `fetch_e_invoice_details_from_gst_portal`, `autofill_party_info` and `enable_retry_einv_ewb_generation`. Set `e_invoice_applicable_from` to today, `nil_exempt_e_invoice_treatment` to Do Not Generate, `e_invoice_reporting_time_limit_days` and `gstin_status_refresh_interval` to 30, `archive_party_info_days` to 7 and `validate_gstin_status` off. Write `sandbox_mode` on only in developer mode, leaving it untouched otherwise.

**Conditions**

- Only `developer_mode` gates the sandbox write.

**Settings**

- The metadata defaults `enable_api` off. Installation switches it on.
- The metadata defaults `validate_gstin_status` on. Installation switches it off.
- The metadata defaults `sandbox_mode` off.

**Evidence** [__init__.py L221–236](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L221-L236) `set_default_gst_settings`; [__init__.py L252–255](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L252-L255) `set_default_gst_settings`; [__init__.py L34–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L34-L44) `<module>`; [gst_settings.json L201–207](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L201-L207) `<module>`; [gst_settings.json L419–425](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L419-L425) `<module>`; [gst_settings.json L321–328](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L321-L328) `<module>`

---

<a id="i-const-setup-131"></a>

### I-CONST-SETUP-131 · Install reconciliation and distribution defaults

`defaulting` · trigger `called-by:after_install` · applies to GST Settings · India-specific · confidence high

Write `enable_auto_reconciliation` on and `inward_supply_period` as 2. Enable `reconcile_on_tuesday`, `reconcile_on_friday` and `keep_gst_login_till_api_access_ends`. Also turn on `enable_gstr_1_api`, `compare_unfiled_data`, `freeze_transactions`, `distribute_expense_with_isd_credit` and `auto_create_isd_recipient_invoice`.

**Evidence** [__init__.py L237–255](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L237-L255) `set_default_gst_settings`; [__init__.py L34–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L34-L44) `<module>`

---

<a id="i-const-setup-132"></a>

### I-CONST-SETUP-132 · Initial field visibility

`state` · trigger `called-by:set_default_gst_settings` · applies to GST Settings · India-specific · confidence high

After writing defaults, hide the `E_INVOICE_FIELDS` and `SALES_REVERSE_CHARGE_FIELDS` sets. For each target type set hidden to one on matching Custom Field names and clear the type cache. Then seed unit mappings using the loaded settings.

**Evidence** [__init__.py L255–261](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L255-L261) `set_default_gst_settings`; [custom_fields.py L7–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/utils/custom_fields.py#L7-L35) `<module>`

---

<a id="i-const-setup-133"></a>

### I-CONST-SETUP-133 · Seed unit mappings

`defaulting` · trigger `setup_wizard_complete, set_default_gst_settings, and a migration patch` · applies to GST UOM Map, GST Settings · India-specific · confidence high

Use supplied GST Settings or load them on demand, including after wizard completion regardless of wizard input. Append `gst_uom_map` rows only for existing UOM records with no matching uom. Pair Bottle with BTL (Bottles), Dozen with DOZ (Dozens), Gram with GMS (Grammes), Litre with LTR (Liters), Meter with MTR (Meters) and Nos with NOS (Numbers). Issue a database update on every row including preexisting ones.

**Conditions**

- An existing mapping wins regardless of its value.

**Evidence** [__init__.py L361–374](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L361-L374) `map_default_uoms`; [__init__.py L364–365](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L364-L365) `map_default_uoms._is_uom_mapped`; [__init__.py L356–358](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L356-L358) `setup_wizard_complete`; [__init__.py L144–151](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L144-L151) `<module>`; [hooks.py L44–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L44-L44) `<module>`; [patches.txt L26–26](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches.txt#L26-L26) `<module>`

---

<a id="i-const-setup-134"></a>

### I-CONST-SETUP-134 · Disable automatic item tax additions

`defaulting` · trigger `called-by:after_install` · applies to Accounts Settings · India-specific · confidence high

If `determine_address_tax_category_from` is populated and not Billing Address print a yellow warning about overriding it. This function does not write that address preference. Always set `add_taxes_from_item_tax_template` to zero in both Accounts Settings and database defaults.

**Conditions**

- Empty or Billing Address basis suppresses only the warning.

**Evidence** [__init__.py L264–278](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L264-L278) `set_default_accounts_settings`; [__init__.py L303–333](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L303-L333) `show_accounts_settings_override_warning`; [__init__.py L34–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L34-L44) `<module>`

---

<a id="i-const-setup-135"></a>

### I-CONST-SETUP-135 · Invoice print defaults

`defaulting` · trigger `after_install, and a migration patch` · applies to Sales Invoice, Print Settings · India-specific · confidence high

If Sales Invoice metadata already has a default print format, change nothing. Otherwise choose Modern as Print Settings `print_style` and create a non-system-generated Sales Invoice `default_print_format` property for GST Tax Invoice without field validation.

**Conditions**

- Any existing invoice format also protects the site print style.

**Evidence** [__init__.py L281–300](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L281-L300) `set_default_print_settings`; [__init__.py L34–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L34-L44) `<module>`; [patches.txt L66–66](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches.txt#L66-L66) `<module>`

---

<a id="i-const-setup-136"></a>

### I-CONST-SETUP-136 · Apply metadata overrides

`automation` · trigger `after_install (with defaults), and a migration patch (without defaults)` · applies to GST transactions · India-specific · confidence high

Create each assembled setter with document field validation off. Treat it as system-generated unless specified otherwise. Include receipt, submitted address and transporter changes always and append default properties only when `include_defaults` is true, false by default.

**Conditions**

- Installation explicitly requests defaults.

**Edge cases**

- The migration patch does not pass the defaults flag, so default print formats, the email template default and the option extensions are not re-applied on upgrade.

**Evidence** [__init__.py L91–97](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L91-L97) `create_property_setters`; [property_setters.py L89–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/property_setters.py#L89-L98) `get_property_setters`; [patches.txt L9–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches.txt#L9-L9) `<module>`

---

<a id="i-const-setup-137"></a>

### I-CONST-SETUP-137 · Supplier references

`validation` · trigger `property list built for create_property_setters (install and migrate) and delete_property_setters (uninstall)` · applies to Purchase Invoice, Subcontracting Receipt · India-specific · confidence high

When `require_supplier_invoice_no` strictly equals 1 and `company_gstin` is present, require `supplier_delivery_note` on Subcontracting Receipt. Under those same conditions require `bill_no` on Purchase Invoice unless `gst_category` is Unregistered. Otherwise these expressions impose no requirement.

**Conditions**

- Only Purchase Invoice gets the unregistered exemption.

**Settings**

- GST Settings `require_supplier_invoice_no` gates the requirement.

**Refused when**

- A missing conditionally mandatory supplier reference blocks form completion.

**Evidence** [property_setters.py L4–11](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/property_setters.py#L4-L11) `get_property_setters`; [property_setters.py L83–88](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/property_setters.py#L83-L88) `<module>`

---

<a id="i-const-setup-138"></a>

### I-CONST-SETUP-138 · Address and item entry

`validation` · trigger `property list built for create_property_setters (install and migrate) and delete_property_setters (uninstall)` · applies to Address, Item · India-specific · confidence high

Enable Address quick entry and search fields gstin, country and state in order. Make state autocomplete and require it for India. Require pincode only for India with either `enable_e_invoice` or `enable_e_waybill`. Permit `is_sales_item` on Item quick entry.

**Conditions**

- Non-Indian addresses have neither conditional requirement.

**Settings**

- GST Settings `enable_e_invoice` or `enable_e_waybill` makes Indian PIN mandatory.

**Refused when**

- The form requires state for India and postal code under the electronic document gate.

**Evidence** [property_setters.py L12–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/property_setters.py#L12-L52) `get_property_setters`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-const-setup-139"></a>

### I-CONST-SETUP-139 · Accounts settings controls

`data-model` · trigger `property list built for create_property_setters (install and migrate) and delete_property_setters (uninstall)` · applies to Accounts Settings · India-specific · confidence high

Make `determine_address_tax_category_from` editable and `add_taxes_from_item_tax_template` read-only with an override explanation. Give `tax_settings_section` a tax settings heading and prevent collapse.

**Evidence** [property_setters.py L53–82](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/property_setters.py#L53-L82) `get_property_setters`

---

<a id="i-const-setup-140"></a>

### I-CONST-SETUP-140 · Receipt transport fields

`defaulting` · trigger `property list built for create_property_setters (install and migrate) and delete_property_setters (uninstall)` · applies to Purchase Receipt, Subcontracting Receipt · India-specific · confidence high

On Purchase Receipt and Subcontracting Receipt make `transporter_name` read-only Small Text fetched from the transporter’s `supplier_name` and excluded from copy. Label `lr_no` and `lr_date` as transport receipt number and date, constrain the number to length 30 and default the date to Today. Hide all three in print.

**Evidence** [property_setters.py L139–234](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/property_setters.py#L139-L234) `<module>`; [property_setters.py L89–90](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/property_setters.py#L89-L90) `get_property_setters`

---

<a id="i-const-setup-141"></a>

### I-CONST-SETUP-141 · Submitted address metadata

`data-model` · trigger `property list built for create_property_setters (install and migrate) and delete_property_setters (uninstall)` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice · India-specific · confidence high

Allow post-submit changes to `address_display`, `shipping_address`, `gst_category` and `place_of_supply` on Quotation, Sales Order, Delivery Note, Sales Invoice, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice. For the first four also allow `customer_address`, `shipping_address_name` and `billing_address_gstin`. For the latter four also allow `supplier_address`, `shipping_address_display` and `supplier_gstin`.

**Conditions**

- This sets field metadata only.

**Evidence** [property_setters.py L236–277](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/property_setters.py#L236-L277) `<module>`; [property_setters.py L91–91](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/property_setters.py#L91-L91) `get_property_setters`

---

<a id="i-const-setup-142"></a>

### I-CONST-SETUP-142 · Transport changes after submission

`data-model` · trigger `property list built for create_property_setters (install and migrate) and delete_property_setters (uninstall)` · applies to Delivery Note, Purchase Receipt, Subcontracting Receipt · India-specific · confidence high

Allow post-submit editing and clear conditional read-only expressions on `transporter_name`, `lr_no` and `lr_date` for Delivery Note, Purchase Receipt and Subcontracting Receipt. On Delivery Note also cover transporter, driver, `driver_name` and `vehicle_no`. Set `fetch_if_empty` only on `transporter_name` and `driver_name` where included.

**Conditions**

- Only listed core fields receive these overrides.

**Evidence** [property_setters.py L298–311](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/property_setters.py#L298-L311) `get_transporter_properties`; [property_setters.py L120–137](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/property_setters.py#L120-L137) `<module>`; [property_setters.py L280–295](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/property_setters.py#L280-L295) `<module>`

---

<a id="i-const-setup-143"></a>

### I-CONST-SETUP-143 · Default forms and email

`defaulting` · trigger `after_install through create_property_setters with defaults; also read by uninstall` · applies to e-Waybill Log, GSTR 3B Report, Purchase Reconciliation Tool · India-specific · confidence high

With defaults enabled set the e-Waybill Log format to e-Waybill and GSTR 3B Report format to GSTR-3B, both user-customizable. Set Purchase Reconciliation Tool default email to Purchase Reconciliation.

**Conditions**

- Skip all three when `include_defaults` is false.

**Evidence** [property_setters.py L314–336](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/property_setters.py#L314-L336) `<module>`; [property_setters.py L95–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/property_setters.py#L95-L98) `get_property_setters`

---

<a id="i-const-setup-144"></a>

### I-CONST-SETUP-144 · Extend series and journal choices

`naming` · trigger `evaluated when property_setters is imported; applied by after_install with defaults` · applies to Journal Entry, Journal Entry Account, Delivery Note, Sales Invoice, Purchase Invoice, Purchase Receipt, Stock Entry, Subcontracting Receipt · India-specific · confidence high

Split current metadata options at newlines, prepend additions by default or append when requested, keep first occurrences including blank and rejoin with newlines. For `naming_series` prepend normal, return and blank in that order with suffix -.YY.- on both prefixes for Delivery Note DN and DRET, Sales Invoice SINV and SRET, Purchase Invoice PINV and PRET, Purchase Receipt PR and PRRET. Prepend MAT-STE- for Stock Entry and MAT-SCR- for Subcontracting Receipt. Append Reversal Of ITC and Reclaim of ITC Reversal to Journal Entry `voucher_type` and Bill of Entry to Journal Entry Account `reference_type`.

**Conditions**

- These option setters belong to the default group.

**Edge cases**

- The option lists are computed once, when the module is first imported, from the metadata at that moment; later changes to the field options are not seen by the same process, and uninstall matches only the value computed then.

**Evidence** [property_setters.py L101–117](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/property_setters.py#L101-L117) `get_options_property_setter`; [property_setters.py L337–380](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/property_setters.py#L337-L380) `<module>`

---

<a id="i-const-setup-145"></a>

### I-CONST-SETUP-145 · Remove GST fields

`automation` · trigger `before_uninstall or before_app_uninstall` · applies to Custom Field · India-specific · confidence high

The app uninstall hook removes GST after income tax. Delete core and all optional field groups by document type and field name, clearing each type cache. Then remove setters, dimensions and variant entries in order. Before removal of hrms, education or healthcare independently remove only its matching group.

**Conditions**

- Full removal does not check companion installation.

**Refused when**

- An exception propagates after an uninstall failure notice.

**Evidence** [uninstall.py L14–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/uninstall.py#L14-L21) `before_uninstall`; [uninstall.py L24–25](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/uninstall.py#L24-L25) `delete_hrms_custom_fields`; [uninstall.py L28–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/uninstall.py#L28-L29) `delete_education_custom_fields`; [uninstall.py L32–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/uninstall.py#L32-L33) `delete_healthcare_custom_fields`; [custom_fields.py L54–77](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/utils/custom_fields.py#L54-L77) `<module>`; [uninstall.py L15–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/uninstall.py#L15-L43) `<module>`; [hooks.py L30–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L30-L34) `<module>`

---

<a id="i-const-setup-146"></a>

### I-CONST-SETUP-146 · Remove matching overrides

`state` · trigger `called-by:delete_property_setters` · applies to Property Setter · India-specific · confidence high

Rebuild the property list including defaults. For each descriptor rename doctype to `doc_type` and fieldname to `field_name` where present. Delete Property Setter records using the resulting complete filters.

**Conditions**

- Matching values matter. Changed setters may survive.

**Evidence** [uninstall.py L36–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/uninstall.py#L36-L49) `delete_property_setters`

---

<a id="i-const-setup-147"></a>

### I-CONST-SETUP-147 · Remove dimension links

`state` · trigger `called-by:delete_accounting_dimension_fields` · applies to Accounting Dimension · India-specific · confidence high

Read fieldname from every Accounting Dimension and delete matching Custom Field entries across the app’s dimension types listed in [I-CONST-SETUP-123](/kb/rules/i-const-setup-2/#i-const-setup-123). Clear the cache per type. No ownership filter is applied.

**Evidence** [uninstall.py L52–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/uninstall.py#L52-L59) `delete_accounting_dimension_fields`; [hooks.py L460–467](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L460-L467) `<module>`; [custom_fields.py L54–77](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/utils/custom_fields.py#L54-L77) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-const-setup-148"></a>

### I-CONST-SETUP-148 · Remove HSN inheritance

`state` · trigger `called-by:remove_fields_from_item_variant_settings` · applies to Item Variant Settings · India-specific · confidence high

Retain only rows whose `field_name` differs from `gst_hsn_code` in Item Variant Settings and save. This removes every occurrence regardless of who added it.

**Evidence** [uninstall.py L62–65](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/uninstall.py#L62-L65) `remove_fields_from_item_variant_settings`; [__init__.py L30–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L30-L30) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-const-setup-149"></a>

### I-CONST-SETUP-149 · Party and filing vocabularies

`data-model` · trigger `called-by:metadata initialization` · applies to GST transactions · India-specific · confidence high

GST categories in order are Registered Regular, Registered Composition, Unregistered, SEZ, Overseas, Deemed Export, UIN Holders, Tax Deductor, Tax Collector and Input Service Distributor. For invoice supply use B2B except Unregistered maps to B2C, SEZ to itself, Overseas to EXP and Deemed Export to DEXP. Export payment flags off and on map to WOP and WP. Taxable treatments are Taxable and Zero-Rated. Filing R means regular, SEZWP and SEZWOP distinguish SEZ with and without payment, DE denotes deemed export and CBW intrastate IGST. Actions A, R, P and N mean accepted, rejected, pending and no action, while processing P, PE, ER and IP mean processed, processed with errors, error and in progress.

**Evidence** [__init__.py L56–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L56-L98) `<module>`

---

<a id="i-const-setup-150"></a>

### I-CONST-SETUP-150 · Amendment pairs

`data-model` · trigger `called-by:metadata initialization` · applies to GST transactions · India-specific · confidence high

Append A to B2B, CDNR, ISD and ECOM to name their amendment sections. IMPG and IMPGSEZ instead have an empty amendment target.

**Evidence** [__init__.py L1500–1525](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1500-L1525) `<module>`

---

<a id="i-const-setup-151"></a>

### I-CONST-SETUP-151 · Portal reason numbers and invoice limits

`data-model` · trigger `called-by:metadata initialization` · applies to GST transactions · India-specific · confidence high

Sales Invoice and Purchase Invoice are electronic invoice types with item limit 1000 and the purchase start date constant 2026-12-15. Reverse charge maps Unregistered to RCMDOM and Overseas to RCMIMP. Cancellation uses text codes one for duplicate and four for other. Invoice mistakes use two and cancelled orders three, reversed for waybills. Vehicle update text codes one through four mean breakdown, transshipment, other and first use. Validity extension uses integer 1 for calamity, 2 for public order, 4 for transshipment, 5 for accident and 99 otherwise in the Others category.

**Evidence** [e_invoice.py L1–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_invoice.py#L1-L19) `<module>`; [e_waybill.py L63–83](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L63-L83) `<module>`

---

<a id="i-const-setup-152"></a>

### I-CONST-SETUP-152 · Waybill address roles

`data-model` · trigger `called-by:metadata initialization` · applies to GST transactions · India-specific · confidence high

Take billing origin, billing destination, dispatch and delivery respectively from `company_address`, `customer_address`, `dispatch_address_name` and `shipping_address_name` on Sales Invoice and Delivery Note. The buying subset Purchase Invoice, Purchase Receipt and Subcontracting Receipt uses `supplier_address`, `billing_address`, `dispatch_address` and `shipping_address`. Stock Entry and Asset Movement use `bill_from_address`, `bill_to_address`, `ship_from_address` and `ship_to_address`. These are the permitted types. Registration counterparts for customer, company, supplier and billing links are `billing_address_gstin`, `company_gstin`, `supplier_gstin` and `company_gstin`, with `bill_from_gstin` and `bill_to_gstin` for movement links.

**Evidence** [e_waybill.py L5–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L5-L61) `<module>`

---

<a id="i-const-setup-153"></a>

### I-CONST-SETUP-153 · Waybill constants

`data-model` · trigger `called-by:metadata initialization` · applies to GST transactions · India-specific · confidence high

Use sandbox identity 02AMBPG7773M002 with state 02 and PIN 171001, changing only PIN to 173212 for ship-to. The other party uses 36AMBPG7773M002 with state 36 and PIN 500055. Waybill item limit is 250. Vehicle codes R and O denote regular and over-dimensional, transit R, W and O denote road, warehouse and other, and consignment M and T denote moving and in transit. Distance extraction matches runs of decimal digits. The shared transporter set contains transporter, `gst_transporter_id`, `lr_no`, `lr_date`, `vehicle_no`, distance, `mode_of_transport` and `gst_vehicle_type`.

**Evidence** [e_waybill.py L5–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L5-L18) `<module>`; [e_waybill.py L114–129](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L114-L129) `<module>`; [__init__.py L33–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L33-L52) `<module>`; [__init__.py L1485–1496](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1485-L1496) `<module>`

---

<a id="i-const-setup-154"></a>

### I-CONST-SETUP-154 · Port choices from INABG1 to INBDH6

`data-model` · trigger `called-by:metadata initialization` · applies to Sales Invoice, Delivery Note · India-specific · confidence high

Use the code as the stored value and display it followed by a spaced hyphen and the recorded location. Keep these choices in sequence. INABG1 denotes Alibag. INACH1 denotes Achra. INADA6 denotes Ahmedabad Adalaj. INADI1 denotes Androth Island. INAGI1 denotes Agatti Island. INAGR4 denotes Agra. INAGR5 denotes FPO AGRA. INAGR6 denotes Agra. INAGTB denotes Agartala. INAGX4 denotes Agatti Island. INAHD6 denotes ICD SANAND. INAIG6 denotes GE PVT. LTD.. INAII6 denotes M/S IGATE GS LTD.. INAIK6 denotes IBRAHIMPURICD KHURJA. INAIR6 denotes SP PVT. LTD.. INAJE6 denotes WLSPUN ANJAR SEZ. INAJJ6 denotes Arakkonam Melpakkam. INAJL4 denotes Aizawl. INAJM6 denotes MUNDRA PORT SEZ. INAKB6 denotes BIACPL SEZ. INAKD4 denotes Akola. INAKP6 denotes APIICL SEZ. INAKR6 denotes RPCIPL SEZ. INAKV6 denotes Ankleshwar ICD. INALA1 denotes ALANG SBY. INALF1 denotes Allepey. INAMD4 denotes Ahmedabad. INAMD5 denotes Ahmedabad. INAMD6 denotes Ahmedabad. INAMG6 denotes Amingaon (Gauhati). INAMI1 denotes Amini Island. INAMK6 denotes KSITIL/SEZ/ALAPPUZHA. INANG1 denotes Anijengo. INANL1 denotes Arnala. INAPI6 denotes AAP-SEZ AHMEDABAD. INAPL6 denotes Dadri ACPL CFS. INAPT6 denotes Anaparti. INARR6 denotes Aroor. INASR2 denotes Amritsar Railway Stn. INASR6 denotes Amritsar. INATQ4 denotes Amritsar. INATQ6 denotes Amritsar. INATRB denotes Attari Road. INATT2 denotes Attari Railway Stat. INAWM6 denotes SEZ, SHENDRA. INAWS6 denotes SOMANI SEZ BHIWADI. INAWW6 denotes WIDL AEZ, AURANGABAD. INAZK1 denotes Azhikkal. INBAG6 denotes GEM&amp;JEWEL-SEZ/ULWE. INBAI6 denotes IT/ITES-B-SEZ/ULWE. INBAM6 denotes MULTISERVCE-SEZ/ULWE. INBAP6 denotes MULTISERVICEDRONAGIR. INBAT6 denotes IT/ITES-C SEZ/UIWE. INBAU6 denotes IT/ITES-A-SEZ/ULWE. INBAW6 denotes ICD BAWAL. INBBI4 denotes Bhubaneswar. INBBM6 denotes Bari Brahamna ICD. INBBP1 denotes Bahabal Pur. INBBS6 denotes SEZ, OIIDC, BHUBANES. INBCH6 denotes HARI SEZ VARANASI. INBCO6 denotes EURO MULTIVISION SEZ. INBCP6 denotes PRITECH/SEZ/BANGLORE. INBDB6 denotes PRECIOUSCARGOCUSTOMS. INBDG1 denotes Badagara. INBDH6 denotes ICD BADOHI.

**Evidence** [__init__.py L242–306](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L242-L306) `<module>`; [custom_fields.py L17–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L17-L19) `<module>`

---

<a id="i-const-setup-155"></a>

### I-CONST-SETUP-155 · Port choices from INBDI6 to INBRS6

`data-model` · trigger `called-by:metadata initialization` · applies to Sales Invoice, Delivery Note · India-specific · confidence high

Use the code as the stored value and display it followed by a spaced hyphen and the recorded location. Keep these choices in sequence. INBDI6 denotes ICD BADDI,. INBDM6 denotes ICD, PANCHI, SONIPAT. INBDQ1 denotes Vadodara. INBDR1 denotes Baindur. INBED1 denotes Bedi. INBEK4 denotes Bareilly. INBEP4 denotes Bellary. INBET1 denotes Betul. INBEY1 denotes Beypore. INBFR6 denotes M/S GRFL, ICD, BALLA. INBGK6 denotes Bhagat ki Kothi Jodh. INBGMB denotes Baghmara. INBGQ6 denotes QUEST SEZ BELGAUM. INBGUB denotes Bairgania. INBGW1 denotes Bhagwa. INBHC6 denotes JUBILANT/SEZ/VILAYAT. INBHD6 denotes DAHEZ SEZ. INBHJ4 denotes Bhuj. INBHL6 denotes Bhilwara. INBHM1 denotes Bheemunipatnam. INBHO4 denotes Bhopal. INBHS6 denotes STERLING BHARUCH. INBHU1 denotes Bhavanagar. INBHU4 denotes Bhavanagar. INBKB4 denotes Bikaner. INBKR1 denotes Belekeri. INBKT1 denotes Bankot. INBLC6 denotes CESSNA/SEZ/BANGALORE. INBLE6 denotes CONCOR ICD BALASORE. INBLJ6 denotes Agra. INBLK1 denotes Belekeri. INBLM1 denotes Bilimora. INBLP1 denotes Belapur. INBLR4 denotes Bangalore. INBLR5 denotes Bangalore. INBLR6 denotes Bangalore. INBLTB denotes Balet. INBLV6 denotes VTV/SEZ/BANGALORE. INBMA6 denotes APIIC PRAKASHAM. INBMR2 denotes Barmer Railway Stati. INBNC6 denotes KBITS SEZ BANGALORE. INBND1 denotes Bandra. INBNG6 denotes MAHAGAON ICD, THANE. INBNK6 denotes KOLKATA IT PARK. INBNP1 denotes Bheemunipatnam. INBNRB denotes Bhimnagar. INBNT6 denotes TCS. INBNW6 denotes WIPRO SEZ. INBNX6 denotes CANDOR ONE HTSPL,SEZ. INBNYB denotes Berhni. INBOK6 denotes BORKHEDI ICD NAGPUR. INBOLB denotes Bolanganj. INBOM1 denotes Mumbai (Ex Bombay). INBOM4 denotes Mumbai (Ex Bombay). INBOM5 denotes Mumbai (Ex Bombay). INBOM6 denotes Mumbai(EPZ/SEZ). INBPL5 denotes BHOPAL FPO. INBPS5 denotes APSO MUMBAI. INBRAB denotes Barsora. INBRC6 denotes Baroda. INBRH1 denotes Broach. INBRI6 denotes RNBIPL SEZ BIKANER. INBRL6 denotes L &amp; T/SEZ/VADODARA. INBRM1 denotes Borlai ¿ Mandla. INBRS6 denotes S E &amp; C/SEZ/WAGHODIA.

**Evidence** [__init__.py L307–371](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L307-L371) `<module>`; [custom_fields.py L17–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L17-L19) `<module>`

---

<a id="i-const-setup-156"></a>

### I-CONST-SETUP-156 · Port choices from INBRY1 to INCJC6

`data-model` · trigger `called-by:metadata initialization` · applies to Sales Invoice, Delivery Note · India-specific · confidence high

Use the code as the stored value and display it followed by a spaced hyphen and the recorded location. Keep these choices in sequence. INBRY1 denotes Borya. INBSAB denotes Banbasa. INBSB6 denotes Varanasi. INBSL6 denotes Bhusaval ICD. INBSN1 denotes Bassein. INBSR1 denotes Bulsar. INBSW6 denotes AFS KAPASHERA. INBTK1 denotes Bhatkal. INBTMB denotes Bhithamore(Sursnad). INBTR1 denotes Bitra Island. INBUD1 denotes Budge-Budge. INBUL6 denotes AN FTWZ BULANDSHAHR. INBUP4 denotes Bhatinda. INBUP6 denotes Bhatinda. INBVC6 denotes CONCR-ICD/BALLABGARH. INBWD6 denotes Bhiwadi. INBWN1 denotes Bhiwandi. INBXR6 denotes DLF LTD., SEZ. INBYT1 denotes Beyt. INCAG6 denotes TATA STEEL SEZGANJAM. INCAM1 denotes Cambay. INCAP1 denotes Calingapatam. INCAR1 denotes Carijam. INCAS6 denotes SAPL SEZ/ GANJAM. INCBC6 denotes CHIPL SEZ/ COIMBATOR. INCBD4 denotes Car Nicobar. INCBDB denotes Changrabandh. INCBE6 denotes COIMBATORE. INCBL1 denotes Chandbali. INCBS6 denotes SE&amp;C COIMBATORE. INCCH6 denotes Chinchwad ICD. INCCI6 denotes WIPRO SEZ HINJEWADI. INCCJ1 denotes Kozhikode (ex Calicu. INCCJ4 denotes Kozhikode (ex Calicu. INCCP6 denotes PEPPL SEZ, CHINCHWAD. INCCQ6 denotes M/S QB PARK LTD.. INCCT6 denotes KINFRAFP SEZ. INCCU1 denotes Calcutta. INCCU4 denotes Calcutta. INCCU5 denotes Calcutta. INCCW6 denotes WIPRO LTD.. INCDC6 denotes RGT PARK (PHASE-II). INCDD6 denotes RGT PARK (PHASE-I). INCDL1 denotes Cuddalore. INCDP1 denotes Coondapur (Ganguly). INCDP4 denotes Cuddapah. INCDP6 denotes M/S APIIC LTD SEZ.. INCDQ6 denotes QUARKCITY/SEZ/MOHALI. INCDR6 denotes SUN PHARMACEUTICALS. INCEC6 denotes L&amp;T AE IT SEZ PVT.. INCGA6 denotes MWCD APARELS CHENGPA. INCGE6 denotes ETA TECH. PVT. LTD.. INCGI6 denotes MWCD SEZ CHENGALPATU. INCGL6 denotes MWCD AUTO ANCILARIES. INCHE6 denotes Tiruppur-Chettipalay. INCHJ6 denotes ICD WARDHA. INCHL1 denotes Colachel. INCHMB denotes Chamurchi. INCHN6 denotes Vadodara Chhani CFS. INCHPB denotes Champai. INCHR1 denotes Chapora. INCJA6 denotes L&amp;T AE IT SEZ. INCJB4 denotes Coimbatore. INCJB6 denotes Coimbatore. INCJC6 denotes NCTL (ENGG.) SEZ/ KA.

**Evidence** [__init__.py L372–436](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L372-L436) `<module>`; [custom_fields.py L17–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L17-L19) `<module>`

---

<a id="i-const-setup-157"></a>

### I-CONST-SETUP-157 · Port choices from INCJD6 to INDHA6

`data-model` · trigger `called-by:metadata initialization` · applies to Sales Invoice, Delivery Note · India-specific · confidence high

Use the code as the stored value and display it followed by a spaced hyphen and the recorded location. Keep these choices in sequence. INCJD6 denotes DLF INFOCITY DEV.. INCJE6 denotes ECTN KANCHEEPURAM. INCJF6 denotes FTIL SRIPERUMBUDUR. INCJH6 denotes ICD WARDHA. INCJI6 denotes ETL IS LTD.. INCJJ6 denotes J M FTZ/SEZ/MANNUR. INCJN6 denotes NIPL SEZ SRIPERUMBUD. INCJO6 denotes SIPCOT ORAGADAM SRIP. INCJS6 denotes SIPCOT SRIPERUMBUDUR. INCLK6 denotes KSITIL/SEZ/KOZHIKODE. INCLU6 denotes ULCCS/SEZ/KOZHIKODE. INCLX6 denotes Chirala. INCMB1 denotes Cambay. INCML6 denotes KATHUWAS ICD ALWAR. INCNB1 denotes Car-Nicobar. INCNC6 denotes NCT PVT. LTD. SEZ. INCNN1 denotes Cannanore. INCOA6 denotes KAKINADA SEZ KAKINAD. INCOH4 denotes Cooch Behar. INCOK1 denotes Cochin. INCOK4 denotes Cochin. INCOK6 denotes Cochin(EPZ/SEZ). INCOL1 denotes Colochel. INCOO1 denotes Coondapur (Ganguly). INCOP6 denotes PARRY SEZ KAKINADA. INCPC6 denotes Kanpur Chakeri. INCPL6 denotes Dadri CGML. INCPR6 denotes ICD CHAWAPAYAL. INCRL6 denotes RGA SEZ CHIKKANKANNE. INCRN1 denotes Cornwallis. INCRW6 denotes WIPRO/SEZ/BANGALORE. INCRXB denotes LOKSAN LCS. INCSP6 denotes SI PVT. LTD.. INCSV6 denotes SPVL SEZ COIMBATORE. INCTI1 denotes Chetlat Island. INCUM1 denotes Cutch Mandvi. INDAE4 denotes Daparizo. INDAH1 denotes Dahej. INDAI4 denotes Darjeeling. INDAM1 denotes Daman. INDAM4 denotes Daman. INDAR6 denotes ARTHA SEZ GR. NOIDA. INDBD4 denotes Dhanbad. INDBS6 denotes SANTA-SEZ/ViII-MUPPI. INDDL6 denotes PSWC ICD DHANDARIKAL. INDEA6 denotes AS PVT. LTD.. INDED4 denotes Dehra Dun. INDEF6 denotes INFOSYS SEZ DADRI. INDEG1 denotes Deogad. INDEH6 denotes HCL TECH. LTD. DEV.. INDEI6 denotes IVR SEZ NOIDA. INDEJ6 denotes JUBILANT SEZ NOIDA. INDEL4 denotes Delhi. INDEL5 denotes Delhi. INDEM6 denotes MOSERBAER/SEZ/NOIDA. INDEN6 denotes M/S NIIT TECH. LTD.. INDEP4 denotes Deparizo. INDER6 denotes Dadri. INDES6 denotes M/S SEAVIEW DEV. LTD. INDET6 denotes UNITECH HITECH NOIDA. INDEU6 denotes UNITECHINFRA NOIDA. INDEW6 denotes M/S WIPRO LTD.. INDGI6 denotes GALLANT SEZ NOIDA. INDGT6 denotes GOLDEN SEZ NOIDA. INDHA6 denotes Indore-Dhannad.

**Evidence** [__init__.py L437–501](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L437-L501) `<module>`; [custom_fields.py L17–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L17-L19) `<module>`

---

<a id="i-const-setup-158"></a>

### I-CONST-SETUP-158 · Port choices from INDHBB to INGAY4

`data-model` · trigger `called-by:metadata initialization` · applies to Sales Invoice, Delivery Note · India-specific · confidence high

Use the code as the stored value and display it followed by a spaced hyphen and the recorded location. Keep these choices in sequence. INDHBB denotes Dhubri Steamerghat. INDHLB denotes Dhalaighat. INDHM4 denotes Dharamsala. INDHN1 denotes Dahanu. INDHP1 denotes Dabhol Port. INDHR1 denotes Dholera. INDHU1 denotes Dahanu. INDIB4 denotes Dibrugarh. INDID6 denotes SEZ, MIDC, NANDED. INDIG1 denotes Dighi Port. INDIG6 denotes Dighi (Pune). INDIT6 denotes ANSAL IT/SEZ/NOIDA. INDIU1 denotes Diu. INDIU4 denotes Diu. INDIV1 denotes Div. INDLAB denotes Dharchula. INDLH6 denotes APLLP SEZ BENGALURU. INDLI2 denotes Delhi Railway Statio. INDLOB denotes BIRPARA LCS. INDLUB denotes Dalu. INDMA1 denotes DHAMRA. INDMRB denotes Demagir. INDMT1 denotes Dharamtar. INDMU4 denotes Dimapur. INDPC4 denotes DPC BKC Mumbai. INDPR6 denotes DAPPER. INDRC6 denotes RCIPL SEZ NOIDA. INDRGB denotes Darranga. INDRK1 denotes Dwarka (Rupen). INDRL1 denotes Dabolim. INDRU6 denotes Belgaum Desur. INDSK1 denotes Dhanu-shkodi. INDSM6 denotes SMRTPL SEZ NOIDA. INDTW1 denotes Dantiwara. INDUR6 denotes ICD Durgapur. INDWA1 denotes Dwarka. INDWKB denotes Dawki. INDWN6 denotes ICD SAMALKHA PANIPAT. INDWR6 denotes INFOSYS SEZ HUBLI. INENR1 denotes KAMARAJAR PORT LTD. INERP6 denotes PUTHUVYPEEN SEZ. INERV6 denotes VALLARPADOM SEZ. INESH1 denotes Elphinstone Harbour. INFBD6 denotes ICD Faridabad. INFBE6 denotes ESPIRE SEZ FARIDABAD. INFBM6 denotes METRO SEZ GURGAON. INFBP6 denotes PERPETUAL FARIDABAD. INFBRB denotes Fulbari LCS. INFBS6 denotes SELECTOSEZ FARIDABAD. INFCH5 denotes FPO(SEA) CHENNAI. INFLT6 denotes Falta(SEZ). INFMA6 denotes APIICL MEDAK. INFMH6 denotes HGSEZL RANGA REDDY. INFMJ6 denotes M/S J.T. SEZ, RANGAR. INFMS6 denotes M/S STARGAZE, SEZ. INGAIB denotes Gauriphanta. INGALB denotes Galgalia. INGAO6 denotes OPGS POWER GUJARAT. INGAS6 denotes ANSAL SEZ GURGAON. INGAU1 denotes Gauhati (Panidi). INGAU2 denotes Gauhati (Panidi). INGAU4 denotes Gauhati (Panidi). INGAU5 denotes FPO GUWAHATI. INGAW2 denotes Guwahati. INGAY4 denotes Gaya.

**Evidence** [__init__.py L502–566](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L502-L566) `<module>`; [custom_fields.py L17–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L17-L19) `<module>`

---

<a id="i-const-setup-159"></a>

### I-CONST-SETUP-159 · Port choices from INGDL6 to INHBX4

`data-model` · trigger `called-by:metadata initialization` · applies to Sales Invoice, Delivery Note · India-specific · confidence high

Use the code as the stored value and display it followed by a spaced hyphen and the recorded location. Keep these choices in sequence. INGDL6 denotes DLF CYBERCITY SEZ,. INGDM6 denotes MF PARK PVT. LTD.. INGDP6 denotes FLLPL SEZ THIRUVALUR. INGED2 denotes Gede Railway Station. INGGA1 denotes Gogha. INGGB6 denotes SBPL SEZ GURGAON. INGGC6 denotes ORIENT SEZ GURGAON. INGGD6 denotes DLF LTD.. INGGE6 denotes AEPL SEZ GURGAON. INGGF6 denotes FRESH SEZ GURGAON. INGGG6 denotes GHI SEZ GURGAON. INGGI6 denotes GIL SEZ, GURGAON. INGGL6 denotes LUXOR SEZ GURGAON. INGGM6 denotes MIPPL SEZ GURGAON. INGGN2 denotes Gurgaon. INGGO6 denotes ORIENTCRAFT SEZ GGN. INGGP6 denotes SUNWISE SEZ GURGAON. INGGS6 denotes SUNCITY SEZ GURGAON. INGGU6 denotes URP LTD.. INGGV1 denotes GANGAVARAM PORT. INGHA1 denotes Ghogha. INGHC6 denotes ASF INSIGNIA SEZ. INGHPB denotes Ghasuapara. INGHR6 denotes Garhi Harsaru Gurgao. INGHWB denotes Gauhati Steamerghat. INGID6 denotes MID PLTD SEZ GURGAON. INGIN6 denotes Gandhidham. INGJIB denotes Gunji. INGJXB denotes Ghojadanga. INGKJ2 denotes Golakganj Railway St. INGKJB denotes Golakganj LCS. INGLY6 denotes APIIC MAHABOOBNAGAR. INGMI6 denotes MID PVT LTD.. INGNA6 denotes APPL, SEZ. INGNC6 denotes GIFT SEZ LTD. INGNG6 denotes GIDC, SEZ. INGNL6 denotes LOMA ITPARK GHANSOLI. INGNP6 denotes GPRPL SEZ GURGAON. INGNR6 denotes LIPL/MARRIPLEMGUNTUR. INGNT6 denotes TCSL, SEZ. INGOI4 denotes Goa. INGOP4 denotes Gorakhpur. INGPB6 denotes PROGRESSIVE GURGAON. INGPR1 denotes Gopalpur. INGRD6 denotes Mumbai DP-II. INGRL6 denotes GPRL SEZ GURGAON. INGRN6 denotes RELIANCE SEZ GURGAON. INGRR6 denotes Mumbai DP-I. INGRS6 denotes RAHEJA SEZ GURGAON. INGRW6 denotes APM ICD BHAMBOLIKHED. INGTGB denotes Gitaldah road. INGTI6 denotes INFOSYS TECH. LTD.. INGTR2 denotes Guntur. INGTS6 denotes SP PVT. LTD.. INGTZB denotes Getandah. INGUX4 denotes Guna. INGWL4 denotes Gwalior. INGWL6 denotes Malanpuri (Gwalior). INGWM4 denotes VIJAYAWADA AIRPORT. INHAL1 denotes Haldia. INHAN6 denotes HINDAUN ICD KARAULI. INHAO6 denotes OPTOINFRA/SEZ/HASSAN. INHAS6 denotes HASSAN ICD. INHBB6 denotes SDPL SEZ BENGALURU. INHBX4 denotes Hubli.

**Evidence** [__init__.py L567–631](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L567-L631) `<module>`; [custom_fields.py L17–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L17-L19) `<module>`

---

<a id="i-const-setup-160"></a>

### I-CONST-SETUP-160 · Port choices from INHDD6 to INIXW6

`data-model` · trigger `called-by:metadata initialization` · applies to Sales Invoice, Delivery Note · India-specific · confidence high

Use the code as the stored value and display it followed by a spaced hyphen and the recorded location. Keep these choices in sequence. INHDD6 denotes SIDCUL ICD PANTNAGAR. INHEB6 denotes GOCL SEZ BENGALURU. INHEI6 denotes INFOSYS/SEZ/MYSORE. INHEM6 denotes MEBP/SEZ/BANGALORE. INHGLB denotes Hingalganj. INHGT1 denotes Hangarkatta. INHIR6 denotes SHB ICD SURAT. INHJR4 denotes Khajuraho. INHLD2 denotes Haldibari Railway St. INHLE6 denotes INFY SEZ BEGURHOBLI. INHLIB denotes Hilli. INHND1 denotes HEMNAGAR PORT. INHON1 denotes Honavar. INHPI6 denotes SANDKHERA ICD KASHIP. INHRN1 denotes Harnai. INHSF6 denotes KIADBFP SEZ HASSAN. INHSP6 denotes KIADBP SEZ HASSAN. INHSS4 denotes Hissar. INHST6 denotes KIADBT SEZ HASSAN. INHSU6 denotes ICD HOSUR. INHTSB denotes Hatisar. INHUR6 denotes M/S RASSI, SEZ. INHWR1 denotes Honawar. INHYB6 denotes LHT PARK PVT. LTD.. INHYD4 denotes Hyderabad. INHYD5 denotes FPO HYDERABAD. INHYD6 denotes Hyderabad. INHZA1 denotes HAZIRA, SURAT. INHZA6 denotes Hazira SEZ, Surat. INIDR4 denotes Indore. INIDR6 denotes Indore(EPZ/SEZ). INIGU6 denotes Coimbatore Irugur IC. INILP6 denotes Tiruvallur-ILP ICD. INIMF4 denotes Imphal. ININB6 denotes CRYSTAL IT PARK, SEZ. ININD6 denotes ICD Pithampur. ININI6 denotes IMPETUS INFOTECH SEZ. ININN6 denotes INFOSYS SEZ INDORE. ININT6 denotes TCS SEZ INDORE. INISK4 denotes Nasik. INISK6 denotes Nasik. INIXA4 denotes Agartala. INIXB4 denotes Bagdogra. INIXC4 denotes Chandigarh. INIXD4 denotes Allahabad. INIXE1 denotes Mangalore. INIXE4 denotes Mangalore. INIXG4 denotes Belgaum. INIXH4 denotes Kailashahar. INIXI4 denotes Lilabari. INIXJ4 denotes Jammu. INIXK4 denotes Keshod. INIXL4 denotes Leh. INIXL5 denotes FPO LEH. INIXM4 denotes Madurai. INIXM6 denotes MaduraiICD. INIXN4 denotes Khowai. INIXP4 denotes Pathankot. INIXQ4 denotes Kamalpur. INIXR4 denotes Ranchi. INIXS4 denotes Silchar. INIXT4 denotes Pasighat. INIXU4 denotes AURANGABAD. INIXW4 denotes Jamshedpur. INIXW6 denotes Jamshedpur ICD.

**Evidence** [__init__.py L632–696](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L632-L696) `<module>`; [custom_fields.py L17–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L17-L19) `<module>`

---

<a id="i-const-setup-161"></a>

### I-CONST-SETUP-161 · Port choices from INIXY1 to INKJB6

`data-model` · trigger `called-by:metadata initialization` · applies to Sales Invoice, Delivery Note · India-specific · confidence high

Use the code as the stored value and display it followed by a spaced hyphen and the recorded location. Keep these choices in sequence. INIXY1 denotes Kandla. INIXY4 denotes Kandla. INIXY6 denotes Kandla SEZ. INIXZ1 denotes Port Blair. INIXZ4 denotes Port Blair. INJAI4 denotes Jaipur. INJAI5 denotes Jaipur. INJAI6 denotes Jaipur. INJAK1 denotes Jakhau. INJAL6 denotes Jalgaon. INJAYB denotes Jayanagar. INJBD1 denotes Jafrabad. INJBL6 denotes E-COMPLEX SEZ/Amreli. INJBNB denotes JOGBANI. INJDA1 denotes Jodia. INJDH4 denotes Jodhpur. INJDH6 denotes Jodhpur. INJGA4 denotes Jamnagar. INJGB4 denotes Jagdalpur. INJGD1 denotes Jaigad. INJGI6 denotes GENPACT SEZ JAIPUR. INJHA6 denotes VEDANTA ALU. LTD.. INJHOB denotes Jhulaghat (Pithoraga. INJHV6 denotes VEDANTASEZJHARSUGUDA. INJIGB denotes Jaigaon. INJJK6 denotes ICD JSL JAJPUR. INJKA6 denotes SACHANA ICD VIRAMGAM. INJLR4 denotes Jabalpur. INJNJ6 denotes NEWFOUND SEZ THANE. INJNR4 denotes Nashik-Janori ACC. INJNR6 denotes Nashik-Janori ICD. INJPGB denotes Jalpaiguri. INJPI6 denotes RIICO SEZ 1 SITAPUR. INJPV6 denotes VATIKA SEZ JAIPUR. INJPW6 denotes MWC JAIPUR LTD.. INJRH4 denotes Jorhat. INJSA4 denotes Jaisalmer. INJSG6 denotes CONCOR JHARSUGUDA. INJSM6 denotes ADANI POWER SEZ. INJSZ6 denotes JAIPUR SEZ. INJTP1 denotes Jaitapur. INJUC6 denotes Jalandhar. INJUX6 denotes Basni Jodhpur ICD. INJWAB denotes Jarwa. INKAK1 denotes Kakinada. INKAK6 denotes Kakinada. INKAL1 denotes Kallai. INKAP6 denotes Kapadra (Surat). INKAR6 denotes Karur ICD. INKAT1 denotes KATTUPALLI PORT. INKBC6 denotes ICD HAZIRA. INKBT1 denotes Khambhat. INKCG6 denotes NSL SEZ PVT. LTD.. INKDD6 denotes Karedu. INKDI1 denotes Kadmat Island. INKDL6 denotes KANDLA SEZ. INKDN1 denotes Kodinar(Muldwarka). INKDP1 denotes Kondiapetnam. INKELB denotes Kel Sahar Subdivisio. INKGG6 denotes GLOBAL/SEZ/BANGALORE. INKGJ1 denotes KARIMGANJ STEAMERGHA. INKHD6 denotes ICD Kheda-Dhar. INKIW1 denotes Kelwa. INKJA6 denotes APP/SEZ/DODAKANAHALI. INKJB6 denotes BAGMAN/SEZ/BANGALORE.

**Evidence** [__init__.py L697–761](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L697-L761) `<module>`; [custom_fields.py L17–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L17-L19) `<module>`

---

<a id="i-const-setup-162"></a>

### I-CONST-SETUP-162 · Port choices from INKJD6 to INKYM6

`data-model` · trigger `called-by:metadata initialization` · applies to Sales Invoice, Delivery Note · India-specific · confidence high

Use the code as the stored value and display it followed by a spaced hyphen and the recorded location. Keep these choices in sequence. INKJD6 denotes DIVYA/SEZ/BANGALORE. INKJG6 denotes GOPALAN/SEZ/BANGALOR. INKJH6 denotes HCL/SEZ/BANGALORE. INKJIB denotes PIPRAUN LCS. INKJM6 denotes BD SEZ BENGALURU. INKJR6 denotes BBREL KUNDALAHALLI. INKKR1 denotes Kilakari. INKKU6 denotes Kanakpura Jaipur ICD. INKLB6 denotes BLUE/SEZ/ERNAKULAM. INKLC6 denotes CARB/SEZ/ERNAKULAM. INKLG6 denotes SGS/SEZ/ERNAKULAM. INKLH4 denotes Kohlapur. INKLI6 denotes INFOPARK/SEZ/EKM. INKLK6 denotes KINFRA KANAYANNOOR. INKLM6 denotes MULTISERVCEKALAMBOLI. INKLN6 denotes IT/ITES/SEZ/KALAMBOL. INKLS6 denotes SMART CITY SEZ KOCHI. INKLY1 denotes Kalyan. INKMAB denotes KULKULI LCS. INKMB1 denotes Kumbharu. INKMI6 denotes INFO SEZ ERNAKULAM. INKML6 denotes DEIPL KURUBARAPALLI. INKND1 denotes Kankudy. INKNK6 denotes INFOPARK SEZ KORATTY. INKNLB denotes Kunauli. INKNU4 denotes Kanpur. INKNU5 denotes FPO KANPUR. INKNU6 denotes Kanpur. INKOC5 denotes Kochi. INKOD1 denotes Kodinar. INKOI1 denotes Koilthottum. INKOK1 denotes Koka. INKON1 denotes Konarak. INKPK6 denotes CONCOR ICD MIHAN. INKRI1 denotes Krishnapatnam. INKRK1 denotes Karaikal. INKRM6 denotes MADC LTD.. INKRN1 denotes Karanja. INKRP1 denotes Kiranpani. INKRW1 denotes Karwar. INKSG1 denotes Kasargod. INKSH1 denotes Kelshi. INKSP1 denotes Kulasekarapatnam. INKTD1 denotes Kotda. INKTGB denotes Katarniyaghat. INKTI1 denotes Kiltan Island. INKTRB denotes Kathihar. INKTT6 denotes Kota. INKTU4 denotes Kota. INKTU6 denotes Kota. INKTW1 denotes Koteshwar. INKTY6 denotes CHEYYAR POCHAMPALLI. INKUK1 denotes KOLLAM PORT. INKUK6 denotes KSITIL/SEZ/KOLLAM. INKUR6 denotes OIIDC SEZ KHURDA. INKUU4 denotes Kulu. INKVI1 denotes Kavi. INKVL1 denotes Kovalam. INKVR6 denotes WFPML SEZ KOVVUR. INKVT1 denotes Kavaratti Island. INKWAB denotes Khunwa. INKWGB denotes Khowaighat. INKWHB denotes KAKRAHAWA LCS. INKXJ2 denotes Karimganj Railway St. INKYM6 denotes KOTTAYAM.

**Evidence** [__init__.py L762–826](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L762-L826) `<module>`; [custom_fields.py L17–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L17-L19) `<module>`

---

<a id="i-const-setup-163"></a>

### I-CONST-SETUP-163 · Port choices from INKZE6 to INMLW1

`data-model` · trigger `called-by:metadata initialization` · applies to Sales Invoice, Delivery Note · India-specific · confidence high

Use the code as the stored value and display it followed by a spaced hyphen and the recorded location. Keep these choices in sequence. INKZE6 denotes E TECH-I/SEZ/THPURAM. INKZP6 denotes E PARK-III/SEZ/T'RAM. INKZT6 denotes E PARK-II/SEZ/TPURAM. INLCH6 denotes HCL IT SEZ LUCKNOW. INLDA4 denotes Malda. INLDH6 denotes Ludhiana. INLGLB denotes Lalgola Town. INLKO4 denotes Lucknow. INLKQB denotes LAUKAHA LCS. INLON6 denotes ICD Loni. INLPB6 denotes BBLLP NANAKRAMGUDA. INLPC6 denotes CMC LTD.. INLPD6 denotes M/S DLF, SEZ. INLPG6 denotes GCPL SEZ KOKAPET. INLPI6 denotes M/S SUNDEW, SEZ. INLPJ6 denotes RELIANCE SEZ. INLPM6 denotes MDL NANAKRAMGUDA. INLPR1 denotes Leapuram. INLPS6 denotes D NSL IP LTD.. INLPW6 denotes WIPRO LTD. HYDERABAD. INLTBB denotes Latu Bazar. INLUD6 denotes LUDHIANA. INLUH4 denotes Ludhiana. INLUH5 denotes FPO LUDHIANA. INLUH6 denotes Ludhiana. INLWG6 denotes WIPRO LTD.. INMAA1 denotes Chennai (Ex Madras). INMAA4 denotes Chennai (Ex Madras). INMAA5 denotes Chennai (Ex Madras). INMAA6 denotes Chennai(EPZ/SEZ). INMAB6 denotes BRIGADE/SEZ/KANNADA. INMAE6 denotes EC OF TAMIL NADU. INMAH1 denotes Mahe. INMAI6 denotes INFOSYS/SEZ/MANGALOR. INMAL1 denotes Malpe. INMAP1 denotes Masulipatnam. INMAQ6 denotes MANGALORE SEZ. INMAS6 denotes TRIL INFOPARK LTD.. INMBC6 denotes Moradabad(EPZ/SEZ). INMBD6 denotes Pakwara (Moradabad). INMBS6 denotes Madhosingh ICD. INMCI1 denotes Minicoi I. INMDA1 denotes Magdalla. INMDD6 denotes Mandideep ICD. INMDE6 denotes APIIC SEZ MEDAK. INMDG6 denotes Margao. INMDK1 denotes Muldwarka. INMDP1 denotes Mandapam. INMDU6 denotes KERN ICD MADURAI. INMDV1 denotes Mandvi. INMDW1 denotes Meadows. INMEA6 denotes APIIC-SEZ/ViII-LALGA. INMEC6 denotes EC OF TAMIL NADU. INMGHB denotes Mahendraganj. INMGR1 denotes Mangrol. INMHA1 denotes Mahuva. INMHDB denotes Kotawalighat (Mohedi. INMHE1 denotes Mahe. INMHGB denotes Mahurighat. INMHN2 denotes Mahisashan Railway S. INMKCB denotes Manikarchar. INMKD6 denotes MIKADO SEZ GURGAON. INMLI1 denotes Maroli. INMLP1 denotes Mallipuram. INMLW1 denotes Malwan.

**Evidence** [__init__.py L827–891](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L827-L891) `<module>`; [custom_fields.py L17–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L17-L19) `<module>`

---

<a id="i-const-setup-164"></a>

### I-CONST-SETUP-164 · Port choices from INMNB2 to INOKH1

`data-model` · trigger `called-by:metadata initialization` · applies to Sales Invoice, Delivery Note · India-specific · confidence high

Use the code as the stored value and display it followed by a spaced hyphen and the recorded location. Keep these choices in sequence. INMNB2 denotes Munabao Railway Stat. INMNR1 denotes Manori. INMNUB denotes Manu. INMNW1 denotes Mandwa. INMOH4 denotes Mohanbari. INMOR2 denotes Moradabad. INMPC1 denotes TEST. INMPR6 denotes Malanpur ICD. INMQK6 denotes KIADB/SEZ/MANGALORE. INMRA1 denotes Mora. INMRD1 denotes Murad. INMREB denotes Moreh. INMRG4 denotes Margao. INMRJ6 denotes Miraj. INMRM1 denotes Marmagoa. INMSR6 denotes RENAIS/SEZ/BANGALORE. INMTW1 denotes Metwad. INMUC6 denotes SCPL/SEZ/MULUND. INMUL6 denotes Mulund ICD. INMUN1 denotes Mundra. INMUR1 denotes Murad. INMUZ6 denotes MODINAGAR ICD. INMWA6 denotes ICD Maliwada. INMYB1 denotes Mayabandar. INMYL6 denotes L AND T/SEZ/MYSORE. INMYO6 denotes OPTOINFRA/SEZ/MYSORE. INMYQ4 denotes Mysore. INMZA4 denotes Muzaffarnagar. INMZU4 denotes Muzaffarpur. INNAG4 denotes Nagpur. INNAG6 denotes Nagpur. INNAN1 denotes Nancowrie. INNAV1 denotes Navlakhi. INNDA6 denotes Noida(EPZ/SEZ). INNDC4 denotes Nanded. INNDG1 denotes Nandgaon. INNDP1 denotes Tuglakabad. INNEE1 denotes Neendakara. INNEL1 denotes Nellore. INNGB6 denotes BUTIBORI ICD NAGPUR. INNGKB denotes NAGARKATA LCS. INNGO6 denotes OSE SEZ NOIDA. INNGP6 denotes Nagpur. INNGRB denotes Nepalgunj Road. INNGSB denotes Village Namgaya Ship. INNKI6 denotes INDIABULLS NASHIK. INNKNB denotes Namkhana. INNML1 denotes New Mangalore. INNMTB denotes Neamati steamer Ghat. INNNN6 denotes AMRL SEZ NANGUNERI. INNPGB denotes Nampong. INNPT1 denotes Nagapattinam. INNRP6 denotes AA LTD.. INNSA1 denotes Jawaharlal Nehru (Nh. INNSK6 denotes Nasik. INNTLB denotes SHERATHANG LCS. INNTVB denotes THOOTHIBARI LCS. INNUR6 denotes Kundli. INNVB1 denotes Navabunder(with its. INNVP1 denotes Navaspur. INNVT1 denotes Nivti. INNVY4 denotes Neyveli. INNWP1 denotes Newapur. INNYP6 denotes APIIC LTD.. INOKH1 denotes Okha.

**Evidence** [__init__.py L892–956](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L892-L956) `<module>`; [custom_fields.py L17–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L17-L19) `<module>`

---

<a id="i-const-setup-165"></a>

### I-CONST-SETUP-165 · Port choices from INOMN4 to INPUR1

`data-model` · trigger `called-by:metadata initialization` · applies to Sales Invoice, Delivery Note · India-specific · confidence high

Use the code as the stored value and display it followed by a spaced hyphen and the recorded location. Keep these choices in sequence. INOMN4 denotes Osmanabad. INOMU1 denotes Old Mundra Port. INONJ1 denotes Onjal. INPAB4 denotes Bilaspur. INPAK6 denotes KSITIL/SEZ/PAYYANOOR. INPAN1 denotes Panaji Port. INPAO6 denotes HBS SEZ PANOLI. INPAP2 denotes Panipat. INPAT4 denotes Patna. INPAV1 denotes Pipavav (Victor) Por. INPAV2 denotes Pipavav (Victor) Por. INPBD1 denotes Porbandar. INPBD4 denotes Porbandar. INPBLB denotes KAMARDWISA LCS. INPDD1 denotes Padubidri Minor Port. INPEK6 denotes EKIPL/SEZ/PUNE. INPGH4 denotes Pantnagar. INPHBB denotes Phulbari. INPID1 denotes Port Indai. INPIN1 denotes Pindhara. INPIT6 denotes ITL/SEZ/PUNE. INPKD6 denotes IGEL SEZ SETTIPALI. INPKR6 denotes ICD PALI, REWARI. INPMB1 denotes Pamban. INPMP6 denotes Pimpri. INPMT6 denotes MTDCCL/SEZ/PUNE. INPNB6 denotes BTSL SEZ PUNE. INPNE6 denotes NT PVT. LTD.. INPNF5 denotes PATNA FPO. INPNI6 denotes MITTAL SEZ PANIPAT. INPNJ1 denotes Panjim. INPNK6 denotes KLPPL PANKI. INPNL6 denotes PERSIPINA SEZ RAIGAD. INPNM1 denotes Panambur. INPNN1 denotes Ponnani. INPNP6 denotes Babarpur. INPNQ2 denotes Pune. INPNQ4 denotes Pune. INPNQ6 denotes SERUM BIO/SEZ/PUNE. INPNTB denotes Panitanki(Naxalbari). INPNU6 denotes TMSF PVT. LTD.. INPNV6 denotes ICD Panvel. INPNY1 denotes Pondicherry. INPNY4 denotes Pondicherry. INPNY6 denotes ICD PULICHAPALLAM. INPPG6 denotes Patparganj ICD,DELHI. INPPJ1 denotes Pellet Plant Jetty a. INPRD6 denotes PREPL SEZ PERUNGUDI. INPRG1 denotes Purangad. INPRK6 denotes ICD POWARKHEDA. INPRT1 denotes Paradeep. INPSH1 denotes Palshet. INPSI6 denotes SIPL/SEZ/PUNE. INPSN6 denotes PERFECT SEZ NOIDA. INPSP6 denotes NSPL SEZ HINJEWADI. INPTL6 denotes Patli ICD. INPTN1 denotes Portonovo. INPTPB denotes Petrapole LCS. INPUA6 denotes AIGP SEZ WAGHOLI. INPUE6 denotes EON KHARADI SEZ. INPUI6 denotes KIPPLGDPLSEZ KHARADI. INPUL1 denotes Pulicat. INPUM6 denotes MIDC PUNE. INPUN6 denotes M/S KBTV PVT., PUNE. INPUR1 denotes Puri.

**Evidence** [__init__.py L957–1021](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L957-L1021) `<module>`; [custom_fields.py L17–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L17-L19) `<module>`

---

<a id="i-const-setup-166"></a>

### I-CONST-SETUP-166 · Port choices from INPUT4 to INSIK1

`data-model` · trigger `called-by:metadata initialization` · applies to Sales Invoice, Delivery Note · India-specific · confidence high

Use the code as the stored value and display it followed by a spaced hyphen and the recorded location. Keep these choices in sequence. INPUT4 denotes Puttaparthi. INPVL6 denotes Panvel ICD. INPVS6 denotes SNPIP SEZ TAMBARAM. INPWL6 denotes PALWAL ICD. INPYB4 denotes Jeypore. INPYS6 denotes SIPCOT SEZ ERODE. INQRH6 denotes HTPL ICD KILARAIPUR. INQRP6 denotes ADANI ICD KILARAIPUR. INQUI1 denotes Quilon. INRAI6 denotes Raipur. INRAJ4 denotes Rajkot. INRAJ6 denotes Rajkot. INRAM1 denotes Rameshwaram. INRDP2 denotes Radhikapur Railway S. INREA6 denotes Rewari. INRED1 denotes Redi. INREW4 denotes Rewa. INRGBB denotes Old Raghna Bazar. INRGH4 denotes Balurghat. INRGJ2 denotes RAIGANJ LCS RLY. INRGT1 denotes Ranghat Bay. INRGUB denotes Ryngku. INRJA4 denotes Rajahmundry. INRJI4 denotes Rajouri. INRJN6 denotes LS PVT. LTD.. INRJP1 denotes Rajpara. INRJR1 denotes Rajpuri. INRKG1 denotes Rajakkamangalam. INRMD4 denotes Ramagundam. INRML6 denotes CONCOR ICDNAYARAIPUR. INRNC5 denotes RANCHI FPO. INRNG2 denotes Ranaghat Railway Sta. INRNR1 denotes Ranpar. INRPL6 denotes Raddipalam. INRPR4 denotes Raipur. INRPR6 denotes Raipur. INRPU5 denotes RAIPUR FPO. INRRI1 denotes Raili. INRRK4 denotes Rourkela. INRTC1 denotes Ratnagiri. INRTC4 denotes Ratnagiri. INRTM6 denotes CONCOR ICD RATLAM. INRUP4 denotes Rupsi. INRVD1 denotes Revdanda. INRWR1 denotes Rameshwaram. INRXLB denotes Raxaul. INSABB denotes Sabroom. INSAC6 denotes Sachin (Surat). INSAJ6 denotes NAVKAR ICD UMBERGAON. INSAL1 denotes Salaya. INSAS6 denotes INFOSYS SEZ MOHALI. INSAU6 denotes THAR DRY PORT. INSBC6 denotes BIOCON SEZ BANGALORE. INSBH1 denotes Sinbhour. INSBI6 denotes ICD Sabarmati. INSBK6 denotes KIADB/SEZ/BANGALORE. INSBL6 denotes INFOSYS/SEZ/BANGLORE. INSBW6 denotes WIPRO ELEC/SEZ/BLR. INSBZ1 denotes SHELLA BAZAR. INSCH6 denotes SAP-SEZ SURAT. INSGF6 denotes GRFL ICD SAHNEWAL. INSHI1 denotes Shirola. INSHL4 denotes Shillong. INSHP1 denotes Sinbhour Port. INSIK1 denotes Sikka.

**Evidence** [__init__.py L1022–1086](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1022-L1086) `<module>`; [custom_fields.py L17–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L17-L19) `<module>`

---

<a id="i-const-setup-167"></a>

### I-CONST-SETUP-167 · Port choices from INSJR6 to INTKD2

`data-model` · trigger `called-by:metadata initialization` · applies to Sales Invoice, Delivery Note · India-specific · confidence high

Use the code as the stored value and display it followed by a spaced hyphen and the recorded location. Keep these choices in sequence. INSJR6 denotes Surajpur. INSKD6 denotes ICD KALINGANAGAR. INSKPB denotes Sukhia Pokhari. INSLL6 denotes Singanallur. INSLR2 denotes Silcher R.M.S. Offic. INSLRB denotes Silcher Steamerghat. INSLT6 denotes SALT LAKE (EPZ/SEZ). INSLV4 denotes Simla. INSMK6 denotes KEONICS/SEZ/SHIMOGA. INSMPB denotes Srimantapur. INSMR1 denotes Simor. INSNA6 denotes ANSAL SEZ SONEPAT. INSNBB denotes Sonabarsa. INSNF6 denotes ICD, Hyderabad. INSNG2 denotes Singabad Railway Sta. INSNI6 denotes KANECH, ICD SAHNEWAL. INSNLB denotes Sonauli. INSNN6 denotes APIIC LTD.. INSNR6 denotes ARI LTD.. INSNS6 denotes NLE PVT. LTD.. INSPC6 denotes CCLPIL SEZ VIZAG. INSPE6 denotes ASDI SEZ NELLORE. INSRE6 denotes Saharanpur. INSRK6 denotes KSITILA/SEZ/PALI/ALZ. INSRV1 denotes Surasani-Yanam. INSSE4 denotes Sholapur. INSTFB denotes SIKTA LCS. INSTIB denotes Sitai. INSTM6 denotes MIDC PHALTAN SEZ. INSTP1 denotes Satpati. INSTRB denotes Sutarkandi. INSTT6 denotes Dadri STTPL CFS. INSTU6 denotes MIDC SEZ SATARA. INSTV1 denotes Surat. INSTV4 denotes Surat. INSTV6 denotes Surat(EPZ/SEZ). INSWD1 denotes Shriwardhan. INSXE6 denotes ELCOT AMMAPALAYAM. INSXR4 denotes Srinagar. INSXR5 denotes FPO SRINAGAR. INSXV4 denotes Salem. INSXV6 denotes Salem. INTAD1 denotes Tadri. INTAS6 denotes SRICITYPVTLTD-SEZ. INTBC6 denotes CTS PVT. LTD.. INTBM6 denotes PHPL SEZ KANCHEPURAM. INTBP6 denotes SPIPL SEZ, PERUGULTH. INTBS6 denotes HEXAWARE TECH. LTD.. INTBT6 denotes TCS LTD.. INTCR6 denotes M/S TICS, ICD MATHIL. INTDE6 denotes Tudiyalur-Coimbatore. INTEI4 denotes Tezu. INTEL1 denotes Tellicherry. INTEN6 denotes SIPCOT GANGAKONDAN. INTEZ4 denotes Tezpur. INTGN6 denotes KEIPL/ PUNE. INTHA6 denotes Thar Dry Port Jodhpu. INTHL1 denotes Thal. INTHO6 denotes Tiruppur-Thottiplaya. INTIR4 denotes Tirupati. INTIV1 denotes Tiviri. INTJA1 denotes Talaja. INTJPB denotes Tezpur Steamerghat. INTJV4 denotes Thanjavur. INTKD2 denotes Tuglakabad.

**Evidence** [__init__.py L1087–1151](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1087-L1151) `<module>`; [custom_fields.py L17–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L17-L19) `<module>`

---

<a id="i-const-setup-168"></a>

### I-CONST-SETUP-168 · Port choices from INTKD6 to INVNS6

`data-model` · trigger `called-by:metadata initialization` · applies to Sales Invoice, Delivery Note · India-specific · confidence high

Use the code as the stored value and display it followed by a spaced hyphen and the recorded location. Keep these choices in sequence. INTKD6 denotes Tuglakabad. INTKNB denotes Tikonia. INTLG6 denotes Pune-Talegoan ICD. INTLT6 denotes L&amp;T SBL L&amp;T CHENNAI. INTMI6 denotes M/S IFFCO KISAN, SEZ. INTMP1 denotes Trombay. INTMX6 denotes ICD, THIMMAPUR,. INTNA1 denotes Thana. INTNC6 denotes CCCL SEZ TUTICORIN. INTND1 denotes Tondi. INTNGB denotes Tungi. INTNI6 denotes HIPL SEZ. INTNK1 denotes Tankari. INTNS6 denotes SSL SEZ TUTICORIN. INTPH1 denotes Thopputhurai. INTPJ6 denotes ECTN SEZ TRICHY. INTPN1 denotes Talpona. INTRA1 denotes Tranquebar. INTRL6 denotes ICD Tiruvallur. INTRP1 denotes Tarapur. INTRV4 denotes Thiruvananthapuram. INTRZ4 denotes Tiruchirapalli. INTSI6 denotes HVCPL SEZ KADAYAM. INTTP6 denotes Dadri TTPL. INTTS1 denotes T.T. SHED (KIDDERPOR). INTUI6 denotes FCPL SEZ KESAVARAM. INTUN1 denotes Tuna. INTUP6 denotes Tirupur. INTUT1 denotes Tuticorin. INTUT6 denotes Tuticorin ICD. INTVC6 denotes KINFRAA SEZ. INTVT6 denotes ICD TONDIARPET CHENN. INTYR1 denotes Tirukkadayyur. INUDI6 denotes SYNEFRA-SEZ/UDUPI. INUDN6 denotes GHB-SEZ SURAT. INUDR4 denotes Udaipur. INUDR6 denotes Udaipur. INUDZ6 denotes Udaipur. INUKL6 denotes ETLISL SEZ ERODE. INULPB denotes Ultapani. INULW1 denotes Ulwa. INUMB1 denotes Umbergoan. INUMR1 denotes Umarsadi. INURF6 denotes FAB CITY SPV-SEZ/SRI. INURG6 denotes GMR HYDTABAD AVIATIO. INURI6 denotes INDU TECHZONE PVT.. INURT6 denotes TCS LTD. ADIBATLA. INUTN1 denotes Uttan. INVAD1 denotes Vadinar. INVAL6 denotes Valvada ICD. INVAP1 denotes Vapi. INVEN1 denotes Vengurla. INVEP1 denotes Veppalodai. INVGA4 denotes Vijayawada. INVGA5 denotes FPO VIJAYAWADA. INVGR6 denotes BHOJVA ICD VIRAMGAM. INVKH6 denotes HIRANANDANI BUIL.. INVKM1 denotes Valinokkam. INVLD6 denotes DISH/SEZ/KALYANGADH. INVLN6 denotes NG REALTY-SEZ/TALUKA. INVLR6 denotes SIPCOT LTD.. INVNG1 denotes Vengurla. INVNS4 denotes Varanasi. INVNS5 denotes FPO VARANASI. INVNS6 denotes Varanasi.

**Evidence** [__init__.py L1152–1216](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1152-L1216) `<module>`; [custom_fields.py L17–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L17-L19) `<module>`

---

<a id="i-const-setup-169"></a>

### I-CONST-SETUP-169 · Port choices from INVPI6 to INZIP6

`data-model` · trigger `called-by:metadata initialization` · applies to Sales Invoice, Delivery Note · India-specific · confidence high

Use the code as the stored value and display it followed by a spaced hyphen and the recorded location. Keep these choices in sequence. INVPI6 denotes Vapi. INVRD1 denotes Varavda. INVRU1 denotes Vadarevu. INVSA6 denotes APIIC (HALL NO.3). INVSI1 denotes Vansi-Borsi. INVSK6 denotes APIIC- (HALL NO. 2). INVSP6 denotes WIPRO SEZRESPUVANIPA. INVSV1 denotes Varsova. INVTC6 denotes CHEYYAR VELLORE. INVTZ1 denotes Visakhapatnam. INVTZ4 denotes Visakhapatnam. INVTZ6 denotes Visakhapatnam SEZ. INVVA1 denotes Veraval. INVYD1 denotes Vijaydurg. INVZJ1 denotes Vazhinjam. INVZM6 denotes DLL SEZ. INVZR6 denotes M/S DR. REDDY SEZ. INWAL6 denotes Waluj (Aurangabad). INWFD6 denotes ICD Bangalore. INWFI6 denotes INFO/SEZ/BANGALORE. INWFT6 denotes ITPL SEZ II BENGALUR. INWGC4 denotes Warrangal. INWRR6 denotes WARDHA POWER CO LTD. INYMA6 denotes MODERN ASSET SEZ II. INYNA6 denotes MOSERN ASSET SEZ I. INYNK6 denotes KIP/SEZ/N BANGALORE. INYNL6 denotes L&amp;T CEL SEZ II. INYNM6 denotes MILESTONE/SEZ/BLR. INYNT6 denotes L&amp;T CEL SEZ I. INZIP6 denotes ZIPL-SEZ AHMEDABAD.

**Evidence** [__init__.py L1217–1246](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1217-L1246) `<module>`; [custom_fields.py L17–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L17-L19) `<module>`

---

<a id="i-const-setup-170"></a>

### I-CONST-SETUP-170 · Currency names from BDT to IDR

`data-model` · trigger `called-by:metadata initialization` · applies to GST transactions · India-specific · confidence high

The currency lookup associates each identifier with its recorded name. Preserve the following entries. BDT denotes Bangladeshi taka. AED denotes United Arab Emirates dirham. AFN denotes Afghan afghani. ALL denotes Albanian lek. AMD denotes Armenian dram. ANG denotes Netherlands Antillean guilder. AOA denotes Angolan kwanza. ARS denotes Argentine peso. AUD denotes Australian dollar. AWG denotes Aruban florin. AZN denotes Azerbaijani manat. BAM denotes Bosnia and Herzegovina convertible mark. BBD denotes Barbados dollar. BGN denotes Bulgarian lev. BHD denotes Bahraini dinar. BIF denotes Burundian franc. BMD denotes Bermudian dollar. BND denotes Brunei dollar. BOB denotes Boliviano. BOV denotes Bolivian Mvdol (funds code). BRL denotes Brazilian real. BSD denotes Bahamian dollar. BTN denotes Bhutanese ngultrum. BWP denotes Botswana pula. BYN denotes Belarusian ruble. BZD denotes Belize dollar. CAD denotes Canadian dollar. CDF denotes Congolese franc. CHE denotes WIR Euro (complementary currency). CHF denotes Swiss franc. CHW denotes WIR Franc (complementary currency). CLF denotes Unidad de Fomento (funds code). CLP denotes Chilean peso. CNY denotes Renminbi (Chinese) yuan. COP denotes Colombian peso. COU denotes Unidad de Valor Real (UVR) (funds code). CRC denotes Costa Rican colon. CUC denotes Cuban convertible peso. CUP denotes Cuban peso. CVE denotes Cape Verdean escudo. CZK denotes Czech koruna. DJF denotes Djiboutian franc. DKK denotes Danish krone. DOP denotes Dominican peso. DZD denotes Algerian dinar. EGP denotes Egyptian pound. ERN denotes Eritrean nakfa. ETB denotes Ethiopian birr. EUR denotes Euro. FJD denotes Fiji dollar. FKP denotes Falkland Islands pound. GBP denotes Pound sterling. GEL denotes Georgian lari. GHS denotes Ghanaian cedi. GIP denotes Gibraltar pound. GMD denotes Gambian dalasi. GNF denotes Guinean franc. GTQ denotes Guatemalan quetzal. GYD denotes Guyanese dollar. HKD denotes Hong Kong dollar. HNL denotes Honduran lempira. HRK denotes Croatian kuna. HTG denotes Haitian gourde. HUF denotes Hungarian forint. IDR denotes Indonesian rupiah.

**Evidence** [__init__.py L1250–1314](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1250-L1314) `<module>`

---

<a id="i-const-setup-171"></a>

### I-CONST-SETUP-171 · Currency names from ILS to SLL

`data-model` · trigger `called-by:metadata initialization` · applies to GST transactions · India-specific · confidence high

The currency lookup associates each identifier with its recorded name. Preserve the following entries. ILS denotes Israeli new shekel. INR denotes Indian rupee. IQD denotes Iraqi dinar. IRR denotes Iranian rial. ISK denotes Icelandic króna. JMD denotes Jamaican dollar. JOD denotes Jordanian dinar. JPY denotes Japanese yen. KES denotes Kenyan shilling. KGS denotes Kyrgyzstani som. KHR denotes Cambodian riel. KMF denotes Comoro franc. KPW denotes North Korean won. KRW denotes South Korean won. KWD denotes Kuwaiti dinar. KYD denotes Cayman Islands dollar. KZT denotes Kazakhstani tenge. LAK denotes Lao kip. LBP denotes Lebanese pound. LKR denotes Sri Lankan rupee. LRD denotes Liberian dollar. LSL denotes Lesotho loti. LYD denotes Libyan dinar. MAD denotes Moroccan dirham. MDL denotes Moldovan leu. MGA denotes Malagasy ariary. MKD denotes Macedonian denar. MMK denotes Myanmar kyat. MNT denotes Mongolian tögrög. MOP denotes Macanese pataca. MRU denotes Mauritanian ouguiya. MUR denotes Mauritian rupee. MVR denotes Maldivian rufiyaa. MWK denotes Malawian kwacha. MXN denotes Mexican peso. MXV denotes Mexican Unidad de Inversion (UDI) (funds code). MYR denotes Malaysian ringgit. MZN denotes Mozambican metical. NAD denotes Namibian dollar. NGN denotes Nigerian naira. NIO denotes Nicaraguan córdoba. NOK denotes Norwegian krone. NPR denotes Nepalese rupee. NZD denotes New Zealand dollar. OMR denotes Omani rial. PAB denotes Panamanian balboa. PEN denotes Peruvian sol. PGK denotes Papua New Guinean kina. PHP denotes Philippine peso. PKR denotes Pakistani rupee. PLN denotes Polish zloty. PYG denotes Paraguayan guaraní. QAR denotes Qatari riyal. RON denotes Romanian leu. RSD denotes Serbian dinar. RUB denotes Russian ruble. RWF denotes Rwandan franc. SAR denotes Saudi riyal. SBD denotes Solomon Islands dollar. SCR denotes Seychelles rupee. SDG denotes Sudanese pound. SEK denotes Swedish krona/kronor. SGD denotes Singapore dollar. SHP denotes Saint Helena pound. SLL denotes Sierra Leonean leone.

**Evidence** [__init__.py L1315–1379](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1315-L1379) `<module>`

---

<a id="i-const-setup-172"></a>

### I-CONST-SETUP-172 · Currency names from SOS to ZWL

`data-model` · trigger `called-by:metadata initialization` · applies to GST transactions · India-specific · confidence high

The currency lookup associates each identifier with its recorded name. Preserve the following entries. SOS denotes Somali shilling. SRD denotes Surinamese dollar. SSP denotes South Sudanese pound. STN denotes São Tomé and Príncipe dobra. SVC denotes Salvadoran colón. SYP denotes Syrian pound. SZL denotes Swazi lilangeni. THB denotes Thai baht. TJS denotes Tajikistani somoni. TMT denotes Turkmenistan manat. TND denotes Tunisian dinar. TOP denotes Tongan pa?anga. TRY denotes Turkish lira. TTD denotes Trinidad and Tobago dollar. TWD denotes New Taiwan dollar. TZS denotes Tanzanian shilling. UAH denotes Ukrainian hryvnia. UGX denotes Ugandan shilling. USD denotes United States dollar. USN denotes United States dollar (next day) (funds code). UYI denotes Uruguay Peso en Unidades Indexadas (URUIURUI) (funds code). UYU denotes Uruguayan peso. UYW denotes Unidad previsional. UZS denotes Uzbekistan som. VES denotes Venezuelan bolívar soberano. VND denotes Vietnamese d?ng. VUV denotes Vanuatu vatu. WST denotes Samoan tala. XAF denotes CFA franc BEAC. XAG denotes Silver (one troy ounce). XAU denotes Gold (one troy ounce). XBA denotes European Composite Unit (EURCO) (bond market unit). XBB denotes European Monetary Unit (E.M.U.-6) (bond market unit). XBC denotes European Unit of Account 9 (E.U.A.-9) (bond market unit). XBD denotes European Unit of Account 17 (E.U.A.-17) (bond market unit). XCD denotes East Caribbean dollar. XDR denotes Special drawing rights. XOF denotes CFA franc BCEAO. XPD denotes Palladium (one troy ounce). XPF denotes CFP franc (franc Pacifique). XPT denotes Platinum (one troy ounce). XSU denotes SUCRE. XTS denotes Code reserved for testing. XUA denotes ADB Unit of Account. XXX denotes No currency. YER denotes Yemeni rial. ZAR denotes South African rand. ZMW denotes Zambian kwacha. ZWL denotes Zimbabwean dollar.

**Evidence** [__init__.py L1380–1428](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1380-L1428) `<module>`

---

<a id="i-const-setup-173"></a>

### I-CONST-SETUP-173 · Subcontracting Order · section break taxes

`data-model` · trigger `called-by:create_custom_fields` · applies to Subcontracting Order · India-specific · confidence high

On Subcontracting Order, place `section_break_taxes` (Section Break) after `total`. Display the field only when a `purchase_order` exists and the company is listed in `indian_registered_companies` and GST Settings enables `enable_api`, `enable_e_waybill` and `enable_e_waybill_for_sc`. In the field metadata, hide the border.

**Conditions**

- Display the field only when a `purchase_order` exists and the company is listed in `indian_registered_companies` and GST Settings enables `enable_api`, `enable_e_waybill` and `enable_e_waybill_for_sc`.

**Settings**

- Display the field only when a `purchase_order` exists and the company is listed in `indian_registered_companies` and GST Settings enables `enable_api`, `enable_e_waybill` and `enable_e_waybill_for_sc`.

**Evidence** [custom_fields.py L72–74](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L72-L74) `<module>`; [custom_fields.py L73–80](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L73-L80) `<module>`; [utils.js L696–730](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L696-L730) `<module>`; [utils.js L66–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L66-L72) `<module>`

---

<a id="i-const-setup-174"></a>

### I-CONST-SETUP-174 · Subcontracting Receipt · section break taxes

`data-model` · trigger `called-by:create_custom_fields` · applies to Subcontracting Receipt · India-specific · confidence high

On Subcontracting Receipt, place `section_break_taxes` (Section Break) after `total`. Display the field only when the company is listed in `indian_registered_companies` and GST Settings enables `enable_api`, `enable_e_waybill` and `enable_e_waybill_for_sc`. In the field metadata, hide the border.

**Conditions**

- Display the field only when the company is listed in `indian_registered_companies` and GST Settings enables `enable_api`, `enable_e_waybill` and `enable_e_waybill_for_sc`.

**Settings**

- Display the field only when the company is listed in `indian_registered_companies` and GST Settings enables `enable_api`, `enable_e_waybill` and `enable_e_waybill_for_sc`.

**Evidence** [custom_fields.py L82–84](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L82-L84) `<module>`; [custom_fields.py L83–90](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L83-L90) `<module>`; [utils.js L696–730](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L696-L730) `<module>`; [utils.js L66–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L66-L72) `<module>`

---

<a id="i-const-setup-175"></a>

### I-CONST-SETUP-175 · Subcontracting Receipt · section break ref doc

`data-model` · trigger `called-by:create_custom_fields` · applies to Subcontracting Receipt · India-specific · confidence high

On Subcontracting Receipt, place `section_break_ref_doc` (Section Break) after `bill_date`. Display the field only when `is_return` is not numeric one.

**Conditions**

- Display the field only when `is_return` is not numeric one.

**Evidence** [custom_fields.py L82–84](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L82-L84) `<module>`; [custom_fields.py L91–97](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L91-L97) `<module>`

---

<a id="i-const-setup-176"></a>

### I-CONST-SETUP-176 · Subcontracting Receipt · fetch original doc ref

`data-model` · trigger `called-by:create_custom_fields` · applies to Subcontracting Receipt · India-specific · confidence high

On Subcontracting Receipt, place `fetch_original_doc_ref` (Button) after `section_break_ref_doc`.

**Evidence** [custom_fields.py L82–84](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L82-L84) `<module>`; [custom_fields.py L98–103](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L98-L103) `<module>`

---

<a id="i-const-setup-177"></a>

### I-CONST-SETUP-177 · Subcontracting Receipt · doc references

`data-model` · trigger `called-by:create_custom_fields` · applies to Subcontracting Receipt · India-specific · confidence high

On Subcontracting Receipt, place `doc_references` (Table for Dynamic Link) after `fetch_original_doc_ref`.

**Evidence** [custom_fields.py L82–84](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L82-L84) `<module>`; [custom_fields.py L104–110](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L104-L110) `<module>`

---

<a id="i-const-setup-178"></a>

### I-CONST-SETUP-178 · Subcontracting Order · supplier gstin

`data-model` · trigger `called-by:create_custom_fields` · applies to Subcontracting Order, Subcontracting Receipt · India-specific · confidence high

On Subcontracting Order and Subcontracting Receipt, place `supplier_gstin` (Data) after `address_display`. Fetch `gstin` from `supplier_address`. In the field metadata, make it read-only, omit it from print and disable translation. The form label is Job Worker GSTIN.

**Evidence** [custom_fields.py L112–114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L112-L114) `<module>`; [custom_fields.py L113–122](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L113-L122) `<module>`

---

<a id="i-const-setup-179"></a>

### I-CONST-SETUP-179 · Subcontracting Order · gst category

`data-model` · trigger `called-by:create_custom_fields` · applies to Subcontracting Order, Subcontracting Receipt · India-specific · confidence high

On Subcontracting Order and Subcontracting Receipt, place `gst_category` (Data) after `supplier_gstin`. Fetch `gst_category` from `supplier_address` even over an existing value. In the field metadata, make it read-only, omit it from print and disable translation.

**Evidence** [custom_fields.py L112–114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L112-L114) `<module>`; [custom_fields.py L123–133](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L123-L133) `<module>`

---

<a id="i-const-setup-180"></a>

### I-CONST-SETUP-180 · Subcontracting Order · company gstin

`data-model` · trigger `called-by:create_custom_fields` · applies to Subcontracting Order, Subcontracting Receipt · India-specific · confidence high

On Subcontracting Order and Subcontracting Receipt, place `company_gstin` (Data) after `billing_address_display`. Fetch `gstin` from `billing_address`. In the field metadata, make it read-only, omit it from print and disable translation.

**Evidence** [custom_fields.py L112–114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L112-L114) `<module>`; [custom_fields.py L134–143](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L134-L143) `<module>`

---

<a id="i-const-setup-181"></a>

### I-CONST-SETUP-181 · Subcontracting Order · place of supply

`data-model` · trigger `called-by:create_custom_fields` · applies to Subcontracting Order, Subcontracting Receipt · India-specific · confidence high

On Subcontracting Order and Subcontracting Receipt, place `place_of_supply` (Autocomplete) after `company_gstin`. Offer the sorted options from [I-CONST-SETUP-002](/kb/rules/i-const-setup-1/#i-const-setup-002). Clear automatic fetching. In the field metadata, clear the static read-only flag, omit it from print and disable translation. The form label is Destination of Supply.

**Evidence** [custom_fields.py L112–114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L112-L114) `<module>`; [custom_fields.py L144–154](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L144-L154) `<module>`

---

<a id="i-const-setup-182"></a>

### I-CONST-SETUP-182 · Subcontracting Order · tax category

`data-model` · trigger `called-by:create_custom_fields` · applies to Subcontracting Order, Subcontracting Receipt, Stock Entry, Asset Movement · India-specific · confidence high

On Subcontracting Order, Subcontracting Receipt, Stock Entry and Asset Movement, place `tax_category` (Link for Tax Category) after `section_break_taxes`. In the field metadata, omit it from print.

**Evidence** [custom_fields.py L156–158](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L156-L158) `<module>`; [custom_fields.py L157–164](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L157-L164) `<module>`

---

<a id="i-const-setup-183"></a>

### I-CONST-SETUP-183 · Subcontracting Order · taxes and charges

`data-model` · trigger `called-by:create_custom_fields` · applies to Subcontracting Order, Subcontracting Receipt, Stock Entry, Asset Movement · India-specific · confidence high

On Subcontracting Order, Subcontracting Receipt, Stock Entry and Asset Movement, place `taxes_and_charges` (Link for Sales Taxes and Charges Template) after `tax_category`. In the field metadata, omit it from print.

**Evidence** [custom_fields.py L156–158](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L156-L158) `<module>`; [custom_fields.py L165–172](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L165-L172) `<module>`

---

<a id="i-const-setup-184"></a>

### I-CONST-SETUP-184 · Subcontracting Order · taxes

`data-model` · trigger `called-by:create_custom_fields` · applies to Subcontracting Order, Subcontracting Receipt, Stock Entry, Asset Movement · India-specific · confidence high

On Subcontracting Order, Subcontracting Receipt, Stock Entry and Asset Movement, place `taxes` (Table for India Compliance Taxes and Charges) after `taxes_and_charges`. The form label is Estimated Taxes.

**Evidence** [custom_fields.py L156–158](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L156-L158) `<module>`; [custom_fields.py L173–179](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L173-L179) `<module>`

---

<a id="i-const-setup-185"></a>

### I-CONST-SETUP-185 · Subcontracting Order · section break total

`data-model` · trigger `called-by:create_custom_fields` · applies to Subcontracting Order, Subcontracting Receipt, Stock Entry, Asset Movement · India-specific · confidence high

On Subcontracting Order, Subcontracting Receipt, Stock Entry and Asset Movement, place `section_break_total` (Section Break) after `taxes`.

**Evidence** [custom_fields.py L156–158](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L156-L158) `<module>`; [custom_fields.py L180–184](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L180-L184) `<module>`

---

<a id="i-const-setup-186"></a>

### I-CONST-SETUP-186 · Subcontracting Order · total taxes

`data-model` · trigger `called-by:create_custom_fields` · applies to Subcontracting Order, Subcontracting Receipt, Stock Entry, Asset Movement · India-specific · confidence high

On Subcontracting Order, Subcontracting Receipt, Stock Entry and Asset Movement, place `total_taxes` (Currency) after `section_break_total`. Use the company default currency. In the field metadata, make it read-only.

**Evidence** [custom_fields.py L156–158](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L156-L158) `<module>`; [custom_fields.py L185–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L185-L192) `<module>`

---

<a id="i-const-setup-187"></a>

### I-CONST-SETUP-187 · Subcontracting Order · cb grand total

`data-model` · trigger `called-by:create_custom_fields` · applies to Subcontracting Order, Subcontracting Receipt, Stock Entry, Asset Movement · India-specific · confidence high

On Subcontracting Order, Subcontracting Receipt, Stock Entry and Asset Movement, place `cb_grand_total` (Column Break) after `total_taxes`.

**Evidence** [custom_fields.py L156–158](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L156-L158) `<module>`; [custom_fields.py L193–197](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L193-L197) `<module>`

---

<a id="i-const-setup-188"></a>

### I-CONST-SETUP-188 · Subcontracting Order · base grand total

`data-model` · trigger `called-by:create_custom_fields` · applies to Subcontracting Order, Subcontracting Receipt, Stock Entry, Asset Movement · India-specific · confidence high

On Subcontracting Order, Subcontracting Receipt, Stock Entry and Asset Movement, place `base_grand_total` (Currency) after `cb_grand_total`. Use the company default currency. In the field metadata, make it read-only.

**Evidence** [custom_fields.py L156–158](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L156-L158) `<module>`; [custom_fields.py L198–205](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L198-L205) `<module>`

---

<a id="i-const-setup-189"></a>

### I-CONST-SETUP-189 · Stock Entry · section break taxes

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `section_break_taxes` (Section Break) after `get_stock_and_rate`. Display the field only when the company is listed in `indian_registered_companies` and GST Settings enables `enable_api`, `enable_e_waybill` and `enable_e_waybill_for_sc` and purpose is Material Transfer, Material Issue, Send to Subcontractor, Subcontracting Delivery or Return Raw Material to Customer.

**Conditions**

- Display the field only when the company is listed in `indian_registered_companies` and GST Settings enables `enable_api`, `enable_e_waybill` and `enable_e_waybill_for_sc` and purpose is Material Transfer, Material Issue, Send to Subcontractor, Subcontracting Delivery or Return Raw Material to Customer.

**Settings**

- Display the field only when the company is listed in `indian_registered_companies` and GST Settings enables `enable_api`, `enable_e_waybill` and `enable_e_waybill_for_sc` and purpose is Material Transfer, Material Issue, Send to Subcontractor, Subcontracting Delivery or Return Raw Material to Customer.

**Evidence** [custom_fields.py L207–209](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L207-L209) `<module>`; [custom_fields.py L208–214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L208-L214) `<module>`; [utils.js L696–730](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L696-L730) `<module>`; [utils.js L66–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L66-L72) `<module>`

---

<a id="i-const-setup-190"></a>

### I-CONST-SETUP-190 · Stock Entry · tab break ewaybill

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `tab_break_ewaybill` (Tab Break) after `address_display`. Display the field only when the company is listed in `indian_registered_companies` and GST Settings enables `enable_api`, `enable_e_waybill` and `enable_e_waybill_for_sc` and purpose is Material Transfer, Material Issue, Send to Subcontractor, Subcontracting Delivery or Return Raw Material to Customer.

**Conditions**

- Display the field only when the company is listed in `indian_registered_companies` and GST Settings enables `enable_api`, `enable_e_waybill` and `enable_e_waybill_for_sc` and purpose is Material Transfer, Material Issue, Send to Subcontractor, Subcontracting Delivery or Return Raw Material to Customer.

**Settings**

- Display the field only when the company is listed in `indian_registered_companies` and GST Settings enables `enable_api`, `enable_e_waybill` and `enable_e_waybill_for_sc` and purpose is Material Transfer, Material Issue, Send to Subcontractor, Subcontracting Delivery or Return Raw Material to Customer.

**Evidence** [custom_fields.py L207–209](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L207-L209) `<module>`; [custom_fields.py L215–221](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L215-L221) `<module>`; [utils.js L696–730](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L696-L730) `<module>`; [utils.js L66–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L66-L72) `<module>`

---

<a id="i-const-setup-191"></a>

### I-CONST-SETUP-191 · Stock Entry · section break ref doc

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `section_break_ref_doc` (Section Break) after `value_difference`. Display the field only when purpose is Material Transfer and `is_return` is set.

**Conditions**

- Display the field only when purpose is Material Transfer and `is_return` is set.

**Evidence** [custom_fields.py L207–209](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L207-L209) `<module>`; [custom_fields.py L222–228](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L222-L228) `<module>`

---

<a id="i-const-setup-192"></a>

### I-CONST-SETUP-192 · Stock Entry · fetch original doc ref

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `fetch_original_doc_ref` (Button) after `section_break_ref_doc`.

**Evidence** [custom_fields.py L207–209](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L207-L209) `<module>`; [custom_fields.py L229–234](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L229-L234) `<module>`

---

<a id="i-const-setup-193"></a>

### I-CONST-SETUP-193 · Stock Entry · doc references

`data-model` · trigger `called-by:create_custom_fields` · applies to Stock Entry · India-specific · confidence high

On Stock Entry, place `doc_references` (Table for Dynamic Link) after `fetch_original_doc_ref`.

**Evidence** [custom_fields.py L207–209](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L207-L209) `<module>`; [custom_fields.py L235–241](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L235-L241) `<module>`

---

<a id="i-const-setup-194"></a>

### I-CONST-SETUP-194 · Asset Movement · section break taxes

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement · India-specific · confidence high

On Asset Movement, place `section_break_taxes` (Section Break) after `assets`. Display the field only when the company is listed in `indian_registered_companies` and GST Settings enables `enable_api`, `enable_e_waybill` and `enable_e_waybill_from_asset_movement`.

**Conditions**

- Display the field only when the company is listed in `indian_registered_companies` and GST Settings enables `enable_api`, `enable_e_waybill` and `enable_e_waybill_from_asset_movement`.

**Settings**

- Display the field only when the company is listed in `indian_registered_companies` and GST Settings enables `enable_api`, `enable_e_waybill` and `enable_e_waybill_from_asset_movement`.

**Evidence** [custom_fields.py L243–245](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L243-L245) `<module>`; [custom_fields.py L244–250](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L244-L250) `<module>`; [utils.js L696–730](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L696-L730) `<module>`; [utils.js L66–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L66-L72) `<module>`

---

<a id="i-const-setup-195"></a>

### I-CONST-SETUP-195 · Asset Movement · tab break ewaybill

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement · India-specific · confidence high

On Asset Movement, place `tab_break_ewaybill` (Tab Break) after `amended_from`. Display the field only when the company is listed in `indian_registered_companies` and GST Settings enables `enable_api`, `enable_e_waybill` and `enable_e_waybill_from_asset_movement`.

**Conditions**

- Display the field only when the company is listed in `indian_registered_companies` and GST Settings enables `enable_api`, `enable_e_waybill` and `enable_e_waybill_from_asset_movement`.

**Settings**

- Display the field only when the company is listed in `indian_registered_companies` and GST Settings enables `enable_api`, `enable_e_waybill` and `enable_e_waybill_from_asset_movement`.

**Evidence** [custom_fields.py L243–245](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L243-L245) `<module>`; [custom_fields.py L251–257](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L251-L257) `<module>`; [utils.js L696–730](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L696-L730) `<module>`; [utils.js L66–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L66-L72) `<module>`

---

<a id="i-const-setup-196"></a>

### I-CONST-SETUP-196 · Asset Movement · connections tab

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement · India-specific · confidence high

On Asset Movement, place `connections_tab` (Tab Break) after `gst_vehicle_type`. In the field metadata, display the dashboard.

**Evidence** [custom_fields.py L243–245](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L243-L245) `<module>`; [custom_fields.py L258–265](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L258-L265) `<module>`

---

<a id="i-const-setup-197"></a>

### I-CONST-SETUP-197 · Asset Movement Item · item details section

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement Item · India-specific · confidence high

On Asset Movement Item, place `item_details_section` (Section Break) after `to_employee`.

**Evidence** [custom_fields.py L267–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L267-L269) `<module>`; [custom_fields.py L268–272](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L268-L272) `<module>`

---

<a id="i-const-setup-198"></a>

### I-CONST-SETUP-198 · Asset Movement Item · item code

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement Item · India-specific · confidence high

On Asset Movement Item, place `item_code` (Link for Item) after `item_details_section`. Fetch `item_code` from `asset`. In the field metadata, make it read-only and omit it from print.

**Evidence** [custom_fields.py L267–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L267-L269) `<module>`; [custom_fields.py L273–282](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L273-L282) `<module>`

---

<a id="i-const-setup-199"></a>

### I-CONST-SETUP-199 · Asset Movement Item · gst hsn code

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement Item · India-specific · confidence high

On Asset Movement Item, place `gst_hsn_code` (Autocomplete) after `item_code`. Fetch `gst_hsn_code` from `item_code` only while empty. In the field metadata, omit it from print, allow updates after submission and disable translation.

**Conditions**

- Fetch `gst_hsn_code` from `item_code` only while empty.

**Evidence** [custom_fields.py L267–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L267-L269) `<module>`; [custom_fields.py L58–68](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L58-L68) `<module>`; [custom_fields.py L283–283](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L283-L283) `<module>`

---

<a id="i-const-setup-200"></a>

### I-CONST-SETUP-200 · Asset Movement Item · cb item

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement Item · India-specific · confidence high

On Asset Movement Item, place `cb_item` (Column Break) after `gst_hsn_code`.

**Evidence** [custom_fields.py L267–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L267-L269) `<module>`; [custom_fields.py L284–288](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L284-L288) `<module>`

---

<a id="i-const-setup-201"></a>

### I-CONST-SETUP-201 · Asset Movement Item · item name

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement Item · India-specific · confidence high

On Asset Movement Item, place `item_name` (Data) after `cb_item`. Fetch `item_name` from `asset`. In the field metadata, make it read-only, omit it from print and disable translation.

**Evidence** [custom_fields.py L267–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L267-L269) `<module>`; [custom_fields.py L289–298](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L289-L298) `<module>`

---

<a id="i-const-setup-202"></a>

### I-CONST-SETUP-202 · Asset Movement Item · qty section

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement Item · India-specific · confidence high

On Asset Movement Item, place `qty_section` (Section Break) after `item_name`.

**Evidence** [custom_fields.py L267–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L267-L269) `<module>`; [custom_fields.py L299–303](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L299-L303) `<module>`

---

<a id="i-const-setup-203"></a>

### I-CONST-SETUP-203 · Asset Movement Item · qty

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement Item · India-specific · confidence high

On Asset Movement Item, place `qty` (Float) after `qty_section`. Default the value to 1. In the field metadata, make it read-only and omit it from print.

**Evidence** [custom_fields.py L267–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L267-L269) `<module>`; [custom_fields.py L304–313](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L304-L313) `<module>`

---

<a id="i-const-setup-204"></a>

### I-CONST-SETUP-204 · Asset Movement Item · cb qty

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement Item · India-specific · confidence high

On Asset Movement Item, place `cb_qty` (Column Break) after `qty`.

**Evidence** [custom_fields.py L267–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L267-L269) `<module>`; [custom_fields.py L314–318](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L314-L318) `<module>`

---

<a id="i-const-setup-205"></a>

### I-CONST-SETUP-205 · Asset Movement Item · uom

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement Item · India-specific · confidence high

On Asset Movement Item, place `uom` (Link for UOM) after `cb_qty`. Fetch `stock_uom` from `item_code`. In the field metadata, make it read-only and omit it from print.

**Evidence** [custom_fields.py L267–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L267-L269) `<module>`; [custom_fields.py L319–328](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L319-L328) `<module>`

---

<a id="i-const-setup-206"></a>

### I-CONST-SETUP-206 · Asset Movement Item · net values section

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement Item · India-specific · confidence high

On Asset Movement Item, place `net_values_section` (Section Break) after `uom`.

**Evidence** [custom_fields.py L267–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L267-L269) `<module>`; [custom_fields.py L329–333](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L329-L333) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-const-setup-207"></a>

### I-CONST-SETUP-207 · Asset Movement Item · item tax template

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement Item · India-specific · confidence high

On Asset Movement Item, place `item_tax_template` (Link for Item Tax Template) after `net_values_section`. In the field metadata, omit it from print, exclude it from copies and include it in lists.

**Evidence** [custom_fields.py L267–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L267-L269) `<module>`; [custom_fields.py L334–343](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L334-L343) `<module>`

---

<a id="i-const-setup-208"></a>

### I-CONST-SETUP-208 · Asset Movement Item · gst treatment

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement Item · India-specific · confidence high

On Asset Movement Item, place `gst_treatment` (Autocomplete) after `item_tax_template`. Offer Taxable, Zero-Rated, Nil-Rated, Exempted, Non-GST. Fetch `gst_treatment` from `item_tax_template` only while empty. In the field metadata, make it read-only, omit it from print, exclude it from copies and disable translation.

**Conditions**

- Fetch `gst_treatment` from `item_tax_template` only while empty.

**Evidence** [custom_fields.py L267–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L267-L269) `<module>`; [custom_fields.py L344–356](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L344-L356) `<module>`

---

<a id="i-const-setup-209"></a>

### I-CONST-SETUP-209 · Asset Movement Item · cb taxable value

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement Item · India-specific · confidence high

On Asset Movement Item, place `cb_taxable_value` (Column Break) after `gst_treatment`.

**Evidence** [custom_fields.py L267–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L267-L269) `<module>`; [custom_fields.py L357–361](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L357-L361) `<module>`

---

<a id="i-const-setup-210"></a>

### I-CONST-SETUP-210 · Asset Movement Item · taxable value

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement Item · India-specific · confidence high

On Asset Movement Item, place `taxable_value` (Currency) after `cb_taxable_value`. Use the company default currency. In the field metadata, make it read-only, omit it from print and exclude it from copies. The form label is Estimated Taxable Value.

**Evidence** [custom_fields.py L267–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L267-L269) `<module>`; [custom_fields.py L362–371](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L362-L371) `<module>`

---

<a id="i-const-setup-211"></a>

### I-CONST-SETUP-211 · Asset Movement Item · gst details section

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement Item · India-specific · confidence high

On Asset Movement Item, place `gst_details_section` (Section Break) after `taxable_value`. In the field metadata, allow collapse.

**Evidence** [custom_fields.py L267–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L267-L269) `<module>`; [custom_fields.py L372–378](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L372-L378) `<module>`

---

<a id="i-const-setup-212"></a>

### I-CONST-SETUP-212 · Asset Movement Item · igst rate

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement Item · India-specific · confidence high

On Asset Movement Item, place `igst_rate` (Float) after `gst_details_section`. In the field metadata, make it read-only, omit it from print, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L267–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L267-L269) `<module>`; [custom_fields.py L379–388](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L379-L388) `<module>`

---

<a id="i-const-setup-213"></a>

### I-CONST-SETUP-213 · Asset Movement Item · cgst rate

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement Item · India-specific · confidence high

On Asset Movement Item, place `cgst_rate` (Float) after `igst_rate`. In the field metadata, make it read-only, omit it from print, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L267–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L267-L269) `<module>`; [custom_fields.py L389–398](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L389-L398) `<module>`

---

<a id="i-const-setup-214"></a>

### I-CONST-SETUP-214 · Asset Movement Item · sgst rate

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement Item · India-specific · confidence high

On Asset Movement Item, place `sgst_rate` (Float) after `cgst_rate`. In the field metadata, make it read-only, omit it from print, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L267–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L267-L269) `<module>`; [custom_fields.py L399–408](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L399-L408) `<module>`

---

<a id="i-const-setup-215"></a>

### I-CONST-SETUP-215 · Asset Movement Item · cess rate

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement Item · India-specific · confidence high

On Asset Movement Item, place `cess_rate` (Float) after `sgst_rate`. In the field metadata, make it read-only, omit it from print, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L267–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L267-L269) `<module>`; [custom_fields.py L409–418](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L409-L418) `<module>`

---

<a id="i-const-setup-216"></a>

### I-CONST-SETUP-216 · Asset Movement Item · cess non advol rate

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement Item · India-specific · confidence high

On Asset Movement Item, place `cess_non_advol_rate` (Float) after `cess_rate`. In the field metadata, make it read-only, omit it from print, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L267–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L267-L269) `<module>`; [custom_fields.py L419–428](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L419-L428) `<module>`

---

<a id="i-const-setup-217"></a>

### I-CONST-SETUP-217 · Asset Movement Item · cb gst details

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement Item · India-specific · confidence high

On Asset Movement Item, place `cb_gst_details` (Column Break) after `cess_non_advol_rate`.

**Evidence** [custom_fields.py L267–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L267-L269) `<module>`; [custom_fields.py L429–433](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L429-L433) `<module>`

---

<a id="i-const-setup-218"></a>

### I-CONST-SETUP-218 · Asset Movement Item · igst amount

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement Item · India-specific · confidence high

On Asset Movement Item, place `igst_amount` (Currency) after `cb_gst_details`. Use the company default currency. In the field metadata, make it read-only, omit it from print, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L267–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L267-L269) `<module>`; [custom_fields.py L434–444](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L434-L444) `<module>`

---

<a id="i-const-setup-219"></a>

### I-CONST-SETUP-219 · Asset Movement Item · cgst amount

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement Item · India-specific · confidence high

On Asset Movement Item, place `cgst_amount` (Currency) after `igst_amount`. Use the company default currency. In the field metadata, make it read-only, omit it from print, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L267–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L267-L269) `<module>`; [custom_fields.py L445–455](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L445-L455) `<module>`

---

<a id="i-const-setup-220"></a>

### I-CONST-SETUP-220 · Asset Movement Item · sgst amount

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement Item · India-specific · confidence high

On Asset Movement Item, place `sgst_amount` (Currency) after `cgst_amount`. Use the company default currency. In the field metadata, make it read-only, omit it from print, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L267–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L267-L269) `<module>`; [custom_fields.py L456–466](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L456-L466) `<module>`

---

<a id="i-const-setup-221"></a>

### I-CONST-SETUP-221 · Asset Movement Item · cess amount

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement Item · India-specific · confidence high

On Asset Movement Item, place `cess_amount` (Currency) after `sgst_amount`. Use the company default currency. In the field metadata, make it read-only, omit it from print, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L267–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L267-L269) `<module>`; [custom_fields.py L467–477](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L467-L477) `<module>`

---

<a id="i-const-setup-222"></a>

### I-CONST-SETUP-222 · Asset Movement Item · cess non advol amount

`data-model` · trigger `called-by:create_custom_fields` · applies to Asset Movement Item · India-specific · confidence high

On Asset Movement Item, place `cess_non_advol_amount` (Currency) after `cess_amount`. Use the company default currency. In the field metadata, make it read-only, omit it from print, exclude it from copies and disable translation.

**Evidence** [custom_fields.py L267–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L267-L269) `<module>`; [custom_fields.py L478–488](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L478-L488) `<module>`

---

<a id="i-const-setup-223"></a>

### I-CONST-SETUP-223 · Company · tax details section

`data-model` · trigger `called-by:create_custom_fields` · applies to Company · India-specific · confidence high

On Company, place `tax_details_section` (Section Break) after `parent_company`.

**Evidence** [custom_fields.py L490–492](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L490-L492) `<module>`; [custom_fields.py L28–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L28-L33) `<module>`; [custom_fields.py L491–494](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L491-L494) `<module>`

---

<a id="i-const-setup-224"></a>

### I-CONST-SETUP-224 · Company · gstin

`data-model` · trigger `called-by:create_custom_fields` · applies to Company · India-specific · confidence high

On Company, place `gstin` (Autocomplete) after `tax_details_section`. In the field metadata, disable translation.

**Evidence** [custom_fields.py L490–492](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L490-L492) `<module>`; [custom_fields.py L34–40](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L34-L40) `<module>`

---

<a id="i-const-setup-225"></a>

### I-CONST-SETUP-225 · Company · tax details column break

`data-model` · trigger `called-by:create_custom_fields` · applies to Company · India-specific · confidence high

On Company, place `tax_details_column_break` (Column Break) after `pan`.

**Evidence** [custom_fields.py L490–492](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L490-L492) `<module>`; [custom_fields.py L41–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L41-L45) `<module>`

---

<a id="i-const-setup-226"></a>

### I-CONST-SETUP-226 · Company · gst category

`data-model` · trigger `called-by:create_custom_fields` · applies to Company · India-specific · confidence high

On Company, place `gst_category` (Select) after `tax_details_column_break`. Offer the category sequence in [I-CONST-SETUP-149](/kb/rules/i-const-setup-2/#i-const-setup-149). Default the value to Unregistered. Require a value. In the field metadata, disable translation.

**Refused when**

- The form cannot be completed with this required field empty.

**Evidence** [custom_fields.py L490–492](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L490-L492) `<module>`; [custom_fields.py L46–55](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L46-L55) `<module>`; [custom_fields.py L14–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L14-L16) `<module>`

---

<a id="i-const-setup-227"></a>

### I-CONST-SETUP-227 · Company · default gst rate

`data-model` · trigger `called-by:create_custom_fields` · applies to Company · India-specific · confidence high

On Company, place `default_gst_rate` (Select) after `country`. Offer the text forms of rates 0.000, 0.100, 0.250, 1.000, 1.500, 3.000, 5.000, 6.000, 7.500, 12.000, 18.000, 28.000 and 40.000 with redundant trailing zeros removed but at least one decimal place, in set iteration order. Default the value to 18.0. Display the field only when country is India and the document is local and new. In the field metadata, disable translation. This rate is intended for sales and purchase tax template creation.

**Conditions**

- Display the field only when country is India and the document is local and new.

**Evidence** [custom_fields.py L490–492](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L490-L492) `<module>`; [custom_fields.py L496–506](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L496-L506) `<module>`; [__init__.py L1431–1445](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1431-L1445) `<module>`

---

<a id="i-const-setup-228"></a>

### I-CONST-SETUP-228 · Company · default customs expense account

`data-model` · trigger `called-by:create_custom_fields` · applies to Company · India-specific · confidence high

On Company, place `default_customs_expense_account` (Link for Account) after `unrealized_profit_loss_account`.

**Evidence** [custom_fields.py L490–492](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L490-L492) `<module>`; [custom_fields.py L507–513](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L507-L513) `<module>`

---

<a id="i-const-setup-229"></a>

### I-CONST-SETUP-229 · Company · default customs payable account

`data-model` · trigger `called-by:create_custom_fields` · applies to Company · India-specific · confidence high

On Company, place `default_customs_payable_account` (Link for Account) after `default_finance_book`.

**Evidence** [custom_fields.py L490–492](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L490-L492) `<module>`; [custom_fields.py L514–520](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L514-L520) `<module>`

---

<a id="i-const-setup-230"></a>

### I-CONST-SETUP-230 · Company · default gst expense account

`data-model` · trigger `called-by:create_custom_fields` · applies to Company · India-specific · confidence high

On Company, place `default_gst_expense_account` (Link for Account) after `default_customs_expense_account`.

**Evidence** [custom_fields.py L490–492](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L490-L492) `<module>`; [custom_fields.py L521–527](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L521-L527) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-const-setup-231"></a>

### I-CONST-SETUP-231 · Company · default isd provisional account

`data-model` · trigger `called-by:create_custom_fields` · applies to Company · India-specific · confidence high

On Company, place `default_isd_provisional_account` (Link for Account) after `default_gst_expense_account`.

**Evidence** [custom_fields.py L490–492](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L490-L492) `<module>`; [custom_fields.py L528–534](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L528-L534) `<module>`

---

<a id="i-const-setup-232"></a>

### I-CONST-SETUP-232 · Company · print options

`data-model` · trigger `called-by:create_custom_fields` · applies to Company · India-specific · confidence high

On Company, place `print_options` (Tab Break) after `dashboard_tab`.

**Evidence** [custom_fields.py L490–492](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L490-L492) `<module>`; [custom_fields.py L535–540](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L535-L540) `<module>`

---

<a id="i-const-setup-233"></a>

### I-CONST-SETUP-233 · Company · show physical signature

`data-model` · trigger `called-by:create_custom_fields` · applies to Company · India-specific · confidence high

On Company, place `show_physical_signature` (Check) after `print_options`.

**Evidence** [custom_fields.py L490–492](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L490-L492) `<module>`; [custom_fields.py L541–546](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L541-L546) `<module>`

---

<a id="i-const-setup-234"></a>

### I-CONST-SETUP-234 · Company · bank details for printing

`data-model` · trigger `called-by:create_custom_fields` · applies to Company · India-specific · confidence high

On Company, place `bank_details_for_printing` (Table for Company Print Options) after `show_physical_signature`.

**Evidence** [custom_fields.py L490–492](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L490-L492) `<module>`; [custom_fields.py L547–553](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L547-L553) `<module>`

---

<a id="i-const-setup-235"></a>

### I-CONST-SETUP-235 · Company · registration details for printing

`data-model` · trigger `called-by:create_custom_fields` · applies to Company · India-specific · confidence high

On Company, place `registration_details_for_printing` (Table for Company Print Options) after `bank_details_for_printing`.

**Evidence** [custom_fields.py L490–492](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L490-L492) `<module>`; [custom_fields.py L554–560](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L554-L560) `<module>`

---

<a id="i-const-setup-236"></a>

### I-CONST-SETUP-236 · Customer · tax details section

`data-model` · trigger `called-by:create_custom_fields` · applies to Customer, Supplier · India-specific · confidence high

On Customer and Supplier, place `tax_details_section` (Section Break) after `tax_tab`.

**Evidence** [custom_fields.py L562–562](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L562-L562) `<module>`; [custom_fields.py L28–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L28-L33) `<module>`

---

<a id="i-const-setup-237"></a>

### I-CONST-SETUP-237 · Customer · gstin

`data-model` · trigger `called-by:create_custom_fields` · applies to Customer, Supplier · India-specific · confidence high

On Customer and Supplier, place `gstin` (Autocomplete) after `tax_details_section`. In the field metadata, disable translation.

**Evidence** [custom_fields.py L562–562](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L562-L562) `<module>`; [custom_fields.py L34–40](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L34-L40) `<module>`

---

<a id="i-const-setup-238"></a>

### I-CONST-SETUP-238 · Customer · tax details column break

`data-model` · trigger `called-by:create_custom_fields` · applies to Customer, Supplier · India-specific · confidence high

On Customer and Supplier, place `tax_details_column_break` (Column Break) after `pan`.

**Evidence** [custom_fields.py L562–562](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L562-L562) `<module>`; [custom_fields.py L41–45](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L41-L45) `<module>`

---

<a id="i-const-setup-239"></a>

### I-CONST-SETUP-239 · Customer · gst category

`data-model` · trigger `called-by:create_custom_fields` · applies to Customer, Supplier · India-specific · confidence high

On Customer and Supplier, place `gst_category` (Select) after `tax_details_column_break`. Offer the category sequence in [I-CONST-SETUP-149](/kb/rules/i-const-setup-2/#i-const-setup-149). Default the value to Unregistered. Require a value. In the field metadata, disable translation.

**Refused when**

- The form cannot be completed with this required field empty.

**Evidence** [custom_fields.py L562–562](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L562-L562) `<module>`; [custom_fields.py L46–55](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L46-L55) `<module>`; [custom_fields.py L14–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L14-L16) `<module>`

---

<a id="i-const-setup-240"></a>

### I-CONST-SETUP-240 · Purchase Order · supplier gstin

`data-model` · trigger `called-by:create_custom_fields` · applies to Purchase Order, Purchase Receipt, Purchase Invoice, Supplier Quotation · India-specific · confidence high

On Purchase Order, Purchase Receipt, Purchase Invoice and Supplier Quotation, place `supplier_gstin` (Data) after `address_display`. Fetch `gstin` from `supplier_address`. In the field metadata, make it read-only, omit it from print and disable translation.

**Evidence** [custom_fields.py L564–566](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L564-L566) `<module>`; [custom_fields.py L565–574](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L565-L574) `<module>`

**Audit** round 3 (after the re-read): faithful

---
