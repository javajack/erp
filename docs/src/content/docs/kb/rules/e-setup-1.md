---
title: "E-SETUP: rules 001 to 120"
description: "Rule catalogue for Company, masters, authorisation and setup, part 1 of 5."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 5 for [Company, masters, authorisation and setup](/kb/setup-crm/e-setup/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-setup-001"></a>

### E-SETUP-001 · Authorization Control: record type and naming

`naming` · trigger `on-definition:Authorization Control` · applies to Authorization Control · confidence high

Authorization Control holds no fields and grants no role permissions; it exists only as a host for server logic that checks approval rules. Authorization Control is a single settings record, not submittable, no naming rule of its own, change tracking is not enabled.

**Evidence** [authorization_control.json L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.json#L10-L10) `<module>`; [authorization_control.json L15–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.json#L15-L15) `<module>`; [authorization_control.py L12–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_control/authorization_control.py#L12-L19) `AuthorizationControl`

---

<a id="e-setup-002"></a>

### E-SETUP-002 · Authorization Rule: record type and naming

`naming` · trigger `on-definition:Authorization Rule` · applies to Authorization Rule · confidence high

An Authorization Rule makes transactions above a limit require approval. Authorization Rule is a regular master or document, not submittable, named by the pattern HR-ARU-.#####, change tracking is not enabled, bulk import is allowed.

**Evidence** [authorization_rule.json L3–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_rule/authorization_rule.json#L3-L4) `<module>`; [authorization_rule.json L170–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_rule/authorization_rule.json#L170-L170) `<module>`; [authorization_rule.py L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_rule/authorization_rule.py#L11-L18) `AuthorizationRule`

---

<a id="e-setup-003"></a>

### E-SETUP-003 · Authorization Rule: role permissions

`permission` · trigger `on-access:Authorization Rule` · applies to Authorization Rule · confidence high

Permissions on Authorization Rule by role (anything not listed is refused to that role). System Manager: read, write, create, delete, share, report, print, email.

**Evidence** [authorization_rule.json L174–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_rule/authorization_rule.json#L174-L184) `<module>`; [authorization_rule.py L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_rule/authorization_rule.py#L11-L18) `AuthorizationRule`

---

<a id="e-setup-004"></a>

### E-SETUP-004 · Authorization Rule: what the rule tests

`data-model` · trigger `on-definition:Authorization Rule` · applies to Authorization Rule · confidence high

These fields define the transaction type, the measure compared and the threshold. Fields: `transaction` (Select; choices Sales Order, Purchase Order, Quotation, Delivery Note, Sales Invoice, Purchase Invoice, Purchase Receipt or blank; mandatory); `based_on` (Select; choices Grand Total, Average Discount, Customerwise Discount, Itemwise Discount, Item Group wise Discount, Not Applicable or blank; mandatory); `customer_or_item` (Select; choices Customer, Item, Item Group; read-only; hidden); `master_name` (Dynamic Link; target type taken from customer_or_item); `company` (Link to Company); `value` (Float).

**Evidence** [authorization_rule.json L32–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_rule/authorization_rule.json#L32-L70) `<module>`; [authorization_rule.json L75–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_rule/authorization_rule.json#L75-L84) `<module>`; [authorization_rule.json L89–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_rule/authorization_rule.json#L89-L95) `<module>`; [authorization_rule.py L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_rule/authorization_rule.py#L11-L18) `AuthorizationRule`

---

<a id="e-setup-005"></a>

### E-SETUP-005 · Authorization Rule: who is limited and who approves

`data-model` · trigger `on-definition:Authorization Rule` · applies to Authorization Rule · confidence high

These fields name the restricted role or user and the role or user who may approve. Fields: `system_role` (Link to Role); `system_user` (Link to User); `approving_role` (Link to Role); `approving_user` (Link to User); `to_emp` (Link to Employee; not filtered by user permissions); `to_designation` (Link to Designation).

**Evidence** [authorization_rule.json L100–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_rule/authorization_rule.json#L100-L118) `<module>`; [authorization_rule.json L123–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_rule/authorization_rule.json#L123-L138) `<module>`; [authorization_rule.json L143–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_rule/authorization_rule.json#L143-L150) `<module>`; [authorization_rule.json L155–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_rule/authorization_rule.json#L155-L162) `<module>`; [authorization_rule.py L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/authorization_rule/authorization_rule.py#L11-L18) `AuthorizationRule`

---

<a id="e-setup-006"></a>

### E-SETUP-006 · Branch: record type and naming

`naming` · trigger `on-definition:Branch` · applies to Branch · confidence high

A Branch is a location label of a company. Branch is a regular master or document, not submittable, named by the value of branch, change tracking is not enabled, records may be renamed, bulk import is allowed, quick entry form is offered.

**Evidence** [branch.json L3–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/branch/branch.json#L3-L5) `<module>`; [branch.json L33–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/branch/branch.json#L33-L33) `<module>`; [branch.json L59–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/branch/branch.json#L59-L59) `<module>`; [branch.py L8–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/branch/branch.py#L8-L15) `Branch`

---

<a id="e-setup-007"></a>

### E-SETUP-007 · Branch: role permissions

`permission` · trigger `on-access:Branch` · applies to Branch · confidence high

Permissions on Branch by role (anything not listed is refused to that role). HR User: read, write, create, delete, share, report, print, email. HR Manager: read, write, create, delete, share, report, print, email.

**Evidence** [branch.json L36–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/branch/branch.json#L36-L57) `<module>`; [branch.py L8–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/branch/branch.py#L8-L15) `Branch`

---

<a id="e-setup-008"></a>

### E-SETUP-008 · Branch: branch name

`data-model` · trigger `on-definition:Branch` · applies to Branch · confidence high

The branch record holds only its name; it has no company field. Fields: `branch` (Data; mandatory; unique).

**Evidence** [branch.json L16–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/branch/branch.json#L16-L25) `<module>`; [branch.py L8–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/branch/branch.py#L8-L15) `Branch`

---

<a id="e-setup-009"></a>

### E-SETUP-009 · Brand: record type and naming

`naming` · trigger `on-definition:Brand` · applies to Brand · confidence high

A Brand groups items. Brand is a regular master or document, not submittable, named by the value of brand, change tracking is not enabled, records may be renamed, bulk import is allowed, quick entry form is offered.

**Evidence** [brand.json L3–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/brand/brand.json#L3-L5) `<module>`; [brand.json L65–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/brand/brand.json#L65-L65) `<module>`; [brand.json L115–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/brand/brand.json#L115-L115) `<module>`; [brand.py L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/brand/brand.py#L11-L18) `Brand`

---

<a id="e-setup-010"></a>

### E-SETUP-010 · Brand: role permissions

`permission` · trigger `on-access:Brand` · applies to Brand · confidence high

Permissions on Brand by role (anything not listed is refused to that role). Item Manager: read, write, create, delete, import, export, share, report, print, email. Stock User: read, report, print, email. Sales User: read, report, print, email. Purchase User: read, report, print, email. Accounts User: read, report, print, email. Website Manager: select.

**Evidence** [brand.json L69–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/brand/brand.json#L69-L113) `<module>`; [brand.py L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/brand/brand.py#L11-L18) `Brand`

---

<a id="e-setup-011"></a>

### E-SETUP-011 · Brand: brand data and per-company defaults

`data-model` · trigger `on-definition:Brand` · applies to Brand · confidence high

A brand has a name, description, image and rows of per-company item defaults. Fields: `brand` (Data; mandatory; unique); `description` (Text); `brand_defaults` (Table to Item Default); `image` (Attach Image; hidden).

**Evidence** [brand.json L20–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/brand/brand.json#L20-L39) `<module>`; [brand.json L45–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/brand/brand.json#L45-L56) `<module>`; [brand.py L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/brand/brand.py#L11-L18) `Brand`

---

<a id="e-setup-012"></a>

### E-SETUP-012 · Currency Exchange: record type and naming

`naming` · trigger `on-definition:Currency Exchange` · applies to Currency Exchange · confidence high

A Currency Exchange record stores the conversion rate between two currencies on a date. Currency Exchange is a regular master or document, not submittable, no naming rule declared, change tracking is not enabled, bulk import is allowed, quick entry form is offered.

**Evidence** [currency_exchange.json L4–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/currency_exchange/currency_exchange.json#L4-L5) `<module>`; [currency_exchange.json L246–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/currency_exchange/currency_exchange.json#L246-L249) `<module>`; [currency_exchange.json L254–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/currency_exchange/currency_exchange.json#L254-L254) `<module>`; [currency_exchange.json L334–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/currency_exchange/currency_exchange.json#L334-L335) `<module>`; [currency_exchange.json L341–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/currency_exchange/currency_exchange.json#L341-L341) `<module>`; [currency_exchange.py L12–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/currency_exchange/currency_exchange.py#L12-L19) `CurrencyExchange`

---

<a id="e-setup-013"></a>

### E-SETUP-013 · Currency Exchange: role permissions

`permission` · trigger `on-access:Currency Exchange` · applies to Currency Exchange · confidence high

Permissions on Currency Exchange by role (anything not listed is refused to that role). Accounts Manager: read, write, create, delete, share, report, print, email. Accounts User: read, report, print, email. Sales User: read, report, print, email. Purchase User: read, report, print, email.

**Evidence** [currency_exchange.json L257–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/currency_exchange/currency_exchange.json#L257-L332) `<module>`; [currency_exchange.py L12–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/currency_exchange/currency_exchange.py#L12-L19) `CurrencyExchange`

---

<a id="e-setup-014"></a>

### E-SETUP-014 · Currency Exchange: rate fields

`data-model` · trigger `on-definition:Currency Exchange` · applies to Currency Exchange · confidence high

A rate applies to buying, selling or both according to two flags. Fields: `date` (Date; mandatory; cannot be changed after first save); `from_currency` (Link to Currency; mandatory; cannot be changed after first save); `to_currency` (Link to Currency; mandatory; cannot be changed after first save); `exchange_rate` (Float; mandatory; precision 9); `for_buying` (Check; default 1; cannot be changed after first save); `for_selling` (Check; default 1; cannot be changed after first save).

**Evidence** [currency_exchange.json L17–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/currency_exchange/currency_exchange.json#L17-L144) `<module>`; [currency_exchange.json L175–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/currency_exchange/currency_exchange.json#L175-L238) `<module>`; [currency_exchange.py L12–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/currency_exchange/currency_exchange.py#L12-L19) `CurrencyExchange`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-setup-015"></a>

### E-SETUP-015 · Customer Group: record type and naming

`naming` · trigger `on-definition:Customer Group` · applies to Customer Group · confidence high

Customer groups form a hierarchy used for pricing and reporting. Customer Group is a regular master or document, a tree linked through parent_customer_group, not submittable, named by the value of customer_group_name, change tracking is not enabled, records may be renamed, bulk import is allowed. The record type is marked for translation (`translated_doctype`), so its record names are treated as translatable text.

**Evidence** [customer_group.json L3–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.json#L3-L5) `<module>`; [customer_group.json L147–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.json#L147-L147) `<module>`; [customer_group.json L152–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.json#L152-L152) `<module>`; [customer_group.json L154–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.json#L154-L154) `<module>`; [customer_group.py L14–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.py#L14-L21) `CustomerGroup`; [customer_group.json L239–239](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.json#L239-L239) `<module>`

---

<a id="e-setup-016"></a>

### E-SETUP-016 · Customer Group: role permissions

`permission` · trigger `on-access:Customer Group` · applies to Customer Group · confidence high

Permissions on Customer Group by role (anything not listed is refused to that role). Sales Manager: read, report, print, email. Sales User: read, report, print, email. Sales Master Manager: read, write, create, delete, import, export, share, report, print, email. Sales Master Manager at permission level 1: read, write. Sales User at permission level 1: read. Sales Manager at permission level 1: read. Customer: select. Accounts User: read, share, report, print, email. Item Manager: select. Maintenance Manager: select. Maintenance User: select. Purchase Manager: select. Website Manager: select.

**Edge cases**

- The definition grants permission level 1 rows, but no field of this record type is assigned permission level 1, so those rows control nothing in the shipped definition.

**Evidence** [customer_group.json L157–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.json#L157-L231) `<module>`; [customer_group.py L14–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.py#L14-L21) `CustomerGroup`; [customer_group.json L28–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.json#L28-L144) `<module>`

---

<a id="e-setup-017"></a>

### E-SETUP-017 · Customer Group: hierarchy fields

`data-model` · trigger `on-definition:Customer Group` · applies to Customer Group · confidence high

Name, parent and group flag place a customer group in the tree. The note that only leaf nodes are used in transactions is a field description; the definition itself does not enforce it. Fields: `customer_group_name` (Data; mandatory; unique; not carried to copies); `parent_customer_group` (Link to Customer Group; not filtered by user permissions); `is_group` (Check; default 0); `lft` (Int; hidden; not carried to copies); `rgt` (Int; hidden; not carried to copies); `old_parent` (Link to Customer Group; hidden; not carried to copies; not filtered by user permissions).

**Evidence** [customer_group.json L29–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.json#L29-L63) `<module>`; [customer_group.json L83–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.json#L83-L119) `<module>`; [customer_group.py L14–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.py#L14-L21) `CustomerGroup`

---

<a id="e-setup-018"></a>

### E-SETUP-018 · Customer Group: commercial defaults

`data-model` · trigger `on-definition:Customer Group` · applies to Customer Group · confidence high

A group may carry a default price list, payment terms, receivable accounts per company and credit limits. Fields: `default_price_list` (Link to Price List; not filtered by user permissions); `payment_terms` (Link to Payment Terms Template); `accounts` (Table to Party Account; shown only when the record has been saved at least once); `credit_limits` (Table to Customer Credit Limit).

**Evidence** [customer_group.json L68–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.json#L68-L82) `<module>`; [customer_group.json L125–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.json#L125-L132) `<module>`; [customer_group.json L138–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.json#L138-L143) `<module>`; [customer_group.py L14–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/customer_group/customer_group.py#L14-L21) `CustomerGroup`

---

<a id="e-setup-019"></a>

### E-SETUP-019 · Department: record type and naming

`naming` · trigger `on-definition:Department` · applies to Department · confidence high

Departments form a hierarchy per company. Department is a regular master or document, a tree linked through parent_department, not submittable, no naming rule declared, change tracking is not enabled, records may be renamed, bulk import is allowed.

**Evidence** [department.json L3–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department.json#L3-L4) `<module>`; [department.json L95–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department.json#L95-L95) `<module>`; [department.json L100–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department.json#L100-L101) `<module>`; [department.py L14–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department.py#L14-L21) `Department`

---

<a id="e-setup-020"></a>

### E-SETUP-020 · Department: role permissions

`permission` · trigger `on-access:Department` · applies to Department · confidence high

Permissions on Department by role (anything not listed is refused to that role). HR User: read, write, create, delete, share, report, print, email. Academics User: read, write, create, delete, export, share, report, print, email. HR Manager: read, write, create, delete, import, export, share, report, print, email. Employee: select. Accounts User: select. Projects Manager: select. Projects User: select. Quality Manager: select.

**Evidence** [department.json L104–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department.json#L104-L159) `<module>`; [department.py L14–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department.py#L14-L21) `Department`

---

<a id="e-setup-021"></a>

### E-SETUP-021 · Department: fields

`data-model` · trigger `on-definition:Department` · applies to Department · confidence high

A department belongs to a company and may be disabled. Fields: `department_name` (Data; mandatory); `parent_department` (Link to Department; not filtered by user permissions); `company` (Link to Company; mandatory); `is_group` (Check; default 0); `disabled` (Check; default 0); `lft` (Int; read-only; hidden); `rgt` (Int; read-only; hidden); `old_parent` (Data; hidden; not filtered by user permissions).

**Evidence** [department.json L23–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department.json#L23-L87) `<module>`; [department.py L14–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/department/department.py#L14-L21) `Department`

---

<a id="e-setup-022"></a>

### E-SETUP-022 · Designation: record type and naming

`naming` · trigger `on-definition:Designation` · applies to Designation · confidence high

A Designation is a job title. Designation is a regular master or document, not submittable, named by the value of designation_name, change tracking is not enabled, records may be renamed, bulk import is allowed, quick entry form is offered. The record type is marked for translation (`translated_doctype`), so its record names are treated as translatable text.

**Evidence** [designation.json L3–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/designation/designation.json#L3-L5) `<module>`; [designation.json L39–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/designation/designation.json#L39-L39) `<module>`; [designation.json L69–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/designation/designation.json#L69-L69) `<module>`; [designation.py L8–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/designation/designation.py#L8-L15) `Designation`; [designation.json L75–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/designation/designation.json#L75-L75) `<module>`

---

<a id="e-setup-023"></a>

### E-SETUP-023 · Designation: role permissions

`permission` · trigger `on-access:Designation` · applies to Designation · confidence high

Permissions on Designation by role (anything not listed is refused to that role). HR User: read, write, create, share, report, print, email. Sales User: read. HR Manager: read, write, create, delete, share, report, print, email.

**Evidence** [designation.json L43–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/designation/designation.json#L43-L67) `<module>`; [designation.py L8–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/designation/designation.py#L8-L15) `Designation`

---

<a id="e-setup-024"></a>

### E-SETUP-024 · Designation: fields

`data-model` · trigger `on-definition:Designation` · applies to Designation · confidence high

A title and free description. Fields: `designation_name` (Data; mandatory; unique); `description` (Text).

**Evidence** [designation.json L17–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/designation/designation.json#L17-L31) `<module>`; [designation.py L8–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/designation/designation.py#L8-L15) `Designation`

---

<a id="e-setup-025"></a>

### E-SETUP-025 · Driver: record type and naming

`naming` · trigger `on-definition:Driver` · applies to Driver · confidence high

A Driver record identifies a person who drives delivery vehicles. Driver is a regular master or document, not submittable, named from a naming series, changes are tracked, records may be renamed, bulk import is allowed, quick entry form is offered. The record is displayed by its `full_name` (title field).

**Evidence** [driver.json L4–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/driver/driver.json#L4-L6) `<module>`; [driver.json L136–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/driver/driver.json#L136-L136) `<module>`; [driver.json L197–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/driver/driver.json#L197-L197) `<module>`; [driver.json L205–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/driver/driver.json#L205-L205) `<module>`; [driver.py L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/driver/driver.py#L11-L18) `Driver`; [driver.json L204–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/driver/driver.json#L204-L204) `<module>`

---

<a id="e-setup-026"></a>

### E-SETUP-026 · Driver: role permissions

`permission` · trigger `on-access:Driver` · applies to Driver · confidence high

Permissions on Driver by role (anything not listed is refused to that role). Fleet Manager: read, write, create, delete, export, share, report, print, email. Delivery User: read, report, print. Delivery Manager: read, write, export, share, report, print, email. System Manager: read, write, create, delete, export, share, report, print, email. Fulfillment User: select. Sales User: select. Stock Manager: select. Stock User: select.

**Evidence** [driver.json L140–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/driver/driver.json#L140-L195) `<module>`; [driver.py L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/driver/driver.py#L11-L18) `Driver`

---

<a id="e-setup-027"></a>

### E-SETUP-027 · Driver: identity and links

`data-model` · trigger `on-definition:Driver` · applies to Driver · confidence high

A driver may be internal (linked employee) or external (linked transporter supplier). Fields: `naming_series` (Select; choices HR-DRI-.YYYY.-); `full_name` (Data; mandatory); `status` (Select; choices Active, Suspended, Left; mandatory); `transporter` (Link to Supplier); `employee` (Link to Employee); `cell_number` (Data); `address` (Link to Address); `user` (Link to User; read-only when employee is set).

**Evidence** [driver.json L32–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/driver/driver.json#L32-L60) `<module>`; [driver.json L65–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/driver/driver.json#L65-L76) `<module>`; [driver.json L116–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/driver/driver.json#L116-L129) `<module>`; [driver.py L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/driver/driver.py#L11-L18) `Driver`

---

<a id="e-setup-028"></a>

### E-SETUP-028 · Driver: licence data

`data-model` · trigger `on-definition:Driver` · applies to Driver · confidence high

Licence number, validity dates and categories are stored; the definition does not itself refuse an expired licence. Fields: `license_number` (Data); `issuing_date` (Date); `expiry_date` (Date); `driving_license_category` (Table to Driving License Category).

**Evidence** [driver.json L82–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/driver/driver.json#L82-L86) `<module>`; [driver.json L91–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/driver/driver.json#L91-L95) `<module>`; [driver.json L100–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/driver/driver.json#L100-L104) `<module>`; [driver.json L110–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/driver/driver.json#L110-L115) `<module>`; [driver.py L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/driver/driver.py#L11-L18) `Driver`

---

<a id="e-setup-029"></a>

### E-SETUP-029 · Driving License Category: record type and naming

`naming` · trigger `on-definition:Driving License Category` · applies to Driving License Category · confidence high

A row describing one licence class held by a driver. Driving License Category is a child table, stored only as rows of a parent record, not submittable, no naming rule of its own, changes are tracked, quick entry form is offered.

**Evidence** [driving_license_category.json L39–39](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/driving_license_category/driving_license_category.json#L39-L39) `<module>`; [driving_license_category.json L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/driving_license_category/driving_license_category.json#L44-L44) `<module>`; [driving_license_category.json L47–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/driving_license_category/driving_license_category.json#L47-L47) `<module>`; [driving_license_category.json L51–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/driving_license_category/driving_license_category.json#L51-L51) `<module>`; [driving_license_category.py L8–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/driving_license_category/driving_license_category.py#L8-L15) `DrivingLicenseCategory`

---

<a id="e-setup-030"></a>

### E-SETUP-030 · Driving License Category: row fields

`data-model` · trigger `on-definition:Driving License Category` · applies to Driving License Category · confidence high

Each row records a class with description and validity dates. Fields: `class` (Data); `description` (Data); `issuing_date` (Date); `expiry_date` (Date).

**Evidence** [driving_license_category.json L14–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/driving_license_category/driving_license_category.json#L14-L37) `<module>`; [driving_license_category.py L8–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/driving_license_category/driving_license_category.py#L8-L15) `DrivingLicenseCategory`

---

<a id="e-setup-031"></a>

### E-SETUP-031 · Email Digest: record type and naming

`naming` · trigger `on-definition:Email Digest` · applies to Email Digest · confidence high

An Email Digest is a scheduled summary mail for a company. Email Digest is a regular master or document, not submittable, named by the user at creation, change tracking is not enabled.

**Evidence** [email_digest.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.json#L3-L3) `<module>`; [email_digest.json L317–317](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.json#L317-L317) `<module>`; [email_digest.py L33–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L33-L40) `EmailDigest`

---

<a id="e-setup-032"></a>

### E-SETUP-032 · Email Digest: role permissions

`permission` · trigger `on-access:Email Digest` · applies to Email Digest · confidence high

Permissions on Email Digest by role (anything not listed is refused to that role). System Manager: read, write, create, delete, share, report, print, email. System Manager at permission level 1: read.

**Evidence** [email_digest.json L320–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.json#L320-L335) `<module>`; [email_digest.py L33–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L33-L40) `EmailDigest`

---

<a id="e-setup-033"></a>

### E-SETUP-033 · Email Digest: schedule and audience

`data-model` · trigger `on-definition:Email Digest` · applies to Email Digest · confidence high

These fields control whether, how often and to whom a digest is sent. Fields: `enabled` (Check; default 0); `company` (Link to Company; mandatory); `frequency` (Select; choices Daily, Weekly, Monthly; mandatory); `next_send` (Data; read-only; shown only when enabled is set); `recipients` (Table MultiSelect to Email Digest Recipient; mandatory).

**Evidence** [email_digest.json L65–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.json#L65-L97) `<module>`; [email_digest.json L301–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.json#L301-L308) `<module>`; [email_digest.py L33–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L33-L40) `EmailDigest`

---

<a id="e-setup-034"></a>

### E-SETUP-034 · Email Digest: financial section switches

`data-model` · trigger `on-definition:Email Digest` · applies to Email Digest · confidence high

Each check box includes one financial block in the mail. Fields: `income` (Check; default 0); `expenses_booked` (Check; default 0); `income_year_to_date` (Check; default 0); `expense_year_to_date` (Check; default 0); `bank_balance` (Check; default 0); `credit_balance` (Check; default 0); `invoiced_amount` (Check; default 0); `payables` (Check; default 0); `sales_orders_to_bill` (Check; default 0); `purchase_orders_to_bill` (Check; default 0); `accounts_module` (Column Break; hidden).

**Evidence** [email_digest.json L107–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.json#L107-L136) `<module>`; [email_digest.json L142–165](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.json#L142-L165) `<module>`; [email_digest.json L171–182](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.json#L171-L182) `<module>`; [email_digest.py L33–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L33-L40) `EmailDigest`

---

<a id="e-setup-035"></a>

### E-SETUP-035 · Email Digest: operational section switches

`data-model` · trigger `on-definition:Email Digest` · applies to Email Digest · confidence high

Each check box includes one operational block in the mail. Fields: `sales_order` (Check; default 0); `purchase_order` (Check; default 0); `sales_orders_to_deliver` (Check; default 0); `purchase_orders_to_receive` (Check; default 0); `sales_invoice` (Check; default 0); `purchase_invoice` (Check; default 0); `new_quotations` (Check; default 0); `pending_quotations` (Check; default 0); `issue` (Check; default 0); `project` (Check; default 0); `purchase_orders_items_overdue` (Check; default 0).

**Evidence** [email_digest.json L192–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.json#L192-L227) `<module>`; [email_digest.json L232–261](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.json#L232-L261) `<module>`; [email_digest.py L33–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L33-L40) `EmailDigest`

---

<a id="e-setup-036"></a>

### E-SETUP-036 · Email Digest: other content switches

`data-model` · trigger `on-definition:Email Digest` · applies to Email Digest · confidence high

These include personal and general blocks. Fields: `tools` (Column Break); `calendar_events` (Check; default 0); `todo_list` (Check; default 0); `notifications` (Check; default 0); `add_quote` (Check; default 0).

**Evidence** [email_digest.json L267–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.json#L267-L289) `<module>`; [email_digest.json L295–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.json#L295-L300) `<module>`; [email_digest.py L33–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest/email_digest.py#L33-L40) `EmailDigest`

---

<a id="e-setup-037"></a>

### E-SETUP-037 · Email Digest Recipient: record type and naming

`naming` · trigger `on-definition:Email Digest Recipient` · applies to Email Digest Recipient · confidence high

A recipient row of an email digest. Email Digest Recipient is a child table, stored only as rows of a parent record, not submittable, no naming rule of its own, changes are tracked, quick entry form is offered.

**Evidence** [email_digest_recipient.json L21–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest_recipient/email_digest_recipient.json#L21-L21) `<module>`; [email_digest_recipient.json L26–26](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest_recipient/email_digest_recipient.json#L26-L26) `<module>`; [email_digest_recipient.json L29–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest_recipient/email_digest_recipient.json#L29-L29) `<module>`; [email_digest_recipient.json L33–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest_recipient/email_digest_recipient.json#L33-L33) `<module>`; [email_digest_recipient.py L9–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest_recipient/email_digest_recipient.py#L9-L16) `EmailDigestRecipient`

---

<a id="e-setup-038"></a>

### E-SETUP-038 · Email Digest Recipient: row fields

`data-model` · trigger `on-definition:Email Digest Recipient` · applies to Email Digest Recipient · confidence high

Each row names one user. Fields: `recipient` (Link to User; mandatory).

**Evidence** [email_digest_recipient.json L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest_recipient/email_digest_recipient.json#L11-L18) `<module>`; [email_digest_recipient.py L9–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/email_digest_recipient/email_digest_recipient.py#L9-L16) `EmailDigestRecipient`

---

<a id="e-setup-039"></a>

### E-SETUP-039 · Employee Education: record type and naming

`naming` · trigger `on-definition:Employee Education` · applies to Employee Education · confidence high

A row of an employee's education history. Employee Education is a child table, stored only as rows of a parent record, not submittable, no naming rule of its own, change tracking is not enabled.

**Evidence** [employee_education.json L69–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_education/employee_education.json#L69-L69) `<module>`; [employee_education.json L74–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_education/employee_education.json#L74-L74) `<module>`; [employee_education.py L8–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_education/employee_education.py#L8-L15) `EmployeeEducation`

---

<a id="e-setup-040"></a>

### E-SETUP-040 · Employee Education: row fields

`data-model` · trigger `on-definition:Employee Education` · applies to Employee Education · confidence high

Qualification details are free entries. Fields: `school_univ` (Small Text); `qualification` (Data); `level` (Select; choices Graduate, Post Graduate, Under Graduate); `year_of_passing` (Int); `class_per` (Data); `maj_opt_subj` (Text).

**Evidence** [employee_education.json L16–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_education/employee_education.json#L16-L66) `<module>`; [employee_education.py L8–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_education/employee_education.py#L8-L15) `EmployeeEducation`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-setup-041"></a>

### E-SETUP-041 · Employee External Work History: record type and naming

`naming` · trigger `on-definition:Employee External Work History` · applies to Employee External Work History · confidence high

A row of an employee's prior employment elsewhere. Employee External Work History is a child table, stored only as rows of a parent record, not submittable, no naming rule of its own, change tracking is not enabled.

**Evidence** [employee_external_work_history.json L67–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_external_work_history/employee_external_work_history.json#L67-L67) `<module>`; [employee_external_work_history.json L72–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_external_work_history/employee_external_work_history.json#L72-L72) `<module>`; [employee_external_work_history.py L8–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_external_work_history/employee_external_work_history.py#L8-L15) `EmployeeExternalWorkHistory`

---

<a id="e-setup-042"></a>

### E-SETUP-042 · Employee External Work History: row fields

`data-model` · trigger `on-definition:Employee External Work History` · applies to Employee External Work History · confidence high

Previous employer details are free entries. Fields: `company_name` (Data); `designation` (Data); `salary` (Currency; currency taken from default_currency); `address` (Small Text); `contact` (Data); `total_experience` (Data).

**Evidence** [employee_external_work_history.json L16–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_external_work_history/employee_external_work_history.json#L16-L64) `<module>`; [employee_external_work_history.py L8–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_external_work_history/employee_external_work_history.py#L8-L15) `EmployeeExternalWorkHistory`

---

<a id="e-setup-043"></a>

### E-SETUP-043 · Employee Group: record type and naming

`naming` · trigger `on-definition:Employee Group` · applies to Employee Group · confidence high

An Employee Group is a named list of employees. Employee Group is a regular master or document, not submittable, named by the value of employee_group_name, changes are tracked, quick entry form is offered.

**Evidence** [employee_group.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_group/employee_group.json#L3-L3) `<module>`; [employee_group.json L40–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_group/employee_group.json#L40-L40) `<module>`; [employee_group.json L72–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_group/employee_group.json#L72-L72) `<module>`; [employee_group.json L77–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_group/employee_group.json#L77-L77) `<module>`; [employee_group.py L10–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_group/employee_group.py#L10-L17) `EmployeeGroup`

---

<a id="e-setup-044"></a>

### E-SETUP-044 · Employee Group: role permissions

`permission` · trigger `on-access:Employee Group` · applies to Employee Group · confidence high

Permissions on Employee Group by role (anything not listed is refused to that role). System Manager: read, write, create, delete, export, share, report, print, email. HR Manager: read, write, create, delete, share, report, print, email. HR User: read, write.

**Evidence** [employee_group.json L43–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_group/employee_group.json#L43-L70) `<module>`; [employee_group.py L10–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_group/employee_group.py#L10-L17) `EmployeeGroup`

---

<a id="e-setup-045"></a>

### E-SETUP-045 · Employee Group: fields

`data-model` · trigger `on-definition:Employee Group` · applies to Employee Group · confidence high

A group has a unique name and member rows. Fields: `employee_group_name` (Data; mandatory; unique); `employee_list` (Table to Employee Group Table).

**Evidence** [employee_group.json L15–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_group/employee_group.json#L15-L22) `<module>`; [employee_group.json L28–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_group/employee_group.json#L28-L33) `<module>`; [employee_group.py L10–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_group/employee_group.py#L10-L17) `EmployeeGroup`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-setup-046"></a>

### E-SETUP-046 · Employee Group Table: record type and naming

`naming` · trigger `on-definition:Employee Group Table` · applies to Employee Group Table · confidence high

A member row of an employee group. Employee Group Table is a child table, stored only as rows of a parent record, not submittable, no naming rule of its own, changes are tracked, quick entry form is offered.

**Evidence** [employee_group_table.json L36–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_group_table/employee_group_table.json#L36-L36) `<module>`; [employee_group_table.json L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_group_table/employee_group_table.json#L41-L41) `<module>`; [employee_group_table.json L44–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_group_table/employee_group_table.json#L44-L44) `<module>`; [employee_group_table.json L48–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_group_table/employee_group_table.json#L48-L48) `<module>`; [employee_group_table.py L8–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_group_table/employee_group_table.py#L8-L15) `EmployeeGroupTable`

---

<a id="e-setup-047"></a>

### E-SETUP-047 · Employee Group Table: row fields

`data-model` · trigger `on-definition:Employee Group Table` · applies to Employee Group Table · confidence high

Name and user are copied from the chosen employee. Fields: `employee` (Link to Employee); `employee_name` (Data; copied from employee.employee_name); `user_id` (Data; read-only; copied from employee.user_id).

**Evidence** [employee_group_table.json L13–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_group_table/employee_group_table.json#L13-L34) `<module>`; [employee_group_table.py L8–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_group_table/employee_group_table.py#L8-L15) `EmployeeGroupTable`

---

<a id="e-setup-048"></a>

### E-SETUP-048 · Employee Internal Work History: record type and naming

`naming` · trigger `on-definition:Employee Internal Work History` · applies to Employee Internal Work History · confidence high

A row of an employee's posting history within the company. Employee Internal Work History is a child table, stored only as rows of a parent record, not submittable, no naming rule of its own, change tracking is not enabled.

**Evidence** [employee_internal_work_history.json L60–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_internal_work_history/employee_internal_work_history.json#L60-L60) `<module>`; [employee_internal_work_history.json L65–65](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_internal_work_history/employee_internal_work_history.json#L65-L65) `<module>`; [employee_internal_work_history.py L8–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_internal_work_history/employee_internal_work_history.py#L8-L15) `EmployeeInternalWorkHistory`

---

<a id="e-setup-049"></a>

### E-SETUP-049 · Employee Internal Work History: row fields

`data-model` · trigger `on-definition:Employee Internal Work History` · applies to Employee Internal Work History · confidence high

Each row records a past or current posting. Fields: `branch` (Link to Branch); `department` (Link to Department); `designation` (Link to Designation); `from_date` (Date); `to_date` (Date).

**Evidence** [employee_internal_work_history.json L15–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_internal_work_history/employee_internal_work_history.json#L15-L57) `<module>`; [employee_internal_work_history.py L8–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/employee_internal_work_history/employee_internal_work_history.py#L8-L15) `EmployeeInternalWorkHistory`

---

<a id="e-setup-050"></a>

### E-SETUP-050 · Global Defaults: record type and naming

`naming` · trigger `on-definition:Global Defaults` · applies to Global Defaults · confidence high

Global Defaults holds site-wide defaults applied to new documents and display. Global Defaults is a single settings record, not submittable, no naming rule of its own, change tracking is not enabled, not offered for manual creation from link fields, marked read-only for list creation.

**Evidence** [global_defaults.json L107–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/global_defaults/global_defaults.json#L107-L108) `<module>`; [global_defaults.json L113–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/global_defaults/global_defaults.json#L113-L113) `<module>`; [global_defaults.json L124–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/global_defaults/global_defaults.json#L124-L124) `<module>`; [global_defaults.py L26–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/global_defaults/global_defaults.py#L26-L33) `GlobalDefaults`

---

<a id="e-setup-051"></a>

### E-SETUP-051 · Global Defaults: role permissions

`permission` · trigger `on-access:Global Defaults` · applies to Global Defaults · confidence high

Permissions on Global Defaults by role (anything not listed is refused to that role). System Manager: read, write, create, share.

**Evidence** [global_defaults.json L116–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/global_defaults/global_defaults.json#L116-L122) `<module>`; [global_defaults.py L26–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/global_defaults/global_defaults.py#L26-L33) `GlobalDefaults`

---

<a id="e-setup-052"></a>

### E-SETUP-052 · Global Defaults: company, currency and display settings

`data-model` · trigger `on-definition:Global Defaults` · applies to Global Defaults · confidence high

These settings provide the default company, country, currency and distance unit and hide rounded totals, words and symbols. Fields: `default_company` (Link to Company; not filtered by user permissions); `country` (Link to Country); `default_distance_unit` (Link to UOM); `default_currency` (Link to Currency; mandatory; default INR; not filtered by user permissions); `hide_currency_symbol` (Select; choices No, Yes or blank); `disable_rounded_total` (Check; default 0); `disable_in_words` (Check; default 0).

**Evidence** [global_defaults.json L22–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/global_defaults/global_defaults.json#L22-L40) `<module>`; [global_defaults.json L45–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/global_defaults/global_defaults.json#L45-L78) `<module>`; [global_defaults.py L26–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/global_defaults/global_defaults.py#L26-L33) `GlobalDefaults`

---

<a id="e-setup-053"></a>

### E-SETUP-053 · Global Defaults: demo, search index and naming settings

`data-model` · trigger `on-definition:Global Defaults` · applies to Global Defaults · confidence high

These settings record the demo company, switch on a file-based item search index, and choose posting time over creation time when naming documents. Fields: `demo_company` (Link to Company; read-only; hidden); `enable_item_search_index` (Check; default 0); `use_posting_datetime_for_naming_documents` (Check; default 0).

**Evidence** [global_defaults.json L79–101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/global_defaults/global_defaults.json#L79-L101) `<module>`; [global_defaults.py L26–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/global_defaults/global_defaults.py#L26-L33) `GlobalDefaults`

---

<a id="e-setup-054"></a>

### E-SETUP-054 · Holiday: record type and naming

`naming` · trigger `on-definition:Holiday` · applies to Holiday · confidence high

A holiday row of a holiday list. Holiday is a child table, stored only as rows of a parent record, not submittable, no naming rule of its own, change tracking is not enabled.

**Evidence** [holiday.json L63–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday/holiday.json#L63-L63) `<module>`; [holiday.json L68–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday/holiday.json#L68-L68) `<module>`; [holiday.py L8–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday/holiday.py#L8-L15) `Holiday`

---

<a id="e-setup-055"></a>

### E-SETUP-055 · Holiday: row fields

`data-model` · trigger `on-definition:Holiday` · applies to Holiday · confidence high

Each row is one date with a description and flags. Fields: `holiday_date` (Date; mandatory); `description` (Text Editor; mandatory); `weekly_off` (Check; default 0); `is_half_day` (Check; default 0).

**Evidence** [holiday.json L17–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday/holiday.json#L17-L43) `<module>`; [holiday.json L52–60](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday/holiday.json#L52-L60) `<module>`; [holiday.py L8–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday/holiday.py#L8-L15) `Holiday`

---

<a id="e-setup-056"></a>

### E-SETUP-056 · Holiday List: record type and naming

`naming` · trigger `on-definition:Holiday List` · applies to Holiday List · confidence high

A Holiday List collects weekly offs and public holidays for a date range. Holiday List is a regular master or document, not submittable, named by the value of holiday_list_name, change tracking is not enabled, records may be renamed, bulk import is allowed.

**Evidence** [holiday_list.json L3–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.json#L3-L5) `<module>`; [holiday_list.json L162–162](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.json#L162-L162) `<module>`; [holiday_list.py L14–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L14-L21) `OverlapError`

---

<a id="e-setup-057"></a>

### E-SETUP-057 · Holiday List: role permissions

`permission` · trigger `on-access:Holiday List` · applies to Holiday List · confidence high

Permissions on Holiday List by role (anything not listed is refused to that role). HR Manager: read, write, create, delete, share, report, print, email. HR User: select. Accounts Manager: select. Manufacturing User: select. Projects Manager: select. Projects User: select. Sales Manager: select.

**Evidence** [holiday_list.json L166–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.json#L166-L200) `<module>`; [holiday_list.py L14–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L14-L21) `OverlapError`

---

<a id="e-setup-058"></a>

### E-SETUP-058 · Holiday List: period and totals

`data-model` · trigger `on-definition:Holiday List` · applies to Holiday List · confidence high

A list has a unique name, a date range and a computed number of holidays. Fields: `holiday_list_name` (Data; mandatory; unique); `from_date` (Date; mandatory); `to_date` (Date; mandatory); `total_holidays` (Float; read-only; precision 1); `holidays` (Table to Holiday); `color` (Color).

**Evidence** [holiday_list.json L34–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.json#L34-L56) `<module>`; [holiday_list.json L61–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.json#L61-L68) `<module>`; [holiday_list.json L97–104](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.json#L97-L104) `<module>`; [holiday_list.json L115–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.json#L115-L120) `<module>`; [holiday_list.py L14–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L14-L21) `OverlapError`

---

<a id="e-setup-059"></a>

### E-SETUP-059 · Holiday List: bulk generation controls

`data-model` · trigger `on-definition:Holiday List` · applies to Holiday List · confidence high

These fields and buttons generate weekly offs and local holidays into the table or clear it. Fields: `weekly_off` (Select; choices Sunday, Monday, Tuesday, Wednesday, Thursday, Friday, Saturday or blank; not carried to copies); `get_weekly_off_dates` (Button); `country` (Autocomplete); `subdivision` (Autocomplete; shown only when a country is chosen); `get_local_holidays` (Button); `is_half_day` (Check; default 0); `clear_table` (Button); `add_weekly_holidays` (Section Break; shown only when both from_date and to_date are filled); `add_local_holidays` (Section Break; shown only when both from_date and to_date are filled); `holidays_section` (Section Break).

**Evidence** [holiday_list.json L69–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.json#L69-L96) `<module>`; [holiday_list.json L105–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.json#L105-L110) `<module>`; [holiday_list.json L121–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.json#L121-L144) `<module>`; [holiday_list.json L149–154](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.json#L149-L154) `<module>`; [holiday_list.py L14–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/holiday_list/holiday_list.py#L14-L21) `OverlapError`

---

<a id="e-setup-060"></a>

### E-SETUP-060 · Incoterm: record type and naming

`naming` · trigger `on-definition:Incoterm` · applies to Incoterm · confidence high

An Incoterm is a trade term code referenced by sales, buying, stock and accounting documents. Incoterm is a regular master or document, not submittable, named by the value of code, change tracking is not enabled, records may be renamed. The record type is marked for translation (`translated_doctype`), so its record names are treated as translatable text. Links to an Incoterm show its title field instead of the code (`show_title_field_in_link` with `title_field` set to title).

**Evidence** [incoterm.json L3–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/incoterm/incoterm.json#L3-L4) `<module>`; [incoterm.json L94–94](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/incoterm/incoterm.json#L94-L94) `<module>`; [incoterm.py L8–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/incoterm/incoterm.py#L8-L15) `Incoterm`; [incoterm.json L184–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/incoterm/incoterm.json#L184-L184) `<module>`; [incoterm.json L179–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/incoterm/incoterm.json#L179-L179) `<module>`; [incoterm.json L183–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/incoterm/incoterm.json#L183-L183) `<module>`

---

<a id="e-setup-061"></a>

### E-SETUP-061 · Incoterm: role permissions

`permission` · trigger `on-access:Incoterm` · applies to Incoterm · confidence high

Permissions on Incoterm by role (anything not listed is refused to that role). Accounts Manager: read, write, create, delete, export, share, report, print, email. Sales Manager: read, write, create, delete, export, share, report, print, email. Purchase Manager: read, write, create, delete, export, share, report, print, email. Stock Manager: read, write, create, delete, export, share, report, print, email. Purchase User: read. Sales User: read. Accounts User: read. Stock User: read. Delivery Manager: select. Delivery User: select. Maintenance Manager: select. Maintenance User: select.

**Evidence** [incoterm.json L98–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/incoterm/incoterm.json#L98-L177) `<module>`; [incoterm.py L8–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/incoterm/incoterm.py#L8-L15) `Incoterm`

---

<a id="e-setup-062"></a>

### E-SETUP-062 · Incoterm: fields

`data-model` · trigger `on-definition:Incoterm` · applies to Incoterm · confidence high

Three letter code, title and description. Fields: `code` (Data; mandatory; unique; maximum length 3); `title` (Data; mandatory); `description` (Long Text).

**Evidence** [incoterm.json L16–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/incoterm/incoterm.json#L16-L36) `<module>`; [incoterm.py L8–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/incoterm/incoterm.py#L8-L15) `Incoterm`

---

<a id="e-setup-063"></a>

### E-SETUP-063 · Item Group: record type and naming

`naming` · trigger `on-definition:Item Group` · applies to Item Group · confidence high

Item groups form a hierarchy used for classification, defaults and taxes. Item Group is a regular master or document, a tree linked through parent_item_group, not submittable, named by the value of item_group_name, change tracking is not enabled, records may be renamed, bulk import is allowed. The record type is marked for translation (`translated_doctype`), so its record names are treated as translatable text. At most 3 files may be attached to an item group (`max_attachments`).

**Evidence** [item_group.json L3–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.json#L3-L5) `<module>`; [item_group.json L139–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.json#L139-L139) `<module>`; [item_group.json L145–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.json#L145-L145) `<module>`; [item_group.json L147–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.json#L147-L147) `<module>`; [item_group.py L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.py#L11-L18) `ItemGroup`; [item_group.json L215–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.json#L215-L215) `<module>`; [item_group.json L141–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.json#L141-L141) `<module>`

---

<a id="e-setup-064"></a>

### E-SETUP-064 · Item Group: role permissions

`permission` · trigger `on-access:Item Group` · applies to Item Group · confidence high

Permissions on Item Group by role (anything not listed is refused to that role). Stock Manager: read, export, report, print, email. Stock User: read, report, print, email. Item Manager: read, write, create, delete, import, export, share, report, print, email. Sales User: read, report, print, email. Purchase User: read, report, print, email. Accounts User: read, report, print, email. Desk User: export, share, report, print, email, select.

**Evidence** [item_group.json L150–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.json#L150-L207) `<module>`; [item_group.py L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.py#L11-L18) `ItemGroup`

---

<a id="e-setup-065"></a>

### E-SETUP-065 · Item Group: hierarchy fields

`data-model` · trigger `on-definition:Item Group` · applies to Item Group · confidence high

Name, parent and group flag place an item group in the tree. Fields: `item_group_name` (Data; mandatory; unique); `parent_item_group` (Link to Item Group; not filtered by user permissions); `is_group` (Check; default 0); `image` (Attach Image; hidden); `lft` (Int; hidden; not carried to copies); `rgt` (Int; hidden; not carried to copies); `old_parent` (Link to Item Group; hidden; not carried to copies; not filtered by user permissions).

**Evidence** [item_group.json L34–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.json#L34-L73) `<module>`; [item_group.json L100–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.json#L100-L134) `<module>`; [item_group.py L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.py#L11-L18) `ItemGroup`

---

<a id="e-setup-066"></a>

### E-SETUP-066 · Item Group: defaults and taxes

`data-model` · trigger `on-definition:Item Group` · applies to Item Group · confidence high

A group may carry per-company item defaults and item tax rows. Fields: `item_group_defaults` (Table to Item Default); `taxes` (Table to Item Tax).

**Evidence** [item_group.json L83–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.json#L83-L88) `<module>`; [item_group.json L94–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.json#L94-L99) `<module>`; [item_group.py L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/item_group/item_group.py#L11-L18) `ItemGroup`

---

<a id="e-setup-067"></a>

### E-SETUP-067 · Party Type: record type and naming

`naming` · trigger `on-definition:Party Type` · applies to Party Type · confidence high

A Party Type registers a document type that can act as a ledger party. Party Type is a regular master or document, not submittable, named by the value of party_type, changes are tracked, not offered for manual creation from link fields.

**Evidence** [party_type.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/party_type/party_type.json#L3-L3) `<module>`; [party_type.json L32–32](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/party_type/party_type.json#L32-L32) `<module>`; [party_type.json L37–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/party_type/party_type.json#L37-L37) `<module>`; [party_type.json L76–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/party_type/party_type.json#L76-L76) `<module>`; [party_type.py L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/party_type/party_type.py#L11-L18) `PartyType`

---

<a id="e-setup-068"></a>

### E-SETUP-068 · Party Type: role permissions

`permission` · trigger `on-access:Party Type` · applies to Party Type · confidence high

Permissions on Party Type by role (anything not listed is refused to that role). System Manager: read, write, create, export, share, report, print, email. Accounts User: read, export, share, report, print, email. Accounts Manager: read, write, create, export, share, report, print, email.

**Evidence** [party_type.json L40–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/party_type/party_type.json#L40-L70) `<module>`; [party_type.py L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/party_type/party_type.py#L11-L18) `PartyType`

---

<a id="e-setup-069"></a>

### E-SETUP-069 · Party Type: fields

`data-model` · trigger `on-definition:Party Type` · applies to Party Type · confidence high

Each party type is classified as payable or receivable. Fields: `party_type` (Link to DocType; mandatory; unique); `account_type` (Select; choices Payable, Receivable; mandatory).

**Evidence** [party_type.json L13–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/party_type/party_type.json#L13-L29) `<module>`; [party_type.py L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/party_type/party_type.py#L11-L18) `PartyType`

---

<a id="e-setup-070"></a>

### E-SETUP-070 · Quotation Lost Reason: record type and naming

`naming` · trigger `on-definition:Quotation Lost Reason` · applies to Quotation Lost Reason · confidence high

A reason why a quotation was lost. Quotation Lost Reason is a regular master or document, not submittable, named by the value of order_lost_reason, change tracking is not enabled, bulk import is allowed, quick entry form is offered.

**Evidence** [quotation_lost_reason.json L3–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/quotation_lost_reason/quotation_lost_reason.json#L3-L4) `<module>`; [quotation_lost_reason.json L38–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/quotation_lost_reason/quotation_lost_reason.json#L38-L38) `<module>`; [quotation_lost_reason.json L72–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/quotation_lost_reason/quotation_lost_reason.json#L72-L72) `<module>`; [quotation_lost_reason.py L8–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/quotation_lost_reason/quotation_lost_reason.py#L8-L15) `QuotationLostReason`

---

<a id="e-setup-071"></a>

### E-SETUP-071 · Quotation Lost Reason: role permissions

`permission` · trigger `on-access:Quotation Lost Reason` · applies to Quotation Lost Reason · confidence high

Permissions on Quotation Lost Reason by role (anything not listed is refused to that role). Sales Master Manager: read, write, create, delete, share, report, print, email. Sales User: read, create. Sales Manager: read, create. Maintenance User: read. Maintenance Manager: read.

**Evidence** [quotation_lost_reason.json L42–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/quotation_lost_reason/quotation_lost_reason.json#L42-L70) `<module>`; [quotation_lost_reason.py L8–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/quotation_lost_reason/quotation_lost_reason.py#L8-L15) `QuotationLostReason`

---

<a id="e-setup-072"></a>

### E-SETUP-072 · Quotation Lost Reason: fields

`data-model` · trigger `on-definition:Quotation Lost Reason` · applies to Quotation Lost Reason · confidence high

Only the reason text is stored. Fields: `order_lost_reason` (Data; mandatory; unique).

**Evidence** [quotation_lost_reason.json L13–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/quotation_lost_reason/quotation_lost_reason.json#L13-L22) `<module>`; [quotation_lost_reason.py L8–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/quotation_lost_reason/quotation_lost_reason.py#L8-L15) `QuotationLostReason`

---

<a id="e-setup-073"></a>

### E-SETUP-073 · Quotation Lost Reason Detail: record type and naming

`naming` · trigger `on-definition:Quotation Lost Reason Detail` · applies to Quotation Lost Reason Detail · confidence high

A row linking a quotation to one lost reason. Quotation Lost Reason Detail is a child table, stored only as rows of a parent record, not submittable, no naming rule of its own, changes are tracked, quick entry form is offered.

**Evidence** [quotation_lost_reason_detail.json L19–19](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/quotation_lost_reason_detail/quotation_lost_reason_detail.json#L19-L19) `<module>`; [quotation_lost_reason_detail.json L24–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/quotation_lost_reason_detail/quotation_lost_reason_detail.json#L24-L24) `<module>`; [quotation_lost_reason_detail.json L27–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/quotation_lost_reason_detail/quotation_lost_reason_detail.json#L27-L27) `<module>`; [quotation_lost_reason_detail.json L31–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/quotation_lost_reason_detail/quotation_lost_reason_detail.json#L31-L31) `<module>`; [quotation_lost_reason_detail.py L9–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/quotation_lost_reason_detail/quotation_lost_reason_detail.py#L9-L16) `QuotationLostReasonDetail`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-setup-074"></a>

### E-SETUP-074 · Quotation Lost Reason Detail: row fields

`data-model` · trigger `on-definition:Quotation Lost Reason Detail` · applies to Quotation Lost Reason Detail · confidence high

Each row points to a reason. Fields: `lost_reason` (Link to Quotation Lost Reason).

**Evidence** [quotation_lost_reason_detail.json L11–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/quotation_lost_reason_detail/quotation_lost_reason_detail.json#L11-L17) `<module>`; [quotation_lost_reason_detail.py L9–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/quotation_lost_reason_detail/quotation_lost_reason_detail.py#L9-L16) `QuotationLostReasonDetail`

---

<a id="e-setup-075"></a>

### E-SETUP-075 · Sales Partner: record type and naming

`naming` · trigger `on-definition:Sales Partner` · applies to Sales Partner · confidence high

A Sales Partner is a distributor, dealer or reseller paid commission; it can be published as a web page. Sales Partner is a regular master or document, not submittable, named by the value of partner_name, change tracking is not enabled, records may be renamed, bulk import is allowed. The definition also allows guests to view records (`allow_guest_to_view`), which is what lets a published partner page be opened without signing in.

**Evidence** [sales_partner.json L4–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.json#L4-L6) `<module>`; [sales_partner.json L201–201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.json#L201-L201) `<module>`; [sales_partner.py L14–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.py#L14-L21) `SalesPartner`; [sales_partner.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.json#L3-L3) `<module>`

---

<a id="e-setup-076"></a>

### E-SETUP-076 · Sales Partner: role permissions

`permission` · trigger `on-access:Sales Partner` · applies to Sales Partner · confidence high

Permissions on Sales Partner by role (anything not listed is refused to that role). Sales Manager: read, report, print, email. Sales User: read, report, print, email. Sales Master Manager: read, write, create, share, report, print, email. Accounts Manager: select. Accounts User: select. Delivery Manager: select. Delivery User: select. Maintenance Manager: select. Maintenance User: select. Purchase Manager: select. Stock Manager: select. Website Manager: select.

**Evidence** [sales_partner.json L204–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.json#L204-L263) `<module>`; [sales_partner.py L14–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.py#L14-L21) `SalesPartner`

---

<a id="e-setup-077"></a>

### E-SETUP-077 · Sales Partner: commercial fields

`data-model` · trigger `on-definition:Sales Partner` · applies to Sales Partner · confidence high

Name, type, territory, commission rate and targets. Fields: `partner_name` (Data; mandatory; unique); `partner_type` (Link to Sales Partner Type); `territory` (Link to Territory; mandatory); `commission_rate` (Float; mandatory); `targets` (Table to Target Detail).

**Evidence** [sales_partner.json L41–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.json#L41-L69) `<module>`; [sales_partner.json L76–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.json#L76-L83) `<module>`; [sales_partner.json L123–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.json#L123-L130) `<module>`; [sales_partner.py L14–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.py#L14-L21) `SalesPartner`

---

<a id="e-setup-078"></a>

### E-SETUP-078 · Sales Partner: website fields

`data-model` · trigger `on-definition:Sales Partner` · applies to Sales Partner · confidence high

These fields control the public page and the unique referral code. Fields: `show_in_website` (Check; default 0); `referral_code` (Data; unique; maximum length 8); `route` (Data; unique); `logo` (Attach); `partner_website` (Data); `introduction` (Text); `description` (Text Editor).

**Evidence** [sales_partner.json L136–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.json#L136-L141) `<module>`; [sales_partner.json L146–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.json#L146-L153) `<module>`; [sales_partner.json L159–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.json#L159-L164) `<module>`; [sales_partner.json L169–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.json#L169-L178) `<module>`; [sales_partner.json L184–193](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.json#L184-L193) `<module>`; [sales_partner.py L14–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.py#L14-L21) `SalesPartner`

---

<a id="e-setup-079"></a>

### E-SETUP-079 · Sales Partner: address and contact panels

`data-model` · trigger `on-definition:Sales Partner` · applies to Sales Partner · confidence high

These panels show linked addresses and contacts. Fields: `address_desc` (HTML; shown only when the record is not yet saved); `address_html` (HTML; read-only); `contact_desc` (HTML; shown only when the record is not yet saved); `contact_html` (HTML; read-only).

**Evidence** [sales_partner.json L89–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.json#L89-L100) `<module>`; [sales_partner.json L105–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.json#L105-L116) `<module>`; [sales_partner.py L14–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_partner/sales_partner.py#L14-L21) `SalesPartner`

---

<a id="e-setup-080"></a>

### E-SETUP-080 · Sales Person: record type and naming

`naming` · trigger `on-definition:Sales Person` · applies to Sales Person · confidence high

Sales persons form a hierarchy used for contribution, commission and targets. Sales Person is a regular master or document, a tree linked through parent_sales_person, not submittable, named by the value of sales_person_name, change tracking is not enabled, records may be renamed, bulk import is allowed.

**Evidence** [sales_person.json L3–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.json#L3-L5) `<module>`; [sales_person.json L150–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.json#L150-L150) `<module>`; [sales_person.json L155–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.json#L155-L155) `<module>`; [sales_person.json L157–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.json#L157-L157) `<module>`; [sales_person.py L22–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.py#L22-L29) `SalesPerson`

---

<a id="e-setup-081"></a>

### E-SETUP-081 · Sales Person: role permissions

`permission` · trigger `on-access:Sales Person` · applies to Sales Person · confidence high

Permissions on Sales Person by role (anything not listed is refused to that role). Sales Manager: read, report, print, email. Sales User: read, report, print, email. Sales Master Manager: read, write, create, delete, share, report, print, email. Accounts Manager: select. Accounts User: select. Delivery Manager: select. Delivery User: select. Maintenance Manager: select. Maintenance User: select. Stock Manager: select.

**Evidence** [sales_person.json L160–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.json#L160-L212) `<module>`; [sales_person.py L22–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.py#L22-L29) `SalesPerson`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-setup-082"></a>

### E-SETUP-082 · Sales Person: fields

`data-model` · trigger `on-definition:Sales Person` · applies to Sales Person · confidence high

A sales person may be linked to an employee whose department is copied. The commission rate is stored as text. Fields: `sales_person_name` (Data; mandatory; unique); `parent_sales_person` (Link to Sales Person; not filtered by user permissions); `commission_rate` (Data); `is_group` (Check; mandatory; default 0); `enabled` (Check; default 1); `employee` (Link to Employee); `department` (Link to Department; read-only; copied from employee.department); `lft` (Int; hidden; not carried to copies); `rgt` (Int; hidden; not carried to copies); `old_parent` (Data; hidden; not carried to copies); `targets` (Table to Target Detail).

**Evidence** [sales_person.json L35–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.json#L35-L79) `<module>`; [sales_person.json L84–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.json#L84-L130) `<module>`; [sales_person.json L139–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.json#L139-L146) `<module>`; [sales_person.py L22–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/sales_person/sales_person.py#L22-L29) `SalesPerson`

---

<a id="e-setup-083"></a>

### E-SETUP-083 · Supplier Group: record type and naming

`naming` · trigger `on-definition:Supplier Group` · applies to Supplier Group · confidence high

Supplier groups form a hierarchy. Supplier Group is a regular master or document, a tree linked through parent_supplier_group, not submittable, named by the value of supplier_group_name, change tracking is not enabled, records may be renamed, bulk import is allowed. The record type is marked for translation (`translated_doctype`), so its record names are treated as translatable text.

**Evidence** [supplier_group.json L3–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.json#L3-L5) `<module>`; [supplier_group.json L115–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.json#L115-L115) `<module>`; [supplier_group.json L120–120](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.json#L120-L120) `<module>`; [supplier_group.json L122–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.json#L122-L122) `<module>`; [supplier_group.py L13–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.py#L13-L20) `SupplierGroup`; [supplier_group.json L190–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.json#L190-L190) `<module>`

---

<a id="e-setup-084"></a>

### E-SETUP-084 · Supplier Group: role permissions

`permission` · trigger `on-access:Supplier Group` · applies to Supplier Group · confidence high

Permissions on Supplier Group by role (anything not listed is refused to that role). Purchase Manager: read, report, print, email. Purchase User: read, report, print, email. Purchase Master Manager: read, write, create, delete, import, export, share, report, print, email. Purchase Master Manager at permission level 1: read, write. Purchase Manager at permission level 1: read. Purchase User at permission level 1: read. Accounts User: read, share, report, print, email. Sales Manager: select. Website Manager: select.

**Edge cases**

- The definition grants permission level 1 rows, but no field of this record type is assigned permission level 1, so those rows control nothing in the shipped definition.

**Evidence** [supplier_group.json L125–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.json#L125-L183) `<module>`; [supplier_group.py L13–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.py#L13-L20) `SupplierGroup`; [supplier_group.json L25–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.json#L25-L112) `<module>`

---

<a id="e-setup-085"></a>

### E-SETUP-085 · Supplier Group: fields

`data-model` · trigger `on-definition:Supplier Group` · applies to Supplier Group · confidence high

A group may carry default payment terms and payable accounts per company. Fields: `supplier_group_name` (Data; mandatory; unique); `parent_supplier_group` (Link to Supplier Group; not filtered by user permissions); `is_group` (Check; default 0); `payment_terms` (Link to Payment Terms Template); `accounts` (Table to Party Account; shown only when the record has been saved at least once); `lft` (Int; hidden; not carried to copies); `rgt` (Int; hidden; not carried to copies); `old_parent` (Link to Supplier Group; hidden; not carried to copies; not filtered by user permissions).

**Evidence** [supplier_group.json L26–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.json#L26-L54) `<module>`; [supplier_group.json L61–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.json#L61-L67) `<module>`; [supplier_group.json L73–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.json#L73-L111) `<module>`; [supplier_group.py L13–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/supplier_group/supplier_group.py#L13-L20) `SupplierGroup`

---

<a id="e-setup-086"></a>

### E-SETUP-086 · Target Detail: record type and naming

`naming` · trigger `on-definition:Target Detail` · applies to Target Detail · confidence high

A sales target row used by territories, sales persons and sales partners. Target Detail is a child table, stored only as rows of a parent record, not submittable, no naming rule of its own, change tracking is not enabled.

**Evidence** [target_detail.json L66–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/target_detail/target_detail.json#L66-L66) `<module>`; [target_detail.json L71–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/target_detail/target_detail.json#L71-L71) `<module>`; [target_detail.py L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/target_detail/target_detail.py#L11-L18) `TargetDetail`

---

<a id="e-setup-087"></a>

### E-SETUP-087 · Target Detail: row fields

`data-model` · trigger `on-definition:Target Detail` · applies to Target Detail · confidence high

Each row sets a quantity or amount target for a fiscal year, optionally for one item group, phased by a monthly distribution. Fields: `item_group` (Link to Item Group); `fiscal_year` (Link to Fiscal Year; mandatory); `target_qty` (Float); `target_amount` (Float); `distribution_id` (Link to Monthly Distribution; mandatory).

**Evidence** [target_detail.json L15–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/target_detail/target_detail.json#L15-L63) `<module>`; [target_detail.py L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/target_detail/target_detail.py#L11-L18) `TargetDetail`

---

<a id="e-setup-088"></a>

### E-SETUP-088 · Terms and Conditions: record type and naming

`naming` · trigger `on-definition:Terms and Conditions` · applies to Terms and Conditions · confidence high

A reusable block of terms added to quotes, orders and invoices. Terms and Conditions is a regular master or document, not submittable, named by the value of title, change tracking is not enabled, records may be renamed, bulk import is allowed, quick entry form is offered.

**Evidence** [terms_and_conditions.json L3–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.json#L3-L5) `<module>`; [terms_and_conditions.json L96–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.json#L96-L96) `<module>`; [terms_and_conditions.json L183–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.json#L183-L183) `<module>`; [terms_and_conditions.py L17–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L17-L24) `TermsandConditions`

---

<a id="e-setup-089"></a>

### E-SETUP-089 · Terms and Conditions: role permissions

`permission` · trigger `on-access:Terms and Conditions` · applies to Terms and Conditions · confidence high

Permissions on Terms and Conditions by role (anything not listed is refused to that role). Sales Master Manager: read, write, create, delete, import, export, share, report, print, email. Sales User: read. Purchase User: read. System Manager: read, write, create, delete, share, report, print, email. Accounts Manager: read, write, create, delete, share, report, print, email. Stock User: read. HR User: select. HR Manager: read, write, create. Accounts User: read, export, share, report, print, email. Delivery Manager: select. Delivery User: select. Maintenance Manager: select. Maintenance User: select.

**Evidence** [terms_and_conditions.json L100–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.json#L100-L181) `<module>`; [terms_and_conditions.py L17–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L17-L24) `TermsandConditions`

---

<a id="e-setup-090"></a>

### E-SETUP-090 · Terms and Conditions: fields

`data-model` · trigger `on-definition:Terms and Conditions` · applies to Terms and Conditions · confidence high

Terms text is a template; flags limit it to selling or buying and can copy its attachments to the transaction. Fields: `title` (Data; mandatory; unique; not carried to copies); `disabled` (Check; default 0); `terms` (Text Editor); `selling` (Check; default 1); `buying` (Check; default 1); `copy_attachments_to_transaction` (Check; default 0); `terms_and_conditions_help` (HTML).

**Evidence** [terms_and_conditions.json L25–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.json#L25-L55) `<module>`; [terms_and_conditions.json L61–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.json#L61-L74) `<module>`; [terms_and_conditions.json L83–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.json#L83-L88) `<module>`; [terms_and_conditions.py L17–24](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/terms_and_conditions/terms_and_conditions.py#L17-L24) `TermsandConditions`

---

<a id="e-setup-091"></a>

### E-SETUP-091 · Territory: record type and naming

`naming` · trigger `on-definition:Territory` · applies to Territory · confidence high

Territories form a hierarchy of sales regions. Territory is a regular master or document, a tree linked through parent_territory, not submittable, named by the value of territory_name, change tracking is not enabled, records may be renamed, bulk import is allowed. The record type is marked for translation (`translated_doctype`), so its record names are treated as translatable text.

**Evidence** [territory.json L3–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/territory/territory.json#L3-L5) `<module>`; [territory.json L128–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/territory/territory.json#L128-L128) `<module>`; [territory.json L133–133](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/territory/territory.json#L133-L133) `<module>`; [territory.json L135–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/territory/territory.json#L135-L135) `<module>`; [territory.py L14–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/territory/territory.py#L14-L21) `Territory`; [territory.json L208–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/territory/territory.json#L208-L208) `<module>`

---

<a id="e-setup-092"></a>

### E-SETUP-092 · Territory: role permissions

`permission` · trigger `on-access:Territory` · applies to Territory · confidence high

Permissions on Territory by role (anything not listed is refused to that role). Sales Master Manager: read, write, create, delete, import, export, share, report, print, email. Sales Manager: read, report, print, email. Sales User: read, report, print, email. Stock User: read. Maintenance User: read. Customer: select. Accounts User: read, share, report, print, email. Delivery Manager: select. Delivery User: select. Maintenance Manager: select. Website Manager: select.

**Evidence** [territory.json L138–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/territory/territory.json#L138-L200) `<module>`; [territory.py L14–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/territory/territory.py#L14-L21) `Territory`

---

<a id="e-setup-093"></a>

### E-SETUP-093 · Territory: fields

`data-model` · trigger `on-definition:Territory` · applies to Territory · confidence high

A territory may name a manager and hold targets. Fields: `territory_name` (Data; mandatory; unique; not carried to copies); `parent_territory` (Link to Territory; not filtered by user permissions); `is_group` (Check; default 0); `territory_manager` (Link to Sales Person); `lft` (Int; hidden; not carried to copies); `rgt` (Int; hidden; not carried to copies); `old_parent` (Link to Territory; hidden; not carried to copies; not filtered by user permissions); `targets` (Table to Target Detail).

**Evidence** [territory.json L25–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/territory/territory.json#L25-L59) `<module>`; [territory.json L64–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/territory/territory.json#L64-L109) `<module>`; [territory.json L117–124](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/territory/territory.json#L117-L124) `<module>`; [territory.py L14–21](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/territory/territory.py#L14-L21) `Territory`

---

<a id="e-setup-094"></a>

### E-SETUP-094 · Transaction Deletion Record: record type and naming

`naming` · trigger `on-definition:Transaction Deletion Record` · applies to Transaction Deletion Record · confidence high

A submitted request that deletes a company's transactions while keeping masters. Transaction Deletion Record is a regular master or document, submittable, named by the pattern TDL.####, changes are tracked, not offered for manual creation from link fields.

**Evidence** [transaction_deletion_record.json L4–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.json#L4-L4) `<module>`; [transaction_deletion_record.json L172–172](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.json#L172-L172) `<module>`; [transaction_deletion_record.json L174–174](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.json#L174-L174) `<module>`; [transaction_deletion_record.json L179–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.json#L179-L179) `<module>`; [transaction_deletion_record.json L198–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.json#L198-L198) `<module>`; [transaction_deletion_record.py L111–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L111-L118) `TransactionDeletionRecord`

---

<a id="e-setup-095"></a>

### E-SETUP-095 · Transaction Deletion Record: role permissions

`permission` · trigger `on-access:Transaction Deletion Record` · applies to Transaction Deletion Record · confidence high

Permissions on Transaction Deletion Record by role (anything not listed is refused to that role). System Manager: read, write, export, share, report, print, email.

**Edge cases**

- No role row grants create, submit, cancel, amend or delete, although the record type is submittable and its form offers a Submit action; how a deployment grants these is outside this definition.

**Evidence** [transaction_deletion_record.json L183–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.json#L183-L192) `<module>`; [transaction_deletion_record.py L111–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L111-L118) `TransactionDeletionRecord`

---

<a id="e-setup-096"></a>

### E-SETUP-096 · Transaction Deletion Record: selection fields

`data-model` · trigger `on-definition:Transaction Deletion Record` · applies to Transaction Deletion Record · confidence high

These fields choose the company, list the document types to delete and those to keep. Fields: `company` (Link to Company; mandatory); `doctypes` (Table to Transaction Deletion Record Details; read-only; shown only when the record is submitted or cancelled and has no rows in doctypes_to_delete; not carried to copies); `doctypes_to_delete` (Table to Transaction Deletion Record To Delete); `doctypes_to_be_ignored` (Table to Transaction Deletion Record Item); `amended_from` (Link to Transaction Deletion Record; read-only; not carried to copies); `process_in_single_transaction` (Check; default 0; read-only; hidden; not carried to copies).

**Evidence** [transaction_deletion_record.json L32–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.json#L32-L70) `<module>`; [transaction_deletion_record.json L161–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.json#L161-L169) `<module>`; [transaction_deletion_record.py L111–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L111-L118) `TransactionDeletionRecord`

---

<a id="e-setup-097"></a>

### E-SETUP-097 · Transaction Deletion Record: progress fields

`data-model` · trigger `on-definition:Transaction Deletion Record` · applies to Transaction Deletion Record · confidence high

These fields report the overall status and the state of each deletion step. Fields: `status` (Select; choices Queued, Running, Failed, Completed, Cancelled; read-only; not carried to copies); `delete_bin_data_status` (Select; choices Pending, Completed, Skipped; default Pending; read-only; not carried to copies); `delete_leads_and_addresses_status` (Select; choices Pending, Completed, Skipped; default Pending; read-only; not carried to copies); `reset_company_default_values_status` (Select; choices Pending, Completed, Skipped; default Pending; read-only; not carried to copies); `clear_notifications_status` (Select; choices Pending, Completed, Skipped; default Pending; read-only; not carried to copies); `initialize_doctypes_table_status` (Select; choices Pending, Completed, Skipped; default Pending; read-only; not carried to copies); `delete_transactions_status` (Select; choices Pending, Completed, Skipped; default Pending; read-only; not carried to copies); `error_log` (Long Text; shown only when error_log has content); `tasks_section` (Section Break; shown only when the record is submitted).

**Evidence** [transaction_deletion_record.json L71–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.json#L71-L78) `<module>`; [transaction_deletion_record.json L83–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.json#L83-L106) `<module>`; [transaction_deletion_record.json L111–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.json#L111-L128) `<module>`; [transaction_deletion_record.json L133–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.json#L133-L156) `<module>`; [transaction_deletion_record.py L111–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record/transaction_deletion_record.py#L111-L118) `TransactionDeletionRecord`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-setup-098"></a>

### E-SETUP-098 · Transaction Deletion Record Item: record type and naming

`naming` · trigger `on-definition:Transaction Deletion Record Item` · applies to Transaction Deletion Record Item · confidence high

A row naming a document type to be kept. Transaction Deletion Record Item is a child table, stored only as rows of a parent record, not submittable, no naming rule of its own, changes are tracked.

**Evidence** [transaction_deletion_record_item.json L22–22](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record_item/transaction_deletion_record_item.json#L22-L22) `<module>`; [transaction_deletion_record_item.json L27–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record_item/transaction_deletion_record_item.json#L27-L27) `<module>`; [transaction_deletion_record_item.json L34–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record_item/transaction_deletion_record_item.json#L34-L34) `<module>`; [transaction_deletion_record_item.py L9–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record_item/transaction_deletion_record_item.py#L9-L16) `TransactionDeletionRecordItem`

---

<a id="e-setup-099"></a>

### E-SETUP-099 · Transaction Deletion Record Item: row fields

`data-model` · trigger `on-definition:Transaction Deletion Record Item` · applies to Transaction Deletion Record Item · confidence high

Each row names one document type. Fields: `doctype_name` (Link to DocType; mandatory).

**Evidence** [transaction_deletion_record_item.json L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record_item/transaction_deletion_record_item.json#L11-L18) `<module>`; [transaction_deletion_record_item.py L9–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record_item/transaction_deletion_record_item.py#L9-L16) `TransactionDeletionRecordItem`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-setup-100"></a>

### E-SETUP-100 · Transaction Deletion Record To Delete: record type and naming

`naming` · trigger `on-definition:Transaction Deletion Record To Delete` · applies to Transaction Deletion Record To Delete · confidence high

A row naming a document type to be deleted. Transaction Deletion Record To Delete is a child table, stored only as rows of a parent record, not submittable, no naming rule of its own, changes are tracked.

**Evidence** [transaction_deletion_record_to_delete.json L54–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record_to_delete/transaction_deletion_record_to_delete.json#L54-L54) `<module>`; [transaction_deletion_record_to_delete.json L59–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record_to_delete/transaction_deletion_record_to_delete.json#L59-L59) `<module>`; [transaction_deletion_record_to_delete.json L66–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record_to_delete/transaction_deletion_record_to_delete.json#L66-L66) `<module>`; [transaction_deletion_record_to_delete.py L8–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record_to_delete/transaction_deletion_record_to_delete.py#L8-L15) `TransactionDeletionRecordToDelete`

---

<a id="e-setup-101"></a>

### E-SETUP-101 · Transaction Deletion Record To Delete: row fields

`data-model` · trigger `on-definition:Transaction Deletion Record To Delete` · applies to Transaction Deletion Record To Delete · confidence high

Each row records the company field used to filter, a record count, child tables and whether it has been deleted. Fields: `doctype_name` (Link to DocType); `company_field` (Data); `document_count` (Int; read-only); `child_doctypes` (Small Text; read-only); `deleted` (Check; default 0; read-only).

**Evidence** [transaction_deletion_record_to_delete.json L15–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record_to_delete/transaction_deletion_record_to_delete.json#L15-L51) `<module>`; [transaction_deletion_record_to_delete.py L8–15](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/transaction_deletion_record_to_delete/transaction_deletion_record_to_delete.py#L8-L15) `TransactionDeletionRecordToDelete`

---

<a id="e-setup-102"></a>

### E-SETUP-102 · UOM: record type and naming

`naming` · trigger `on-definition:UOM` · applies to UOM · confidence high

A unit of measure. UOM is a regular master or document, not submittable, named by the value of uom_name, change tracking is not enabled, records may be renamed, bulk import is allowed, quick entry form is offered. The record type is marked for translation (`translated_doctype`), so its record names are treated as translatable text.

**Evidence** [uom.json L3–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom/uom.json#L3-L5) `<module>`; [uom.json L84–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom/uom.json#L84-L84) `<module>`; [uom.json L138–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom/uom.json#L138-L138) `<module>`; [uom.py L20–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom/uom.py#L20-L27) `UOM`; [uom.json L144–144](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom/uom.json#L144-L144) `<module>`

---

<a id="e-setup-103"></a>

### E-SETUP-103 · UOM: role permissions

`permission` · trigger `on-access:UOM` · applies to UOM · confidence high

Permissions on UOM by role (anything not listed is refused to that role). Item Manager: read, write, create, delete, import, export, share, report, print, email. Stock Manager: read, report, print, email. Stock User: read, report, print, email. Sales User: read, export, share, report, print, email. Sales Manager: read, export, share, report, print, email. Desk User: select.

**Evidence** [uom.json L88–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom/uom.json#L88-L136) `<module>`; [uom.py L20–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom/uom.py#L20-L27) `UOM`

---

<a id="e-setup-104"></a>

### E-SETUP-104 · UOM: fields

`data-model` · trigger `on-definition:UOM` · applies to UOM · confidence high

A unit can forbid fractional quantities and be disabled. Fields: `uom_name` (Data; mandatory; unique); `symbol` (Data); `common_code` (Data; maximum length 3); `description` (Small Text); `category` (Link to UOM Category); `enabled` (Check; default 1); `must_be_whole_number` (Check; default 0).

**Evidence** [uom.json L23–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom/uom.json#L23-L63) `<module>`; [uom.json L68–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom/uom.json#L68-L76) `<module>`; [uom.py L20–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom/uom.py#L20-L27) `UOM`

---

<a id="e-setup-105"></a>

### E-SETUP-105 · UOM Conversion Factor: record type and naming

`naming` · trigger `on-definition:UOM Conversion Factor` · applies to UOM Conversion Factor · confidence high

A factor converting one unit into another within a category. UOM Conversion Factor is a regular master or document, not submittable, named by the pattern MAT-UOM-CNV-.#####, changes are tracked, quick entry form is offered.

**Evidence** [uom_conversion_factor.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom_conversion_factor/uom_conversion_factor.json#L3-L3) `<module>`; [uom_conversion_factor.json L62–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom_conversion_factor/uom_conversion_factor.json#L62-L62) `<module>`; [uom_conversion_factor.json L78–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom_conversion_factor/uom_conversion_factor.json#L78-L78) `<module>`; [uom_conversion_factor.json L82–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom_conversion_factor/uom_conversion_factor.json#L82-L82) `<module>`; [uom_conversion_factor.py L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom_conversion_factor/uom_conversion_factor.py#L11-L18) `UOMConversionFactor`

---

<a id="e-setup-106"></a>

### E-SETUP-106 · UOM Conversion Factor: role permissions

`permission` · trigger `on-access:UOM Conversion Factor` · applies to UOM Conversion Factor · confidence high

Permissions on UOM Conversion Factor by role (anything not listed is refused to that role). System Manager: read, write, create, delete, export, share, report, print, email.

**Evidence** [uom_conversion_factor.json L65–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom_conversion_factor/uom_conversion_factor.json#L65-L76) `<module>`; [uom_conversion_factor.py L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom_conversion_factor/uom_conversion_factor.py#L11-L18) `UOMConversionFactor`

---

<a id="e-setup-107"></a>

### E-SETUP-107 · UOM Conversion Factor: fields

`data-model` · trigger `on-definition:UOM Conversion Factor` · applies to UOM Conversion Factor · confidence high

The value says how many target units make one source unit, as described in the record description. Fields: `category` (Link to UOM Category; mandatory); `from_uom` (Link to UOM; mandatory); `to_uom` (Link to UOM; mandatory); `value` (Float; mandatory; precision 9).

**Evidence** [uom_conversion_factor.json L17–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom_conversion_factor/uom_conversion_factor.json#L17-L25) `<module>`; [uom_conversion_factor.json L30–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom_conversion_factor/uom_conversion_factor.json#L30-L55) `<module>`; [uom_conversion_factor.py L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom_conversion_factor/uom_conversion_factor.py#L11-L18) `UOMConversionFactor`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-setup-108"></a>

### E-SETUP-108 · Vehicle: record type and naming

`naming` · trigger `on-definition:Vehicle` · applies to Vehicle · confidence high

A Vehicle record of the fleet, named by licence plate. Vehicle is a regular master or document, not submittable, named by the value of license_plate, changes are tracked, records may be renamed, quick entry form is offered.

**Evidence** [vehicle.json L3–4](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/vehicle/vehicle.json#L3-L4) `<module>`; [vehicle.json L212–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/vehicle/vehicle.json#L212-L212) `<module>`; [vehicle.json L253–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/vehicle/vehicle.json#L253-L253) `<module>`; [vehicle.json L258–258](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/vehicle/vehicle.json#L258-L258) `<module>`; [vehicle.py L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/vehicle/vehicle.py#L11-L18) `Vehicle`

---

<a id="e-setup-109"></a>

### E-SETUP-109 · Vehicle: role permissions

`permission` · trigger `on-access:Vehicle` · applies to Vehicle · confidence high

Permissions on Vehicle by role (anything not listed is refused to that role). Fleet Manager: read, write, create, delete, export, share, report, print, email. Delivery User: read, report, print. Delivery Manager: read, write, export, share, report, print, email. Fulfillment User: select. Stock User: select.

**Evidence** [vehicle.json L216–251](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/vehicle/vehicle.json#L216-L251) `<module>`; [vehicle.py L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/vehicle/vehicle.py#L11-L18) `Vehicle`

---

<a id="e-setup-110"></a>

### E-SETUP-110 · Vehicle: identity and usage

`data-model` · trigger `on-definition:Vehicle` · applies to Vehicle · confidence high

Identity, odometer, value and custody data. Fields: `license_plate` (Data; mandatory; unique; not carried to copies); `make` (Data; mandatory); `model` (Data; mandatory); `company` (Link to Company); `last_odometer` (Int; mandatory; cannot be changed after first save; not carried to copies); `acquisition_date` (Date); `location` (Data); `chassis_no` (Data); `vehicle_value` (Currency); `employee` (Link to Employee).

**Evidence** [vehicle.json L42–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/vehicle/vehicle.json#L42-L55) `<module>`; [vehicle.json L60–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/vehicle/vehicle.json#L60-L67) `<module>`; [vehicle.json L73–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/vehicle/vehicle.json#L73-L91) `<module>`; [vehicle.json L96–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/vehicle/vehicle.json#L96-L114) `<module>`; [vehicle.json L199–205](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/vehicle/vehicle.json#L199-L205) `<module>`; [vehicle.py L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/vehicle/vehicle.py#L11-L18) `Vehicle`

---

<a id="e-setup-111"></a>

### E-SETUP-111 · Vehicle: insurance and technical data

`data-model` · trigger `on-definition:Vehicle` · applies to Vehicle · confidence high

Insurance policy period, fuel and body details. Fields: `insurance_company` (Data); `policy_no` (Data); `start_date` (Date); `end_date` (Date); `fuel_type` (Select; choices Petrol, Diesel, Natural Gas, Electric; mandatory); `uom` (Link to UOM; mandatory); `carbon_check_date` (Date); `color` (Data); `wheels` (Int); `doors` (Int); `amended_from` (Link to Vehicle; read-only; not carried to copies).

**Edge cases**

- The definition carries an amended_from field although the Vehicle record type is not submittable.

**Evidence** [vehicle.json L120–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/vehicle/vehicle.json#L120-L129) `<module>`; [vehicle.json L134–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/vehicle/vehicle.json#L134-L143) `<module>`; [vehicle.json L149–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/vehicle/vehicle.json#L149-L170) `<module>`; [vehicle.json L175–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/vehicle/vehicle.json#L175-L198) `<module>`; [vehicle.py L11–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/vehicle/vehicle.py#L11-L18) `Vehicle`

---

<a id="e-setup-112"></a>

### E-SETUP-112 · Website Item Group: record type and naming

`naming` · trigger `on-definition:Website Item Group` · applies to Website Item Group · confidence high

A row listing an item under an additional item group for web cross listing. Website Item Group is a child table, stored only as rows of a parent record, not submittable, no naming rule of its own, change tracking is not enabled.

**Evidence** [website_item_group.json L23–23](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/website_item_group/website_item_group.json#L23-L23) `<module>`; [website_item_group.json L28–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/website_item_group/website_item_group.json#L28-L28) `<module>`; [website_item_group.py L10–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/website_item_group/website_item_group.py#L10-L17) `WebsiteItemGroup`

---

<a id="e-setup-113"></a>

### E-SETUP-113 · Website Item Group: row fields

`data-model` · trigger `on-definition:Website Item Group` · applies to Website Item Group · confidence high

Each row names one item group. Fields: `item_group` (Link to Item Group; mandatory).

**Evidence** [website_item_group.json L13–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/website_item_group/website_item_group.json#L13-L20) `<module>`; [website_item_group.py L10–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/website_item_group/website_item_group.py#L10-L17) `WebsiteItemGroup`

---

<a id="e-setup-114"></a>

### E-SETUP-114 · Company: record type and naming

`naming` · trigger `on-definition:Company` · applies to Company · confidence high

A Company is a legal entity with its own books and may have a parent company. Company is a regular master or document, a tree linked through parent_company, not submittable, named by the value of company_name, changes are tracked, records may be renamed, bulk import is allowed.

**Evidence** [company.json L3–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L3-L5) `<module>`; [company.json L1086–1086](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L1086-L1086) `<module>`; [company.json L1091–1091](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L1091-L1091) `<module>`; [company.json L1093–1093](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L1093-L1093) `<module>`; [company.json L1173–1173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L1173-L1173) `<module>`; [company.py L35–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L35-L42) `Company`

---

<a id="e-setup-115"></a>

### E-SETUP-115 · Company: role permissions

`permission` · trigger `on-access:Company` · applies to Company · confidence high

Permissions on Company by role (anything not listed is refused to that role). System Manager: read, write, create, delete, share, report, print, email. Accounts User: read, print, email. Employee: read. Sales User: read. Sales Manager: read. Purchase User: read. Stock User: read. Projects User: read. Accounts Manager: read, write, create, delete, export, share, report, print, email. Auditor: select. HR User: select. HR Manager: read, write, report. Desk User: select.

**Evidence** [company.json L1096–1166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L1096-L1166) `<module>`; [company.py L35–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L35-L42) `Company`

---

<a id="e-setup-116"></a>

### E-SETUP-116 · Company: identity and group structure

`data-model` · trigger `on-definition:Company` · applies to Company · confidence high

Core identity of the company and its place in the company tree. Fields: `company_name` (Data; mandatory; unique); `abbr` (Data; mandatory; cannot be changed after first save); `is_group` (Check; default 0); `default_finance_book` (Link to Finance Book); `domain` (Data); `parent_company` (Link to Company; not filtered by user permissions); `company_logo` (Attach Image; hidden); `company_description` (Text Editor); `tax_id` (Data); `date_of_establishment` (Date); `country` (Link to Country; mandatory); `default_currency` (Link to Currency; mandatory; not filtered by user permissions); `reporting_currency` (Link to Currency; read-only); `lft` (Int; read-only; hidden); `rgt` (Int; read-only; hidden); `old_parent` (Data; read-only; hidden).

**Evidence** [company.json L156–187](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L156-L187) `<module>`; [company.json L192–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L192-L214) `<module>`; [company.json L254–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L254-L262) `<module>`; [company.json L282–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L282-L289) `<module>`; [company.json L312–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L312-L321) `<module>`; [company.json L694–719](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L694-L719) `<module>`; [company.json L978–985](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L978-L985) `<module>`; [company.py L35–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L35-L42) `Company`

---

<a id="e-setup-117"></a>

### E-SETUP-117 · Company: contact and registration data

`data-model` · trigger `on-definition:Company` · applies to Company · confidence high

Informational contact and registration fields. Fields: `company_info` (Section Break; shown only when the record is saved and not submitted); `date_of_incorporation` (Date); `date_of_commencement` (Date; shown only when date_of_incorporation is filled); `address_html` (HTML); `phone_no` (Data; Phone format); `fax` (Data; Phone format); `email` (Data; Email format); `website` (Data); `registration_info` (Section Break); `registration_details` (Code).

**Evidence** [company.json L621–636](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L621-L636) `<module>`; [company.json L643–693](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L643-L693) `<module>`; [company.py L35–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L35-L42) `Company`

---

<a id="e-setup-118"></a>

### E-SETUP-118 · Company: chart of accounts creation

`data-model` · trigger `on-definition:Company` · applies to Company · confidence high

These control how the chart of accounts of a new company is built. Fields: `create_chart_of_accounts_based_on` (Select; choices Standard Template, Existing Company or blank); `chart_of_accounts` (Select; shown only when the chart is created from a Standard Template; not carried to copies); `existing_company` (Link to Company; shown only when the chart is created from an Existing Company; not carried to copies; not filtered by user permissions).

**Evidence** [company.json L290–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L290-L311) `<module>`; [company.py L35–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L35-L42) `Company`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-setup-119"></a>

### E-SETUP-119 · Company: letter head, holidays, selling and buying defaults

`data-model` · trigger `on-definition:Company` · applies to Company · confidence high

Document and party defaults and the sales target figures. Fields: `default_letter_head` (Link to Letter Head); `default_holiday_list` (Link to Holiday List); `default_selling_terms` (Link to Terms and Conditions); `default_buying_terms` (Link to Terms and Conditions); `default_sales_contact` (Link to Contact); `credit_limit` (Currency; currency taken from default_currency; shown only when the record has been saved at least once); `payment_terms` (Link to Payment Terms Template); `monthly_sales_target` (Currency; currency taken from default_currency); `total_monthly_sales` (Currency; currency taken from default_currency; read-only; not carried to copies); `sales_monthly_history` (Small Text; read-only; hidden; not carried to copies); `transactions_annual_history` (Code; read-only; hidden; not carried to copies).

**Evidence** [company.json L220–241](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L220-L241) `<module>`; [company.json L246–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L246-L253) `<module>`; [company.json L263–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L263-L274) `<module>`; [company.json L473–487](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L473-L487) `<module>`; [company.json L720–731](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L720-L731) `<module>`; [company.json L1050–1055](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L1050-L1055) `<module>`; [company.py L35–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L35-L42) `Company`

---

<a id="e-setup-120"></a>

### E-SETUP-120 · Company: cash, party, income and expense account defaults

`data-model` · trigger `on-definition:Company` · applies to Company · confidence high

Default ledger accounts used when transactions do not name one. Fields: `default_bank_account` (Link to Account; shown only when the record has been saved at least once; not carried to copies; not filtered by user permissions); `default_cash_account` (Link to Account; shown only when the record has been saved at least once; not carried to copies; not filtered by user permissions); `default_receivable_account` (Link to Account; shown only when the record has been saved at least once; not carried to copies; not filtered by user permissions); `default_payable_account` (Link to Account; shown only when the record has been saved at least once; not carried to copies; not filtered by user permissions); `default_expense_account` (Link to Account; shown only when the record has been saved at least once; not carried to copies; not filtered by user permissions); `default_income_account` (Link to Account; shown only when the record has been saved at least once; not carried to copies; not filtered by user permissions); `default_discount_account` (Link to Account; shown only when the record has been saved at least once; not carried to copies; not filtered by user permissions); `write_off_account` (Link to Account; shown only when the record has been saved at least once; not carried to copies; not filtered by user permissions); `cost_center` (Link to Cost Center; shown only when the record has been saved at least once; not carried to copies; not filtered by user permissions); `allow_account_creation_against_child_company` (Check; default 0; shown only when a parent_company is set).

**Evidence** [company.json L328–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L328-L358) `<module>`; [company.json L377–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L377-L385) `<module>`; [company.json L410–445](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L410-L445) `<module>`; [company.json L464–472](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L464-L472) `<module>`; [company.json L772–780](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L772-L780) `<module>`; [company.py L35–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L35-L42) `Company`

---
