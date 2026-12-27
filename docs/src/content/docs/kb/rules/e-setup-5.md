---
title: "E-SETUP: rules 512 to 530"
description: "Rule catalogue for Company, masters, authorisation and setup, part 5 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 5 of 5 for [Company, masters, authorisation and setup](/kb/setup-crm/e-setup/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-setup-512"></a>

### E-SETUP-512 · Default role profiles

`permission` · trigger `after_install` · applies to Role Profile, Role · confidence high

Profiles Inventory, Manufacturing, Accounts, Sales and Purchase are created with their role sets. An existing profile of the same name is made to match exactly: other roles are removed and missing ones added. The sets are: Inventory has Stock User, Stock Manager and Item Manager; Manufacturing has Stock User, Manufacturing User and Manufacturing Manager; Accounts has Accounts User and Accounts Manager; Sales has Sales User, Stock User and Sales Manager; Purchase has Item Manager, Stock User, Purchase User and Purchase Manager.

**Evidence** [install.py L297–318](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L297-L318) `create_default_role_profiles`; [install.py L432–458](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L432-L458) `<module>`

---

<a id="e-setup-513"></a>

### E-SETUP-513 · Seeding pegged currencies

`defaulting` · trigger `after_install; patch update_pegged_currencies` · applies to Pegged Currencies, Currency · confidence high

If USD exists, pegs against USD are added for those of AED 3.6725, BHD 0.376, JOD 0.709, OMR 0.3845, QAR 3.64 and SAR 3.75 whose currency exists and is not yet listed.

