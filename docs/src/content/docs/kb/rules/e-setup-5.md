---
title: "E-SETUP: rules 481 to 496"
description: "Rule catalogue for Company, masters, authorisation and setup, part 5 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 5 of 5 for [Company, masters, authorisation and setup](/kb/setup-crm/e-setup/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-setup-481"></a>

### E-SETUP-481 · Seeding pegged currencies

`defaulting` · trigger `after_install` · applies to Pegged Currencies, Currency · confidence high

If USD exists, pegs against USD are added for those of AED 3.6725, BHD 0.376, JOD 0.709, OMR 0.3845, QAR 3.64 and SAR 3.75 whose currency exists and is not yet listed.

**Evidence** [install.py L321–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L321-L351) `update_pegged_currencies`

---

<a id="e-setup-482"></a>

### E-SETUP-482 · Default print formats and letterheads

`defaulting` · trigger `after_install` · applies to Print Format, Letter Head · confidence high

Sales and purchase documents without a default print format get the Classic format of their type when it exists. The two company letterheads are created if missing, the grey one as default.

**Evidence** [install.py L354–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L354-L383) `set_default_print_formats`; [install.py L386–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L386-L406) `create_letter_head`

---

<a id="e-setup-483"></a>

### E-SETUP-483 · Initial visibility of optional sections

`state` · trigger `after_install` · applies to Accounts Settings, Selling Settings · confidence high

Accounting dimension, discount, subscription and loyalty sections, and sales commission and campaign tracking sections, are hidden according to whether the matching setting is off.

**Evidence** [install.py L421–429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L421-L429) `toggle_hidden_fields`

---

<a id="e-setup-484"></a>

### E-SETUP-484 · Reactions to installing or removing other apps

`integration` · trigger `after_app_install, after_app_uninstall` · applies to Bank Transaction, Custom Field · confidence high

Installing the crm app removes allowed users of the CRM integration; removing it disables that synchronisation. Removing mint deletes the custom fields pointing to Mint Bank Transaction Rule, unless that type still exists.

**Evidence** [install.py L514–518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L514-L518) `after_app_install`; [install.py L521–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L521-L531) `after_app_uninstall`; [install.py L534–542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L534-L542) `delete_mint_rule_link_fields`

---

<a id="e-setup-485"></a>

### E-SETUP-485 · Pegged currency map

`data-model` · trigger `called-by:exchange rate lookup` · applies to Pegged Currencies · confidence high

Each pegged currency maps to the currency it is pegged against and its ratio from the Pegged Currencies record.

**Evidence** [utils.py L18–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L18-L32) `get_pegged_currencies`

---

<a id="e-setup-486"></a>

### E-SETUP-486 · Rate between two pegged currencies

`calculation` · trigger `called-by:get_exchange_rate` · applies to Pegged Currencies, Currency Exchange · confidence high

When both currencies are pegged to the same base the rate is the target ratio divided by the source ratio. With different bases it is that quotient multiplied by the rate between the bases, and no rate results if the base rate is unavailable.

**Formula**

rate = (1 / ratio of source) * [base rate] * ratio of target

**Evidence** [utils.py L39–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L39-L52) `get_pegged_rate`

---

<a id="e-setup-487"></a>

### E-SETUP-487 · Rate when only one side is pegged to the other

`calculation` · trigger `called-by:get_exchange_rate` · applies to Pegged Currencies · confidence medium

If the source currency is pegged to the target, the stored ratio is returned; if the target is pegged to the source, its reciprocal is returned; otherwise no rate. Ratios are stored as units of the pegged currency per base unit, so as coded both directions appear inverted compared with the two-pegged case.

**Open questions**

- The one-sided pegged branches return the reciprocal of the expected rate; not executed here. A test of quotation conversion shows ratios are units per base currency.

**Formula**

source pegged to target: ratio of source; target pegged to source: 1 / ratio of target

**Evidence** [utils.py L54–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L54-L63) `get_pegged_rate`

---

<a id="e-setup-488"></a>

### E-SETUP-488 · Latest stored exchange rate

`calculation` · trigger `called-by:get_exchange_rate` · applies to Currency Exchange · confidence high

The newest Currency Exchange record dated on or before the transaction date for the currency pair is used, newer than the staleness limit when one applies. For buying or selling only records flagged for that side are considered, and on equal dates a record for that side alone wins over one for both, then the higher name.

**Evidence** [utils.py L72–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L72-L97) `get_stored_exchange_rate`

