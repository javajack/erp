---
title: "E-BUY: rules 242 to 370"
description: "Rule catalogue for Buying, part 3 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 3 of 4 for [Buying](/kb/trade/e-buy/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-buy-242"></a>

### E-BUY-242 · RFQ portal list page

`integration` · trigger `called-by:get_list_context` · applies to Request for Quotation · confidence high

The portal list reuses the contact list context with sidebar and search on, breadcrumbs off, a request heading and the standard list template.

**Evidence** [request_for_quotation.py L491–504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L491-L504) `get_list_context`

---

<a id="e-buy-243"></a>

### E-BUY-243 · Desk quotation from RFQ

`integration` · trigger `api:erpnext.buying.doctype.request_for_quotation.request_for_quotation.make_supplier_quotation_from_rfq` · applies to Request for Quotation, Supplier Quotation · confidence high

A submitted request is mapped to a new Supplier Quotation, carrying the opportunity and, per row, the request and request row references, project and cost center. If a supplier is given it is set, currency comes from the supplier or its account and the buying price list from the supplier or Buying Settings. Standard mapping defaults and totals then run.

**Conditions**

- The supplier, currency and price list are set only when a supplier is passed.

**Settings**

- Buying Settings.`buying_price_list` is the price list fallback.

**Refused when**

- An unsubmitted request fails mapping.

**Edge cases**

- Party details are fetched with permission checks ignored and without a company. The supplier's `default_currency` is used when set; otherwise the value returned is a company currency looked up with no company given, so the fallback to the supplier account currency for the request company is normally not reached.
- The price list is the supplier's enabled `default_price_list`, else the Buying Settings list; user permissions on price lists can restrict it.
- Nothing removes rows already on a target quotation, so choosing the same request twice adds its rows twice.
- No check requires the passed supplier to be one of the request's suppliers.

**Open questions**

- Which company's currency the lookup without a company returns on a multi-company site.

