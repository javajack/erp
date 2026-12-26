---
title: "E-ACC-GL: rules 124 to 243"
description: "Rule catalogue for General ledger, payment ledger, party and deferred accounting, part 2 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 5 for [General ledger, payment ledger, party and deferred accounting](/kb/accounting/e-acc-gl/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-gl-124"></a>

### E-ACC-GL-124 · Company and delivery address

`defaulting` · trigger `called-by:set_address_details from _get_party_details and get_lead_details` · applies to all transactions · confidence high

An explicit company address sets only `company_address` at this step. Otherwise, without a company add no fields. For a supplied company choose at most one enabled linked address, primary first, and render without an Address permission check. No match sets both `company_address` and `company_address_display` to null. For Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice fetch fields from a populated company address. For Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice, a supplied shipping address sets `shipping_address`, its display and fetched fields.

**Conditions**

- Company defaults require absent input. Sales fetches need a company address, and purchase shipping needs explicit input.
- Party assembly passes its internal access flag. The separate lead endpoint requires a populated, readable Lead and uses checked rendering.

**Refused when**

- The separate lead lookup refuses an inaccessible Lead before deriving addresses.
- An inaccessible named purchase shipping address blocks checked rendering. Template failures follow [E-ACC-GL-122](/kb/rules/e-acc-gl-1/#e-acc-gl-122).

**Edge cases**

- Empty input yields no rendered display. Mappings bypass named Address access checks. A shipping address name requires access unless the internal bypass is active. The later billing fallback is [E-ACC-GL-125](/kb/rules/e-acc-gl-2/#e-acc-gl-125).

**Evidence** [party.py L294–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L294-L312) `set_address_details`; [party.py L38–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L38-L51) `<module>`; [address.py L168–176](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L168-L176) `render_address`; [address.py L317–324](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L317-L324) `get_company_address`; [address.py L143–160](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L143-L160) `get_default_address`; [party.py L176–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L176-L187) `_get_party_details`; [lead.py L484–507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L484-L507) `get_lead_details`

**Audit** round 2 (before the re-read): incomplete

---

<a id="e-acc-gl-125"></a>

### E-ACC-GL-125 · Purchase billing and shipping fallback

`permission` · trigger `called-by:set_address_details from _get_party_details and get_lead_details` · applies to all transactions · confidence high

For purchases with a company address set it as billing address and use the existing company display if present. Otherwise render with read checks unless internal permissions are bypassed or a Dynamic Link connects that Address to the specified Company. Fetch billing fields. Only if shipping is still absent copy billing identity and display to shipping and fetch shipping fields. For rendering, empty inputs produce no display and mappings bypass the named Address permission check as in [E-ACC-GL-122](/kb/rules/e-acc-gl-1/#e-acc-gl-122). The company link exemption applies only to billing rendering. Supplier dispatch remains separate from company delivery, including when the billing address supplies delivery.

**Conditions**

- Supplier Quotation, Purchase Order, Purchase Receipt or Purchase Invoice has `company_address`. Rendering needs an absent company display. The company exemption requires a company and an exact Dynamic Link.
- Party assembly passes its internal access flag. The separate lead endpoint requires a populated, readable Lead and uses checked rendering.

**Refused when**

- If the address is outside the company and the user lacks address access, checked rendering denies access.
- The separate lead lookup refuses an inaccessible Lead before deriving addresses.

**Evidence** [party.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L303-L303) `set_address_details`; [party.py L313–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L313-L334) `set_address_details`; [party.py L1244–1249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1244-L1249) `is_company_address`; [address.py L168–176](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L168-L176) `render_address`; [party.py L38–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L38-L51) `<module>`; [party.py L176–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L176-L187) `_get_party_details`; [lead.py L484–507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L484-L507) `get_lead_details`; [party.py L269–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L269-L287) `set_address_details`

**Tests cited** `PartyTestCase.test_billing_address_outside_the_company_needs_address_read`

---

<a id="e-acc-gl-126"></a>

### E-ACC-GL-126 · Regional address dispatch

`integration` · trigger `called-by:set_address_details from _get_party_details and get_lead_details` · applies to all transactions · confidence high

Before the regional call, capture party billing and shipping or dispatch keys for return. Use the selected address category when populated, otherwise the party category, converted to text. Temporarily set the company flag for the nine transaction types in [E-ACC-GL-124](/kb/rules/e-acc-gl-2/#e-acc-gl-124). With a company use its cached country directly, otherwise try request country then system country. Run the last installed matching override or the empty base handler. Remove the company flag even on failure, without restoring an earlier value.

**Conditions**

- Only transaction types in `TRANSACTION_TYPES` invoke the regional handler.
- Party assembly passes its internal access flag. The separate lead endpoint requires a populated, readable Lead and uses checked rendering.

**Settings**

- Company country selects regional behavior.
- Accounts Settings `determine_address_tax_category_from` defaults to Billing Address. Shipping Address selects the second party key instead, including supplier dispatch. No other address is tried on a miss.

**Refused when**

- The separate lead lookup refuses an inaccessible Lead before deriving addresses.

**Evidence** [party.py L336–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L336-L349) `set_address_details`; [party.py L352–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L352-L354) `get_regional_address_details`; [party.py L38–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L38-L51) `<module>`; [__init__.py L121–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L121-L133) `get_region`; [__init__.py L136–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L136-L155) `allow_regional`; [party.py L176–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L176-L187) `_get_party_details`; [lead.py L484–507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L484-L507) `get_lead_details`; [regional.py L7–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/regional.py#L7-L13) `temporary_flag`; [party.py L836–858](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L836-L858) `get_address_tax_category`; [accounts_settings.json L124–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L124-L131) `<module>`; [party.py L269–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L269-L283) `set_address_details`

**Tests cited** `PartyTestCase.test_address_without_tax_category_should_fall_back_to_the_party`

---

<a id="e-acc-gl-127"></a>

### E-ACC-GL-127 · Indian party GST defaults

`integration` · trigger `called-by:set_address_details → get_regional_address_details via India regional override update_party_details` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice · India-specific · confidence high

The India Compliance callback returns no extra fields unless `company_gstin` is present or the company qualifies as Indian and registered. Resolve address fields by transaction side. Without the party address merge available party GST data, then recompute place of supply even if already present. For purchases lacking the reverse charge key, copy the supplier's reverse charge applicability when returned. For these sales types use customer address and billing address GSTIN. Purchases use supplier address and supplier GSTIN. Without the mapped address, only a nonempty string customer or supplier identifier triggers a master lookup. Copy any returned category and GSTIN to the working and returned details. See [E-ACC-GL-347](/kb/rules/e-acc-gl-3/#e-acc-gl-347) for the place calculation. A populated company GSTIN bypasses the country and registration lookup inside this helper. When the supplier lookup returns a row, copy even a false reverse-charge value. An existing key, including null, suppresses the lookup.

**Conditions**

- India Compliance is the selected India override for the transaction.
- A missing mapped address and a nonempty customer or supplier name string enable master lookup. Only a missing `is_reverse_charge` key enables supplier defaulting on purchases.
- The India address override runs only for Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice. Require a company GSTIN or an Indian company whose GST category differs from Unregistered.

**Evidence** [transaction.py L844–904](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L844-L904) `get_gst_details`; [party.py L352–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L352-L354) `get_regional_address_details`; [hooks.py L378–379](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L378-L379) `<module>`; [hooks.py L404–406](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L404-L406) `<module>`; [transaction.py L812–813](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L812-L813) `update_party_details`; [party.py L345–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L345-L349) `set_address_details`; [party.py L38–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L38-L51) `<module>`; [transaction.py L195–202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L195-L202) `is_indian_registered_company`; [transaction.py L860–874](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L860-L874) `get_gst_details`; [__init__.py L3–3](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L3-L3) `<module>`; [__init__.py L1488–1496](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1488-L1496) `<module>`; [get_item_details.py L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L41-L41) `<module>`; [transaction.py L975–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L975-L1017) `_get_address_fields`; [transaction.py L1020–1033](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1020-L1033) `get_party_gst_details`

---

<a id="e-acc-gl-128"></a>

### E-ACC-GL-128 · Indian tax suppression

`integration` · trigger `called-by:set_address_details → get_regional_address_details via India regional override update_party_details` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice · India-specific · confidence high

The India address override runs only for Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice. Require a company GSTIN or an Indian company whose GST category differs from Unregistered. Payment Entry is outside this hook and exits the shared helper before tax selection. Clear the template to empty text and tax rows to an empty list for any exclusion. A manual out-of-scope flag qualifies unless its reason is Opening Entry or Same GSTIN. For that manual exclusion also reset `is_reverse_charge` and `is_export_with_gst` to zero wherever defined. Equal populated company and party GSTINs qualify except for Asset Movement and nonreturn Material Transfer or Material Issue Stock Entries in the shared helper. Sales without export GST payment qualify for SEZ or for Overseas with place of supply 96-Other Countries. Nonsales qualify for Registered Composition or when both reverse charge and party GSTIN are absent. Otherwise continue to [E-ACC-GL-129](/kb/rules/e-acc-gl-2/#e-acc-gl-129). The empty template key prevents public fallback under [E-ACC-GL-116](/kb/rules/e-acc-gl-1/#e-acc-gl-116). A later ordinary tax rule can still replace the name under [E-ACC-GL-119](/kb/rules/e-acc-gl-1/#e-acc-gl-119) without restoring regional rows.

**Conditions**

- The selected India override must pass registration. Apply the listed exclusions after preparing the details and after the shared Payment Entry early exit.
- The India address override runs only for Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice. Require a company GSTIN or an Indian company whose GST category differs from Unregistered.
- Only a manual exclusion clears GST payment flags. The other exclusions clear the template and rows without that reset.

**Evidence** [transaction.py L905–941](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L905-L941) `get_gst_details`; [party.py L352–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L352-L354) `get_regional_address_details`; [hooks.py L378–379](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L378-L379) `<module>`; [hooks.py L404–406](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L404-L406) `<module>`; [transaction.py L812–813](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L812-L813) `update_party_details`; [party.py L345–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L345-L349) `set_address_details`; [party.py L38–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L38-L51) `<module>`; [transaction.py L195–202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L195-L202) `is_indian_registered_company`; [transaction.py L860–874](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L860-L874) `get_gst_details`; [__init__.py L3–3](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L3-L3) `<module>`; [__init__.py L1488–1496](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1488-L1496) `<module>`; [get_item_details.py L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L41-L41) `<module>`; [transaction.py L1183–1184](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1183-L1184) `is_export_without_payment_of_gst`; [transaction.py L2080–2087](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2080-L2087) `untick_gst_payment`; [transaction.py L975–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L975-L1017) `_get_address_fields`; [__init__.py L95–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L95-L98) `<module>`; [__init__.py L580–581](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L580-L581) `is_overseas_doc`; [__init__.py L584–591](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L584-L591) `is_overseas_transaction`; [__init__.py L608–609](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L608-L609) `is_foreign_transaction`; [__init__.py L1537–1543](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1537-L1543) `is_outward_stock_entry`; [__init__.py L1546–1555](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1546-L1555) `is_inward_transaction`; [__init__.py L1558–1564](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1558-L1564) `is_same_gstin_allowed`; [party.py L192–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L192-L205) `_get_party_details`; [party.py L117–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L117-L121) `get_party_details`; [transaction.py L876–906](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L876-L906) `get_gst_details`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-acc-gl-129"></a>

### E-ACC-GL-129 · Indian template selection

`integration` · trigger `called-by:set_address_details → get_regional_address_details via India regional override update_party_details` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice · India-specific · confidence high

The India address override runs only for Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice. Require a company GSTIN or an Indian company whose GST category differs from Unregistered. With no mapped address merge available party GST category and GSTIN as in [E-ACC-GL-127](/kb/rules/e-acc-gl-2/#e-acc-gl-127). Force a fresh place of supply under [E-ACC-GL-347](/kb/rules/e-acc-gl-3/#e-acc-gl-347). For nonsales only, copy the supplier reverse-charge setting if the key is absent and the lookup returns data. After [E-ACC-GL-128](/kb/rules/e-acc-gl-2/#e-acc-gl-128) exclusions, use Sales Taxes and Charges Template for sales, subcontracting or custom-address types, otherwise Purchase Taxes and Charges Template. Take a single company and populated category match without testing disabled status. On a miss require place and the mapped company GSTIN, then select an enabled India-default Tax Category matching interstate and reverse-charge truth values, followed by an enabled company template for that category. SEZ is interstate, otherwise compare the first two place characters with the source state under [E-ACC-GL-348](/kb/rules/e-acc-gl-3/#e-acc-gl-348). Each filtered lookup takes the newest creation under framework defaults, without another tie breaker. For either winner require select permission and a valid template type, then copy the template name and its tax rows in order without framework default and child linkage fields. A miss still returns prepared GST details. Read permission also satisfies select access.

**Conditions**

- India Compliance is the selected India override for the transaction.
- No earlier exclusion applies. The secondary choice needs no category match, place of supply and a company GST identity.
- The India address override runs only for Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice. Require a company GSTIN or an Indian company whose GST category differs from Unregistered.
- The party lookup needs no address and a named party. Only a missing reverse-charge key on nonsales triggers supplier defaulting. A populated category enables the first lookup.

**Refused when**

- Missing select access or an unavailable named template denies tax retrieval.
- A master outside the sales and purchase template types causes a permission refusal.

**Edge cases**

- The first lookup uses the transaction tax category, independently of the GST registration category. A later tax rule may change just the template name. Missing place or mapped company GSTIN stops only the secondary lookup.

**Porting notes**

- The selection check treats a missing record as denial, restores the earlier message log and suppresses the traceback on refusal.

**Evidence** [transaction.py L943–972](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L943-L972) `get_gst_details`; [party.py L352–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L352-L354) `get_regional_address_details`; [hooks.py L378–379](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L378-L379) `<module>`; [hooks.py L404–406](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L404-L406) `<module>`; [transaction.py L812–813](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L812-L813) `update_party_details`; [party.py L345–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L345-L349) `set_address_details`; [transaction.py L844–904](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L844-L904) `get_gst_details`; [party.py L38–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L38-L51) `<module>`; [transaction.py L195–202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L195-L202) `is_indian_registered_company`; [transaction.py L860–874](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L860-L874) `get_gst_details`; [__init__.py L3–3](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L3-L3) `<module>`; [__init__.py L1488–1496](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1488-L1496) `<module>`; [get_item_details.py L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L41-L41) `<module>`; [transaction.py L975–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L975-L1017) `_get_address_fields`; [transaction.py L1020–1033](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1020-L1033) `get_party_gst_details`; [transaction.py L1036–1046](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1036-L1046) `get_tax_template_based_on_category`; [transaction.py L1049–1070](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1049-L1070) `get_tax_template`; [transaction.py L628–643](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L628-L643) `is_inter_state_supply`; [transaction.py L646–676](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L646-L676) `get_source_state_code`; [accounts_controller.py L3933–3936](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3933-L3936) `get_taxes_and_charges`; [accounts_controller.py L3939–3959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3939-L3959) `_get_taxes_and_charges`; [accounts_controller.py L3890–3902](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3890-L3902) `validate_tax_master`; [__init__.py L216–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L216-L227) `_is_permitted`; [__init__.py L230–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L230-L232) `require_permission`; [__init__.py L256–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L256-L258) `_refuse`; [database.py L543–552](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L543-L552) `Database.get_value`; [database.py L590–616](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L590-L616) `Database.get_value`; [database.py L621–630](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L621-L630) `Database.get_values`; [database.py L687–704](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L687-L704) `Database.get_values`; [query.py L278–284](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L278-L284) `Engine.get_query`; [query.py L301–304](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L301-L304) `Engine.get_query`; [query.py L1336–1343](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1336-L1343) `Engine.apply_order_by`; [query.py L1472–1491](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1472-L1491) `Engine._validate_order_by`; [party.py L192–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L192-L205) `_get_party_details`; [permissions.py L215–228](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L215-L228) `has_permission`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-acc-gl-130"></a>

### E-ACC-GL-130 · Contact preference

`defaulting` · trigger `called-by:_get_party_details from get_party_details, selling and buying controllers, Dunning, supplier quotation mapping and Customer Wise Item Price` · applies to all transactions · confidence high

Prefer explicit contact. Otherwise choose one linked contact matching both party type and name and flagged primary or billing. Sort primary descending then billing descending. No candidate yields null. Complete the selected contact immediately. For a nonemployee result, a named contact supplies person, display name, email, mobile, phone, designation and department. With no selection clear all seven. When the result map itself identifies an Employee, override the selection with employee details and clear contact person and phone.

**Conditions**

- No explicit contact is supplied for the default search.
- Employee override depends on the result map, otherwise a populated contact enables the Contact lookup.

**Refused when**

- An unknown employee stops completion with the missing identity.

**Edge cases**

- Equal primary and billing flags have no further sort. The explicit selection skips the link and flag checks. The ordinary initial map contains a party key derived from the type, which alone does not set the Employee discriminator.

**Evidence** [party.py L394–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L394-L396) `set_contact_details`; [party.py L1196–1221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1196-L1221) `get_default_contact`; [party.py L357–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L357-L391) `complete_contact_details`; [party.py L188–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L188-L188) `_get_party_details`; [employee.py L635–669](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L635-L669) `_get_contact_details`; [party.py L158–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L158-L163) `_get_party_details`; [party.py L484–499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L484-L499) `set_account_and_due_date`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-acc-gl-131"></a>

### E-ACC-GL-131 · Contact fields

`defaulting` · trigger `called-by:set_contact_details, TransactionBase.set_contact_details, PaymentEntry.set_missing_values and payment_entry.get_payment_entry` · applies to all transactions · confidence high

When the detail map itself identifies an Employee, copy the employee contact result and clear contact person and phone. Otherwise a named contact supplies its name, full display name, email, mobile, phone, designation and department. With neither condition clear all seven values. Merge into the detail map. Look up the employee by the party in that map. Copy employee name, cell number, designation and department. Take the first populated preferred, company or personal email, finally the user identifier.

**Conditions**

- Employee handling tests the map's `party_type`. Standard lookup requires `contact_person` on a nonemployee result.
- Payment Entry defaulting clears party and references on Internal Transfer. Other payment types require party type and party before contact and account defaulting.

**Steps**

1. Transaction Base acts on a changed contact or no prior snapshot. It supplies just the contact key and writes only fields present on the document and unchanged since the prior save. On insertion preserve truthy values differing from new-document defaults.
2. Payment Entry defaulting requires a party. Clear the employee contact first or fill a missing nonemployee contact from the linked default. Payment construction uses the source contact directly. Both supply the payment itself for completion.

**Refused when**

- An unknown employee stops completion with the missing identity.
- Outside Internal Transfer, a missing party type stops defaulting and requests the type.
- Outside Internal Transfer, a missing party stops defaulting and requests the party.

**Edge cases**

- A missing named Contact returns null. The framework mapping update then leaves the supplied contact and any other contents unchanged. A document update instead expects a mapping and can fail when it tries to enumerate the null result.

**Evidence** [party.py L357–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L357-L391) `complete_contact_details`; [employee.py L635–669](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L635-L669) `_get_contact_details`; [transaction_base.py L302–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L302-L305) `TransactionBase.set_values_not_sent`; [transaction_base.py L307–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L307-L314) `TransactionBase.is_value_sent`; [transaction_base.py L354–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L354-L361) `TransactionBase.set_contact_details`; [payment_entry.py L646–656](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L646-L656) `PaymentEntry.set_missing_values`; [payment_entry.py L3239–3245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3239-L3245) `get_payment_entry`; [document.py L954–973](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L954-L973) `Document.has_value_changed`; [database.py L607–616](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L607-L616) `Database.get_value`; [frappedict.py L41–49](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/types/frappedict.py#L41-L49) `_dict.update`; [document.py L2410–2414](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2410-L2414) `Document.update`; [payment_entry.py L622–638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L622-L638) `PaymentEntry.set_missing_values`

---

<a id="e-acc-gl-132"></a>

### E-ACC-GL-132 · Party master fields

`defaulting` · trigger `called-by:_get_party_details from get_party_details, selling and buying controllers, Dunning, supplier quotation mapping and Customer Wise Item Price` · applies to all transactions · confidence high

Copy withholding category, withholding group and language. For Customer also copy customer name, group and territory, otherwise supplier name and group. Copy a populated default currency and, for customers only, default sales partner and commission rate. Falsy defaults do not overwrite current values. The unprefixed fields are always assigned, so absent fields can clear values. The supplier branch also runs for Lead and Prospect. Zero default commission does not replace a current value.

**Conditions**

- Customer selects the sales fields. Each prefixed default must be truthy.

**Evidence** [party.py L399–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L399-L414) `set_other_values`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-gl-133"></a>

### E-ACC-GL-133 · Enabled master price list

`defaulting` · trigger `called-by:set_price_list and blanket_order_pricing.get_default_price_list via get_party_default_price_list` · applies to all transactions · confidence high

Prefer the party's enabled default list. Only customers may then fall back to an enabled Customer Group default. Missing groups, disabled candidates and noncustomers with no usable default yield no list. A price list passes the enabled check only with a populated name and a truthy cached enabled flag. Blanket Order also tries this helper for a populated customer on Selling or supplier on Purchasing, then uses the corresponding Selling Settings or Buying Settings list on a miss.

**Conditions**

- The group fallback requires a Customer and no enabled party default.
- Ordinary transaction pricing reaches this lookup only outside single-permission and Customer POS pricing. Blanket Order defaulting needs a missing list and a new order or explicit default request.

**Evidence** [party.py L417–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L417-L428) `get_default_price_list`; [price_list.py L144–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L144-L145) `is_price_list_enabled`; [blanket_order_pricing.py L18–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L18-L37) `<module>`; [blanket_order_pricing.py L63–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L63-L70) `set_price_list`; [blanket_order_pricing.py L116–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order_pricing.py#L116-L125) `get_default_price_list`; [party.py L451–467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L451-L467) `set_price_list`

**Tests cited** `PartyTestCase.test_get_default_price_list_should_return_none_for_invalid_group`, `PartyTestCase.test_disabled_party_default_should_fall_back_to_given_price_list`

---

<a id="e-acc-gl-134"></a>

### E-ACC-GL-134 · Applicable price list permissions

`permission` · trigger `called-by:set_price_list` · applies to all transactions · confidence high

Sort Price List user permissions with defaults first. Keep records with no applicability restriction or matching the transaction type. With no transaction type, permissions scoped to another type do not apply. Use the session user. Guest, Administrator and an absent user yield no restrictions. Reuse cached permissions or group that user’s permission rows by allowed type. Keep the filtered names in stable default-first order without deduplication, so repeated names count separately.

**Conditions**

- Only unscoped or matching permissions participate.

**Evidence** [party.py L431–437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L431-L437) `get_permitted_price_lists`; [permissions.py L809–811](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L809-L811) `get_allowed_docs_for_doctype`; [permissions.py L814–825](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L814-L825) `filter_allowed_docs_for_doctype`; [user_permission.py L95–108](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L95-L108) `get_user_permissions`; [user_permission.py L110–126](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L110-L126) `get_user_permissions.add_doc_to_perm`; [user_permission.py L128–151](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/user_permission/user_permission.py#L128-L151) `get_user_permissions`

**Tests cited** `PartyTestCase.test_fallback_should_not_pick_an_unpermitted_price_list`, `PartyTestCase.test_permission_for_another_doctype_should_not_apply`, `PartyTestCase.test_permission_for_another_doctype_should_not_apply_without_a_doctype`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-gl-135"></a>

### E-ACC-GL-135 · Single permitted list

`defaulting` · trigger `called-by:set_price_list` · applies to all transactions · confidence high

If exactly one permission applies, use only that list, even for a point of sale. A usable permitted list must be enabled and marked selling for Customer or buying otherwise. When scanning multiple permitted alternatives the same test returns the first qualifying list, or none. An unusable sole candidate produces null without retrying the party, profile or given list.

**Conditions**

- A single allowed list takes precedence. Usability requires enabled status and the party's side.

**Edge cases**

- A missing permitted master can produce a null lookup. The scan immediately reads its enabled flag, without a missing-document guard.

**Evidence** [party.py L440–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L440-L448) `get_usable_price_list`; [party.py L451–457](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L451-L457) `set_price_list`; [party.py L458–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L458-L481) `set_price_list`; [document.py L4203–4210](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4203-L4210) `get_cached_value`

**Tests cited** `PartyTestCase.test_a_single_permitted_price_list_should_fit_the_transaction`, `PartyTestCase.test_buying_transaction_should_not_take_a_selling_price_list`, `PartyTestCase.test_disabled_permitted_price_lists_should_clear_the_price_list`

---

<a id="e-acc-gl-136"></a>

### E-ACC-GL-136 · Point of sale pricing

`defaulting` · trigger `called-by:_get_party_details from get_party_details, selling and buying controllers, Dunning, supplier quotation mapping and Customer Wise Item Price` · applies to all transactions · confidence high

With a customer and POS profile, unless there is exactly one permitted list, choose an enabled customer default first. Otherwise take the profile's selling list or the supplied list. This branch does not apply the multiple-permission replacement test. A price list passes the enabled check only with a populated name and a truthy cached enabled flag. The final enabled test still clears a disabled winner without another fallback. The customer default is read directly, bypassing Customer Group. A populated disabled profile list therefore masks a usable given list.

**Conditions**

- The permitted count differs from one, pos is supplied and `party_type` is Customer.

**Settings**

- POS Profile `selling_price_list` precedes the caller's list.

**Evidence** [party.py L451–465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L451-L465) `set_price_list`; [price_list.py L144–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L144-L145) `is_price_list_enabled`; [party.py L473–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L473-L481) `set_price_list`

**Tests cited** `PartyTestCase.test_pos_price_list_should_be_kept`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-gl-137"></a>

### E-ACC-GL-137 · Ordinary price list fallback

`defaulting` · trigger `called-by:_get_party_details from get_party_details, selling and buying controllers, Dunning, supplier quotation mapping and Customer Wise Item Price` · applies to all transactions · confidence high

Outside the single-permission and customer POS branches prefer the enabled master default then the given list. Replace a populated choice outside a nonempty permission set with the first usable permitted list. With no candidate do not automatically choose among multiple permissions. A price list passes the enabled check only with a populated name and a truthy cached enabled flag. Permitted alternatives must be enabled and selling for Customer or buying otherwise. No usable alternative clears the choice. A candidate already permitted, or selected without restrictions, faces only the final enabled test. The side test applies to the permitted alternative scan.

**Conditions**

- There is no single applicable permission and no customer POS branch. Replacement requires a candidate, applicable permissions and absence from that set.

**Evidence** [party.py L451–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L451-L458) `set_price_list`; [party.py L466–471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L466-L471) `set_price_list`; [price_list.py L144–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L144-L145) `is_price_list_enabled`; [party.py L440–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L440-L448) `get_usable_price_list`; [party.py L473–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L473-L481) `set_price_list`; [party.py L417–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L417-L428) `get_default_price_list`

**Tests cited** `PartyTestCase.test_disabled_party_default_should_fall_back_to_given_price_list`, `PartyTestCase.test_fallback_should_not_pick_an_unpermitted_price_list`, `PartyTestCase.test_permitted_given_price_list_should_be_kept`, `PartyTestCase.test_permission_for_another_doctype_should_not_apply`, `PartyTestCase.test_buying_transaction_should_not_take_a_selling_price_list`, `PartyTestCase.test_permission_for_another_doctype_should_not_apply_without_a_doctype`

---

<a id="e-acc-gl-138"></a>

### E-ACC-GL-138 · Assign price list and currency

`state` · trigger `called-by:_get_party_details from get_party_details, selling and buying controllers, Dunning, supplier quotation mapping and Customer Wise Item Price` · applies to all transactions · confidence high

Clear a disabled final choice without trying another. For a surviving choice also set `price_list_currency` from the cached list. Always write `selling_price_list` for Customer or `buying_price_list` otherwise, including a null choice. A cleared choice does not clear an existing currency here. A price list passes the enabled check only with a populated name and a truthy cached enabled flag. Choose the output key from the loaded party document type. Do not assign the opposite key. An empty text choice can pass through unchanged.

**Conditions**

- The candidate must exist and be enabled for currency assignment.

**Evidence** [party.py L473–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L473-L481) `set_price_list`; [price_list.py L144–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L144-L145) `is_price_list_enabled`

**Tests cited** `PartyTestCase.test_disabled_given_price_list_should_not_be_set`, `PartyTestCase.test_a_single_permitted_price_list_should_fit_the_transaction`, `PartyTestCase.test_pos_price_list_should_be_kept`, `PartyTestCase.test_disabled_permitted_price_lists_should_clear_the_price_list`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-gl-139"></a>

### E-ACC-GL-139 · Ordinary and advance account response

`permission` · trigger `api:erpnext.accounts.party.get_party_account and called-by:invoice defaults and validation, order mapping, journal and payment helpers, payment requests, bank reconciliation, linked-party advances, registers, reconciliation forms and ISD under E-ACC-GL-427 through E-ACC-GL-436` · applies to Customer, Supplier, Student, Party Type · confidence high

Resolve the ordinary account and check permission if it exists. Normally return that scalar. With `include_advance`, a named Customer, Supplier or Student receives a list starting with the ordinary result, even if empty. Append an advance account only if resolved and authorized. Access means select for users restricted to selection and read otherwise. A missing ordinary account alone does not prevent the advance search. The advance option defaults off. Do not deduplicate equal accounts. This endpoint checks the resolved accounts and performs no separate party access check of its own.

**Conditions**

- The list path requires `include_advance`, a populated party and one of the three supported types.
- A populated ordinary account must pass disclosure before considering the advance. A missing advance yields a one-element list in the list branch.

**Refused when**

- Missing access denies account selection or reading with a generic permission error.

**Evidence** [party.py L502–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L502-L524) `get_party_account`; [party.py L570–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L570-L576) `check_account_permission`

**Tests cited** `PartyTestCase.test_party_account_lookup_refreshes_after_changes`

---

<a id="e-acc-gl-140"></a>

### E-ACC-GL-140 · Account lookup inputs

`validation` · trigger `called-by:find_party_account from get_party_account, get_party_account_currency.generator and portal make_payment_request` · applies to Party Type, Party Account · confidence high

Party type and company must be supplied before account resolution. Missing type takes precedence over missing company.

**Conditions**

- On each uncached internal currency resolution and every direct resolution, test the party type first and the company second. Party name is optional.

**Refused when**

- Missing party type stops lookup and requests a type.
- Missing company stops lookup and asks the user to select a company.

**Evidence** [party.py L527–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L527-L532) `find_party_account`; [party.py L511–513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L511-L513) `get_party_account`; [party.py L613–618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L613-L618) `get_party_account_currency`; [payment_request.py L839–844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L839-L844) `make_payment_request`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-gl-141"></a>

### E-ACC-GL-141 · Regular account hierarchy

`defaulting` · trigger `called-by:find_party_account from get_party_account, get_party_account_currency.generator and portal make_payment_request` · applies to Party Type, Party Account · confidence high

Without a named Customer or Supplier use the company receivable or payable default respectively and skip the party path. Otherwise look first at the party's company mapping. For Customer and Supplier only, a miss tries their corresponding group mapping then the company default. Return the unnamed customer or supplier result directly even when blank. The named path tries only the immediate group and applies [E-ACC-GL-142](/kb/rules/e-acc-gl-2/#e-acc-gl-142) afterward. Other types also enter this path with a missing name.

**Conditions**

- Customer and Supplier receive group and company fallback only after a miss. Other types start with the party mapping.

**Settings**

- Company `default_receivable_account` and `default_payable_account` supply the ordinary defaults.

**Evidence** [party.py L534–552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L534-L552) `find_party_account`; [party.py L511–513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L511-L513) `get_party_account`; [party.py L613–618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L613-L618) `get_party_account_currency`; [payment_request.py L839–844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L839-L844) `make_payment_request`; [party.py L554–567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L554-L567) `find_party_account`

**Tests cited** `PartyTestCase.test_party_account_lookup_refreshes_after_changes`

---

<a id="e-acc-gl-142"></a>

### E-ACC-GL-142 · Historical account override

`defaulting` · trigger `called-by:find_party_account from get_party_account, get_party_account_currency.generator and portal make_payment_request` · applies to Party Type, Party Account · confidence high

In the party lookup branch, if a prior GL currency exists and the candidate is absent or its stored currency differs, replace the candidate with a historical GL account. If still absent, read the Party Type account classification and fetch the company default named from that lowercased type. A compatible candidate remains unchanged. The historical account and currency lookups are independent unordered single-row queries for submitted live GL entries of that company and party pair. The replacement account need not come from the GL row that supplied the comparison currency: any submitted, uncancelled row for that company and party pair is eligible, even one in a different account currency or from a different voucher. If no row matches, the account lookup returns null and the company default below applies. The candidate comparison uses the stored account currency directly. Form the last company field name by joining `default_`, the lowercase account classification and `_account`. Do not repeat the history comparison after this fallback. A blank final account can be returned.

**Conditions**

- The unnamed Customer or Supplier shortcut was not used. Historical substitution requires `existing_gle_currency` and a missing or incompatible account.
- Only an empty account after the history check triggers the classification default.

**Edge cases**

- The final name construction assumes the Party Type classification is text. A missing classification can fail during lowercasing.

**Porting notes**

- The currency and account history lookups are cached separately in the request-local cache, keyed by party type, party and company. A query runs on a cache miss or when the cached value is null, as described in [E-ACC-GL-147](/kb/rules/e-acc-gl-2/#e-acc-gl-147). An empty-string account stays cached, although this function still falls back to the company default. The outer cache of the resolved party account currency does not ask for null values to be regenerated.

**Evidence** [party.py L534–541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L534-L541) `find_party_account`; [party.py L554–567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L554-L567) `find_party_account`; [party.py L621–642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L621-L642) `get_party_gle_currency`; [party.py L645–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L645-L666) `get_party_gle_account`; [party.py L511–513](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L511-L513) `get_party_account`; [party.py L613–618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L613-L618) `get_party_account_currency`; [payment_request.py L839–844](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L839-L844) `make_payment_request`; [party.py L554–565](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L554-L565) `find_party_account`; [party.py L646–662](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L646-L662) `get_party_gle_account.generator`; [caching.py L258–269](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/caching.py#L258-L269) `deprecated_local_cache`; [__init__.py L41–41](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L41-L41) `<module>`

---

<a id="e-acc-gl-143"></a>

### E-ACC-GL-143 · Account disclosure

`permission` · trigger `called-by:get_party_account for both ordinary and advance results` · applies to Party Type, Party Account · confidence high

For each resolved account require select permission for users with only select access and read permission otherwise. Success returns silently. A failure does not reveal the account identity. Choose select only when the role permissions include select without read. Test each account record independently, ordinary before advance, even if both names coincide. The framework grants Administrator access. A failed select check can still pass through read permission. Document access includes controller, role, owner and user restrictions, with a subsequent check for shareable rights.

**Conditions**

- A resolved account needs the applicable permission.

**Refused when**

- Missing access denies account selection or reading with a generic permission error.

**Evidence** [party.py L570–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L570-L576) `check_account_permission`; [party.py L511–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L511-L524) `get_party_account`; [__init__.py L611–620](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L611-L620) `only_has_select_perm`; [permissions.py L105–114](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L105-L114) `has_permission`; [permissions.py L136–146](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L136-L146) `has_permission`; [permissions.py L215–228](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L215-L228) `has_permission`; [permissions.py L231–283](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L231-L283) `get_doc_permissions`; [permissions.py L180–214](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L180-L214) `has_permission`

**Tests cited** `PartyTestCase.test_party_account_lookup_refreshes_after_changes`

---

<a id="e-acc-gl-144"></a>

### E-ACC-GL-144 · Advance account hierarchy

`defaulting` · trigger `called-by:get_party_account with advance inclusion for E-ACC-GL-431 through E-ACC-GL-433 and direct API requests` · applies to Party Type, Party Account · confidence high

Try `advance_account` on the party mapping first, then the Customer Group for Customer or Supplier Group for every other type. Finally use the company advance received default for Customer or advance paid default otherwise. This branch does not apply a historical currency override. The public lookup enters this path only for a named Customer, Supplier or Student when advance inclusion is requested. Student takes the supplier-side fallbacks. A miss at every level returns a blank advance. No default is inferred from the ordinary account.

**Conditions**

- Advance inclusion is enabled for a named Customer, Supplier or Student. A missing advance value triggers group lookup even when an ordinary mapping exists. Company lookup requires both earlier advance values to be empty.
- Public disclosure also requires permission on any returned account.

**Settings**

- Company `default_advance_received_account` and `default_advance_paid_account` are last choices.

**Evidence** [party.py L579–593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L579-L593) `get_party_advance_account`; [party.py L515–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L515-L524) `get_party_account`

**Tests cited** `TestPaymentEntry.test_ledger_entries_for_advance_as_liability`

---

<a id="e-acc-gl-145"></a>

### E-ACC-GL-145 · Mapping cache

`defaulting` · trigger `called-by:find_party_account and get_party_advance_account for party and group lookups` · applies to Party Type, Party Account · confidence high

Fetch at most one Party Account for parent type, name and company, loading ordinary and advance fields together. Return the requested field, defaulting to account, or null without a row. Reload if either parent or child cache lacks the same result object. The framework orders the filtered lookup by creation descending. Do not filter by parent field or try another row for a blank requested value. Cache the empty result too. The requested column is outside the key.

**Conditions**

- Reuse requires an existing parent cache key pointing to the same object as the child cache.

**Porting notes**

- Caches must invalidate on parent save, direct child update and rollback.

**Evidence** [party.py L596–610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L596-L610) `get_party_account_from_settings`; [database.py L621–630](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L621-L630) `Database.get_values`; [database.py L687–704](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L687-L704) `Database.get_values`; [query.py L278–284](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L278-L284) `Engine.get_query`; [query.py L301–304](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L301-L304) `Engine.get_query`; [query.py L1336–1343](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1336-L1343) `Engine.apply_order_by`; [query.py L1472–1491](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1472-L1491) `Engine._validate_order_by`; [party.py L541–546](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L541-L546) `find_party_account`; [party.py L579–585](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L579-L585) `get_party_advance_account`

**Tests cited** `PartyTestCase.test_party_account_lookup_refreshes_after_changes`

---

<a id="e-acc-gl-146"></a>

### E-ACC-GL-146 · Resolved account currency

`defaulting` · trigger `called-by:validate_party_gle_currency, get_dashboard_info, AccountsController.validate_currency, set_payment_schedule and get_payment_schedule_grand_totals, PurchaseOrder.validate_supplier, both supplier quotation builders and Process Statement of Accounts.get_statement_dict` · applies to Party Type, Party Account · confidence high

Cache the stored currency of the internally resolved account by party type, party and company. Resolve through `find_party_account` without the public account disclosure step. Cache a null result as well. Read the stored field directly without substituting company currency. The statement presentation caller makes its own company fallback.

**Conditions**

- Currency validation needs a transaction currency and identified party. Payment schedule helpers resolve only a missing currency with type and party. Schedule setup exits first for POS sales invoices and opening documents.
- Party history validation resolves a missing input. The dashboard checks each company and Purchase Order checks the supplier. Supplier quotation builders fall back here without a returned or supplied currency. Statements prefer their explicit currency.

**Porting notes**

- The local result cache is separate from the dual mapping cache. A fresh mapping lookup does not itself evict a previously resolved currency.

**Evidence** [party.py L613–618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L613-L618) `get_party_account_currency`; [party.py L614–616](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L614-L616) `get_party_account_currency.generator`; [__init__.py L41–41](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L41-L41) `<module>`; [caching.py L258–269](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/caching.py#L258-L269) `deprecated_local_cache`; [party.py L669–674](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L669-L674) `validate_party_gle_currency`; [party.py L1062–1070](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1062-L1070) `get_dashboard_info`; [accounts_controller.py L2995–3000](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2995-L3000) `AccountsController.validate_currency`; [accounts_controller.py L3094–3105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3094-L3105) `AccountsController.set_payment_schedule`; [accounts_controller.py L3380–3387](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3380-L3387) `AccountsController.get_payment_schedule_grand_totals`; [purchase_order.py L342–342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L342-L342) `PurchaseOrder.validate_supplier`; [request_for_quotation.py L510–516](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L510-L516) `make_supplier_quotation_from_rfq.postprocess`; [request_for_quotation.py L562–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L562-L569) `create_supplier_quotation`; [process_statement_of_accounts.py L208–217](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_statement_of_accounts/process_statement_of_accounts.py#L208-L217) `get_statement_dict`; [document.py L4203–4210](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4203-L4210) `get_cached_value`

---

<a id="e-acc-gl-147"></a>

### E-ACC-GL-147 · Historical posting identity

`defaulting` · trigger `called-by:find_party_account, validate_party_gle_currency, validate_party_currency_before_merging and AccountsController.validate_party_account_currency` · applies to Party Type, Party Account · confidence high

For each of currency and account independently take one submitted, uncancelled GL row matching company and both party fields. Return null on a miss. Cache locally by party type, name and company, regenerating null results. Do not filter on posting date, voucher type or account class. Cache non-null values independently, including blank strings. A null first-row value causes regeneration next time without a search for another row in this call.

**Conditions**

- A match requires docstatus equal to 1 and `is_cancelled` equal to 0.
- Resolution reads history after the named path or other-type mapping, and queries the account only under [E-ACC-GL-142](/kb/rules/e-acc-gl-2/#e-acc-gl-142). Currency validation also reads history directly. Merging checks both names for each company. Invoice validation checks only nonopening Sales Invoice and Purchase Invoice.

**Porting notes**

- Neither query orders rows. With mixed history there is no guarantee that the results originate on the same row.

**Evidence** [party.py L621–642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L621-L642) `get_party_gle_currency`; [party.py L622–638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L622-L638) `get_party_gle_currency.generator`; [party.py L645–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L645-L666) `get_party_gle_account`; [party.py L646–662](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L646-L662) `get_party_gle_account.generator`; [party.py L554–559](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L554-L559) `find_party_account`; [party.py L669–675](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L669-L675) `validate_party_gle_currency`; [party.py L1252–1256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1252-L1256) `validate_party_currency_before_merging`; [accounts_controller.py L3017–3027](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3017-L3027) `AccountsController.validate_party_account_currency`; [__init__.py L41–41](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L41-L41) `<module>`; [caching.py L258–269](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/caching.py#L258-L269) `deprecated_local_cache`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-gl-148"></a>

### E-ACC-GL-148 · Stable settlement currency

`validation` · trigger `validate:Customer, Supplier and GL Entry via validate_party_accounts or GLEntry.validate_currency` · applies to Customer, Supplier, GL Entry, Party Account · confidence high

Compare the proposed account currency with one unordered submitted, uncancelled GL currency for the same party type, party and company. Replace a falsy proposal locally with the currency of the resolved party account under [E-ACC-GL-146](/kb/rules/e-acc-gl-2/#e-acc-gl-146). A truthy historical currency requires exact agreement even if the replacement is empty. Without such history this comparison passes and writes nothing.

**Conditions**

- Customer and Supplier validation checks each ordinary mapping after all row checks.
- GL validation excludes reposts, Period Closing Voucher and cancelled rows. It requires both party fields and first defaults a missing entry currency from account then company and checks agreement with the account.

**Refused when**

- A GL currency differing from the account currency stops the entry and identifies the voucher, account and required currency.
- A party history mismatch raises `InvalidAccountCurrency` and identifies the party, company and historical currency needed for the receivable or payable account.

**Evidence** [party.py L669–687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L669-L687) `validate_party_gle_currency`; [party.py L621–642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L621-L642) `get_party_gle_currency`; [party.py L690–702](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L690-L702) `validate_party_accounts`; [gl_entry.py L78–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L78-L88) `GLEntry.validate`; [gl_entry.py L275–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L275-L284) `GLEntry.validate_currency`; [gl_entry.py L293–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L293-L294) `GLEntry.validate_currency`; [customer.py L203–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L203-L203) `Customer.validate`; [supplier.py L163–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L163-L163) `Supplier.validate`; [party.py L613–618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L613-L618) `get_party_account_currency`; [gl_entry.py L285–291](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L285-L291) `GLEntry.validate_currency`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-gl-149"></a>

### E-ACC-GL-149 · Billing currency options

`validation` · trigger `validate:Customer and Supplier via validate_party_accounts` · applies to Customer, Supplier, Party Account · confidence high

Validate all mapping rows before starting a second pass. For each row read the ordinary account currency and the default company’s currency. Use the row company for the latter only when the global company default is falsy. Apply [E-ACC-GL-148](/kb/rules/e-acc-gl-2/#e-acc-gl-148) to the actual document type, name and row company first. The billing currency may equal either original currency, and the billing check is skipped if any of the three is empty.

**Conditions**

- The master has account rows. Billing rejection requires a populated `default_currency` differing from both populated comparison currencies.

**Settings**

- The global Company default supplies the comparison company. The default lookup takes the first value for multiple populated defaults.

**Refused when**

- A different billing currency blocks validation and identifies the two permitted currency sources.

**Edge cases**

- Neither the advance currency nor a replacement currency resolved inside the historical check enters the billing comparison.
- A Customer Group passed here would use Customer for row checks only. The two group controllers directly validate rows and skip this second pass.

**Evidence** [party.py L690–713](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L690-L713) `validate_party_accounts`; [customer.py L203–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L203-L203) `Customer.validate`; [supplier.py L163–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L163-L163) `Supplier.validate`; [customer_group.py L51–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.py#L51-L51) `CustomerGroup.validate`; [supplier_group.py L36–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.py#L36-L39) `SupplierGroup.validate`; [database.py L1166–1169](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L1166-L1169) `Database.get_default`

---

<a id="e-acc-gl-150"></a>

### E-ACC-GL-150 · One mapping per company

`validation` · trigger `validate:Customer and Supplier through validate_party_accounts, Customer Group and Supplier Group directly through validate_party_account_rows` · applies to Customer, Supplier, Customer Group, Supplier Group, Party Account · confidence high

Track company identities across the party's account rows. A company may occur only once even if the ordinary and advance accounts differ. Customer Group checks its rows as Customer and Supplier Group as Supplier.

**Conditions**

- A row repeats a company already seen.

**Refused when**

- A repeated company raises `DuplicatePartyAccountError` and identifies the master that must keep a single mapping per company.

**Edge cases**

- Even two empty company values compare equal. The duplicate check precedes account checks for that row.

**Evidence** [party.py L716–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L716-L726) `validate_party_account_rows`; [customer_group.py L51–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.py#L51-L51) `CustomerGroup.validate`; [supplier_group.py L36–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.py#L36-L39) `SupplierGroup.validate`; [party.py L690–691](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L690-L691) `validate_party_accounts`; [customer.py L203–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L203-L203) `Customer.validate`; [supplier.py L163–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L163-L163) `Supplier.validate`

---

<a id="e-acc-gl-151"></a>

### E-ACC-GL-151 · Party account ownership and leaf

`validation` · trigger `validate:Customer and Supplier through validate_party_accounts, Customer Group and Supplier Group directly through validate_party_account_rows` · applies to Customer, Supplier, Customer Group, Supplier Group, Party Account · confidence high

Check each supplied ordinary account then each supplied advance account within the row. Each must belong to the row company and be a leaf. Skip empty fields. Customer Group checks its rows as Customer and Supplier Group as Supplier.

**Conditions**

- After the company passes the duplicate check, test each populated account for ownership before testing group status.

**Refused when**

- An ownership mismatch blocks saving with row, account role and company.
- A group selection blocks saving and requests a single account for that role and row.

**Evidence** [party.py L728–734](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L728-L734) `validate_party_account_rows`; [accounts_controller.py L4000–4016](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4000-L4016) `validate_account_head`; [customer_group.py L51–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.py#L51-L51) `CustomerGroup.validate`; [supplier_group.py L36–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.py#L36-L39) `SupplierGroup.validate`; [party.py L690–691](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L690-L691) `validate_party_accounts`; [customer.py L203–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L203-L203) `Customer.validate`; [supplier.py L163–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L163-L163) `Supplier.validate`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-gl-152"></a>

### E-ACC-GL-152 · Enabled party accounts

`validation` · trigger `validate:Customer and Supplier through validate_party_accounts, Customer Group and Supplier Group directly through validate_party_account_rows` · applies to Customer, Supplier, Customer Group, Supplier Group, Party Account · confidence high

Check disabled status after validating the account head for each populated ordinary and advance account. Once both pass, check classification for the row. Customer Group checks its rows as Customer and Supplier Group as Supplier.

**Conditions**

- The ordinary or advance account is present and has passed company and leaf checks. A truthy disabled flag fails immediately.

**Refused when**

- A disabled account blocks saving with its row and identity.

**Evidence** [party.py L728–741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L728-L741) `validate_party_account_rows`; [customer_group.py L51–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.py#L51-L51) `CustomerGroup.validate`; [supplier_group.py L36–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.py#L36-L39) `SupplierGroup.validate`; [party.py L690–691](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L690-L691) `validate_party_accounts`; [customer.py L203–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L203-L203) `Customer.validate`; [supplier.py L163–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L163-L163) `Supplier.validate`

---

<a id="e-acc-gl-153"></a>

### E-ACC-GL-153 · Party account classification

`validation` · trigger `validate:Customer and Supplier through validate_party_accounts, Customer Group and Supplier Group directly through validate_party_account_rows` · applies to Customer, Supplier, Customer Group, Supplier Group, Party Account · confidence high

Both ordinary and advance accounts must match the account type configured on Party Type. Missing account fields are skipped. Cache the expected type locally per party type, with an empty string for an unset classification. Customer Group checks its rows as Customer and Supplier Group as Supplier.

**Conditions**

- A populated account has a different `account_type` from the expected classification.

**Refused when**

- A mismatch stops validation with the row, account and required classification.

**Edge cases**

- A null classification on the Account differs from an empty string on the registry side. The ordinary account is checked before the advance account.

**Evidence** [party.py L744–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L744-L753) `validate_party_account_type`; [__init__.py L109–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L109-L118) `get_party_account_type`; [customer_group.py L51–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.py#L51-L51) `CustomerGroup.validate`; [supplier_group.py L36–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.py#L36-L39) `SupplierGroup.validate`; [party.py L690–691](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L690-L691) `validate_party_accounts`; [customer.py L203–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L203-L203) `Customer.validate`; [supplier.py L163–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L163-L163) `Supplier.validate`; [party.py L741–741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L741-L741) `validate_party_account_rows`

**Tests cited** `TestSupplier.test_party_account_must_be_payable`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-gl-154"></a>

### E-ACC-GL-154 · Add a party mapping

`state` · trigger `called-by:Purchase Receipt exchange-rate test setup or direct add_party_account call` · applies to Party Type, Party Account · confidence high

Load the master and compare account names across all existing rows without comparing companies. Only if no name matches append the supplied company and account and save. An existing name causes no write.

**Conditions**

- No row has the supplied account.

**Edge cases**

- Only the ordinary account participates. The search continues after a match. The helper performs a normal save without a permission override or a return value, so the master’s duplicate company check can still stop a new mapping.

**Evidence** [party.py L1224–1236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1224-L1236) `add_party_account`; [test_purchase_receipt.py L3393–3407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/purchase_receipt/test_purchase_receipt.py#L3393-L3407) `TestPurchaseReceipt.test_purchase_receipt_with_exchange_rate_difference`

**Tests cited** `TestPurchaseReceipt.test_purchase_receipt_with_exchange_rate_difference`

---

<a id="e-acc-gl-155"></a>

### E-ACC-GL-155 · Merge currency compatibility

`validation` · trigger `before_rename:Customer and Supplier with merge enabled` · applies to Customer, Supplier · confidence high

Compare the two parties' historical currencies separately for every company. Missing history on either side or equal currencies pass. A difference in any one company prevents the merge. Each side uses a single unordered submitted live GL row for the company and party pair.

**Conditions**

- Only merges invoke the comparison. Each company is checked until the first pair of truthy unequal historical currencies.

**Refused when**

- Merging is refused with both party names and the company whose posting currencies conflict.

**Edge cases**

- Company enumeration bypasses list permissions. The local cache rechecks null results. Ordinary renames skip this currency gate.

**Evidence** [party.py L1252–1267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1252-L1267) `validate_party_currency_before_merging`; [party.py L621–642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L621-L642) `get_party_gle_currency`; [customer.py L554–557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L554-L557) `Customer.before_rename`; [supplier.py L284–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L284-L286) `Supplier.before_rename`; [__init__.py L1426–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1426-L1429) `get_all`; [caching.py L258–269](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/caching.py#L258-L269) `deprecated_local_cache`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-gl-156"></a>

### E-ACC-GL-156 · Invoice due date and supplier retry

`defaulting` · trigger `api:erpnext.accounts.party.get_due_date` · applies to all transactions · confidence high

The due date lookup returns null without a party or without either a bill date or a posting date. Otherwise it starts with the bill date if supplied and the posting date if not. An explicit template takes precedence over the party lookup in [E-ACC-GL-157](/kb/rules/e-acc-gl-2/#e-acc-gl-157). If that lookup yields nothing for a Supplier, read the supplier group again and request its payment terms even if the group value is empty. With a template, return the date calculated under [E-ACC-GL-158](/kb/rules/e-acc-gl-2/#e-acc-gl-158) as year-month-day text with a four-digit year and zero-padded month and day. Without one, return the original base value unchanged.

**Conditions**

- A party and at least one date are required. Only a missing explicit template triggers the ordinary lookup. Only Supplier retries after an unsuccessful lookup.

**Edge cases**

- Other party types can use an explicit template or the original base date.

**Evidence** [party.py L756–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L756-L775) `get_due_date`; [party.py L926–950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L926-L950) `get_payment_terms_template`

**Tests cited** `PartyTestCase.test_zero_credit_days_template_should_limit_the_due_date`

**Audit** round 2 (before the re-read): faithful

---

<a id="e-acc-gl-157"></a>

### E-ACC-GL-157 · Payment terms lookup order

`defaulting` · trigger `api:erpnext.accounts.party.get_payment_terms_template` · applies to Customer, Supplier · confidence high

The payment terms lookup returns no template for any party type other than Customer or Supplier, even if a company is supplied. For a Customer, use the master’s `payment_terms`, then the terms of its named Customer Group (`customer_group`). For a Supplier, use the same field on the master, then on its named Supplier Group (`supplier_group`). Only if both choices are empty does the lookup use the supplied company’s terms. It returns no template if none is populated.

**Conditions**

- The party type must be Customer or Supplier. Group lookup needs an empty master choice and a populated group link. Company fallback needs a company and no earlier result.

**Settings**

- Company `payment_terms` is the last fallback.

**Porting notes**

- The lookup uses cached master, group and company values.

**Evidence** [party.py L926–950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L926-L950) `get_payment_terms_template`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-gl-158"></a>

### E-ACC-GL-158 · Sequential maturity dates

`calculation` · trigger `api:erpnext.accounts.party.get_due_date via E-ACC-GL-441 and E-ACC-GL-442, called-by:validate_due_date_with_template` · applies to Customer, Supplier · confidence high

Start at bill date or posting date and process terms in stored order. For invoice-day terms add credit days to the running date. For end-of-month day terms add credit days to that date's month end. For other bases add credit months to the running date and take the resulting month end. Never move the running date backward.

**Conditions**

- The date service resolves a template or the validator receives one. Each row selects its offset by `due_date_based_on`.

**Steps**

1. Initialize the running date from bill date or posting date.
2. Apply each term to the running date and retain the later value.
3. Return the final date after every term.

**Edge cases**

- An empty template table keeps the starting calendar date. A missing base passed directly to the calculator uses today.
- Negative offsets are passed through and may still advance a month-end calculation. Earlier candidates never reduce the running date. Zero invoice days leave it unchanged. No invoice portion is used.

**Formula**

Next due date = max(current due date, candidate calculated from current due date).

**Evidence** [party.py L778–796](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L778-L796) `get_due_date_from_template`; [party.py L765–774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L765-L774) `get_due_date`; [party.py L813–819](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L813-L819) `validate_due_date_with_template`; [data.py L119–135](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L135) `getdate`; [data.py L312–322](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L312-L322) `add_to_date`; [data.py L325–328](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L325-L328) `add_days`; [data.py L330–332](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L330-L332) `add_months`; [data.py L576–581](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L576-L581) `get_last_day`

**Tests cited** `PartyTestCase.test_zero_credit_days_template_should_limit_the_due_date`

---

<a id="e-acc-gl-159"></a>

### E-ACC-GL-159 · Minimum due date

`validation` · trigger `validate:Sales Invoice and Purchase Invoice via validate_invoice_documents_schedule, repeated when pricing changes the grand total` · applies to Sales Invoice, Purchase Invoice · confidence high

Compare calendar due date against the supplied posting date even when bill date differs. Equality passes and continues to template validation. Label the lower bound as supplier invoice date for Purchase Invoice, posting date for Sales Invoice and generic date otherwise. Invoice schedule validation skips returns, POS and the default-terms bypass. It passes sales posting date or purchase bill date falling back to posting date. Import replaces an earlier due date with that boundary and skips this helper in that case. Missing date inputs to the calendar converter use today.

**Conditions**

- The due date precedes the `posting_date` argument.
- The invoice schedule path requires a nonreturn, non-POS Sales Invoice or Purchase Invoice without the default-terms bypass and no early-date import correction.

**Refused when**

- An earlier maturity is refused with the applicable date label.

**Edge cases**

- Returns stop after clearing the schedule and terms. Paid purchases and opening invoices also clear them but still reach the lower bound unless another exclusion applies. A later imported date still faces the template test.

**Evidence** [party.py L799–810](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L799-L810) `validate_due_date`; [accounts_controller.py L808–827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L808-L827) `AccountsController.validate_invoice_documents_schedule`; [accounts_controller.py L834–838](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L834-L838) `AccountsController.validate_all_documents_schedule`; [accounts_controller.py L1250–1273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1250-L1273) `AccountsController.validate_due_date`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`; [accounts_controller.py L366–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L366-L366) `AccountsController.validate`; [utils.py L719–721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L719-L721) `apply_pricing_rule_on_transaction`

**Tests cited** `PartyTestCase.test_zero_credit_days_template_should_limit_the_due_date`

---

<a id="e-acc-gl-160"></a>

### E-ACC-GL-160 · Credit extension authority

`permission` · trigger `validate:Sales Invoice and Purchase Invoice via validate_invoice_documents_schedule, repeated when pricing changes the grand total` · applies to Sales Invoice, Purchase Invoice · confidence high

Without a template or calculated limit return immediately. A date beyond the calculated due date is permitted with a warning only for the configured credit controller. The warning reports excess days and describes supplier credit for Purchase Invoice or customer credit otherwise. Equality passes silently. Invoice schedule validation skips returns, POS and the default-terms bypass. It passes sales posting date or purchase bill date falling back to posting date. Import replaces an earlier due date with that boundary and skips this helper in that case. Missing date inputs to the calendar converter use today. Paid purchases, POS sales, opening invoices and returns first clear the terms template and schedule. The ordinary limit uses the running calculation in [E-ACC-GL-158](/kb/rules/e-acc-gl-2/#e-acc-gl-158).

**Conditions**

- A template and calculated date exist and due date is strictly later. Warning requires membership in the configured role.
- The invoice schedule path requires a nonreturn, non-POS Sales Invoice or Purchase Invoice without the default-terms bypass and no early-date import correction.

**Settings**

- Accounts Settings `credit_controller` is a role link without a declared default. An unset role grants no extension.

**Refused when**

- A user lacking the controller role cannot exceed the limit and is shown the last permitted date.

**Edge cases**

- The comparison uses calendar days and never changes the due date. A zero-day template can still impose the base date as the maximum.

**Evidence** [party.py L813–832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L813-L832) `validate_due_date_with_template`; [accounts_controller.py L808–827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L808-L827) `AccountsController.validate_invoice_documents_schedule`; [accounts_controller.py L834–838](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L834-L838) `AccountsController.validate_all_documents_schedule`; [accounts_controller.py L1250–1273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1250-L1273) `AccountsController.validate_due_date`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`; [party.py L778–796](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L778-L796) `get_due_date_from_template`; [accounts_controller.py L366–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L366-L366) `AccountsController.validate`; [utils.py L719–721](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L719-L721) `apply_pricing_rule_on_transaction`; [accounts_settings.json L132–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L132-L138) `<module>`; [data.py L340–342](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L340-L342) `date_diff`; [data.py L345–347](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L345-L347) `days_diff`

**Tests cited** `PartyTestCase.test_zero_credit_days_template_should_limit_the_due_date`

---

<a id="e-acc-gl-161"></a>

### E-ACC-GL-161 · Address tax category precedence

`defaulting` · trigger `api:erpnext.accounts.party.get_address_tax_category` · applies to all transactions · confidence high

Start with the supplied tax category. If it is empty and a party is named, apply the party and point of sale profile fallback in [E-ACC-GL-162](/kb/rules/e-acc-gl-2/#e-acc-gl-162) before checking the address. The Shipping Address setting selects shipping exclusively, while all other values select billing, the configured default. A populated category on the selected address replaces the current value. Return the result as text, with null converted to empty text.

**Conditions**

- Party lookup requires a named party and an empty input category. The selected address identifier and its category must both be populated to override the current category.
- During party fallback, Customer and Supplier require select access. A supplied profile can supply the category only if the party lookup yields none.

**Settings**

- Accounts Settings `determine_address_tax_category_from` selects the address.

**Refused when**

- If a Customer or Supplier lookup is needed and select permission is missing, access is denied before any address override.

**Edge cases**

- A missing selected address or category retains the fallback without trying the other address. Without a party, a profile alone does not trigger the fallback.

**Evidence** [party.py L835–857](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L835-L857) `get_address_tax_category`; [accounts_settings.json L124–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L124-L131) `<module>`; [party.py L860–869](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L860-L869) `get_party_tax_category`; [data.py L1213–1215](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1213-L1215) `cstr`; [data.py L2956–2965](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2956-L2965) `as_unicode`

**Tests cited** `PartyTestCase.test_address_without_tax_category_should_fall_back_to_the_party`

---

<a id="e-acc-gl-162"></a>

### E-ACC-GL-162 · Party category fallback

`permission` · trigger `api:erpnext.accounts.party.get_address_tax_category via get_party_tax_category, client:address changes` · applies to all transactions · confidence high

Only a named party with no supplied category triggers the party lookup. Require select permission on a Customer or Supplier before reading its category, even when an address might override it. Other types skip the master read. If that leaves no category, read the supplied POS Profile category if present. The endpoint applies [E-ACC-GL-161](/kb/rules/e-acc-gl-2/#e-acc-gl-161) and returns text, converting null to an empty string.

**Conditions**

- Party lookup requires a truthy party and falsy input category. Profile fallback inside this lookup also requires a profile and an empty master result.

**Settings**

- Accounts Settings `determine_address_tax_category_from` defaults to billing. Only the shipping choice reads shipping. A populated category on the chosen address replaces the fallback.

**Refused when**

- Missing select permission denies access to the party category.

**Edge cases**

- Server party details pass the master category and both addresses without a party name. They apply their own profile fallback later, after template selection.

**Evidence** [party.py L860–869](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L860-L869) `get_party_tax_category`; [party.py L835–857](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L835-L857) `get_address_tax_category`; [accounts_settings.json L124–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L124-L131) `<module>`; [party.py L336–343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L336-L343) `set_address_details`; [party.py L224–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L224-L225) `_get_party_details`; [data.py L1213–1215](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1213-L1215) `cstr`; [data.py L2956–2965](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2956-L2965) `as_unicode`; [party.js L242–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/party.js#L242-L253) `<module>`

**Tests cited** `PartyTestCase.test_address_without_tax_category_should_fall_back_to_the_party`

---

<a id="e-acc-gl-163"></a>

### E-ACC-GL-163 · Tax rule arguments

`defaulting` · trigger `api:erpnext.accounts.party.set_taxes, called-by:_get_party_details and get_lead_details, client:category and address changes via E-ACC-GL-445` · applies to all transactions · confidence high

Build tax rule inputs with company and a party key formed by lowercasing the type and replacing spaces and hyphens with underscores. Include truthy category and groups, fetching a missing Supplier group from the named supplier. Merge each available address’s city, county, state, postal code and country using [E-ACC-GL-164](/kb/rules/e-acc-gl-2/#e-acc-gl-164). Select sales rules for Customer, Lead, Prospect and CRM Deal, replacing the latter three party keys with a null customer. Select purchase rules otherwise. Add a truthy shopping cart argument as an integer and return the template ranked for the supplied date under [E-ACC-GL-165](/kb/rules/e-acc-gl-2/#e-acc-gl-165).

**Conditions**

- Supplier lookup requires a named supplier without a group. Optional filters require populated inputs.
- Default address lookups require two empty inputs. Each supplied truthy address must be a string.

**Refused when**

- A truthy address that is not a string causes a permission failure for invalid address input.
- The Lead details caller denies access when the user cannot read the Lead. The tax endpoint itself does not perform this check.

**Edge cases**

- Numeric zero omits the cart filter. Text zero includes it. Conversion tries integer then truncated floating point, defaulting to zero on failure.
- Party details pass their computed groups, category and addresses. The Lead endpoint requires an existing input and read permission, sends a null party and both addresses without a category, and like party details applies only a truthy result.

**Evidence** [party.py L872–901](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L872-L901) `set_taxes`; [party.py L911–923](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L911-L923) `set_taxes`; [party.py L902–909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L902-L909) `set_taxes`; [tax_rule.py L165–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L165-L166) `get_tax_rule_party_details`; [tax_rule.py L169–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L169-L182) `get_party_address_names`; [tax_rule.py L185–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L185-L193) `get_address_details`; [tax_rule.py L196–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L196-L204) `get_address_fields`; [tax_rule.py L232–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L232-L256) `get_tax_template`; [address.py L143–160](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L143-L160) `get_default_address`; [party.py L192–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L192-L205) `_get_party_details`; [lead.py L483–494](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L483-L494) `get_lead_details`; [lead.py L507–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L507-L520) `get_lead_details`; [__init__.py L863–865](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L863-L865) `scrub`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

**Tests cited** `TestTaxRule.test_set_taxes_does_not_check_party_details_permission`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-acc-gl-164"></a>

### E-ACC-GL-164 · Tax geography

`defaulting` · trigger `api:erpnext.accounts.party.set_taxes, called-by:_get_party_details and get_lead_details, client:category and address changes via E-ACC-GL-445` · applies to all transactions · confidence high

If either address is supplied, use that explicit pair without filling the missing member. Otherwise retrieve default party billing and shipping addresses. For each present address add city, county, state, postal code and country with the appropriate billing or shipping prefix. The two default searches each take one enabled linked address by party type and name, ordered descending by primary and shipping flag respectively. An unflagged address can win either search.

**Conditions**

- Default lookup requires both inputs empty. Each supplied nonempty address must be a string.

**Refused when**

- A nonstring address is rejected as an invalid address with a permission failure.

**Edge cases**

- Default address selection bypasses list permissions, has no secondary tie breaker and can use the same address twice. This path loads each named Address without an explicit read check. It writes even empty geography values, using `pincode` for the postal key ending in `zipcode`.

**Evidence** [party.py L902–909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L902-L909) `set_taxes`; [tax_rule.py L165–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L165-L166) `get_tax_rule_party_details`; [tax_rule.py L169–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L169-L182) `get_party_address_names`; [tax_rule.py L185–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L185-L193) `get_address_details`; [tax_rule.py L196–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L196-L204) `get_address_fields`; [address.py L143–160](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L143-L160) `get_default_address`; [__init__.py L1426–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1426-L1429) `get_all`

**Tests cited** `TestTaxRule.test_set_taxes_does_not_check_party_details_permission`

---

<a id="e-acc-gl-165"></a>

### E-ACC-GL-165 · Rank matching tax rules

`defaulting` · trigger `api:erpnext.accounts.party.set_taxes, called-by:_get_party_details and get_lead_details, client:category and address changes via E-ACC-GL-445` · applies to all transactions · confidence high

With posting date accept inclusive open-ended ranges, otherwise require both endpoints null. Shopping cart and tax category require exact matches, normalizing empty category. Group fields accept blank or values from the group's parent lookup, other supplied keys accept blank or the requested value. Rank by descending count of truthy matching fields then descending priority. Use the winning sales template or else purchase template. Return null if no rule or the selected template is disabled, without retrying lower ranks. Include the supplied group itself and every enclosing group using inclusive tree bounds in ascending left-bound order. Ignore keys absent from the arguments except that tax category defaults to empty. The disabled lookup uses the winning rule’s tax type.

**Conditions**

- A posting date requires the rule to cover it, allowing null endpoints. Without a date both endpoints must be null.
- All supplied keys must match. The selected template must not have `disabled` equal to one.

**Edge cases**

- Null rule fields behave as blanks for ordinary, category and group matching. A falsy ordinary argument permits only blanks. Absent keys impose no filter except for category.
- The endpoint omits empty groups. A directly passed empty group instead uses the first valid tree node without a strict ancestor, with no specified order.
- Specificity counts truthy rule values for argument keys, including matching ancestors. Equal counts and priorities retain the unspecified database order.

**Porting notes**

- There is no final tie breaker.

**Evidence** [party.py L920–923](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L920-L923) `set_taxes`; [tax_rule.py L207–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L207-L275) `get_tax_template`; [customer_group.py L101–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.py#L101-L108) `get_parent_customer_groups`; [supplier_group.py L78–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.py#L78-L85) `get_parent_supplier_groups`; [party.py L887–901](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L887-L901) `set_taxes`; [party.py L911–919](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L911-L919) `set_taxes`; [nestedset.py L427–438](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/nestedset.py#L427-L438) `get_root_of`

**Tests cited** `TestTaxRule.test_for_parent_customer_group`, `TestTaxRule.test_use_for_shopping_cart_filter`, `TestTaxRule.test_select_tax_rule_based_on_state_match`, `TestTaxRule.test_select_tax_rule_based_on_better_priority`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-gl-166"></a>

### E-ACC-GL-166 · Disabled party

`validation` · trigger `validate:GLEntry.validate_party, AccountsController.validate_party, Opportunity.validate_party and RequestForQuotation.validate_supplier_list` · applies to GL Entry, Opportunity, Request for Quotation, all transactions · confidence high

Unless `ignore_party_validation` is set, check a named Customer or Supplier for disablement before any frozen-party exception. Other types and incomplete party pairs bypass this check. GL validation skips this check for reposts and Period Closing Voucher.

**Conditions**

- The request must allow party validation and both party fields must be populated. GL validation excludes reposts and Period Closing Voucher, with no cancellation or reversal exclusion at this stage.
- Opportunity requires a Customer source. Request for Quotation checks each supplier. The accounts controller checks its resolved customer or supplier.
- A Customer or Supplier has a truthy `disabled` flag.

**Refused when**

- The validator raises `PartyDisabled` for a disabled master, naming its type and identity. The frozen override cannot authorize it.

**Edge cases**

- Opportunity, Quotation, Sales Order, Delivery Note and Sales Invoice use Customer in the accounts controller. Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice use Supplier. Otherwise the customer field takes precedence over supplier when present in metadata.
- A missing cached party can fail on attribute access. Only a returned master goes through the normal disabled check.

**Evidence** [party.py L953–961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L953-L961) `validate_party_frozen_disabled`; [gl_entry.py L78–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L78-L90) `GLEntry.validate`; [gl_entry.py L271–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L271-L273) `GLEntry.validate_party`; [accounts_controller.py L366–369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L366-L369) `AccountsController.validate`; [accounts_controller.py L2916–2918](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2916-L2918) `AccountsController.validate_party`; [accounts_controller.py L2972–2993](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2972-L2993) `AccountsController.get_party`; [opportunity.py L145–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L145-L145) `Opportunity.validate`; [opportunity.py L473–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L473-L475) `Opportunity.validate_party`; [request_for_quotation.py L85–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L85-L88) `RequestforQuotation.validate`; [request_for_quotation.py L161–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L161-L163) `RequestforQuotation.validate_supplier_list`; [document.py L4203–4210](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4203-L4210) `get_cached_value`

**Tests cited** `TestOpportunity.test_disabled_customer_not_allowed`, `TestRequestforQuotation.test_rfq_blocked_for_disabled_supplier`, `TestSupplier.test_supplier_disabled`, `TestCustomer.test_disabled_customer`

---

<a id="e-acc-gl-167"></a>

### E-ACC-GL-167 · Frozen party

`permission` · trigger `validate:GLEntry.validate_party, AccountsController.validate_party, Opportunity.validate_party and RequestForQuotation.validate_supplier_list` · applies to GL Entry, Opportunity, Request for Quotation, all transactions · confidence high

For an enabled named Customer or Supplier marked frozen, require membership in the company's permitted role. Missing party data or a request to bypass party validation skips the check. GL validation skips this check for reposts and Period Closing Voucher.

**Conditions**

- The request must allow party validation and both party fields must be populated. GL validation excludes reposts and Period Closing Voucher, with no cancellation or reversal exclusion at this stage.
- Opportunity requires a Customer source. Request for Quotation checks each supplier. The accounts controller checks its resolved customer or supplier.
- The enabled Customer or Supplier has a truthy `is_frozen` flag and the current roles exclude the configured role.

**Settings**

- Company `role_allowed_for_frozen_entries` grants the exception. No declared default supplies a role if left blank.

**Refused when**

- The validator raises `PartyFrozen` with the master type and name when no allowed role matches.

**Evidence** [party.py L953–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L953-L959) `validate_party_frozen_disabled`; [party.py L962–967](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L962-L967) `validate_party_frozen_disabled`; [gl_entry.py L78–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L78-L90) `GLEntry.validate`; [gl_entry.py L271–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L271-L273) `GLEntry.validate_party`; [accounts_controller.py L366–369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L366-L369) `AccountsController.validate`; [accounts_controller.py L2916–2918](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2916-L2918) `AccountsController.validate_party`; [accounts_controller.py L2972–2993](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2972-L2993) `AccountsController.get_party`; [opportunity.py L145–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L145-L145) `Opportunity.validate`; [opportunity.py L473–475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/opportunity/opportunity.py#L473-L475) `Opportunity.validate_party`; [request_for_quotation.py L85–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L85-L88) `RequestforQuotation.validate`; [request_for_quotation.py L161–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L161-L163) `RequestforQuotation.validate_supplier_list`; [company.json L1071–1077](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L1071-L1077) `<module>`

**Tests cited** `TestCustomer.test_freezed_customer`

---

<a id="e-acc-gl-168"></a>

### E-ACC-GL-168 · Inactive employee warning

`validation` · trigger `validate:GLEntry.validate_party via validate_party_frozen_disabled` · applies to GL Entry · confidence high

For a named Employee whose status differs from Active, alert the user that the employee is inactive and continue. No alert runs for incomplete party data or bypassed party validation. GL validation skips this check for reposts and Period Closing Voucher.

**Conditions**

- The request has not set `ignore_party_validation` and a named Employee has nonactive status.
- The GL caller requires false `from_repost` and a voucher other than Period Closing Voucher.

**Edge cases**

- A missing status also differs from Active. This alert precedes the cancellation guard in currency validation and has no independent cancellation or reversal filter.

**Evidence** [party.py L953–958](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L953-L958) `validate_party_frozen_disabled`; [party.py L969–971](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L969-L971) `validate_party_frozen_disabled`; [gl_entry.py L78–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L78-L90) `GLEntry.validate`; [gl_entry.py L271–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L271-L273) `GLEntry.validate_party`; [gl_entry.py L274–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L274-L277) `GLEntry`

---

<a id="e-acc-gl-169"></a>

### E-ACC-GL-169 · Registered party types

`validation` · trigger `validate:GLEntry.validate_party after validate_party_frozen_disabled` · applies to GL Entry · confidence high

For a live entry validate every populated party type against the Party Type registry even without a party name. Cancelled entries and reversals bypass this registry test. GL validation skips this check for reposts and Period Closing Voucher. On live reversals the separate account test still rejects a complete party pair on any populated account classification other than Receivable, Payable or Equity. The registry test itself is independent of the party freeze bypass.

**Conditions**

- The GL caller excludes reposts and Period Closing Voucher. Registry rejection requires an uncancelled nonreversal with a populated, unregistered party type.
- The separate account rejection requires both party fields and a populated account classification outside Receivable, Payable and Equity on a live row.

**Refused when**

- An unknown type stops validation and identifies the unregistered value.
- The user is told that the account cannot take party data and is directed toward receivable or payable accounts, although Equity also passes.

**Edge cases**

- The registry probe uses a database existence lookup. Its single-document shortcut treats a value identical to the document type name itself as present. The separate classification check is detailed in [E-ACC-GL-170](/kb/rules/e-acc-gl-2/#e-acc-gl-170).

**Evidence** [party.py L974–983](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L974-L983) `validate_account_party_type`; [gl_entry.py L78–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L78-L90) `GLEntry.validate`; [gl_entry.py L271–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L271-L273) `GLEntry.validate_party`; [party.py L985–992](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L985-L992) `validate_account_party_type`; [party.py L953–955](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L953-L955) `validate_party_frozen_disabled`; [database.py L1345–1353](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L1345-L1353) `Database.exists`

**Tests cited** `TestGLEntry.test_unregistered_party_type_is_rejected_without_a_party`, `TestGLEntry.test_unregistered_party_type_on_untyped_account_is_rejected`, `TestGLEntry.test_immutable_ledger_can_reverse_historical_unregistered_party`

**Audit** round 1 (before the re-read): inaccurate, then corrected

---

<a id="e-acc-gl-170"></a>

### E-ACC-GL-170 · Party-bearing account types

`validation` · trigger `validate` · applies to GL Entry · confidence high

For a live entry carrying both party fields, accept an empty account classification or Receivable, Payable or Equity. Other populated classifications fail even on a reversal. Cancelled rows bypass the check. GL validation skips this check for reposts and Period Closing Voucher.

**Conditions**

- Both party fields exist, `is_cancelled` is false and the account has a populated classification outside the permitted set.
- The GL caller requires false `from_repost` and a voucher other than Period Closing Voucher.

**Refused when**

- The user is told that the account cannot take party data and is directed toward receivable or payable accounts, although Equity also passes.

**Evidence** [party.py L974–976](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L974-L976) `validate_account_party_type`; [party.py L985–992](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L985-L992) `validate_account_party_type`; [gl_entry.py L78–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L78-L90) `GLEntry.validate`; [gl_entry.py L271–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L271-L273) `GLEntry.validate_party`

**Tests cited** `TestGLEntry.test_unregistered_party_type_on_untyped_account_is_rejected`, `TestGLEntry.test_immutable_ledger_can_reverse_historical_unregistered_party`, `TestGLEntry.test_validate_account_party_type`, `TestGLEntry.test_validate_account_party_type_shareholder`

---

<a id="e-acc-gl-171"></a>

### E-ACC-GL-171 · Fiscal billing by company

`report` · trigger `onload:Customer and Supplier via load_dashboard_info` · applies to Customer, Supplier · confidence high

Require invoice read access ignoring shares, using Sales Invoice for Customer and Purchase Invoice otherwise. Return null without it. Enumerate distinct accessible companies with submitted invoices for the party across all dates. For each show party account currency and the sum of submitted invoice totals inside today's fiscal year inclusive, defaulting to zero. Choose base totals when the account currency matches company default and ordinary totals otherwise.

**Conditions**

- The user has invoice read access independent of shares. Today must resolve to a fiscal year. Only companies from the permission-filtered distinct submitted invoices for this party across all dates receive rows.

**Steps**

1. Store the result in the master’s dashboard data. Denied users get null. Otherwise resolve today’s year once without a company and enumerate visible companies.
2. Sum both totals by company using all submitted invoices for the lowercased party field and name within the inclusive posting range, without row permission filtering or excluding returns.
3. Resolve each account currency as in [E-ACC-GL-146](/kb/rules/e-acc-gl-2/#e-acc-gl-146) and choose the applicable total. Convert to a float without further rounding, using zero for an absent amount. Return the rows in company query order or an empty list if none.

**Refused when**

- Missing fiscal coverage for today displays the date error and raises `FiscalYearError` before company selection.

**Edge cases**

- A foreign account selects ordinary invoice totals even if several invoice currencies were aggregated. The query does no currency conversion.

**Porting notes**

- The grouped totals use an unrestricted aggregate after the separate company selection.

**Formula**

Annual billing = sum of `base_grand_total` for company currency, otherwise sum of `grand_total`.

**Evidence** [party.py L995–1025](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L995-L1025) `get_dashboard_info`; [party.py L1043–1048](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1043-L1048) `get_dashboard_info`; [party.py L1062–1070](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1062-L1070) `get_dashboard_info`; [party.py L1076–1080](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1076-L1080) `get_dashboard_info`; [customer.py L114–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L114-L117) `Customer.onload`; [customer.py L119–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L119-L121) `Customer.load_dashboard_info`; [supplier.py L94–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L94-L97) `Supplier.onload`; [supplier.py L113–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L113-L115) `Supplier.load_dashboard_info`; [__init__.py L1384–1404](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1384-L1404) `get_list`; [__init__.py L1426–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1426-L1429) `get_all`; [utils.py L66–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L66-L75) `get_fiscal_year`; [utils.py L86–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L86-L88) `get_fiscal_year`; [utils.py L132–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L132-L144) `get_fiscal_years`; [party.py L613–618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L613-L618) `get_party_account_currency`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [party.py L1097–1099](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1097-L1099) `get_dashboard_info`

**Tests cited** `TestSupplier.test_dashboard_hidden_from_user_with_only_a_shared_invoice`

---

<a id="e-acc-gl-172"></a>

### E-ACC-GL-172 · Loyalty on dashboard

`report` · trigger `onload:Customer and Supplier via load_dashboard_info` · applies to Customer, Supplier · confidence high

Check Sales Invoice read for Customer or Purchase Invoice read otherwise, ignoring shares. Denial returns null. Resolve today’s fiscal year without a company before selecting distinct companies from accessible submitted invoices for the party, regardless of invoice date. For Customer only, sum points by company across all Loyalty Point Entry rows for the customer expiring today or later, bypassing list permissions. Only a nonempty aggregate map adds `loyalty_points` to visible company rows. Missing companies in that map get null.

**Conditions**

- The user has invoice read access independent of shares. Today must resolve to a fiscal year. Only companies from the permission-filtered distinct submitted invoices for this party across all dates receive rows.
- Only Customer triggers aggregation. A nonempty points map is required for field inclusion.

**Refused when**

- Missing fiscal coverage for today displays the date error and raises `FiscalYearError` before company selection.

**Edge cases**

- The caller’s loyalty program is ignored. Neither fiscal period nor submission status restricts points. A zero total can still give a nonempty map.

**Formula**

Company points = sum of unexpired `loyalty_points`.

**Evidence** [party.py L1027–1041](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1027-L1041) `get_dashboard_info`; [party.py L1073–1074](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1073-L1074) `get_dashboard_info`; [party.py L1082–1083](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1082-L1083) `get_dashboard_info`; [party.py L995–1007](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L995-L1007) `get_dashboard_info`; [party.py L1062–1064](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1062-L1064) `get_dashboard_info`; [__init__.py L1384–1404](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1384-L1404) `get_list`; [customer.py L114–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L114-L117) `Customer.onload`; [customer.py L119–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L119-L121) `Customer.load_dashboard_info`; [supplier.py L94–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L94-L97) `Supplier.onload`; [supplier.py L113–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L113-L115) `Supplier.load_dashboard_info`; [__init__.py L1426–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1426-L1429) `get_all`; [utils.py L66–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L66-L75) `get_fiscal_year`; [utils.py L86–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L86-L88) `get_fiscal_year`; [utils.py L132–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L132-L144) `get_fiscal_years`

**Tests cited** `TestSupplier.test_dashboard_hidden_from_user_with_only_a_shared_invoice`

**Audit** round 2 (before the re-read): incomplete

---

<a id="e-acc-gl-173"></a>

### E-ACC-GL-173 · Unpaid or advance balance

`report` · trigger `onload:Customer and Supplier via load_dashboard_info` · applies to Customer, Supplier · confidence high

Aggregate uncancelled GL amounts for both party fields by company without a date filter. Default missing balances to zero and reverse the sign for Supplier. Keep the signed unpaid figure. Present a negative balance as an absolute advance paid for Supplier or received otherwise. Zero and positive balances display as unpaid. Only expose results after the invoice read check excluding shares, and only for companies returned by the permission-filtered distinct submitted invoice lookup.

**Conditions**

- The user has invoice read access independent of shares. Today must resolve to a fiscal year. Only companies from the permission-filtered distinct submitted invoices for this party across all dates receive rows.

**Refused when**

- Missing fiscal coverage for today displays the date error and raises `FiscalYearError` before company selection.

**Edge cases**

- The unrestricted GL query has no account, submission status, finance book or fiscal year filter. It uses no explicit rounding. Convert a null aggregate to zero and preserve the signed number alongside `balance_amount` and `balance_label`.

**Formula**

The signed unpaid balance is the sum of `debit_in_account_currency` less the sum of `credit_in_account_currency`, multiplied by negative one for Supplier.

**Evidence** [party.py L1050–1064](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1050-L1064) `get_dashboard_info`; [party.py L1071–1099](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1071-L1099) `get_dashboard_info`; [party.py L995–1007](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L995-L1007) `get_dashboard_info`; [party.py L1062–1064](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1062-L1064) `get_dashboard_info`; [__init__.py L1384–1404](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1384-L1404) `get_list`; [customer.py L114–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L114-L117) `Customer.onload`; [customer.py L119–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L119-L121) `Customer.load_dashboard_info`; [supplier.py L94–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L94-L97) `Supplier.onload`; [supplier.py L113–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L113-L115) `Supplier.load_dashboard_info`; [__init__.py L1426–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1426-L1429) `get_all`; [utils.py L66–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L66-L75) `get_fiscal_year`; [utils.py L86–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L86-L88) `get_fiscal_year`; [utils.py L132–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L132-L144) `get_fiscal_years`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

**Tests cited** `TestSupplier.test_dashboard_hidden_from_user_with_only_a_shared_invoice`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-gl-174"></a>

### E-ACC-GL-174 · Advance population

`report` · trigger `called-by:reported_advances in get_customer_receivables and advances in get_supplier_payables` · applies to Payment Ledger Entry · confidence high

Join linked payment rows to accounts matching the Party Type's account classification, filter by supplied party types, group by party and exclude invoice types from hooks when configured. Optional company and party narrow the set. With cutoff require posting on or before it. Future-payment mode also accepts creation calendar date on or before cutoff even if posted later.

**Conditions**

- Both queries require a matching Account and `delinked` equal to zero. Company, party, cutoff and the invoice exclusion list each constrain results only when truthy. The caller access checks are in [E-ACC-GL-447](/kb/rules/e-acc-gl-4/#e-acc-gl-447).

**Settings**

- The `invoice_doctypes` hook excludes Sales Invoice and Purchase Invoice. HRMS adds Expense Claim when installed.

**Edge cases**

- Both overview callers pass a single-element list of party types, a party, company and date. The same type argument goes to a single cached classification lookup and the membership predicate. The query does not derive a different classification per row.
- The future payment switch defaults off and has no effect without a cutoff. There is no separate submission condition.

**Open questions**

- How does the deployed query engine interpret a single-name list as document filters for the Party Type lookup? The membership filter and the single classification lookup share that input.

**Evidence** [party.py L1136–1166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1136-L1166) `get_partywise_advanced_payment_amount`; [hooks.py L636–636](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L636-L636) `<module>`; [hooks.py L290–290](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L290-L290) `<module>`; [customer_overview.py L266–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L266-L275) `reported_advances`; [supplier_overview.py L517–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L517-L524) `advances`; [document.py L4131–4145](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L4131-L4145) `can_cache_doc`; [document.py L538–545](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L538-L545) `Document.load_from_db`; [database.py L671–685](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L671-L685) `Database.get_values`

---

<a id="e-acc-gl-175"></a>

### E-ACC-GL-175 · Advance totals

`calculation` · trigger `called-by:reported_advances in get_customer_receivables and advances in get_supplier_payables` · applies to Payment Ledger Entry · confidence high

For Payable use liability accounts for ordinary advances and asset accounts for separate advances. Reverse these roles otherwise. On ordinary accounts take only negative rows whose opposing number equals their own number. On separate accounts net all signs by party and account and include only negative group totals. Combine magnitudes by party. Apply the linked-row, party type, matching account classification, hook exclusions and optional date, company and party filters of [E-ACC-GL-174](/kb/rules/e-acc-gl-2/#e-acc-gl-174) to both queries. A party with no qualifying sum is absent.

**Conditions**

- Apply [E-ACC-GL-174](/kb/rules/e-acc-gl-2/#e-acc-gl-174) to both populations. Ordinary amounts must be strictly negative and self-referenced by number. Separate accounts must have a strictly negative aggregate.

**Steps**

1. Initialize the result map from the ordinary query, using an empty map if necessary.
2. For each qualifying separate account initialize its party at zero if absent, then add the magnitude of its net. Return the map.

**Edge cases**

- Use company-currency `amount` without rounding. An ordinary match ignores voucher type equality. A separate account accepts any target and offsets positive amounts within that account only. Without a company filter, amounts can span currencies.

**Formula**

For each party, add the absolute sum of qualifying ordinary amounts to the sum of the absolute negative account nets on the opposite root.

**Evidence** [party.py L1168–1193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1168-L1193) `get_partywise_advanced_payment_amount`; [party.py L1136–1166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1136-L1166) `get_partywise_advanced_payment_amount`; [payment_ledger_entry.json L98–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.json#L98-L116) `<module>`

---

<a id="e-acc-gl-176"></a>

### E-ACC-GL-176 · Fiscal year endpoint

`defaulting` · trigger `api:erpnext.accounts.utils.get_fiscal_year, client:desk and banking, called-by:budget.validate_expense_against_budget, gl_entry.GLEntry.validate_and_set_fiscal_year, process_deferred_accounting.ProcessDeferredAccounting.validate_fiscal_year, purchase_invoice.PurchaseInvoice.validate_supplier_invoice, party.get_dashboard_info, account_balance.get_year_start_date, budget_variance_report.build_budget_map, cash_flow.get_start_date, cash_flow.get_total_keys, deferred_revenue_and_expense.Deferred_Revenue_and_Expense_Report.__init__, financial_ratios.setup_filters, financial_statements.get_period_list, tds_computation_summary.TDSComputationSummaryReport.validate_filters, utils.get_balance_on, utils.get_count_on, utils.parse_naming_series_variable, deppreciation_schedule_controller.DepreciationScheduleController.get_fiscal_year, fixed_asset_register.get_conditions, accounts_controller.AccountsController.validate_date_with_fiscal_year, budget_controller.BudgetValidation.__init__, stock_controller.StockController.get_sl_entries, trends.validate_filters, recalculate_amount_difference_field.execute, set_reporting_currency.set_amounts_in_reporting_currency_on_gle_and_acb, accounts.current_fiscal_year, lower_deduction_certificate.LowerDeductionCertificate.validate_dates, irs_1099.execute, customer_overview.resolve_period, sales_analytics.Analytics.get_period, sales_analytics.Analytics.get_period_date_ranges, item_group_wise_sales_target_variance.get_actual_data, email_digest.get_digest_fiscal_year, stock_ledger_entry.StockLedgerEntry.validate_and_set_fiscal_year, stock_analytics.get_period, stock_analytics.round_down_to_nearest_frequency._get_first_day_of_fiscal_year, stock_valuation_comparison.get_repost_preview, stock_ledger_audit.audit_company_stock_ledger_entries, issue_analytics.IssueAnalytics.get_period, issue_analytics.IssueAnalytics.get_period_date_ranges, payroll_entry.get_start_end_dates, salary_slip.SalarySlip.get_year_to_date_period, turnover_record.get_relevant_period, __init__.get_timespan_date_range, asset_depreciation_schedule.cancel_depreciation_entries, asset_depreciation_schedule.get_wdv_or_dd_depr_amount` · applies to Fiscal Year · confidence high

With no arguments the endpoint uses no date, year or company, labels the date Date, sets verbosity to one, requests positional results and enables missing-year errors. The legacy flag is absent and truncation is off. Decode text `raise_on_missing` as JSON first, then text `boolean`. Any non-null legacy result overrides the first choice by logical inversion. Forward both selectors, label, verbosity, company, `as_dict` and the effective error choice to [E-ACC-GL-179](/kb/rules/e-acc-gl-2/#e-acc-gl-179). Return false for an empty collection and otherwise take its first record.

**Conditions**

- Only string policy inputs are parsed. A nonempty result is required for truncation. Both the result-shape and truncation switches use ordinary truth testing.

**Steps**

1. Select the first available mapping for an unrestricted lookup, even with positional output requested. For a restricted match use the requested shape.
2. Return the record unchanged unless `truncate` is truthy. Then split its positional name at hyphens, retain the last two characters of each component, join with hyphens and return that name with both original dates.

**Refused when**

- Malformed JSON in the error policy aborts before the legacy option can override it.
- Malformed JSON in the legacy option aborts before lookup.
- A restricted miss with raising enabled stops lookup with `FiscalYearError`, identifying the date label, formatted date and any company.
- Truncating a named mapping raises `KeyError` at numeric key zero. This includes restricted mapping output and every nonempty unrestricted result.

**Edge cases**

- Nonempty text such as a textual false still requests truncation. The naming hook uses posting date, transaction date or today with the document company if available. Only `TFY` shortens the name.
- Issue Analytics passes its company as the second positional argument. That fills the year selector and leaves company scope unset. Stock valuation preview uses the legacy true flag to suppress misses.

**Evidence** [utils.py L65–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L65-L96) `get_fiscal_year`; [utils.py L99–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L99-L130) `get_fiscal_years`; [utils.py L132–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L132-L144) `get_fiscal_years`; [utils.py L147–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L147-L170) `_get_fiscal_years`; [frappedict.py L14–24](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/types/frappedict.py#L14-L24) `_dict`; [utils.py L6–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L6-L6) `<module>`; [utils.py L1734–1742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1734-L1742) `parse_naming_series_variable`; [hooks.py L532–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L532-L536) `<module>`; [utils.js L563–579](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L563-L579) `<module>`; [useFiscalYear.ts L20–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/banking/src/hooks/useFiscalYear.ts#L20-L33) `<module>`; [budget.py L421–421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L421-L421) `validate_expense_against_budget`; [budget.py L424–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L424-L424) `validate_expense_against_budget`; [gl_entry.py L320–320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L320-L320) `GLEntry.validate_and_set_fiscal_year`; [process_deferred_accounting.py L52–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L52-L52) `ProcessDeferredAccounting.validate_fiscal_year`; [purchase_invoice.py L2162–2162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L2162-L2162) `PurchaseInvoice.validate_supplier_invoice`; [party.py L1001–1001](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1001-L1001) `get_dashboard_info`; [account_balance.py L90–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/account_balance/account_balance.py#L90-L90) `get_year_start_date`; [budget_variance_report.py L98–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/budget_variance_report/budget_variance_report.py#L98-L98) `build_budget_map`; [cash_flow.py L365–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L365-L365) `get_start_date`; [cash_flow.py L281–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/cash_flow/cash_flow.py#L281-L281) `get_total_keys`; [deferred_revenue_and_expense.py L264–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/deferred_revenue_and_expense/deferred_revenue_and_expense.py#L264-L264) `Deferred_Revenue_and_Expense_Report.__init__`; [financial_ratios.py L115–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.py#L115-L115) `setup_filters`; [financial_ratios.py L119–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.py#L119-L119) `setup_filters`; [financial_statements.py L261–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L261-L261) `get_period_list`; [financial_statements.py L265–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L265-L265) `get_period_list`; [tds_computation_summary.py L27–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tds_computation_summary/tds_computation_summary.py#L27-L27) `TDSComputationSummaryReport.validate_filters`; [tds_computation_summary.py L28–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/tds_computation_summary/tds_computation_summary.py#L28-L28) `TDSComputationSummaryReport.validate_filters`; [utils.py L239–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L239-L239) `get_balance_on`; [utils.py L244–244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L244-L244) `get_balance_on`; [utils.py L367–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L367-L367) `get_count_on`; [utils.py L372–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L372-L372) `get_count_on`; [deppreciation_schedule_controller.py L527–527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L527-L527) `DepreciationScheduleController.get_fiscal_year`; [deppreciation_schedule_controller.py L532–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/deppreciation_schedule_controller.py#L532-L532) `DepreciationScheduleController.get_fiscal_year`; [fixed_asset_register.py L171–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/report/fixed_asset_register/fixed_asset_register.py#L171-L171) `get_conditions`; [accounts_controller.py L1069–1073](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1069-L1073) `AccountsController.validate_date_with_fiscal_year`; [budget_controller.py L33–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/budget_controller.py#L33-L33) `BudgetValidation.__init__`; [stock_controller.py L1575–1575](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1575-L1575) `StockController.get_sl_entries`; [trends.py L64–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/trends.py#L64-L64) `validate_filters`; [recalculate_amount_difference_field.py L71–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v15_0/recalculate_amount_difference_field.py#L71-L71) `execute`; [set_reporting_currency.py L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v16_0/set_reporting_currency.py#L41-L41) `set_amounts_in_reporting_currency_on_gle_and_acb`; [accounts.py L90–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/projects/doctype/project/costing/accounts.py#L90-L90) `current_fiscal_year`; [lower_deduction_certificate.py L68–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/doctype/lower_deduction_certificate/lower_deduction_certificate.py#L68-L68) `LowerDeductionCertificate.validate_dates`; [irs_1099.py L18–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/regional/report/irs_1099/irs_1099.py#L18-L18) `execute`; [customer_overview.py L140–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L140-L140) `resolve_period`; [customer_overview.py L145–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L145-L147) `resolve_period`; [sales_analytics.py L481–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L481-L481) `Analytics.get_period`; [sales_analytics.py L495–495](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_analytics/sales_analytics.py#L495-L495) `Analytics.get_period_date_ranges`; [item_group_wise_sales_target_variance.py L239–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/report/sales_partner_target_variance_based_on_item_group/item_group_wise_sales_target_variance.py#L239-L239) `get_actual_data`; [email_digest.py L1112–1112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L1112-L1112) `get_digest_fiscal_year`; [email_digest.py L1119–1119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L1119-L1119) `get_digest_fiscal_year`; [stock_ledger_entry.py L391–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L391-L391) `StockLedgerEntry.validate_and_set_fiscal_year`; [stock_analytics.py L137–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L137-L137) `get_period`; [stock_analytics.py L114–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_analytics/stock_analytics.py#L114-L114) `round_down_to_nearest_frequency._get_first_day_of_fiscal_year`; [stock_valuation_comparison.py L457–457](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L457-L457) `get_repost_preview`; [stock_valuation_comparison.py L461–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/report/stock_valuation_comparison/stock_valuation_comparison.py#L461-L461) `get_repost_preview`; [stock_ledger_audit.py L33–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/stock_ledger_audit.py#L33-L33) `audit_company_stock_ledger_entries`; [issue_analytics.py L105–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_analytics/issue_analytics.py#L105-L105) `IssueAnalytics.get_period`; [issue_analytics.py L135–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/support/report/issue_analytics/issue_analytics.py#L135-L135) `IssueAnalytics.get_period_date_ranges`; [payroll_entry.py L1611–1611](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/payroll_entry/payroll_entry.py#L1611-L1611) `get_start_end_dates`; [salary_slip.py L2516–2516](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/payroll/doctype/salary_slip/salary_slip.py#L2516-L2516) `SalarySlip.get_year_to_date_period`; [turnover_record.py L61–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.py#L61-L61) `get_relevant_period`; [__init__.py L1129–1129](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1129-L1129) `get_timespan_date_range`; [__init__.py L1134–1134](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1134-L1134) `get_timespan_date_range`; [__init__.py L1139–1139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1139-L1139) `get_timespan_date_range`; [asset_depreciation_schedule.py L123–123](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L123-L123) `cancel_depreciation_entries`; [asset_depreciation_schedule.py L36–36](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L36-L36) `get_wdv_or_dd_depr_amount`; [asset_depreciation_schedule.py L93–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/income_tax_india/overrides/asset_depreciation_schedule.py#L93-L93) `get_wdv_or_dd_depr_amount`

**Tests cited** `TestEmailDigest.test_missing_future_fiscal_year_still_raises`

---

<a id="e-acc-gl-177"></a>

### E-ACC-GL-177 · Fiscal year range selector

`report` · trigger `api:erpnext.accounts.utils.get_fiscal_year_filter_field` · applies to Fiscal Year · confidence high

The fiscal year filter returns a Select control with the Between operator and query values enabled. Without a company, include all enabled fiscal years. With a company, list its assigned years first, then years with no company assignments, excluding years assigned only elsewhere. Within each group, order years by descending start date. Each option uses the year name for both label and value and supplies `query_value` as the start date followed by the end date, each formatted as a four-digit year, two-digit month and two-digit day separated by hyphens. No matching years leaves the options list empty.

**Conditions**

- Company filtering and priority apply only when a company is supplied. No date or year name restricts this lookup.

**Evidence** [utils.py L173–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L173-L188) `get_fiscal_year_filter_field`; [utils.py L99–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L99-L119) `get_fiscal_years`; [utils.py L147–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L147-L170) `_get_fiscal_years`

---

<a id="e-acc-gl-178"></a>

### E-ACC-GL-178 · Active fiscal year order

`defaulting` · trigger `called-by:get_fiscal_years via utils.get_fiscal_year, utils.get_fiscal_year_filter_field, utils.validate_fiscal_year, accounts_controller.AccountsController.get_gl_dict, email_digest.get_digest_fiscal_year, boot.boot_session` · applies to Fiscal Year · confidence high

Read the fiscal year cache by company and reuse only a truthy collection. Otherwise select names, start dates and end dates of years with `disabled` equal to zero as mappings. With a company include years assigned to it and years with no company rows at all. Rank explicit matches before unassigned years, then order by descending start date. Without a company include every enabled year in descending start order regardless of assignments.

**Conditions**

- Query again for an absent or empty cached result. Company qualification requires a truthy company.

**Edge cases**

- There is no secondary order for tied starts in the same class. A falsy company key cannot produce a cache hit and a null key skips storage.

**Porting notes**

- The framework checks local memory then Redis and writes both on a cache fill with a company. Fiscal Year update and trash clear year and boot data immediately and again after commit to cover intervening reads.

**Evidence** [utils.py L147–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L147-L170) `_get_fiscal_years`; [redis_wrapper.py L220–240](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/redis_wrapper.py#L220-L240) `RedisWrapper.hset`; [redis_wrapper.py L264–285](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/redis_wrapper.py#L264-L285) `RedisWrapper.hget`; [fiscal_year.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.py#L36-L37) `FiscalYear.on_update`; [fiscal_year.py L39–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.py#L39-L40) `FiscalYear.on_trash`; [fiscal_year.py L42–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/fiscal_year/fiscal_year.py#L42-L46) `FiscalYear.clear_fiscal_year_cache`

**Tests cited** `TestFiscalYear.test_replacing_fiscal_year_invalidates_cached_bootinfo`, `TestFiscalYear.test_fiscal_year_insert_and_update_invalidate_cached_bootinfo`

---

<a id="e-acc-gl-179"></a>

### E-ACC-GL-179 · First fiscal match

`defaulting` · trigger `called-by:utils.get_fiscal_year, utils.get_fiscal_year_filter_field, utils.validate_fiscal_year, accounts_controller.AccountsController.get_gl_dict, email_digest.get_digest_fiscal_year, boot.boot_session` · applies to Fiscal Year · confidence high

Normalize a truthy date to a calendar date and let a non-null legacy `boolean` override `raise_on_missing` with its logical inverse. Read company-scoped years in [E-ACC-GL-178](/kb/rules/e-acc-gl-2/#e-acc-gl-178) order. Without either selector return all mappings regardless of shape requested. Otherwise stop at the first exact name or inclusive date match, even when the other selector disagrees. Return a singleton tuple containing the mapping for truthy `as_dict`, otherwise a tuple of name, start and end inside that singleton. A restricted miss returns an empty list when raising is disabled and otherwise raises after optional display under [E-ACC-GL-180](/kb/rules/e-acc-gl-2/#e-acc-gl-180).

**Conditions**

- Date, year, company and legacy switch default absent. Positional results and raising are the defaults. Only a remaining truthy selector restricts the search.

**Refused when**

- An unparseable date after ISO and general parsing is refused as an invalid date.
- A restricted miss with raising enabled stops lookup with `FiscalYearError`, identifying the date label, formatted date and any company.

**Edge cases**

- Datetime input loses its time. The sentinel prefixes `0001-01-01` and `0000-00-00` normalize to null. With no year that makes the search unrestricted.
- Direct plural calls do not JSON-decode text switches. A nonempty legacy string therefore suppresses errors.

**Evidence** [utils.py L99–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L99-L130) `get_fiscal_years`; [utils.py L132–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L132-L144) `get_fiscal_years`; [utils.py L147–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L147-L170) `_get_fiscal_years`; [data.py L111–117](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L111-L117) `is_invalid_date_string`; [data.py L119–148](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L148) `getdate`; [utils.py L86–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L86-L88) `get_fiscal_year`; [utils.py L176–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L176-L176) `get_fiscal_year_filter_field`; [utils.py L192–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L192-L192) `validate_fiscal_year`; [accounts_controller.py L1692–1692](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1692-L1692) `AccountsController.get_gl_dict`; [email_digest.py L1116–1116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L1116-L1116) `get_digest_fiscal_year`; [boot.py L77–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/startup/boot.py#L77-L79) `boot_session`

**Tests cited** `TestEmailDigest.test_missing_future_fiscal_year_still_raises`

**Audit** round 2 (before the re-read): incomplete

---

<a id="e-acc-gl-180"></a>

### E-ACC-GL-180 · Missing fiscal coverage

`validation` · trigger `called-by:utils.get_fiscal_year, utils.get_fiscal_year_filter_field, utils.validate_fiscal_year, accounts_controller.AccountsController.get_gl_dict, email_digest.get_digest_fiscal_year, boot.boot_session` · applies to Fiscal Year · confidence high

For a restricted miss, use the inverse of a non-null legacy choice or otherwise the supplied error policy, which defaults on. Suppression returns an empty list without a message. Otherwise translate the label, format the date for the user and add the emphasized company only if supplied. Display the diagnostic first only when verbosity equals one, then raise regardless of verbosity.

**Conditions**

- At least one selector remains after normalization and no enabled year in scope matches either. The effective error flag is truthy for refusal and only verbosity equal to one also displays the error.

**Refused when**

- A restricted miss with raising enabled stops lookup with `FiscalYearError`, identifying the date label, formatted date and any company.

**Edge cases**

- A name-only miss has an empty formatted date. The failed year name is not interpolated. An unrestricted empty list never raises here.

**Evidence** [utils.py L99–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L99-L119) `get_fiscal_years`; [utils.py L132–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L132-L144) `get_fiscal_years`; [data.py L711–742](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L711-L742) `format_date`; [utils.py L77–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L77-L88) `get_fiscal_year`; [email_digest.py L1111–1119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L1111-L1119) `get_digest_fiscal_year`

**Tests cited** `TestEmailDigest.test_missing_future_fiscal_year_still_raises`

---

<a id="e-acc-gl-181"></a>

### E-ACC-GL-181 · Fiscal year correction

`validation` · trigger `validate:AccountsController.validate_date_with_fiscal_year and StockLedgerEntry.validate_and_set_fiscal_year` · applies to Fiscal Year · confidence high

Look up the date alone within the company, using the translated date field label or Date. Compare the supplied year to the names extracted from the positional results. Leave an equal year alone and replace a different or missing one on the document with the first match. Without a fiscal field the accounts controller simply checks date coverage. A stock row with no year directly fills it from the posting date.

**Conditions**

- The accounts controller uses the posting field if defined, otherwise transaction date. It skips an empty selected date and calls the correction routine only with a fiscal year field. Stock ledger validation calls it for a populated year.
- A mismatch is corrected in memory only when a truthy document is available.

**Refused when**

- A restricted miss with raising enabled stops lookup with `FiscalYearError`, identifying the date label, formatted date and any company.
- Without a document a mismatch is refused with the labeled date and incompatible year.
- A direct dateless call can fail on numeric indexing of an unrestricted mapping, or on first-result access if there are no years and a correction is attempted.

**Evidence** [utils.py L191–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L191-L197) `validate_fiscal_year`; [accounts_controller.py L1050–1073](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1050-L1073) `AccountsController.validate_date_with_fiscal_year`; [stock_ledger_entry.py L389–397](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_ledger_entry/stock_ledger_entry.py#L389-L397) `StockLedgerEntry.validate_and_set_fiscal_year`; [utils.py L109–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L109-L130) `get_fiscal_years`; [utils.py L132–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L132-L144) `get_fiscal_years`; [frappedict.py L14–24](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/types/frappedict.py#L14-L24) `_dict`

---

<a id="e-acc-gl-182"></a>

### E-ACC-GL-182 · Balance dates and request defaults

`report` · trigger `called-by:get_balance_on via account.Account.validate_balance_must_be_debit_or_credit, account.get_balance_after_merge, bank_reconciliation_tool.get_account_balance, exchange_rate_revaluation.ExchangeRateRevaluation.make_jv_for_revaluation, exchange_rate_revaluation.ExchangeRateRevaluation.make_jv_for_zero_balance, journal_entry.get_average_exchange_rate, journal_entry.get_default_bank_cash_account, account_balance.get_data, bank_reconciliation_statement.execute, financial_ratios.avg_ratio_balance, utils.get_account_balances, utils.get_stock_and_account_balance, email_digest.EmailDigest.get_type_balance, email_digest.EmailDigest.get_year_to_date_balance, email_digest.get_incomes_expenses_for_period` · applies to GL Entry · confidence high

Fill missing account, end date, party type, party and cost center from the request. Use live rows only, adding inclusive posting bounds when provided. Without an end date use today only for fiscal validation and leave future rows eligible. A fiscal miss through today returns zero. A future miss requires today's year without a company restriction and keeps the original query bounds.

**Conditions**

- Each of the five fallbacks requires a falsy argument and truthy request value. Neither company nor start date falls back. Only supplied bounds restrict posting dates.
- The account, when present, is loaded before the silent company-scoped fiscal check. The fallback requires a fiscal error and an evaluation date strictly after today.

**Steps**

1. Apply request defaults and build an uncancelled filter with inclusive supplied boundaries. With no end date leave the upper bound open and use today for lookup only.
2. Load a named account, then attempt the end-date lookup without displaying misses. Return zero on a past or current fiscal miss before account authorization or selector checks.
3. For a future miss retry today with display enabled and without company. Discard the returned year start in both success paths.

**Refused when**

- If a future date lacks a year and today is also uncovered without company scope, the retry displays the date problem and raises `FiscalYearError`.

**Edge cases**

- No implicit year floor or closing voucher exclusion applies. Account Balance explicitly supplies a company-specific fiscal start for Profit and Loss where available, and enables GL row permissions.
- Bank reconciliation supplies company and report date, with the statement also forwarding the finance book. Financial Ratios requests company amounts by classification at opening and closing. Stock comparison bypasses account permission and requests company amounts.
- Account balance restrictions on existing accounts, account merges, exchange revaluation and optional bank or cash balance fetches pass the account alone. Merging nested accounts counts only the enclosing account. Average exchange rate divides company balance by account balance only when the latter is nonzero.

**Evidence** [utils.py L200–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L200-L248) `get_balance_on`; [utils.py L66–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L66-L75) `get_fiscal_year`; [utils.py L132–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L132-L144) `get_fiscal_years`; [account.py L389–389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L389-L389) `Account.validate_balance_must_be_debit_or_credit`; [account.py L771–771](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L771-L771) `get_balance_after_merge`; [account.py L773–773](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L773-L773) `get_balance_after_merge`; [account.py L774–774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L774-L774) `get_balance_after_merge`; [bank_reconciliation_tool.py L120–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/bank_reconciliation_tool/bank_reconciliation_tool.py#L120-L122) `get_account_balance`; [exchange_rate_revaluation.py L580–580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L580-L580) `ExchangeRateRevaluation.make_jv_for_revaluation`; [exchange_rate_revaluation.py L450–450](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L450-L450) `ExchangeRateRevaluation.make_jv_for_zero_balance`; [exchange_rate_revaluation.py L482–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L482-L482) `ExchangeRateRevaluation.make_jv_for_zero_balance`; [journal_entry.py L1823–1823](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1823-L1823) `get_average_exchange_rate`; [journal_entry.py L1825–1825](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1825-L1825) `get_average_exchange_rate`; [journal_entry.py L1441–1441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1441-L1441) `get_default_bank_cash_account`; [account_balance.py L79–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/account_balance/account_balance.py#L79-L81) `get_data`; [bank_reconciliation_statement.py L29–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/bank_reconciliation_statement/bank_reconciliation_statement.py#L29-L34) `execute`; [financial_ratios.py L395–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.py#L395-L400) `avg_ratio_balance`; [financial_ratios.py L401–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.py#L401-L406) `avg_ratio_balance`; [utils.py L1533–1539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1533-L1539) `get_account_balances`; [utils.py L1544–1549](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1544-L1549) `get_account_balances`; [utils.py L2049–2051](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2049-L2051) `get_stock_and_account_balance`; [email_digest.py L737–737](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L737-L737) `EmailDigest.get_type_balance`; [email_digest.py L739–739](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L739-L739) `EmailDigest.get_type_balance`; [email_digest.py L501–501](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L501-L501) `EmailDigest.get_year_to_date_balance`; [email_digest.py L1075–1075](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L1075-L1075) `get_incomes_expenses_for_period`; [email_digest.py L1076–1076](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L1076-L1076) `get_incomes_expenses_for_period`; [email_digest.py L1085–1085](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L1085-L1085) `get_incomes_expenses_for_period`; [account_balance.py L72–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/account_balance/account_balance.py#L72-L81) `get_data`; [account_balance.py L89–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/account_balance/account_balance.py#L89-L91) `get_year_start_date`; [account.py L388–389](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L388-L389) `Account.validate_balance_must_be_debit_or_credit`; [account.py L768–774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L768-L774) `get_balance_after_merge`; [journal_entry.py L1440–1441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1440-L1441) `get_default_bank_cash_account`; [journal_entry.py L1821–1828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1821-L1828) `get_average_exchange_rate`; [utils.py L2045–2051](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2045-L2051) `get_stock_and_account_balance`

**Tests cited** `TestAccountBalance.test_income_balance_starts_at_fiscal_year`, `TestAccountBalance.test_year_start_resolved_per_company_without_company_filter`

---

<a id="e-acc-gl-183"></a>

### E-ACC-GL-183 · Balance cost center scope

`report` · trigger `called-by:get_balance_on via account.Account.validate_balance_must_be_debit_or_credit, account.get_balance_after_merge, bank_reconciliation_tool.get_account_balance, exchange_rate_revaluation.ExchangeRateRevaluation.make_jv_for_revaluation, exchange_rate_revaluation.ExchangeRateRevaluation.make_jv_for_zero_balance, journal_entry.get_average_exchange_rate, journal_entry.get_default_bank_cash_account, account_balance.get_data, bank_reconciliation_statement.execute, financial_ratios.avg_ratio_balance, utils.get_account_balances, utils.get_stock_and_account_balance, email_digest.EmailDigest.get_type_balance, email_digest.EmailDigest.get_year_to_date_balance, email_digest.get_incomes_expenses_for_period` · applies to GL Entry · confidence high

Only a Profit and Loss account activates the requested cost center restriction. Match a leaf exactly or include every center whose nested set is contained in the group including equal boundaries. No selected account means this restriction is ignored.

**Conditions**

- A cost center is supplied and the account report type is Profit and Loss.

**Edge cases**

- Account type or party alone cannot activate this restriction. The group test uses the ledger row’s center name and inclusive left and right bounds only. It neither requires leaf status nor adds a company test.

**Evidence** [utils.py L250–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L250-L267) `get_balance_on`; [utils.py L223–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L223-L224) `get_balance_on`; [utils.py L235–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L235-L236) `get_balance_on`

**Tests cited** `TestPaymentEntry.test_payment_entry_account_and_party_balance_with_cost_center`

---

<a id="e-acc-gl-184"></a>

### E-ACC-GL-184 · Balance account scope

`permission` · trigger `called-by:get_balance_on via account.Account.validate_balance_must_be_debit_or_credit, account.get_balance_after_merge, bank_reconciliation_tool.get_account_balance, exchange_rate_revaluation.ExchangeRateRevaluation.make_jv_for_revaluation, exchange_rate_revaluation.ExchangeRateRevaluation.make_jv_for_zero_balance, journal_entry.get_average_exchange_rate, journal_entry.get_default_bank_cash_account, account_balance.get_data, bank_reconciliation_statement.execute, financial_ratios.avg_ratio_balance, utils.get_account_balances, utils.get_stock_and_account_balance, email_digest.EmailDigest.get_type_balance, email_digest.EmailDigest.get_year_to_date_balance, email_digest.get_incomes_expenses_for_period` · applies to GL Entry · confidence high

Require account read access unless either the global or argument permission bypass is true. Restrict a leaf by exact name and a group by inclusive nested set containment. A group in company default currency forces company amounts. A supplied account classification further limits results to company leaf accounts of that type selected in tree order.

**Conditions**

- Read and tree checks require an account. Group conversion requires matching currencies. Classification filtering requires `account_type`.

**Refused when**

- Without a bypass, missing account read access prevents balance disclosure.

**Edge cases**

- Classification is an intersecting, unrestricted Account name lookup with exact company input even when missing. It requires leaf status, orders by ascending left bound and does not exclude disabled accounts. An empty result produces an empty SQL membership list with no protective return.
- No company or report-type restriction is inherent in the inclusive group test. The currency override uses the account’s own company. The argument bypass defaults off and stock comparison turns it on.

**Evidence** [utils.py L268–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L268-L301) `get_balance_on`; [utils.py L200–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L200-L214) `get_balance_on`; [database.py L845–847](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L845-L847) `Database`; [__init__.py L1426–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1426-L1429) `get_all`; [utils.py L2049–2051](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2049-L2051) `get_stock_and_account_balance`; [financial_ratios.py L395–400](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.py#L395-L400) `avg_ratio_balance`; [financial_ratios.py L401–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_ratios/financial_ratios.py#L401-L406) `avg_ratio_balance`

**Tests cited** `TestAccountBalance.test_account_restrictions_are_applied`

---

<a id="e-acc-gl-185"></a>

### E-ACC-GL-185 · Balance visibility and books

`permission` · trigger `called-by:get_balance_on via account.Account.validate_balance_must_be_debit_or_credit, account.get_balance_after_merge, bank_reconciliation_tool.get_account_balance, exchange_rate_revaluation.ExchangeRateRevaluation.make_jv_for_revaluation, exchange_rate_revaluation.ExchangeRateRevaluation.make_jv_for_zero_balance, journal_entry.get_average_exchange_rate, journal_entry.get_default_bank_cash_account, account_balance.get_data, bank_reconciliation_statement.execute, financial_ratios.avg_ratio_balance, utils.get_account_balances, utils.get_stock_and_account_balance, email_digest.EmailDigest.get_type_balance, email_digest.EmailDigest.get_year_to_date_balance, email_digest.get_incomes_expenses_for_period` · applies to GL Entry · confidence high

Only a complete party pair triggers party read permission and exact filtering. A supplied company restricts rows and supplies the default book. Always include null and empty books. Include a requested book and optionally the company's default. If requested append framework GL visibility conditions, adapting either quoted table prefix to the query alias and grouping the expression. No expression adds no restriction.

**Conditions**

- Party filtering requires both fields. Default book inclusion requires a resolved book and `include_default_fb_balances`. Row permissions require `apply_gl_entry_permissions`.

**Settings**

- Company `default_finance_book` supplies the optional additional book.

**Refused when**

- A complete party pair without read permission prevents balance lookup.

**Edge cases**

- A lone party field imposes no filter or permission check. Account permission bypass never suppresses party read.
- Both default-book inclusion and GL visibility filtering default off. A requested book and a populated default book can both participate, even if identical. With neither, only blank and null books qualify. [E-ACC-GL-453](/kb/rules/e-acc-gl-4/#e-acc-gl-453) governs the optional predicate.

**Evidence** [utils.py L303–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L303-L324) `get_balance_on`; [utils.py L346–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L346-L355) `get_gl_entry_match_conditions`; [utils.py L200–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L200-L214) `get_balance_on`; [account_balance.py L72–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/account_balance/account_balance.py#L72-L81) `get_data`; [reportview.py L1024–1032](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/reportview.py#L1024-L1032) `build_match_conditions`

**Tests cited** `TestAccountBalance.test_account_restrictions_are_applied`, `TestAccountBalance.test_gl_entry_match_conditions_use_alias_on_postgres`

**Audit** round 2 (before the re-read): faithful

---

<a id="e-acc-gl-186"></a>

### E-ACC-GL-186 · Balance sum

`calculation` · trigger `called-by:get_balance_on via account.Account.validate_balance_must_be_debit_or_credit, account.get_balance_after_merge, bank_reconciliation_tool.get_account_balance, exchange_rate_revaluation.ExchangeRateRevaluation.make_jv_for_revaluation, exchange_rate_revaluation.ExchangeRateRevaluation.make_jv_for_zero_balance, journal_entry.get_average_exchange_rate, journal_entry.get_default_bank_cash_account, account_balance.get_data, bank_reconciliation_statement.execute, financial_ratios.avg_ratio_balance, utils.get_account_balances, utils.get_stock_and_account_balance, email_digest.EmailDigest.get_type_balance, email_digest.EmailDigest.get_year_to_date_balance, email_digest.get_incomes_expenses_for_period` · applies to GL Entry · confidence high

Fill missing account, date, party type, party and cost center from the request. Resolve fiscal coverage first as in [E-ACC-GL-182](/kb/rules/e-acc-gl-2/#e-acc-gl-182). A missing year on or before today returns zero even without a selector. For a future miss retry today without company. Only then require an account, account classification or complete party pair to aggregate, otherwise return no value. Apply [E-ACC-GL-183](/kb/rules/e-acc-gl-2/#e-acc-gl-183) through [E-ACC-GL-185](/kb/rules/e-acc-gl-2/#e-acc-gl-185) to live rows. Use account currency by default, forcing company sides for a group whose stored currency matches its company default or when account currency is disabled. Use database rounding on each debit and each credit separately at [E-ACC-GL-224](/kb/rules/e-acc-gl-2/#e-acc-gl-224) precision. Convert a null result to zero.

**Conditions**

- A fiscal miss through today returns zero before the selector gate. Otherwise aggregation requires a truthy account, account type or both party fields after fallbacks.
- Account amounts are the default unless `in_account_currency` is falsy or the selected account is a group in its own company’s default currency.

**Settings**

- The global `currency_precision` is converted to an integer even if zero. Only null or empty selects the precision from `number_format`, defaulting to two decimals for absent or unknown formats.

**Refused when**

- Without a bypass, missing account read access prevents balance disclosure.
- A complete party pair without read permission prevents balance lookup.

**Edge cases**

- No selection after successful fiscal handling falls through to null. A selected population with a null aggregate returns floating zero. The query has no grouping by currency and leaves mixed currencies unconverted.

**Formula**

Balance equals the sum of individually database-rounded debit amounts minus the sum of individually database-rounded credits, with identical precision for both.

**Evidence** [utils.py L200–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L200-L214) `get_balance_on`; [utils.py L325–343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L325-L343) `get_balance_on`; [utils.py L215–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L215-L248) `get_balance_on`; [utils.py L250–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L250-L301) `get_balance_on`; [utils.py L303–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L303-L324) `get_balance_on`; [utils.py L1328–1334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1328-L1334) `get_currency_precision`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [deprecation_dumpster.py L997–1008](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/deprecation_dumpster.py#L997-L1008) `get_number_format_info`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

**Tests cited** `TestPaymentEntry.test_payment_entry_account_and_party_balance_with_cost_center`

**Audit** round 1 (before the re-read): inaccurate, then corrected

---

<a id="e-acc-gl-187"></a>

### E-ACC-GL-187 · Entry counting population

`report` · trigger `called-by:get_count_on via email_digest.EmailDigest.get_type_balance, email_digest.EmailDigest.get_year_to_date_balance, email_digest.get_count_for_period` · applies to GL Entry · confidence high

Consider uncancelled rows through the supplied date inclusive. Without a date use today for fiscal lookup without limiting the outer rows. On a fiscal miss return zero through today or use today's year for a future request. Require account read unless globally bypassed. Include an exact leaf or an inclusive group subtree. Profit and Loss additionally starts at fiscal year start and excludes Period Closing Voucher. Without an account the function falls through with no result after the fiscal check. The future-date fallback does not change the upper bound.

**Conditions**

- Fiscal lookup precedes account loading and has no company restriction. The first attempt is silent and the future retry uses today with display enabled.
- A truthy account is required after fiscal resolution. Only Profit and Loss applies the year floor and closing exclusion.

**Refused when**

- An account without read access is refused unless `ignore_account_permission` is set.
- If a future date lacks a year and today is also uncovered without company scope, the retry displays the date problem and raises `FiscalYearError`.

**Edge cases**

- The outer query has no submission, party, finance book or company condition. Rows are counted separately even for the same voucher. An empty result for a selected account returns zero.
- Year-to-date digests iterate company leaf accounts of the selected root. Type balances use company leaves of the requested type, optionally limited by root. Period counts compare end and prior boundaries under [E-ACC-GL-454](/kb/rules/e-acc-gl-4/#e-acc-gl-454).

**Evidence** [utils.py L358–407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L358-L407) `get_count_on`; [utils.py L409–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L409-L441) `get_count_on`; [utils.py L66–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L66-L75) `get_fiscal_year`; [utils.py L132–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L132-L144) `get_fiscal_years`; [email_digest.py L493–502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L493-L502) `EmailDigest.get_year_to_date_balance`; [email_digest.py L712–739](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L712-L739) `EmailDigest.get_type_balance`; [email_digest.py L797–806](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L797-L806) `EmailDigest.get_root_type_accounts`; [email_digest.py L1091–1108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L1091-L1108) `get_count_for_period`

**Tests cited** `TestEmailDigest.test_dates_before_first_fiscal_year_have_zero_income_and_count`

---

<a id="e-acc-gl-188"></a>

### E-ACC-GL-188 · Open-item counts

`calculation` · trigger `called-by:get_count_on via email_digest.EmailDigest.get_type_balance, email_digest.EmailDigest.get_year_to_date_balance, email_digest.get_count_for_period` · applies to GL Entry · confidence high

Count every selected GL row for ordinary fields. For `invoiced_amount` the primary side is debit and for `payables` it is credit, both in company currency. Qualify a row with a falsy opposing number, an order target of either sales or purchase type, or a self-reference by number with positive primary side. For each qualifying row sum opposite less primary on other GL rows against the outer row’s own voucher number for the same party name. Count the candidate once only if the absolute unpaid difference strictly exceeds tolerance.

**Conditions**

- Use the outer population in [E-ACC-GL-187](/kb/rules/e-acc-gl-2/#e-acc-gl-187). Only self-reference as the sole qualifying route requires a positive primary amount.
- The inner rows require a different row name, equal party and opposing number, `docstatus` below two and posting through the supplied date or today if missing.

**Settings**

- Use global `currency_precision` or the decimal count from `number_format` when unset. A falsy resolved precision, including zero, uses two here.

**Edge cases**

- No explicit rounding precedes the threshold comparison. Equality fails and an overpayment beyond tolerance counts. Missing end date leaves the outer rows open to future postings.

**Porting notes**

- Each eligible candidate requires its own payment query with no account, company, party type, voucher type or cancellation filter.

**Formula**

Residual = floating primary − floating opposite − sum of opposite less primary on matching rows. A null payment sum is zero. Count when absolute residual &gt; 0.1 / 10^(currency precision or 2).

**Evidence** [utils.py L358–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L358-L365) `get_count_on`; [utils.py L399–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L399-L441) `get_count_on`; [utils.py L1328–1334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1328-L1334) `get_currency_precision`; [deprecation_dumpster.py L997–1008](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/deprecation_dumpster.py#L997-L1008) `get_number_format_info`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [email_digest.py L522–534](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L522-L534) `EmailDigest`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-gl-189"></a>

### E-ACC-GL-189 · Authorize and create an account tree node

`permission` · trigger `api:erpnext.accounts.utils.add_ac` · applies to Account · confidence high

The account creation endpoint uses the request data when the supplied arguments are empty. It removes `ignore_permissions`, checks Account creation permission and forces the document type to Account before tree normalization under [E-ACC-GL-316](/kb/rules/e-acc-gl-3/#e-acc-gl-316). A caller cannot select a different tree. The endpoint applies the normalized values to a new Account, falls back to the generic parent if `parent_account` is empty, clears `old_parent` and sets `freeze_account` to No. A root request clears the parent and enables `ignore_mandatory`. The endpoint inserts the document and returns its name on success.

**Conditions**

- A falsy argument selects the request data. Account creation permission is required before normalization.
- The `is_root` key must be present even for a child. Only a nonzero integer conversion of the normalized root value activates the root overrides.

**Steps**

1. Remove the permission bypass and check creation rights before forcing the type.
2. Normalize the tree input and apply it to a new Account.
3. Apply the parent fallback and fixed defaults, then the root overrides if applicable.
4. Insert the record and return its name.

**Refused when**

- If the caller lacks Account creation rights, the endpoint denies creation before normalizing the tree input.
- If the root key is absent, normalization stops with a missing-key error.

**Edge cases**

- A nonroot request retains the resulting parent and receives no root-specific mandatory bypass.

**Porting notes**

- The mandatory flag is separate from controller validation. Account naming and controller checks are described in [E-ACC-STRUCT-003](/kb/rules/e-acc-struct-1/#e-acc-struct-003) and [E-ACC-STRUCT-004](/kb/rules/e-acc-struct-1/#e-acc-struct-004).

**Evidence** [utils.py L444–471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L444-L471) `add_ac`; [treeview.py L83–98](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/treeview.py#L83-L98) `make_tree_args`; [account.py L108–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L108-L111) `Account.autoname`; [account.py L113–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L113-L129) `Account.validate`; [document.py L725–750](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L725-L750) `Document.insert`; [document.py L1745–1757](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1745-L1757) `Document.run_before_save_methods`

---

<a id="e-acc-gl-190"></a>

### E-ACC-GL-190 · Create a cost center tree node

`integration` · trigger `api:erpnext.accounts.utils.add_cc` · applies to Cost Center · confidence high

The endpoint uses the supplied arguments or, if they are empty, the current request data. It forces the type to Cost Center before applying the tree normalization in [E-ACC-GL-316](/kb/rules/e-acc-gl-3/#e-acc-gl-316). If the normalized parent (`parent_cost_center`) equals the company, it appends a space, hyphen, space and the cached company abbreviation (`abbr`) to the parent. After applying these values to a new Cost Center, it uses the generic parent if the specific parent is empty, clears `old_parent`, inserts the document and returns its name.

**Conditions**

- A falsy argument selects the request data. Tree normalization requires the `is_root` key even for a child.
- Only exact equality of the normalized parent and company triggers the suffix. The generic fallback requires an empty parent after assignment.
- Normal insertion requires permission to create a Cost Center.

**Refused when**

- If the root key is missing, normalization stops with a missing-key error.
- The normal insertion permission check denies creation when the caller lacks Cost Center create access.

**Edge cases**

- This endpoint does not clear the parent or enable a mandatory bypass in response to the root flag.

**Porting notes**

- The framework checks create permission during normal insertion. Controller naming and parent checks are described in [E-ACC-STRUCT-132](/kb/rules/e-acc-struct-2/#e-acc-struct-132) and [E-ACC-STRUCT-134](/kb/rules/e-acc-struct-2/#e-acc-struct-134).

**Evidence** [utils.py L474–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L474-L497) `add_cc`; [treeview.py L83–98](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/treeview.py#L83-L98) `make_tree_args`; [cost_center.py L33–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.py#L33-L36) `CostCenter.autoname`; [cost_center.py L38–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.py#L38-L41) `CostCenter.validate`; [document.py L725–750](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L725-L750) `Document.insert`; [document.py L1745–1757](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1745-L1757) `Document.run_before_save_methods`

---

<a id="e-acc-gl-191"></a>

### E-ACC-GL-191 · Reconciliation groups

`state` · trigger `called-by:reconcile_against_document` · applies to Payment Entry, Journal Entry · confidence high

Group input in encounter order by source type and number. Load each document and set the request party-validation bypass. Check each advance for changes before validating allocation and deriving dimensions. Save the group with permissions bypassed. After ledger processing refresh each new target by account and party with schedule updates enabled, then clear the bypass.

**Conditions**

- A source group exists. Each row must pass both checks before reference changes.

**Steps**

1. Group and load the source.
2. Validate and change references, then save.
3. Refresh newly linked targets after ledger changes.

**Porting notes**

- The flag reset is not protected by a finalization block.

**Evidence** [utils.py L511–535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L511-L535) `reconcile_against_document`; [utils.py L557–557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L557-L557) `reconcile_against_document`; [utils.py L572–582](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L572-L582) `reconcile_against_document`

---

<a id="e-acc-gl-192"></a>

### E-ACC-GL-192 · Reconciliation dimensions and reference handling

`defaulting` · trigger `called-by:reconcile_against_document` · applies to Payment Entry, Journal Entry · confidence high

Keep only truthy values of supplied active dimension fields, returning an empty map without a row or dimensions. Journals save each reference immediately, record its new name on the input and request gain or loss processing. Other sources use the payment updater without an immediate save and collect the new rows. Subtract allocation from a truthy returned outstanding only when input outstanding is null.

**Conditions**

- Source type selects the updater. For payments propagate `skip_ref_details_update_for_pe`. The extra deduction needs a nonzero returned outstanding and null input outstanding.

**Evidence** [utils.py L500–508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L500-L508) `_build_dimensions_dict_for_exc_gain_loss`; [utils.py L535–555](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L535-L555) `reconcile_against_document`

---

<a id="e-acc-gl-193"></a>

### E-ACC-GL-193 · Reconciliation ledger replacement

`posting` · trigger `called-by:reconcile_against_document` · applies to Payment Entry, Journal Entry · confidence high

For Payment Entry with separate party advances, build advance GL entries individually for collected references. Otherwise delete ordinary and advance payment rows of the source, rebuild its GL map, check the debit-credit difference and create payment rows as an advance adjustment without immediate outstanding updates. This branch does not replace the general ledger rows.

**Conditions**

- The dedicated path requires Payment Entry and `book_advance_payments_in_separate_party_account`. Every other source follows replacement.

**Steps**

1. Save the updated source with permission checks bypassed.
2. For separate advances post each collected reference. Otherwise remove the two payment projections and rebuild from the checked map.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | rebuilt debit-side exposure | rebuilt credit-side exposure | source GL amounts after balance checks | Unlinking changes references and rebuilds applicable advances. |

**Evidence** [utils.py L557–571](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L557-L571) `reconcile_against_document`; [utils.py L1868–1870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1868-L1870) `_delete_pl_entries`; [utils.py L1873–1875](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1873-L1875) `_delete_adv_pl_entries`; [utils.py L1060–1064](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1060-L1064) `unlink_ref_doc_from_payment_entries`; [utils.py L1277–1283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1277-L1283) `repost_advance_payment_ledger`

---

<a id="e-acc-gl-194"></a>

### E-ACC-GL-194 · Journal freshness

`validation` · trigger `called-by:reconcile_against_document` · applies to Payment Entry, Journal Entry · confidence high

Default a falsy unreconciled amount to the unadjusted amount. For Journal Entry require a submitted parent and exact child matching voucher, detail, account and party pair. Accept a null or blank reference type or a Sales Order or Purchase Order. The selected amount column is not compared to the supplied amount.

**Conditions**

- The source is a Journal Entry. A valid match needs the submitted parent, the specified account row, matching account and party pair, and an empty or order reference type.

**Refused when**

- A missing match blocks reconciliation and instructs the user to reload the changed payment.

**Evidence** [utils.py L585–616](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L585-L616) `check_if_advance_entry_modified`; [utils.py L651–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L651-L654) `check_if_advance_entry_modified`

---

<a id="e-acc-gl-195"></a>

### E-ACC-GL-195 · Payment freshness

`validation` · trigger `called-by:reconcile_against_document` · applies to Payment Entry, Journal Entry · confidence high

For nonjournal sources require a submitted Payment Entry matching name and party pair. Default falsy unreconciled amount from unadjusted amount. With a detail identifier require that exact child, a blank, Sales Order, Purchase Order or Employee Advance reference type and exact allocation equality. Without a detail compare the unallocated and unreconciled amounts after database rounding at Payment Entry unallocated precision.

**Conditions**

- The source is not Journal Entry. A detail switches exact child checking on, otherwise the parent amount is checked.

**Refused when**

- A missing or changed match stops reconciliation and directs the user to retrieve payment data again.

**Evidence** [utils.py L591–596](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L591-L596) `check_if_advance_entry_modified`; [utils.py L618–654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L618-L654) `check_if_advance_entry_modified`

---

<a id="e-acc-gl-196"></a>

### E-ACC-GL-196 · Negative allocation

`validation` · trigger `called-by:reconcile_against_document` · applies to Payment Entry, Journal Entry · confidence high

Reject any allocation below zero before rounding. An exact zero passes this sign test.

**Conditions**

- The raw `allocated_amount` is negative.

**Refused when**

- A negative proposal is refused because allocations must be nonnegative.

**Evidence** [utils.py L657–660](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L657-L660) `validate_allocated_amount`

---

<a id="e-acc-gl-197"></a>

### E-ACC-GL-197 · Allocation ceiling

`validation` · trigger `called-by:reconcile_against_document` · applies to Payment Entry, Journal Entry · confidence high

Compare both allocation and unadjusted balance rounded to the supplied precision or, if falsy, system currency precision. Equality passes. A raw negative allocation is checked first.

**Conditions**

- The proposal is nonnegative and its rounded value exceeds the rounded available amount.

**Settings**

- System Settings `currency_precision` supplies fallback precision.

**Refused when**

- An excess allocation is refused because it exceeds the unadjusted amount.

**Evidence** [utils.py L657–659](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L657-L659) `validate_allocated_amount`; [utils.py L661–662](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L661-L662) `validate_allocated_amount`

---

<a id="e-acc-gl-198"></a>

### E-ACC-GL-198 · Journal side correction

`state` · trigger `called-by:reconcile_against_document` · applies to Journal Entry · confidence high

Select the first account row with the requested detail name. If the opposite account currency side is populated, switch the requested side to that field and negate both allocated and unadjusted input amounts. Otherwise keep the supplied direction. Choose the corresponding company side and its row precision.

**Conditions**

- The opposite account amount is truthy for a switch. The opposite of account credit is account debit and vice versa.

**Evidence** [utils.py L665–684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L665-L684) `update_reference_in_journal_entry`

---

<a id="e-acc-gl-199"></a>

### E-ACC-GL-199 · Journal split

`calculation` · trigger `called-by:reconcile_against_document` · applies to Journal Entry · confidence high

Compare unadjusted less allocated in account currency without precision rounding. For a partial split leave that difference on the original row, and subtract the rounded converted allocation from its original company amount at company field precision. For an exact match remove the old row and reuse its entire company amount. Append the replacement at position −1 for a split or old index minus one for full replacement. Position minus one means append at the end. An explicit insertion index renumbers all children from one. The converted amount uses a float rate, so a missing rate contributes zero.

**Conditions**

- A nonzero raw difference selects partial splitting. Zero selects replacement.

**Formula**

Partial allocated base = round(allocated × exchange rate, company side precision). Remaining base = round(original base − allocated base, same precision).

**Evidence** [utils.py L681–702](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L681-L702) `update_reference_in_journal_entry`; [document.py L2488–2522](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2488-L2522) `Document.append`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-gl-200"></a>

### E-ACC-GL-200 · Journal reference row

`state` · trigger `called-by:reconcile_against_document` · applies to Journal Entry · confidence high

Copy all value-bearing account fields to the new row. Set the chosen account and company sides to the allocation pair, zero both opposite fields, set target type and name, stringify opposing account and advance marker and mark the row submitted. Preserve the original reference as the advance voucher only for recognized advance types. Bypass post-submit validation and reconciliation reposting. Save ignoring permissions unless suppressed and return the row. The advance registry combines receivable and payable hooks, including Sales Order and Purchase Order.

**Conditions**

- Advance fields require a recognized original reference type. Saving requires false `do_not_save`.

**Evidence** [utils.py L701–739](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L701-L739) `update_reference_in_journal_entry`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`

---

<a id="e-acc-gl-201"></a>

### E-ACC-GL-201 · Build payment reference

`state` · trigger `called-by:reconcile_against_document via nonreturn invoice advances (excluding point-of-sale sales) or manual and background Payment Reconciliation` · applies to Payment Entry · confidence high

Append a submitted reference at one above the highest index, starting at one. Include target type and name, grand total, outstanding, allocation, exchange gain or loss, account and dimensions. Use the input exchange rate if `difference_amount` is non-null, including zero, otherwise ask the payment for its rate. Populate reconciliation date only for separately booked advances. The payment rate is the source rate for Receive and the target rate otherwise. Effective dates follow [E-ACC-GL-204](/kb/rules/e-acc-gl-2/#e-acc-gl-204). Group reconciliation takes this path for nonjournal sources after the freshness and allocation checks in [E-ACC-GL-195](/kb/rules/e-acc-gl-2/#e-acc-gl-195) through [E-ACC-GL-197](/kb/rules/e-acc-gl-2/#e-acc-gl-197). Invoice advances supply `exchange_gain_loss` and omit the selector `difference_amount`, so the initial rate falls back to the payment rate.

**Conditions**

- The supplied rate requires a non-null difference. The date requires `book_advance_payments_in_separate_party_account`.
- Invoice advances require a positive allocation. The reconciliation tool requires an invoice number and a truthy allocation and routes invoice credit and debit notes separately.
- Purchase Invoice submission excludes returns. Sales Invoice submission also excludes documents whose point-of-sale flag converts to one.

**Evidence** [utils.py L742–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L742-L767) `update_reference_in_payment_entry`; [utils.py L775–778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L775-L778) `update_reference_in_payment_entry`; [utils.py L787–791](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L787-L791) `update_reference_in_payment_entry`; [payment_entry.py L1960–1961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1960-L1961) `PaymentEntry.get_exchange_rate`; [utils.py L527–551](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L527-L551) `reconcile_against_document`; [accounts_controller.py L2324–2390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2324-L2390) `AccountsController.update_against_document_in_jv`; [payment_reconciliation.py L573–597](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_reconciliation/payment_reconciliation.py#L573-L597) `PaymentReconciliation.reconcile_allocations`; [process_payment_reconciliation.py L410–429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L410-L429) `reconcile`; [sales_invoice.py L626–627](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L626-L627) `SalesInvoice.on_submit`; [purchase_invoice.py L998–999](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L998-L999) `PurchaseInvoice.on_submit`

**Tests cited** `TestPaymentReconciliation.test_split_order_advance_with_fractional_amounts`, `TestUtils.test_update_reference_in_payment_entry`

---

<a id="e-acc-gl-202"></a>

### E-ACC-GL-202 · Consume payment reference

`calculation` · trigger `called-by:reconcile_against_document via nonreturn invoice advances (excluding point-of-sale sales) or manual and background Payment Reconciliation` · applies to Payment Entry · confidence high

When a detail is identified, reduce its existing allocation by the new amount at the reference allocation precision before appending the new row. If the old reference is an advance type, copy its identity and payment request onto the new row. Without a detail there is no reduction or request transfer. The advance registry combines receivable and payable hooks, including Sales Order and Purchase Order. The split uses the first matching child name. A zero remainder is valid and the cleanup in [E-ACC-GL-350](/kb/rules/e-acc-gl-3/#e-acc-gl-350) removes that child. With HRMS installed, the payable registry also includes Leave Encashment, Gratuity and Employee Advance.

**Conditions**

- A detail name exists. The rounded remainder must be nonnegative. Transfer requires an advance reference.

**Refused when**

- A negative rounded remainder prevents allocation and reports the row, target, attempted and available amounts in party account currency.

**Edge cases**

- A supplied detail with no matching child fails at first-row selection. No fallback row is created.

**Formula**

Remaining = round(existing allocation − float of new allocation, reference precision).

**Evidence** [utils.py L769–785](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L769-L785) `update_reference_in_payment_entry`; [utils.py L832–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L832-L846) `get_remaining_reference_amount`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`; [hooks.py L288–288](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hooks.py#L288-L288) `<module>`

**Tests cited** `TestPaymentReconciliation.test_split_order_advance_with_fractional_amounts`, `TestPaymentRequest.test_unlink_advance_request_reverses_separate_account`

---

<a id="e-acc-gl-203"></a>

### E-ACC-GL-203 · Recalculate reconciled payment

`state` · trigger `called-by:reconcile_against_document via nonreturn invoice advances (excluding point-of-sale sales) or manual and background Payment Reconciliation` · applies to Payment Entry · confidence high

Bypass the restriction on updating submitted fields, remove unallocated references, initialize the party account field and fill defaults. Unless reference refresh is suppressed, refresh only this target and pass a supplied truthy rate for Journal Entry. Recalculate amounts and request an exchange journal using difference date, account, new reference index and dimensions. Suppress reconciliation reposting, optionally save without permissions and return the reference. Refresh skips zero or otherwise falsy allocations and nonmatching references. Read the target and substitute a supplied journal rate before field selection. A truthy existing exchange difference protects every field on a nondraft outside submission, even the rate. Otherwise replace the rate and fill only falsy fields because force is off. For existing payments during submit or cancel persist nonempty changes on the child, otherwise apply them in memory. See [E-ACC-GL-350](/kb/rules/e-acc-gl-3/#e-acc-gl-350) through [E-ACC-GL-357](/kb/rules/e-acc-gl-3/#e-acc-gl-357) for defaults, recalculation and journal effects. The refresh applies to every matching allocation, including older rows. The background process skips it for the whole batch if any allocation has unequal reference and invoice account currencies. Each currency comes from one unordered receivable or payable GL account for that voucher type and number without a cancellation filter, or null when absent. HRMS changes field selection as described in [E-ACC-GL-455](/kb/rules/e-acc-gl-4/#e-acc-gl-455). The repost bypass makes the after-submit update hook exit before comparing references, taxes or deductions.

**Conditions**

- Refresh requires false `skip_ref_details_update_for_pe`. Rate override requires Journal Entry and a truthy rate. Save requires false `do_not_save`.
- Refresh requires a truthy allocation on the specified target. A nondraft with an exchange difference skips updates outside submission. Immediate writes require changes, an existing document and submit or cancel.
- The background comparison treats two absent currencies as equal and one absent currency as a mismatch.

**Steps**

1. Remove unallocated rows and restore defaults.
2. Refresh the target unless skipped and then recalculate amounts.
3. Run exchange processing and set the repost bypass before any requested save.

**Refused when**

- Missing read permission on the referenced document stops the detail lookup.

**Porting notes**

- Group reconciliation suppresses the immediate payment save and saves the entire source after processing its rows.
- The change guard protects the refreshed fields only. [E-ACC-GL-353](/kb/rules/e-acc-gl-3/#e-acc-gl-353) can subsequently recalculate an ordinary reference’s exchange difference.

**Evidence** [utils.py L793–829](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L793-L829) `update_reference_in_payment_entry`; [payment_entry.py L675–723](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L675-L723) `PaymentEntry.set_missing_ref_details`; [payment_entry.py L1417–1425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1417-L1425) `PaymentEntry.clear_unallocated_reference_document_rows`; [payment_entry.py L3081–3083](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3081-L3083) `get_reference_details`; [utils.py L545–557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L545-L557) `reconcile_against_document`; [process_payment_reconciliation.py L410–429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L410-L429) `reconcile`; [process_payment_reconciliation.py L517–545](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_payment_reconciliation/process_payment_reconciliation.py#L517-L545) `check_multi_currency`; [payment_entry.py L287–298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L287-L298) `PaymentEntry.on_update_after_submit`

**Tests cited** `TestPaymentReconciliation.test_split_order_advance_with_fractional_amounts`, `TestUtils.test_update_reference_in_payment_entry`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-acc-gl-204"></a>

### E-ACC-GL-204 · Effective date of reconciliation

`defaulting` · trigger `called-by:update_reference_in_payment_entry and PaymentEntry.add_advance_gl_for_reference during posting, reposting or partial reversal` · applies to Payment Entry · confidence high

Use the payment posting date by default and for Advance Payment Date. For Oldest Of Invoice Or Advance read transaction date on sales or purchase orders and posting date otherwise, then replace any earlier target date with the payment date. Despite the option name this yields the later date. Reconciliation Date uses today. The schema defaults to Oldest Of Invoice Or Advance. A blank or unknown runtime option retains the payment date. For a missing target date, comparison uses today but the returned target can still be empty unless replaced by the payment date. For separately booked advances, a new reference receives the computed date. When generating the advance lines for an invoice, journal or payment, use its stored date if truthy. Otherwise recompute it and write `reconcile_effect_on` directly to the reference, including during cancellation.

**Conditions**

- The company option selects the branch and order targets change the date field.
- Only separate advance booking calls this on insertion. The fallback requires a supported reference without an effective date.

**Settings**

- Company `reconciliation_takes_effect_on` chooses the effective date.

**Evidence** [utils.py L849–869](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L849-L869) `get_reconciliation_effect_date`; [company.json L971–977](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L971-L977) `<module>`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`; [utils.py L762–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L762-L767) `update_reference_in_payment_entry`; [payment_entry.py L1672–1682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1672-L1682) `PaymentEntry.make_advance_gl_entries`; [payment_entry.py L1684–1700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1684-L1700) `PaymentEntry.add_advance_gl_entries`; [payment_entry.py L1722–1740](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1722-L1740) `PaymentEntry.add_advance_gl_for_reference`

**Tests cited** `TestPaymentReconciliation.test_advance_payment_reconciliation_date`, `TestPaymentReconciliation.test_advance_payment_reconciliation_date_for_older_date`

---

<a id="e-acc-gl-205"></a>

### E-ACC-GL-205 · System exchange journal lookup

`report` · trigger `called-by:cancel_exchange_gain_loss_journal, delete_exchange_gain_loss_journal and UnreconcilePayment.get_legacy_return_exchange_journals` · applies to Journal Entry, Sales Invoice, Purchase Invoice, Payment Entry · confidence high

Find parent names of journal account rows with matching reference type, name and requested status. Return only parents at that same status marked system-generated with Exchange Gain Or Loss classification. No matching children yields an empty list. Both reads bypass list permissions and fetch all matches without explicit ordering. Cancellation and legacy return matching request submitted records, while deletion requests cancelled records.

**Conditions**

- Reference identity and status match on the child and parent status, system flag and classification all qualify.

**Evidence** [utils.py L922–946](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L922-L946) `get_linked_exchange_gain_loss_journal`; [utils.py L878–881](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L878-L881) `cancel_exchange_gain_loss_journal`; [utils.py L903–906](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L903-L906) `delete_exchange_gain_loss_journal`; [unreconcile_payment.py L175–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L175-L180) `UnreconcilePayment.get_legacy_return_exchange_journals`; [database.py L846–847](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L846-L847) `Database.get_all`; [__init__.py L1407–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1407-L1429) `get_all`

**Tests cited** `TestPaymentEntry.test_delete_linked_exchange_gain_loss_journal`, `TestAccountsController.test_31_unreconcile_return_exchange_journal`

---

<a id="e-acc-gl-206"></a>

### E-ACC-GL-206 · Cancel exchange journals

`state` · trigger `on_cancel, on_submit of Unreconcile Payment, called-by:PaymentEntry.make_gl_entries, JournalEntry.make_gl_entries and StockController.make_gl_entries_on_cancel` · applies to Journal Entry, Sales Invoice, Purchase Invoice, Payment Entry · confidence high

For Sales Invoice, Purchase Invoice, Payment Entry or Journal Entry load each linked submitted exchange journal. When both extra reference fields are supplied cancel only journals with exactly two account reference pairs containing both parent and extra target. Otherwise cancel all matches. Unsupported parents do nothing. Only system-generated Exchange Gain Or Loss parents qualify. Both the matching account child and parent must have status 1. Transaction cancellation calls this before optional unlinking, independently of the unlink switch. Unreconcile Payment submission supplies the second pair after unlinking each allocation. Payment GL cancellation also requests cleanup, as does journal GL cancellation with a nonempty map. Stock cancellation requests it before checking for GL rows unless called from reposting.

**Conditions**

- The parent type qualifies and the requested journal status is 1. Complete extra references require both pairs and exactly two rows.
- Both parent and matching child are submitted and the journal is system-generated. Unreconciliation supplies a complete source pair.
- The GL paths require cancellation, a nonempty map on the journal path and a false repost flag on the stock path.

**Evidence** [utils.py L872–894](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L872-L894) `cancel_exchange_gain_loss_journal`; [utils.py L922–946](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L922-L946) `get_linked_exchange_gain_loss_journal`; [accounts_controller.py L2422–2430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2422-L2430) `AccountsController.on_cancel`; [unreconcile_payment.py L96–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L96-L102) `UnreconcilePayment.on_submit`; [payment_entry.py L1532–1544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1532-L1544) `PaymentEntry.make_gl_entries`; [journal_entry.py L1265–1275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1265-L1275) `JournalEntry.make_gl_entries`; [stock_controller.py L1988–1996](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/stock_controller.py#L1988-L1996) `StockController.make_gl_entries_on_cancel`

**Tests cited** `TestPaymentEntry.test_delete_linked_exchange_gain_loss_journal`, `TestAccountsController.test_31_unreconcile_return_exchange_journal`, `TestUnreconcilePayment.test_04_unreconciliation_on_multi_currency_invoice`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-acc-gl-207"></a>

### E-ACC-GL-207 · Delete exchange journals

`state` · trigger `on_trash` · applies to Journal Entry, Sales Invoice, Purchase Invoice, Payment Entry · confidence high

For Sales Invoice, Purchase Invoice, Payment Entry or Journal Entry consider only linked cancelled exchange journals. Delete every match unless both extra reference fields are provided. Then delete only journals with exactly two account references containing both requested pairs. Other parents are ignored. On trash first reject a cancelled transaction under immutable accounting. The cleanup call requires Accounts Settings `delete_linked_ledger_entries`. Only system-generated Exchange Gain Or Loss journals with both the parent and matching reference child at status 2 qualify.

**Conditions**

- The parent type qualifies and requested status is 2. Complete extra references require both pairs and exactly two rows.
- The transaction passes the immutable restriction, linked deletion is enabled and the matching child and generated journal are both cancelled.

**Settings**

- Accounts Settings `delete_linked_ledger_entries` and `enable_immutable_ledger` both default off.

**Refused when**

- A cancelled transaction cannot be deleted under immutable accounting and the user is told which setting blocks removal.

**Edge cases**

- The trash caller supplies only the parent. A partial extra identity also leaves deletion unrestricted within the matching journals.

**Evidence** [utils.py L897–919](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L897-L919) `delete_exchange_gain_loss_journal`; [utils.py L922–946](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L922-L946) `get_linked_exchange_gain_loss_journal`; [utils.py L2944–2945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2944-L2945) `is_immutable_ledger_enabled`; [accounts_controller.py L604–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L604-L620) `AccountsController.on_trash`; [accounts_settings.json L269–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L269-L274) `<module>`; [accounts_settings.json L484–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L484-L490) `<module>`

**Tests cited** `TestPaymentEntry.test_delete_linked_exchange_gain_loss_journal`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-acc-gl-208"></a>

### E-ACC-GL-208 · Common party cancellation

`state` · trigger `on_cancel` · applies to Sales Invoice, Purchase Invoice · confidence high

For a sales or purchase invoice with common accounting enabled and a common party link, take one submitted journal account row referencing the invoice. Cancel its parent only if the parent is submitted and system-generated. Missing links or an unsuitable first parent end processing without searching further. The feature defaults off. Match Party Link by secondary role and secondary party using the invoice customer or supplier. The primary pair need only resolve, and the journal lookup has no voucher subtype condition.

**Conditions**

- The invoice has a common party link, the feature is enabled and the selected submitted row has a submitted generated parent.

**Settings**

- Accounts Settings `enable_common_party_accounting` enables this cancellation.

**Evidence** [utils.py L949–986](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L949-L986) `cancel_common_party_journal`; [accounts_controller.py L3462–3469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3462-L3469) `AccountsController.get_common_party_link`; [accounts_controller.py L2972–2993](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2972-L2993) `AccountsController.get_party`; [accounts_settings.json L320–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L320-L325) `<module>`

---

<a id="e-acc-gl-209"></a>

### E-ACC-GL-209 · Unlink sequence

`state` · trigger `on_cancel of invoices, payments, journals, orders and HRMS Expense Claim, on_submit of Unreconcile Payment` · applies to Payment Entry, Journal Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order, Expense Claim · confidence high

Remove journal links before payment links, then repair accounting ledgers and finally clean the invoice advance section. Pass the same document identity and optional payment name through the sequence. Cancellation gates are [E-ACC-GL-311](/kb/rules/e-acc-gl-3/#e-acc-gl-311) and [E-ACC-GL-312](/kb/rules/e-acc-gl-3/#e-acc-gl-312). Unreconcile Payment submission also calls this sequence for each allocation with the source voucher number, then requests paired exchange cancellation and outstanding refresh including terms. HRMS Expense Claim cancellation calls the full sequence after updating the claim even without a payable account. Unreconciliation checks legacy returns first under [E-ACC-GL-458](/kb/rules/e-acc-gl-4/#e-acc-gl-458) and marks each allocation `unlinked` after the outstanding refresh. Its payment filter is the source number, with no source type argument.

**Conditions**

- The invoice or order switches in [E-ACC-GL-311](/kb/rules/e-acc-gl-3/#e-acc-gl-311) and [E-ACC-GL-312](/kb/rules/e-acc-gl-3/#e-acc-gl-312) govern Accounts Controller cancellation. Expense Claim calls directly. Unreconcile Payment processes each selected row after [E-ACC-GL-457](/kb/rules/e-acc-gl-4/#e-acc-gl-457).
- Unreconciliation passes the source voucher number on each iteration. The cancellation callers supply no payment name.

**Steps**

1. Remove journal references and then payment references.
2. Update ledger links before deleting matching invoice advances.
3. On unreconciliation request paired exchange cancellation, refresh outstanding for the allocation account and party with schedule updates enabled, then mark the allocation unlinked.

**Evidence** [utils.py L1060–1064](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1060-L1064) `unlink_ref_doc_from_payment_entries`; [unreconcile_payment.py L96–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L96-L111) `UnreconcilePayment.on_submit`; [accounts_controller.py L2422–2438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2422-L2438) `AccountsController.on_cancel`; [expense_claim.py L210–225](https://github.com/frappe/hrms/blob/e1cfb4c16c6370ef857a32c7898effe4c5387c2d/hrms/hr/doctype/expense_claim/expense_claim.py#L210-L225) `ExpenseClaim.on_cancel`; [unreconcile_payment.py L96–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L96-L114) `UnreconcilePayment.on_submit`

**Tests cited** `TestPaymentLedgerEntry.test_multi_payment_unlink_on_invoice_cancellation`, `TestPaymentLedgerEntry.test_multi_je_unlink_on_invoice_cancellation`, `TestPaymentLedgerEntry.test_advance_payment_unlink_on_order_cancellation`, `TestUnreconcilePayment.test_02_unreconcile_one_payment_among_multi_payments`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-gl-210"></a>

### E-ACC-GL-210 · Remove journal links

`state` · trigger `called-by:unlink_ref_doc_from_payment_entries on cancellation or Unreconcile Payment submission (E-ACC-GL-209)` · applies to Payment Entry, Journal Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order, Expense Claim · confidence high

Find journal account parents referencing this type and number with child status below 2. Flatten the results and optionally keep only the specified parent. If any remain, clear ordinary and advance reference pairs for this target, restricting by parent only when requested. Stamp modification time and user and announce unlinked journal names. The initial read has no parent status filter, ordering, limit or deduplication. Names can repeat in the notification. If no eligible parent survives, neither update nor notification runs.

**Conditions**

- At least one matching noncancelled child remains after optional parent filtering.

**Edge cases**

- The actual update does not repeat the status test, so cancelled matching children can also change.

**Evidence** [utils.py L1067–1099](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1067-L1099) `remove_ref_doc_link_from_jv`; [utils.py L1102–1106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1102-L1106) `convert_to_list`

**Tests cited** `TestPaymentLedgerEntry.test_multi_je_unlink_on_invoice_cancellation`

---

<a id="e-acc-gl-211"></a>

### E-ACC-GL-211 · Find payment references

`report` · trigger `called-by:unlink_ref_doc_from_payment_entries on cancellation or Unreconcile Payment submission (E-ACC-GL-209), EmployeeAdvance.check_linked_payment_entry on cancellation (E-ACC-GL-460)` · applies to Payment Entry, Journal Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order, Expense Claim, Employee Advance · confidence high

Select all reference rows matching target type and number with status below 2 and Payment Entry parent type, optionally restricting the parent name. Return immediately when there are no matches. The query reads every column without a parent join, explicit order or limit. The status test admits draft as well as submitted children.

**Conditions**

- Rows must have the requested reference, eligible status and parent type and pass any payment filter.
- This runs within the enabled unlink paths in [E-ACC-GL-209](/kb/rules/e-acc-gl-2/#e-acc-gl-209) or [E-ACC-GL-460](/kb/rules/e-acc-gl-4/#e-acc-gl-460).

**Evidence** [utils.py L1109–1132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1109-L1132) `remove_ref_doc_link_from_pe`

**Tests cited** `TestPaymentLedgerEntry.test_multi_payment_unlink_on_invoice_cancellation`, `TestPaymentLedgerEntry.test_advance_payment_unlink_on_order_cancellation`, `TestUnreconcilePayment.test_02_unreconcile_one_payment_among_multi_payments`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-gl-212"></a>

### E-ACC-GL-212 · Restore an existing requested advance

`state` · trigger `called-by:unlink_ref_doc_from_payment_entries on cancellation or Unreconcile Payment submission (E-ACC-GL-209), EmployeeAdvance.check_linked_payment_entry on cancellation (E-ACC-GL-460)` · applies to Payment Entry, Journal Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order, Expense Claim, Employee Advance · confidence high

For each removed row with a payment request, complete advance identity and nonzero allocation, seek a submitted reference under the same payment for that advance. Use the first with the same payment request. Add the released allocation directly to its allocation and mark the removed row transferred. Without a match use the creation path. No order or limit is specified for candidate rows. Incrementing does not update the stored outstanding field or modification stamps. A negative allocation is truthy and reduces the restored balance. Skipped rows remain eligible for request adjustments under [E-ACC-GL-215](/kb/rules/e-acc-gl-2/#e-acc-gl-215).

**Conditions**

- All four source values are truthy. Incrementing requires a matching submitted order reference with the same request.
- This runs within the enabled unlink paths in [E-ACC-GL-209](/kb/rules/e-acc-gl-2/#e-acc-gl-209) or [E-ACC-GL-460](/kb/rules/e-acc-gl-4/#e-acc-gl-460).

**Porting notes**

- The increment runs in storage without fetching and replacing the total.

**Evidence** [utils.py L1137–1163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1137-L1163) `remove_ref_doc_link_from_pe`; [utils.py L1205–1205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1205-L1205) `remove_ref_doc_link_from_pe`; [utils.py L1109–1132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1109-L1132) `remove_ref_doc_link_from_pe`

**Tests cited** `TestPaymentRequest.test_unlink_advance_request_reverses_separate_account`

---

<a id="e-acc-gl-213"></a>

### E-ACC-GL-213 · Restored advance total

`defaulting` · trigger `called-by:unlink_ref_doc_from_payment_entries on cancellation or Unreconcile Payment submission (E-ACC-GL-209), EmployeeAdvance.check_linked_payment_entry on cancellation (E-ACC-GL-460)` · applies to Payment Entry, Journal Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order, Expense Claim, Employee Advance · confidence high

When no matching request reference exists, derive party currency from the payment's source account for Receive or destination account otherwise. If it equals company currency use the order's base rounded total or base grand total. Otherwise use rounded total or grand total. Zero rounded totals fall back too. Use the cached default currency of the advance document’s company. No conversion by the payment rate occurs here.

**Conditions**

- A requested allocated advance has both identity fields, a truthy amount and no matching request row.
- This runs within the enabled unlink paths in [E-ACC-GL-209](/kb/rules/e-acc-gl-2/#e-acc-gl-209) or [E-ACC-GL-460](/kb/rules/e-acc-gl-4/#e-acc-gl-460).

**Evidence** [utils.py L1137–1145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1137-L1145) `remove_ref_doc_link_from_pe`; [utils.py L1156–1157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1156-L1157) `remove_ref_doc_link_from_pe`; [utils.py L1163–1185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1163-L1185) `remove_ref_doc_link_from_pe`; [__init__.py L48–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L48-L56) `get_company_currency`

**Tests cited** `TestPaymentRequest.test_unlink_advance_request_reverses_separate_account`

---

<a id="e-acc-gl-214"></a>

### E-ACC-GL-214 · Recreate requested advance

`state` · trigger `called-by:unlink_ref_doc_from_payment_entries on cancellation or Unreconcile Payment submission (E-ACC-GL-209), EmployeeAdvance.check_linked_payment_entry on cancellation (E-ACC-GL-460)` · applies to Payment Entry, Journal Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order, Expense Claim, Employee Advance · confidence high

Directly insert a submitted Payment Entry Reference into the same payment and index for the original advance voucher. Set its total to the chosen order total and both outstanding and allocated to the released allocation. Copy request, account and exchange rate. Record the source as transferred. The source must have a payment request, complete advance reference and truthy allocation. Restore an existing submitted match instead when one has the same request under this payment.

**Conditions**

- The allocated request has no existing matching reference.
- A complete allocated advance and payment request are required.
- This runs within the enabled unlink paths in [E-ACC-GL-209](/kb/rules/e-acc-gl-2/#e-acc-gl-209) or [E-ACC-GL-460](/kb/rules/e-acc-gl-4/#e-acc-gl-460).

**Porting notes**

- Direct insertion bypasses the normal document save flow.

**Evidence** [utils.py L1186–1205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1186-L1205) `remove_ref_doc_link_from_pe`; [utils.py L1137–1163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1137-L1163) `remove_ref_doc_link_from_pe`

**Tests cited** `TestPaymentRequest.test_unlink_advance_request_reverses_separate_account`

---

<a id="e-acc-gl-215"></a>

### E-ACC-GL-215 · Release obsolete allocations

`state` · trigger `called-by:unlink_ref_doc_from_payment_entries on cancellation or Unreconcile Payment submission (E-ACC-GL-209), EmployeeAdvance.check_linked_payment_entry on cancellation (E-ACC-GL-460)` · applies to Payment Entry, Journal Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order, Expense Claim, Employee Advance · confidence high

Collect distinct parent payments, original amounts keyed by child name and distinct complete advance voucher pairs. Request cancellation adjustments to payment requests only for rows not transferred back to advances. Set all selected payment reference allocations to zero in bulk and stamp time and user. For each nontransferred request reference add the removed allocation to outstanding and round after every addition at Payment Entry Reference allocation precision. Repeated links accumulate. Bulk-write outstanding and status once per affected request as in [E-ACC-GL-358](/kb/rules/e-acc-gl-3/#e-acc-gl-358). Empty inputs and rows without requests do nothing.

**Conditions**

- Only nontransferred rows affect payment requests. The bulk update covers every selected Payment Entry child.
- Only a populated payment request receives a balance update.
- This runs within the enabled unlink paths in [E-ACC-GL-209](/kb/rules/e-acc-gl-2/#e-acc-gl-209) or [E-ACC-GL-460](/kb/rules/e-acc-gl-4/#e-acc-gl-460).

**Refused when**

- Only a noncancellation adjustment would refuse an allocation exceeding request outstanding and identify the request. This unlink call always passes cancellation.

**Edge cases**

- The cancellation path allows a negative result. An unknown request name has no fallback in the lookup and fails before the reference update.

**Porting notes**

- The request lookup is keyed by distinct referenced request names.

**Evidence** [utils.py L1207–1235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1207-L1235) `remove_ref_doc_link_from_pe`; [payment_request.py L1236–1266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1236-L1266) `update_payment_requests_as_per_pe_references`; [payment_request.py L1276–1286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1276-L1286) `update_payment_requests_as_per_pe_references`; [payment_request.py L1267–1275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1267-L1275) `update_payment_requests_as_per_pe_references`

**Tests cited** `TestPaymentLedgerEntry.test_multi_payment_unlink_on_invoice_cancellation`, `TestPaymentLedgerEntry.test_advance_payment_unlink_on_order_cancellation`, `TestPaymentRequest.test_unlink_advance_request_reverses_separate_account`, `TestPaymentRequest.test_payment_request_on_unreconcile`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-gl-216"></a>

### E-ACC-GL-216 · Cancel removed advance postings

`posting` · trigger `called-by:unlink_ref_doc_from_payment_entries on cancellation or Unreconcile Payment submission (E-ACC-GL-209), EmployeeAdvance.check_linked_payment_entry on cancellation (E-ACC-GL-460)` · applies to Payment Entry, Journal Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order, Expense Claim, Employee Advance · confidence high

Reload each affected payment and recompute its amounts after the bulk zeroing. Temporarily restore each removed allocation for its child-specific advance cancellation call and reset it to zero immediately afterward. Only separate advances referencing Sales Invoice, Purchase Invoice, Journal Entry or Payment Entry generate lines for partial reversal under [E-ACC-GL-478](/kb/rules/e-acc-gl-4/#e-acc-gl-478). Remove zero, null and empty allocations in memory and delete stored zero allocations on existing payments. Sum remaining allocations, rejecting a negative sum only for a Customer receipt. Wrap processing failures as an unlink error requesting manual cancellation. The sum is signed and unrounded. The cleanup also removes unrelated unused rows. Reposting and parent total writes follow outside this exception handler.

**Conditions**

- Only children in the removed amount map receive cancellation calls.
- Reversal rows require separate advance accounting, a matching detail and one of the four supported targets. Storage deletion requires an existing payment. The negative-sum check applies only to Customer and Receive.
- This runs within the enabled unlink paths in [E-ACC-GL-209](/kb/rules/e-acc-gl-2/#e-acc-gl-209) or [E-ACC-GL-460](/kb/rules/e-acc-gl-4/#e-acc-gl-460).

**Steps**

1. Load the payment and recompute amounts.
2. Restore removed allocations one at a time for cancellation and immediately clear each one.
3. Clean unused rows before validating payment direction.

**Refused when**

- A negative sum of remaining allocations on a Customer receipt raises a payment direction error for receiving against a negative balance. The unlink handler replaces it with the manual cancellation instruction.
- An exception during recalculation, cancellation or cleanup stops unlinking and asks the user to cancel the payment manually.

**Edge cases**

- The exception handler reads the loaded payment name. An initial load failure can leave that variable unavailable.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | original advance credit side | original advance debit side | original removed reference allocation via payment controller | Cancel only the affected advance posting. |

**Evidence** [utils.py L1237–1255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1237-L1255) `remove_ref_doc_link_from_pe`; [utils.py L1226–1235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1226-L1235) `remove_ref_doc_link_from_pe`; [payment_entry.py L429–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L429-L435) `PaymentEntry.validate_payment_type_with_outstanding`; [payment_entry.py L1417–1425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1417-L1425) `PaymentEntry.clear_unallocated_reference_document_rows`; [payment_entry.py L1672–1682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1672-L1682) `PaymentEntry.make_advance_gl_entries`; [payment_entry.py L1684–1700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1684-L1700) `PaymentEntry.add_advance_gl_entries`; [payment_entry.py L1178–1184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1178-L1184) `PaymentEntry.set_amounts`; [utils.py L1257–1269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1257-L1269) `remove_ref_doc_link_from_pe`

**Tests cited** `TestPaymentLedgerEntry.test_multi_payment_unlink_on_invoice_cancellation`, `TestPaymentLedgerEntry.test_advance_payment_unlink_on_order_cancellation`, `TestPaymentRequest.test_unlink_advance_request_reverses_separate_account`, `TestUnreconcilePayment.test_02_unreconcile_one_payment_among_multi_payments`

**Audit** round 1 (before the re-read): inaccurate, then corrected

---

<a id="e-acc-gl-217"></a>

### E-ACC-GL-217 · Finish payment unlink

`state` · trigger `called-by:unlink_ref_doc_from_payment_entries on cancellation or Unreconcile Payment submission (E-ACC-GL-209), EmployeeAdvance.check_linked_payment_entry on cancellation (E-ACC-GL-460)` · applies to Payment Entry, Journal Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order, Expense Claim, Employee Advance · confidence high

For a submitted payment without separate advance accounting, delete its advance ledger and submit only advance rows regenerated from the GL map with permissions bypassed. Directly update total allocated, base total allocated, unallocated amount and modification metadata for each linked payment. Refresh each distinct advance target without account or party filters and notify the user which payments were unlinked. The parent write applies even to draft or separately booked payments and leaves other recalculated fields unsaved. Advance targets with both identifiers are collected even from rows that did not transfer. Registered advance types recompute total advance paid. Other types cannot pass the ordinary outstanding check without party data. The distinct payment names have no guaranteed display order. For order totals and payment status see [E-ACC-GL-369](/kb/rules/e-acc-gl-4/#e-acc-gl-369) and [E-ACC-GL-370](/kb/rules/e-acc-gl-4/#e-acc-gl-370). HRMS settlement rules are [E-ACC-GL-378](/kb/rules/e-acc-gl-4/#e-acc-gl-378) through [E-ACC-GL-381](/kb/rules/e-acc-gl-4/#e-acc-gl-381).

**Conditions**

- Advance reposting requires docstatus equal to 1 and false `book_advance_payments_in_separate_party_account`. Only generated advance entries are submitted.
- This runs within the enabled unlink paths in [E-ACC-GL-209](/kb/rules/e-acc-gl-2/#e-acc-gl-209) or [E-ACC-GL-460](/kb/rules/e-acc-gl-4/#e-acc-gl-460).

**Steps**

1. Rebuild advance rows for eligible payments.
2. Write parent totals and modification metadata.
3. Refresh each distinct affected advance and announce the unlinked payments.

**Evidence** [utils.py L1257–1274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1257-L1274) `remove_ref_doc_link_from_pe`; [utils.py L1277–1283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1277-L1283) `repost_advance_payment_ledger`; [utils.py L1207–1215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1207-L1215) `remove_ref_doc_link_from_pe`; [utils.py L2319–2333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2319-L2333) `update_voucher_outstanding`

**Tests cited** `TestPaymentLedgerEntry.test_multi_payment_unlink_on_invoice_cancellation`, `TestPaymentLedgerEntry.test_advance_payment_unlink_on_order_cancellation`, `TestPaymentRequest.test_unlink_advance_request_reverses_separate_account`, `TestUnreconcilePayment.test_02_unreconcile_one_payment_among_multi_payments`, `TestUnreconcilePayment.test_08_adv_from_so_to_invoice_without_advance_account`

---

<a id="e-acc-gl-218"></a>

### E-ACC-GL-218 · Clear GL references

`state` · trigger `called-by:unlink_ref_doc_from_payment_entries on cancellation or Unreconcile Payment submission (E-ACC-GL-209), EmployeeAdvance.check_linked_payment_entry on cancellation (E-ACC-GL-460)` · applies to Payment Entry, Journal Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order, Expense Claim, Employee Advance · confidence high

For GL rows pointing to the target voucher type and number, null both opposing fields and stamp user and time. Optionally limit by originating voucher number. Cancelled rows are included.

**Conditions**

- The opposing pair matches and the source number matches any named payment.
- This runs within the enabled unlink paths in [E-ACC-GL-209](/kb/rules/e-acc-gl-2/#e-acc-gl-209) or [E-ACC-GL-460](/kb/rules/e-acc-gl-4/#e-acc-gl-460).

**Evidence** [utils.py L989–1005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L989-L1005) `update_accounting_ledgers_after_reference_removal`

**Tests cited** `TestPaymentLedgerEntry.test_multi_je_unlink_on_invoice_cancellation`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-gl-219"></a>

### E-ACC-GL-219 · Restore self-reference

`state` · trigger `called-by:unlink_ref_doc_from_payment_entries on cancellation or Unreconcile Payment submission (E-ACC-GL-209), EmployeeAdvance.check_linked_payment_entry on cancellation (E-ACC-GL-460)` · applies to Payment Entry, Journal Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order, Expense Claim, Employee Advance · confidence high

For linked payment rows against the removed target, replace opposing type and number with the row's own type and number and stamp user and time. Apply the optional payment number filter. Delinked rows stay unchanged.

**Conditions**

- The opposing pair matches, delinked is zero and any source number filter passes.
- This runs within the enabled unlink paths in [E-ACC-GL-209](/kb/rules/e-acc-gl-2/#e-acc-gl-209) or [E-ACC-GL-460](/kb/rules/e-acc-gl-4/#e-acc-gl-460).

**Evidence** [utils.py L1007–1022](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1007-L1022) `update_accounting_ledgers_after_reference_removal`

**Tests cited** `TestPaymentLedgerEntry.test_multi_payment_unlink_on_invoice_cancellation`, `TestPaymentLedgerEntry.test_multi_je_unlink_on_invoice_cancellation`, `TestUnreconcilePayment.test_02_unreconcile_one_payment_among_multi_payments`

---

<a id="e-acc-gl-220"></a>

### E-ACC-GL-220 · Disconnect advance balances

`state` · trigger `called-by:unlink_ref_doc_from_payment_entries on cancellation or Unreconcile Payment submission (E-ACC-GL-209), EmployeeAdvance.check_linked_payment_entry on cancellation (E-ACC-GL-460)` · applies to Payment Entry, Journal Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order, Expense Claim, Employee Advance · confidence high

Mark active advance payment rows delinked when the target is either their originating or opposing voucher. Stamp modification time and user. A supplied payment name additionally restricts originating number even when the target matched the origin.

**Conditions**

- The row is linked, one voucher pair matches and the optional payment number matches.
- This runs within the enabled unlink paths in [E-ACC-GL-209](/kb/rules/e-acc-gl-2/#e-acc-gl-209) or [E-ACC-GL-460](/kb/rules/e-acc-gl-4/#e-acc-gl-460).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | No new debit is posted. | No new credit is posted. | Exclude existing matched advance amounts. | Mark the matched advance rows delinked. |

**Evidence** [utils.py L1024–1040](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1024-L1040) `update_accounting_ledgers_after_reference_removal`

**Tests cited** `TestPaymentLedgerEntry.test_advance_payment_unlink_on_order_cancellation`, `TestUnreconcilePayment.test_08_adv_from_so_to_invoice_without_advance_account`

**Audit** round 2 (before the re-read): faithful

---

<a id="e-acc-gl-221"></a>

### E-ACC-GL-221 · Remove invoice advance children

`state` · trigger `called-by:unlink_ref_doc_from_payment_entries on cancellation or Unreconcile Payment submission (E-ACC-GL-209)` · applies to Sales Invoice, Purchase Invoice · confidence high

Only sales and purchase invoices have their advance children examined here. Delete by child name all rows with `reference_name` equal to the supplied payment name from the corresponding child table. No matches produce no writes.

**Conditions**

- The document is an eligible invoice and at least one child matches by exact payment name.

**Edge cases**

- An omitted payment name tests equality with null rather than removing every advance.

**Evidence** [utils.py L1043–1057](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1043-L1057) `remove_ref_from_advance_section`

**Tests cited** `TestPaymentLedgerEntry.test_multi_payment_unlink_on_invoice_cancellation`

---

<a id="e-acc-gl-222"></a>

### E-ACC-GL-222 · Company defaults

`permission` · trigger `api:erpnext.accounts.utils.get_company_default and client Stock Entry company change` · applies to Company · confidence high

Require read access to the specified company and fetch the requested field from cache. Return the value unchanged. Unless `ignore_validation` is true reject all falsy values, including numeric zero. The bypass does not grant company access. On company change the Stock Entry form requests the cost center unless loading after mapping or lacking Company read access. A successful response replaces the cost center of every current item, even those already populated.

**Conditions**

- Read is always required. The value must be truthy unless validation is explicitly skipped.

**Refused when**

- Missing company read permission denies the lookup.
- A falsy required default triggers a request to set the labeled field for the company.

**Evidence** [utils.py L1286–1289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1286-L1289) `get_company_default`; [utils.py L1292–1302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1292-L1302) `_get_company_default`; [stock_entry.js L1671–1707](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/stock_entry/stock_entry.js#L1671-L1707) `<module>`

**Tests cited** `TestUtils.test_get_company_default_requires_company_read`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-gl-223"></a>

### E-ACC-GL-223 · Legacy imbalance repair

`posting` · trigger `called-by:direct invocation of fix_total_debit_credit` · applies to GL Entry · confidence high

Group all GL rows by source type and number without excluding cancellations. For unequal totals with nonzero difference add the signed debit surplus to one positive credit for Sales Invoice or one positive debit for all other types. Update only that company field. No positive candidate leaves the voucher unchanged. No company filter, precision rounding or adjustment of account-currency columns accompanies the update. The selected amount may become negative.

**Conditions**

- Company debit and credit sums differ and the target side is positive.

**Porting notes**

- No row order is specified. Adding to debit can increase an imbalance.

**Formula**

Difference = sum of debit − sum of credit. New side = old side + difference.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | one positive debit for nonsales vouchers | one positive credit for Sales Invoice | signed company difference added to selected field | No reversal is created by this repair. |

**Evidence** [utils.py L1305–1325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1305-L1325) `fix_total_debit_credit`

---

<a id="e-acc-gl-224"></a>

### E-ACC-GL-224 · Default currency precision

`defaulting` · trigger `called-by:get_balance_on, get_count_on, get_account_balances_coa, AccountsController exchange processing, Payment Request, Exchange Rate Revaluation, Financial Report Engine, Trial Balance for Party, Accounts Receivable and its summary, Item Prices, Stock and Account Value Comparison` · applies to all transactions · confidence high

Use the stored `currency_precision` converted to integer whenever it is neither null nor the empty string, including zero. Otherwise extract the decimal place count from `number_format`, defaulting to a comma-grouped format with two decimals. An unrecognized number format also falls back to two places. Integer conversion retries via floating point and yields zero on failure. The lookup is a fixed format table. The two grouping-only formats give zero places, comma grouping with three decimal placeholders gives three, and an ungrouped decimal point with eight placeholders gives eight. All remaining supported formats give two.

**Conditions**

- Format fallback requires a null or empty precision.

**Settings**

- Database defaults `currency_precision` and `number_format` determine monetary precision.

**Evidence** [utils.py L1328–1334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1328-L1334) `get_currency_precision`; [deprecation_dumpster.py L997–1008](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/deprecation_dumpster.py#L997-L1008) `get_number_format_info`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [number_format.py L3–15](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/number_format.py#L3-L15) `<module>`

**Tests cited** `TestUtils.test_get_currency_precision_respects_zero_and_fallback`

---

<a id="e-acc-gl-225"></a>

### E-ACC-GL-225 · Currency zero cutoff

`calculation` · trigger `called-by:get_zero_cutoff for financial statements, consolidated financial statements, trial balance, consolidated trial balance, profitability analysis and dimension-wise account balances` · applies to all transactions · confidence high

Read `fraction_units` from Currency and replace null with 100. Cache the cutoff by currency at site scope. A zero denominator uses one unit, so an explicit zero differs from missing data. Negative units are preserved. With the default scale the cutoff is 0.005.

**Conditions**

- A null value invokes the hundred-unit default. A falsy resulting denominator becomes one.

**Settings**

- Currency `fraction_units` sets the measurement scale.

**Formula**

Cutoff = 0.5 / (`fraction_units` or 1).

**Evidence** [utils.py L1337–1344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1337-L1344) `get_fraction_units`; [utils.py L1347–1357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1347-L1357) `get_zero_cutoff`

**Tests cited** `TestUtils.test_get_zero_cutoff`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-gl-226"></a>

### E-ACC-GL-226 · Held purchase invoices

`report` · trigger `called-by:PaymentReconciliation.get_invoice_entries and payment_entry._get_outstanding_reference_documents for client retrieval and allocation validation` · applies to Sales Invoice, Purchase Invoice, Payment Ledger Entry · confidence high

For Supplier return a set of purchase invoice names for this supplier with the hold flag set and release date missing or strictly later than today. Today's releases are excluded. Other party types return null. The lookup bypasses list permissions, with no company, submission status or row limit. An eligible supplier with no matches gets an empty set.

**Conditions**

- The party type is Supplier, `on_hold` is set and `release_date` is absent or future.
- The caller selects invoices under [E-ACC-GL-463](/kb/rules/e-acc-gl-4/#e-acc-gl-463) or [E-ACC-GL-464](/kb/rules/e-acc-gl-4/#e-acc-gl-464).

**Evidence** [utils.py L1360–1375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1360-L1375) `get_held_invoices`; [__init__.py L1407–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1407-L1429) `get_all`

**Tests cited** `TestPaymentEntry.test_purchase_invoice_hold_release_dates`

---

<a id="e-acc-gl-227"></a>

### E-ACC-GL-227 · Outstanding invoice filters

`report` · trigger `called-by:PaymentReconciliation.get_invoice_entries and payment_entry._get_outstanding_reference_documents for client retrieval and allocation validation` · applies to Sales Invoice, Purchase Invoice, Payment Ledger Entry · confidence high

Use the first account's classification or infer Receivable for Asset and Payable otherwise. Without accounts ask for the Party Type classification. Add filters for classification, membership in the supplied accounts and exact party pair to the common filters. Request invoice results passing voucher selections, posting date, range, dimensions, limit and optional number. The Party Type fallback caches the classification per type locally, substituting empty text when absent. Missing dimensions become an empty list. [E-ACC-GL-274](/kb/rules/e-acc-gl-3/#e-acc-gl-274) through [E-ACC-GL-281](/kb/rules/e-acc-gl-3/#e-acc-gl-281) govern the ledger aggregates, including independently applied nonzero bounds, the positive balance test and the optional invoice shortlist.

**Conditions**

- A supplied account list uses its first account for type resolution. An absent classification triggers root inference.
- The caller selects invoices under [E-ACC-GL-463](/kb/rules/e-acc-gl-4/#e-acc-gl-463) or [E-ACC-GL-464](/kb/rules/e-acc-gl-4/#e-acc-gl-464).

**Edge cases**

- Account membership is still requested with absent accounts. A nonempty caller filter list is mutated.
- A missing or empty dimension list becomes an empty filter. The query’s date and dimension restrictions apply to the voucher side and shortlist, leaving the opposing aggregate subject to common and voucher filters under [E-ACC-GL-277](/kb/rules/e-acc-gl-3/#e-acc-gl-277) through [E-ACC-GL-280](/kb/rules/e-acc-gl-3/#e-acc-gl-280).

**Evidence** [utils.py L1378–1423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1378-L1423) `get_outstanding_invoices`; [__init__.py L109–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L109-L118) `get_party_account_type`

**Tests cited** `TestPaymentEntry.test_outstanding_documents_filtered_by_voucher`, `TestPaymentEntry.test_outstanding_invoices_listed_after_supplier_release_date`

---

<a id="e-acc-gl-228"></a>

### E-ACC-GL-228 · Outstanding invoice output

`calculation` · trigger `called-by:PaymentReconciliation.get_invoice_entries and payment_entry._get_outstanding_reference_documents for client retrieval and allocation validation` · applies to Sales Invoice, Purchase Invoice, Payment Ledger Entry · confidence high

Keep account currency outstanding strictly above half a unit at Sales Invoice outstanding precision, falling back to two places. If both bounds are truthy recheck their inclusive range. For a Supplier exclude a Purchase Invoice of that supplier only if the hold flag is set and release is missing or strictly after today. Release today or earlier permits inclusion. Return number, type, posting date, invoice amount, payment amount, outstanding, due date, currency and account in ascending due date order, substituting today only for sorting missing dates. This filtering runs after the ledger request, so rejected rows do not trigger a refill. Only the invoice amount is explicitly converted to float. The payment and remaining amounts use the ledger values without further rounding. The sort retains the incoming order of tied dates.

**Conditions**

- The amount exceeds the cutoff and any paired bounds pass. Purchase invoices must not be held.
- Only the Supplier branch builds a hold set. A missing or future release keeps a flagged invoice on hold.
- The caller selects invoices under [E-ACC-GL-463](/kb/rules/e-acc-gl-4/#e-acc-gl-463) or [E-ACC-GL-464](/kb/rules/e-acc-gl-4/#e-acc-gl-464).

**Edge cases**

- For a nonsupplier the held set is null, so a purchase row would make membership testing unsafe.
- A zero precision also selects the two-place fallback. A single truthy bound may already have restricted the query under [E-ACC-GL-276](/kb/rules/e-acc-gl-3/#e-acc-gl-276) even though the local paired check is skipped.

**Formula**

Payment amount = `invoice_amount_in_account_currency` − `outstanding_in_account_currency`. Cutoff = 0.5 / 10^precision.

**Evidence** [utils.py L1393–1393](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1393-L1393) `get_outstanding_invoices`; [utils.py L1425–1454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1425-L1454) `get_outstanding_invoices`; [utils.py L1360–1375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1360-L1375) `get_held_invoices`; [utils.py L1393–1423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1393-L1423) `get_outstanding_invoices`

**Tests cited** `TestPaymentEntry.test_purchase_invoice_hold_release_dates`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="e-acc-gl-229"></a>

### E-ACC-GL-229 · Exact account match

`defaulting` · trigger `called-by:direct invocation of get_account_name` · applies to Account · confidence high

Look up one account by classification, root, group flag, currency and company. Missing classification and root become empty strings, the group flag defaults to zero and currency and company fall back to user defaults. None of these missing arguments acts as a wildcard. User defaults overlay global defaults and use Guest when there is no session. There is no explicit disabled filter or ordering.

**Conditions**

- Fallbacks apply independently for falsy inputs.

**Evidence** [utils.py L1457–1469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1457-L1469) `get_account_name`; [defaults.py L109–122](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/defaults.py#L109-L122) `get_defaults`

---

<a id="e-acc-gl-230"></a>

### E-ACC-GL-230 · Companies available to the caller

`permission` · trigger `api:erpnext.accounts.utils.get_companies` · applies to Company · confidence high

The company endpoint requests only the name of each Company through the permission-aware list query, ordered by name. It returns a flat list of those names, preserving query order. It adds no company filter and returns an empty list if the query finds no accessible companies.

**Evidence** [utils.py L1472–1475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1472-L1475) `get_companies`; [__init__.py L1384–1404](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1384-L1404) `get_list`; [qb_query.py L26–42](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L26-L42) `DatabaseQuery.execute`; [qb_query.py L194–213](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L194-L213) `DatabaseQuery.execute`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-gl-231"></a>

### E-ACC-GL-231 · Tree children and root filters

`report` · trigger `api:erpnext.accounts.utils.get_children` · applies to Account, Cost Center · confidence high

The tree endpoint returns permission-visible rows of the requested document type with `docstatus` below 2. It exposes each name as `value` and the group flag (`is_group`) as `expandable`. The parent field uses the prefix `parent_` followed by the lowercase type with spaces changed to underscores. Root mode matches the supplied company and a null or empty parent, ignoring the supplied parent. Child mode matches the parent exactly and returns it as `parent` without adding a company filter. Both `is_root` and `include_disabled` default to false.

**Conditions**

- A text value for `include_disabled` is decoded as JSON. Disabled filtering applies only if the document type has a `disabled` column.
- A truthy `is_root` selects the root branch. The extra fields and account ordering depend on the requested document type.

**Steps**

1. When the disabled column exists, include and expose it if requested. Otherwise restrict that column to false.
2. For Account, add `root_type`, `account_name`, `account_number`, `account_currency` and `freeze_account`. Only root queries also include `report_type`.
3. For Cost Center, add `cost_center_name` and `cost_center_number`. Other types receive no type-specific fields.
4. Apply the root or child filters to the permission-aware list query. Sort only Account results by value under [E-ACC-GL-232](/kb/rules/e-acc-gl-2/#e-acc-gl-232) and preserve the query order for other types.

**Refused when**

- Malformed JSON in a text inclusion flag stops the request during decoding.

**Evidence** [utils.py L1478–1517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1478-L1517) `get_children`; [__init__.py L1384–1404](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1384-L1404) `get_list`; [qb_query.py L26–42](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L26-L42) `DatabaseQuery.execute`; [qb_query.py L194–213](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L194-L213) `DatabaseQuery.execute`

---

<a id="e-acc-gl-232"></a>

### E-ACC-GL-232 · Account tree order

`report` · trigger `api:erpnext.accounts.utils.get_children, client Account and Cost Center trees, called-by:financial_report_engine.get_children_accounts` · applies to Account, Cost Center · confidence high

Only accounts undergo the financial statement ordering. Compare full value strings lexically for nonroots or when the first token of the left value is numeric. For other roots give Balance Sheet precedence across report types, then Asset across roots, Liability before Equity and Income before Expense. The comparator otherwise puts the left root later. The parent field combines `parent_` with the lowercased type, replacing spaces with underscores. Nonaccount types retain list order. The financial report wrapper checks type read access first and, without a filter list, returns children only in missed-account mode.

**Conditions**

- The node type is Account. Root precedence applies only when the left key lacks a numeric leading token.

**Refused when**

- The financial report wrapper denies a caller without read access to the requested document type.

**Porting notes**

- The root comparator is asymmetric and does not consistently express ties.

**Evidence** [utils.py L1512–1517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1512-L1517) `get_children`; [financial_statements.py L599–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L599-L620) `sort_accounts`; [utils.py L1479–1511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1479-L1511) `get_children`; [account_tree.js L54–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account_tree.js#L54-L59) `<module>`; [cost_center_tree.js L13–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center_tree.js#L13-L17) `<module>`; [financial_report_engine.py L1100–1113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/financial_report_template/financial_report_engine.py#L1100-L1113) `get_children_accounts`

---

<a id="e-acc-gl-233"></a>

### E-ACC-GL-233 · Enrich account balances

`report` · trigger `api:erpnext.accounts.utils.get_account_balances` · applies to Account · confidence high

Decode JSON strings and return an empty list for no accounts. Annotate each input with the company currency and a company-currency balance for its value, company, chosen finance book and default-book choice. The company-currency result replaces `balance` on each supplied row, and the row order and other fields are kept. Also compute an account currency balance only for a populated, different currency. Return the mutated list. Both calls leave default-book inclusion off unless requested. They use request fallbacks for the date, party pair and cost center (see [E-ACC-GL-183](/kb/rules/e-acc-gl-2/#e-acc-gl-183) and [E-ACC-GL-186](/kb/rules/e-acc-gl-2/#e-acc-gl-186)), unlike the full chart aggregate in [E-ACC-GL-234](/kb/rules/e-acc-gl-2/#e-acc-gl-234). Without a request date there is no upper posting date cutoff, although fiscal year coverage is still checked for today. Both calls check account read access unless globally bypassed and leave GL row permission filtering off. See [E-ACC-GL-182](/kb/rules/e-acc-gl-2/#e-acc-gl-182) through [E-ACC-GL-186](/kb/rules/e-acc-gl-2/#e-acc-gl-186).

**Conditions**

- Decode a string before the emptiness test. A truthy list is processed in order. A second lookup requires a truthy `account_currency` different from the company default.

**Refused when**

- Invalid JSON aborts before processing.
- A missing `value` or `account_currency` key fails direct indexing.
- Account read denial without the global bypass stops processing.
- A complete request party pair can cause a party read denial.
- If a future request date has no fiscal year and the retry for today finds none either, the fiscal year error propagates.

**Edge cases**

- Each lookup result is converted to a float, so null becomes zero. Skipping the second lookup does not remove a preexisting `balance_in_account_currency`. No explicit date or cost center is supplied.
- A request date on or before today that no fiscal year covers gives zero before the account read check. A future uncovered date retries fiscal year coverage for today.

**Porting notes**

- Each account invokes the single-account balance routine separately.

**Formula**

Balance = sum of individually rounded live debits less sum of individually rounded live credits, taken in company or account currency, using the [E-ACC-GL-224](/kb/rules/e-acc-gl-2/#e-acc-gl-224) precision.

**Evidence** [utils.py L1520–1552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1520-L1552) `get_account_balances`; [utils.py L200–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L200-L224) `get_balance_on`; [utils.py L268–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L268-L270) `get_balance_on`; [utils.py L303–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L303-L324) `get_balance_on`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`; [utils.py L325–343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L325-L343) `get_balance_on`; [utils.py L200–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L200-L248) `get_balance_on`; [utils.py L268–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L268-L286) `get_balance_on`; [utils.py L303–343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L303-L343) `get_balance_on`

**Tests cited** `TestUtils.test_balances_respect_finance_books`

---

<a id="e-acc-gl-234"></a>

### E-ACC-GL-234 · Chart balances by account and currency

`calculation` · trigger `api:erpnext.accounts.utils.get_account_balances_coa` · applies to Account · confidence high

List permitted accounts of the requested company in ascending tree order (`lft`) and initialize both balances for each name to zero. Independently group permission-visible GL Entry rows for that company by account, excluding cancelled entries. Include rows with a null or empty finance book and optionally those in the company default book. For each group, replace the starting balances with the separate company and account currency results. Use the same currency precision from [E-ACC-GL-224](/kb/rules/e-acc-gl-2/#e-acc-gl-224) for each database rounding operation. [E-ACC-GL-235](/kb/rules/e-acc-gl-2/#e-acc-gl-235) covers the subsequent parent totals.

**Conditions**

- The company must match and `is_cancelled` must equal 0. A nonempty finance book qualifies only if `include_default_fb_balances` is enabled and the book matches the populated company default.

**Settings**

- The inclusion flag defaults to false. Only when enabled does the query look up the company’s `default_finance_book`.

**Edge cases**

- There is no posting date cutoff. Accounts without a matching group keep zero balances before the parent totals are calculated.

**Formula**

Company balance = sum of individually rounded debit values − sum of individually rounded credit values. Account balance = sum of individually rounded `debit_in_account_currency` values − sum of individually rounded `credit_in_account_currency` values.

**Evidence** [utils.py L1555–1603](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1555-L1603) `get_account_balances_coa`; [utils.py L1328–1334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1328-L1334) `get_currency_precision`; [__init__.py L1384–1404](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1384-L1404) `get_list`; [qb_query.py L26–42](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L26-L42) `DatabaseQuery.execute`; [qb_query.py L194–213](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L194-L213) `DatabaseQuery.execute`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-gl-235"></a>

### E-ACC-GL-235 · Chart group aggregation

`calculation` · trigger `api:erpnext.accounts.utils.get_account_balances_coa, client Account tree` · applies to Account · confidence high

Walk the account list in reverse tree order and add each company balance to its parent. Leave account currency balances unrolled. Return names as values, both currency labels and both balances in original account order. Direct balances from [E-ACC-GL-234](/kb/rules/e-acc-gl-2/#e-acc-gl-234) remain part of each parent sum. A GL aggregate can populate a map key outside the visible account list, but only listed accounts appear in the response. An absent parent key fails the addition.

**Conditions**

- A `parent_account` is present for each addition.

**Porting notes**

- Every referenced parent must exist in the aggregate map.

**Formula**

Parent company balance = direct company balance + sum of rolled child company balances.

**Evidence** [utils.py L1556–1564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1556-L1564) `get_account_balances_coa`; [utils.py L1604–1620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1604-L1620) `get_account_balances_coa`; [utils.py L1566–1603](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1566-L1603) `get_account_balances_coa`

**Tests cited** `TestUtils.test_balances_respect_finance_books`

---

<a id="e-acc-gl-236"></a>

### E-ACC-GL-236 · Gateway bank account

`automation` · trigger `called-by:payment_gateway_enabled from Razorpay, PayPal and Paytm validation or Mpesa, Stripe, Braintree and GoCardless updates` · applies to Payment Gateway Account · confidence high

On gateway enablement use the given company or the Global Defaults company. Without one stop silently. Search for an account by translated gateway name in that company and retry with the untranslated name. If absent ask setup to create a translated bank account. If still missing, notify the user to create a gateway account manually and stop. Setup needs a nonempty translated name and one company Bank group under Asset. It inserts a Bank leaf under that group without explicitly specifying currency or requesting a company default change. Missing inputs, no group or a duplicate insertion leave the manual setup path. Each name lookup requests one account and its currency, with no group, disabled, currency or Bank classification constraint. Bank creation precedes the mapping existence check.

**Conditions**

- The event supplies a gateway. Creation requires both name lookups to miss.
- Creation needs a name and matching group. A duplicate yields no account.

**Settings**

- Global Defaults `default_company` supplies a missing company.

**Refused when**

- If the proposed name causes a protected root edit, setup refuses it and identifies the invalid bank name.

**Evidence** [utils.py L1623–1654](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1623-L1654) `create_payment_gateway_account`; [hooks.py L629–629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L629-L629) `<module>`; [install_fixtures.py L550–588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/setup_wizard/operations/install_fixtures.py#L550-L588) `create_bank_account`

---

<a id="e-acc-gl-237"></a>

### E-ACC-GL-237 · Default gateway mapping

`automation` · trigger `called-by:payment_gateway_enabled from Razorpay, PayPal and Paytm validation or Mpesa, Stripe, Braintree and GoCardless updates` · applies to Payment Gateway Account · confidence high

If a mapping exists for this gateway and bank currency, return even when it belongs to a different company. Otherwise insert a default mapping for company, bank account, gateway, currency and payment channel, defaulting channel to Email. Bypass permission checks and ignore duplicate insertion errors. The listed Payments settings pass no company. Mpesa explicitly selects Phone. Mpesa, Stripe, Braintree and GoCardless append a hyphen and configured gateway name to the provider name. The other three use the provider alone. The Email default applies only when the channel argument is omitted.

**Conditions**

- A bank account resolved and no gateway and currency pair already exists.

**Evidence** [utils.py L1623–1623](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1623-L1623) `create_payment_gateway_account`; [utils.py L1656–1678](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1656-L1678) `create_payment_gateway_account`; [hooks.py L629–629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L629-L629) `<module>`; [razorpay_settings.py L220–222](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/razorpay_settings/razorpay_settings.py#L220-L222) `RazorpaySettings.validate`; [paypal_settings.py L117–119](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paypal_settings/paypal_settings.py#L117-L119) `PayPalSettings.validate`; [paytm_settings.py L29–31](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/paytm_settings/paytm_settings.py#L29-L31) `PaytmSettings.validate`; [mpesa_settings.py L33–46](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/mpesa_settings/mpesa_settings.py#L33-L46) `MpesaSettings.on_update`; [stripe_settings.py L154–160](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/stripe_settings/stripe_settings.py#L154-L160) `StripeSettings.on_update`; [braintree_settings.py L159–165](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/braintree_settings/braintree_settings.py#L159-L165) `BraintreeSettings.on_update`; [gocardless_settings.py L29–35](https://github.com/frappe/payments/blob/ab836837e5dd2ed41ddf09d9eb9d2155648f0798/payments/payment_gateways/doctype/gocardless_settings/gocardless_settings.py#L29-L35) `GoCardlessSettings.on_update`

---

<a id="e-acc-gl-238"></a>

### E-ACC-GL-238 · Rename or merge a cost center

`naming` · trigger `api:erpnext.accounts.utils.update_cost_center` · applies to Cost Center · confidence high

The endpoint requires write permission on the named Cost Center. Before trimming a supplied number, it checks for a duplicate under [E-ACC-GL-239](/kb/rules/e-acc-gl-2/#e-acc-gl-239). It writes the trimmed number or empty text directly to `cost_center_number`, then the trimmed title to `cost_center_name`. It derives the full name under [E-ACC-GL-240](/kb/rules/e-acc-gl-2/#e-acc-gl-240) from the optional trimmed number, trimmed title and company abbreviation separated by spaced hyphens. If that name differs from the current one, it forces a rename with the caller’s merge choice and returns the new name. An unchanged name leaves the direct writes in place and returns no value.

**Conditions**

- The caller needs write access. A truthy number triggers a search excluding the current name and restricted to the company only when supplied.
- The company must have an abbreviation. Only a nonempty trimmed number becomes a prefix. The rename and merge option apply only when the name changes.

**Refused when**

- Without write access, the caller is denied the update.
- If another matching cost center already has the supplied number, validation stops and identifies the conflicting record.
- A missing company or abbreviation stops name construction and identifies the company.

**Porting notes**

- The number is validated before whitespace trimming. Direct writes precede name construction.

**Evidence** [utils.py L1681–1700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1681-L1700) `update_cost_center`; [utils.py L1703–1717](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1703-L1717) `validate_field_number`; [utils.py L1720–1731](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1720-L1731) `get_autoname_with_number`

---

<a id="e-acc-gl-239"></a>

### E-ACC-GL-239 · Number uniqueness

`validation` · trigger `api:erpnext.accounts.utils.update_cost_center and client Cost Center update` · applies to Cost Center · confidence high

For a truthy proposed number find another record of the specified type with that field value, excluding the current name. Constrain by company only if provided. Empty values skip lookup. Check the raw number before trimming, even when merge is requested. Whitespace alone therefore triggers a lookup but stores as empty. A falsy number skips validation and clears the stored field.

**Conditions**

- A number is supplied and another matching record exists in scope.

**Refused when**

- A duplicate number blocks the operation and identifies the record already using it.
- Without write access to the current cost center, the update is denied before checking duplicates.

**Evidence** [utils.py L1703–1717](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1703-L1717) `validate_field_number`; [utils.py L1682–1699](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1682-L1699) `update_cost_center`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="e-acc-gl-240"></a>

### E-ACC-GL-240 · Numbered master name

`naming` · trigger `called-by:Account.autoname, CostCenter.autoname and update_cost_center` · applies to Account, Cost Center · confidence high

Use the same naming procedure on Account and Cost Center creation and during cost center updates. Require a truthy cached company abbreviation. Trim the title and leave the abbreviation unchanged. Join them with a hyphen surrounded by single spaces. Convert the number to text, trim it and prepend it with the same separator only when text remains. Null and whitespace give no prefix, while numeric zero gives a prefix.

**Conditions**

- The number prefix requires nonblank trimmed text. Every name requires an abbreviation.

**Refused when**

- A missing company or abbreviation prevents naming and identifies the affected company.

**Evidence** [utils.py L1720–1731](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1720-L1731) `get_autoname_with_number`; [account.py L108–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L108-L111) `Account.autoname`; [cost_center.py L33–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/cost_center/cost_center.py#L33-L36) `CostCenter.autoname`; [utils.py L1697–1700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1697-L1700) `update_cost_center`; [data.py L1213–1215](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1213-L1215) `cstr`; [data.py L2956–2965](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2956-L2965) `as_unicode`

**Audit** round 2 (before the re-read): incomplete

---

<a id="e-acc-gl-241"></a>

### E-ACC-GL-241 · Fiscal series variables

`naming` · trigger `naming_series_variables hook via parse_naming_series_variable` · applies to all transactions · confidence high

For FY and TFY use posting date then transaction date then today, passing the document company when present. Without a document use today without company. Return the fiscal year name and request truncation only for TFY. Choose the first enabled year covering the date inclusively, newest start first, with company-specific years ahead of unrestricted years when a company is known. A company excludes years restricted to other companies. TFY takes the last two characters of every hyphen-separated name component and rejoins them with hyphens. Calendar naming preferences do not affect this branch.

**Conditions**

- The variable is FY or TFY.

**Refused when**

- If no active fiscal year covers the date, naming stops with a fiscal coverage message naming the date and any supplied company.

**Evidence** [utils.py L1734–1742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1734-L1742) `parse_naming_series_variable`; [hooks.py L532–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L532-L536) `<module>`; [utils.py L66–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L66-L95) `get_fiscal_year`; [utils.py L99–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L99-L145) `get_fiscal_years`; [utils.py L148–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L148-L169) `_get_fiscal_years`

**Tests cited** `TestUtils.test_naming_series_variable_parsing`

---

<a id="e-acc-gl-242"></a>

### E-ACC-GL-242 · Company series variable

`naming` · trigger `naming_series_variables hook via parse_naming_series_variable` · applies to all transactions · confidence high

For ABBR use the document company or the default company when the document or company is absent. Return its stored abbreviation or empty text when no company is available. A supplied company whose abbreviation lookup returns null yields null. The empty-text fallback applies only when no company key was resolved.

**Conditions**

- The requested variable is ABBR.

**Evidence** [utils.py L1744–1750](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1744-L1750) `parse_naming_series_variable`; [hooks.py L532–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L532-L536) `<module>`

---

<a id="e-acc-gl-243"></a>

### E-ACC-GL-243 · Date series variables

`naming` · trigger `naming_series_variables hook via parse_naming_series_variable` · applies to all transactions · confidence high

For calendar variables follow a complete reference from Batch or Serial No first. When document dating is enabled use posting date, transaction date then posting timestamp, falling back to current time. Otherwise use current time. Emit padded two- or four-digit year for YY or YYYY, two-digit month or day for MM or DD and three-digit year day for JJJ. WW and unknown tokens use ISO week, mapping January weeks at least 52 to 00 and December weeks at most 1 to 53. Reference loading precedes the preference check, even with document dating disabled. The preference defaults off. With document dating enabled and all date fields blank the date converter uses today.

**Conditions**

- The token is neither fiscal nor abbreviation. Document dates require a document and enabled preference. Reference traversal requires both reference fields.

**Settings**

- Global Defaults `use_posting_datetime_for_naming_documents` selects document dates.

**Evidence** [utils.py L1752–1766](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1752-L1766) `parse_naming_series_variable`; [naming.py L398–408](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L398-L408) `determine_consecutive_week_number`; [hooks.py L532–536](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L532-L536) `<module>`; [global_defaults.json L96–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/global_defaults/global_defaults.json#L96-L100) `<module>`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

**Audit** round 3 (after the re-read): faithful

---
