---
title: "E-SETUP: rules 361 to 480"
description: "Rule catalogue for Company, masters, authorisation and setup, part 4 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 4 of 5 for [Company, masters, authorisation and setup](/kb/setup-crm/e-setup/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-setup-361"></a>

### E-SETUP-361 · Hiding rounded totals

`state` · trigger `on_update` · applies to Global Defaults, Quotation, Sales Order, Sales Invoice, Delivery Note, Supplier Quotation, Purchase Order, Purchase Invoice, Purchase Receipt · confidence high

For the eight selling and buying documents, the base rounded total is hidden according to `disable_rounded_total` and always hidden on print. The rounded total is hidden on screen and print according to the setting, and the default of each document's own disable-rounded-total field is set to it. These are stored as field property overrides.

**Evidence** [global_defaults.py L69–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/global_defaults/global_defaults.py#L69-L93) `GlobalDefaults.toggle_rounded_total`; [global_defaults.py L95–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/global_defaults/global_defaults.py#L95-L119) `GlobalDefaults.toggle_rounded_total`

---

<a id="e-setup-362"></a>

### E-SETUP-362 · Hiding amounts in words

`state` · trigger `on_update` · applies to Global Defaults, Payment Entry, Subcontracting Receipt · confidence high

The amount in words field is hidden according to `disable_in_words` on quotations, orders, invoices, delivery and receipt documents, supplier quotations, Payment Entry and Subcontracting Receipt. Its print visibility is changed the same way except on Payment Entry and Subcontracting Receipt, which keep their standard print setting.

**Evidence** [global_defaults.py L121–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/global_defaults/global_defaults.py#L121-L157) `GlobalDefaults.toggle_in_words`

**Tests cited** `TestGlobalDefaults.test_disable_in_words_preserves_payment_and_subcontracting_print_defaults`

---

<a id="e-setup-363"></a>

### E-SETUP-363 · Holiday list save pipeline

`state` · trigger `validate` · applies to Holiday List · confidence high

Saving a holiday list checks the date range, recomputes the total, rejects duplicate dates and then sorts the rows.

**Evidence** [holiday_list.py L43–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L43-L47) `HolidayList.validate`

---

<a id="e-setup-364"></a>

### E-SETUP-364 · Holiday list date range

`validation` · trigger `validate` · applies to Holiday List · confidence high

The end date may not be before the start date, and every holiday must lie between them, both inclusive.

**Refused when**

- The end date precedes the start date.
- A holiday lies outside the list period.

**Evidence** [holiday_list.py L126–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L126-L136) `HolidayList.validate_days`

---

<a id="e-setup-365"></a>

### E-SETUP-365 · Total holidays with half days

`calculation` · trigger `validate, holiday generation and clearing` · applies to Holiday List · confidence high

The total counts 0.5 for each half-day row and 1 for every other row, weekly offs included.

**Formula**

total_holidays = sum(0.5 if is_half_day else 1)

**Evidence** [holiday_list.py L49–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L49-L50) `HolidayList.update_total_holidays`

**Tests cited** `TestHolidayList.test_total_holidays_includes_half_days`

---

<a id="e-setup-366"></a>

### E-SETUP-366 · Duplicate holiday dates refused

`validation` · trigger `validate` · applies to Holiday List · confidence high

Two rows of a holiday list may not carry the same date, comparing calendar dates whether entered as text or dates.

**Refused when**

- A holiday date appears more than once.

**Evidence** [holiday_list.py L165–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L165-L173) `HolidayList.validate_duplicate_date`; [holiday_list.py L123–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L123-L124) `HolidayList.get_holidays`

**Tests cited** `TestHolidayList.test_duplicate_date_on_saved_list_with_string_date`

---

<a id="e-setup-367"></a>

### E-SETUP-367 · Holidays are sorted by date

`state` · trigger `validate` · applies to Holiday List · confidence high

Rows are ordered by date ascending and renumbered starting at 1.

**Evidence** [holiday_list.py L118–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L118-L121) `HolidayList.sort_holidays`

---

<a id="e-setup-368"></a>

### E-SETUP-368 · Adding weekly off days

`automation` · trigger `api:erpnext.setup.doctype.holiday_list.holiday_list.HolidayList.get_weekly_off_dates` · applies to Holiday List · confidence high

A weekly off day must be selected. Every date of that weekday from the first occurrence on or after the start date up to and including the end date, stepping 7 days, that is not yet listed, is appended with the weekday name as description, marked as weekly off and with the list's half-day flag. The total is updated; nothing is saved by the method.

**Refused when**

- No weekly off day is selected.

**Evidence** [holiday_list.py L52–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L52-L73) `HolidayList.get_weekly_off_dates`; [holiday_list.py L138–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L138-L158) `HolidayList.get_weekly_off_date_list`

**Tests cited** `TestHolidayList.test_weekly_off`, `TestHolidayList.test_weekly_off_updates_total_without_saving`

---

<a id="e-setup-369"></a>

### E-SETUP-369 · Countries offered for public holidays

`integration` · trigger `api:erpnext.setup.doctype.holiday_list.holiday_list.HolidayList.get_supported_countries` · applies to Holiday List · confidence high

The method returns the countries supported by the holiday data library, each with its name in the user's language (the code when no name is known), and their subdivisions.

**Evidence** [holiday_list.py L75–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L75-L87) `HolidayList.get_supported_countries`; [holiday_list.py L235–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L235-L239) `local_country_name`

**Tests cited** `TestHolidayList.test_localized_country_names`

---

<a id="e-setup-370"></a>

### E-SETUP-370 · Importing public holidays

`automation` · trigger `api:erpnext.setup.doctype.holiday_list.holiday_list.HolidayList.get_local_holidays` · applies to Holiday List · confidence high

A country is required. Public holidays of the country and subdivision for every year touched by the list period, in the user's language, are appended when they fall inside the period and the date is not already listed, marked as not weekly off. The total is updated; nothing is saved.

**Refused when**

- No country is selected.

**Evidence** [holiday_list.py L89–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L89-L116) `HolidayList.get_local_holidays`

**Tests cited** `TestHolidayList.test_local_holidays`

---

<a id="e-setup-371"></a>

### E-SETUP-371 · Clearing a holiday list

`state` · trigger `api:erpnext.setup.doctype.holiday_list.holiday_list.HolidayList.clear_table` · applies to Holiday List · confidence high

The method removes all holiday rows from the open record and recomputes the total, without saving.

**Evidence** [holiday_list.py L160–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L160-L163) `HolidayList.clear_table`

---

<a id="e-setup-372"></a>

### E-SETUP-372 · Holiday calendar events

`report` · trigger `api:erpnext.setup.doctype.holiday_list.holiday_list.get_events` · applies to Holiday List · confidence high

Calendar views receive holiday rows from lists the caller may see, with list name, date, description and colour, as all-day events. Rows are limited to dates on or after the start and strictly before the end when those are given, plus any passed filters.

**Evidence** [holiday_list.py L176–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L176-L204) `get_events`; [hooks.py L153–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L153-L153) `<module>`

---

<a id="e-setup-373"></a>

### E-SETUP-373 · Full holiday check

`calculation` · trigger `called-by:project, appointment and service level code` · applies to Holiday List · confidence high

A date, today by default, is a holiday of a list when the list has a row on it that is not a half day. Without a list the answer is no. The lookup is cached.

**Evidence** [holiday_list.py L207–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L207-L218) `is_holiday`

---

<a id="e-setup-374"></a>

### E-SETUP-374 · Half holiday check

`calculation` · trigger `called-by:no caller found in this application` · applies to Holiday List · confidence high

A date, today by default, is a half holiday when the list has a half-day row on it; without a list the answer is no.

**Evidence** [holiday_list.py L221–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L221-L232) `is_half_holiday`

---

<a id="e-setup-375"></a>

### E-SETUP-375 · Records linked from a holiday list

`data-model` · trigger `client: holiday list dashboard` · applies to Holiday List, Company, Employee, Workstation, Service Level Agreement · confidence high

The holiday list dashboard shows Companies (through `default_holiday_list`), Employees, Workstations and Service Level Agreements that use the list.

**Evidence** [holiday_list_dashboard.py L1–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list_dashboard.py#L1-L13) `get_data`

---

<a id="e-setup-376"></a>

### E-SETUP-376 · Seeding the standard delivery terms

`automation` · trigger `called-by:after_install` · applies to Incoterm · confidence high

At installation each row of the bundled file of delivery terms (code and title) is inserted as an Incoterm unless one with that code exists.

**Evidence** [incoterm.py L25–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/incoterm/incoterm.py#L25-L38) `create_incoterms`; [install.py L34–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L34-L34) `after_install`

---

<a id="e-setup-377"></a>

### E-SETUP-377 · Default parent of an item group

`defaulting` · trigger `validate` · applies to Item Group · confidence high

Outside test runs, a group without a parent is placed under the first top-level group node (lowest left boundary) unless it is that node. Its default rows and tax rows are then validated.

**Evidence** [item_group.py L34–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.py#L34-L42) `ItemGroup.validate`

---

<a id="e-setup-378"></a>

### E-SETUP-378 · No duplicate item tax template per tax category

`validation` · trigger `validate` · applies to Item Group · confidence high

Among the tax rows of an item group, the pair of item tax template and tax category may appear only once. Rows without a template are ignored.

**Refused when**

- A tax template is entered twice for the same tax category.

**Evidence** [item_group.py L44–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.py#L44-L57) `ItemGroup.check_item_tax`

---

<a id="e-setup-379"></a>

### E-SETUP-379 · Item group default rows

`validation` · trigger `validate` · applies to Item Group · confidence high

The default rows of an item group follow the same rules as item defaults: one row per company, and linked warehouses, cost centers and accounts must belong to the row's company.

**Refused when**

- Two default rows name one company.
- A linked record belongs to another company.

**Evidence** [item_group.py L71–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.py#L71-L74) `ItemGroup.validate_item_group_defaults`; [item.py L1929–1934](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1929-L1934) `validate_item_defaults`; [item.py L1937–1958](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1937-L1958) `validate_item_default_company_links`

---

<a id="e-setup-380"></a>

### E-SETUP-380 · Item group tree upkeep

`state` · trigger `on_update, on_trash` · applies to Item Group · confidence high

After a save the tree is updated and a second root is refused. On deletion the tree checks allow removing even the root. In both cases the cached child list of the group is cleared.

**Evidence** [item_group.py L59–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.py#L59-L62) `ItemGroup.on_update`; [item_group.py L64–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.py#L64-L66) `ItemGroup.on_trash`; [item_group.py L68–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.py#L68-L69) `ItemGroup.delete_child_item_groups_key`

---

<a id="e-setup-381"></a>

### E-SETUP-381 · Descendants of an item group

`report` · trigger `called-by:pricing rule matching` · applies to Item Group, Pricing Rule · confidence high

Returns the group and all groups within its tree boundaries (`lft` and `rgt`); an empty mapping if none.

**Evidence** [item_group.py L77–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.py#L77-L87) `get_child_item_groups`; [utils.py L539–539](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/pricing_rule/utils.py#L539-L539) `get_qty_and_rate_for_other_item`

---

<a id="e-setup-382"></a>

### E-SETUP-382 · Item group default row used for an item

`defaulting` · trigger `called-by:item detail, transaction mapping and stock default resolution` · applies to Item, Item Group · confidence high

For an item and company, the first default row of the item's group for that company is returned without its row identifier and private properties; otherwise an empty mapping. Parent groups are not searched.

**Evidence** [item_group.py L90–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.py#L90-L100) `get_item_group_defaults`

---

<a id="e-setup-383"></a>

### E-SETUP-383 · Account type of a party type is locked by ledger entries

`validation` · trigger `validate` · applies to Party Type · confidence high

The account type of an existing Party Type cannot be changed once any GL Entry uses it as party type, cancelled entries included.

**Refused when**

- The account type is changed after ledger entries exist.

**Evidence** [party_type.py L24–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/party_type/party_type.py#L24-L29) `PartyType.validate`

**Tests cited** `TestPartyType.test_account_type_cannot_change_after_ledger_entries`

---

<a id="e-setup-384"></a>

### E-SETUP-384 · Party type search filtered by account

`report` · trigger `api:erpnext.setup.doctype.party_type.party_type.get_party_type` · applies to Party Type, Account · confidence high

The party type picker orders by name. With an account filter the caller needs read, or select when only that is granted, on the account, else nothing is returned. Party types must match the account type; for Receivable or Payable accounts Employee is offered as well. In English the text filter and paging run in the database; in other languages all matches are filtered on the translated name and then paged.

**Evidence** [party_type.py L32–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/party_type/party_type.py#L32-L68) `get_party_type`; [journal_entry.js L336–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L336-L336) `<module>`

---

<a id="e-setup-385"></a>

### E-SETUP-385 · Sales partner form data and naming hook

`integration` · trigger `onload, autoname` · applies to Sales Partner · confidence high

Opening a sales partner loads its addresses and contacts for display. The partner class overrides automatic naming with an empty routine.

**Evidence** [sales_partner.py L45–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.py#L45-L47) `SalesPartner.onload`; [sales_partner.py L49–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.py#L49-L50) `SalesPartner.autoname`

---

<a id="e-setup-386"></a>

### E-SETUP-386 · Sales partner route, targets and website

`validation` · trigger `validate` · applies to Sales Partner · confidence high

Targets are validated twice, once by the shared target check and once by the partner check. An empty route becomes partners/ followed by the slug of the partner name. After the website page checks the route must be unique. A website address without scheme or with http is rewritten to https; a bare path is treated as the host.

**Evidence** [sales_partner.py L52–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.py#L52-L69) `SalesPartner.validate`

**Tests cited** `TestSalesPartner.test_manual_route_normalization_and_existing_route`

---

<a id="e-setup-387"></a>

### E-SETUP-387 · Sales partner route must be unique

`validation` · trigger `validate` · applies to Sales Partner · confidence high

A sales partner cannot be saved when another Sales Partner record, meaning one with a different name, already has the same value in `route`. The generation of an empty route is described in [E-SETUP-386](/kb/rules/e-setup-4/#e-setup-386).

**Refused when**

- Another sales partner already uses the route.

**Evidence** [sales_partner.py L71–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.py#L71-L77) `SalesPartner.validate_route`

**Tests cited** `TestSalesPartner.test_generated_route_collision_is_readable`

---

<a id="e-setup-388"></a>

### E-SETUP-388 · Sales partner target rows need a quantity or amount

`validation` · trigger `validate` · applies to Sales Partner · confidence high

Every target row must have a non-zero target quantity or target amount.

**Refused when**

- A target row has neither quantity nor amount.

**Evidence** [sales_partner.py L79–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.py#L79-L84) `SalesPartner.validate_targets`

**Tests cited** `TestSalesPartner.test_quantity_or_amount_targets_are_allowed`

---

<a id="e-setup-389"></a>

### E-SETUP-389 · Public partner page addresses

`report` · trigger `website page of a Sales Partner` · applies to Sales Partner, Address · confidence high

The partner page shows every address linked to the partner: email, the address lines, city and state, postal code and country as separate lines, and the phone value split at commas into lines.

**Evidence** [sales_partner.py L86–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.py#L86-L113) `SalesPartner.get_context`; [hooks.py L155–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L155-L155) `<module>`

**Tests cited** `TestSalesPartner.test_published_partner_address_context`

---

<a id="e-setup-390"></a>

### E-SETUP-390 · Public partner list

`permission` · trigger `website list of Sales Partner` · applies to Sales Partner · confidence high

The website list shows only partners flagged `show_in_website`, ordered by partner name, exposing only name, partner name, type, territory, route, logo and introduction, with 20 per page by default.

**Evidence** [sales_partner.py L116–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.py#L116-L117) `get_list_context`; [sales_partner.py L120–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.py#L120-L129) `get_published_partners`

**Tests cited** `TestSalesPartner.test_website_list_hides_internal_fields`

---

<a id="e-setup-391"></a>

### E-SETUP-391 · Commission rate of a sales partner

`integration` · trigger `api:erpnext.setup.doctype.sales_partner.sales_partner.get_commission_rate; client: selling forms` · applies to Sales Partner · confidence high

A caller with select permission on the partner gets its commission rate as a number. Selling forms set the commission rate from it, or 0 without a partner, and recompute commission.

**Refused when**

- The caller lacks select permission on the partner.

**Evidence** [sales_partner.py L132–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.py#L132-L136) `get_commission_rate`; [sales_common.js L205–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L205-L222) `<module>`

**Tests cited** `TestSalesPartner.test_commission_rate_available_with_select_permission`

---

<a id="e-setup-392"></a>

### E-SETUP-392 · Sales person save checks

`validation` · trigger `validate` · applies to Sales Person · confidence high

Targets are checked by the shared target rules; a disabled person is checked for open links; an empty parent is set to the root; each target row needs a quantity or an amount; and the employee link must be unique.

**Refused when**

- A target row has neither quantity nor amount.

**Evidence** [sales_person.py L48–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.py#L48-L58) `SalesPerson.validate`

---

<a id="e-setup-393"></a>

### E-SETUP-393 · Disabling a sales person with open business

`validation` · trigger `validate` · applies to Sales Person, Customer, Sales Order, Delivery Note · confidence high

A disabled sales person may not appear in the sales team of any Customer, of a submitted Sales Order whose status is not Completed or Closed, or of a submitted Delivery Note with status To Bill or Partially Billed.

**Refused when**

- The person is in a customer sales team.
- An unfinished sales order or delivery note names the person.

**Evidence** [sales_person.py L93–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.py#L93-L133) `SalesPerson.validate_sales_person`

**Tests cited** `TestSalesPerson.test_disable_error_links_customers_by_encoded_name`

---

<a id="e-setup-394"></a>

### E-SETUP-394 · One sales person per employee

`validation` · trigger `validate` · applies to Sales Person, Employee · confidence high

When an employee is linked, no other Sales Person may have the same employee.

**Refused when**

- Another sales person already has this employee.

**Evidence** [sales_person.py L143–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.py#L143-L150) `SalesPerson.validate_employee_id`

---

<a id="e-setup-395"></a>

### E-SETUP-395 · Sales person email address

`defaulting` · trigger `called-by:no caller found in this application` · applies to Sales Person · confidence high

With a linked employee the employee must have a user; the user's email, or the user id if empty, is returned. Without an employee nothing is returned.

**Refused when**

- The linked employee has no user.

**Evidence** [sales_person.py L135–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.py#L135-L141) `SalesPerson.get_email_id`

---

<a id="e-setup-396"></a>

### E-SETUP-396 · Sales person allocation totals on the form

`report` · trigger `onload` · applies to Sales Person · confidence high

Opening a sales person shows the sum of `allocated_amount` in submitted Sales Order and Sales Invoice sales teams matching the person's name, with the default currency of the default company.

**Evidence** [sales_person.py L60–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.py#L60-L61) `SalesPerson.onload`; [sales_person.py L63–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.py#L63-L87) `SalesPerson.load_dashboard_info`; [__init__.py L29–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/__init__.py#L29-L33) `get_default_currency`

---

<a id="e-setup-397"></a>

### E-SETUP-397 · Sales person tree and index

`state` · trigger `on_update, schema update` · applies to Sales Person · confidence high

After a save the tree is updated and a second root is refused. The table is indexed on `lft` and `rgt`.

**Evidence** [sales_person.py L89–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.py#L89-L91) `SalesPerson.on_update`; [sales_person.py L160–161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.py#L160-L161) `on_doctype_update`

---

<a id="e-setup-398"></a>

### E-SETUP-398 · Commission rate of a sales person

`integration` · trigger `api:erpnext.setup.doctype.sales_person.sales_person.get_commission_rate; client: sales team rows` · applies to Sales Person · confidence high

A caller with select permission gets the person's commission rate. A sales team row takes it, or 0 without a person, and recomputes the incentive.

**Refused when**

- The caller lacks select permission.

**Evidence** [sales_person.py L153–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.py#L153-L157) `get_commission_rate`; [sales_common.js L294–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/sales_common.js#L294-L305) `<module>`

---

<a id="e-setup-399"></a>

### E-SETUP-399 · Sales person activity timeline

`report` · trigger `client: sales person heat map` · applies to Sales Person, Sales Order, Sales Invoice, Delivery Note · confidence high

For the last year, submitted Sales Orders (by transaction date), Sales Invoices and Delivery Notes (by posting date) whose sales team includes the person are counted per date and the counts of the three types are added per timestamp.

**Evidence** [sales_person.py L164–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.py#L164-L192) `get_timeline_data`; [sales_person.py L165–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.py#L165-L179) `get_timeline_data._fetch_activity`

---

<a id="e-setup-400"></a>

### E-SETUP-400 · Sales person dashboard links

`data-model` · trigger `client: sales person dashboard` · applies to Sales Person · confidence high

The dashboard shows a heat map of transactions and links Sales Order, Delivery Note and Sales Invoice through the field `sales_person`.

**Evidence** [sales_person_dashboard.py L4–14](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person_dashboard.py#L4-L14) `get_data`

---

<a id="e-setup-401"></a>

### E-SETUP-401 · Supplier group save checks

`validation` · trigger `validate` · applies to Supplier Group, Party Account · confidence high

An empty parent is set to the root unless this is the root. Account rows must be unique per company, and each account must belong to the company, be an enabled leaf account and match the account type of the party type Supplier. Payable and advance currencies are then compared.

**Refused when**

- A company appears twice.
- An account belongs to another company.
- An account is a group.
- An account is disabled.
- An account has the wrong account type.

**Evidence** [supplier_group.py L36–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.py#L36-L39) `SupplierGroup.validate`; [party.py L716–741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L716-L741) `validate_party_account_rows`; [accounts_controller.py L4000–4016](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4000-L4016) `validate_account_head`; [party.py L744–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L744-L753) `validate_party_account_type`

**Tests cited** `TestSupplierGroup.test_duplicate_account_companies`, `TestSupplierGroup.test_accounts_must_be_payable`

---

<a id="e-setup-402"></a>

### E-SETUP-402 · Payable and advance accounts share one currency

`validation` · trigger `validate` · applies to Supplier Group · confidence high

In each account row with both a payable and an advance account that have currencies, the two currencies must be equal.

**Refused when**

- The payable and advance accounts of a row are in different currencies.

**Evidence** [supplier_group.py L41–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.py#L41-L67) `SupplierGroup.validate_currency_for_payable_and_advance_account`

**Tests cited** `TestSupplierGroup.test_payable_and_advance_currency_must_match`

---

<a id="e-setup-403"></a>

### E-SETUP-403 · Supplier group tree upkeep

`state` · trigger `on_update, on_trash` · applies to Supplier Group · confidence high

After a save the tree is updated and a second root is refused. A group with child groups cannot be deleted; otherwise it is removed from the tree.

**Refused when**

- The group to delete has child groups.
- The save would create a second root.

**Evidence** [supplier_group.py L69–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.py#L69-L71) `SupplierGroup.on_update`; [supplier_group.py L73–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.py#L73-L75) `SupplierGroup.on_trash`

---

<a id="e-setup-404"></a>

### E-SETUP-404 · Ancestors of a supplier group

`report` · trigger `called-by:tax rule matching` · applies to Supplier Group, Tax Rule · confidence high

Returns the supplier group and all its ancestors by tree boundaries, root first.

**Evidence** [supplier_group.py L78–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.py#L78-L85) `get_parent_supplier_groups`; [tax_rule.py L229–229](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_rule/tax_rule.py#L229-L229) `get_tax_template`

---

<a id="e-setup-405"></a>

### E-SETUP-405 · Shared checks for sales targets

`validation` · trigger `validate` · applies to Territory, Sales Person, Sales Partner · confidence high

Target quantity and amount may not be negative, and only one row may exist per combination of fiscal year and item group, an empty item group counting as its own value.

**Refused when**

- A target quantity or amount is negative.
- Two rows have the same fiscal year and item group.

**Evidence** [target_detail.py L33–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/target_detail/target_detail.py#L33-L43) `validate_targets`

**Tests cited** `TestSalesPartner.test_invalid_targets_are_rejected`

---

<a id="e-setup-406"></a>

### E-SETUP-406 · Terms template validity on save

`validation` · trigger `validate` · applies to Terms and Conditions · confidence high

A terms text is checked for template syntax in restricted mode and may only use attributes of the frappe object that the terms sandbox provides. An enabled record must apply to at least one of buying, selling or HR.

**Refused when**

- The template has invalid syntax or forbidden globals.
- An enabled template applies to no module.

**Evidence** [terms_and_conditions.py L34–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L34-L41) `TermsandConditions.validate`

**Tests cited** `TestTermsAndConditions.test_applicable_modules_without_hrms`

---

<a id="e-setup-407"></a>

### E-SETUP-407 · Rendering terms for a transaction

`permission` · trigger `api:erpnext.setup.doctype.terms_and_conditions.terms_and_conditions.get_terms_and_conditions; also called by Blanket Order` · applies to Terms and Conditions · confidence high

The caller needs permission on the template. It must be enabled and applicable to the side of the document: selling for quotations, sales orders, delivery notes, sales and POS invoices and POS profiles; buying for supplier quotations, purchase documents, requests for quotation and material requests; a Blanket Order follows its type. An empty template returns nothing, a text containing a dot followed by two underscores is refused, and otherwise it is rendered with the document values in a sandbox built for the template's last editor.

**Refused when**

- The caller may not read the template.
- The template is disabled.
- The template does not apply to the document side.
- The template text contains a forbidden attribute pattern.

**Evidence** [terms_and_conditions.py L44–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L44-L60) `get_terms_and_conditions`; [terms_and_conditions.py L244–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L244-L265) `get_terms_module`; [utils.js L312–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L312-L312) `<module>`

**Tests cited** `TestTermsApplicability.test_render_rejects_disabled_and_wrong_side_terms`

---

<a id="e-setup-408"></a>

### E-SETUP-408 · Sandbox available to terms templates

`permission` · trigger `called-by:terms rendering and validation` · applies to Terms and Conditions · confidence high

Templates run in a sandboxed environment in which unknown names are left visible. Besides translation they can use formatting helpers, a fixed list of date, number, string and money utilities, and a permission-checked list query available as get_list and db.get_list with a default page of 20 rows. No other database or server functions are offered.

**Evidence** [terms_and_conditions.py L63–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L63-L106) `get_terms_environment`; [terms_and_conditions.py L68–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L68-L69) `get_terms_environment.get_list`

**Tests cited** `TestTermsAndConditions.test_template_cannot_use_unchecked_data_helpers`

---

<a id="e-setup-409"></a>

### E-SETUP-409 · Refusing unavailable globals at save time

`validation` · trigger `validate` · applies to Terms and Conditions · confidence high

Every attribute chain in the template that starts with frappe is checked against the sandbox globals; a missing name is refused. Attributes of functions are left to the sandbox at render time.

**Refused when**

- The template uses a frappe attribute that the sandbox does not provide.

**Evidence** [terms_and_conditions.py L109–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L109-L115) `validate_terms_globals`; [terms_and_conditions.py L118–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L118-L124) `get_attribute_path`; [terms_and_conditions.py L127–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L127-L137) `has_global`

**Tests cited** `TestTermsAndConditions.test_save_refuses_globals_the_sandbox_lacks`

---

<a id="e-setup-410"></a>

### E-SETUP-410 · Value formatting inside terms

`permission` · trigger `called-by:terms rendering` · applies to Terms and Conditions · confidence high

The formatting helper formats only the supplied value with the given field, currency and format; it passes no document on, so formatting cannot read other data.

**Evidence** [terms_and_conditions.py L140–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L140-L142) `format_terms_value`

**Tests cited** `TestTermsPermissions.test_formatting_cannot_read_unchecked_document_fields`

---

<a id="e-setup-411"></a>

### E-SETUP-411 · Data access from terms needs both editor and reader rights

`permission` · trigger `called-by:get_list inside a terms template` · applies to Terms and Conditions · confidence high

A list query in a template requires read permission for both the template's last editor (Guest if unknown) and the current user. Only fields readable by both are allowed, excluding masked and password fields; a star expands to these. Records must also be visible to the editor, applied before the row limit.

**Refused when**

- The editor or the reader lacks read access to the type.
- Filters are not a dictionary.
- An order clause is malformed.
- A requested, filtered or ordered field is not permitted.

**Evidence** [terms_and_conditions.py L145–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L145-L184) `get_terms_list`

**Tests cited** `TestTermsPermissions.test_editor_cannot_borrow_renderer_permissions`, `TestTermsPermissions.test_get_list_checks_editor_field_permissions`

---

<a id="e-setup-412"></a>

### E-SETUP-412 · Terms chosen on a record must be usable

`validation` · trigger `called-by:company and transaction validation and terms rendering` · applies to Terms and Conditions · confidence high

An empty choice passes. A disabled template is refused, and when a module is given the template must be ticked for it.

**Refused when**

- The template is disabled.
- The template is not applicable to the selling or buying module.

**Evidence** [terms_and_conditions.py L187–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L187-L198) `validate_terms_and_conditions`

---

<a id="e-setup-413"></a>

### E-SETUP-413 · Company default terms for a transaction side

`defaulting` · trigger `called-by:set_terms` · applies to Terms and Conditions, Company · confidence high

The company default template of the selling or buying side (field named default_&lt;side&gt;_terms) is used only when it is set, not disabled, ticked for that side and readable by the current user; otherwise nothing is returned.

**Evidence** [terms_and_conditions.py L201–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L201-L213) `get_default_terms`

**Tests cited** `TestTermsTransactionValidation.test_transaction_takes_company_default_terms`, `TestTermsTransactionValidation.test_transaction_skips_company_default_terms_of_the_other_side`

---

<a id="e-setup-414"></a>

### E-SETUP-414 · Terms are filled on save of transactions

`defaulting` · trigger `validate (hook on eleven transaction types)` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Material Request, Request for Quotation · confidence high

On validation of these documents, a new document with neither a terms template nor terms text takes the company default template. If a template is chosen and the current user may read it, stale text is cleared and missing terms are rendered from it. A user who cannot read the template keeps the stored text.

**Evidence** [terms_and_conditions.py L216–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L216-L224) `set_terms`; [hooks.py L514–528](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L514-L528) `<module>`

**Tests cited** `TestTermsTransactionValidation.test_transaction_renders_terms_on_save`, `TestTermsTransactionValidation.test_transaction_saves_when_user_cannot_read_terms`

---

<a id="e-setup-415"></a>

### E-SETUP-415 · Changing the template discards the old terms text

`state` · trigger `validate` · applies to Terms and Conditions, Blanket Order · confidence high

When the chosen template differs from the stored one and the terms text was not edited in this save, the text is cleared so that the new template is rendered.

**Evidence** [terms_and_conditions.py L227–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L227-L232) `clear_stale_terms`; [blanket_order.py L109–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/manufacturing/doctype/blanket_order/blanket_order.py#L109-L109) `BlanketOrder.validate`

---

<a id="e-setup-416"></a>

### E-SETUP-416 · Mapped templates of the other side are dropped

`state` · trigger `called-by:document mapping` · applies to Supplier Quotation, Delivery Note, Sales Invoice · confidence high

When a document is created by mapping from another one and the carried template is not ticked for the target side, both the template and its rendered text are cleared.

**Evidence** [terms_and_conditions.py L235–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L235-L241) `clear_inapplicable_terms`; [sales_invoice.py L3298–3298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L3298-L3298) `make_inter_company_transaction.update_details`

---

<a id="e-setup-417"></a>

### E-SETUP-417 · Which side a document type belongs to for terms

`data-model` · trigger `called-by:terms defaulting and rendering` · applies to Terms and Conditions, Blanket Order · confidence high

Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice and POS Profile are selling; Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Request for Quotation and Material Request are buying; a Blanket Order is selling when `blanket_order_type` is Selling and buying otherwise. Other types have no side.

**Evidence** [terms_and_conditions.py L244–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L244-L265) `get_terms_module`

---

<a id="e-setup-418"></a>

### E-SETUP-418 · Territory save checks

`validation` · trigger `validate` · applies to Territory · confidence high

Target rows pass the shared target checks, an empty parent territory is set to the root, and each target row needs a non-zero quantity or amount.

**Refused when**

- A target row has neither quantity nor amount.

**Evidence** [territory.py L37–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/territory/territory.py#L37-L43) `Territory.validate`

---

<a id="e-setup-419"></a>

### E-SETUP-419 · Territory tree upkeep

`state` · trigger `on_update, schema update` · applies to Territory · confidence high

After a save the tree is updated and a second root is refused. The table is indexed on `lft` and `rgt`.

**Evidence** [territory.py L45–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/territory/territory.py#L45-L47) `Territory.on_update`; [territory.py L50–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/territory/territory.py#L50-L51) `on_doctype_update`

---

<a id="e-setup-420"></a>

### E-SETUP-420 · Customer role keeps no output rights on Territory without read

`permission` · trigger `after_migrate hook` · applies to Territory, Custom DocPerm · confidence high

After each migration, custom level-0 permission rules of the role Customer on Territory that lack read have their print, email, export, report and share rights removed. Rules with read, and other roles, are untouched.

**Evidence** [territory.py L54–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/territory/territory.py#L54-L66) `restrict_customer_territory_permissions`; [hooks.py L110–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L110-L110) `<module>`

**Tests cited** `TestTerritory.test_permission_cleanup_corrects_legacy_custom_rule_and_is_idempotent`, `TestTerritory.test_permission_cleanup_preserves_explicit_read_and_other_roles`

---

<a id="e-setup-421"></a>

### E-SETUP-421 · Protected types cannot be deleted

`permission` · trigger `api:erpnext.setup.doctype.transaction_deletion_record.transaction_deletion_record.get_protected_doctypes` · applies to Transaction Deletion Record, Company · confidence high

Only a System Manager may read the protected list. It consists of a fixed core set (metadata, users and permissions, system configuration, logs, files, reports, the deletion record and Company), limited to types that exist, plus every single type.

**Refused when**

- The caller is not a System Manager.

**Evidence** [transaction_deletion_record.py L71–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L71-L74) `get_protected_doctypes`; [transaction_deletion_record.py L97–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L97-L108) `_get_protected_doctypes_internal`; [transaction_deletion_record.py L25–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L25-L32) `<module>`

---

<a id="e-setup-422"></a>

### E-SETUP-422 · Company link fields of a type

`integration` · trigger `api:erpnext.setup.doctype.transaction_deletion_record.transaction_deletion_record.get_company_link_fields` · applies to Transaction Deletion Record, Company · confidence high

A System Manager gets the names of all Link fields pointing to Company of a type, in field order, or an empty list for an unknown type. In the deletion list form a single such field is chosen automatically and several prompt the user to choose.

**Refused when**

- The caller is not a System Manager.

**Evidence** [transaction_deletion_record.py L78–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L78-L94) `get_company_link_fields`; [transaction_deletion_record.py L401–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L401-L406) `TransactionDeletionRecord._get_company_link_fields`; [transaction_deletion_record.js L235–244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.js#L235-L244) `<module>`

---

<a id="e-setup-423"></a>

### E-SETUP-423 · Execution order of the deletion tasks

`state` · trigger `deletion job chain` · applies to Transaction Deletion Record, Company · confidence high

A deletion runs as a fixed chain: delete lead addresses, reset company values, clear notifications, initialise the summary table, delete transactions, delete bins. Transactions are processed in batches of 5000 documents. Discarding a draft marks it Cancelled.

**Evidence** [transaction_deletion_record.py L146–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L146-L159) `TransactionDeletionRecord.__init__`; [transaction_deletion_record.py L161–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L161-L162) `TransactionDeletionRecord.on_discard`

---

<a id="e-setup-424"></a>

### E-SETUP-424 · Deletion record save checks

`permission` · trigger `validate` · applies to Transaction Deletion Record, Company · confidence high

Only a System Manager may save a deletion record. An empty list of excluded types is filled with the standard exclusions, and the list of types to delete is checked.

**Refused when**

- The session user is not a System Manager.

**Evidence** [transaction_deletion_record.py L164–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L164-L168) `TransactionDeletionRecord.validate`; [transaction_deletion_record.py L673–676](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L673-L676) `TransactionDeletionRecord.populate_doctypes_to_be_ignored_table`

---

<a id="e-setup-425"></a>

### E-SETUP-425 · Types to delete must exist and be listed once

`validation` · trigger `validate, retry` · applies to Transaction Deletion Record, Company · confidence high

With a list of types to delete, every type must exist and the pair of type and company field may appear only once.

**Refused when**

- A listed type does not exist.
- The same type and company field appear twice.

**Evidence** [transaction_deletion_record.py L170–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L170-L191) `TransactionDeletionRecord.validate_to_delete_list`

---

<a id="e-setup-426"></a>

### E-SETUP-426 · Protected, excluded, child and virtual types are refused

`validation` · trigger `validate, retry` · applies to Transaction Deletion Record, Company · confidence high

A listed type may not be protected, may not be on the excluded list of the record, may not be a child table (those go with their parent) and may not be virtual.

**Refused when**

- The type is protected.
- The type is excluded.
- The type is a child table.
- The type is virtual.

**Evidence** [transaction_deletion_record.py L193–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L193-L222) `TransactionDeletionRecord.validate_to_delete_list`

**Tests cited** `TestTransactionDeletionRecord.test_validation_prevents_child_tables`, `TestTransactionDeletionRecord.test_validation_prevents_protected_doctypes`

---

<a id="e-setup-427"></a>

### E-SETUP-427 · Only the owning company field may select rows

`validation` · trigger `validate, retry` · applies to Transaction Deletion Record, Company · confidence high

A type with company link fields needs a chosen company field. With several such fields and none named `company` the owner is ambiguous and refused; when a `company` field exists only it may be chosen; the choice must be one of the type's company links.

**Refused when**

- No company field is selected for a type that has one.
- Several company fields exist and none is named company.
- A company field other than company is chosen.
- The chosen field is not a company link of the type.

**Evidence** [transaction_deletion_record.py L224–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L224-L247) `TransactionDeletionRecord.validate_to_delete_list`

**Tests cited** `TestTransactionDeletionRecord.test_rejects_secondary_company_field_for_owned_documents`, `TestTransactionDeletionRecord.test_rejects_ambiguous_company_field_for_shipment`

---

<a id="e-setup-428"></a>

### E-SETUP-428 · Whether listed types touch a given area

`calculation` · trigger `called-by:deletion tasks` · applies to Transaction Deletion Record, Company · confidence high

A task applies only when at least one of its relevant types is on the list to delete; with an empty list it does not.

**Evidence** [transaction_deletion_record.py L249–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L249-L255) `TransactionDeletionRecord._is_any_doctype_in_deletion_list`

---

<a id="e-setup-429"></a>

### E-SETUP-429 · Job identity of deletion tasks

`naming` · trigger `called-by:enqueue_task` · applies to Transaction Deletion Record, Company · confidence high

Each task job is identified by the record name and the task method, so the jobs of later or of all tasks can be listed and checked.

**Evidence** [transaction_deletion_record.py L257–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L257-L260) `TransactionDeletionRecord.generate_job_name_for_task`; [transaction_deletion_record.py L262–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L262-L269) `TransactionDeletionRecord.generate_job_name_for_next_tasks`; [transaction_deletion_record.py L271–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L271-L276) `TransactionDeletionRecord.generate_job_name_for_all_tasks`

---

<a id="e-setup-430"></a>

### E-SETUP-430 · Conditions to submit a deletion

`validation` · trigger `before_submit` · applies to Transaction Deletion Record, Company · confidence high

Submission is refused while any other submitted deletion is Queued or Running, and when both the list to delete and the excluded list are empty. An empty excluded list is filled with the standard one.

**Refused when**

- Another deletion is already queued or running.
- No list to delete has been generated.

**Evidence** [transaction_deletion_record.py L278–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L278-L294) `TransactionDeletionRecord.before_submit`

**Tests cited** `TestTransactionDeletionRecord.test_retry_refuses_another_running_deletion`

---

<a id="e-setup-431"></a>

### E-SETUP-431 · Draft save resets deletion progress

`state` · trigger `before_save` · applies to Transaction Deletion Record, Company · confidence high

Saving clears the status and the processing summary and sets every task flag back to Pending.

**Evidence** [transaction_deletion_record.py L304–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L304-L307) `TransactionDeletionRecord.before_save`; [transaction_deletion_record.py L296–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L296-L302) `TransactionDeletionRecord.reset_task_flags`

---

<a id="e-setup-432"></a>

### E-SETUP-432 · Submitting starts and cancelling stops a deletion

`state` · trigger `on_submit, on_cancel` · applies to Transaction Deletion Record, Company · confidence high

Submission sets the status Queued, then Running, marks each listed type as being deleted and starts the first task. Cancelling sets Cancelled and releases those marks.

**Evidence** [transaction_deletion_record.py L309–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L309-L311) `TransactionDeletionRecord.on_submit`; [transaction_deletion_record.py L313–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L313-L315) `TransactionDeletionRecord.on_cancel`; [transaction_deletion_record.py L722–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L722-L726) `TransactionDeletionRecord._start_deletion_tasks`

---

<a id="e-setup-433"></a>

### E-SETUP-433 · Per-type deletion locks in cache

`state` · trigger `deletion start, finish and failure` · applies to Transaction Deletion Record, Company · confidence high

While a deletion runs, each listed type carries a cache mark naming the record that expires after 4 hours. Releasing removes only marks that still name this record.

**Evidence** [transaction_deletion_record.py L317–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L317-L324) `TransactionDeletionRecord._set_deletion_cache`; [transaction_deletion_record.py L326–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L326-L331) `TransactionDeletionRecord._clear_deletion_cache`; [transaction_deletion_record.py L23–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L23-L23) `<module>`

**Tests cited** `TestTransactionDeletionRecord.test_cache_flag_management`, `TestTransactionDeletionRecord.test_cache_cleanup_preserves_another_deletions_lock`

---

<a id="e-setup-434"></a>

### E-SETUP-434 · Saving documents of a type under deletion is blocked

`validation` · trigger `validate hook on every document type` · applies to Transaction Deletion Record · confidence high

Every document validation checks the deletion mark of its type and refuses the save while marked. GL Entry, Payment Ledger Entry, Stock Ledger Entry and the protected core types are not checked.

**Refused when**

- A running deletion covers this document type.

**Evidence** [transaction_deletion_record.py L1314–1332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1314-L1332) `check_for_running_deletion_job`; [transaction_deletion_record.py L15–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L15-L21) `<module>`; [hooks.py L427–436](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L427-L436) `<module>`

**Tests cited** `TestTransactionDeletionRecord.test_check_for_running_deletion_blocks_save`, `TestTransactionDeletionRecord.test_check_for_running_deletion_allows_save_when_no_flag`

---

<a id="e-setup-435"></a>

### E-SETUP-435 · Row information of a type to delete

`calculation` · trigger `called-by:deletion list editing and import` · applies to Transaction Deletion Record, Company · confidence high

For a type the non-virtual child table types of its table fields are listed, and documents are counted for the company through the chosen company field, or all documents when no field is chosen.

**Formula**

document_count = count(type, company_field = company) if company_field else count(type)

**Evidence** [transaction_deletion_record.py L342–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L342-L357) `TransactionDeletionRecord._get_child_tables`; [transaction_deletion_record.py L370–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L370-L383) `TransactionDeletionRecord._get_to_delete_row_infos`

---

<a id="e-setup-436"></a>

### E-SETUP-436 · Generating the list to delete: candidate types

`automation` · trigger `api:erpnext.setup.doctype.transaction_deletion_record.transaction_deletion_record.TransactionDeletionRecord.generate_to_delete_list` · applies to Transaction Deletion Record, Company · confidence high

The list is rebuilt from all types that have a standard or custom Link field to Company, leaving out the excluded types, protected types, the deletion record itself, child tables and virtual types.

**Evidence** [transaction_deletion_record.py L411–442](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L411-L442) `TransactionDeletionRecord.generate_to_delete_list`

**Tests cited** `TestTransactionDeletionRecord.test_generate_to_delete_list`, `TestTransactionDeletionRecord.test_named_configuration_doctypes_are_excluded`

---

<a id="e-setup-437"></a>

### E-SETUP-437 · Generated list selects by the field named company only

`automation` · trigger `generate_to_delete_list` · applies to Transaction Deletion Record, Company · confidence high

A candidate is listed only if it has a company link field named `company`; that field selects the rows. Each row records the current document count and child types, the record is saved and the number of rows returned.

**Evidence** [transaction_deletion_record.py L444–469](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L444-L469) `TransactionDeletionRecord.generate_to_delete_list`

**Tests cited** `TestTransactionDeletionRecord.test_generated_list_uses_owning_company_for_sales_invoice`

---

<a id="e-setup-438"></a>

### E-SETUP-438 · Details of a type added by hand

`integration` · trigger `api:erpnext.setup.doctype.transaction_deletion_record.transaction_deletion_record.TransactionDeletionRecord.populate_doctype_details` · applies to Transaction Deletion Record, Company · confidence high

A System Manager gets child types and document count of an existing type. A child table returns zero with an explanation, an empty name returns nothing, and a failure while counting is logged and reported as an error entry.

**Refused when**

- The caller is not a System Manager.
- The type does not exist.

**Evidence** [transaction_deletion_record.py L480–508](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L480-L508) `TransactionDeletionRecord.populate_doctype_details`; [transaction_deletion_record.js L255–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.js#L255-L264) `<module>`

---

<a id="e-setup-439"></a>

### E-SETUP-439 · Exporting the list to delete

`report` · trigger `api:erpnext.setup.doctype.transaction_deletion_record.transaction_deletion_record.export_to_delete_template` · applies to Transaction Deletion Record, Company · confidence high

A System Manager with read permission downloads the list as a CSV with type, company field and child types, named after the company and date. An empty list is refused.

**Refused when**

- The list to delete is empty.
- The caller is not a System Manager or cannot read the record.

**Evidence** [transaction_deletion_record.py L1245–1250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1245-L1250) `export_to_delete_template`; [transaction_deletion_record.py L512–529](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L512-L529) `TransactionDeletionRecord.export_to_delete_template_method`

**Tests cited** `TestTransactionDeletionRecord.test_csv_export_import`

---

<a id="e-setup-440"></a>

### E-SETUP-440 · Uploaded import file checks

`validation` · trigger `api:erpnext.setup.doctype.transaction_deletion_record.transaction_deletion_record.process_import_template` · applies to Transaction Deletion Record, Company · confidence high

Import needs write permission on the record. The file address must be given without parent references, the file must exist, be attached to this very record, have a csv extension and be present on the server.

**Refused when**

- The file address is invalid.
- The file record is not found.
- The file belongs to another document.
- The file is not a CSV.
- The file is missing on the server.

**Evidence** [transaction_deletion_record.py L1258–1287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1258-L1287) `process_import_template`

---

<a id="e-setup-441"></a>

### E-SETUP-441 · Import rows skipped

`validation` · trigger `import of the list to delete` · applies to Transaction Deletion Record, Company · confidence high

The CSV must have a column `doctype_name`. Blank names are ignored. Protected, excluded, unknown, child table and virtual types are skipped and reported, as are rows naming a company field the type does not have.

**Refused when**

- The CSV lacks the doctype_name column.

**Evidence** [transaction_deletion_record.py L536–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L536-L581) `TransactionDeletionRecord.import_to_delete_template_method`

**Tests cited** `TestTransactionDeletionRecord.test_import_rejects_unknown_company_field`, `TestTransactionDeletionRecord.test_csv_import_tolerates_short_rows`

---

<a id="e-setup-442"></a>

### E-SETUP-442 · Import company field choice and replacement of the list

`defaulting` · trigger `import of the list to delete` · applies to Transaction Deletion Record, Company · confidence high

A valid company field from the file is used; otherwise the field `company` if present, else the first company link, else none. The existing list is replaced and saved only when at least one row is valid. Skipped rows are summarised and counts of imported and skipped rows returned.

**Evidence** [transaction_deletion_record.py L582–624](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L582-L624) `TransactionDeletionRecord.import_to_delete_template_method`

**Tests cited** `TestTransactionDeletionRecord.test_csv_import_all_skipped_rows_preserves_existing_to_delete_list`, `TestTransactionDeletionRecord.test_custom_company_field_is_used_for_import`

---

<a id="e-setup-443"></a>

### E-SETUP-443 · Queuing a deletion task

`automation` · trigger `deletion job chain` · applies to Transaction Deletion Record, Company · confidence high

A known task is refused while a job of a later task is already queued. It runs at once when the record processes in a single transaction, and is otherwise queued on the long queue after commit.

**Refused when**

- A later task of this record is already running.

**Evidence** [transaction_deletion_record.py L628–646](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L628-L646) `TransactionDeletionRecord.enqueue_task`; [transaction_deletion_record.py L680–690](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L680-L690) `TransactionDeletionRecord.validate_running_task_for_doc`

---

<a id="e-setup-444"></a>

### E-SETUP-444 · Failure of a deletion task

`state` · trigger `deletion job execution` · applies to Transaction Deletion Record, Company · confidence high

If a task raises in single-transaction mode, the locks are released and the error propagates. Otherwise the transaction is rolled back, the traceback stored in the error log, the status set to Failed and the locks released.

**Evidence** [transaction_deletion_record.py L648–664](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L648-L664) `TransactionDeletionRecord.execute_task`

**Tests cited** `TestTransactionDeletionRecord.test_single_transaction_deletion_propagates_failure`

---

<a id="e-setup-445"></a>

### E-SETUP-445 · Tasks only run while the record is Running

`state` · trigger `every deletion task` · applies to Transaction Deletion Record, Company · confidence high

A deletion task may only proceed while the record status is Running.

**Refused when**

- The record is not Running.

**Evidence** [transaction_deletion_record.py L692–698](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L692-L698) `TransactionDeletionRecord.validate_doc_status`

---

<a id="e-setup-446"></a>

### E-SETUP-446 · Retrying a failed deletion

`state` · trigger `api:erpnext.setup.doctype.transaction_deletion_record.transaction_deletion_record.TransactionDeletionRecord.start_deletion_tasks (POST)` · applies to Transaction Deletion Record, Company · confidence high

With write permission, only a submitted record with status Failed can be restarted. The list is validated again, the submit conditions rechecked, the task flags reset and the chain started afresh.

**Refused when**

- The record is not a submitted Failed deletion.
- The caller lacks write permission.

**Evidence** [transaction_deletion_record.py L702–720](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L702-L720) `TransactionDeletionRecord.start_deletion_tasks`

**Tests cited** `TestTransactionDeletionRecord.test_retry_checks_saved_status`, `TestTransactionDeletionRecord.test_failed_deletion_can_be_retried`, `TestTransactionDeletionRecord.test_retry_revalidates_changed_company_fields`

---

<a id="e-setup-447"></a>

### E-SETUP-447 · Clearing notifications during deletion

`automation` · trigger `deletion job chain` · applies to Transaction Deletion Record, Company · confidence high

Notification counts are cleared once while the flag is Pending, then the summary table task is queued.

**Evidence** [transaction_deletion_record.py L666–671](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L666-L671) `TransactionDeletionRecord.delete_notifications`

---

<a id="e-setup-448"></a>

### E-SETUP-448 · Rebuilding stock balances after deletion

`calculation` · trigger `deletion job chain` · applies to Transaction Deletion Record, Bin · confidence high

If transaction deletion is not complete the chain is restarted instead. When a stock-related type is listed, each item and warehouse pair of the company's warehouses found in Bin or Stock Ledger Entry has its Bin values and reserved stock recalculated, and a Bin whose stored values are all zero is deleted; otherwise the step is marked Skipped.

**Evidence** [transaction_deletion_record.py L730–783](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L730-L783) `TransactionDeletionRecord.delete_bins`

**Tests cited** `TestTransactionDeletionRecord.test_full_deletion_clears_bin_values_after_removing_stock`, `TestTransactionDeletionRecord.test_rebuild_bins_preserves_and_releases_stock_reservations`, `TestTransactionDeletionRecord.test_previously_queued_bin_task_does_not_complete_before_transactions`

---

<a id="e-setup-449"></a>

### E-SETUP-449 · Completion of a deletion

`state` · trigger `after the bin step` · applies to Transaction Deletion Record, Company · confidence high

After the bin step the status becomes Completed, the error log is cleared and the locks are released.

**Evidence** [transaction_deletion_record.py L784–786](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L784-L786) `TransactionDeletionRecord.delete_bins`

---

<a id="e-setup-450"></a>

### E-SETUP-450 · Removing addresses and contacts of leads

`automation` · trigger `deletion job chain` · applies to Transaction Deletion Record, Lead, Address, Contact, Customer · confidence high

Only when Lead is on the list: for the company's leads, addresses and contacts are processed and the lead reference of customers from those leads is cleared. Otherwise the step is Skipped. The company value reset follows.

**Evidence** [transaction_deletion_record.py L790–806](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L790-L806) `TransactionDeletionRecord.delete_lead_addresses`

**Tests cited** `TestTransactionDeletionRecord.test_lead_contacts_preserve_other_company_links`

---

<a id="e-setup-451"></a>

### E-SETUP-451 · Shared lead records are preserved

`validation` · trigger `called-by:lead cleanup` · applies to Address, Contact, Lead · confidence high

An address or contact is deleted only if all its links are to leads being removed; records linked elsewhere survive. Deleted records also lose history, communications, comments, references, attachments links and child rows. Links to the removed leads are deleted in all cases.

**Evidence** [transaction_deletion_record.py L809–849](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L809-L849) `TransactionDeletionRecord.delete_lead_linked_records`

**Tests cited** `TestTransactionDeletionRecord.test_keeps_address_shared_with_other_company_lead`, `TestTransactionDeletionRecord.test_address_cleanup_does_not_remove_same_named_contact_links`

---

<a id="e-setup-452"></a>

### E-SETUP-452 · Company sales history reset

`automation` · trigger `deletion job chain` · applies to Transaction Deletion Record, Company · confidence high

If any of Sales Order, Sales Invoice, Quotation or Delivery Note is listed, the company's total monthly sales is set to 0 and the monthly sales history and annual transaction history are emptied; otherwise the step is Skipped.

**Evidence** [transaction_deletion_record.py L851–877](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L851-L877) `TransactionDeletionRecord.reset_company_values`

**Tests cited** `TestTransactionDeletionRecord.test_deletion_resets_company_transaction_history`

---

<a id="e-setup-453"></a>

### E-SETUP-453 · Building the processing summary

`state` · trigger `deletion job chain` · applies to Transaction Deletion Record, Company · confidence high

While Pending, the list to delete must not be empty. Each listed type with at least one matching document gets a summary row unless it is a child type; an existing row is set back to not done. The delete step is then queued.

**Refused when**

- The list to delete is empty.

**Evidence** [transaction_deletion_record.py L879–915](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L879-L915) `TransactionDeletionRecord.initialize_doctypes_to_be_deleted_table`; [transaction_deletion_record.py L1050–1056](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1050-L1056) `TransactionDeletionRecord.populate_doctypes_table`; [transaction_deletion_record.py L1027–1028](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1027-L1028) `TransactionDeletionRecord.get_all_child_doctypes`

**Tests cited** `TestTransactionDeletionRecord.test_retry_rechecks_completed_and_previously_empty_doctypes`

---

<a id="e-setup-454"></a>

### E-SETUP-454 · Protected types are refused again during deletion

`permission` · trigger `deletion job` · applies to Transaction Deletion Record, Company · confidence high

Before deleting, every unfinished summary type other than the record itself is checked against the protected list; a match is logged and stops the job.

**Refused when**

- A protected type appears in the summary.

**Evidence** [transaction_deletion_record.py L918–932](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L918-L932) `TransactionDeletionRecord.delete_company_transactions`

---

<a id="e-setup-455"></a>

### E-SETUP-455 · Batch deletion of company documents

`automation` · trigger `deletion job` · applies to Transaction Deletion Record, Company · confidence high

Each run takes, for every unfinished type, the next batch of documents (by name, filtered by the company field when stored), removes their history, communications, comments, references, attachment links and child rows, deletes the rows directly without document hooks, recalculates affected batches and adds to the processed count. A type with none left is marked done and its list row marked deleted.

**Evidence** [transaction_deletion_record.py L934–991](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L934-L991) `TransactionDeletionRecord.delete_company_transactions`; [transaction_deletion_record.py L1030–1031](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1030-L1031) `TransactionDeletionRecord.get_number_of_docs_linked_with_specified_company`; [transaction_deletion_record.py L1064–1065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1064-L1065) `TransactionDeletionRecord.delete_docs_linked_with_specified_company`

**Tests cited** `TestTransactionDeletionRecord.test_deletion_is_successful`, `TestTransactionDeletionRecord.test_intercompany_invoice_children_and_ledgers_survive`, `TestTransactionDeletionRecord.test_deletion_removes_ancillary_references_only_for_deleted_documents`

---

<a id="e-setup-456"></a>

### E-SETUP-456 · Continuing until all types are done

`state` · trigger `deletion job` · applies to Transaction Deletion Record, Company · confidence high

While any summary row is not done the delete task is queued again; then transaction deletion is marked Completed, the bin step set Pending and queued.

**Evidence** [transaction_deletion_record.py L993–1003](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L993-L1003) `TransactionDeletionRecord.delete_company_transactions`

---

<a id="e-setup-457"></a>

### E-SETUP-457 · Ignored types of a record and company fields

`data-model` · trigger `no caller found in the deletion flow` · applies to Transaction Deletion Record, Company · confidence medium

Helpers list all single and virtual types plus the record's excluded types, the company link fields of other types, the child types and the first company link field of a type.

**Evidence** [transaction_deletion_record.py L1005–1012](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1005-L1012) `TransactionDeletionRecord.get_doctypes_to_be_ignored_list`; [transaction_deletion_record.py L1015–1025](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1015-L1025) `TransactionDeletionRecord.get_doctypes_with_company_field`; [transaction_deletion_record.py L1035–1039](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1035-L1039) `TransactionDeletionRecord.get_company_field`; [transaction_deletion_record.py L385–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L385-L390) `TransactionDeletionRecord._has_company_field`

---

<a id="e-setup-458"></a>

### E-SETUP-458 · Child rows removed with their parents

`automation` · trigger `called-by:deletion and lead cleanup` · applies to Transaction Deletion Record, Company · confidence high

Rows of every child table of a type that belong to the deleted documents are removed.

**Evidence** [transaction_deletion_record.py L1058–1062](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1058-L1062) `TransactionDeletionRecord.delete_child_tables`

---

<a id="e-setup-459"></a>

### E-SETUP-459 · Batches affected by ledger deletion

`calculation` · trigger `deletion job` · applies to Stock Ledger Entry, Serial and Batch Bundle, Batch · confidence high

For Stock Ledger Entry documents the batches named directly or through their bundles are collected; for Serial and Batch Bundle documents those in the bundles. Other types affect none.

**Evidence** [transaction_deletion_record.py L1069–1091](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1069-L1091) `TransactionDeletionRecord.get_affected_batches`

---

<a id="e-setup-460"></a>

### E-SETUP-460 · Recalculating batch quantity

`calculation` · trigger `deletion job` · applies to Batch, Stock Ledger Entry · confidence high

Each affected batch is set to the sum of actual quantity of non-cancelled ledger entries without a bundle plus the bundle entry quantities joined to non-cancelled ledger entries, 0 when none remain, without changing the modified time.

**Formula**

batch_qty = sum(sle.actual_qty, no bundle, not cancelled) + sum(bundle entry qty, sle not cancelled)

**Evidence** [transaction_deletion_record.py L1094–1125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1094-L1125) `TransactionDeletionRecord.recalculate_batch_quantities`

**Tests cited** `TestTransactionDeletionRecord.test_deletion_recalculates_shared_batch_quantity`, `TestTransactionDeletionRecord.test_partial_ledger_deletion_recalculates_disabled_shared_batch`

---

<a id="e-setup-461"></a>

### E-SETUP-461 · References removed for deleted documents

`automation` · trigger `deletion job` · applies to Transaction Deletion Record, Company · confidence high

To-dos, document shares, tags, follows, notification log entries, version history and comments of the deleted documents are removed, and their communications deleted in batches.

**Evidence** [transaction_deletion_record.py L1128–1135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1128-L1135) `TransactionDeletionRecord.delete_document_references`; [transaction_deletion_record.py L1138–1141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1138-L1141) `TransactionDeletionRecord.delete_version_log`; [transaction_deletion_record.py L1144–1154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1144-L1154) `TransactionDeletionRecord.delete_communications`; [transaction_deletion_record.py L1157–1161](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1157-L1161) `TransactionDeletionRecord.delete_comments`

---

<a id="e-setup-462"></a>

### E-SETUP-462 · Attachments are detached, not deleted

`automation` · trigger `deletion job` · applies to Transaction Deletion Record, File · confidence high

Files attached to deleted documents are detached and moved to a review folder under Home, and a note with the folder is added to the record.

**Evidence** [transaction_deletion_record.py L1164–1187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1164-L1187) `TransactionDeletionRecord.unlink_attachments`

**Tests cited** `TestTransactionDeletionRecord.test_detached_attachments_have_a_review_folder_and_shared_files_survive`

---

<a id="e-setup-463"></a>

### E-SETUP-463 · Standard exclusions from deletion

`data-model` · trigger `api:erpnext.setup.doctype.transaction_deletion_record.transaction_deletion_record.get_doctypes_to_be_ignored` · applies to Transaction Deletion Record, Account, Cost Center, Warehouse, Customer, Supplier, Employee · confidence high

Master and configuration types are excluded by default, among them accounts, cost centres, warehouses, bins, budgets, parties, employees, tax templates, company, bank accounts, pricing and shipping rules, projects, BOMs and vehicles. Apps may add types through the hook `company_data_to_be_ignored`.

**Evidence** [transaction_deletion_record.py L1191–1241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1191-L1241) `get_doctypes_to_be_ignored`

**Tests cited** `TestTransactionDeletionRecord.test_configuration_and_submitted_cost_center_allocation_survive`, `TestTransactionDeletionRecord.test_company_project_survives_transaction_deletion`

---

<a id="e-setup-464"></a>

### E-SETUP-464 · Company deletion guard while a deletion runs

`validation` · trigger `api:erpnext.setup.doctype.transaction_deletion_record.transaction_deletion_record.is_deletion_doc_running` · applies to Transaction Deletion Record, Company · confidence high

If any submitted deletion, for any company, is Queued or Running, the call raises; the company argument is ignored.

**Refused when**

- A deletion is already in progress.

**Evidence** [transaction_deletion_record.py L1292–1311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L1292-L1311) `is_deletion_doc_running`; [company.py L1215–1220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1215-L1220) `create_transaction_deletion_request`

---

<a id="e-setup-465"></a>

### E-SETUP-465 · Disabled units of measure cannot be used

`validation` · trigger `called-by:quantity validation on transactions and Item validation` · applies to UOM, Item · confidence high

The non-empty units used by a document are refused if any of them is not enabled.

**Refused when**

- A used unit of measure is disabled.

**Evidence** [uom.py L10–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom/uom.py#L10-L17) `validate_uoms_are_enabled`; [transaction_base.py L786–786](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L786-L786) `validate_uom_is_integer`

---

<a id="e-setup-466"></a>

### E-SETUP-466 · Merging units is refused when an item uses both

`validation` · trigger `before_rename with merge` · applies to UOM, Item · confidence high

Merging one unit of measure into another is refused if any item has conversion rows for both.

**Refused when**

- An item uses both units.

**Evidence** [uom.py L38–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom/uom.py#L38-L55) `UOM.before_rename`

**Tests cited** `TestUOM.test_merge_refuses_duplicate_item_conversion_uom`

---

<a id="e-setup-467"></a>

### E-SETUP-467 · Unit conversion factor checks

`validation` · trigger `validate` · applies to UOM Conversion Factor · confidence high

The value must be greater than zero, the two units must differ, and within a category there may be only one factor for a pair of units in either direction.

**Refused when**

- The value is not positive.
- Source and target unit are the same.
- A factor for this pair already exists.

**Evidence** [uom_conversion_factor.py L26–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom_conversion_factor/uom_conversion_factor.py#L26-L47) `UOMConversionFactor.validate`

**Tests cited** `TestUOMConversionFactor.test_rejects_non_positive_value`, `TestUOMConversionFactor.test_rejects_direct_and_inverse_duplicates`

---

<a id="e-setup-468"></a>

### E-SETUP-468 · Vehicle date checks

`validation` · trigger `validate` · applies to Vehicle · confidence high

When both insurance dates are filled the start may not be after the end. The last carbon check date may not be in the future.

**Refused when**

- The insurance start date is after the end date.
- The carbon check date is in the future.

**Evidence** [vehicle.py L42–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/vehicle/vehicle.py#L42-L46) `Vehicle.validate`

**Tests cited** `TestVehicle.test_incomplete_insurance_dates_are_valid`

---

<a id="e-setup-469"></a>

### E-SETUP-469 · Vehicle dashboard links

`data-model` · trigger `client: vehicle dashboard` · applies to Vehicle, Delivery Trip, Vehicle Log · confidence high

The dashboard links Delivery Trips through their vehicle field, and also Vehicle Log by licence plate when that type is installed.

**Evidence** [vehicle_dashboard.py L7–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/vehicle/vehicle_dashboard.py#L7-L16) `get_data`

**Tests cited** `TestVehicle.test_dashboard_excludes_vehicle_log_without_doctype`

---

<a id="e-setup-470"></a>

### E-SETUP-470 · Post-installation setup sequence

`automation` · trigger `after_install hook` · applies to Role, Company · confidence high

Installation creates the Analytics role if missing, sets single-type defaults and repost types, adds custom fields and permissions, gives Administrator all roles, seeds success actions, delivery terms, role profiles, session default, navbar items, app name, portal roles, default operation, pegged currencies, print formats and letterheads, applies field visibility and commits.

**Evidence** [install.py L21–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L21-L46) `after_install`; [hooks.py L106–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L106-L106) `<module>`

---

<a id="e-setup-471"></a>

### E-SETUP-471 · Default manufacturing operation

`defaulting` · trigger `after_install` · applies to Operation · confidence high

An operation named Assembly is created if missing, without mandatory checks.

**Evidence** [install.py L49–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L49-L54) `make_default_operations`

---

<a id="e-setup-472"></a>

### E-SETUP-472 · Applying field defaults to settings records

`defaulting` · trigger `after_install` · applies to Accounts Settings, Print Settings, Buying Settings, Selling Settings, Stock Settings, Currency Exchange Settings · confidence high

For accounts, print, buying, selling and stock settings every field's declared default is written and saved, ignoring mandatory fields; a validation error skips that settings record. The exchange rate service is then set up.

**Evidence** [install.py L57–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L57-L80) `set_single_defaults`

---

<a id="e-setup-473"></a>

### E-SETUP-473 · Initial exchange rate provider and repost types

`defaulting` · trigger `after_install` · applies to Currency Exchange Settings, Accounts Settings · confidence high

The exchange rate provider is set to frankfurter.dev - v2, ignoring a validation error. Each type in the hook `repost_allowed_doctypes` (sales and purchase invoice, journal and payment entry, purchase receipt) is added to the allowed repost types.

**Evidence** [install.py L90–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L90-L96) `setup_currency_exchange`; [install.py L83–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L83-L87) `setup_repost_defaults`; [hooks.py L804–810](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L804-L810) `<module>`

---

<a id="e-setup-474"></a>

### E-SETUP-474 · Custom fields added at installation

`data-model` · trigger `after_install` · applies to Print Settings, UTM Campaign, Address, Contact, Email Account, Communication · confidence high

Print Settings gets compact item print (default on), unit after quantity and zero tax printing; UTM Campaign a CRM campaign link; Address a tax category and an own-company flag at permission level 1; Contact a billing flag; Email Account and Communication a company link, the latter read-only and fetched from the email account.

**Evidence** [install.py L99–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L99-L126) `create_print_setting_custom_fields`; [install.py L129–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L129-L142) `create_marketing_campaign_custom_fields`; [install.py L145–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L145-L174) `create_address_and_contact_custom_fields`; [install.py L202–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L202-L225) `create_custom_company_links`

---

<a id="e-setup-475"></a>

### E-SETUP-475 · Who may mark an address as the company's own

`permission` · trigger `after_install` · applies to Address · confidence high

Read access for Accounts Manager is granted first when appropriate, then System Manager and Accounts Manager receive level 1 write on Address.

**Evidence** [install.py L177–185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L177-L185) `setup_company_address_permissions`

---

<a id="e-setup-476"></a>

### E-SETUP-476 · Granting Accounts Manager read access to addresses

`permission` · trigger `called-by:company address permission setup` · applies to Address, Permission Log · confidence high

Nothing is done when the role does not exist, or when the site already has a rule for it on Address or the permission history shows one was changed or removed. Otherwise read is added without export.

**Evidence** [install.py L461–478](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L461-L478) `grant_address_read_to_accounts_manager`

---

<a id="e-setup-477"></a>

### E-SETUP-477 · Roles the site has changed or removed

`calculation` · trigger `called-by:address permission grant` · applies to Permission Log · confidence high

The permission history of custom rules for a type with status Updated or Removed is read, and the role is taken from either side of each change, or from the referenced rule when the change names none.

**Evidence** [install.py L481–511](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L481-L511) `get_changed_roles`

---

<a id="e-setup-478"></a>

### E-SETUP-478 · Seeded success actions

`defaulting` · trigger `after_install` · applies to Success Action · confidence high

A success action with its messages and next actions new, print and email is created for each listed type that has none.

**Evidence** [install.py L188–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L188-L192) `create_default_success_action`; [default_success_action.py L23–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/default_success_action.py#L23-L34) `get_default_success_action`

---

<a id="e-setup-479"></a>

### E-SETUP-479 · Session default, navbar, app name and portal roles

`defaulting` · trigger `after_install` · applies to Session Default Settings, Navbar Settings, System Settings, Role · confidence high

Company is added to the session defaults; documentation, forum, school and issue links are placed before the existing help menu items unless already present by label; the application name is set to ERPNext; and the roles Customer and Supplier lose desk access.

**Evidence** [install.py L228–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L228-L231) `add_company_to_session_defaults`; [install.py L234–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L234-L284) `add_standard_navbar_items`; [install.py L287–288](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L287-L288) `add_app_name`; [install.py L291–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L291-L294) `update_roles`

---

<a id="e-setup-480"></a>

### E-SETUP-480 · Default role profiles

`permission` · trigger `after_install` · applies to Role Profile, Role · confidence high

Profiles Inventory, Manufacturing, Accounts, Sales and Purchase are created with their role sets. An existing profile of the same name is made to match exactly: other roles are removed and missing ones added.

**Evidence** [install.py L297–318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L297-L318) `create_default_role_profiles`; [install.py L432–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L432-L458) `<module>`

---
