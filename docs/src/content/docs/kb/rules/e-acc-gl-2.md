---
title: "E-ACC-GL: rules 121 to 240"
description: "Rule catalogue for General ledger, payment ledger, party and deferred accounting, part 2 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 4 for [General ledger, payment ledger, party and deferred accounting](/kb/accounting/e-acc-gl/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-gl-121"></a>

### E-ACC-GL-121 · Invoice account and due date

`defaulting` · trigger `called-by:_get_party_details` · applies to all transactions · confidence high

For POS Invoice, Sales Invoice and Purchase Invoice supply the lowercased party key, `debit_to` for Customer or `credit_to` otherwise, and a computed due date. A named party forces account lookup even when the caller provided an account. Without a party retain the supplied account. Other documents receive just the party key from this step.

**Conditions**

- An invoice type enables account and due date fields. A populated party triggers replacement.

**Evidence** [party.py L484–499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L484-L499) `set_account_and_due_date`

**Tests cited** `PartyTestCase.test_currency_should_fall_back_to_the_pos_profile_currency`

---

<a id="e-acc-gl-122"></a>

### E-ACC-GL-122 · Party billing address

`defaulting` · trigger `called-by:_get_party_details` · applies to all transactions · confidence high

Use the supplied address or the party's default address. Lead and Prospect use `customer_address`, others use the lowercased type with an address suffix. Apply fetched fields if a transaction type is available, then render `address_display` with permission checks unless internally bypassed. Use the older display renderer only if the newer import is unavailable. Choose at most one enabled Address linked to both party type and name, primary first. An empty value yields no display. A mapping skips document access checks. Only named addresses load a cached document and require access when checking is active. Render with restricted globals using a matching country template or the default. The internal address routine enables access checks by default.

**Conditions**

- No address was supplied for defaulting. Fetches require a document type and rendering checks require false `ignore_permissions`.
- Rendering requires a nonempty value. Permission checks apply only to named addresses without bypass.

**Refused when**

- A named address without the required access fails checked rendering.
- Without a matching country or default template the user must configure a default Address Template.
- Template syntax errors stop rendering and identify the template.

**Evidence** [party.py L254–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L254-L267) `set_address_details`; [party.py L32–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L32-L36) `<module>`; [party.py L1239–1241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1239-L1241) `render_address`; [address.py L143–160](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L143-L160) `get_default_address`; [address.py L168–183](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L168-L183) `render_address`; [address.py L269–277](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L269-L277) `get_address_templates`; [address.py L280–290](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L280-L290) `get_default_address_template`; [party.py L241–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L241-L253) `set_address_details`

**Tests cited** `PartyTestCase.test_billing_address_outside_the_company_needs_address_read`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-gl-123"></a>

### E-ACC-GL-123 · Shipping and dispatch selection

`defaulting` · trigger `called-by:_get_party_details` · applies to all transactions · confidence high

