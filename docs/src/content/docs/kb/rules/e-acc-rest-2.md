---
title: "E-ACC-REST: rules 123 to 124"
description: "Rule catalogue for Remaining accounting documents and helpers, part 2 of 2."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 2 for [Remaining accounting documents and helpers](/kb/accounting/e-acc-rest/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-rest-123"></a>

### E-ACC-REST-123 · Server lookup of a company shipping address

`integration` · trigger `api:erpnext.accounts.custom.address.get_shipping_address` · applies to Address, Company · confidence high

The server method requires `select` permission on the named Company and then reads, without permission checks on Address, the company-owned addresses linked to it. Without a requested address only those marked as shipping address qualify. A requested address narrows the search only when a Dynamic Link joins it to the company. The first match is returned as its name and its rendered template, and nothing is returned when none matches. [E-ACC-REST-010](/kb/rules/e-acc-rest-1/#e-acc-rest-010) gives the template and ordering details.

**Conditions**

- The caller has `select` permission on the Company.

**Refused when**

- A caller without that permission is refused with a permission error.

**Edge cases**

- A requested address that is not linked to the company adds neither a name restriction nor the shipping restriction.

**Evidence** [address.py L127–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/custom/address.py#L127-L150) `get_shipping_address`

---

<a id="e-acc-rest-124"></a>

### E-ACC-REST-124 · Server creation of a party link

`integration` · trigger `api:erpnext.accounts.doctype.party_link.party_link.create_party_link` · applies to Party Link · confidence high

The server method creates a Party Link from a primary role, a primary party and a secondary party, sets the secondary role to Customer when the primary role is Supplier and to Supplier otherwise, saves it normally and returns it. [E-ACC-REST-039](/kb/rules/e-acc-rest-1/#e-acc-rest-039) gives the permission and validation consequences.

**Conditions**

- A record is returned only when the save succeeds.

**Evidence** [party_link.py L69–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/party_link/party_link.py#L69-L79) `create_party_link`

---