**Evidence** [install.py L321–351](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L321-L351) `update_pegged_currencies`; [update_pegged_currencies.py L3–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/patches/v15_0/update_pegged_currencies.py#L3-L7) `<module>`

---

<a id="e-setup-514"></a>

### E-SETUP-514 · Default print formats and letterheads

`defaulting` · trigger `after_install` · applies to Print Format, Letter Head · confidence high

Sales Order, Sales Invoice, Delivery Note, Purchase Order, Purchase Invoice, POS Invoice, Quotation and Request for Quotation that have no default print format get the print format named after their type followed by Classic, when it exists. The letter heads Company Letterhead and Company Letterhead - Grey are created from bundled files if missing, the grey one as the default.

**Evidence** [install.py L354–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L354-L383) `set_default_print_formats`; [install.py L386–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L386-L406) `create_letter_head`; [install.py L355–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L355-L371) `set_default_print_formats`

---

<a id="e-setup-515"></a>

### E-SETUP-515 · Initial visibility of optional sections

`state` · trigger `after_install` · applies to Accounts Settings, Selling Settings · confidence high

Accounting dimension, discount, subscription and loyalty sections, and sales commission and campaign tracking sections, are hidden according to whether the matching setting is off.

**Evidence** [install.py L421–429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L421-L429) `toggle_hidden_fields`

---

<a id="e-setup-516"></a>

### E-SETUP-516 · Reactions to installing or removing other apps

`integration` · trigger `after_app_install, after_app_uninstall` · applies to Bank Transaction, Custom Field · confidence high

Installing the crm app removes allowed users of the CRM integration; removing it disables that synchronisation. Removing mint deletes the custom fields pointing to Mint Bank Transaction Rule, unless that type still exists.

**Evidence** [install.py L514–518](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L514-L518) `after_app_install`; [install.py L521–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L521-L531) `after_app_uninstall`; [install.py L534–542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/install.py#L534-L542) `delete_mint_rule_link_fields`

---

<a id="e-setup-517"></a>

### E-SETUP-517 · Pegged currency map

`data-model` · trigger `called-by:exchange rate lookup` · applies to Pegged Currencies · confidence high

Each pegged currency maps to the currency it is pegged against and its ratio from the Pegged Currencies record.

**Evidence** [utils.py L18–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L18-L32) `get_pegged_currencies`

---

<a id="e-setup-518"></a>

### E-SETUP-518 · Rate between two pegged currencies

`calculation` · trigger `called-by:get_exchange_rate` · applies to Pegged Currencies, Currency Exchange · confidence high

When both currencies are pegged to the same base the rate is the target ratio divided by the source ratio. With different bases it is that quotient multiplied by the rate between the bases, and no rate results if the base rate is unavailable.

**Formula**

rate = (1 / ratio of source) * [base rate] * ratio of target

**Evidence** [utils.py L39–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L39-L52) `get_pegged_rate`

---

<a id="e-setup-519"></a>

### E-SETUP-519 · Rate when only one side is pegged to the other

`calculation` · trigger `called-by:get_exchange_rate` · applies to Pegged Currencies · confidence medium

If the source currency is pegged to the target, the stored ratio is returned; if the target is pegged to the source, its reciprocal is returned; otherwise no rate. Ratios are stored as units of the pegged currency per base unit, so as coded both directions appear inverted compared with the two-pegged case.

**Open questions**

- The one-sided pegged branches return the reciprocal of the expected rate; not executed here. A test of quotation conversion shows ratios are units per base currency.

**Formula**

source pegged to target: ratio of source; target pegged to source: 1 / ratio of target

**Evidence** [utils.py L54–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L54-L63) `get_pegged_rate`

---

<a id="e-setup-520"></a>

### E-SETUP-520 · Latest stored exchange rate

`calculation` · trigger `called-by:get_exchange_rate` · applies to Currency Exchange · confidence high

The newest Currency Exchange record dated on or before the transaction date for the currency pair is used. When a checkpoint date is given, only records dated strictly after it count. For buying or selling only records flagged for that side are considered, and on equal dates a record for that side alone wins over one for both, then the higher name. With no matching record there is no result.

**Evidence** [utils.py L72–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L72-L97) `get_stored_exchange_rate`

---

<a id="e-setup-521"></a>

### E-SETUP-521 · Exchange rate request checks

`validation` · trigger `api:erpnext.setup.utils.get_exchange_rate` · applies to Currency, Currency Exchange · confidence high

Without both currencies nothing is returned. Each must be an existing currency, identical currencies give 1, and the transaction date (today if empty) must be a valid date.

**Refused when**

- A currency is invalid.
- The transaction date is invalid.

**Evidence** [utils.py L102–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L102-L115) `get_exchange_rate`

---

<a id="e-setup-522"></a>

### E-SETUP-522 · Stored direct and inverse rates come first

`calculation` · trigger `get_exchange_rate` · applies to Currency Exchange, Accounts Settings · confidence high

When stale rates are not allowed (`allow_stale` off; it is on by default), only records dated strictly after the transaction date minus `stale_days` days (default 1) are considered. A direct record is used first, even when its rate is zero; otherwise the reciprocal of a non-zero record for the opposite direction is used, with buying and selling swapped. If neither exists and the exchange service is disabled, the result is 0.

**Evidence** [utils.py L117–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L117-L137) `get_exchange_rate`; [accounts_settings.json L202–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L202-L215) `<module>`

---

<a id="e-setup-523"></a>

### E-SETUP-523 · Fetching a rate from the external provider

`integration` · trigger `get_exchange_rate` · applies to Currency Exchange Settings, Pegged Currencies · confidence high

When pegged rates are allowed, a pegged result is used if available. Otherwise a cached value for date and pair is used, or a system user fetches it from the configured service, pegged currencies being replaced by their base, with a timeout of 10 seconds by default. The value must be positive and finite and is cached for 6 hours (21600 seconds). An unsuccessful web response is also a lookup failure. The value cached under the date and currency pair is the provider's figure before any peg ratios are applied.

**Refused when**

- A non-system user needs a fetch from the external provider.
- The fetched value is a boolean (handled as a lookup failure).
- The fetched value is not a positive finite number (handled as a lookup failure).

**Evidence** [utils.py L139–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L139-L188) `get_exchange_rate`; [utils.py L179–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L179-L188) `get_exchange_rate`

---

<a id="e-setup-524"></a>

### E-SETUP-524 · Adjusting fetched rates for pegs and failure result

`calculation` · trigger `get_exchange_rate` · applies to Currency Exchange Settings, Pegged Currencies · confidence high

A fetched or cached base rate is multiplied by the target's ratio and divided by the source's ratio when those are pegged and pegged rates are allowed. A permission error is passed on; any other failure is logged, a message asks to create a Currency Exchange record, and 0 is returned.

**Refused when**

- The cached or fetched value is not a positive finite number (the lookup fails and 0 is returned).

**Formula**

rate = value * ratio of target / ratio of source

**Evidence** [utils.py L190–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L190-L210) `get_exchange_rate`

**Tests cited** `TestQuotation.test_make_quotation_qar_to_inr`

---

<a id="e-setup-525"></a>

### E-SETUP-525 · Placeholders in the provider address

`integration` · trigger `called-by:get_exchange_rate` · applies to Currency Exchange Settings · confidence high

The configured address, parameters and result keys may contain placeholders for transaction date, source and target currency, which are filled in.

**Evidence** [utils.py L213–218](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L213-L218) `format_ces_api`

---

<a id="e-setup-526"></a>

### E-SETUP-526 · Test support helpers

`automation` · trigger `test and setup utilities` · applies to Role, Selling Settings, Stock Settings · confidence high

For testing, Administrator receives any missing roles; the root customer group and territory become selling defaults, automatic price list insertion is switched off and serial and batch numbering enabled. Helpers also insert lists of records and return a text unchanged for translation marking. The two root groups are also stored as system defaults.

**Evidence** [utils.py L221–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L221-L223) `enable_all_roles_and_domains`; [utils.py L226–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L226-L235) `_enable_all_roles_for_admin`; [utils.py L238–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L238-L248) `set_defaults_for_tests`; [utils.py L251–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L251-L254) `insert_record`; [utils.py L263–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L263-L272) `identity`; [utils.py L244–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L244-L245) `set_defaults_for_tests`

---

<a id="e-setup-527"></a>

### E-SETUP-527 · Welcome email subject

`defaulting` · trigger `welcome_email hook` · applies to User, Company · confidence high

The welcome email title names the default company, or ERPNext when there is none.

**Evidence** [utils.py L257–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L257-L260) `welcome_email`; [hooks.py L100–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L100-L100) `<module>`

---

<a id="e-setup-528"></a>

### E-SETUP-528 · Empty tree parent defaults to the root

`defaulting` · trigger `validate` · applies to Customer Group, Supplier Group, Sales Person, Territory · confidence high

A tree record without a parent is placed under the root of its type, unless it is the root itself.

**Evidence** [utils.py L275–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L275-L282) `set_root_as_default_parent`

---

<a id="e-setup-529"></a>

### E-SETUP-529 · Confirmations before deleting company transactions on the company form

`permission` · trigger `client` · applies to Company, Transaction Deletion Record · confidence high

The company form first checks that no deletion is running, then asks the user to verify their password, then asks them to type the company name. A name that differs from the company's name stops the action with a message; only a matching name sends the request that creates and submits the deletion. These password and name confirmations are made by the form; the server method applies its own role and permission checks. The deletion request is created on the server only after these steps.

**Refused when**

- A deletion is already running.
- The typed name differs from the company name.

**Edge cases**

- If the request that creates the deletion record fails for any reason, the form reports it as a wrong password.

**Evidence** [company.js L209–240](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.js#L209-L240) `<module>`; [company.py L1210–1214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L1210-L1214) `create_transaction_deletion_request`; [company.js L209–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.js#L209-L256) `<module>`

---

<a id="e-setup-530"></a>

### E-SETUP-530 · Each digest is rendered as its recipient

`permission` · trigger `called-by:EmailDigest._send` · applies to Email Digest · confidence high

For each recipient the session is switched to that user. If the user may not receive the financial cards of this digest, nothing is sent; otherwise the content is rendered with that user's permissions. The original session and request values are restored in all cases. A non-empty message is emailed with a subject made of the frequency followed by the word Digest, referencing the digest and offering unsubscribe.

**Evidence** [email_digest.py L124–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L124-L144) `EmailDigest.send_to_recipient`

**Tests cited** `TestEmailDigest.test_send_renders_each_recipients_todos`, `TestEmailDigest.test_send_isolates_private_calendar_events`

---