---

<a id="e-setup-489"></a>

### E-SETUP-489 · Exchange rate request checks

`validation` · trigger `api:erpnext.setup.utils.get_exchange_rate` · applies to Currency, Currency Exchange · confidence high

Without both currencies nothing is returned. Each must be an existing currency, identical currencies give 1, and the transaction date (today if empty) must be a valid date.

**Refused when**

- A currency is invalid.
- The transaction date is invalid.

**Evidence** [utils.py L102–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L102-L115) `get_exchange_rate`

---

<a id="e-setup-490"></a>

### E-SETUP-490 · Stored direct and inverse rates come first

`calculation` · trigger `get_exchange_rate` · applies to Currency Exchange, Accounts Settings · confidence high

Unless stale rates are allowed, records older than `stale_days` before the date are ignored. A direct record is used first; else the reciprocal of a non-zero record for the opposite direction with buying and selling swapped. If the exchange service is disabled the result is then 0.

**Evidence** [utils.py L117–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L117-L137) `get_exchange_rate`

---

<a id="e-setup-491"></a>

### E-SETUP-491 · Fetching a rate from the external provider

`integration` · trigger `get_exchange_rate` · applies to Currency Exchange Settings, Pegged Currencies · confidence high

When pegged rates are allowed, a pegged result is used if available. Otherwise a cached value for date and pair is used, or a system user fetches it from the configured service, pegged currencies being replaced by their base, with a timeout of 10 seconds by default. The value must be positive and finite and is cached for 6 hours (21600 seconds).

**Refused when**

- A non-system user needs a fetch from the external provider.
- The fetched value is a boolean (handled as a lookup failure).
- The fetched value is not a positive finite number (handled as a lookup failure).

**Evidence** [utils.py L139–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L139-L188) `get_exchange_rate`

---

<a id="e-setup-492"></a>

### E-SETUP-492 · Adjusting fetched rates for pegs and failure result

`calculation` · trigger `get_exchange_rate` · applies to Currency Exchange Settings, Pegged Currencies · confidence high

A fetched or cached base rate is multiplied by the target's ratio and divided by the source's ratio when those are pegged and pegged rates are allowed. A permission error is passed on; any other failure is logged, a message asks to create a Currency Exchange record, and 0 is returned.

**Refused when**

- The cached or fetched value is not a positive finite number (the lookup fails and 0 is returned).

**Formula**

rate = value * ratio of target / ratio of source

**Evidence** [utils.py L190–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L190-L210) `get_exchange_rate`

**Tests cited** `TestQuotation.test_make_quotation_qar_to_inr`

---

<a id="e-setup-493"></a>

### E-SETUP-493 · Placeholders in the provider address

`integration` · trigger `called-by:get_exchange_rate` · applies to Currency Exchange Settings · confidence high

The configured address, parameters and result keys may contain placeholders for transaction date, source and target currency, which are filled in.

**Evidence** [utils.py L213–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L213-L218) `format_ces_api`

---

<a id="e-setup-494"></a>

### E-SETUP-494 · Test support helpers

`automation` · trigger `test and setup utilities` · applies to Role, Selling Settings, Stock Settings · confidence high

For testing, Administrator receives any missing roles; the root customer group and territory become selling defaults, automatic price list insertion is switched off and serial and batch numbering enabled. Helpers also insert lists of records and return a text unchanged for translation marking.

**Evidence** [utils.py L221–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L221-L223) `enable_all_roles_and_domains`; [utils.py L226–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L226-L235) `_enable_all_roles_for_admin`; [utils.py L238–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L238-L248) `set_defaults_for_tests`; [utils.py L251–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L251-L254) `insert_record`; [utils.py L263–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L263-L272) `identity`

---

<a id="e-setup-495"></a>

### E-SETUP-495 · Welcome email subject

`defaulting` · trigger `welcome_email hook` · applies to User, Company · confidence high

The welcome email title names the default company, or ERPNext when there is none.

**Evidence** [utils.py L257–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L257-L260) `welcome_email`; [hooks.py L100–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L100-L100) `<module>`

---

<a id="e-setup-496"></a>

### E-SETUP-496 · Empty tree parent defaults to the root

`defaulting` · trigger `validate` · applies to Customer Group, Supplier Group, Sales Person, Territory · confidence high

A tree record without a parent is placed under the root of its type, unless it is the root itself.

**Evidence** [utils.py L275–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L275-L282) `set_root_as_default_parent`

---