Customer and Lead take a supplied shipping address into `shipping_address_name` and render `shipping_address`. Others take `dispatch_address` and render `dispatch_address_display`. Without input find enabled linked addresses flagged for shipping or classified Shipping, ordered by flag descending. Choose the first flagged result, otherwise only a unique candidate. Render with permission checks unless bypassed and fetch fields when a transaction type exists. For rendering, empty inputs produce no display and mappings bypass the named Address permission check as in [E-ACC-GL-122](/kb/rules/e-acc-gl-2/#e-acc-gl-122).

**Conditions**

- Default search needs an empty input. Candidates must match both dynamic link fields and be enabled. Unflagged multiple matches return null.

**Evidence** [party.py L269–292](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L269-L292) `set_address_details`; [party.py L1102–1133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1102-L1133) `get_party_shipping_address`; [address.py L168–176](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L168-L176) `render_address`; [party.py L38–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L38-L51) `<module>`

---

<a id="e-acc-gl-124"></a>

### E-ACC-GL-124 · Company and delivery address

`defaulting` · trigger `called-by:_get_party_details` · applies to all transactions · confidence high

Keep an explicit company address or merge the company address lookup. For supported sales transactions with a company address fetch fields from it. For supported purchases with explicit shipping input, store the address, render it with permissions unless bypassed and merge its fetched fields. For rendering, empty inputs produce no display and mappings bypass the named Address permission check as in [E-ACC-GL-122](/kb/rules/e-acc-gl-2/#e-acc-gl-122). Without an explicit company address, a supplied company resolves one enabled linked address ordered by primary flag descending and renders it without checking Address permission. No company yields an empty update.

**Conditions**

- Company defaults require absent input. Sales fetches need a company address, and purchase shipping needs explicit input.

**Evidence** [party.py L294–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L294-L312) `set_address_details`; [party.py L38–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L38-L51) `<module>`; [address.py L168–176](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L168-L176) `render_address`; [address.py L317–324](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L317-L324) `get_company_address`; [address.py L143–160](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L143-L160) `get_default_address`

**Audit** round 2: incomplete

---

<a id="e-acc-gl-125"></a>

### E-ACC-GL-125 · Purchase billing and shipping fallback

`permission` · trigger `called-by:_get_party_details` · applies to all transactions · confidence high

For purchases with a company address set it as billing address and use the existing company display if present. Otherwise render with read checks unless internal permissions are bypassed or a Dynamic Link connects that Address to the specified Company. Fetch billing fields. Only if shipping is still absent copy billing identity and display to shipping and fetch shipping fields. For rendering, empty inputs produce no display and mappings bypass the named Address permission check as in [E-ACC-GL-122](/kb/rules/e-acc-gl-2/#e-acc-gl-122).

**Conditions**

- The type is a purchase transaction and `company_address` is present. Rendering requires no existing display. Company exemption requires a company and exact linked address.

**Refused when**

- If the address is outside the company and the user lacks address access, checked rendering denies access.

**Evidence** [party.py L303–303](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L303-L303) `set_address_details`; [party.py L313–334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L313-L334) `set_address_details`; [party.py L1244–1249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1244-L1249) `is_company_address`; [address.py L168–176](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L168-L176) `render_address`; [party.py L38–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L38-L51) `<module>`

**Tests cited** `PartyTestCase.test_billing_address_outside_the_company_needs_address_read`

---

<a id="e-acc-gl-126"></a>

### E-ACC-GL-126 · Regional address dispatch

`integration` · trigger `called-by:_get_party_details` · applies to all transactions · confidence high

Resolve category from the party's category and billing and shipping or dispatch identifiers. For the supported purchase and sales transaction sets, temporarily set the company context and invoke regional enrichment. Region comes from company country, otherwise request country or system country. The last installed matching override wins. Without one the base extension does nothing. Return the two party address identifiers.

**Conditions**

- Only transaction types in `TRANSACTION_TYPES` invoke the regional handler.

**Settings**

- Company country selects regional behavior.

**Evidence** [party.py L336–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L336-L349) `set_address_details`; [party.py L352–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L352-L354) `get_regional_address_details`; [party.py L38–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L38-L51) `<module>`; [__init__.py L121–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L121-L133) `get_region`; [__init__.py L136–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L136-L155) `allow_regional`

---

<a id="e-acc-gl-127"></a>

### E-ACC-GL-127 · Indian party GST defaults

`integration` · trigger `called-by:get_regional_address_details` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice · India-specific · confidence high

The India Compliance callback returns no extra fields unless `company_gstin` is present or the company qualifies as Indian and registered. Resolve address fields by transaction side. Without the party address merge available party GST data, then recompute place of supply even if already present. For purchases lacking the reverse charge key, copy the supplier's reverse charge applicability when returned. For these sales types use customer address and billing address GSTIN. Purchases use supplier address and supplier GSTIN. Without the mapped address, only a nonempty string customer or supplier identifier triggers a master lookup. Copy any returned category and GSTIN to the working and returned details. See [E-ACC-GL-347](/kb/rules/e-acc-gl-3/#e-acc-gl-347) for the place calculation.

**Conditions**

- India Compliance is the selected India override for the transaction.
- Registration or company GST identity is required. Party lookup requires no party address. Supplier lookup requires a nonsales transaction without `is_reverse_charge`.
- The India address override runs only for Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice. Require a company GSTIN or an Indian company whose GST category differs from Unregistered.

**Evidence** [transaction.py L844–904](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L844-L904) `get_gst_details`; [party.py L352–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L352-L354) `get_regional_address_details`; [hooks.py L378–379](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L378-L379) `<module>`; [hooks.py L404–406](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L404-L406) `<module>`; [transaction.py L812–813](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L812-L813) `update_party_details`; [party.py L345–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L345-L349) `set_address_details`; [party.py L38–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L38-L51) `<module>`; [transaction.py L195–202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L195-L202) `is_indian_registered_company`; [transaction.py L860–874](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L860-L874) `get_gst_details`; [__init__.py L3–3](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L3-L3) `<module>`; [__init__.py L1488–1496](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1488-L1496) `<module>`; [get_item_details.py L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L41-L41) `<module>`; [transaction.py L975–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L975-L1017) `_get_address_fields`; [transaction.py L1020–1033](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1020-L1033) `get_party_gst_details`

---

<a id="e-acc-gl-128"></a>

### E-ACC-GL-128 · Indian tax suppression

`integration` · trigger `called-by:get_regional_address_details` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice · India-specific · confidence high

The India address override runs only for Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice. Require a company GSTIN or an Indian company whose GST category differs from Unregistered. Payment Entry is outside this hook and exits the shared helper before tax selection. Clear the template to empty text and tax rows to an empty list for any exclusion. A manual out-of-scope flag qualifies unless its reason is Opening Entry or Same GSTIN. For that manual exclusion also reset `is_reverse_charge` and `is_export_with_gst` to zero wherever defined. Equal populated company and party GSTINs qualify except for Asset Movement and nonreturn Material Transfer or Material Issue Stock Entries in the shared helper. Sales without export GST payment qualify for SEZ or for Overseas with place of supply 96-Other Countries. Nonsales qualify for Registered Composition or when both reverse charge and party GSTIN are absent. Otherwise continue to [E-ACC-GL-129](/kb/rules/e-acc-gl-2/#e-acc-gl-129).

**Conditions**

- India Compliance is the selected India override for the transaction.
- The GST routine passed its registration gate and the document is not Payment Entry. Any listed exclusion ends tax selection.
- The India address override runs only for Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice. Require a company GSTIN or an Indian company whose GST category differs from Unregistered.
- Only a manual exclusion clears GST payment flags. The other exclusions clear the template and rows without that reset.

**Evidence** [transaction.py L905–941](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L905-L941) `get_gst_details`; [party.py L352–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L352-L354) `get_regional_address_details`; [hooks.py L378–379](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L378-L379) `<module>`; [hooks.py L404–406](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L404-L406) `<module>`; [transaction.py L812–813](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L812-L813) `update_party_details`; [party.py L345–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L345-L349) `set_address_details`; [party.py L38–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L38-L51) `<module>`; [transaction.py L195–202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L195-L202) `is_indian_registered_company`; [transaction.py L860–874](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L860-L874) `get_gst_details`; [__init__.py L3–3](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L3-L3) `<module>`; [__init__.py L1488–1496](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1488-L1496) `<module>`; [get_item_details.py L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L41-L41) `<module>`; [transaction.py L1183–1184](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1183-L1184) `is_export_without_payment_of_gst`; [transaction.py L2080–2087](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2080-L2087) `untick_gst_payment`; [transaction.py L975–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L975-L1017) `_get_address_fields`; [__init__.py L95–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L95-L98) `<module>`; [__init__.py L580–581](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L580-L581) `is_overseas_doc`; [__init__.py L584–591](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L584-L591) `is_overseas_transaction`; [__init__.py L608–609](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L608-L609) `is_foreign_transaction`; [__init__.py L1537–1543](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1537-L1543) `is_outward_stock_entry`; [__init__.py L1546–1555](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1546-L1555) `is_inward_transaction`; [__init__.py L1558–1564](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1558-L1564) `is_same_gstin_allowed`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-gl-129"></a>

### E-ACC-GL-129 · Indian template selection

`integration` · trigger `called-by:get_regional_address_details` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice · India-specific · confidence high

The India address override runs only for Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice. Require a company GSTIN or an Indian company whose GST category differs from Unregistered. With no mapped address merge available party GST category and GSTIN as in [E-ACC-GL-127](/kb/rules/e-acc-gl-2/#e-acc-gl-127). Force a fresh place of supply under [E-ACC-GL-347](/kb/rules/e-acc-gl-3/#e-acc-gl-347). For nonsales only, copy the supplier reverse-charge setting if the key is absent and the lookup returns data. After [E-ACC-GL-128](/kb/rules/e-acc-gl-2/#e-acc-gl-128) exclusions, use Sales Taxes and Charges Template for sales, subcontracting or custom-address types, otherwise Purchase Taxes and Charges Template. Take a single company and populated category match without testing disabled status. On a miss require place and the mapped company GSTIN, then select an enabled India-default Tax Category matching interstate and reverse-charge truth values, followed by an enabled company template for that category. SEZ is interstate, otherwise compare the first two place characters with the source state under [E-ACC-GL-348](/kb/rules/e-acc-gl-3/#e-acc-gl-348). Neither lookup specifies a tie breaker. For either winner require select permission and a valid template type, then copy the template name and its tax rows in order without framework default and child linkage fields. A miss still returns prepared GST details.

**Conditions**

- India Compliance is the selected India override for the transaction.
- No earlier exclusion applies. The secondary choice needs no category match, place of supply and a company GST identity.
- The India address override runs only for Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt and Purchase Invoice. Require a company GSTIN or an Indian company whose GST category differs from Unregistered.
- The party lookup needs no address and a named party. Only a missing reverse-charge key on nonsales triggers supplier defaulting. A populated category enables the first lookup.

**Refused when**

- Missing select access or an unavailable named template denies tax retrieval.
- A master outside the sales and purchase template types causes a permission refusal.

**Evidence** [transaction.py L943–972](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L943-L972) `get_gst_details`; [party.py L352–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L352-L354) `get_regional_address_details`; [hooks.py L378–379](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L378-L379) `<module>`; [hooks.py L404–406](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L404-L406) `<module>`; [transaction.py L812–813](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L812-L813) `update_party_details`; [party.py L345–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L345-L349) `set_address_details`; [transaction.py L844–904](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L844-L904) `get_gst_details`; [party.py L38–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L38-L51) `<module>`; [transaction.py L195–202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L195-L202) `is_indian_registered_company`; [transaction.py L860–874](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L860-L874) `get_gst_details`; [__init__.py L3–3](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L3-L3) `<module>`; [__init__.py L1488–1496](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1488-L1496) `<module>`; [get_item_details.py L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L41-L41) `<module>`; [transaction.py L975–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L975-L1017) `_get_address_fields`; [transaction.py L1020–1033](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1020-L1033) `get_party_gst_details`; [transaction.py L1036–1046](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1036-L1046) `get_tax_template_based_on_category`; [transaction.py L1049–1070](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1049-L1070) `get_tax_template`; [transaction.py L628–643](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L628-L643) `is_inter_state_supply`; [transaction.py L646–676](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L646-L676) `get_source_state_code`; [accounts_controller.py L3933–3936](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3933-L3936) `get_taxes_and_charges`; [accounts_controller.py L3939–3959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3939-L3959) `_get_taxes_and_charges`; [accounts_controller.py L3890–3902](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3890-L3902) `validate_tax_master`; [__init__.py L216–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L216-L227) `_is_permitted`; [__init__.py L230–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L230-L232) `require_permission`; [__init__.py L256–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L256-L258) `_refuse`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-gl-130"></a>

### E-ACC-GL-130 · Contact preference

`defaulting` · trigger `called-by:_get_party_details` · applies to all transactions · confidence high

Prefer explicit contact. Otherwise choose one linked contact matching both party type and name and flagged primary or billing. Sort primary descending then billing descending. No candidate yields null. Complete the selected contact immediately. For a nonemployee result, a named contact supplies person, display name, email, mobile, phone, designation and department. With no selection clear all seven. When the result map itself identifies an Employee, override the selection with employee details and clear contact person and phone.

**Conditions**

- No explicit contact is supplied for the default search.
- Employee override depends on the result map, otherwise a populated contact enables the Contact lookup.

**Refused when**

- An unknown employee stops completion with the missing identity.

**Evidence** [party.py L394–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L394-L396) `set_contact_details`; [party.py L1196–1221](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1196-L1221) `get_default_contact`; [party.py L357–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L357-L391) `complete_contact_details`; [party.py L188–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L188-L188) `_get_party_details`; [employee.py L635–669](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L635-L669) `_get_contact_details`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-gl-131"></a>

### E-ACC-GL-131 · Contact fields

`defaulting` · trigger `called-by:set_contact_details` · applies to all transactions · confidence high

When the detail map itself identifies an Employee, copy the employee contact result and clear contact person and phone. Otherwise a named contact supplies its name, full display name, email, mobile, phone, designation and department. With neither condition clear all seven values. Merge into the detail map. Look up the employee by the party in that map. Copy employee name, cell number, designation and department. Take the first populated preferred, company or personal email, finally the user identifier.

**Conditions**

- Employee handling tests the map's `party_type`. Standard lookup requires `contact_person` on a nonemployee result.

**Refused when**

- An unknown employee stops completion with the missing identity.

**Evidence** [party.py L357–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L357-L391) `complete_contact_details`; [employee.py L635–669](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L635-L669) `_get_contact_details`

---

<a id="e-acc-gl-132"></a>

### E-ACC-GL-132 · Party master fields

`defaulting` · trigger `called-by:_get_party_details` · applies to all transactions · confidence high

Copy withholding category, withholding group and language. For Customer also copy customer name, group and territory, otherwise supplier name and group. Copy a populated default currency and, for customers only, default sales partner and commission rate. Falsy defaults do not overwrite current values.

**Conditions**

- Customer selects the sales fields. Each prefixed default must be truthy.

**Evidence** [party.py L399–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L399-L414) `set_other_values`

---

<a id="e-acc-gl-133"></a>

### E-ACC-GL-133 · Enabled master price list

`defaulting` · trigger `called-by:set_price_list` · applies to all transactions · confidence high

Prefer the party's enabled default list. Only customers may then fall back to an enabled Customer Group default. Missing groups, disabled candidates and noncustomers with no usable default yield no list. A price list passes the enabled check only with a populated name and a truthy cached enabled flag.

**Conditions**

- The group fallback requires a Customer and no enabled party default.

**Evidence** [party.py L417–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L417-L428) `get_default_price_list`; [price_list.py L144–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L144-L145) `is_price_list_enabled`

**Tests cited** `PartyTestCase.test_get_default_price_list_should_return_none_for_invalid_group`, `PartyTestCase.test_disabled_party_default_should_fall_back_to_given_price_list`

---

<a id="e-acc-gl-134"></a>

### E-ACC-GL-134 · Applicable price list permissions

`permission` · trigger `called-by:set_price_list` · applies to all transactions · confidence high

Sort Price List user permissions with defaults first. Keep records with no applicability restriction or matching the transaction type. With no transaction type, permissions scoped to another type do not apply.

**Conditions**

- Only unscoped or matching permissions participate.

**Evidence** [party.py L431–437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L431-L437) `get_permitted_price_lists`; [permissions.py L809–811](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L809-L811) `get_allowed_docs_for_doctype`; [permissions.py L814–825](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/permissions.py#L814-L825) `filter_allowed_docs_for_doctype`

**Tests cited** `PartyTestCase.test_fallback_should_not_pick_an_unpermitted_price_list`, `PartyTestCase.test_permission_for_another_doctype_should_not_apply`, `PartyTestCase.test_permission_for_another_doctype_should_not_apply_without_a_doctype`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-135"></a>

### E-ACC-GL-135 · Single permitted list

`defaulting` · trigger `called-by:set_price_list` · applies to all transactions · confidence high

If exactly one permission applies, use only that list, even for a point of sale. A usable permitted list must be enabled and marked selling for Customer or buying otherwise. When scanning multiple permitted alternatives the same test returns the first qualifying list, or none.

**Conditions**

- A single allowed list takes precedence. Usability requires enabled status and the party's side.

**Evidence** [party.py L440–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L440-L448) `get_usable_price_list`; [party.py L451–457](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L451-L457) `set_price_list`

**Tests cited** `PartyTestCase.test_a_single_permitted_price_list_should_fit_the_transaction`, `PartyTestCase.test_buying_transaction_should_not_take_a_selling_price_list`, `PartyTestCase.test_disabled_permitted_price_lists_should_clear_the_price_list`

---

<a id="e-acc-gl-136"></a>

### E-ACC-GL-136 · Point of sale pricing

`defaulting` · trigger `called-by:_get_party_details` · applies to all transactions · confidence high

With a customer and POS profile, unless there is exactly one permitted list, choose an enabled customer default first. Otherwise take the profile's selling list or the supplied list. This branch does not apply the multiple-permission replacement test. A price list passes the enabled check only with a populated name and a truthy cached enabled flag. The final enabled test still clears a disabled winner without another fallback.

**Conditions**

- The permitted count differs from one, pos is supplied and `party_type` is Customer.

**Settings**

- POS Profile `selling_price_list` precedes the caller's list.

**Evidence** [party.py L451–465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L451-L465) `set_price_list`; [price_list.py L144–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L144-L145) `is_price_list_enabled`; [party.py L473–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L473-L481) `set_price_list`

**Tests cited** `PartyTestCase.test_pos_price_list_should_be_kept`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-137"></a>

### E-ACC-GL-137 · Ordinary price list fallback

`defaulting` · trigger `called-by:_get_party_details` · applies to all transactions · confidence high

Outside the single-permission and customer POS branches prefer the enabled master default then the given list. Replace a populated choice outside a nonempty permission set with the first usable permitted list. With no candidate do not automatically choose among multiple permissions. A price list passes the enabled check only with a populated name and a truthy cached enabled flag. Permitted alternatives must be enabled and selling for Customer or buying otherwise. No usable alternative clears the choice.

**Conditions**

- There is no single applicable permission and no customer POS branch. Replacement requires a candidate, applicable permissions and absence from that set.

**Evidence** [party.py L451–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L451-L458) `set_price_list`; [party.py L466–471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L466-L471) `set_price_list`; [price_list.py L144–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L144-L145) `is_price_list_enabled`; [party.py L440–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L440-L448) `get_usable_price_list`; [party.py L473–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L473-L481) `set_price_list`

**Tests cited** `PartyTestCase.test_disabled_party_default_should_fall_back_to_given_price_list`, `PartyTestCase.test_fallback_should_not_pick_an_unpermitted_price_list`, `PartyTestCase.test_permitted_given_price_list_should_be_kept`, `PartyTestCase.test_permission_for_another_doctype_should_not_apply`, `PartyTestCase.test_buying_transaction_should_not_take_a_selling_price_list`, `PartyTestCase.test_permission_for_another_doctype_should_not_apply_without_a_doctype`

---

<a id="e-acc-gl-138"></a>

### E-ACC-GL-138 · Assign price list and currency

`state` · trigger `called-by:_get_party_details` · applies to all transactions · confidence high

Clear a disabled final choice without trying another. For a surviving choice also set `price_list_currency` from the cached list. Always write `selling_price_list` for Customer or `buying_price_list` otherwise, including a null choice. A cleared choice does not clear an existing currency here. A price list passes the enabled check only with a populated name and a truthy cached enabled flag.

**Conditions**

- The candidate must exist and be enabled for currency assignment.

**Evidence** [party.py L473–481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L473-L481) `set_price_list`; [price_list.py L144–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L144-L145) `is_price_list_enabled`

**Tests cited** `PartyTestCase.test_disabled_given_price_list_should_not_be_set`, `PartyTestCase.test_a_single_permitted_price_list_should_fit_the_transaction`, `PartyTestCase.test_pos_price_list_should_be_kept`, `PartyTestCase.test_disabled_permitted_price_lists_should_clear_the_price_list`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-139"></a>

### E-ACC-GL-139 · Ordinary and advance account response

`permission` · trigger `api:erpnext.accounts.party.get_party_account` · applies to Customer, Supplier, Student, Party Type · confidence high

Resolve the ordinary account and check permission if it exists. Normally return that scalar. With `include_advance`, a named Customer, Supplier or Student receives a list starting with the ordinary result, even if empty. Append an advance account only if resolved and authorized. Access means select for users restricted to selection and read otherwise. A missing ordinary account alone does not prevent the advance search.

**Conditions**

- The list path requires `include_advance`, a populated party and one of the three supported types.

**Refused when**

- Missing access denies account selection or reading with a generic permission error.

**Evidence** [party.py L502–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L502-L524) `get_party_account`; [party.py L570–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L570-L576) `check_account_permission`

**Tests cited** `PartyTestCase.test_party_account_lookup_refreshes_after_changes`

---

<a id="e-acc-gl-140"></a>

### E-ACC-GL-140 · Account lookup inputs

`validation` · trigger `called-by:get_party_account` · applies to Party Type, Party Account · confidence high

Party type and company must be supplied before account resolution. Missing type takes precedence over missing company.

**Refused when**

- Missing party type stops lookup and requests a type.
- Missing company stops lookup and asks the user to select a company.

**Evidence** [party.py L527–532](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L527-L532) `find_party_account`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-141"></a>

### E-ACC-GL-141 · Regular account hierarchy

`defaulting` · trigger `called-by:get_party_account` · applies to Party Type, Party Account · confidence high

Without a named Customer or Supplier use the company receivable or payable default respectively and skip the party path. Otherwise look first at the party's company mapping. For Customer and Supplier only, a miss tries their corresponding group mapping then the company default.

**Conditions**

- Customer and Supplier receive group and company fallback only after a miss. Other types start with the party mapping.

**Settings**

- Company `default_receivable_account` and `default_payable_account` supply the ordinary defaults.

**Evidence** [party.py L534–552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L534-L552) `find_party_account`

**Tests cited** `PartyTestCase.test_party_account_lookup_refreshes_after_changes`

---

<a id="e-acc-gl-142"></a>

### E-ACC-GL-142 · Historical account override

`defaulting` · trigger `called-by:get_party_account` · applies to Party Type, Party Account · confidence high

In the party lookup branch, if a prior GL currency exists and the candidate is absent or its stored currency differs, replace the candidate with a historical GL account. If still absent, read the Party Type account classification and fetch the company default named from that lowercased type. A compatible candidate remains unchanged. The historical account and currency lookups are independent unordered single-row queries for submitted live GL entries of that company and party pair. The candidate comparison uses the stored account currency directly.

**Conditions**

- The unnamed Customer or Supplier shortcut was not used. Historical substitution requires `existing_gle_currency` and a missing or incompatible account.

**Evidence** [party.py L534–541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L534-L541) `find_party_account`; [party.py L554–567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L554-L567) `find_party_account`; [party.py L621–642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L621-L642) `get_party_gle_currency`; [party.py L645–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L645-L666) `get_party_gle_account`

---

<a id="e-acc-gl-143"></a>

### E-ACC-GL-143 · Account disclosure

`permission` · trigger `called-by:get_party_account` · applies to Party Type, Party Account · confidence high

For each resolved account require select permission for users with only select access and read permission otherwise. Success returns silently. A failure does not reveal the account identity.

**Conditions**

- A resolved account needs the applicable permission.

**Refused when**

- Missing access denies account selection or reading with a generic permission error.

**Evidence** [party.py L570–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L570-L576) `check_account_permission`

**Tests cited** `PartyTestCase.test_party_account_lookup_refreshes_after_changes`

---

<a id="e-acc-gl-144"></a>

### E-ACC-GL-144 · Advance account hierarchy

`defaulting` · trigger `called-by:get_party_account` · applies to Party Type, Party Account · confidence high

Try `advance_account` on the party mapping first, then the Customer Group for Customer or Supplier Group for every other type. Finally use the company advance received default for Customer or advance paid default otherwise. This branch does not apply a historical currency override. The public lookup enters this path only for a named Customer, Supplier or Student when advance inclusion is requested. Student takes the supplier-side fallbacks.

**Conditions**

- Group lookup requires a missing party mapping. Company lookup requires both earlier attempts to fail.
- Public disclosure also requires permission on any returned account.

**Settings**

- Company `default_advance_received_account` and `default_advance_paid_account` are last choices.

**Evidence** [party.py L579–593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L579-L593) `get_party_advance_account`; [party.py L515–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L515-L524) `get_party_account`

---

<a id="e-acc-gl-145"></a>

### E-ACC-GL-145 · Mapping cache

`defaulting` · trigger `called-by:get_party_account` · applies to Party Type, Party Account · confidence high

Fetch at most one Party Account for parent type, name and company, loading ordinary and advance fields together. Return the requested field, defaulting to account, or null without a row. Reload if either parent or child cache lacks the same result object.

**Conditions**

- Reuse requires an existing parent cache key pointing to the same object as the child cache.

**Porting notes**

- Caches must invalidate on parent save, direct child update and rollback.

**Evidence** [party.py L596–610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L596-L610) `get_party_account_from_settings`

**Tests cited** `PartyTestCase.test_party_account_lookup_refreshes_after_changes`

---

<a id="e-acc-gl-146"></a>

### E-ACC-GL-146 · Resolved account currency

`defaulting` · trigger `called-by:get_party_account_currency` · applies to Party Type, Party Account · confidence high

Cache the stored currency of the internally resolved account by party type, party and company. Resolve through `find_party_account` without the public account disclosure step.

**Evidence** [party.py L613–618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L613-L618) `get_party_account_currency`; [party.py L614–616](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L614-L616) `get_party_account_currency.generator`

---

<a id="e-acc-gl-147"></a>

### E-ACC-GL-147 · Historical posting identity

`defaulting` · trigger `called-by:find_party_account` · applies to Party Type, Party Account · confidence high

For each of currency and account independently take one submitted, uncancelled GL row matching company and both party fields. Return null on a miss. Cache locally by party type, name and company, regenerating null results.

**Conditions**

- A match requires docstatus equal to 1 and `is_cancelled` equal to 0.

**Porting notes**

- Neither query orders rows. With mixed history there is no guarantee that the results originate on the same row.

**Evidence** [party.py L621–642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L621-L642) `get_party_gle_currency`; [party.py L622–638](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L622-L638) `get_party_gle_currency.generator`; [party.py L645–666](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L645-L666) `get_party_gle_account`; [party.py L646–662](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L646-L662) `get_party_gle_account.generator`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-148"></a>

### E-ACC-GL-148 · Stable settlement currency

`validation` · trigger `called-by:validate_party_gle_currency` · applies to GL Entry, Party Type, Party Account · confidence high

When the proposed account currency is absent resolve it from the party account. Compare with any existing GL currency in this company. Missing history permits the choice. Use one unordered live submitted GL currency for the same company and party pair. GL validation calls this only for uncancelled rows with a complete party outside reposts and closing vouchers. Party account validation also calls it for each mapping.

**Conditions**

- A historical currency exists and differs from the proposed or resolved one.

**Refused when**

- A mismatch blocks use and asks for a receivable or payable account in the party's historical currency.

**Evidence** [party.py L669–687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L669-L687) `validate_party_gle_currency`; [party.py L621–642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L621-L642) `get_party_gle_currency`; [party.py L690–702](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L690-L702) `validate_party_accounts`; [gl_entry.py L78–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L78-L88) `GLEntry.validate`; [gl_entry.py L275–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L275-L284) `GLEntry.validate_currency`; [gl_entry.py L293–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L293-L294) `GLEntry.validate_currency`

---

<a id="e-acc-gl-149"></a>

### E-ACC-GL-149 · Billing currency options

`validation` · trigger `validate` · applies to Party Type, Party Account · confidence high

Validate account rows first, treating Customer Group as Customer for that step. For each account check historical currency with the document's actual type and row company. Compare billing currency with account currency and the default company's currency, using the row company's currency only when no default company is configured. Skip the billing check if any currency is empty.

**Conditions**

- All three currencies are present and `default_currency` differs from both permitted choices.

**Refused when**

- A different billing currency blocks validation and identifies the two permitted currency sources.

**Evidence** [party.py L690–713](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L690-L713) `validate_party_accounts`

---

<a id="e-acc-gl-150"></a>

### E-ACC-GL-150 · One mapping per company

`validation` · trigger `validate` · applies to Customer, Supplier, Customer Group, Supplier Group, Party Account · confidence high

Track company identities across the party's account rows. A company may occur only once even if the ordinary and advance accounts differ. Customer Group checks its rows as Customer and Supplier Group as Supplier.

**Conditions**

- A row repeats a company already seen.

**Refused when**

- Duplicate company mappings are refused and the master is identified.

**Evidence** [party.py L716–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L716-L726) `validate_party_account_rows`; [customer_group.py L51–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.py#L51-L51) `CustomerGroup.validate`; [supplier_group.py L36–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.py#L36-L39) `SupplierGroup.validate`; [party.py L690–691](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L690-L691) `validate_party_accounts`

---

<a id="e-acc-gl-151"></a>

### E-ACC-GL-151 · Party account ownership and leaf

`validation` · trigger `validate` · applies to Customer, Supplier, Customer Group, Supplier Group, Party Account · confidence high

Check each supplied ordinary account then each supplied advance account within the row. Each must belong to the row company and be a leaf. Skip empty fields. Customer Group checks its rows as Customer and Supplier Group as Supplier.

**Conditions**

- The account being tested is populated.

**Refused when**

- An ownership mismatch blocks saving with row, account role and company.
- A group selection blocks saving and requests a single account for that role and row.

**Evidence** [party.py L728–734](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L728-L734) `validate_party_account_rows`; [accounts_controller.py L4000–4016](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4000-L4016) `validate_account_head`; [customer_group.py L51–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.py#L51-L51) `CustomerGroup.validate`; [supplier_group.py L36–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.py#L36-L39) `SupplierGroup.validate`; [party.py L690–691](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L690-L691) `validate_party_accounts`

---

<a id="e-acc-gl-152"></a>

### E-ACC-GL-152 · Enabled party accounts

`validation` · trigger `validate` · applies to Customer, Supplier, Customer Group, Supplier Group, Party Account · confidence high

Check disabled status after validating the account head for each populated ordinary and advance account. Once both pass, check classification for the row. Customer Group checks its rows as Customer and Supplier Group as Supplier.

**Conditions**

- A populated account is disabled.

**Refused when**

- A disabled account blocks saving with its row and identity.

**Evidence** [party.py L728–741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L728-L741) `validate_party_account_rows`; [customer_group.py L51–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.py#L51-L51) `CustomerGroup.validate`; [supplier_group.py L36–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.py#L36-L39) `SupplierGroup.validate`; [party.py L690–691](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L690-L691) `validate_party_accounts`

---

<a id="e-acc-gl-153"></a>

### E-ACC-GL-153 · Party account classification

`validation` · trigger `validate` · applies to Customer, Supplier, Customer Group, Supplier Group, Party Account · confidence high

Both ordinary and advance accounts must match the account type configured on Party Type. Missing account fields are skipped. Cache the expected type locally per party type, with an empty string for an unset classification. Customer Group checks its rows as Customer and Supplier Group as Supplier.

**Conditions**

- A populated account has a different `account_type` from the expected classification.

**Refused when**

- A mismatch stops validation with the row, account and required classification.

**Evidence** [party.py L744–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L744-L753) `validate_party_account_type`; [__init__.py L109–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L109-L118) `get_party_account_type`; [customer_group.py L51–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.py#L51-L51) `CustomerGroup.validate`; [supplier_group.py L36–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.py#L36-L39) `SupplierGroup.validate`; [party.py L690–691](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L690-L691) `validate_party_accounts`

---

<a id="e-acc-gl-154"></a>

### E-ACC-GL-154 · Add a party mapping

`state` · trigger `called-by:add_party_account` · applies to Party Type, Party Account · confidence high

Load the master and compare account names across all existing rows without comparing companies. Only if no name matches append the supplied company and account and save. An existing name causes no write.

**Conditions**

- No row has the supplied account.

**Evidence** [party.py L1224–1236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1224-L1236) `add_party_account`

---

<a id="e-acc-gl-155"></a>

### E-ACC-GL-155 · Merge currency compatibility

`validation` · trigger `called-by:validate_party_currency_before_merging` · applies to Party Type, Party Account · confidence high

Compare the two parties' historical currencies separately for every company. Missing history on either side or equal currencies pass. A difference in any one company prevents the merge. Each side uses a single unordered submitted live GL row for the company and party pair.

**Conditions**

- Both parties have a populated historical currency in the same company and the currencies differ.

**Refused when**

- Merging is refused with both party names and the company whose posting currencies conflict.

**Evidence** [party.py L1252–1267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1252-L1267) `validate_party_currency_before_merging`; [party.py L621–642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L621-L642) `get_party_gle_currency`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-156"></a>

### E-ACC-GL-156 · Invoice maturity

`defaulting` · trigger `api:erpnext.accounts.party.get_due_date` · applies to all transactions · confidence high

Return null unless a party and bill or posting date are available. Start with bill date in preference to posting date. Prefer an explicit template, otherwise look up party terms. If still absent for Supplier retry the supplier group's terms. Return the resulting template date as year-month-day text or leave the original base value unchanged without terms. The ordinary lookup checks Customer or Supplier, its named group and then company in that order. Other types can still use an explicit template or the base date.

**Conditions**

- The party and at least one date exist. Supplier fallback needs no earlier template.

**Evidence** [party.py L756–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L756-L775) `get_due_date`; [party.py L926–950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L926-L950) `get_payment_terms_template`

**Tests cited** `PartyTestCase.test_zero_credit_days_template_should_limit_the_due_date`

**Audit** round 2: faithful

---

<a id="e-acc-gl-157"></a>

### E-ACC-GL-157 · Terms precedence

`defaulting` · trigger `api:erpnext.accounts.party.get_payment_terms_template` · applies to Customer, Supplier · confidence high

Only Customer and Supplier receive terms. Use `payment_terms` on the master, then on its named group, then on a supplied company. Return no template when none is populated.

**Conditions**

- Group lookup requires an empty master choice and a group. Company fallback requires no earlier result and a company.

**Settings**

- Company `payment_terms` is the last fallback.

**Evidence** [party.py L926–950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L926-L950) `get_payment_terms_template`

---

<a id="e-acc-gl-158"></a>

### E-ACC-GL-158 · Sequential maturity dates

`calculation` · trigger `called-by:get_due_date` · applies to Customer, Supplier · confidence high

Start at bill date or posting date and process terms in stored order. For invoice-day terms add credit days to the running date. For end-of-month day terms add credit days to that date's month end. For other bases add credit months to the running date and take the resulting month end. Never move the running date backward.

**Conditions**

- Each term uses its own `due_date_based_on` branch.

**Steps**

1. Initialize the running date from bill date or posting date.
2. Apply each term to the running date and retain the later value.
3. Return the final date after every term.

**Edge cases**

- Zero credit days on the invoice-day basis keep the running date unchanged.

**Formula**

Next due date = max(current due date, candidate calculated from current due date).

**Evidence** [party.py L778–796](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L778-L796) `get_due_date_from_template`

**Tests cited** `PartyTestCase.test_zero_credit_days_template_should_limit_the_due_date`

---

<a id="e-acc-gl-159"></a>

### E-ACC-GL-159 · Minimum due date

`validation` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence high

Compare calendar due date against the supplied posting date even when bill date differs. Equality passes and continues to template validation. Label the lower bound as supplier invoice date for Purchase Invoice, posting date for Sales Invoice and generic date otherwise. Invoice schedule validation skips returns, POS and the default-terms bypass. It passes sales posting date or purchase bill date falling back to posting date. Import replaces an earlier due date with that boundary and skips this helper in that case. Missing date inputs to the calendar converter use today.

**Conditions**

- The due date precedes the `posting_date` argument.
- The invoice schedule path requires a nonreturn, non-POS Sales Invoice or Purchase Invoice without the default-terms bypass and no early-date import correction.

**Refused when**

- An earlier maturity is refused with the applicable date label.

**Evidence** [party.py L799–810](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L799-L810) `validate_due_date`; [accounts_controller.py L808–827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L808-L827) `AccountsController.validate_invoice_documents_schedule`; [accounts_controller.py L834–838](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L834-L838) `AccountsController.validate_all_documents_schedule`; [accounts_controller.py L1250–1273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1250-L1273) `AccountsController.validate_due_date`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

---

<a id="e-acc-gl-160"></a>

### E-ACC-GL-160 · Credit extension authority

`permission` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence high

Without a template or calculated limit return immediately. A date beyond the calculated due date is permitted with a warning only for the configured credit controller. The warning reports excess days and describes supplier credit for Purchase Invoice or customer credit otherwise. Equality passes silently. Invoice schedule validation skips returns, POS and the default-terms bypass. It passes sales posting date or purchase bill date falling back to posting date. Import replaces an earlier due date with that boundary and skips this helper in that case. Missing date inputs to the calendar converter use today. Paid purchases, POS sales, opening invoices and returns first clear the terms template and schedule. The ordinary limit uses the running calculation in [E-ACC-GL-158](/kb/rules/e-acc-gl-2/#e-acc-gl-158).

**Conditions**

- A template and calculated date exist and due date is strictly later. Warning requires membership in the configured role.
- The invoice schedule path requires a nonreturn, non-POS Sales Invoice or Purchase Invoice without the default-terms bypass and no early-date import correction.

**Settings**

- Accounts Settings `credit_controller` authorizes extensions.

**Refused when**

- A user lacking the controller role cannot exceed the limit and is shown the last permitted date.

**Evidence** [party.py L813–832](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L813-L832) `validate_due_date_with_template`; [accounts_controller.py L808–827](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L808-L827) `AccountsController.validate_invoice_documents_schedule`; [accounts_controller.py L834–838](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L834-L838) `AccountsController.validate_all_documents_schedule`; [accounts_controller.py L1250–1273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1250-L1273) `AccountsController.validate_due_date`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`; [party.py L778–796](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L778-L796) `get_due_date_from_template`

**Tests cited** `PartyTestCase.test_zero_credit_days_template_should_limit_the_due_date`

---

<a id="e-acc-gl-161"></a>

### E-ACC-GL-161 · Address category priority

`defaulting` · trigger `api:erpnext.accounts.party.get_address_tax_category` · applies to all transactions · confidence high

Start with the supplied category or, if absent with a named party, look up its category. A populated category on the selected address supersedes this value. Shipping Address selects shipping exclusively and every other setting selects billing exclusively. Missing address or category retains the fallback. Return text. Billing Address is the configured default.

**Conditions**

- The selected address must exist and supply a nonempty category to override.

**Settings**

- Accounts Settings `determine_address_tax_category_from` selects the address.

**Evidence** [party.py L835–857](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L835-L857) `get_address_tax_category`; [accounts_settings.json L124–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L124-L131) `<module>`

**Tests cited** `PartyTestCase.test_address_without_tax_category_should_fall_back_to_the_party`

---

<a id="e-acc-gl-162"></a>

### E-ACC-GL-162 · Party category fallback

`permission` · trigger `called-by:get_address_tax_category` · applies to all transactions · confidence high

Customer and Supplier require select access before reading their tax categories. If no category results, including for other types, use the supplied profile's category if available. Otherwise return the empty result.

**Conditions**

- Party reading requires Customer or Supplier. POS fallback requires a profile and absent category.

**Refused when**

- Missing select permission denies access to the party category.

**Evidence** [party.py L860–869](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L860-L869) `get_party_tax_category`

**Tests cited** `PartyTestCase.test_address_without_tax_category_should_fall_back_to_the_party`

---

<a id="e-acc-gl-163"></a>

### E-ACC-GL-163 · Tax rule arguments

`defaulting` · trigger `api:erpnext.accounts.party.set_taxes` · applies to all transactions · confidence high

Start with party under its normalized type key and company. Include populated tax category and group inputs. Fetch the supplier group for a named Supplier if omitted. Customer, Lead, Prospect and CRM Deal select sales rules. For the latter three remove their specific key and set customer to null. All other types select purchase rules. Add the integer shopping cart flag only when its input is truthy and return the template selected for posting date. Before selecting the transaction side, merge address data. If either address is supplied use the pair as given, rejecting truthy non-string identifiers. Otherwise select one enabled linked address per role, ordered by primary or shipping flag descending respectively. Include city, county, state, postal code and country under each available address prefix. These inputs participate in filtering and ranking under [E-ACC-GL-165](/kb/rules/e-acc-gl-2/#e-acc-gl-165).

**Conditions**

- Supplier lookup requires a named supplier without a group. Optional filters require populated inputs.
- Default address lookups require two empty inputs. Each supplied truthy address must be a string.

**Refused when**

- A nonstring address is rejected as an invalid address with a permission failure.

**Evidence** [party.py L872–901](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L872-L901) `set_taxes`; [party.py L911–923](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L911-L923) `set_taxes`; [party.py L902–909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L902-L909) `set_taxes`; [tax_rule.py L165–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L165-L166) `get_tax_rule_party_details`; [tax_rule.py L169–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L169-L182) `get_party_address_names`; [tax_rule.py L185–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L185-L193) `get_address_details`; [tax_rule.py L196–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L196-L204) `get_address_fields`; [tax_rule.py L232–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L232-L256) `get_tax_template`; [address.py L143–160](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L143-L160) `get_default_address`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-gl-164"></a>

### E-ACC-GL-164 · Tax geography

`defaulting` · trigger `called-by:set_taxes` · applies to all transactions · confidence high

If either address is supplied, use that explicit pair without filling the missing member. Otherwise retrieve default party billing and shipping addresses. For each present address add city, county, state, postal code and country with the appropriate billing or shipping prefix. The two default searches each take one enabled linked address by party type and name, ordered descending by primary and shipping flag respectively. An unflagged address can win either search.

**Conditions**

- Default lookup requires both inputs empty. Each supplied nonempty address must be a string.

**Refused when**

- A nonstring address is rejected as an invalid address with a permission failure.

**Evidence** [party.py L902–909](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L902-L909) `set_taxes`; [tax_rule.py L165–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L165-L166) `get_tax_rule_party_details`; [tax_rule.py L169–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L169-L182) `get_party_address_names`; [tax_rule.py L185–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L185-L193) `get_address_details`; [tax_rule.py L196–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L196-L204) `get_address_fields`; [address.py L143–160](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L143-L160) `get_default_address`

---

<a id="e-acc-gl-165"></a>

### E-ACC-GL-165 · Rank matching tax rules

`defaulting` · trigger `called-by:set_taxes` · applies to all transactions · confidence high

With posting date accept inclusive open-ended ranges, otherwise require both endpoints null. Shopping cart and tax category require exact matches, normalizing empty category. Group fields accept blank or values from the group's parent lookup, other supplied keys accept blank or the requested value. Rank by descending count of truthy matching fields then descending priority. Use the winning sales template or else purchase template. Return null if no rule or the selected template is disabled, without retrying lower ranks. Include the supplied group itself and every enclosing group using inclusive tree bounds in ascending left-bound order. Ignore keys absent from the arguments except that tax category defaults to empty. The disabled lookup uses the winning rule’s tax type.

**Conditions**

- The winning template must not have disabled equal to 1.

**Porting notes**

- There is no final tie breaker.

**Evidence** [party.py L920–923](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L920-L923) `set_taxes`; [tax_rule.py L207–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L207-L275) `get_tax_template`; [customer_group.py L101–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.py#L101-L108) `get_parent_customer_groups`; [supplier_group.py L78–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.py#L78-L85) `get_parent_supplier_groups`

---

<a id="e-acc-gl-166"></a>

### E-ACC-GL-166 · Disabled party

`validation` · trigger `validate` · applies to GL Entry · confidence high

Unless `ignore_party_validation` is set, check a named Customer or Supplier for disablement before any frozen-party exception. Other types and incomplete party pairs bypass this check. GL validation skips this check for reposts and Period Closing Voucher.

**Conditions**

- The request permits validation, both party fields exist, the type is Customer or Supplier and disabled is true.
- The GL caller requires false `from_repost` and a voucher other than Period Closing Voucher.

**Refused when**

- A disabled master blocks use and identifies the party.

**Evidence** [party.py L953–961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L953-L961) `validate_party_frozen_disabled`; [gl_entry.py L78–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L78-L90) `GLEntry.validate`; [gl_entry.py L271–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L271-L273) `GLEntry.validate_party`

---

<a id="e-acc-gl-167"></a>

### E-ACC-GL-167 · Frozen party

`permission` · trigger `validate` · applies to GL Entry · confidence high

For an enabled named Customer or Supplier marked frozen, require membership in the company's permitted role. Missing party data or a request to bypass party validation skips the check. GL validation skips this check for reposts and Period Closing Voucher.

**Conditions**

- Both party fields exist, `ignore_party_validation` is false, the master is Customer or Supplier and `is_frozen` is true after the disabled check.
- The GL caller requires false `from_repost` and a voucher other than Period Closing Voucher.

**Settings**

- Company `role_allowed_for_frozen_entries` permits use of frozen parties.

**Refused when**

- A user lacking the override role cannot use the identified frozen party.

**Evidence** [party.py L953–959](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L953-L959) `validate_party_frozen_disabled`; [party.py L962–967](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L962-L967) `validate_party_frozen_disabled`; [gl_entry.py L78–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L78-L90) `GLEntry.validate`; [gl_entry.py L271–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L271-L273) `GLEntry.validate_party`

---

<a id="e-acc-gl-168"></a>

### E-ACC-GL-168 · Inactive employee warning

`validation` · trigger `validate` · applies to GL Entry · confidence high

For a named Employee whose status differs from Active, alert the user that the employee is inactive and continue. No alert runs for incomplete party data or bypassed party validation. GL validation skips this check for reposts and Period Closing Voucher.

**Conditions**

- The request has not set `ignore_party_validation` and a named Employee has nonactive status.
- The GL caller requires false `from_repost` and a voucher other than Period Closing Voucher.

**Evidence** [party.py L953–958](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L953-L958) `validate_party_frozen_disabled`; [party.py L969–971](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L969-L971) `validate_party_frozen_disabled`; [gl_entry.py L78–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L78-L90) `GLEntry.validate`; [gl_entry.py L271–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L271-L273) `GLEntry.validate_party`

---

<a id="e-acc-gl-169"></a>

### E-ACC-GL-169 · Registered party types

`validation` · trigger `validate` · applies to GL Entry · confidence high

For a live entry validate every populated party type against the Party Type registry even without a party name. Cancelled entries and reversals bypass this registry test. GL validation skips this check for reposts and Period Closing Voucher. On live reversals the separate account test still rejects a complete party pair on any populated account classification other than Receivable, Payable or Equity. The registry test itself is independent of the party freeze bypass.

**Conditions**

- The GL caller excludes reposts and Period Closing Voucher. Registry rejection requires an uncancelled nonreversal with a populated, unregistered party type.
- The separate account rejection requires both party fields and a populated account classification outside Receivable, Payable and Equity on a live row.

**Refused when**

- An unknown type stops validation and identifies the unregistered value.
- The user is told that the account cannot take party data and is directed toward receivable or payable accounts, although Equity also passes.

**Evidence** [party.py L974–983](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L974-L983) `validate_account_party_type`; [gl_entry.py L78–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L78-L90) `GLEntry.validate`; [gl_entry.py L271–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L271-L273) `GLEntry.validate_party`; [party.py L985–992](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L985-L992) `validate_account_party_type`; [party.py L953–955](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L953-L955) `validate_party_frozen_disabled`

**Tests cited** `TestGLEntry.test_unregistered_party_type_is_rejected_without_a_party`, `TestGLEntry.test_unregistered_party_type_on_untyped_account_is_rejected`, `TestGLEntry.test_immutable_ledger_can_reverse_historical_unregistered_party`

**Audit** round 1: inaccurate, then corrected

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

`report` · trigger `report:Party dashboard` · applies to Customer, Supplier · confidence high

Require invoice read access ignoring shares, using Sales Invoice for Customer and Purchase Invoice otherwise. Return null without it. Enumerate distinct accessible companies with submitted invoices for the party across all dates. For each show party account currency and the sum of submitted invoice totals inside today's fiscal year inclusive, defaulting to zero. Choose base totals when the account currency matches company default and ordinary totals otherwise.

**Conditions**

- The user has general invoice read access. Only companies with submitted invoices appear.

**Steps**

1. Check invoice read authority independently of shares.
2. Select the companies and calculate grouped totals within the current fiscal year.
3. Choose each displayed total according to account and company currencies.

**Porting notes**

- The grouped totals use an unrestricted aggregate after the separate company selection.

**Formula**

Annual billing = sum of `base_grand_total` for company currency, otherwise sum of `grand_total`.

**Evidence** [party.py L995–1025](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L995-L1025) `get_dashboard_info`; [party.py L1043–1048](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1043-L1048) `get_dashboard_info`; [party.py L1062–1070](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1062-L1070) `get_dashboard_info`; [party.py L1076–1080](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1076-L1080) `get_dashboard_info`

---

<a id="e-acc-gl-172"></a>

### E-ACC-GL-172 · Loyalty on dashboard

`report` · trigger `report:Party dashboard` · applies to Customer, Supplier · confidence high

For Customer only, sum loyalty points by company where expiry is today or later. Include a points field only if the aggregate map is nonempty. A company missing from a nonempty map receives null. There is no program filter. Only expose results after the invoice read check excluding shares, and only for companies returned by the permission-filtered distinct submitted invoice lookup.

**Conditions**

- The party is Customer and the grouped lookup is nonempty for display.
- Invoice read permission and a visible submitted invoice for the company are required.

**Formula**

Company points = sum of unexpired `loyalty_points`.

**Evidence** [party.py L1027–1041](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1027-L1041) `get_dashboard_info`; [party.py L1073–1074](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1073-L1074) `get_dashboard_info`; [party.py L1082–1083](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1082-L1083) `get_dashboard_info`; [party.py L995–1007](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L995-L1007) `get_dashboard_info`; [party.py L1062–1064](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1062-L1064) `get_dashboard_info`; [__init__.py L1384–1404](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1384-L1404) `get_list`

**Audit** round 2: incomplete

---

<a id="e-acc-gl-173"></a>

### E-ACC-GL-173 · Unpaid or advance balance

`report` · trigger `report:Party dashboard` · applies to Customer, Supplier · confidence high

Aggregate uncancelled GL amounts for both party fields by company without a date filter. Default missing balances to zero and reverse the sign for Supplier. Keep the signed unpaid figure. Present a negative balance as an absolute advance paid for Supplier or received otherwise. Zero and positive balances display as unpaid. Only expose results after the invoice read check excluding shares, and only for companies returned by the permission-filtered distinct submitted invoice lookup.

**Conditions**

- Supplier changes sign. A negative signed balance selects the advance presentation.
- Invoice read permission and a visible submitted invoice for the company are required.

**Formula**

Balance = sum of `debit_in_account_currency` − sum of `credit_in_account_currency`, negated for Supplier. Display magnitude = absolute balance.

**Evidence** [party.py L1050–1064](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1050-L1064) `get_dashboard_info`; [party.py L1071–1099](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1071-L1099) `get_dashboard_info`; [party.py L995–1007](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L995-L1007) `get_dashboard_info`; [party.py L1062–1064](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1062-L1064) `get_dashboard_info`; [__init__.py L1384–1404](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1384-L1404) `get_list`

---

<a id="e-acc-gl-174"></a>

### E-ACC-GL-174 · Advance population

`report` · trigger `called-by:get_partywise_advanced_payment_amount` · applies to Payment Ledger Entry · confidence high

Join linked payment rows to accounts matching the Party Type's account classification, filter by supplied party types, group by party and exclude invoice types from hooks when configured. Optional company and party narrow the set. With cutoff require posting on or before it. Future-payment mode also accepts creation calendar date on or before cutoff even if posted later.

**Conditions**

- Account type matches, delinked equals 0 and each supplied filter passes.

**Settings**

- The `invoice_doctypes` hook lists Sales Invoice and Purchase Invoice.

**Evidence** [party.py L1136–1166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1136-L1166) `get_partywise_advanced_payment_amount`; [hooks.py L636–636](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L636-L636) `<module>`

---

<a id="e-acc-gl-175"></a>

### E-ACC-GL-175 · Advance totals

`calculation` · trigger `called-by:get_partywise_advanced_payment_amount` · applies to Payment Ledger Entry · confidence high

For Payable use liability accounts for ordinary advances and asset accounts for separate advances. Reverse these roles otherwise. On ordinary accounts take only negative rows whose opposing number equals their own number. On separate accounts net all signs by party and account and include only negative group totals. Combine magnitudes by party. Apply the linked-row, party type, matching account classification, hook exclusions and optional date, company and party filters of [E-ACC-GL-174](/kb/rules/e-acc-gl-2/#e-acc-gl-174) to both queries. A party with no qualifying sum is absent.

**Conditions**

- Ordinary rows must be negative and self-referenced by number. Separate account groups must net negative.

**Formula**

Party advance = absolute ordinary sum + sum of absolute negative separate account totals in company amounts.

**Evidence** [party.py L1168–1193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1168-L1193) `get_partywise_advanced_payment_amount`; [party.py L1136–1166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1136-L1166) `get_partywise_advanced_payment_amount`

---

<a id="e-acc-gl-176"></a>

### E-ACC-GL-176 · Fiscal year endpoint

`defaulting` · trigger `api:erpnext.accounts.utils.get_fiscal_year` · applies to Fiscal Year · confidence high

Parse string `raise_on_missing` and legacy boolean arguments as JSON. A non-null legacy argument overrides the former with its inverse. Return the first matching result or false for a suppressed miss. When truncation is requested split the indexed name on hyphens and keep the last two characters of each part, rejoining and retaining both dates. A missing year normally raises, and verbosity defaults to displaying the failure. With neither selector the first record is a mapping even if positional output was requested. An empty unrestricted result returns false.

**Conditions**

- A supplied legacy argument takes precedence. Truncation requires a result and a truthy truncate flag.

**Refused when**

- An unsuppressed miss blocks the request and reports absence of an active fiscal year for the date.

**Edge cases**

- The truncation path expects positional results even if mapping output was requested.

**Evidence** [utils.py L65–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L65-L96) `get_fiscal_year`; [utils.py L99–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L99-L130) `get_fiscal_years`; [utils.py L132–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L132-L144) `get_fiscal_years`

---

<a id="e-acc-gl-177"></a>

### E-ACC-GL-177 · Fiscal year filter

`report` · trigger `api:erpnext.accounts.utils.get_fiscal_year_filter_field` · applies to Fiscal Year · confidence high

Return a Between selection control with query values enabled. Each available company year supplies its name as label and value and its start and end dates as a pair of year-month-day strings. No years yields empty options.

**Evidence** [utils.py L173–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L173-L188) `get_fiscal_year_filter_field`

---

<a id="e-acc-gl-178"></a>

### E-ACC-GL-178 · Active fiscal year order

`defaulting` · trigger `called-by:get_fiscal_year` · applies to Fiscal Year · confidence high

Cache enabled years by company. Without a company include all enabled years. With one, include years assigned to that company and years with no assignments at all, putting explicit matches first. Within that order sort by descending start date. Cache name and both boundaries.

**Conditions**

- A falsy cache result triggers a new lookup. Company filtering requires a company.

**Porting notes**

- An empty cached list is queried again.

**Evidence** [utils.py L147–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L147-L170) `_get_fiscal_years`

---

<a id="e-acc-gl-179"></a>

### E-ACC-GL-179 · First fiscal match

`defaulting` · trigger `called-by:get_fiscal_year` · applies to Fiscal Year · confidence high

Normalize a supplied transaction date. With no date or year selector return all available records regardless of requested result shape. Otherwise stop at the first matching year name or inclusive date range, even if the other selector disagrees. Return a singleton collection containing a mapping when requested or a name, start and end tuple otherwise.

**Conditions**

- A selector exists and at least one of name equality or inclusive calendar membership holds.

**Evidence** [utils.py L99–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L99-L130) `get_fiscal_years`

**Audit** round 2: incomplete

---

<a id="e-acc-gl-180"></a>

### E-ACC-GL-180 · Missing fiscal coverage

`validation` · trigger `called-by:get_fiscal_year` · applies to Fiscal Year · confidence high

If a restricted year search finds nothing, return an empty list when errors are suppressed. Otherwise include the label, date and optional company in an exception, also displaying it when verbose equals 1. A non-null legacy boolean overrides the raise choice by inversion.

**Conditions**

- At least one selector is present, no match exists and `raise_on_missing` is true for the exception.

**Refused when**

- An unsuppressed miss blocks the request and reports absence of an active fiscal year for the date.

**Evidence** [utils.py L99–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L99-L119) `get_fiscal_years`; [utils.py L132–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L132-L144) `get_fiscal_years`

---

<a id="e-acc-gl-181"></a>

### E-ACC-GL-181 · Fiscal year correction

`validation` · trigger `validate` · applies to Fiscal Year · confidence high

Resolve the year for the supplied date and company. If the supplied year is outside the returned names, replace the document's `fiscal_year` with the first result when a document is supplied. Leave a matching value unchanged.

**Conditions**

- The supplied year is absent from the resolved names. Automatic correction requires a document.

**Refused when**

- Without a document a mismatch is refused with the labeled date and incompatible year.

**Evidence** [utils.py L191–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L191-L197) `validate_fiscal_year`

---

<a id="e-acc-gl-182"></a>

### E-ACC-GL-182 · Balance dates and request defaults

`report` · trigger `called-by:get_balance_on` · applies to GL Entry · confidence high

Fill missing account, end date, party type, party and cost center from the request. Use live rows only, adding inclusive posting bounds when provided. Without an end date use today only for fiscal validation and leave future rows eligible. A fiscal miss through today returns zero. A future miss requires today's year without a company restriction and keeps the original query bounds.

**Conditions**

- Request defaults require falsy arguments. Date bounds are optional. Fiscal fallback requires a missing fiscal year and future date.

**Edge cases**

- A matching fiscal year does not itself add a lower bound.

**Evidence** [utils.py L200–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L200-L248) `get_balance_on`

---

<a id="e-acc-gl-183"></a>

### E-ACC-GL-183 · Balance cost center scope

`report` · trigger `called-by:get_balance_on` · applies to GL Entry · confidence high

Only a Profit and Loss account activates the requested cost center restriction. Match a leaf exactly or include every center whose nested set is contained in the group including equal boundaries. No selected account means this restriction is ignored.

**Conditions**

- A cost center is supplied and the account report type is Profit and Loss.

**Evidence** [utils.py L250–267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L250-L267) `get_balance_on`

---

<a id="e-acc-gl-184"></a>

### E-ACC-GL-184 · Balance account scope

`permission` · trigger `called-by:get_balance_on` · applies to GL Entry · confidence high

Require account read access unless either the global or argument permission bypass is true. Restrict a leaf by exact name and a group by inclusive nested set containment. A group in company default currency forces company amounts. A supplied account classification further limits results to company leaf accounts of that type selected in tree order.

**Conditions**

- Read and tree checks require an account. Group conversion requires matching currencies. Classification filtering requires `account_type`.

**Refused when**

- Without a bypass, missing account read access prevents balance disclosure.

**Edge cases**

- An empty classification result is interpolated as an empty membership list.

**Evidence** [utils.py L268–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L268-L301) `get_balance_on`

---

<a id="e-acc-gl-185"></a>

### E-ACC-GL-185 · Balance visibility and books

`permission` · trigger `called-by:get_balance_on` · applies to GL Entry · confidence high

Only a complete party pair triggers party read permission and exact filtering. A supplied company restricts rows and supplies the default book. Always include null and empty books. Include a requested book and optionally the company's default. If requested append framework GL visibility conditions, adapting either quoted table prefix to the query alias and grouping the expression. No expression adds no restriction.

**Conditions**

- Party filtering requires both fields. Default book inclusion requires a resolved book and `include_default_fb_balances`. Row permissions require `apply_gl_entry_permissions`.

**Settings**

- Company `default_finance_book` supplies the optional additional book.

**Refused when**

- A complete party pair without read permission prevents balance lookup.

**Evidence** [utils.py L303–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L303-L324) `get_balance_on`; [utils.py L346–355](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L346-L355) `get_gl_entry_match_conditions`

**Audit** round 2: faithful

---

<a id="e-acc-gl-186"></a>

### E-ACC-GL-186 · Balance sum

`calculation` · trigger `called-by:get_balance_on` · applies to GL Entry · confidence high

Fill missing account, date, party type, party and cost center from the request. Resolve fiscal coverage first as in [E-ACC-GL-182](/kb/rules/e-acc-gl-2/#e-acc-gl-182). A missing year on or before today returns zero even without a selector. For a future miss retry today without company. Only then require an account, account classification or complete party pair to aggregate, otherwise return no value. Apply [E-ACC-GL-183](/kb/rules/e-acc-gl-2/#e-acc-gl-183) through [E-ACC-GL-185](/kb/rules/e-acc-gl-2/#e-acc-gl-185) to live rows. Use account currency by default, forcing company sides for a group whose stored currency matches its company default or when account currency is disabled. Use database rounding on each debit and each credit separately at [E-ACC-GL-224](/kb/rules/e-acc-gl-2/#e-acc-gl-224) precision. Convert a null result to zero.

**Conditions**

- At least one account selector or both party selectors are supplied. The `in_account_currency` choice controls the selected fields.
- Fiscal handling precedes the selector test. The group override requires equality with the account company currency.

**Refused when**

- Without a bypass, missing account read access prevents balance disclosure.
- A complete party pair without read permission prevents balance lookup.

**Formula**

Balance = sum of rounded debits − sum of rounded credits.

**Evidence** [utils.py L200–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L200-L214) `get_balance_on`; [utils.py L325–343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L325-L343) `get_balance_on`; [utils.py L215–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L215-L248) `get_balance_on`; [utils.py L250–301](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L250-L301) `get_balance_on`; [utils.py L303–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L303-L324) `get_balance_on`; [utils.py L1328–1334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1328-L1334) `get_currency_precision`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

**Audit** round 1: inaccurate, then corrected

---

<a id="e-acc-gl-187"></a>

### E-ACC-GL-187 · Entry counting population

`report` · trigger `called-by:get_count_on` · applies to GL Entry · confidence high

Consider uncancelled rows through the supplied date inclusive. Without a date use today for fiscal lookup without limiting the outer rows. On a fiscal miss return zero through today or use today's year for a future request. Require account read unless globally bypassed. Include an exact leaf or an inclusive group subtree. Profit and Loss additionally starts at fiscal year start and excludes Period Closing Voucher. Without an account the function falls through with no result after the fiscal check. The future-date fallback does not change the upper bound.

**Conditions**

- Counting needs an account. A supplied date sets the upper bound and only Profit and Loss restricts the lower bound.

**Refused when**

- An account without read access is refused unless `ignore_account_permission` is set.

**Evidence** [utils.py L358–407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L358-L407) `get_count_on`; [utils.py L409–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L409-L441) `get_count_on`

---

<a id="e-acc-gl-188"></a>

### E-ACC-GL-188 · Open-item counts

`calculation` · trigger `called-by:get_count_on` · applies to GL Entry · confidence high

Ordinary fields count every selected row. For `invoiced_amount` use debit as primary, for payables use credit. Consider only missing opposing numbers, Sales Order or Purchase Order targets, or self-references with positive primary side. Subtract net payments from primary less opposite and count only absolute residuals strictly above the threshold. Payment rows must be other records for the same party against that number, through the evaluation date, with status below 2. Without a date use today for the payment subquery only, leaving the outer query unbounded above.

**Conditions**

- Special fields require a qualifying reference and a residual above tolerance.

**Porting notes**

- Each eligible candidate requires its own payment query with no account, company, party type, voucher type or cancellation filter.

**Formula**

Payment = sum of opposite minus primary, default zero. Threshold = 0.1 / 10^(currency precision or 2).

**Evidence** [utils.py L409–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L409-L441) `get_count_on`; [utils.py L358–365](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L358-L365) `get_count_on`; [utils.py L378–407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L378-L407) `get_count_on`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-189"></a>

### E-ACC-GL-189 · Create an account node

`permission` · trigger `api:erpnext.accounts.utils.add_ac` · applies to Account · confidence medium

Use supplied arguments or request data. Remove `ignore_permissions`, require Account creation authority and normalize tree arguments. Fall back to the generic parent, clear `old_parent` and force `freeze_account` to No. An integer truthy root flag removes the parent and bypasses mandatory checks. Insert and return the new name. The caller forces the target type before normalization. The root flag must be present under [E-ACC-GL-316](/kb/rules/e-acc-gl-3/#e-acc-gl-316).

**Conditions**

- A falsy argument uses request data. A truthy integer root flag clears the parent.
- The root key must exist even for a nonroot node.

**Refused when**

- Missing Account create permission blocks insertion.
- An absent root key fails during tree argument normalization.

**Open questions**

- Which additional account controller validations apply at insertion?

**Evidence** [utils.py L444–471](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L444-L471) `add_ac`; [treeview.py L83–98](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/treeview.py#L83-L98) `make_tree_args`

---

<a id="e-acc-gl-190"></a>

### E-ACC-GL-190 · Create a cost center node

`integration` · trigger `api:erpnext.accounts.utils.add_cc` · applies to Cost Center · confidence medium

Normalize supplied or request tree arguments for Cost Center. If `parent_cost_center` equals the company, suffix it with a spaced hyphen and company abbreviation. Use the generic parent when the resulting parent is absent. Clear `old_parent`, insert and return the name. The caller forces the target type before normalization. The root flag must be present under [E-ACC-GL-316](/kb/rules/e-acc-gl-3/#e-acc-gl-316).

**Conditions**

- Use request data for falsy arguments. Suffix only an exact company match.
- A root key is required even for a nonroot node.

**Refused when**

- An absent root key fails during tree argument normalization.

**Open questions**

- Which additional cost center controller validations apply at insertion?

**Evidence** [utils.py L474–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L474-L497) `add_cc`; [treeview.py L83–98](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/treeview.py#L83-L98) `make_tree_args`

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

**Audit** round 1: faithful, then none-needed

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

`state` · trigger `called-by:reconcile_against_document` · applies to Payment Entry · confidence high

Append a submitted reference at one above the highest index, starting at one. Include target type and name, grand total, outstanding, allocation, exchange gain or loss, account and dimensions. Use the input exchange rate if `difference_amount` is non-null, including zero, otherwise ask the payment for its rate. Populate reconciliation date only for separately booked advances. The payment rate is the source rate for Receive and the target rate otherwise. Effective dates follow [E-ACC-GL-204](/kb/rules/e-acc-gl-2/#e-acc-gl-204).

**Conditions**

- The supplied rate requires a non-null difference. The date requires `book_advance_payments_in_separate_party_account`.

**Evidence** [utils.py L742–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L742-L767) `update_reference_in_payment_entry`; [utils.py L775–778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L775-L778) `update_reference_in_payment_entry`; [utils.py L787–791](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L787-L791) `update_reference_in_payment_entry`; [payment_entry.py L1960–1961](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1960-L1961) `PaymentEntry.get_exchange_rate`

---

<a id="e-acc-gl-202"></a>

### E-ACC-GL-202 · Consume payment reference

`calculation` · trigger `called-by:reconcile_against_document` · applies to Payment Entry · confidence high

When a detail is identified, reduce its existing allocation by the new amount at the reference allocation precision before appending the new row. If the old reference is an advance type, copy its identity and payment request onto the new row. Without a detail there is no reduction or request transfer. The advance registry combines receivable and payable hooks, including Sales Order and Purchase Order.

**Conditions**

- A detail name exists. The rounded remainder must be nonnegative. Transfer requires an advance reference.

**Refused when**

- A negative rounded remainder prevents allocation and reports the row, target, attempted and available amounts in party account currency.

**Formula**

Remaining = round(existing allocation − float of new allocation, reference precision).

**Evidence** [utils.py L769–785](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L769-L785) `update_reference_in_payment_entry`; [utils.py L832–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L832-L846) `get_remaining_reference_amount`; [utils.py L2808–2818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2808-L2818) `get_advance_payment_doctypes`; [hooks.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L633-L634) `<module>`

---

<a id="e-acc-gl-203"></a>

### E-ACC-GL-203 · Recalculate reconciled payment

`state` · trigger `called-by:reconcile_against_document` · applies to Payment Entry · confidence high

Bypass post-submit validation, remove unallocated references, initialize the party account field and fill defaults. Unless reference refresh is suppressed, refresh only this target and pass a supplied truthy rate for Journal Entry. Recalculate amounts and request an exchange journal using difference date, account, new reference index and dimensions. Suppress reconciliation reposting, optionally save without permissions and return the reference. Refresh skips zero or otherwise falsy allocations and nonmatching references. Read the target and substitute a supplied journal rate before field selection. A truthy existing exchange difference protects every field on a nondraft outside submission, even the rate. Otherwise replace the rate and fill only falsy fields because force is off. For existing payments during submit or cancel persist nonempty changes on the child, otherwise apply them in memory. See [E-ACC-GL-350](/kb/rules/e-acc-gl-3/#e-acc-gl-350) through [E-ACC-GL-357](/kb/rules/e-acc-gl-3/#e-acc-gl-357) for defaults, recalculation and journal effects.

**Conditions**

- Refresh requires false `skip_ref_details_update_for_pe`. Rate override requires Journal Entry and a truthy rate. Save requires false `do_not_save`.
- Refresh requires a truthy allocation on the specified target. A nondraft with an exchange difference skips updates outside submission. Immediate writes require changes, an existing document and submit or cancel.

**Steps**

1. Remove unallocated rows and restore defaults.
2. Refresh the target unless skipped and then recalculate amounts.
3. Run exchange processing and set the repost bypass before any requested save.

**Refused when**

- Missing read permission on the referenced document stops the detail lookup.

**Porting notes**

- Group reconciliation suppresses the immediate payment save and saves the entire source after processing its rows.

**Evidence** [utils.py L793–829](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L793-L829) `update_reference_in_payment_entry`; [payment_entry.py L675–723](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L675-L723) `PaymentEntry.set_missing_ref_details`; [payment_entry.py L1417–1425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1417-L1425) `PaymentEntry.clear_unallocated_reference_document_rows`; [payment_entry.py L3081–3083](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3081-L3083) `get_reference_details`; [utils.py L545–557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L545-L557) `reconcile_against_document`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-gl-204"></a>

### E-ACC-GL-204 · Effective date of reconciliation

`defaulting` · trigger `called-by:update_reference_in_payment_entry` · applies to Payment Entry · confidence high

Use the payment posting date by default and for Advance Payment Date. For Oldest Of Invoice Or Advance read transaction date on sales or purchase orders and posting date otherwise, then replace any earlier target date with the payment date. Despite the option name this yields the later date. Reconciliation Date uses today. The schema default is Oldest Of Invoice Or Advance. For a missing target date, comparison uses today but the returned target can still be empty unless replaced by the payment date.

**Conditions**

- The company option selects the branch and order targets change the date field.

**Settings**

- Company `reconciliation_takes_effect_on` chooses the effective date.

**Evidence** [utils.py L849–869](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L849-L869) `get_reconciliation_effect_date`; [company.json L971–977](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L971-L977) `<module>`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `getdate`

---

<a id="e-acc-gl-205"></a>

### E-ACC-GL-205 · System exchange journal lookup

`report` · trigger `called-by:get_linked_exchange_gain_loss_journal` · applies to Journal Entry, Sales Invoice, Purchase Invoice, Payment Entry · confidence high

Find parent names of journal account rows with matching reference type, name and requested status. Return only parents at that same status marked system-generated with Exchange Gain Or Loss classification. No matching children yields an empty list.

**Conditions**

- Reference identity and status match on the child and parent status, system flag and classification all qualify.

**Evidence** [utils.py L922–946](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L922-L946) `get_linked_exchange_gain_loss_journal`

---

<a id="e-acc-gl-206"></a>

### E-ACC-GL-206 · Cancel exchange journals

`state` · trigger `called-by:cancel_exchange_gain_loss_journal` · applies to Journal Entry, Sales Invoice, Purchase Invoice, Payment Entry · confidence high

For Sales Invoice, Purchase Invoice, Payment Entry or Journal Entry load each linked submitted exchange journal. When both extra reference fields are supplied cancel only journals with exactly two account reference pairs containing both parent and extra target. Otherwise cancel all matches. Unsupported parents do nothing. Only system-generated Exchange Gain Or Loss parents qualify. Both the matching account child and parent must have status 1. Transaction cancellation calls this before optional unlinking, independently of the unlink switch. Unreconcile Payment submission supplies the second pair after unlinking each allocation.

**Conditions**

- The parent type qualifies and the requested journal status is 1. Complete extra references require both pairs and exactly two rows.
- Both parent and matching child are submitted and the journal is system-generated. Unreconciliation supplies a complete source pair.

**Evidence** [utils.py L872–894](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L872-L894) `cancel_exchange_gain_loss_journal`; [utils.py L922–946](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L922-L946) `get_linked_exchange_gain_loss_journal`; [accounts_controller.py L2422–2430](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2422-L2430) `AccountsController.on_cancel`; [unreconcile_payment.py L96–102](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L96-L102) `UnreconcilePayment.on_submit`

**Audit** round 1: incomplete, then corrected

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

**Evidence** [utils.py L897–919](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L897-L919) `delete_exchange_gain_loss_journal`; [utils.py L922–946](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L922-L946) `get_linked_exchange_gain_loss_journal`; [utils.py L2944–2945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2944-L2945) `is_immutable_ledger_enabled`; [accounts_controller.py L604–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L604-L620) `AccountsController.on_trash`; [accounts_settings.json L269–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L269-L274) `<module>`; [accounts_settings.json L484–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L484-L490) `<module>`

**Audit** round 1: incomplete, then corrected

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

`state` · trigger `called-by:unlink_ref_doc_from_payment_entries` · applies to Payment Entry, Journal Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order · confidence high

Remove journal links before payment links, then repair accounting ledgers and finally clean the invoice advance section. Pass the same document identity and optional payment name through the sequence. Cancellation gates are [E-ACC-GL-311](/kb/rules/e-acc-gl-3/#e-acc-gl-311) and [E-ACC-GL-312](/kb/rules/e-acc-gl-3/#e-acc-gl-312). Unreconcile Payment submission also calls this sequence for each allocation with the source voucher number, then requests paired exchange cancellation and outstanding refresh including terms.

**Conditions**

- Cancellation depends on the corresponding invoice or order setting. Unreconcile Payment uses the submitted allocation path.

**Steps**

1. Remove journal references and then payment references.
2. Update ledger links before deleting matching invoice advances.

**Evidence** [utils.py L1060–1064](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1060-L1064) `unlink_ref_doc_from_payment_entries`; [unreconcile_payment.py L96–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/unreconcile_payment/unreconcile_payment.py#L96-L111) `UnreconcilePayment.on_submit`; [accounts_controller.py L2422–2438](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L2422-L2438) `AccountsController.on_cancel`

**Tests cited** `TestPaymentLedgerEntry.test_multi_payment_unlink_on_invoice_cancellation`, `TestPaymentLedgerEntry.test_multi_je_unlink_on_invoice_cancellation`, `TestPaymentLedgerEntry.test_advance_payment_unlink_on_order_cancellation`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-210"></a>

### E-ACC-GL-210 · Remove journal links

`state` · trigger `called-by:unlink_ref_doc_from_payment_entries` · applies to Payment Entry, Journal Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order · confidence high

Find journal account parents referencing this type and number with child status below 2. Flatten the results and optionally keep only the specified parent. If any remain, clear ordinary and advance reference pairs for this target, restricting by parent only when requested. Stamp modification time and user and announce unlinked journal names.

**Conditions**

- At least one matching noncancelled child remains after optional parent filtering.

**Edge cases**

- The actual update does not repeat the status test, so cancelled matching children can also change.

**Evidence** [utils.py L1067–1099](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1067-L1099) `remove_ref_doc_link_from_jv`; [utils.py L1102–1106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1102-L1106) `convert_to_list`

**Tests cited** `TestPaymentLedgerEntry.test_multi_je_unlink_on_invoice_cancellation`

---

<a id="e-acc-gl-211"></a>

### E-ACC-GL-211 · Find payment references

`report` · trigger `called-by:unlink_ref_doc_from_payment_entries` · applies to Payment Entry, Journal Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order · confidence high

Select all reference rows matching target type and number with status below 2 and Payment Entry parent type, optionally restricting the parent name. Return immediately when there are no matches.

**Conditions**

- Rows must have the requested reference, eligible status and parent type and pass any payment filter.

**Evidence** [utils.py L1109–1132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1109-L1132) `remove_ref_doc_link_from_pe`

**Tests cited** `TestPaymentLedgerEntry.test_multi_payment_unlink_on_invoice_cancellation`, `TestPaymentLedgerEntry.test_advance_payment_unlink_on_order_cancellation`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-212"></a>

### E-ACC-GL-212 · Restore an existing requested advance

`state` · trigger `called-by:unlink_ref_doc_from_payment_entries` · applies to Payment Entry, Journal Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order · confidence high

For each removed row with a payment request, complete advance identity and nonzero allocation, seek a submitted reference under the same payment for that advance. Use the first with the same payment request. Add the released allocation directly to its allocation and mark the removed row transferred. Without a match use the creation path. No order or limit is specified for candidate rows. Incrementing does not update the stored outstanding field or modification stamps.

**Conditions**

- All four source values are truthy. Incrementing requires a matching submitted order reference with the same request.

**Porting notes**

- The increment runs in storage without fetching and replacing the total.

**Evidence** [utils.py L1137–1163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1137-L1163) `remove_ref_doc_link_from_pe`; [utils.py L1205–1205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1205-L1205) `remove_ref_doc_link_from_pe`; [utils.py L1109–1132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1109-L1132) `remove_ref_doc_link_from_pe`

---

<a id="e-acc-gl-213"></a>

### E-ACC-GL-213 · Restored advance total

`defaulting` · trigger `called-by:unlink_ref_doc_from_payment_entries` · applies to Payment Entry, Journal Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order · confidence high

When no matching request reference exists, derive party currency from the payment's source account for Receive or destination account otherwise. If it equals company currency use the order's base rounded total or base grand total. Otherwise use rounded total or grand total. Zero rounded totals fall back too.

**Conditions**

- A requested allocated advance has both identity fields, a truthy amount and no matching request row.

**Evidence** [utils.py L1137–1145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1137-L1145) `remove_ref_doc_link_from_pe`; [utils.py L1156–1157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1156-L1157) `remove_ref_doc_link_from_pe`; [utils.py L1163–1185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1163-L1185) `remove_ref_doc_link_from_pe`

---

<a id="e-acc-gl-214"></a>

### E-ACC-GL-214 · Recreate requested advance

`state` · trigger `called-by:unlink_ref_doc_from_payment_entries` · applies to Payment Entry, Journal Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order · confidence high

Directly insert a submitted Payment Entry Reference into the same payment and index for the original advance voucher. Set its total to the chosen order total and both outstanding and allocated to the released allocation. Copy request, account and exchange rate. Record the source as transferred. The source must have a payment request, complete advance reference and truthy allocation. Restore an existing submitted match instead when one has the same request under this payment.

**Conditions**

- The allocated request has no existing matching reference.
- A complete allocated advance and payment request are required.

**Porting notes**

- Direct insertion bypasses the normal document save flow.

**Evidence** [utils.py L1186–1205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1186-L1205) `remove_ref_doc_link_from_pe`; [utils.py L1137–1163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1137-L1163) `remove_ref_doc_link_from_pe`

---

<a id="e-acc-gl-215"></a>

### E-ACC-GL-215 · Release obsolete allocations

`state` · trigger `called-by:unlink_ref_doc_from_payment_entries` · applies to Payment Entry, Journal Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order · confidence high

Collect distinct parent payments, original amounts keyed by child name and distinct complete advance voucher pairs. Request cancellation adjustments to payment requests only for rows not transferred back to advances. Set all selected payment reference allocations to zero in bulk and stamp time and user. For each nontransferred request reference add the removed allocation to outstanding and round after every addition at Payment Entry Reference allocation precision. Repeated links accumulate. Bulk-write outstanding and status once per affected request as in [E-ACC-GL-358](/kb/rules/e-acc-gl-3/#e-acc-gl-358). Empty inputs and rows without requests do nothing.

**Conditions**

- Only nontransferred rows affect payment requests. The bulk update covers every selected Payment Entry child.
- Only a populated payment request receives a balance update.

**Porting notes**

- The request lookup is keyed by distinct referenced request names.

**Evidence** [utils.py L1207–1235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1207-L1235) `remove_ref_doc_link_from_pe`; [payment_request.py L1236–1266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1236-L1266) `update_payment_requests_as_per_pe_references`; [payment_request.py L1276–1286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_request/payment_request.py#L1276-L1286) `update_payment_requests_as_per_pe_references`

**Tests cited** `TestPaymentLedgerEntry.test_multi_payment_unlink_on_invoice_cancellation`, `TestPaymentLedgerEntry.test_advance_payment_unlink_on_order_cancellation`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-216"></a>

### E-ACC-GL-216 · Cancel removed advance postings

`posting` · trigger `called-by:unlink_ref_doc_from_payment_entries` · applies to Payment Entry, Journal Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order · confidence high

Reload each affected payment and recompute its amounts after the bulk zeroing. Temporarily restore each removed allocation for its child-specific advance cancellation call and reset it to zero immediately afterward. Only separate advances referencing Sales Invoice, Purchase Invoice, Journal Entry or Payment Entry produce reversal rows. Remove zero, null and empty allocations in memory and delete stored zero allocations on existing payments. Sum remaining allocations, rejecting a negative sum only for a Customer receipt. Wrap processing failures as an unlink error requesting manual cancellation.

**Conditions**

- Only children in the removed amount map receive cancellation calls.
- Reversal rows require separate advance accounting, a matching detail and one of the four supported targets. Storage deletion requires an existing payment. The negative-sum check applies only to Customer and Receive.

**Steps**

1. Load the payment and recompute amounts.
2. Restore removed allocations one at a time for cancellation and immediately clear each one.
3. Clean unused rows before validating payment direction.

**Refused when**

- A Customer receipt whose remaining allocated sum is negative fails the payment direction check.
- An exception during recalculation, cancellation or cleanup stops unlinking and asks the user to cancel the payment manually.

**Edge cases**

- The exception handler reads the loaded payment name. An initial load failure can leave that variable unavailable.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | original advance credit side | original advance debit side | original removed reference allocation via payment controller | Cancel only the affected advance posting. |

**Evidence** [utils.py L1237–1255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1237-L1255) `remove_ref_doc_link_from_pe`; [utils.py L1226–1235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1226-L1235) `remove_ref_doc_link_from_pe`; [payment_entry.py L429–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L429-L435) `PaymentEntry.validate_payment_type_with_outstanding`; [payment_entry.py L1417–1425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1417-L1425) `PaymentEntry.clear_unallocated_reference_document_rows`; [payment_entry.py L1672–1682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1672-L1682) `PaymentEntry.make_advance_gl_entries`; [payment_entry.py L1684–1700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1684-L1700) `PaymentEntry.add_advance_gl_entries`; [payment_entry.py L1178–1184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L1178-L1184) `PaymentEntry.set_amounts`

**Tests cited** `TestPaymentLedgerEntry.test_multi_payment_unlink_on_invoice_cancellation`, `TestPaymentLedgerEntry.test_advance_payment_unlink_on_order_cancellation`

**Audit** round 1: inaccurate, then corrected

---

<a id="e-acc-gl-217"></a>

### E-ACC-GL-217 · Finish payment unlink

`state` · trigger `called-by:unlink_ref_doc_from_payment_entries` · applies to Payment Entry, Journal Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order · confidence high

For a submitted payment without separate advance accounting, delete its advance ledger and submit only advance rows regenerated from the GL map with permissions bypassed. Directly update total allocated, base total allocated, unallocated amount and modification metadata for each linked payment. Refresh each distinct advance target without account or party filters and notify the user which payments were unlinked.

**Conditions**

- Advance reposting requires docstatus equal to 1 and false `book_advance_payments_in_separate_party_account`. Only generated advance entries are submitted.

**Steps**

1. Rebuild advance rows for eligible payments.
2. Write parent totals and modification metadata.
3. Refresh each distinct affected advance and announce the unlinked payments.

**Evidence** [utils.py L1257–1274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1257-L1274) `remove_ref_doc_link_from_pe`; [utils.py L1277–1283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1277-L1283) `repost_advance_payment_ledger`

**Tests cited** `TestPaymentLedgerEntry.test_multi_payment_unlink_on_invoice_cancellation`, `TestPaymentLedgerEntry.test_advance_payment_unlink_on_order_cancellation`

---

<a id="e-acc-gl-218"></a>

### E-ACC-GL-218 · Clear GL references

`state` · trigger `called-by:unlink_ref_doc_from_payment_entries` · applies to Payment Entry, Journal Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order · confidence high

For GL rows pointing to the target voucher type and number, null both opposing fields and stamp user and time. Optionally limit by originating voucher number. Cancelled rows are included.

**Conditions**

- The opposing pair matches and the source number matches any named payment.

**Evidence** [utils.py L989–1005](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L989-L1005) `update_accounting_ledgers_after_reference_removal`

**Tests cited** `TestPaymentLedgerEntry.test_multi_je_unlink_on_invoice_cancellation`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-219"></a>

### E-ACC-GL-219 · Restore self-reference

`state` · trigger `called-by:unlink_ref_doc_from_payment_entries` · applies to Payment Entry, Journal Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order · confidence high

For linked payment rows against the removed target, replace opposing type and number with the row's own type and number and stamp user and time. Apply the optional payment number filter. Delinked rows stay unchanged.

**Conditions**

- The opposing pair matches, delinked is zero and any source number filter passes.

**Evidence** [utils.py L1007–1022](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1007-L1022) `update_accounting_ledgers_after_reference_removal`

**Tests cited** `TestPaymentLedgerEntry.test_multi_payment_unlink_on_invoice_cancellation`, `TestPaymentLedgerEntry.test_multi_je_unlink_on_invoice_cancellation`

---

<a id="e-acc-gl-220"></a>

### E-ACC-GL-220 · Disconnect advance balances

`state` · trigger `called-by:unlink_ref_doc_from_payment_entries` · applies to Payment Entry, Journal Entry, Sales Invoice, Purchase Invoice, Sales Order, Purchase Order · confidence high

Mark active advance payment rows delinked when the target is either their originating or opposing voucher. Stamp modification time and user. A supplied payment name additionally restricts originating number even when the target matched the origin.

**Conditions**

- The row is linked, one voucher pair matches and the optional payment number matches.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| payment | No new debit is posted. | No new credit is posted. | Exclude existing matched advance amounts. | Mark the matched advance rows delinked. |

**Evidence** [utils.py L1024–1040](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1024-L1040) `update_accounting_ledgers_after_reference_removal`

**Tests cited** `TestPaymentLedgerEntry.test_advance_payment_unlink_on_order_cancellation`

**Audit** round 2: faithful

---

<a id="e-acc-gl-221"></a>

### E-ACC-GL-221 · Remove invoice advance children

`state` · trigger `called-by:unlink_ref_doc_from_payment_entries` · applies to Payment Entry, Journal Entry, Sales Invoice, Purchase Invoice · confidence high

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

`permission` · trigger `api:erpnext.accounts.utils.get_company_default` · applies to Company · confidence high

Require read access to the specified company and fetch the requested field from cache. Return the value unchanged. Unless `ignore_validation` is true reject all falsy values, including numeric zero. The bypass does not grant company access.

**Conditions**

- Read is always required. The value must be truthy unless validation is explicitly skipped.

**Refused when**

- Missing company read permission denies the lookup.
- A falsy required default triggers a request to set the labeled field for the company.

**Evidence** [utils.py L1286–1289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1286-L1289) `get_company_default`; [utils.py L1292–1302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1292-L1302) `_get_company_default`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-223"></a>

### E-ACC-GL-223 · Legacy imbalance repair

`posting` · trigger `called-by:fix_total_debit_credit` · applies to GL Entry · confidence high

Group all GL rows by source type and number without excluding cancellations. For unequal totals with nonzero difference add the signed debit surplus to one positive credit for Sales Invoice or one positive debit for all other types. Update only that company field. No positive candidate leaves the voucher unchanged.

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

`defaulting` · trigger `called-by:get_currency_precision` · applies to all transactions · confidence high

Use the stored `currency_precision` converted to integer whenever it is neither null nor the empty string, including zero. Otherwise extract the decimal place count from `number_format`, defaulting to a comma-grouped format with two decimals. An unrecognized number format also falls back to two places. Integer conversion retries via floating point and yields zero on failure.

**Conditions**

- Format fallback requires a null or empty precision.

**Settings**

- Database defaults `currency_precision` and `number_format` determine monetary precision.

**Evidence** [utils.py L1328–1334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1328-L1334) `get_currency_precision`; [deprecation_dumpster.py L997–1008](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/deprecation_dumpster.py#L997-L1008) `get_number_format_info`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

---

<a id="e-acc-gl-225"></a>

### E-ACC-GL-225 · Currency zero cutoff

`calculation` · trigger `called-by:get_zero_cutoff` · applies to all transactions · confidence high

Read `fraction_units` from Currency and replace null with 100. Cache the cutoff by currency at site scope. A zero denominator uses one unit, so an explicit zero differs from missing data.

**Conditions**

- A null value invokes the hundred-unit default. A falsy resulting denominator becomes one.

**Settings**

- Currency `fraction_units` sets the measurement scale.

**Formula**

Cutoff = 0.5 / (`fraction_units` or 1).

**Evidence** [utils.py L1337–1344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1337-L1344) `get_fraction_units`; [utils.py L1347–1357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1347-L1357) `get_zero_cutoff`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-226"></a>

### E-ACC-GL-226 · Held purchase invoices

`report` · trigger `called-by:get_outstanding_invoices` · applies to Sales Invoice, Purchase Invoice, Payment Ledger Entry · confidence high

For Supplier return a set of purchase invoice names for this supplier with the hold flag set and release date missing or strictly later than today. Today's releases are excluded. Other party types return null.

**Conditions**

- The party type is Supplier, `on_hold` is set and `release_date` is absent or future.

**Evidence** [utils.py L1360–1375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1360-L1375) `get_held_invoices`

---

<a id="e-acc-gl-227"></a>

### E-ACC-GL-227 · Outstanding invoice filters

`report` · trigger `called-by:get_outstanding_invoices` · applies to Sales Invoice, Purchase Invoice, Payment Ledger Entry · confidence high

Use the first account's classification or infer Receivable for Asset and Payable otherwise. Without accounts ask for the Party Type classification. Add filters for classification, membership in the supplied accounts and exact party pair to the common filters. Request invoice results passing voucher selections, posting date, range, dimensions, limit and optional number.

**Conditions**

- A supplied account list uses its first account for type resolution. An absent classification triggers root inference.

**Edge cases**

- Account membership is still requested with absent accounts. A nonempty caller filter list is mutated.

**Evidence** [utils.py L1378–1423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1378-L1423) `get_outstanding_invoices`

---

<a id="e-acc-gl-228"></a>

### E-ACC-GL-228 · Outstanding invoice output

`calculation` · trigger `called-by:get_outstanding_invoices` · applies to Sales Invoice, Purchase Invoice, Payment Ledger Entry · confidence high

Keep account currency outstanding strictly above half a unit at Sales Invoice outstanding precision, falling back to two places. If both bounds are truthy recheck their inclusive range. For a Supplier exclude a Purchase Invoice of that supplier only if the hold flag is set and release is missing or strictly after today. Release today or earlier permits inclusion. Return number, type, posting date, invoice amount, payment amount, outstanding, due date, currency and account in ascending due date order, substituting today only for sorting missing dates. This filtering runs after the ledger request, so rejected rows do not trigger a refill.

**Conditions**

- The amount exceeds the cutoff and any paired bounds pass. Purchase invoices must not be held.
- Only the Supplier branch builds a hold set. A missing or future release keeps a flagged invoice on hold.

**Edge cases**

- For a nonsupplier the held set is null, so a purchase row would make membership testing unsafe.

**Formula**

Payment amount = `invoice_amount_in_account_currency` − `outstanding_in_account_currency`. Cutoff = 0.5 / 10^precision.

**Evidence** [utils.py L1393–1393](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1393-L1393) `get_outstanding_invoices`; [utils.py L1425–1454](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1425-L1454) `get_outstanding_invoices`; [utils.py L1360–1375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1360-L1375) `get_held_invoices`; [utils.py L1393–1423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1393-L1423) `get_outstanding_invoices`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-gl-229"></a>

### E-ACC-GL-229 · Exact account match

`defaulting` · trigger `called-by:get_account_name` · applies to Account · confidence high

Look up one account by classification, root, group flag, currency and company. Missing classification and root become empty strings, the group flag defaults to zero and currency and company fall back to user defaults. None of these missing arguments acts as a wildcard.

**Conditions**

- Fallbacks apply independently for falsy inputs.

**Evidence** [utils.py L1457–1469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1457-L1469) `get_account_name`

---

<a id="e-acc-gl-230"></a>

### E-ACC-GL-230 · Accessible companies

`permission` · trigger `api:erpnext.accounts.utils.get_companies` · applies to Company · confidence high

Return only the names produced by the permission-aware Company list query, ordered by name. No visible records yield an empty list.

**Evidence** [utils.py L1472–1475](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1472-L1475) `get_companies`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-231"></a>

### E-ACC-GL-231 · Tree children

`report` · trigger `api:erpnext.accounts.utils.get_children` · applies to Account, Cost Center · confidence high

Parse a string `include_disabled` as JSON. Select accessible rows below status 2 with name and expandable group indicator. Where supported, filter disabled rows unless requested, then expose the flag. Root mode requires empty or null parent and matching company. Child mode matches the derived parent field exactly and returns it without a company predicate. Include account root, name, number, currency and freeze status or cost center name and number. Root accounts also include report type.

**Conditions**

- The type has a disabled column for disabled filtering. The `is_root` flag separates root and child selection.

**Evidence** [utils.py L1478–1517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1478-L1517) `get_children`

---

<a id="e-acc-gl-232"></a>

### E-ACC-GL-232 · Account tree order

`report` · trigger `called-by:get_children` · applies to Account, Cost Center · confidence high

Only accounts undergo the financial statement ordering. Compare full value strings lexically for nonroots or when the first token of the left value is numeric. For other roots give Balance Sheet precedence across report types, then Asset across roots, Liability before Equity and Income before Expense. The comparator otherwise puts the left root later.

**Conditions**

- The node type is Account. Root precedence applies only when the left key lacks a numeric leading token.

**Porting notes**

- The root comparator is asymmetric and does not consistently express ties.

**Evidence** [utils.py L1512–1517](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1512-L1517) `get_children`; [financial_statements.py L599–620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/financial_statements.py#L599-L620) `sort_accounts`

---

<a id="e-acc-gl-233"></a>

### E-ACC-GL-233 · Enrich account balances

`report` · trigger `api:erpnext.accounts.utils.get_account_balances` · applies to Account · confidence high

Decode JSON strings and return an empty list for no accounts. Annotate each input with the company currency and a company-currency balance for its value, company, chosen finance book and default-book choice. Also compute an account currency balance only for a populated, different currency. Return the mutated list. Both calls leave default-book inclusion off unless requested. They use request fallbacks, including the date, check account read access unless globally bypassed and leave GL row permission filtering off. See [E-ACC-GL-182](/kb/rules/e-acc-gl-2/#e-acc-gl-182) through [E-ACC-GL-186](/kb/rules/e-acc-gl-2/#e-acc-gl-186).

**Conditions**

- Only a nonempty list triggers queries. A foreign currency triggers a second call.
- The global bypass suppresses the account check.

**Refused when**

- Without the bypass a user who lacks read access to the account is denied the balance.

**Porting notes**

- Each account invokes the single-account balance routine separately.

**Evidence** [utils.py L1520–1552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1520-L1552) `get_account_balances`; [utils.py L200–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L200-L224) `get_balance_on`; [utils.py L268–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L268-L270) `get_balance_on`; [utils.py L303–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L303-L324) `get_balance_on`

---

<a id="e-acc-gl-234"></a>

### E-ACC-GL-234 · Chart currency aggregates

`calculation` · trigger `api:erpnext.accounts.utils.get_account_balances_coa` · applies to Account · confidence high

Initialize both balances to zero for accessible company accounts ordered by tree left boundary. Aggregate permission-filtered, uncancelled GL rows for the company by account, including null and empty finance books plus the company default only when requested. Calculate both currency pairs using database rounding per side at currency precision. No date cutoff is added. Default-book inclusion starts off.

**Conditions**

- The company matches and `is_cancelled` equals 0. Default-book addition requires `include_default_fb_balances` and a populated book.

**Settings**

- Company `default_finance_book` is optional.

**Formula**

Balance in each currency = sum of individually rounded debits − sum of individually rounded credits.

**Evidence** [utils.py L1555–1603](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1555-L1603) `get_account_balances_coa`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-235"></a>

### E-ACC-GL-235 · Chart group aggregation

`calculation` · trigger `api:erpnext.accounts.utils.get_account_balances_coa` · applies to Account · confidence high

Walk the account list in reverse tree order and add each company balance to its parent. Leave account currency balances unrolled. Return names as values, both currency labels and both balances in original account order.

**Conditions**

- A `parent_account` is present for each addition.

**Porting notes**

- Every referenced parent must exist in the aggregate map.

**Formula**

Parent company balance = direct company balance + sum of rolled child company balances.

**Evidence** [utils.py L1556–1564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1556-L1564) `get_account_balances_coa`; [utils.py L1604–1620](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1604-L1620) `get_account_balances_coa`

---

<a id="e-acc-gl-236"></a>

### E-ACC-GL-236 · Gateway bank account

`automation` · trigger `called-by:payment_gateway_enabled` · applies to Payment Gateway Account · confidence high

On gateway enablement use the given company or the Global Defaults company. Without one stop silently. Search for an account by translated gateway name in that company and retry with the untranslated name. If absent ask setup to create a translated bank account. If still missing, notify the user to create a gateway account manually and stop. Setup needs a nonempty translated name and one company Bank group under Asset. It inserts a Bank leaf under that group without explicitly specifying currency or requesting a company default change. Missing inputs, no group or a duplicate insertion leave the manual setup path.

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

`automation` · trigger `called-by:payment_gateway_enabled` · applies to Payment Gateway Account · confidence high

If a mapping exists for this gateway and bank currency, return even when it belongs to a different company. Otherwise insert a default mapping for company, bank account, gateway, currency and payment channel, defaulting channel to Email. Bypass permission checks and ignore duplicate insertion errors.

**Conditions**

- A bank account resolved and no gateway and currency pair already exists.

**Evidence** [utils.py L1623–1623](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1623-L1623) `create_payment_gateway_account`; [utils.py L1656–1678](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1656-L1678) `create_payment_gateway_account`; [hooks.py L629–629](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L629-L629) `<module>`

---

<a id="e-acc-gl-238"></a>

### E-ACC-GL-238 · Rename or merge cost center

`naming` · trigger `api:erpnext.accounts.utils.update_cost_center` · applies to Cost Center · confidence high

Require write access, validate the supplied number, store its trimmed value or empty text and save the trimmed title directly. Derive the full name. Only a changed name triggers forced rename with the caller's merge option and returns the new name. An unchanged name yields no explicit result.

**Conditions**

- Writing requires permission. Renaming requires different old and computed names.

**Refused when**

- A user without write access cannot update the center.

**Porting notes**

- The number is validated before whitespace trimming. Direct writes precede name construction.

**Evidence** [utils.py L1681–1700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1681-L1700) `update_cost_center`

---

<a id="e-acc-gl-239"></a>

### E-ACC-GL-239 · Number uniqueness

`validation` · trigger `called-by:update_cost_center` · applies to Cost Center, Account · confidence high

For a truthy proposed number find another record of the specified type with that field value, excluding the current name. Constrain by company only if provided. Empty values skip lookup.

**Conditions**

- A number is supplied and another matching record exists in scope.

**Refused when**

- A duplicate number blocks the operation and identifies the record already using it.

**Evidence** [utils.py L1703–1717](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1703-L1717) `validate_field_number`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-240"></a>

### E-ACC-GL-240 · Numbered master name

`naming` · trigger `called-by:update_cost_center` · applies to Cost Center, Account · confidence high

Require the cached company abbreviation. Join trimmed document title and abbreviation with a hyphen surrounded by spaces. Prepend the trimmed string form of the number with the same separator when nonempty.

**Conditions**

- The number prefix requires nonblank trimmed text. Every name requires an abbreviation.

**Refused when**

- A missing company or abbreviation prevents naming and identifies the affected company.

**Evidence** [utils.py L1720–1731](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1720-L1731) `get_autoname_with_number`

**Audit** round 2: incomplete

---