**Evidence** [request_for_quotation.py L507–544](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L507-L544) `make_supplier_quotation_from_rfq`; [request_for_quotation.py L509–519](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L509-L519) `make_supplier_quotation_from_rfq.postprocess`; [party.py L158–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L158-L212) `_get_party_details`; [party.py L417–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L417-L424) `get_default_price_list`; [material_request.py L729–733](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/material_request/material_request.py#L729-L733) `set_missing_values`

**Tests cited** `TestRequestforQuotation.test_make_supplier_quotation`

---

<a id="e-buy-244"></a>

### E-BUY-244 · Portal quotation authorisation

`permission` · trigger `api:erpnext.buying.doctype.request_for_quotation.request_for_quotation.create_supplier_quotation` · applies to Request for Quotation, Supplier Quotation · confidence high

Portal submission is POST only and accepts JSON text or an object. The session user must be a portal user of the named supplier, and the request must be submitted and list that supplier.

**Refused when**

- A user who is not a portal user of the supplier is refused with a permission error.
- A request that is not submitted or did not invite the supplier is refused with a permission error.

**Evidence** [request_for_quotation.py L548–560](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L548-L560) `create_supplier_quotation`; [request_for_quotation.py L583–589](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L583-L589) `get_quotable_rfq`

**Tests cited** `TestRequestforQuotation.test_supplier_portal_user_can_submit_a_quotation`

---

<a id="e-buy-245"></a>

### E-BUY-245 · One quotation per RFQ and supplier

`validation` · trigger `called-by:validate_existing_supplier_quotation` · applies to Request for Quotation, Supplier Quotation · confidence high

The request row is locked for update, then any draft or submitted quotation by this supplier with a line pointing at the request blocks a new one. Cancelled quotations do not count.

**Refused when**

- An existing quotation is named and the new one refused.

**Porting notes**

- The lock serialises concurrent portal submissions; keep an equivalent.
- This check is made on the portal path; no such check was seen on the desk mapping.

**Evidence** [request_for_quotation.py L592–617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L592-L617) `validate_existing_supplier_quotation`

**Tests cited** `TestRequestforQuotation.test_make_duplicate_supplier_quotation_from_portal`

---

<a id="e-buy-246"></a>

### E-BUY-246 · Portal quotation document

`defaulting` · trigger `api:erpnext.buying.doctype.request_for_quotation.request_for_quotation.create_supplier_quotation (portal page script)` · applies to Supplier Quotation · confidence high

The quotation takes supplier and terms from the submission and company from the request. Currency is the submitted one or the supplier account currency, price list the submitted one or the Buying Settings list, and pricing rules are ignored so the quoted rate stands. Rows are added, permissions bypassed, defaults filled and the document saved as a draft; its name is returned.

**Settings**

- Buying Settings.`buying_price_list` is the fallback.
- `ignore_pricing_rule` is set on the quotation.

**Edge cases**

- The quotation is not submitted here.
- A confirmation message names the created quotation.
- A currency or price list sent by the portal client is accepted as given.

**Evidence** [request_for_quotation.py L562–580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L562-L580) `create_supplier_quotation`

**Tests cited** `TestRequestforQuotation.test_rate_quoted_from_portal_is_kept`

---

<a id="e-buy-247"></a>

### E-BUY-247 · Portal quotation rows

`validation` · trigger `called-by:add_items` · applies to Request for Quotation, Supplier Quotation · confidence high

Every submitted line must name a row of this request. Item code, name, description, conversion factor, warehouse, material request links, unit, cost center and accounting dimensions come from the stored request row. Only quantity and rate come from the supplier, with the supplier part number read from Item Supplier.

**Conditions**

- A rate is set only when one was supplied, rounded to rate precision; a blank rate is left for the price list to fill.

**Refused when**

- A line that is not part of the request is refused.

**Edge cases**

- The submitted quantity is converted to a number with a missing value becoming zero. Nothing compares it with the requested quantity, and the same request row may be submitted more than once; a zero quantity is left to the quotation's own validation.

**Evidence** [request_for_quotation.py L620–630](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L620-L630) `add_items`; [request_for_quotation.py L633–665](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L633-L665) `create_rfq_items`

**Tests cited** `TestRequestforQuotation.test_portal_supplier_quotation_is_built_from_the_rfq_rows`

---

<a id="e-buy-248"></a>

### E-BUY-248 · RFQ PDF per supplier

`report` · trigger `api:erpnext.buying.doctype.request_for_quotation.request_for_quotation.get_pdf` · applies to Request for Quotation · confidence high

Downloading loads the request, sets supplier part numbers for a given supplier, and produces a PDF with the chosen print format, language and letterhead, an empty letterhead being passed as none. Permission checking is left to the PDF routine. The permission check that the download routine applies is stated in [E-BUY-435](/kb/rules/e-buy-4/#e-buy-435).

**Evidence** [request_for_quotation.py L668–688](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L668-L688) `get_pdf`

**Tests cited** `TestRequestforQuotation.test_get_pdf`

---

<a id="e-buy-249"></a>

### E-BUY-249 · Pull material requests by supplier

`integration` · trigger `api:erpnext.buying.doctype.request_for_quotation.request_for_quotation.get_item_from_material_requests_based_on_supplier` · applies to Request for Quotation, Material Request · confidence high

Open demand is found from Material Request lines whose item lists the supplier in Item Supplier, on submitted Purchase requests that are not Stopped and are less than 99.99 percent ordered. Each such request is mapped into the target request, taking only those item codes and keeping request and row references, unit and cost center. The full requested quantity of each selected row is carried over: the quantity already ordered on the row is not subtracted.

**Conditions**

- Ordering progress `per_ordered` below 99.99 percent.

**Edge cases**

- No company or date filter is applied by the lookup; the raw query does not filter by user permission, though the shared mapper then requires create permission on the target and read permission on each mapped request.
- Rows already present on the target request are not removed, so pulling the same supplier twice adds them twice.
- A fully ordered row of a partly ordered request is still carried over when its item matches.
- When no request qualifies, the target is returned unchanged.
- On the request form suppliers can also be added by tag; the tag choices offered are the distinct tags recorded for suppliers ([E-BUY-250](/kb/rules/e-buy-3/#e-buy-250)).

**Evidence** [request_for_quotation.py L692–744](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L692-L744) `get_item_from_material_requests_based_on_supplier`; [mapper.py L92–102](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L92-L102) `get_mapped_doc`; [request_for_quotation.py L747–752](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L747-L752) `get_supplier_tag`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-buy-250"></a>

### E-BUY-250 · Supplier tag options

`report` · trigger `api:erpnext.buying.doctype.request_for_quotation.request_for_quotation.get_supplier_tag` · applies to Supplier · confidence high

Returns the distinct tags found on Tag Link records for suppliers, in no defined order.

**Evidence** [request_for_quotation.py L747–752](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L747-L752) `get_supplier_tag`

---

<a id="e-buy-251"></a>

### E-BUY-251 · RFQ search by supplier

`report` · trigger `api:erpnext.buying.doctype.request_for_quotation.request_for_quotation.get_rfq_containing_supplier` · applies to Request for Quotation · confidence high

Lists submitted requests of the filtered company that include the supplier, optionally matching name text and exact transaction date, one row per request ordered by date with paging. A user with read permission on requests filters through the child table; others get a list of parent names found for the supplier first, with an empty-name sentinel when none.

**Conditions**

- Final results still go through the permission-aware list query.

**Evidence** [request_for_quotation.py L757–788](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation.py#L757-L788) `get_rfq_containing_supplier`

---

<a id="e-buy-252"></a>

### E-BUY-252 · RFQ dashboard links

`report` · trigger `called-by:get_data` · applies to Request for Quotation · confidence high

The request dashboard shows Supplier Quotations linked through the request reference field and declares the submitted-status filter.

**Evidence** [request_for_quotation_dashboard.py L1–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/request_for_quotation/request_for_quotation_dashboard.py#L1-L8) `get_data`

---

<a id="e-buy-253"></a>

### E-BUY-253 · Supplier form load data

`report` · trigger `onload` · applies to Supplier · confidence high

Opening a supplier attaches its address and contact lists and its billing dashboard figures. The figures are omitted for users without non-shared read permission on Purchase Invoice.

**Evidence** [supplier.py L94–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L94-L97) `Supplier.onload`; [supplier.py L113–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L113-L115) `Supplier.load_dashboard_info`; [party.py L995–999](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L995-L999) `get_dashboard_info`

**Tests cited** `TestSupplier.test_dashboard_hidden_from_user_with_only_a_shared_invoice`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-buy-254"></a>

### E-BUY-254 · Supplier hold normalisation

`defaulting` · trigger `before_save` · applies to Supplier · confidence high

A supplier that is not on hold has its release date cleared. One on hold without a hold type is given type All.

**Settings**

- Supplier.`on_hold`, `hold_type`, `release_date`

**Evidence** [supplier.py L99–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L99-L103) `Supplier.before_save`

---

<a id="e-buy-255"></a>

### E-BUY-255 · Supplier hold effect

`validation` · trigger `called-by:is_blocked_for` · applies to Supplier · confidence high

A supplier blocks a transaction kind when on hold, its hold type is All or that kind, and either there is no release date or today is before it. Purchase orders and invoices test the Invoices hold; receipts, quotations and requests test All; supplier payments test Payments.

**Edge cases**

- On the release date itself the supplier is no longer blocked.
- A transaction testing All is not blocked by a hold limited to Invoices or Payments.

**Evidence** [supplier.py L105–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L105-L111) `Supplier.is_blocked_for`; [accounts_controller.py L224–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L224-L231) `AccountsController.get_supplier_hold_scope`

**Tests cited** `TestSupplier.test_hold_all_blocks_receipts_and_quotations`

---

<a id="e-buy-256"></a>

### E-BUY-256 · Supplier naming

`naming` · trigger `autoname` · applies to Supplier · confidence high

The global supplier naming default decides the identifier: Supplier Name uses the name field, Naming Series uses the chosen series, and anything else follows the naming option configured on the doctype.

**Settings**

- Global default `supp_master_name`

**Evidence** [supplier.py L117–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L117-L124) `Supplier.autoname`

---

<a id="e-buy-257"></a>

### E-BUY-257 · Supplier primary contact creation

`automation` · trigger `on_update` · applies to Supplier · confidence high

On every save, a supplier with no primary contact but with a mobile number or email gets a contact linked to it, built as a person or company according to supplier type, and the supplier primary contact, mobile and email are written back.

**Conditions**

- Skipped when a primary contact is already set or both values are empty.

**Edge cases**

- The contact is inserted with the saver's own permissions unless the document carries the flag that ignores them; it is marked primary and given the email and mobile number as primary entries.

**Evidence** [supplier.py L126–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L126-L129) `Supplier.on_update`; [supplier.py L254–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L254-L262) `Supplier.create_primary_contact`; [customer.py L1104–1146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1104-L1146) `make_contact`

---

<a id="e-buy-258"></a>

### E-BUY-258 · Supplier primary address creation

`automation` · trigger `on_update` · applies to Supplier · confidence high

Only during the insert save, when a first address line was entered, a primary billing and shipping address linked to the supplier is created and stored as primary with its formatted display.

**Conditions**

- Requires the new-document flag set during validation and `address_line1`.

**Refused when**

- A missing city or country stops creation and lists the mandatory fields.

**Edge cases**

- The address is inserted with the saver's own permissions unless the document flags ignore them.

**Evidence** [supplier.py L264–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L264-L274) `Supplier.create_primary_address`; [customer.py L1149–1160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1149-L1160) `make_address`

---

<a id="e-buy-259"></a>

### E-BUY-259 · Portal users linked to contacts

`automation` · trigger `on_update` · applies to Supplier · confidence high

When the set of portal users is non-empty and differs from the saved set, contacts whose user or email matches one of them and which are not already linked to the supplier get a supplier link, saved without permission checks.

**Evidence** [supplier.py L129–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L129-L129) `Supplier.on_update`; [website_list_for_contact.py L377–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L377-L434) `link_portal_users_to_contacts`

**Tests cited** `TestSupplierPortal.test_portal_user_contact_link`

---

<a id="e-buy-260"></a>

### E-BUY-260 · Supplier role for portal users

`permission` · trigger `validate` · applies to Supplier · confidence high

Validation offers the Supplier role to each newly added portal user row. If the user already has it nothing happens; a saver without System Manager is only told to add it; otherwise the role is added and announced.

**Conditions**

- Only rows that are new are considered.

**Edge cases**

- Without System Manager the saver is told to add the role manually.
- When the role is added it is announced.

**Evidence** [supplier.py L131–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L131-L133) `Supplier.add_role_for_user`; [website_list_for_contact.py L354–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L354-L374) `add_role_for_portal_user`

---

<a id="e-buy-261"></a>

### E-BUY-261 · Supplier role helper

`permission` · trigger `called-by:_add_supplier_role` · applies to Supplier · confidence high

A supplier-specific helper applies the same logic: for a new portal user row lacking the Supplier role, add it only when the current user is a System Manager, otherwise show a reminder.

**Edge cases**

- Without System Manager the saver is told to add the role manually.
- When the role is added it is announced.

**Open questions**

- No caller of this helper was found in the source; validation uses the shared portal role function.

**Evidence** [supplier.py L135–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L135-L153) `Supplier._add_supplier_role`

---

<a id="e-buy-262"></a>

### E-BUY-262 · Supplier save validation

`validation` · trigger `validate` · applies to Supplier · confidence high

Validation records whether the record is new, requires a series when naming by series, validates party accounts and that the default price list is usable for buying, checks the group, re-renders the primary address text when it changed, checks internal supplier and primary link rules, assigns portal roles and checks account currencies.

**Steps**

1. Set the new-document flag.
2. Check series, accounts and price list.
3. Check group and address.
4. Check internal supplier and primary links.
5. Assign roles and check currencies.

**Settings**

- Global default `supp_master_name`

**Refused when**

- A missing series under series naming stops the save.
- A default price list not enabled for buying is refused.

**Edge cases**

- Address permissions are checked while rendering unless the save ignores permissions.
- The account row checks and their refusals are stated in [E-BUY-263](/kb/rules/e-buy-3/#e-buy-263) and [E-BUY-264](/kb/rules/e-buy-3/#e-buy-264).

**Evidence** [supplier.py L155–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L155-L173) `Supplier.validate`; [price_list.py L148–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L148-L154) `validate_default_price_list_side`

---

<a id="e-buy-263"></a>

### E-BUY-263 · Supplier party account rows

`validation` · trigger `validate` · applies to Supplier · confidence high

Each company may have only one account row. Both the payable and the advance account must belong to the row company, not be a group and not be disabled. The account currency must agree with existing ledger entries for the party, and the supplier billing currency must equal the company currency or the account currency.

**Refused when**

- A duplicate company row is refused.
- An account of another company or a group account is refused.
- A disabled account is refused.
- An account currency conflicting with posted entries is refused.
- A billing currency matching neither the company nor the account currency is refused.

**Edge cases**

- When a global default company exists its currency is used in place of the row company currency.

**Evidence** [party.py L690–714](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L690-L714) `validate_party_accounts`; [party.py L716–740](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L716-L740) `validate_party_account_rows`; [accounts_controller.py L4000–4015](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4000-L4015) `validate_account_head`; [party.py L669–686](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L669-L686) `validate_party_gle_currency`; [supplier.py L163–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L163-L173) `Supplier.validate`

**Tests cited** `TestSupplier.test_party_account_must_be_payable`

---

<a id="e-buy-264"></a>

### E-BUY-264 · Supplier account currency match

`validation` · trigger `validate` · applies to Supplier · confidence high

For each account row, a payable account currency and an advance account currency, when set, must each equal the supplier billing currency or the company currency.

**Refused when**

- A payable account in another currency is refused.
- An advance account in another currency is refused.

**Porting notes**

- The refusal text refers to customer billing currency even for suppliers.

**Evidence** [transaction_base.py L363–411](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L363-L411) `TransactionBase.validate_currency_for_receivable_payable_and_advance_account`; [supplier.py L163–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L163-L173) `Supplier.validate`

---

<a id="e-buy-265"></a>

### E-BUY-265 · Supplier group must be a leaf

`validation` · trigger `validate` · applies to Supplier · confidence high

A selected supplier group may not be a group node. An empty group is allowed.

**Refused when**

- A group-type supplier group is refused.

**Evidence** [supplier.py L175–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L175-L183) `Supplier.validate_supplier_group`

**Tests cited** `TestSupplier.test_supplier_group_must_be_a_leaf_on_insert`

---

<a id="e-buy-266"></a>

### E-BUY-266 · Primary contact and address ownership

`validation` · trigger `validate` · applies to Supplier · confidence high

A changed primary contact or primary address must be linked to this supplier through a Dynamic Link. Unchanged or empty values are not checked.

**Refused when**

- A contact or address not linked to the supplier is refused.

**Evidence** [supplier.py L185–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L185-L207) `Supplier.validate_primary_contact_and_address`

**Tests cited** `TestSupplier.test_primary_contact_must_be_linked_to_supplier`

---

<a id="e-buy-267"></a>

### E-BUY-267 · Copy supplier group defaults

`defaulting` · trigger `api:erpnext.buying.doctype.supplier.supplier.Supplier.get_supplier_group_details` · applies to Supplier · confidence high

When the supplier group defaults are fetched into a supplier, the user must have read permission on the Supplier Group. The supplier's `payment_terms` is set to empty and its `accounts` rows are cleared, then one row is added per account row of the group copying only `company` and `account`, and the group's `payment_terms` is copied when it has a value. An advance account set on a group row is not carried over, and any advance account previously entered on the supplier is lost with the cleared rows. The change is made on the document in memory and takes effect only when the form is saved.

**Refused when**

- The user may not read the Supplier Group: the framework refuses the fetch.

**Edge cases**

- Existing payment terms and account rows are discarded even when the group has none.

**Evidence** [supplier.py L209–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L209-L222) `Supplier.get_supplier_group_details`

**Tests cited** `TestSupplier.test_get_supplier_group_details`

---

<a id="e-buy-268"></a>

### E-BUY-268 · One internal supplier per company

`validation` · trigger `validate` · applies to Supplier · confidence high

A supplier not marked internal has its represented company cleared. Unless disabled, saving is refused if another enabled internal supplier represents the same company.

**Refused when**

- A second enabled internal supplier for the represented company is refused and the existing one linked.

**Edge cases**

- The lookup runs even for non-internal suppliers, matching on an empty represented company against internal suppliers only.

**Evidence** [supplier.py L224–252](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L224-L252) `Supplier.validate_internal_supplier`

**Tests cited** `TestSupplier.test_disabled_internal_supplier_does_not_block_new_one`

---

<a id="e-buy-269"></a>

### E-BUY-269 · Supplier deletion cleanup

`automation` · trigger `on_trash` · applies to Supplier · confidence high

Deleting a supplier first clears its primary contact and address pointers, then removes every linked contact and address: those linked only to this supplier are deleted and shared ones just lose the link.

**Edge cases**

- The linked contacts and addresses are deleted or saved without any permission bypass, so a user lacking rights on them cannot delete the supplier.

**Evidence** [supplier.py L276–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L276-L282) `Supplier.on_trash`; [address_and_contact.py L142–161](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/address_and_contact.py#L142-L161) `delete_contact_and_address`; [address_and_contact.py L142–161](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/address_and_contact.py#L142-L161) `delete_contact_and_address`

---

<a id="e-buy-270"></a>

### E-BUY-270 · Supplier rename and merge

`validation` · trigger `before_rename` · applies to Supplier · confidence high

Merging suppliers is refused when, in any company, both have ledger entries in different currencies. After a rename under name-based naming the supplier name field is set to the new identifier.

**Settings**

- Global default `supp_master_name`

**Refused when**

- A merge of suppliers with differing ledger currencies is refused.

**Evidence** [supplier.py L284–286](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L284-L286) `Supplier.before_rename`; [supplier.py L288–290](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L288-L290) `Supplier.after_rename`; [party.py L1252–1265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1252-L1265) `validate_party_currency_before_merging`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-buy-271"></a>

### E-BUY-271 · Supplier contact and address picker

`permission` · trigger `api:erpnext.buying.doctype.supplier.supplier.get_supplier_primary` · applies to Supplier · confidence high

The primary contact and address picker accepts only the type Contact or Address. It requires permission on the Supplier itself, not on the contact or address. It returns the Contact or Address records linked to that supplier (link type Supplier) whose record name contains the search text, with `email_id` as a second column for contacts. It receives `start` and `page_len` but applies neither, so every match is returned at once, and it sets no ordering and no filter on disabled records.

**Refused when**

- A `type` other than Contact or Address is refused with a permission error.
- A user without permission on the supplier is refused.

**Evidence** [supplier.py L293–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier.py#L293-L325) `get_supplier_primary`

---

<a id="e-buy-272"></a>

### E-BUY-272 · Supplier dashboard links

`report` · trigger `called-by:get_data` · applies to Supplier · confidence high

The supplier dashboard groups requests and quotations, orders, receipts and invoices, payment entries and bank accounts, and pricing rules. Links use the supplier field, the party field for payments and bank accounts, and a party type dynamic link.

**Evidence** [supplier_dashboard.py L4–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_dashboard.py#L4-L15) `get_data`

---

<a id="e-buy-274"></a>

### E-BUY-274 · Supplier overview payload

`report` · trigger `api:erpnext.buying.doctype.supplier.supplier_overview.get_supplier_overview` · applies to Supplier · confidence high

After access checks, an unknown period falls back to the current fiscal year. The response carries company currency, period range, as-of date and accounting permission, then the position, trend, delivery and pipeline sections. Delivery is measured only up to today. A failing section is returned empty, flagged in errors and logged, without failing the whole response.

**Conditions**

- Accounting figures require read on Purchase Invoice and GL Entry.

**Settings**

- Allowed periods come from the shared list, defaulting to Current Fiscal Year.

**Edge cases**

- Last 12 Months runs from the first day of the month eleven months before today to today. This Quarter runs from the first day of the current calendar quarter to today. Current Fiscal Year runs from the company fiscal year start to the earlier of today and its end. Last Fiscal Year is the whole previous fiscal year, and falls back to the current one when no previous year exists. With no fiscal year for the company, both fiscal options use the twelve months up to today.

**Evidence** [supplier_overview.py L21–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L21-L56) `get_supplier_overview`; [supplier_overview.py L94–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L94-L97) `accounts_access`; [customer_overview.py L132–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L132-L142) `resolve_period`; [customer_overview.py L132–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L132-L151) `resolve_period`

---

<a id="e-buy-275"></a>

### E-BUY-275 · Supplier payables card

`report` · trigger `api:erpnext.buying.doctype.supplier.supplier_overview.get_supplier_payables` · applies to Supplier · confidence high

Payables are returned only when the user can read Purchase Invoice and GL Entry and is permitted on the Accounts Payable report, else nothing. It gives outstanding with unpaid bill count and days to pay, overdue with its percentage change against 30 days earlier where a rise is bad, advances and ageing.

**Conditions**

- Overdue comparison date is today minus 30 days.

**Edge cases**

- The ageing block carries the buckets, their total, the overdue part, and the overdue share of the total as a percentage rounded to one decimal, which is 0 when the total is zero.
- The figure for 30 days earlier comes from running the payable report a second time as of that date.

**Formula**

Change percent = (current − previous) / abs(previous) × 100, one decimal, none when previous is zero.

**Evidence** [supplier_overview.py L59–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L59-L82) `get_supplier_payables`; [supplier_overview.py L100–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L100-L101) `payables_access`; [customer_overview.py L500–503](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L500-L503) `pct_change`; [customer_overview.py L278–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L278-L287) `ageing`; [supplier_overview.py L67–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L67-L67) `get_supplier_payables`

---

<a id="e-buy-283"></a>

### E-BUY-283 · Supplier overview endpoint: period, company currency and isolated sections

`report` · trigger `api:erpnext.buying.doctype.supplier.supplier_overview.get_supplier_overview` · applies to Supplier · confidence high

The externally callable method `get_supplier_overview` first runs the supplier and company permission check. A requested `period` that is not one of Current Fiscal Year, Last 12 Months, This Quarter or Last Fiscal Year is silently replaced by Current Fiscal Year, which is also the default. The reference date `as_of` is today, the period dates come from `resolve_period`, and the returned `currency` is the company `default_currency`. Four sections are computed one after another: position, trend, delivery and pipeline. A section that raises an exception is returned as null, marked with 1 under `errors`, and logged, while the other sections are still computed.

**Conditions**

- The caller passes the permission check.

**Steps**

1. Check access for the supplier and company.
2. Normalise the period and resolve the date range.
3. Evaluate whether the caller has accounts access.
4. Compute position, trend, delivery and pipeline, each inside its own error guard.
5. Return supplier, company, currency, period, the date range, the reference date, the accounts permission flag, the errors map and the four sections.

**Edge cases**

- The delivery section receives the earlier of the period end date and `as_of` as its end date; position and trend receive the unclipped end date; pipeline takes no period at all.

**Porting notes**

- A failure inside a section does not fail the request; it is written to the error log with a title naming the section.

**Evidence** [supplier_overview.py L21–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L21-L56) `get_supplier_overview`; [customer_overview.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L11-L11) `<module>`

---

<a id="e-buy-284"></a>

### E-BUY-284 · Date range of the party overview period

`calculation` · trigger `called-by:get_supplier_overview` · applies to Supplier · confidence high

The period choice is turned into a from date and a to date relative to the reference date. Last 12 Months runs from the first day of the month eleven months before the reference month to the reference date. This Quarter runs from the first day of the calendar quarter to the reference date. For the two fiscal-year choices the fiscal year of the company containing the reference date is looked up; when there is none, the range is the twelve months ending on the reference date. Last Fiscal Year uses the whole fiscal year that ends the day before the current one starts, and when no such year exists it falls through to the current-year result. Current Fiscal Year runs from the fiscal year start to the earlier of the reference date and the fiscal year end.

**Edge cases**

- Quarters are calendar quarters starting in January, April, July and October, independent of the company fiscal year.

**Evidence** [customer_overview.py L132–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L132-L153) `resolve_period`; [supplier_overview.py L28–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L28-L29) `get_supplier_overview`

---

<a id="e-buy-285"></a>

### E-BUY-285 · Who may read the supplier overview

`permission` · trigger `called-by:get_supplier_overview` · applies to Supplier · confidence high

Every externally callable method of the supplier overview first requires read permission on that specific `Supplier` record. When a company is given and the user has user permissions restricting `Company`, the company must be one of the permitted values. A user with no company user permission may name any company.

**Conditions**

- The company restriction is checked only when a company argument is given; the companies lookup of the overview calls the check without one.

**Refused when**

- The user lacks read permission on the supplier record: the request is refused with a permission error saying it is not permitted.
- The user has company user permissions and the requested company is not among them: the request is refused with a permission error naming the company.

**Evidence** [supplier_overview.py L85–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L85-L91) `check_access`

---

<a id="e-buy-286"></a>

### E-BUY-286 · Accounting visibility gates of the supplier overview

`permission` · trigger `called-by:get_supplier_overview, called-by:get_supplier_payables, called-by:get_supplier_transactions` · applies to Supplier · confidence high

Accounts access means the user has read permission on both `Purchase Invoice` and `GL Entry`. Payables access additionally requires that the user is permitted to run the Accounts Payable report. Accounts access controls the position and trend figures and whether invoices and payments appear among recent transactions; payables access controls the payables endpoint.

**Evidence** [supplier_overview.py L94–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L94-L97) `accounts_access`; [supplier_overview.py L100–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L100-L101) `payables_access`

---

<a id="e-buy-287"></a>

### E-BUY-287 · Permission-filtered querying used by the overview

`permission` · trigger `called-by:get_supplier_overview, called-by:get_supplier_payables` · applies to Supplier · confidence high

Overview queries built through the `permitted` helper apply the current user's record-level permissions, so totals can cover only the documents the user may see. Figures that would be misleading if partial use the stricter `_unrestricted_read` test, which is true only when the user has read permission on the document type and no record-level match condition applies to it.

**Porting notes**

- The row filtering is supplied by the framework query builder; a port must apply the same record-level restriction inside aggregates.

**Evidence** [customer_overview.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L115-L118) `permitted`; [customer_overview.py L96–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L96-L100) `_unrestricted_read`; [supplier_overview.py L117–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L117-L124) `purchase_totals`

---

<a id="e-buy-288"></a>

### E-BUY-288 · Net purchases total and bill count for a date range

`calculation` · trigger `called-by:position, called-by:payment_days` · applies to Supplier, Purchase Invoice · confidence high

Net purchases of a supplier for a company and date range is the sum of `base_net_total` (company currency, net of taxes) over submitted purchase invoices that are not opening entries and whose `posting_date` lies in the range, both ends included. Returns are part of the sum, so their negative net totals reduce it. The accompanying bill count counts only invoices with `is_return` equal to zero. With no invoices the total is zero and the count is zero.

**Edge cases**

- The query applies the reader's own record permissions, so a user restricted to some invoices gets totals over those invoices only, without any notice; the same holds for the other overview queries built with `permitted`.

**Formula**

net purchases = sum(base_net_total); bill count = number of rows with is_return = 0

**Evidence** [supplier_overview.py L115–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L115-L125) `purchase_totals`; [supplier_overview.py L104–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L104-L112) `invoice_filters`; [customer_overview.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L115-L118) `permitted`

---

<a id="e-buy-289"></a>

### E-BUY-289 · Net purchases tile compared with the year before

`report` · trigger `called-by:get_supplier_overview` · applies to Supplier, Purchase Invoice · confidence high

The position section returns net purchases of the period, the number of non-return bills, and the percentage change against the same date range shifted twelve months earlier. An increase is flagged as favourable. The change is the difference divided by the absolute previous value, times 100, rounded to one decimal, and is null when the previous value is zero. Without accounts access the section is an empty object.

**Conditions**

- The caller has accounts access.

**Edge cases**

- The comparison range is obtained by shifting both period dates back twelve months, not by taking the previous fiscal year record.
- Both periods are totalled through the `permitted` helper, so they cover only the invoices the user's record-level permissions allow ([E-BUY-287](/kb/rules/e-buy-3/#e-buy-287)).

**Formula**

delta = round((current - previous) / abs(previous) * 100, 1), null when previous = 0

**Evidence** [supplier_overview.py L128–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L128-L141) `position`; [customer_overview.py L500–503](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L500-L503) `pct_change`; [customer_overview.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L115-L118) `permitted`

---

<a id="e-buy-290"></a>

### E-BUY-290 · Monthly purchased and paid trend

`report` · trigger `called-by:get_supplier_overview` · applies to Supplier, Purchase Invoice, Payment Entry, Journal Entry · confidence high

With accounts access, the trend section returns one point per calendar month from the month of the period start to the month of the period end. Purchased is the sum of `base_grand_total` of submitted, non-opening purchase invoices by `posting_date`. Paid is the sum of three sources by posting date: `base_paid_amount` of those invoices that have `is_paid` set; submitted payment entries for this supplier and company of type Pay (positive `base_paid_amount`) or Receive (negative `base_received_amount`); and journal payments (see the journal payment rule). A month without data shows zero for both, and the section totals are the sums over the points.

**Conditions**

- The caller has accounts access; otherwise the section is null.

**Edge cases**

- Returns carry negative totals and lower the purchased figure of their month.
- Payment entries are matched on party, company, type and posting date only, so advances count in the month paid.
- The invoice and payment entry amounts are read through the `permitted` helper, so only documents the user's record-level permissions allow are summed ([E-BUY-287](/kb/rules/e-buy-3/#e-buy-287)); journal payments follow [E-BUY-291](/kb/rules/e-buy-3/#e-buy-291).

**Porting notes**

- The payment entry query goes through the same permission-filtered helper, so entries the user cannot see are left out.

**Formula**

paid(month) = invoices paid at billing + payment entries of type Pay - payment entries of type Receive + journal net

**Evidence** [supplier_overview.py L144–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L144-L192) `trend`; [supplier_overview.py L104–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L104-L112) `invoice_filters`; [supplier_overview.py L213–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L213-L218) `monthly`; [customer_overview.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L115-L118) `permitted`

---

<a id="e-buy-291"></a>

### E-BUY-291 · Journal entries counted as supplier payments

`calculation` · trigger `called-by:trend` · applies to Journal Entry, Supplier · confidence medium

A journal entry counts as a payment to the supplier only when it is submitted, belongs to the company, has `voucher_type` Bank Entry or Cash Entry, falls in the date range, and has an account line with party type Supplier naming this supplier. The amount of each matching line is its `debit` minus its `credit`, so a refund lowers the paid figure. A user without read permission on `Journal Entry` gets no journal payments at all, without any notice.

**Edge cases**

- The journal entries are read through the `permitted` helper, so record-level permissions also limit which entries are counted ([E-BUY-287](/kb/rules/e-buy-3/#e-buy-287)).

**Open questions**

- That only the lines of this supplier (not other lines of the same entry) are returned depends on how the framework joins the child table for both filter and selected fields; the code relies on it.

**Formula**

amount = debit - credit

**Evidence** [supplier_overview.py L195–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L195-L210) `journal_payments`; [customer_overview.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L115-L118) `permitted`

---

<a id="e-buy-292"></a>

### E-BUY-292 · Amounts are grouped by calendar month

`calculation` · trigger `called-by:trend` · applies to Supplier · confidence high

Dated amounts from the trend sources are added into buckets keyed by the first day of their calendar month. A missing amount counts as zero.

**Formula**

total of a month = sum of amounts whose date falls in the month

**Evidence** [supplier_overview.py L213–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L213-L218) `monthly`

---

<a id="e-buy-293"></a>

### E-BUY-293 · Delivery performance: classification of order lines

`report` · trigger `called-by:get_supplier_overview` · applies to Supplier, Purchase Order · confidence high

Delivery performance looks at lines of submitted purchase orders of the supplier and company whose order status is not Closed and whose `schedule_date` lies between the period start and the earlier of the period end and today. A line with `received_qty` at least equal to `qty` is classed late when its fulfilment date is after the due date and on time otherwise; a fully received line for which no fulfilment date can be established is ignored. A line not fully received is classed overdue when its due date is before today and the line is not closed; otherwise it is not counted. The order lines are read through the `permitted` helper, so only orders that the user's record-level permissions allow are classified and counted ([E-BUY-287](/kb/rules/e-buy-3/#e-buy-287)).

**Conditions**

- The user has read permission on both `Purchase Order` and `Purchase Receipt`; otherwise the section is null.

**Edge cases**

- A line due today and not yet received is not overdue.
- A fully received closed line is still classed on time or late.
- Fulfilment dates come from the separate fulfilment-date rule.

**Evidence** [supplier_overview.py L221–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L221-L260) `delivery`; [supplier_overview.py L46–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L46-L46) `get_supplier_overview`; [customer_overview.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L115-L118) `permitted`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-buy-294"></a>

### E-BUY-294 · Delivery performance: counts, on-time rate and scorecard link

`calculation` · trigger `called-by:get_supplier_overview` · applies to Supplier, Purchase Order, Supplier Scorecard · confidence high

The delivery section returns the numbers of on-time, late and overdue lines, their total as `lines`, and the number of distinct orders that contributed a counted line. The on-time rate is on-time lines divided by all counted lines times 100, rounded to one decimal, and null when no line was counted. A `scorecard` flag is true when a supplier scorecard named after the supplier exists and the user may read scorecards.

**Edge cases**

- Overdue lines are part of the denominator of the on-time rate.

**Formula**

on_time_rate = round(on_time / (on_time + late + overdue) * 100, 1)

**Evidence** [supplier_overview.py L247–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L247-L272) `delivery`

---

<a id="e-buy-295"></a>

### E-BUY-295 · Date on which an order line became fully received

`calculation` · trigger `called-by:delivery` · applies to Purchase Order, Purchase Receipt, Purchase Invoice · confidence high

For each order line, received quantities are collected from submitted purchase receipt lines (linked by `purchase_order_item`) and from submitted purchase invoice lines of invoices with `update_stock` set (linked by `po_detail`), for the same supplier and company. `received_qty` is summed per line and posting date across both sources, then accumulated in date order. The fulfilment date is the first date from which the running total stays at or above the ordered quantity; if a later entry such as a return takes the total below it, the date is cleared until the total recovers. Lines never reaching the quantity get no date.

**Steps**

1. Collect receipts per line and posting date from each of the two sources the user can read.
2. Sort the dates of a line ascending and keep a running total.
3. Clear the candidate date whenever the total is below the ordered quantity; otherwise keep the first date at which it was reached.

**Edge cases**

- A source document type the user cannot read is skipped, which can turn a delivered line into one without a fulfilment date.
- With no order lines nothing is queried.
- The running total is compared with the order line `qty` as stored, without unit conversion in this calculation.
- Receipt and invoice lines are read through the `permitted` helper, so a document hidden by the user's record-level permissions is left out, just like a document type the user cannot read ([E-BUY-287](/kb/rules/e-buy-3/#e-buy-287)).

**Evidence** [supplier_overview.py L275–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L275-L312) `fulfilment_dates`; [supplier_overview.py L246–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L246-L246) `delivery`; [customer_overview.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L115-L118) `permitted`

---

<a id="e-buy-296"></a>

### E-BUY-296 · Pipeline tiles depend on document permissions

`permission` · trigger `called-by:get_supplier_overview` · applies to Supplier, Supplier Quotation, Purchase Order · confidence high

The pipeline section contains the open quotation tile only when the user may read `Supplier Quotation`, and the receipt, billing and late tiles only when the user may read `Purchase Order`. With neither permission the section is an empty object. The tiles are not restricted to the selected period.

**Evidence** [supplier_overview.py L315–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L315-L321) `pipeline`

---

<a id="e-buy-297"></a>

### E-BUY-297 · Open supplier quotations tile

`report` · trigger `called-by:pipeline` · applies to Supplier Quotation · confidence high

The quotation tile covers submitted quotations of the supplier and company whose stored `status` is Submitted or Partially Ordered. It returns the sum of `base_grand_total` (company currency), the number of quotations, and how many are expiring, meaning `valid_till` is between today and seven days after today, both included. All three are zero when nothing matches.

**Edge cases**

- A quotation whose validity has passed but whose stored status has not yet been changed to Expired still counts in the value and count, but not as expiring.
- Quotations without `valid_till` are never counted as expiring.
- The query runs through the `permitted` helper, so the value and counts cover only the quotations the user's record-level permissions allow ([E-BUY-287](/kb/rules/e-buy-3/#e-buy-287)).

**Evidence** [supplier_overview.py L324–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L324-L336) `open_quotations`; [supplier_overview.py L18–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L18-L18) `<module>`; [customer_overview.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L115-L118) `permitted`

---

<a id="e-buy-298"></a>

### E-BUY-298 · Pending receipt tile and per-line valuation

`calculation` · trigger `called-by:pipeline` · applies to Purchase Order · confidence high

The order tiles use lines of submitted purchase orders of the supplier and company whose order status is not Closed, Completed, On Hold or Delivered, skipping lines marked closed. A line is valued at a rate equal to `base_amount` divided by `qty`, or zero when the quantity is zero. The received quantity is `received_qty` limited to the range from zero to the ordered quantity. When quantity remains to be received, its value is added to the order's pending receipt. The tile returns the total rounded to 2 decimals, the number of orders with pending quantity, their sorted names, and as `next_due` the earliest schedule date that is today or later.

**Edge cases**

- A pending line with zero rate still makes its order count.
- A pending line without a schedule date is in the receipt tile but in neither next due nor overdue.
- Lines with zero quantity contribute nothing.
- `next_due` is null when no pending line is due today or later.
- The order lines are read through the `permitted` helper, so the pending receipt figures cover only the orders the user's record-level permissions allow ([E-BUY-287](/kb/rules/e-buy-3/#e-buy-287)).

**Formula**

rate = base_amount / qty; received = min(max(received_qty, 0), qty); pending value = (qty - received) * rate

**Evidence** [supplier_overview.py L339–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L339-L357) `order_tiles`; [supplier_overview.py L360–392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L360-L392) `order_tiles`; [supplier_overview.py L17–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L17-L17) `<module>`; [customer_overview.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L115-L118) `permitted`

---

<a id="e-buy-299"></a>

### E-BUY-299 · Received but unbilled tile

`calculation` · trigger `called-by:pipeline` · applies to Purchase Order, Purchase Invoice · confidence high

For each open, non-closed order line the unbilled value is the capped received quantity minus the invoiced quantity of that line, times the line rate. Only positive values are added to the order. The tile returns their total rounded to 2 decimals, the number of orders and their sorted names. When invoiced quantities are not available because the user does not have unrestricted read access to purchase invoices, the whole billing tile is null rather than partial.

**Edge cases**

- An over-billed line is ignored and does not offset other lines of the same order.
- A line with no invoice counts its full received quantity as unbilled.
- The order lines are read through the `permitted` helper, so the received but unbilled figures cover only the orders the user's record-level permissions allow ([E-BUY-287](/kb/rules/e-buy-3/#e-buy-287)).

**Formula**

unbilled = (received - invoiced quantity) * rate, counted only when &gt; 0

**Evidence** [supplier_overview.py L359–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L359-L371) `order_tiles`; [supplier_overview.py L393–399](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L393-L399) `order_tiles`; [customer_overview.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L115-L118) `permitted`

---

<a id="e-buy-300"></a>

### E-BUY-300 · Overdue deliveries tile

`calculation` · trigger `called-by:pipeline` · applies to Purchase Order · confidence high

A pending order line whose schedule date is before today adds its pending value to the late figure of its order. The tile returns the total rounded to 2 decimals, the number of late orders, their sorted names, and `days_late`, the number of days from the oldest overdue schedule date to today. `days_late` is null when nothing is overdue.

**Edge cases**

- A line due today is treated as upcoming, not late.
- The order lines are read through the `permitted` helper, so the overdue figures cover only the orders the user's record-level permissions allow ([E-BUY-287](/kb/rules/e-buy-3/#e-buy-287)).

**Formula**

days late = today - earliest overdue due date

**Evidence** [supplier_overview.py L373–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L373-L385) `order_tiles`; [supplier_overview.py L400–405](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L400-L405) `order_tiles`; [customer_overview.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L115-L118) `permitted`

---

<a id="e-buy-301"></a>

### E-BUY-301 · Invoiced quantity per order line is shown only to unrestricted readers

`permission` · trigger `called-by:order_tiles` · applies to Purchase Invoice, Purchase Order · confidence high

Invoiced quantities are returned only when the user has read permission on `Purchase Invoice` with no record-level restriction; otherwise the answer is null, meaning unknown. With no order lines the answer is an empty map without a query.

**Evidence** [supplier_overview.py L409–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L409-L414) `invoiced_quantities`; [customer_overview.py L96–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L96-L100) `_unrestricted_read`

---

<a id="e-buy-302"></a>

### E-BUY-302 · Invoiced quantity against purchase order lines

`calculation` · trigger `called-by:invoiced_quantities` · applies to Purchase Invoice, Purchase Order · confidence high

Invoiced quantity per order line is the sum of `qty` of purchase invoice lines linked through `po_detail`, over submitted invoices. Ordinary invoices always count. A return (debit note) counts only when its `update_billed_amount_in_purchase_order` is set, and then with its negative quantity. The query has no company or supplier filter; the order line identifiers define the scope.

**Formula**

invoiced_qty(line) = sum(qty) over submitted lines with is_return = 0 or update_billed_amount_in_purchase_order = 1

**Evidence** [supplier_overview.py L417–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L417-L439) `get_invoiced_qty_against_po_items`

---

<a id="e-buy-303"></a>

### E-BUY-303 · Supplier payables endpoint

`report` · trigger `api:erpnext.buying.doctype.supplier.supplier_overview.get_supplier_payables` · applies to Supplier, Purchase Invoice · confidence high

The method returns nothing when the user lacks payables access. Otherwise it returns, in the company `default_currency`: the outstanding amount with the count of unpaid bills and the days to pay; the overdue amount with its percentage change against the overdue amount computed as of 30 days earlier, where an increase is flagged as unfavourable; the unapplied advances; and the ageing summary, which totals the buckets, totals the overdue buckets and gives overdue as a percentage of the total rounded to one decimal (zero when the total is zero).

**Conditions**

- The supplier and company permission check passes.
- The user has payables access.

**Edge cases**

- Unlike the overview sections, a failure here is not caught and fails the whole request.
- The overdue change is (current minus earlier) divided by the absolute earlier amount, times 100, rounded to one decimal; it is null when the earlier overdue amount is zero.

**Evidence** [supplier_overview.py L59–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L59-L82) `get_supplier_payables`; [customer_overview.py L278–288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L278-L288) `ageing`; [customer_overview.py L500–503](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L500-L503) `pct_change`

---

<a id="e-buy-304"></a>

### E-BUY-304 · Outstanding, overdue and ageing buckets from the payable report

`calculation` · trigger `called-by:get_supplier_payables` · applies to Supplier, Purchase Invoice · confidence high

Payable figures are taken from the Accounts Payable report run for this company and supplier as of the given date, ageing by due date with ranges 30, 60, 90. Only report rows with a positive `outstanding` are used, so debit balances and unapplied payments do not net against bills. Outstanding is their sum, overdue is the sum of their `total_due`, not due is outstanding minus overdue, and the overdue buckets are `range1` to `range4`, labelled 0 to 30, 31 to 60, 61 to 90 and more than 90 days.

**Edge cases**

- The report puts a row dated after the ageing date in none of these ranges, so it is not due; a bill due on the report date has age zero and falls in the first overdue bucket.

**Formula**

outstanding = sum(outstanding &gt; 0); overdue = sum(total_due); not due = outstanding - overdue

**Evidence** [supplier_overview.py L442–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L442-L472) `payables`; [accounts_receivable.py L837–858](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L837-L858) `ReceivablePayableReport.set_ageing`; [accounts_receivable.py L860–872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L860-L872) `ReceivablePayableReport.get_ageing_data`

---

<a id="e-buy-305"></a>

### E-BUY-305 · Count of unpaid supplier bills

`calculation` · trigger `called-by:get_supplier_payables` · applies to Purchase Invoice · confidence high

The unpaid bill count is the number of submitted purchase invoices of the supplier and company that are not returns and have `outstanding_amount` greater than zero. No date limit applies and opening invoices are included.

**Edge cases**

- The count runs through the `permitted` helper, so it covers only the invoices the user's record-level permissions allow ([E-BUY-287](/kb/rules/e-buy-3/#e-buy-287)).

**Evidence** [supplier_overview.py L475–487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L475-L487) `unpaid_bills`; [customer_overview.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L115-L118) `permitted`

---

<a id="e-buy-306"></a>

### E-BUY-306 · Days to pay

`calculation` · trigger `called-by:get_supplier_payables` · applies to Supplier, Purchase Invoice · confidence high

Days to pay estimates how many days of recent purchasing the outstanding amount represents. The history window is the number of days from the earliest non-opening submitted bill posted after 365 days before today up to today, counted inclusively. Trailing purchases are net purchases from that many days before today to today. The result is outstanding divided by the average daily purchase, rounded to a whole number.

**Conditions**

- Outstanding is greater than zero.
- At least 30 days of history exist.
- Trailing net purchases are greater than zero.
- The result is at most 730.

**Edge cases**

- Whenever a condition fails the value is null.
- The numerator is the gross outstanding amount while the denominator uses purchases net of taxes (`base_net_total`), with returns deducted.
- The earliest bill is found with the permission-checked list query and the trailing purchases through the `permitted` helper, so both cover only the invoices the user may see ([E-BUY-287](/kb/rules/e-buy-3/#e-buy-287)).

**Formula**

history = (today - first bill date) + 1; days = round(outstanding / (trailing net purchases / history))

**Evidence** [supplier_overview.py L490–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L490-L514) `payment_days`; [supplier_overview.py L115–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L115-L125) `purchase_totals`; [customer_overview.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L115-L118) `permitted`

---

<a id="e-buy-307"></a>

### E-BUY-307 · Advances paid to the supplier

`calculation` · trigger `called-by:get_supplier_payables` · applies to Supplier, Payment Entry, Journal Entry · confidence high

The advances figure is shown only to a user with unrestricted read access to `Payment Ledger Entry`; others get null. It is taken from the shared advance helper for party type Supplier, the company, this supplier and posting dates up to today, and is zero when the helper returns nothing for the supplier.

**Evidence** [supplier_overview.py L517–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L517-L524) `advances`; [customer_overview.py L96–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L96-L100) `_unrestricted_read`

---

<a id="e-buy-308"></a>

### E-BUY-308 · What counts as an unapplied party advance

`calculation` · trigger `called-by:advances` · applies to Payment Entry, Journal Entry, Supplier · confidence high

The helper reads payment ledger entries that are not delinked, for accounts whose `account_type` equals the party type's account type, up to the posting date, excluding voucher types registered as invoice document types. The advance is the sum of two parts. In the Liability-side account of a payable party, negative amounts whose `against_voucher_no` is the voucher itself are summed and taken as positive. In each Asset-side advance account of the same account type, the net sum is added as a positive amount only when it is negative.

**Edge cases**

- For receivable parties the two account root types are swapped.

**Formula**

advance = abs(sum(unallocated negative amounts on the payable account)) + sum over advance accounts of abs(net) where net &lt; 0

**Evidence** [party.py L1136–1193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1136-L1193) `get_partywise_advanced_payment_amount`; [supplier_overview.py L520–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L520-L524) `advances`

---

<a id="e-buy-309"></a>

### E-BUY-309 · Recent supplier transactions list

`report` · trigger `api:erpnext.buying.doctype.supplier.supplier_overview.get_supplier_transactions` · applies to Purchase Invoice, Purchase Order, Purchase Receipt, Payment Entry · confidence high

The method lists recent submitted documents of the supplier for a company. `limit` defaults to 20, is replaced by 20 when it converts to zero, and is capped at 100. `doc_type` selects one of Purchase Invoice, Purchase Order, Purchase Receipt or Payment Entry; any other value, including the default All, selects all four. A type is skipped when the user cannot read it, and invoices and payments are also skipped without accounts access. The rows of all types are merged, sorted by date and then name in descending order, and cut to the limit.

**Conditions**

- The supplier and company permission check passes.

**Edge cases**

- A negative limit is not rejected by this method; its effect follows from the framework query and list slicing.

**Evidence** [supplier_overview.py L531–547](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L531-L547) `get_supplier_transactions`; [supplier_overview.py L527–527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L527-L527) `<module>`

---

<a id="e-buy-310"></a>

### E-BUY-310 · Columns and filters of each recent transaction type

`report` · trigger `called-by:get_supplier_transactions` · applies to Purchase Invoice, Purchase Order, Purchase Receipt, Payment Entry · confidence high

Each type is read with the permission-checked list query, submitted documents of the company only, ordered by its date descending then `creation` descending, up to the limit. The date is `transaction_date` for purchase orders and `posting_date` otherwise. The amount is `base_paid_amount` for payment entries and `base_grand_total` otherwise, both in company currency. Payment entries are matched by party type Supplier and party, the others by `supplier`. Each row carries name, type, date, the stored status, amount and, only for purchase invoices, the outstanding amount.

**Edge cases**

- No payment type filter is applied, so money received from the supplier is listed with its `base_paid_amount` as a positive amount.
- A missing amount is shown as zero.

**Evidence** [supplier_overview.py L550–575](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L550-L575) `transaction_rows`

---

<a id="e-buy-311"></a>

### E-BUY-311 · Invoice outstanding converted to company currency

`calculation` · trigger `called-by:transaction_rows` · applies to Purchase Invoice · confidence high

The outstanding amount of an invoice is kept in the party account currency. For display it is multiplied by 1 when that currency equals the company currency and by the invoice `conversion_rate` otherwise. No rounding is applied.

**Formula**

company-currency outstanding = outstanding_amount * (party_account_currency = company currency ? 1 : conversion_rate)

**Evidence** [supplier_overview.py L578–580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L578-L580) `invoice_outstanding`

---

<a id="e-buy-312"></a>

### E-BUY-312 · Companies that have dealings with a supplier

`report` · trigger `api:erpnext.buying.doctype.supplier.supplier_overview.get_supplier_companies` · applies to Supplier · confidence high

The method returns the sorted distinct companies found in submitted records for the supplier: purchase invoices, purchase orders, purchase receipts, supplier quotations, payment entries with party type Supplier, and ledger entries for the supplier that are not cancelled. A source is consulted only when the user can read its document type, and each lookup is the permission-checked list query. Empty company values are removed.

**Conditions**

- The user can read the supplier record.

**Evidence** [supplier_overview.py L584–601](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier/supplier_overview.py#L584-L601) `get_supplier_companies`

---

<a id="e-buy-313"></a>

### E-BUY-313 · Zero-quantity (unit price) lines in supplier quotations

`defaulting` · trigger `before_validate` · applies to Supplier Quotation · confidence high

Before validation the quotation recomputes `has_unit_price_items`, overriding any value sent by the client. When Buying Settings `allow_zero_qty_in_supplier_quotation` is off, the flag is 0. When it is on, the flag is true if at least one row with an `item_code` has an empty or zero `qty`. The same value is then used to let validation accept zero quantities (`allow_zero_qty`).

**Settings**

- Buying Settings `allow_zero_qty_in_supplier_quotation`: off forces the flag to 0 so zero quantities are not excused.

**Edge cases**

- Rows without an item code never make the flag true.

**Evidence** [supplier_quotation.py L117–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L117-L119) `SupplierQuotation.before_validate`; [supplier_quotation.py L152–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L152-L162) `SupplierQuotation.set_has_unit_price_items`

**Tests cited** `TestPurchaseOrder.test_supplier_quotation_zero_qty`, `TestPurchaseOrder.test_supplier_quotation_zero_qty_cannot_be_forced_by_the_client`

---

<a id="e-buy-314"></a>

### E-BUY-314 · Supplier quotation validation sequence and allowed statuses

`validation` · trigger `validate` · applies to Supplier Quotation · confidence high

Validation first runs the shared buying-transaction validation, then derives the status; an empty status becomes Draft. The status must be one of Draft, Submitted, Partially Ordered, Ordered, Stopped, Cancelled or Expired. The item lines are then checked and refreshed by the common buying item validation (stock levels, item eligibility, warehouse and duplicate rules), references to earlier documents are compared, whole-number units are enforced, and the validity date is checked.

**Steps**

1. Run the inherited validation.
2. Set the status and default it to Draft.
3. Refuse an unlisted status.
4. Run the common item validation.
5. Compare with previous documents.
6. Check whole numbers for `uom` with `qty` and `stock_uom` with `stock_qty`.
7. Check `valid_till`.

**Refused when**

- The status is not in the allowed list: the save is refused and the message names the allowed values.

**Edge cases**

- For a document not yet saved, status derivation only sets Draft on an amended copy and otherwise leaves the value as it is.

**Evidence** [supplier_quotation.py L121–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L121-L139) `SupplierQuotation.validate`; [status_updater.py L19–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L19-L21) `validate_status`; [status_updater.py L215–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L215-L219) `StatusUpdater.set_status`

---

<a id="e-buy-315"></a>

### E-BUY-315 · Whole-number units on quotation lines

`validation` · trigger `validate` · applies to Supplier Quotation · confidence high

All units of measure used in the child rows must be enabled. For rows whose unit is flagged `must_be_whole_number`, the quantity, rounded to the field precision, must have no fractional part. This is applied to `qty` against `uom` and to `stock_qty` against `stock_uom`. Empty or zero quantities are not checked.

**Refused when**

- A unit used on the document is disabled: the save is refused naming the disabled units.
- A quantity in a whole-number unit has a fraction: the save is refused, giving the row, the quantity and the unit.

**Evidence** [supplier_quotation.py L137–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L137-L138) `SupplierQuotation.validate`; [transaction_base.py L781–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L781-L795) `validate_uom_is_integer`; [transaction_base.py L825–841](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L825-L841) `validate_qty_is_integer`; [transaction_base.py L770–778](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L770-L778) `get_whole_number_uoms`; [uom.py L10–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom/uom.py#L10-L17) `validate_uoms_are_enabled`

**Tests cited** `TestPurchaseOrder.test_whole_number_stock_qty_must_not_be_fractional`

---

<a id="e-buy-316"></a>

### E-BUY-316 · Declared material request consistency check is inert

`validation` · trigger `validate` · applies to Supplier Quotation, Material Request · confidence medium

The quotation declares a comparison of `company` with the source Material Request header and of `item_code` and `uom` with the source Material Request line, looking the references up through `prevdoc_docname` and `prevdoc_detail_docname`. The quotation item definition stores its links in `material_request` and `material_request_item` and uses the other two names only as former field names, so the comparison finds no reference and checks nothing.

**Edge cases**

- Had a reference been present, a missing source record would be refused as an invalid reference and a repeated source line as a duplicate.

**Porting notes**

- A port must decide whether to keep the current behaviour (no check) or to implement the intended comparison.

**Open questions**

- Whether a site adds custom fields with the two looked-up names cannot be established from the code.

**Evidence** [supplier_quotation.py L164–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L164-L177) `SupplierQuotation.validate_with_previous_doc`; [transaction_base.py L108–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L108-L119) `TransactionBase.validate_with_previous_doc`; [supplier_quotation_item.json L418–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation_item/supplier_quotation_item.json#L418-L472) `<module>`

---

<a id="e-buy-317"></a>

### E-BUY-317 · Quotation validity date must not precede its date

`validation` · trigger `validate, client` · applies to Supplier Quotation · confidence high

When `valid_till` is filled it must not be earlier than `transaction_date`; the same day is allowed. On the form, a new quotation without a validity date is given one month after its transaction date.

**Refused when**

- `valid_till` is before `transaction_date`: the save is refused saying the validity date cannot precede the transaction date.

**Edge cases**

- An empty `valid_till` is accepted and such a quotation never expires through this date.
- The one-month default exists only in the browser.

**Evidence** [supplier_quotation.py L179–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L179-L181) `SupplierQuotation.validate_valid_till`; [supplier_quotation.js L34–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.js#L34-L36) `<module>`

---

<a id="e-buy-318"></a>

### E-BUY-318 · Submission and cancellation of a supplier quotation

`state` · trigger `on_submit, on_cancel` · applies to Supplier Quotation, Request for Quotation · confidence high

On submit the quotation derives its status, writes it, and recomputes the supplier's quote status on the linked requests for quotation counting this document. On cancel it derives and writes the status and recomputes the same request status without counting this document.

**Edge cases**

- A quotation with no `request_for_quotation` on any line updates no request.
- The deletion hook of the quotation does nothing of its own.

**Evidence** [supplier_quotation.py L141–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L141-L143) `SupplierQuotation.on_submit`; [supplier_quotation.py L145–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L145-L147) `SupplierQuotation.on_cancel`; [supplier_quotation.py L149–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L149-L150) `SupplierQuotation.on_trash`; [supplier_quotation.py L201–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L201-L202) `SupplierQuotation.get_request_for_quotations`

---

<a id="e-buy-319"></a>

### E-BUY-319 · How the supplier quotation status is derived

`state` · trigger `called-by:set_status, called-by:make_purchase_order` · applies to Supplier Quotation · confidence high

The status is the first match in this order: Cancelled when the document is cancelled; Ordered when fully ordered; Partially Ordered when partly ordered; Stopped when the stored status is already Stopped; Expired when submitted with a `valid_till` before today; Submitted when submitted; otherwise Draft. The derived value is written only when it differs from the stored one. Status derivation by `set_status` is skipped for a document that is not yet saved; such a document is only set to Draft when it is an amendment (`amended_from`). When the derived status changes, a timeline comment with the new status is also added, except when the new status is Cancelled, Partially Ordered or Ordered.

**Conditions**

- Ordered and Partially Ordered use the ordered-quantity comparison of this quotation.

**Edge cases**

- A quotation valid until today is not expired.
- Ordering takes precedence over expiry, so a partly ordered quotation past its validity remains Partially Ordered.
- A Stopped quotation stays Stopped after its validity date, because the stored Stopped status is matched before expiry.

**Evidence** [status_updater.py L48–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L48-L59) `<module>`; [status_updater.py L260–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L260-L278) `StatusUpdater.get_status`; [status_updater.py L226–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L226-L234) `StatusUpdater.set_status`; [supplier_quotation.py L274–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L274-L274) `make_purchase_order`; [status_updater.py L215–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L215-L234) `StatusUpdater.set_status`

---

<a id="e-buy-320"></a>

### E-BUY-320 · Fully or partly ordered quotation

`state` · trigger `called-by:set_status` · applies to Supplier Quotation, Purchase Order · confidence high

Ordering progress is read from the submitted quotation lines that have `ordered_qty` greater than zero. When there are none, the answer is Submitted. Otherwise the answer is Partially Ordered if any current line has no ordered quantity or has `stock_qty` greater than its `ordered_qty`, and Ordered if every line is covered. `ordered_qty` is maintained in stock units by submitted purchase order lines that reference the quotation line.

**Edge cases**

- Ordering more than quoted still gives Ordered.
- A zero-quantity unit price line needs a positive ordered quantity before the quotation can be Ordered.
- Draft quotations have no submitted lines and read as Submitted by this helper.

**Formula**

Ordered when for every line ordered_qty &gt; 0 and stock_qty &lt;= ordered_qty

**Evidence** [supplier_quotation.py L183–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L183-L193) `SupplierQuotation.get_ordered_status`; [supplier_quotation.py L195–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L195-L196) `SupplierQuotation.is_fully_ordered`; [supplier_quotation.py L198–199](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L198-L199) `SupplierQuotation.is_partially_ordered`; [supplier_quotation.py L415–423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L415-L423) `get_ordered_items`; [purchase_order.py L196–206](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L196-L206) `PurchaseOrder.__init__`

**Tests cited** `TestPurchaseOrder.test_purchase_order_updates_order_status`, `TestPurchaseOrder.test_update_items_recomputes_order_status`

---

<a id="e-buy-321"></a>

### E-BUY-321 · Supplier quote status on the request for quotation

`state` · trigger `called-by:on_submit, called-by:on_cancel, called-by:update child items` · applies to Request for Quotation, Supplier Quotation · confidence high

For every request for quotation referenced by the quotation lines, plus any that were referenced before an item update, the supplier's row in that request is located. Each request item is then checked: it counts as quoted when at least one submitted quotation line of this supplier in another quotation points to it, or, when this quotation is to be included, one of its own lines does. The row's `quote_status` is Pending if any request item is unquoted and Received otherwise. The value is written directly to the request supplier row.

**Conditions**

- The inclusion flag is set on submit and unset on cancel; after an item update it is whether the quotation is submitted.

**Steps**

1. Load each request.
2. Find the supplier row; refuse if absent.
3. For each request item count matching lines elsewhere and in this document.
4. Write Received or Pending, ending Pending if any item has no quotation.

**Refused when**

- The quotation supplier is not listed in a referenced request for quotation: the action is refused, naming the supplier and linking the request.

**Edge cases**

- A request without items is not written.
- Quoted quantities are ignored; only the existence of a line matters.

**Porting notes**

- The stored status is the translation of the word in the language of the acting user, and the write is repeated inside the loop over request items.

**Evidence** [supplier_quotation.py L204–251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L204-L251) `SupplierQuotation.update_rfq_supplier_status`; [accounts_controller.py L5459–5459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5459-L5459) `update_child_qty_rate`

**Tests cited** `TestPurchaseOrder.test_removing_quoted_rows_resets_rfq_quote_status`, `TestPurchaseOrder.test_removing_only_rfq_row_resets_rfq_quote_status`

---

<a id="e-buy-322"></a>

### E-BUY-322 · Portal listing of supplier quotations

`integration` · trigger `called-by:website list page` · applies to Supplier Quotation · confidence high

The website list for supplier quotations starts from the shared contact-based portal list settings and turns on the sidebar and search, hides breadcrumbs, sets the page title and uses the standard list template. The shared settings give the site number format (by default `#,###.##`), the default currency, the symbols of enabled currencies, the transaction row template and the contact-restricted transaction list reader. The page is served on the `/supplier-quotations` route, listed in the portal menu for the Supplier role.

**Evidence** [supplier_quotation.py L254–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L254-L268) `get_list_context`; [website_list_for_contact.py L35–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L35-L49) `get_list_context`; [hooks.py L179–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L179-L187) `<module>`; [hooks.py L282–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L282-L287) `<module>`

---

<a id="e-buy-323"></a>

### E-BUY-323 · Creating a purchase order from a quotation: eligibility

`validation` · trigger `api:erpnext.buying.doctype.supplier_quotation.supplier_quotation.make_purchase_order` · applies to Supplier Quotation, Purchase Order · confidence high

A purchase order can be drafted only from a submitted quotation whose status, derived afresh at the time of the call, is not Expired. The derivation gives Cancelled, Ordered, Partially Ordered and Stopped priority over expiry, so a quotation past `valid_till` that is partly ordered or Stopped is not refused. The method is reached from the quotation form, from the Get Items From action of a purchase order (which offers only submitted quotations of the chosen supplier that are not Stopped, Ordered or Expired) and from bulk conversion ([E-BUY-439](/kb/rules/e-buy-4/#e-buy-439)). The user needs create permission on the target order and read permission on the quotation.

**Refused when**

- The derived status is Expired: refused saying the quotation has expired.
- The quotation is not submitted: the mapping is refused because the required document status condition fails.
- The user lacks create permission on the Purchase Order or read permission on the quotation: the framework permission check refuses.

**Edge cases**

- The server does not refuse a Stopped quotation here; that exclusion is applied by the client buttons only.
- A partly ordered quotation past its validity can still be used to order the remaining quantity.

**Evidence** [supplier_quotation.py L272–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L272-L275) `make_purchase_order`; [supplier_quotation.py L304–310](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L304-L310) `make_purchase_order`; [purchase_order.js L552–567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.js#L552-L567) `<module>`; [supplier_quotation.js L38–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.js#L38-L47) `<module>`; [status_updater.py L48–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L48-L59) `<module>`; [status_updater.py L260–278](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L260-L278) `StatusUpdater.get_status`; [bulk_transaction.py L199–201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/bulk_transaction.py#L199-L201) `task`; [mapper.py L92–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L92-L101) `get_mapped_doc`

---

<a id="e-buy-324"></a>

### E-BUY-324 · Purchase order lines mapped from quotation lines

`automation` · trigger `api:erpnext.buying.doctype.supplier_quotation.supplier_quotation.make_purchase_order` · applies to Supplier Quotation, Purchase Order · confidence high

A quotation line is copied when it is not already present in the target order (matched on `supplier_quotation_item`), still has quantity left to order or was quoted with zero quantity, and, when the caller passes a non-empty `filtered_children` list, is named in that list. The new line links back to the quotation and quotation line and keeps the material request and sales order references. Its `qty` is the remaining quantity, never below zero, and `stock_qty` is that quantity times the line `conversion_factor`. The header `transaction_date` is not copied, and existing tax rows of the target are replaced by those of the quotation.

**Conditions**

- `args` may arrive as text and is decoded; missing `args` means no row selection.

**Edge cases**

- Remaining quantity is computed by `get_qty_to_order` from submitted purchase order lines (see [E-BUY-021](/kb/rules/e-buy-1/#e-buy-021)).
- Rows already mapped into the unsaved order are skipped even if only part of their quantity was taken.
- A line quoted with zero quantity stays eligible however often it was ordered before, and the new line gets quantity 0 when the remaining quantity is zero or negative.
- `stock_qty` is not rounded in this step.

**Formula**

qty = max(remaining quantity, 0); stock_qty = qty * conversion_factor

**Evidence** [supplier_quotation.py L277–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L277-L284) `make_purchase_order`; [supplier_quotation.py L291–293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L291-L293) `make_purchase_order.update_item`; [supplier_quotation.py L295–298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L295-L298) `make_purchase_order.select_item`; [supplier_quotation.py L300–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L300-L331) `make_purchase_order`

**Tests cited** `TestPurchaseOrder.test_purchase_order_maps_remaining_quotation_qty`, `TestPurchaseOrder.test_purchase_order_skips_fully_ordered_quotation_rows`, `TestPurchaseOrder.test_map_purchase_order_from_zero_qty_supplier_quotation`, `TestPurchaseOrder.test_map_purchase_order_qty_in_quoted_uom`, `TestPurchaseOrder.test_purchase_order_mapping_replaces_existing_taxes`

---

<a id="e-buy-325"></a>

### E-BUY-325 · Defaults applied after mapping to a purchase order

`defaulting` · trigger `called-by:make_purchase_order` · applies to Purchase Order · confidence high

After mapping, the draft order fills its missing values with the standard defaults, then gives each line that has a `material_request_item` but no `schedule_date` the schedule date of that material request line, and finally recalculates taxes and totals. The order is returned unsaved.

**Evidence** [supplier_quotation.py L286–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L286-L289) `make_purchase_order.set_missing_values`; [purchase_order.py L467–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/purchase_order/purchase_order.py#L467-L472) `PurchaseOrder.get_schedule_dates`

---

<a id="e-buy-326"></a>

### E-BUY-326 · Deprecated purchase invoice from a supplier quotation

`integration` · trigger `api:erpnext.buying.doctype.supplier_quotation.supplier_quotation.make_purchase_invoice` · applies to Supplier Quotation, Purchase Invoice · confidence high

This externally callable method, marked deprecated in favour of invoicing from the purchase order, drafts a purchase invoice from a submitted quotation, copying all item lines and replacing the target tax rows. It applies no expiry, status or remaining-quantity check.

**Refused when**

- The quotation is not submitted: the mapping is refused because the required document status condition fails.

**Evidence** [supplier_quotation.py L335–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L335-L358) `make_purchase_invoice`

---

<a id="e-buy-327"></a>

### E-BUY-327 · Selling quotation made from a supplier quotation

`integration` · trigger `api:erpnext.buying.doctype.supplier_quotation.supplier_quotation.make_quotation` · applies to Supplier Quotation, Quotation · confidence high

The method drafts a selling `Quotation` from a supplier quotation and records its name in `supplier_quotation`. Only lines whose item is flagged `is_sales_item` are copied, and none are copied when the target quotation already has item rows. A terms template that is not marked applicable to the selling side is removed together with the terms text. No document status condition is imposed by the mapping. The user needs create permission on the Quotation and read permission on the supplier quotation. The form offers this action only on a submitted quotation whose status is not Stopped, Ordered or Expired.

**Refused when**

- The user lacks create permission on the Quotation or read permission on the supplier quotation: the framework permission check refuses.

**Edge cases**

- A draft or cancelled supplier quotation is not rejected by this method.

**Evidence** [supplier_quotation.py L362–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L362-L383) `make_quotation`; [terms_and_conditions.py L235–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L235-L241) `clear_inapplicable_terms`; [mapper.py L92–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L92-L101) `get_mapped_doc`; [supplier_quotation.js L37–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.js#L37-L54) `<module>`

**Tests cited** `TestPurchaseOrder.test_quotation_drops_terms_not_applicable_to_selling`, `TestPurchaseOrder.test_quotation_keeps_terms_applicable_to_selling`

---

<a id="e-buy-328"></a>

### E-BUY-328 · Daily expiry of supplier quotations

`automation` · trigger `scheduler:daily_maintenance` · applies to Supplier Quotation · confidence high

A daily maintenance job sets `status` to Expired on submitted quotations whose `valid_till` is before today, whose status is neither Expired nor Stopped, and against which no submitted purchase order line exists on a submitted purchase order. The update is a single bulk database update.

**Edge cases**

- A quotation with any submitted order, even a partial one, is never expired by the job.
- A quotation without `valid_till` is not touched.

**Porting notes**

- Document hooks, comments and the modification timestamp handling of normal saves are not involved.

**Evidence** [supplier_quotation.py L386–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_quotation/supplier_quotation.py#L386-L412) `set_expired_status`; [hooks.py L569–588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L588) `<module>`

**Tests cited** `TestPurchaseOrder.test_set_expired_status_skips_ordered_quotations`, `TestPurchaseOrder.test_set_expired_status_skips_drafts`

---

<a id="e-buy-329"></a>

### E-BUY-329 · Scorecard validation sequence

`validation` · trigger `validate` · applies to Supplier Scorecard · confidence high

Saving a supplier scorecard checks its standing bands, then its criteria weights, then recomputes the total score from submitted periods and finally applies the matching standing.

**Evidence** [supplier_scorecard.py L56–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.py#L56-L60) `SupplierScorecard.validate`

---

<a id="e-buy-330"></a>

### E-BUY-330 · Standing bands must not overlap and must reach 100

`validation` · trigger `validate` · applies to Supplier Scorecard · confidence high

Any two different standing rows whose ranges intersect, meaning the first row's `max_grade` is greater than the second's `min_grade` and its `min_grade` is smaller than the second's `max_grade`, are refused; touching ends are allowed. Coverage is then tested by chaining: starting from score 0, each row encountered whose `min_grade` equals the current score advances it to that row's `max_grade`, over repeated passes through the rows. The final score must be at least 100.

**Refused when**

- Two bands overlap: refused, naming the two standings.
- The chain of bands starting at 0 does not reach 100: refused, naming the score at which no band starts.

**Edge cases**

- A gap anywhere below 100 stops the chain and is refused.
- The number of passes equals the number of rows, which lets bands listed out of order still chain.
- A row whose `max_grade` is below its `min_grade` is not refused for that reason alone.
- A scorecard with no standing rows fails the coverage test.

**Evidence** [supplier_scorecard.py L98–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.py#L98-L117) `SupplierScorecard.validate_standings`

---

<a id="e-buy-331"></a>

### E-BUY-331 · Scorecard criteria weights add up to 100

`validation` · trigger `validate` · applies to Supplier Scorecard · confidence high

The `weight` values of the scorecard's criteria rows are added and the sum, rounded to 2 decimals, must equal 100.

**Refused when**

- The rounded sum is not 100: the save is refused saying the weights must total 100 percent.

**Evidence** [supplier_scorecard.py L119–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.py#L119-L125) `SupplierScorecard.validate_criteria_weights`

**Tests cited** `TestSupplierScorecard.test_criteria_weight`, `TestSupplierScorecard.test_criteria_weights_allow_float_rounding`

---

<a id="e-buy-332"></a>

### E-BUY-332 · Overall supplier score from weighted periods

`calculation` · trigger `validate` · applies to Supplier Scorecard, Supplier Scorecard Period · confidence high

All submitted periods of the scorecard are taken newest first by `end_date` and numbered from 0. For each, the scorecard's `weighting_function` has `{period_number}` replaced by that number; it is evaluated once with `{total_score}` replaced by 100 to give the maximum and once with it replaced by the period's unrounded `total_score` to give the achieved value. The supplier score (`supplier_score`) is 100 times the sum of achieved values divided by the sum of maxima, rounded to one decimal. When the sum of maxima is not positive, which includes having no periods, the score is 100. The default weighting expression is `{total_score} * max( 0, min ( 1 , (12 - {period_number}) / 12) )`, so the newest period has weight 1 and periods numbered 12 or higher have weight 0.

**Refused when**

- An evaluation fails for some period: the save is refused by the weighted score check ([E-BUY-354](/kb/rules/e-buy-3/#e-buy-354)).

**Edge cases**

- A new scorecard starts with score 100.
- Each evaluation also substitutes the period's own variables, through the period formula rule.
- Submitting or cancelling a period does not itself recompute the scorecard; the score changes when the scorecard is next validated.
- Rounding uses the language default rounding of binary floating point, not the site rounding method.

**Porting notes**

- The default `weighting_function` defined on the document gives linearly falling weight to older periods; every period is loaded as a full document.

**Formula**

score = round(100 * sum of weighted period scores / sum of weighted maxima, 1); 100 when the denominator is not positive

**Evidence** [supplier_scorecard.py L127–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.py#L127-L163) `SupplierScorecard.calculate_total_score`; [supplier_scorecard.json L34–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.json#L34-L174) `<module>`

**Tests cited** `TestSupplierScorecard.test_perfect_score_maps_to_top_standing`

---

<a id="e-buy-333"></a>

### E-BUY-333 · Standing matching the score is applied to scorecard and supplier

`state` · trigger `validate` · applies to Supplier Scorecard, Supplier · confidence high

The highest non-empty `max_grade` among the standing rows is determined. Every row whose range contains the score is applied in table order: the scorecard takes its name as `status`, its colour, notification switches and employee, and the four switches `prevent_pos`, `prevent_rfqs`, `warn_rfqs` and `warn_pos`, each of which is also written immediately to the Supplier record. When several rows match, the last one wins.

**Edge cases**

- When no row matches, the previous status and switches are left as they are.
- A score above every band, possible with a custom weighting expression, matches no row and leaves the previous standing in place.

**Porting notes**

- The Supplier record is written during validation, before the scorecard itself is stored; both must be in one transaction.

**Evidence** [supplier_scorecard.py L165–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.py#L165-L178) `SupplierScorecard.update_standing`; [supplier_scorecard.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.py#L20-L20) `<module>`

**Tests cited** `TestSupplierScorecard.test_make_all_scorecards_refreshes_standing`, `TestSupplierScorecard.test_renamed_supplier_keeps_scorecard_block`

---

<a id="e-buy-334"></a>

### E-BUY-334 · When a score lies within a standing band

`calculation` · trigger `called-by:update_standing` · applies to Supplier Scorecard · confidence high

A score is within a band when it is at least `min_grade` (an empty or zero minimum imposes nothing) and below `max_grade` (an empty or zero maximum imposes nothing). The band whose maximum is the highest maximum of all bands also includes its upper end.

**Formula**

min &lt;= score &lt; max; for the top band min &lt;= score &lt;= max

**Evidence** [supplier_scorecard.py L180–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.py#L180-L185) `SupplierScorecard.score_within_standing`

---

<a id="e-buy-335"></a>

### E-BUY-335 · After saving a scorecard: missing periods and standing change

`automation` · trigger `on_update` · applies to Supplier Scorecard, Supplier Scorecard Period · confidence high

After a scorecard is saved, missing evaluation periods are created. If any were created, the scorecard is saved once more so that score and standing include them, with an `in_rescore` flag that stops this handler running again during that nested save. If the resulting `status` differs from the status before the save, the standing notification is sent.

**Conditions**

- The handler does nothing while `in_rescore` is set.

**Edge cases**

- On the first save there is no earlier status, so any assigned standing counts as a change.

**Evidence** [supplier_scorecard.py L62–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.py#L62-L73) `SupplierScorecard.on_update`

**Tests cited** `TestSupplierScorecard.test_standing_change_notifies_supplier_and_employee`

---

<a id="e-buy-336"></a>

### E-BUY-336 · Standing change notification and recipients

`integration` · trigger `called-by:on_update` · applies to Supplier Scorecard · confidence high

An email naming the supplier and the new standing, linked to the scorecard, is sent to the assigned employee when `notify_employee` is set and to the supplier's `email_id` when `notify_supplier` is set; empty addresses are dropped. The employee address is the first available of the user account, company email and personal email. Nothing is sent when there is no recipient or no outgoing email account for scorecards.

**Settings**

- The switches `notify_supplier`, `notify_employee` and `employee` are copied from the matching standing row.

**Evidence** [supplier_scorecard.py L75–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.py#L75-L87) `SupplierScorecard.notify_standing`; [supplier_scorecard.py L89–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.py#L89-L93) `SupplierScorecard.get_standing_recipients`; [employee.py L554–566](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee/employee.py#L554-L566) `get_employee_emails`; [supplier_scorecard.py L171–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.py#L171-L173) `SupplierScorecard.update_standing`

---

<a id="e-buy-337"></a>

### E-BUY-337 · Deleting a scorecard lifts its supplier restrictions

`state` · trigger `on_trash` · applies to Supplier Scorecard, Supplier · confidence high

When a scorecard is deleted, the supplier's `prevent_pos`, `prevent_rfqs`, `warn_rfqs` and `warn_pos` switches are all reset to 0.

**Porting notes**

- The reset runs before the framework checks whether other documents link to the scorecard; a refused deletion must roll the reset back with it.

**Evidence** [supplier_scorecard.py L95–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.py#L95-L96) `SupplierScorecard.on_trash`; [supplier_scorecard.py L20–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.py#L20-L20) `<module>`; [delete_doc.py L185–194](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/delete_doc.py#L185-L194) `delete_doc`

**Tests cited** `TestSupplierScorecard.test_deleting_scorecard_clears_supplier_flags`

---

<a id="e-buy-338"></a>

### E-BUY-338 · Scorecard heatmap of period scores by day

`report` · trigger `called-by:dashboard connections` · applies to Supplier Scorecard · confidence high

The scorecard dashboard has a heatmap whose data gives every calendar day from the start to the end of each submitted period, both included, the `total_score` of that period, keyed by the Unix time of the day.

**Edge cases**

- No ordering is applied, so where periods shared a day the one processed last would win.

**Evidence** [supplier_scorecard.py L188–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.py#L188-L211) `get_timeline_data`; [supplier_scorecard.py L214–216](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.py#L214-L216) `daterange`; [supplier_scorecard_dashboard.py L4–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard_dashboard.py#L4-L10) `get_data`; [notifications.py L307–309](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/notifications.py#L307-L309) `<module>`

---

<a id="e-buy-339"></a>

### E-BUY-339 · Daily refresh of all scorecards

`automation` · trigger `scheduler:daily_maintenance` · applies to Supplier Scorecard · confidence high

A daily maintenance job processes every supplier scorecard. Each one is refreshed after setting a database savepoint; if it raises, the changes of that scorecard are rolled back to the savepoint, an error is logged against it, and the job continues with the next.

**Evidence** [supplier_scorecard.py L219–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.py#L219-L239) `refresh_scorecards`; [hooks.py L569–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L576) `<module>`

**Tests cited** `TestSupplierScorecard.test_refresh_continues_after_a_failing_scorecard`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-buy-340"></a>

### E-BUY-340 · Refreshing one scorecard

`automation` · trigger `called-by:refresh_scorecards` · applies to Supplier Scorecard · confidence high

The scorecard is loaded, missing periods are created, and only when at least one was created is the scorecard saved, which recomputes score and standing. The number of new periods is returned. The function is not exposed to external callers. That save runs the after-save handler, which looks for missing periods again (finding none) and sends the standing notification when the status changed, so the daily job can notify.

**Edge cases**

- A scorecard without new periods is not recalculated by the daily job.

**Evidence** [supplier_scorecard.py L242–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.py#L242-L247) `make_all_scorecards`; [supplier_scorecard.py L62–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.py#L62-L73) `SupplierScorecard.on_update`

**Tests cited** `TestSupplierScorecard.test_make_all_scorecards_is_not_whitelisted`, `TestSupplierScorecard.test_make_all_scorecards_refreshes_standing`

---

<a id="e-buy-341"></a>

### E-BUY-341 · Creation of completed evaluation periods

`automation` · trigger `called-by:on_update, called-by:make_all_scorecards` · applies to Supplier Scorecard, Supplier Scorecard Period · confidence high

The acting user needs write permission on the supplier. Starting at the supplier's creation date, consecutive periods are generated as long as the period end date is strictly before today. A candidate overlapping a submitted period of the scorecard is skipped, and generation resumes the day after the latest end date of the overlapping periods. Every other candidate is built from the scorecard, dated, inserted ignoring permissions and submitted. When any were created a message gives their number, the supplier and the first and last dates.

**Refused when**

- The user lacks write permission on the supplier: the framework permission check refuses the operation.
- Inserting or submitting a period fails its validation (for example criteria weights or an unsolvable formula): the whole operation is refused; the daily job rolls back that scorecard and logs the error.

**Edge cases**

- The period that contains today, or ends today, is not created yet.
- Generation starts from the supplier creation date on every run and only submitted periods count as present, so a cancelled or deleted period is generated again.
- A candidate that overlaps a submitted period starting later than the candidate is skipped as a whole, so the days before that period are never covered.

**Evidence** [supplier_scorecard.py L250–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.py#L250-L289) `create_scorecard_periods`; [supplier_scorecard_period.py L139–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_period/supplier_scorecard_period.py#L139-L152) `get_overlapping_period_end`

**Tests cited** `TestSupplierScorecard.test_weekly_periods_continue_after_an_existing_period`, `TestSupplierScorecard.test_period_ending_today_is_not_created`

---

<a id="e-buy-342"></a>

### E-BUY-342 · End date of an evaluation period

`calculation` · trigger `called-by:create_scorecard_periods` · applies to Supplier Scorecard · confidence high

For Per Week the end date is six days after the start. For Per Month it is the last day of the start date's month, so a first period starting mid-month is shorter. For Per Year it is one day before the same date a year later. The scorecard's `period` field is mandatory and defaults to Per Month.

**Edge cases**

- No other period value is handled; the code would fail for one.

**Evidence** [supplier_scorecard.py L292–299](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.py#L292-L299) `get_scorecard_date`; [supplier_scorecard.json L34–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.json#L34-L174) `<module>`

**Tests cited** `TestSupplierScorecard.test_scorecard_period_end_dates`

---

<a id="e-buy-343"></a>

### E-BUY-343 · Seeding standard scorecard variables and standings

`data-model` · trigger `called-by:setup wizard fixtures` · applies to Supplier Scorecard Variable, Supplier Scorecard Standing · confidence high

Company setup inserts a fixed catalogue of scorecard variables and four standings. A record whose name already exists is skipped. The variables, as formula parameter name and function, are: `total_accepted_items`, `total_accepted_amount`, `total_rejected_items`, `total_rejected_amount`, `total_received_items`, `total_received_amount`, `rfq_response_days`, `sq_total_items`, `sq_total_number`, `rfq_total_number`, `rfq_total_items` (each computed by the function of the same name prefixed `get_`); `tot_item_days` (`get_item_workdays`), `on_time_shipment_num` (`get_on_time_shipments`), `cost_of_delayed_shipments` and `cost_of_on_time_shipments` (prefixed `get_`), `total_working_days` (`get_total_workdays`), `tot_cost_shipments` (`get_total_cost_of_shipments`), `tot_days_late` (`get_total_days_late`), `total_shipments` (`get_total_shipments`), `total_ordered` (`get_ordered_qty`) and `total_invoiced` (`get_invoiced_qty`). The standings are: Very Poor, 0 to 30, red, blocks requests for quotation and purchase orders; Poor, 30 to 50, yellow, warns on both; Average, 50 to 80, green, no restriction; Excellent, 80 to 100, blue, no restriction. None of them notifies the supplier or an employee.

**Steps**

1. Insert each default variable with its parameter name, label and function path.
2. Insert each default standing.

**Edge cases**

- No default variable exists for the late shipment count or the received line count.

**Evidence** [supplier_scorecard.py L465–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.py#L465-L480) `make_default_records`; [supplier_scorecard.py L412–462](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.py#L412-L462) `get_default_scorecard_standing`; [supplier_scorecard.py L302–409](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.py#L302-L409) `get_default_scorecard_variables`; [install_fixtures.py L351–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/setup_wizard/operations/install_fixtures.py#L351-L353) `<module>`

---

<a id="e-buy-344"></a>

### E-BUY-344 · Criterion formulas may only use defined variables

`validation` · trigger `validate, called-by:get_variables` · applies to Supplier Scorecard Criteria · confidence high

Every name written in braces in a criterion formula must be the `param_name` of an existing Supplier Scorecard Variable. The matching variable records (label, description, parameter name and function path) are collected in the order of appearance.

**Refused when**

- A braced name has no variable record: refused with an invalid-variable error that names it.

**Edge cases**

- A name used twice is collected twice here.
- The name is looked up exactly as written between the braces, so a name split over two lines is not found even though evaluation removes line breaks.

**Evidence** [supplier_scorecard_criteria.py L31–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_criteria/supplier_scorecard_criteria.py#L31-L33) `SupplierScorecardCriteria.validate`; [supplier_scorecard_criteria.py L35–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_criteria/supplier_scorecard_criteria.py#L35-L37) `SupplierScorecardCriteria.validate_variables`; [supplier_scorecard_criteria.py L65–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_criteria/supplier_scorecard_criteria.py#L65-L90) `_get_variables`; [supplier_scorecard_criteria.py L60–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_criteria/supplier_scorecard_criteria.py#L60-L62) `get_variables`

**Tests cited** `TestSupplierScorecardCriteria.test_variables_exist`

---

<a id="e-buy-345"></a>

### E-BUY-345 · Criterion formula must evaluate with zero and one

`validation` · trigger `validate` · applies to Supplier Scorecard Criteria · confidence high

After removing line breaks, the formula is evaluated twice, with every braced name replaced first by 0.0 and then by 1.00, with only `max` and `min` available as functions. Both evaluations must succeed, so a division by a variable needs a guard.

**Refused when**

- Either trial evaluation raises: the save is refused, saying which substitute value failed and suggesting a guarded division.

**Evidence** [supplier_scorecard_criteria.py L39–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_criteria/supplier_scorecard_criteria.py#L39-L49) `SupplierScorecardCriteria.validate_formula`

**Tests cited** `TestSupplierScorecardCriteria.test_formula_validate`, `TestSupplierScorecardCriteria.test_formula_must_evaluate_with_real_variable_values`

---

<a id="e-buy-346"></a>

### E-BUY-346 · Listing scorecard criteria for loading into a scorecard

`integration` · trigger `api:erpnext.buying.doctype.supplier_scorecard_criteria.supplier_scorecard_criteria.get_criteria_list, client` · applies to Supplier Scorecard, Supplier Scorecard Criteria · confidence high

The method returns the names of the Supplier Scorecard Criteria the user may list. The load action on the scorecard form clears the criteria table and adds one row per returned name; choosing a criterion name in a row then copies its `weight`.

**Edge cases**

- Loaded weights are not adjusted, so they must still total 100 to save.
- The list has no row limit of its own.

**Evidence** [supplier_scorecard_criteria.py L52–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_criteria/supplier_scorecard_criteria.py#L52-L57) `get_criteria_list`; [supplier_scorecard.js L17–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.js#L17-L31) `<module>`; [supplier_scorecard.js L50–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.js#L50-L70) `<module>`; [supplier_scorecard.py L119–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.py#L119-L125) `SupplierScorecard.validate_criteria_weights`; [db_query.py L191–192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/db_query.py#L191-L192) `DatabaseQuery.execute`

---

<a id="e-buy-347"></a>

### E-BUY-347 · Scorecard period validation sequence

`validation` · trigger `validate` · applies to Supplier Scorecard Period · confidence high

Validating a period first copies the `supplier` from its scorecard, then checks that `end_date` is not before `start_date`, that it does not overlap a submitted period of the same scorecard, and that the criteria weights have the required total. It then computes every variable value, every criterion score and the period total score.

**Refused when**

- `end_date` is earlier than `start_date`: refused saying the end date must be after the start date.

**Edge cases**

- The date order check is skipped when either date is missing.
- Validation also runs when the period is submitted, so variable values and scores are recomputed at that moment from the then current data.

**Evidence** [supplier_scorecard_period.py L44–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_period/supplier_scorecard_period.py#L44-L51) `SupplierScorecardPeriod.validate`; [document.py L2274–2297](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L2274-L2297) `Document.validate_from_to_dates`

**Tests cited** `TestSupplierScorecardPeriod.test_manual_period_is_validated_against_its_scorecard`

---

<a id="e-buy-348"></a>

### E-BUY-348 · No overlapping submitted periods per scorecard

`validation` · trigger `validate` · applies to Supplier Scorecard Period · confidence high

A period may not overlap, even by one day, any submitted period of the same scorecard. Overlap means the other period starts on or before this end date and ends on or after this start date.

**Refused when**

- A submitted period overlaps: refused, naming the scorecard and the date range.

**Edge cases**

- Draft and cancelled periods are ignored.

**Porting notes**

- The check reads without locking, so concurrent submissions are not serialised by this code.

**Evidence** [supplier_scorecard_period.py L53–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_period/supplier_scorecard_period.py#L53-L59) `SupplierScorecardPeriod.validate_overlapping_period`; [supplier_scorecard_period.py L135–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_period/supplier_scorecard_period.py#L135-L136) `has_overlapping_period`; [supplier_scorecard_period.py L139–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_period/supplier_scorecard_period.py#L139-L152) `get_overlapping_period_end`

---

<a id="e-buy-349"></a>

### E-BUY-349 · Latest end date of overlapping periods

`calculation` · trigger `called-by:create_scorecard_periods, called-by:has_overlapping_period` · applies to Supplier Scorecard Period · confidence high

For a scorecard and a date range, the submitted periods intersecting the range are searched and the greatest `end_date` among them is returned, or nothing when none intersect.

**Evidence** [supplier_scorecard_period.py L139–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_period/supplier_scorecard_period.py#L139-L152) `get_overlapping_period_end`

---

<a id="e-buy-350"></a>

### E-BUY-350 · Period criteria weights add up to 100

`validation` · trigger `validate` · applies to Supplier Scorecard Period · confidence high

The weights of the period's criteria rows must total 100 after rounding the sum to 2 decimals.

**Refused when**

- The rounded sum is not 100: refused saying the weights must total 100 percent.

**Evidence** [supplier_scorecard_period.py L61–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_period/supplier_scorecard_period.py#L61-L67) `SupplierScorecardPeriod.validate_criteria_weights`

---

<a id="e-buy-351"></a>

### E-BUY-351 · Computing period variable values

`calculation` · trigger `validate` · applies to Supplier Scorecard Period · confidence high

Each variable row of the period gets its `value` from the function named by its `path`. A path containing a dot is resolved as a dotted import path; otherwise it names a function in the scorecard variable module. The function receives the period document.

**Porting notes**

- The dotted form lets sites plug in their own code. A port needs an explicit registry instead of import by name.

**Evidence** [supplier_scorecard_period.py L69–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_period/supplier_scorecard_period.py#L69-L76) `SupplierScorecardPeriod.calculate_variables`; [supplier_scorecard_period.py L155–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_period/supplier_scorecard_period.py#L155-L160) `import_string_path`

---

<a id="e-buy-352"></a>

### E-BUY-352 · Criterion scores are clamped to their maximum

`calculation` · trigger `validate` · applies to Supplier Scorecard Period · confidence high

Each criterion row's formula is filled with the variable values and evaluated with only `max` and `min` available. The score is the result limited below by 0 and above by the row's `max_score`.

**Refused when**

- Evaluating or clamping a formula fails: the save is refused, naming the criterion.

**Formula**

score = min(max_score, max(0, evaluated formula))

**Evidence** [supplier_scorecard_period.py L78–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_period/supplier_scorecard_period.py#L78-L97) `SupplierScorecardPeriod.calculate_criteria`

---

<a id="e-buy-353"></a>

### E-BUY-353 · Period total score

`calculation` · trigger `validate` · applies to Supplier Scorecard Period · confidence high

The period `total_score` is the sum over criteria rows of score times weight divided by `max_score`. Rows with an empty or zero maximum are left out. The sum is not rounded in this step.

**Formula**

total_score = sum(score * weight / max_score) over rows with max_score

**Evidence** [supplier_scorecard_period.py L99–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_period/supplier_scorecard_period.py#L99-L104) `SupplierScorecardPeriod.calculate_score`

**Tests cited** `TestSupplierScorecardPeriod.test_period_score_is_normalised_by_max_score`

---

<a id="e-buy-354"></a>

### E-BUY-354 · Evaluating the period weighting expression

`calculation` · trigger `called-by:calculate_total_score` · applies to Supplier Scorecard Period, Supplier Scorecard · confidence high

A weighting expression supplied by the scorecard is filled with the period variables and evaluated with only `max` and `min` available; the result is returned as is.

**Refused when**

- The expression cannot be evaluated: refused saying the weighted score function could not be solved.

**Evidence** [supplier_scorecard_period.py L106–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_period/supplier_scorecard_period.py#L106-L117) `SupplierScorecardPeriod.calculate_weighted_score`

---

<a id="e-buy-355"></a>

### E-BUY-355 · Substituting variable values into a formula

`calculation` · trigger `called-by:calculate_criteria, called-by:calculate_weighted_score` · applies to Supplier Scorecard Period · confidence high

Line breaks are removed from the formula. For each period variable, the braced parameter name is replaced by its value written with two decimals, or by 0.0 when the value is empty or zero. Names with no variable row stay in the text and make the evaluation fail.

**Edge cases**

- Values are rounded to two decimals before the arithmetic, not after.
- Negative values are inserted with their sign.

**Evidence** [supplier_scorecard_period.py L119–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_period/supplier_scorecard_period.py#L119-L132) `SupplierScorecardPeriod.get_eval_statement`

---

<a id="e-buy-356"></a>

### E-BUY-356 · Building a period from its scorecard

`automation` · trigger `called-by:create_scorecard_periods` · applies to Supplier Scorecard Period, Supplier Scorecard · confidence high

A new period is mapped from the scorecard, ignoring permissions, with its criteria rows. Each row takes the current `max_score` and `formula` from the criterion master. The period's variable rows are the variables used by all its criteria formulas, identical records being listed once. The period's `scorecard` link is set to the source scorecard, each criterion row keeps the `weight` of the scorecard row, and the standings table is not copied.

**Edge cases**

- Criterion changes made later do not alter the copied maximum and formula of existing period rows.

**Evidence** [supplier_scorecard_period.py L163–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_period/supplier_scorecard_period.py#L163-L193) `make_supplier_scorecard`; [supplier_scorecard_period.py L164–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_period/supplier_scorecard_period.py#L164-L167) `make_supplier_scorecard.update_criteria_fields`; [supplier_scorecard_period.py L169–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_period/supplier_scorecard_period.py#L169-L176) `make_supplier_scorecard.post_process`; [mapper.py L192–219](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L192-L219) `map_fields`

---

<a id="e-buy-357"></a>

### E-BUY-357 · Fetching one standing definition

`integration` · trigger `api:erpnext.buying.doctype.supplier_scorecard_standing.supplier_scorecard_standing.get_scoring_standing` · applies to Supplier Scorecard Standing, Supplier Scorecard · confidence high

The method returns the whole named Supplier Scorecard Standing after checking read permission on it. The scorecard form calls it when a `standing_name` is chosen in a standing row. The form then writes every returned field onto that row, except `doctype` and the standard and child-table bookkeeping fields, overwriting what the user had entered there. If the row has been deleted in the meantime nothing is written.

**Refused when**

- The user may not read the standing: the framework permission check refuses the call.

**Evidence** [supplier_scorecard_standing.py L34–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_standing/supplier_scorecard_standing.py#L34-L39) `get_scoring_standing`; [supplier_scorecard.js L34–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard/supplier_scorecard.js#L34-L47) `<module>`; [form.js L2161–2173](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/form.js#L2161-L2173) `<module>`

---

<a id="e-buy-359"></a>

### E-BUY-359 · A scorecard variable must point to existing code

`validation` · trigger `validate` · applies to Supplier Scorecard Variable · confidence high

A variable `path` containing a dot must resolve as a dotted import path; otherwise it must be the name of an attribute of the variable module.

**Refused when**

- A dotted path fails with a missing attribute: refused saying the path cannot be found.
- A plain name is not found in the module: refused saying the path cannot be found.

**Edge cases**

- A dotted path whose top module cannot be imported raises the import error itself rather than this message.
- Any attribute of the variable module passes, including one that is not a variable function, which then fails when the period is calculated.

**Evidence** [supplier_scorecard_variable.py L39–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L39-L40) `SupplierScorecardVariable.validate`; [supplier_scorecard_variable.py L42–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L42-L55) `SupplierScorecardVariable.validate_path_exists`; [supplier_scorecard_period.py L155–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_period/supplier_scorecard_period.py#L155-L160) `import_string_path`

**Tests cited** `TestSupplierScorecardVariable.test_variable_exist`, `TestSupplierScorecardVariable.test_path_exists`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-buy-360"></a>

### E-BUY-360 · Variable: total working days

`calculation` · trigger `called-by:calculate_variables` · applies to Supplier Scorecard Period · confidence high

Total working days is the number of calendar days from the period start to the period end, both included. Weekends and holidays are not excluded.

**Formula**

days = end_date - start_date + 1

**Evidence** [supplier_scorecard_variable.py L58–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L58-L60) `get_total_workdays`

**Tests cited** `TestSupplierScorecardVariable.test_total_workdays_include_both_ends`

---

<a id="e-buy-361"></a>

### E-BUY-361 · Variable: total item days

`calculation` · trigger `called-by:calculate_variables` · applies to Supplier Scorecard Period · confidence high

Total item days is the sum, over lines of submitted purchase orders of the supplier that are scheduled within the period and not yet fully received, of the days from the schedule date to the period end times the full ordered `qty`. It is zero when there are none.

**Edge cases**

- Receipt state is the current one, not the state at the period end.
- No company filter applies.
- Lines of closed or on-hold orders are included, and `qty` is in the order line unit, not the stock unit.

**Formula**

sum((end_date - schedule_date) * qty) over lines with received_qty &lt; qty

**Evidence** [supplier_scorecard_variable.py L63–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L63-L78) `get_item_workdays`

---

<a id="e-buy-362"></a>

### E-BUY-362 · Variable: total cost of shipments

`calculation` · trigger `called-by:calculate_variables` · applies to Supplier Scorecard Period · confidence high

Total cost of shipments is the sum of `base_amount` of submitted purchase order lines of the supplier whose schedule date is within the period, both ends included; zero when none.

**Edge cases**

- No company filter applies.
- Lines of closed orders are included.

**Evidence** [supplier_scorecard_variable.py L81–105](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L81-L105) `get_total_cost_of_shipments`

---

<a id="e-buy-363"></a>

### E-BUY-363 · Variable: cost of delayed shipments

`calculation` · trigger `called-by:calculate_variables` · applies to Supplier Scorecard Period · confidence high

Cost of delayed shipments is the total cost of shipments of the period minus the cost of on-time shipments, so anything not received on time, including not received at all, counts as delayed.

**Edge cases**

- The result can be negative when receipt values exceed the ordered values.

**Formula**

delayed cost = total cost - on-time cost

**Evidence** [supplier_scorecard_variable.py L108–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L108-L110) `get_cost_of_delayed_shipments`

---

<a id="e-buy-364"></a>

### E-BUY-364 · Variable: cost of on-time shipments

`calculation` · trigger `called-by:calculate_variables` · applies to Supplier Scorecard Period · confidence high

Cost of on-time shipments is the sum of `base_amount` of submitted purchase receipt lines linked to purchase order lines of the supplier that are scheduled within the period, where the receipt `posting_date` is on or before the schedule date; zero when none.

**Edge cases**

- The amount is the receipt value, so it can differ from the ordered value used for the total cost.
- Submitted return receipts dated on or before the schedule date reduce the sum.
- Stock-updating purchase invoices are not considered.

**Evidence** [supplier_scorecard_variable.py L113–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L113-L143) `get_cost_of_on_time_shipments`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-buy-365"></a>

### E-BUY-365 · Variable: total item days late

`calculation` · trigger `called-by:calculate_variables` · applies to Supplier Scorecard Period · confidence high

Item days late has two parts. For submitted receipt lines dated after the schedule date of a period order line, the days between schedule date and receipt date are multiplied by the received line `qty`. For lines of submitted orders still not fully received, the days from the schedule date to the period end are multiplied by the outstanding quantity. The two sums are added, each being zero when empty.

**Edge cases**

- The outstanding part uses the current received quantity.
- The receipt quantity is the accepted `qty` in the receipt line unit while the outstanding part uses the order line unit; no unit conversion is applied.
- The late receipt part counts receipts of any date after the schedule date, also after the period end.

**Formula**

sum((posting_date - schedule_date) * receipt qty) + sum((end_date - schedule_date) * (qty - received_qty))

**Evidence** [supplier_scorecard_variable.py L146–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L146-L181) `get_total_days_late`

**Tests cited** `TestSupplierScorecardVariable.test_draft_and_cancelled_orders_are_not_late`

---

<a id="e-buy-366"></a>

### E-BUY-366 · Variable: number of on-time shipments

`calculation` · trigger `called-by:calculate_variables` · applies to Supplier Scorecard Period · confidence high

Counted in purchase order lines: for each line of the supplier scheduled within the period that has submitted receipt lines dated on or before its schedule date, the received quantity in stock units (receipt `received_qty` times `conversion_factor`, rejected quantity included) is compared with the ordered stock quantity. The line counts when the percentage, rounded to 6 decimals, is at least 99.999999, or when the line has no ordered quantity and received at least one such receipt line.

**Edge cases**

- Split deliveries of one line are summed and count once.
- A line with no on-time receipt is never counted.
- Submitted return receipts dated on or before the schedule date carry negative quantities and can make a line no longer count.

**Formula**

on time when not ordered, or round(received_on_time / ordered * 100, 6) &gt;= 99.999999

**Evidence** [supplier_scorecard_variable.py L184–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L184-L220) `get_on_time_shipments`; [status_updater.py L11–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L11-L12) `<module>`

**Tests cited** `TestSupplierScorecardVariable.test_split_on_time_receipts_count_as_one_shipment`, `TestSupplierScorecardVariable.test_on_time_receipt_with_rejected_qty_counts_as_on_time`, `TestSupplierScorecardVariable.test_on_time_receipt_is_compared_in_stock_qty`, `TestSupplierScorecardVariable.test_receipts_short_only_by_conversion_rounding_count_as_on_time`, `TestSupplierScorecardVariable.test_short_receipt_rounding_to_ordered_stock_qty_is_late`, `TestSupplierScorecardVariable.test_on_time_receipt_against_unit_price_line_counts_as_on_time`

---

<a id="e-buy-367"></a>

### E-BUY-367 · Variable: number of late shipments

`calculation` · trigger `called-by:calculate_variables` · applies to Supplier Scorecard Period · confidence high

Late shipments are the total shipments of the period minus the on-time shipments. It is not one of the default variables but can be used by defining a variable for it.

**Formula**

late = total_shipments - on_time_shipments

**Evidence** [supplier_scorecard_variable.py L223–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L223-L225) `get_late_shipments`

**Tests cited** `TestSupplierScorecardVariable.test_on_time_and_late_shipments`

---

<a id="e-buy-368"></a>

### E-BUY-368 · Variable: total shipments

`calculation` · trigger `called-by:calculate_variables` · applies to Supplier Scorecard Period · confidence high

Total shipments is the count of submitted purchase order lines of the supplier with a schedule date within the period; only lines with a non-empty `base_amount` are counted, and the result is zero when none.

**Evidence** [supplier_scorecard_variable.py L410–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L410-L433) `get_total_shipments`

---

<a id="e-buy-369"></a>

### E-BUY-369 · Variable: number of receipt lines

`calculation` · trigger `called-by:calculate_variables` · applies to Supplier Scorecard Period · confidence high

This count is the number of submitted purchase receipt lines of the supplier, having a `base_amount`, on receipts posted within the period; zero when none. It is available to custom variables only.

**Evidence** [supplier_scorecard_variable.py L228–251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L228-L251) `get_total_received`

---

<a id="e-buy-370"></a>

### E-BUY-370 · Variable: received amount

`calculation` · trigger `called-by:calculate_variables` · applies to Supplier Scorecard Period · confidence high

Received amount is the sum of `received_qty` times `base_rate` (company currency) over submitted purchase receipt lines of the supplier posted within the period; zero when none. It includes rejected quantity.

**Edge cases**

- Submitted return receipts in the period carry negative quantities and reduce the figure.
- No company filter applies.

**Evidence** [supplier_scorecard_variable.py L254–277](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/buying/doctype/supplier_scorecard_variable/supplier_scorecard_variable.py#L254-L277) `get_total_received_amount`

---
