---
title: "E-SELL-ORDER: rules 001 to 120"
description: "Rule catalogue for Sales orders, quotations and related selling documents, part 1 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 4 for [Sales orders, quotations and related selling documents](/kb/trade/e-sell-order/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-sell-order-001"></a>

### E-SELL-ORDER-001 · Numeric conversion and precision throughout selling

`calculation` · trigger `called-by:flt` · applies to Customer · confidence high

For server amounts using `flt`, discard commas in strings and convert to binary floating point. Null or conversion failure yields zero except for an invalid rounding method. Without precision leave the result unrounded. With integer precision use the supplied method, then System Settings, then legacy banker rounding. Legacy scales by ten to that power, rounds to eight decimals and takes nearest integer with exact halves going to even at zero precision and toward positive infinity otherwise, then unscales. Modern banker rounding scales the magnitude, rounds to twelve decimals and returns zero for zero. If epsilon is below half and the fraction differs from half by less than epsilon, take the even neighbour, otherwise use nearest even rounding, then unscale and restore sign. Commercial rounding preserves zero and adds one unit of last place away from zero before nearest rounding at requested precision, except for finite inputs whose unit is at least a quarter rounding step, where exact decimal quantization of the float uses half away from zero.

**Conditions**

- For server amounts using `flt`, discard commas in strings and convert to binary floating point.
- Null or conversion failure yields zero except for an invalid rounding method.
- Without precision leave the result unrounded.
- With integer precision use the supplied method, then System Settings, then legacy banker rounding.
- Legacy scales by ten to that power, rounds to eight decimals and takes nearest integer with exact halves going to even at zero precision and toward positive infinity otherwise, then unscales.
- Modern banker rounding scales the magnitude, rounds to twelve decimals and returns zero for zero.
- If epsilon is below half and the fraction differs from half by less than epsilon, take the even neighbour, otherwise use nearest even rounding, then unscale and restore sign.
- Commercial rounding preserves zero and adds one unit of last place away from zero before nearest rounding at requested precision, except for finite inputs whose unit is at least a quarter rounding step, where exact decimal quantization of the float uses half away from zero.

**Steps**

1. For server amounts using `flt`, discard commas in strings and convert to binary floating point. Null or conversion failure yields zero except for an invalid rounding method. Without precision leave the result unrounded.
2. With integer precision use the supplied method, then System Settings, then legacy banker rounding. Legacy scales by ten to that power, rounds to eight decimals and takes nearest integer with exact halves going to even at zero precision and toward positive infinity otherwise, then unscales.
3. Modern banker rounding scales the magnitude, rounds to twelve decimals and returns zero for zero. If epsilon is below half and the fraction differs from half by less than epsilon, take the even neighbour, otherwise use nearest even rounding, then unscale and restore sign.
4. Commercial rounding preserves zero and adds one unit of last place away from zero before nearest rounding at requested precision, except for finite inputs whose unit is at least a quarter rounding step, where exact decimal quantization of the float uses half away from zero.

**Settings**

- System Settings `rounding_method` selects the arithmetic when the caller supplies no method.

**Refused when**

- An unknown method stops conversion and identifies the unsupported method.

**Edge cases**

- Null or conversion failure yields zero except for an invalid rounding method.
- Legacy scales by ten to that power, rounds to eight decimals and takes nearest integer with exact halves going to even at zero precision and toward positive infinity otherwise, then unscales.
- Modern banker rounding scales the magnitude, rounds to twelve decimals and returns zero for zero.
- If epsilon is below half and the fraction differs from half by less than epsilon, take the even neighbour, otherwise use nearest even rounding, then unscale and restore sign.
- Commercial rounding preserves zero and adds one unit of last place away from zero before nearest rounding at requested precision, except for finite inputs whose unit is at least a quarter rounding step, where exact decimal quantization of the float uses half away from zero.

**Formula**

Scale = 10 to the precision power. Modern epsilon = 2 to the power (base-two logarithm of scaled rounded magnitude minus 52).

**Evidence** [customer.py L221–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L221-L223) `Customer.validate`; [data.py L1123–1161](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1161) `flt`; [data.py L1242–1260](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1260) `rounded`; [data.py L1263–1280](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1263-L1280) `_bankers_rounding_legacy`; [data.py L1282–1313](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1313) `_round_away_from_zero`; [data.py L1316–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1316-L1337) `_bankers_rounding`

---

<a id="e-sell-order-002"></a>

### E-SELL-ORDER-002 · Customer form context

`integration` · trigger `onload` · applies to Customer · confidence medium

Opening the customer form loads the linked addresses and contacts and puts the party dashboard figures under `dashboard_info` in the form's onload data. The dashboard routine is given the document type, the customer name and the loyalty program; nothing is saved. The figures themselves and who may see them are described in [E-SELL-ORDER-274](/kb/rules/e-sell-order-3/#e-sell-order-274).

**Evidence** [customer.py L114–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L114-L117) `Customer.onload`; [customer.py L119–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L119-L121) `Customer.load_dashboard_info`

---

<a id="e-sell-order-003"></a>

### E-SELL-ORDER-003 · Hold release boundary

`state` · trigger `before_save` · applies to Customer · confidence high

Clear the release date when the hold flag is off. When queried, a customer without a hold is unblocked. A hold blocks indefinitely without a date and otherwise only while today is strictly before the release date.

**Conditions**

- Clear the release date when the hold flag is off.
- When queried, a customer without a hold is unblocked.
- A hold blocks indefinitely without a date and otherwise only while today is strictly before the release date.

**Edge cases**

- A hold blocks indefinitely without a date and otherwise only while today is strictly before the release date.

**Evidence** [customer.py L123–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L123-L125) `Customer.before_save`; [customer.py L708–712](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L708-L712) `is_customer_blocked`

**Tests cited** `TestCustomer.test_blocked_customer`, `TestCustomer.test_customer_hold_ends_on_release_date`, `TestCustomer.test_blocked_customer_can_make_returns`

---

<a id="e-sell-order-004"></a>

### E-SELL-ORDER-004 · Choose customer key

`naming` · trigger `autoname` · applies to Customer · confidence high

Use the customer name procedure for Customer Name mode and the series allocator for Naming Series mode. For any other global choice use the document metadata naming options.

**Conditions**

- Use the customer name procedure for Customer Name mode and the series allocator for Naming Series mode.
- For any other global choice use the document metadata naming options.

**Settings**

- Global `cust_master_name` selects the naming method.

**Evidence** [customer.py L127–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L127-L134) `Customer.autoname`

---

<a id="e-sell-order-005"></a>

### E-SELL-ORDER-005 · Disambiguate names

`naming` · trigger `autoname` · applies to Customer · confidence high

When customers are named by customer name, the name is trimmed and stored back in `customer_name`. If no customer with that key exists, or the record is being imported, the trimmed name is the key. On a collision the highest number among keys of the form name, space, hyphen, space, suffix is found (PostgreSQL reads trailing digits, other databases cast the last space-separated part to an unsigned integer; no match counts as 0), one is added, and the key becomes the name with that suffix. The user is told the name was changed.

**Refused when**

- An empty customer name after trimming is refused as mandatory.

**Porting notes**

- The maximum query does not lock the prefix. Concurrent allocations can collide and LIKE wildcards in names can broaden matches.

**Evidence** [customer.py L136–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L136-L188) `Customer.get_customer_name`

**Tests cited** `TestCustomer.test_duplicate_customer`

---

<a id="e-sell-order-006"></a>

### E-SELL-ORDER-006 · Customer validation order

`automation` · trigger `validate` · applies to Customer · confidence high

Customer validation runs in this order. It records whether the record is new and remembers the current `lead_name`; checks the customer group; when `customer_primary_address` has changed, renders it into `primary_address` (with a permission check on the address unless permissions are ignored); checks lead reuse, party accounts, duplicate credit limit companies and changed credit limits; selects a loyalty program; flags a group change; checks the bank account, internal customer status, primary contact and address links and prospect reuse; grants portal roles; checks account currencies and the selling price list; restores the loyalty tier; and finally checks the sales team total.

**Edge cases**

- Clearing the primary address also changes the value, so the rendered address text is replaced by the empty result.

**Evidence** [customer.py L194–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L194-L214) `Customer.validate`; [customer.py L216–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L216-L224) `Customer.validate`

**Tests cited** `TestCustomer.test_primary_address_text_follows_primary_address`

---

<a id="e-sell-order-007"></a>

### E-SELL-ORDER-007 · Leaf customer group

`validation` · trigger `validate` · applies to Customer · confidence high

When a group is provided read its group flag. Leave a missing group alone and accept a leaf.

**Conditions**

- When a group is provided read its group flag.

**Refused when**

- Reject a grouping node and direct the user to a leaf.

**Edge cases**

- Leave a missing group alone and accept a leaf.

**Evidence** [customer.py L197–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L197-L197) `Customer.validate`; [customer.py L493–502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L493-L502) `Customer.validate_customer_group`

---

<a id="e-sell-order-008"></a>

### E-SELL-ORDER-008 · Lead reuse

`validation` · trigger `validate` · applies to Customer · confidence high

Only on insertion with a lead, look for any customer referencing that lead. Edits bypass this duplicate check.

**Conditions**

- Only on insertion with a lead, look for any customer referencing that lead.

**Refused when**

- Reject an existing conversion and link to the customer.

**Evidence** [customer.py L202–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L202-L202) `Customer.validate`; [customer.py L226–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L226-L236) `Customer.validate_lead_not_converted`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-order-009"></a>

### E-SELL-ORDER-009 · Prospect reuse

`validation` · trigger `validate` · applies to Customer · confidence high

For a new customer with a prospect, search customers by that prospect. Skip this check on edits or without a prospect.

**Conditions**

- For a new customer with a prospect, search customers by that prospect.
- Skip this check on edits or without a prospect.

**Refused when**

- Reject an existing conversion, identifying the other customer only with read permission.

**Evidence** [customer.py L211–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L211-L211) `Customer.validate`; [customer.py L478–491](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L478-L491) `Customer.validate_prospect_not_converted`

---

<a id="e-sell-order-010"></a>

### E-SELL-ORDER-010 · Party account rows

`validation` · trigger `validate` · applies to Customer · confidence high

Process each customer account row once per company. Check both the ordinary and advance account when present, first for company, group and disabled status and then for the account type configured for the party.

**Conditions**

- Process each customer account row once per company.
- Check both the ordinary and advance account when present, first for company, group and disabled status and then for the account type configured for the party.

**Refused when**

- Reject a repeated company as a duplicate account assignment.
- Reject a different company and identify the row and required company.
- Reject a group and require a single account.
- Reject a disabled account by row.
- Reject a wrong account type and identify the required type.

**Evidence** [customer.py L203–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L203-L203) `Customer.validate`; [party.py L716–742](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L716-L742) `validate_party_account_rows`; [party.py L744–753](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L744-L753) `validate_party_account_type`; [accounts_controller.py L4000–4016](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4000-L4016) `validate_account_head`

---

<a id="e-sell-order-011"></a>

### E-SELL-ORDER-011 · Existing ledger currency

`validation` · trigger `validate` · applies to Customer · confidence high

Each customer account row is compared with the currency of earlier ledger entries. The account currency is taken from the row account, or resolved from the party account when the row has none, and compared with that of the first submitted, uncancelled general ledger row of this customer in the row company (no explicit ordering). Separately, when the customer has a `default_currency` and the row itself names a receivable account with a currency, the billing currency must equal that account currency or the company currency; the company currency is that of the default company, or of the row company when no default company is set.

**Conditions**

- The billing currency comparison is skipped for a row without its own receivable account, even though the ledger comparison still resolves one.

**Refused when**

- Reject a conflict with existing ledger currency and require that currency.
- Reject billing currency outside both choices and explain the allowed pair.

**Edge cases**

- The ledger currency is cached per party type, party and company and looked up again while nothing is found.

**Evidence** [customer.py L203–203](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L203-L203) `Customer.validate`; [party.py L690–713](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L690-L713) `validate_party_accounts`; [party.py L669–687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L669-L687) `validate_party_gle_currency`; [party.py L621–642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L621-L642) `get_party_gle_currency`

---

<a id="e-sell-order-012"></a>

### E-SELL-ORDER-012 · Receivable and advance pair

`validation` · trigger `validate` · applies to Customer · confidence high

For each customer company row compare each present account currency to the billing and row company currencies. If both accounts have currencies they must also agree with each other.

**Conditions**

- For each customer company row compare each present account currency to the billing and row company currencies.
- If both accounts have currencies they must also agree with each other.

**Refused when**

- Reject a receivable outside the two allowed currencies and identify them.
- Reject an advance outside those choices and identify them.
- Reject mismatched account currencies and identify the pair and company.

**Evidence** [customer.py L213–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L213-L213) `Customer.validate`; [transaction_base.py L363–424](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L363-L424) `TransactionBase.validate_currency_for_receivable_payable_and_advance_account`

---

<a id="e-sell-order-013"></a>

### E-SELL-ORDER-013 · Selling price list

`validation` · trigger `validate` · applies to Customer · confidence high

If a default price list is present require its cached selling flag to coerce to a nonzero integer. Skip a blank list.

**Conditions**

- If a default price list is present require its cached selling flag to coerce to a nonzero integer.
- Skip a blank list.

**Refused when**

- Reject a list unavailable for selling and identify the list.

**Edge cases**

- Skip a blank list.

**Evidence** [customer.py L214–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L214-L214) `Customer.validate`; [price_list.py L148–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/price_list/price_list.py#L148-L158) `validate_default_price_list_side`

**Tests cited** `TestCustomer.test_buying_price_list_cannot_be_customer_default`

---

<a id="e-sell-order-014"></a>

### E-SELL-ORDER-014 · Restore loyalty tier

`defaulting` · trigger `validate` · applies to Customer · confidence high

For an existing customer with a prior snapshot, restore its tier only when the program stayed the same and the new tier is empty. Otherwise retain the incoming tier.

**Conditions**

- For an existing customer with a prior snapshot, restore its tier only when the program stayed the same and the new tier is empty.
- Otherwise retain the incoming tier.

**Edge cases**

- For an existing customer with a prior snapshot, restore its tier only when the program stayed the same and the new tier is empty.
- Otherwise retain the incoming tier.

**Evidence** [customer.py L217–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L217-L219) `Customer.validate`

---

<a id="e-sell-order-015"></a>

### E-SELL-ORDER-015 · Sales allocation total

`validation` · trigger `validate` · applies to Customer · confidence high

For a nonempty sales team sum each floating allocation and round only the sum at the child allocation field precision under [E-SELL-ORDER-001](/kb/rules/e-sell-order-1/#e-sell-order-001). An empty team bypasses the check.

**Conditions**

- For a nonempty sales team sum each floating allocation and round only the sum at the child allocation field precision under [E-SELL-ORDER-001](/kb/rules/e-sell-order-1/#e-sell-order-001).

**Refused when**

- Reject a rounded total other than 100 and require full allocation.

**Edge cases**

- An empty team bypasses the check.

**Formula**

Rounded sum of `allocated_percentage` = 100.

**Evidence** [customer.py L221–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L221-L224) `Customer.validate`

---

<a id="e-sell-order-016"></a>

### E-SELL-ORDER-016 · Replace defaults with customer group details

`defaulting` · trigger `api:erpnext.selling.doctype.customer.customer.Customer.get_customer_group_details` · applies to Customer · confidence high

The POST method `get_customer_group_details` loads the customer's group and empties the customer's `accounts`, `credit_limits`, `payment_terms` and `default_price_list`. It then copies each group account row (company, `account`, `advance_account`) and each group credit row (company, `credit_limit`, `overdue_billing_threshold`, `bypass_credit_limit_check`), and copies `payment_terms` and `default_price_list` when the group has them. The customer is saved even when the group supplied nothing, so the earlier values are lost in that case.

**Edge cases**

- A group table with no rows is skipped, so the matching customer table stays empty because it was cleared first.
- The action ends with a full save, so every customer validation runs on the copied values.

**Evidence** [customer.py L238–266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L238-L266) `Customer.get_customer_group_details`

**Tests cited** `TestCustomer.test_get_customer_group_details`

---

<a id="e-sell-order-017"></a>

### E-SELL-ORDER-017 · Propagate group changes

`state` · trigger `on_update` · applies to Customer · confidence high

Validation clears the request-wide group change flag and sets it when a saved customer's `customer_group` differs from the stored one. On update, when the flag is set, every other document type that has both a link field to Customer and a link field to Customer Group has its group field overwritten with the new group on all records of this customer that hold a different value. Lead, Opportunity, POS Profile, Tax Rule and Pricing Rule are left out, as are single document types.

**Edge cases**

- The overwrite is a direct database update filtered only by customer and the differing value, so submitted and cancelled records change too and no validations or hooks run on them.

**Porting notes**

- The flag is request scoped, so nested saves can change it.

**Evidence** [customer.py L268–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L268-L273) `Customer.check_customer_group_change`; [customer.py L358–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L358-L358) `Customer.on_update`; [customer.py L366–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L366-L371) `Customer.update_customer_groups`; [rename_doc.py L10–29](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/rename_doc.py#L10-L29) `update_linked_doctypes`; [rename_doc.py L46–61](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/rename_doc.py#L46-L61) `get_fetch_fields`

---

<a id="e-sell-order-018"></a>

### E-SELL-ORDER-018 · Company bank ownership

`validation` · trigger `validate` · applies to Customer · confidence high

A customer's default bank account must be a company bank account: its `is_company_account` flag is read and must be true.

**Conditions**

- A default bank account is set.

**Refused when**

- A default bank account whose company account flag is off or cannot be found is refused, saying that the named account is not a company bank account.

**Edge cases**

- A blank default bank account is not checked.

**Evidence** [customer.py L275–283](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L275-L283) `Customer.validate_default_bank_account`

---

<a id="e-sell-order-019"></a>

### E-SELL-ORDER-019 · Unique internal representation

`validation` · trigger `validate` · applies to Customer · confidence high

Clear the represented company for an external customer. Leave disabled internal customers alone. For enabled internal customers search for another enabled internal customer representing the same company, excluding the current key.

**Conditions**

- Clear the represented company for an external customer.
- For enabled internal customers search for another enabled internal customer representing the same company, excluding the current key.

**Refused when**

- Reject a match with a link and require disabling the other representative.

**Evidence** [customer.py L285–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L285-L314) `Customer.validate_internal_customer`

---

<a id="e-sell-order-020"></a>

### E-SELL-ORDER-020 · Primary links

`validation` · trigger `validate` · applies to Customer · confidence high

For each nonempty changed primary contact or address fetch all Dynamic Link pairs by parent type and name. Require one matching this customer or, only for new customers, its lead, opportunity or prospect. Unchanged links bypass this check.

**Conditions**

- For each nonempty changed primary contact or address fetch all Dynamic Link pairs by parent type and name.
- Require one matching this customer or, only for new customers, its lead, opportunity or prospect.

**Refused when**

- Reject an unlinked selection and identify the offending record and customer.

**Edge cases**

- Unchanged links bypass this check.

**Evidence** [customer.py L316–327](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L316-L327) `Customer.validate_primary_contact_and_address`; [customer.py L329–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L329-L344) `Customer.is_linked_to_self`

---

<a id="e-sell-order-021"></a>

### E-SELL-ORDER-021 · Customer update sequence

`automation` · trigger `on_update` · applies to Customer · confidence high

On update the customer runs, in order: the check against Customer Group names, primary contact creation, primary address creation, the lead status update if `lead_name` differs from the value remembered at validation, then for a newly inserted customer the linking of lead, opportunity and prospect contacts and addresses and the copying of lead history, then group propagation and portal user contact links.

**Edge cases**

- Validation remembers the value of `lead_name` that is about to be saved, so merely choosing or changing the lead on an existing customer does not by itself run the lead status update; on insert it runs from the after-insert step ([E-SELL-ORDER-028](/kb/rules/e-sell-order-1/#e-sell-order-028)).

**Porting notes**

- If a lead attached after creation should be converted, compare with the previously stored lead rather than with the incoming one.

**Evidence** [customer.py L346–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L346-L360) `Customer.on_update`; [customer.py L194–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L194-L196) `Customer.validate`; [customer.py L190–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L190-L192) `Customer.after_insert`

---

<a id="e-sell-order-022"></a>

### E-SELL-ORDER-022 · Portal roles

`permission` · trigger `validate` · applies to Customer · confidence high

For each newly added portal user lacking Customer, a System Manager grants the role and sees confirmation. Other operators get a reminder to assign it. Existing rows and users already assigned the role are skipped.

**Conditions**

- For each newly added portal user lacking Customer, a System Manager grants the role and sees confirmation.
- Existing rows and users already assigned the role are skipped.

**Edge cases**

- Existing rows and users already assigned the role are skipped.

**Evidence** [customer.py L362–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L362-L364) `Customer.add_role_for_user`; [website_list_for_contact.py L354–374](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L354-L374) `add_role_for_portal_user`

---

<a id="e-sell-order-023"></a>

### E-SELL-ORDER-023 · Portal contact linkage

`automation` · trigger `on_update` · applies to Customer · confidence high

Skip an empty or unchanged set of nonblank portal users. Find distinct contacts whose user, lowercased email or lowercased child email belongs to the new set. Exclude existing customer links, recheck each remaining contact and append a missing link, saving without permission checks. Removed users cause no unlink here.

**Conditions**

- Skip an empty or unchanged set of nonblank portal users.
- Exclude existing customer links, recheck each remaining contact and append a missing link, saving without permission checks.

**Edge cases**

- Skip an empty or unchanged set of nonblank portal users.
- Exclude existing customer links, recheck each remaining contact and append a missing link, saving without permission checks.

**Evidence** [customer.py L360–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L360-L360) `Customer.on_update`; [website_list_for_contact.py L377–434](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/website_list_for_contact.py#L377-L434) `link_portal_users_to_contacts`

**Tests cited** `TestCustomer.test_portal_user_contact_link`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-order-024"></a>

### E-SELL-ORDER-024 · Primary contact creation

`automation` · trigger `on_update` · applies to Customer · confidence high

When a customer is saved and `customer_primary_contact` is already set, that contact is marked as primary through a normal document save. When it is empty and no contact is linked to the customer's lead, a contact is created if any of `mobile_no`, `email_id`, `first_name` or `last_name` is filled; its name is stored as the primary contact together with the customer's mobile and email by direct database writes.

**Edge cases**

- When the lead already has a contact, none is created and none is selected as primary here; the lead contact is only linked to the customer afterwards.
- Marking the existing contact primary happens on every customer update and saves the contact with the current user's permissions and the contact's own validations, so a user who cannot write that contact is blocked.

**Evidence** [customer.py L373–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L373-L381) `Customer.create_primary_contact`; [customer.py L383–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L383-L390) `Customer.lead_has_contact`; [client.py L238–248](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/client.py#L238-L248) `set_value`; [__init__.py L745–749](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L745-L749) `set_value`

---

<a id="e-sell-order-025"></a>

### E-SELL-ORDER-025 · Build party contact

`automation` · trigger `called-by:create_primary_contact` · applies to Customer · confidence high

Link a new contact to the supplied party, primary by default. Use customer type and name for Customer and supplier fields otherwise. Parse an Individual name into parts, otherwise set company name. Add supplied primary email and primary mobile, override first and last names independently if provided, then insert passing the permission override when flags exist and return the contact.

**Conditions**

- Use customer type and name for Customer and supplier fields otherwise.
- Parse an Individual name into parts, otherwise set company name.
- Add supplied primary email and primary mobile, override first and last names independently if provided, then insert passing the permission override when flags exist and return the contact.

**Edge cases**

- Use customer type and name for Customer and supplier fields otherwise.
- Parse an Individual name into parts, otherwise set company name.
- Add supplied primary email and primary mobile, override first and last names independently if provided, then insert passing the permission override when flags exist and return the contact.

**Evidence** [customer.py L1104–1146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1104-L1146) `make_contact`

---

<a id="e-sell-order-026"></a>

### E-SELL-ORDER-026 · Individual name parts

`defaulting` · trigger `called-by:make_contact` · applies to Customer · confidence high

Split on whitespace. Use the first token as given name, the last as surname only for multiple tokens and join intervening tokens with spaces only for more than two. Missing middle and surname are null. An empty token list has no first element.

**Conditions**

- Split on whitespace.
- Use the first token as given name, the last as surname only for multiple tokens and join intervening tokens with spaces only for more than two.

**Edge cases**

- Missing middle and surname are null.
- An empty token list has no first element.

**Evidence** [customer.py L1223–1230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1223-L1230) `parse_full_name`

**Tests cited** `TestCustomer.test_parse_full_name`

---

<a id="e-sell-order-027"></a>

### E-SELL-ORDER-027 · Primary address creation

`automation` · trigger `on_update` · applies to Customer · confidence high

On the insert of a customer that carries `address_line1`, an address is created: titled with the customer name, holding both address lines, city, state, postal code and country, flagged primary and shipping, linked to the customer and inserted with the permission override when the record carries flags. Its name is written to `customer_primary_address` and its rendered text to `primary_address` by direct database writes. In every other update, an already selected primary address is marked as primary through a normal document save.

**Refused when**

- Creating the address is refused when city or country is missing, listing the missing fields.

**Edge cases**

- Rendering the new address text checks the current user's permission on the address.
- Marking the selected address primary repeats on every customer update and saves the address with the current user's permissions.

**Evidence** [customer.py L392–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L392-L402) `Customer.create_primary_address`; [customer.py L1149–1185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1149-L1185) `make_address`; [address.py L172–181](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L172-L181) `render_address`; [client.py L238–248](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/client.py#L238-L248) `set_value`

**Tests cited** `TestCustomer.test_primary_address_text_follows_primary_address`

---

<a id="e-sell-order-028"></a>

### E-SELL-ORDER-028 · Lead conversion

`state` · trigger `after_insert` · applies to Customer · confidence medium

Conversion of the lead runs after a customer is inserted (and on update only if `lead_name` differs from the value remembered at validation). Without a lead nothing happens. The lead is set to Converted by a direct database write; if the lead is listed on a prospect, that row is refreshed with the lead's name, email, mobile, owner and status. Then every Quotation and Opportunity addressed to this lead that the user may write is re-pointed: the party type becomes Customer and `party_name` the new customer.

**Edge cases**

- Records the user cannot write stay addressed to the lead without any message.
- The re-pointing is a direct database update that repeats the lead filter, applies to records of any document status and runs no validations.

**Evidence** [customer.py L190–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L190-L192) `Customer.after_insert`; [customer.py L351–352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L351-L352) `Customer.on_update`; [customer.py L404–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L404-L414) `Customer.update_lead_status`; [customer.py L416–429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L416-L429) `Customer.link_lead_records`; [lead.py L219–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/doctype/lead/lead.py#L219-L232) `Lead.update_prospect`; [customer.py L194–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L194-L196) `Customer.validate`

---

<a id="e-sell-order-029"></a>

### E-SELL-ORDER-029 · Inherit relations

`automation` · trigger `on_update` · applies to Customer · confidence high

Only on the new customer, visit each populated lead, opportunity and prospect. For all linked addresses and contacts add a customer link unless present and save with the customer permission override.

**Conditions**

- Only on the new customer, visit each populated lead, opportunity and prospect.
- For all linked addresses and contacts add a customer link unless present and save with the customer permission override.

**Evidence** [customer.py L354–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L354-L356) `Customer.on_update`; [customer.py L431–456](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L431-L456) `Customer.link_address_and_contact`

---

<a id="e-sell-order-030"></a>

### E-SELL-ORDER-030 · Lead history

`automation` · trigger `on_update` · applies to Customer · confidence high

For a newly inserted customer with a lead, when CRM Settings `carry_forward_communication_and_comments` is on, the lead's comments are copied to the customer and the lead's communications are linked to it.

**Settings**

- CRM Settings `carry_forward_communication_and_comments` enables inheritance.

**Edge cases**

- Unless the save ignores permissions, each of the two copies is skipped without any message when the user may not read the lead.

**Evidence** [customer.py L354–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L354-L356) `Customer.on_update`; [customer.py L458–467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L458-L467) `Customer.copy_communication`; [utils.py L211–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L211-L213) `can_read_source`; [utils.py L52–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L52-L54) `copy_comments`; [utils.py L69–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/crm/utils.py#L69-L71) `link_communications`

---

<a id="e-sell-order-031"></a>

### E-SELL-ORDER-031 · Customer and group namespace

`validation` · trigger `before_rename` · applies to Customer · confidence high

At rename check the proposed key, and on update check the current key. Look for any Customer Group with that name.

**Conditions**

- At rename check the proposed key, and on update check the current key.
- Look for any Customer Group with that name.

**Refused when**

- Refuse a matching group key and ask for a different customer or group name.

**Evidence** [customer.py L347–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L347-L347) `Customer.on_update`; [customer.py L469–476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L469-L476) `Customer.validate_name_with_customer_group`; [customer.py L554–555](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L554-L555) `Customer.before_rename`

---

<a id="e-sell-order-032"></a>

### E-SELL-ORDER-032 · Unique limit rows

`validation` · trigger `validate` · applies to Customer · confidence high

Track company keys across the credit table, including blank keys. Only the first occurrence of each passes.

**Conditions**

- Only the first occurrence of each passes.

**Refused when**

- Reject a repeated company and identify its duplicate credit limit.

**Edge cases**

- Track company keys across the credit table, including blank keys.

**Evidence** [customer.py L504–509](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L504-L509) `Customer.validate_duplicate_credit_limit_company`

---

<a id="e-sell-order-033"></a>

### E-SELL-ORDER-033 · Changed credit limits

`validation` · trigger `validate` · applies to Customer · confidence high

Skip local documents and empty credit tables. Compare persisted limits selected by parent ordered by company with incoming limits sorted by company, comparing only limit values. If different, check every nonzero floating limit against that company’s exposure, using delivered-only order exposure when its bypass flag is set. Equality passes.

**Conditions**

- Skip local documents and empty credit tables.
- Compare persisted limits selected by parent ordered by company with incoming limits sorted by company, comparing only limit values.
- If different, check every nonzero floating limit against that company’s exposure, using delivered-only order exposure when its bypass flag is set.

**Refused when**

- Refuse a limit below exposure and give the minimum amount.

**Edge cases**

- Skip local documents and empty credit tables.

**Evidence** [customer.py L511–542](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L511-L542) `Customer.validate_credit_limit_on_change`

**Tests cited** `TestCustomer.test_customer_credit_limit_on_change`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-order-034"></a>

### E-SELL-ORDER-034 · Delete customer relations

`state` · trigger `on_trash` · applies to Customer · confidence high

Null any primary contact and address keys. For each contact and address linked to this customer delete the record if it has one link, otherwise remove the first matching link and save. Reset a referenced lead to Interested.

**Conditions**

- For each contact and address linked to this customer delete the record if it has one link, otherwise remove the first matching link and save.

**Edge cases**

- Null any primary contact and address keys.
- For each contact and address linked to this customer delete the record if it has one link, otherwise remove the first matching link and save.

**Evidence** [customer.py L544–552](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L544-L552) `Customer.on_trash`; [address_and_contact.py L142–161](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/address_and_contact.py#L142-L161) `delete_contact_and_address`

**Tests cited** `TestCustomer.test_delete_customer_contact`

---

<a id="e-sell-order-035"></a>

### E-SELL-ORDER-035 · Merge and rename

`naming` · trigger `before_rename` · applies to Customer · confidence high

For merges only compare both customers in every company using the first submitted uncancelled ledger currency per party and company without explicit ordering. Missing currency on either side passes. After rename write the new key as display name only in customer name mode.

**Conditions**

- For merges only compare both customers in every company using the first submitted uncancelled ledger currency per party and company without explicit ordering.
- Missing currency on either side passes.
- After rename write the new key as display name only in customer name mode.

**Settings**

- Global `cust_master_name` controls display name synchronization.

**Refused when**

- Refuse two existing different ledger currencies and identify the company and parties.

**Edge cases**

- Missing currency on either side passes.

**Evidence** [customer.py L554–557](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L554-L557) `Customer.before_rename`; [customer.py L559–561](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L559-L561) `Customer.after_rename`; [party.py L1252–1267](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L1252-L1267) `validate_party_currency_before_merging`; [party.py L621–642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L621-L642) `get_party_gle_currency`

**Tests cited** `TestCustomer.test_rename`

---

<a id="e-sell-order-036"></a>

### E-SELL-ORDER-036 · Loyalty eligibility

`defaulting` · trigger `validate` · applies to Customer · confidence high

Return names of all automatic opt-in programs beginning by today and ending today or later, treating a null end as 2500-01-01. Each specified group and territory must contain the customer value in its own node or descendants, independent of viewer permissions. During validation keep an existing choice, assign a sole match, prompt for manual choice on multiple matches and leave empty if none.

**Conditions**

- Each specified group and territory must contain the customer value in its own node or descendants, independent of viewer permissions.
- During validation keep an existing choice, assign a sole match, prompt for manual choice on multiple matches and leave empty if none.

**Edge cases**

- A program without an end date counts as running until 2500-01-01.
- The lookup applies no company condition.

**Evidence** [customer.py L563–578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L563-L578) `Customer.set_loyalty_program`; [customer.py L675–700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L675-L700) `get_loyalty_programs`; [customer.py L703–705](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L703-L705) `get_nested_links`

---

<a id="e-sell-order-037"></a>

### E-SELL-ORDER-037 · Make a quotation from a customer

`integration` · trigger `api:erpnext.selling.doctype.customer.customer.make_quotation` · applies to Customer · confidence high

Making a quotation from a customer creates a Quotation whose `party_name` is the customer name and whose `quotation_to` is Customer. The customer default price list becomes `selling_price_list` and the default currency becomes `currency`, each only when set. Missing values are then filled, other charges set and taxes and totals calculated, and the unsaved document is returned.

**Edge cases**

- Nothing is inserted, and the mapping itself does not test whether the customer is disabled or on hold.

**Evidence** [customer.py L581–604](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L581-L604) `make_quotation`

**Tests cited** `TestCustomer.test_quotation_from_customer_uses_actual_exchange_rate`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-order-038"></a>

### E-SELL-ORDER-038 · Start opportunity

`integration` · trigger `api:erpnext.selling.doctype.customer.customer.make_opportunity` · applies to Customer · confidence high

Map customer key to party and customer document type to opportunity source. Populate address and contact on the optional mapped target and return it.

**Conditions**

- Populate address and contact on the optional mapped target and return it.

**Edge cases**

- Populate address and contact on the optional mapped target and return it.

**Evidence** [customer.py L607–628](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L607-L628) `make_opportunity`; [customer.py L609–610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L609-L610) `make_opportunity.set_missing_values`

---

<a id="e-sell-order-039"></a>

### E-SELL-ORDER-039 · Start payment

`integration` · trigger `api:erpnext.selling.doctype.customer.customer.make_payment_entry` · applies to Customer · confidence high

Map customer key to payment party, populate address and contact on the optional target, then set party type to Customer and party display name to the party key. Return the mapped entry.

**Conditions**

- Map customer key to payment party, populate address and contact on the optional target, then set party type to Customer and party display name to the party key.

**Edge cases**

- Return the mapped entry.

**Evidence** [customer.py L631–653](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L631-L653) `make_payment_entry`; [customer.py L633–634](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L633-L634) `make_payment_entry.set_missing_values`

---

<a id="e-sell-order-040"></a>

### E-SELL-ORDER-040 · Party contact defaults

`defaulting` · trigger `called-by:_set_missing_values` · applies to Customer · confidence medium

When an Opportunity or Payment Entry is mapped from a customer, the address is the customer's primary address; if that is empty or disabled, the enabled address linked to the customer that sorts first by its primary flag. The contact is the customer's primary contact or, when empty, a linked contact flagged primary, else the first linked contact. A found address is written to `customer_address`; a found contact to `contact_person` with its full name, email and mobile.

**Edge cases**

- The chosen primary contact is used as it is; only the address is checked for being disabled.
- With no address or no contact found, the corresponding fields are left untouched.

**Evidence** [customer.py L656–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L656-L672) `_set_missing_values`; [address.py L148–160](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L148-L160) `get_default_address`; [contact.py L362–368](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/contact/contact.py#L362-L368) `get_default_contact`

---

<a id="e-sell-order-041"></a>

### E-SELL-ORDER-041 · Search primary contact or address

`permission` · trigger `api:erpnext.selling.doctype.customer.customer.get_customer_primary` · applies to Customer · confidence high

The search behind the primary contact and address pickers accepts only Contact or Address as the type and requires permission on the named Customer. It returns the names of records of that type which have a Dynamic Link to the customer of link type Customer and whose name contains the search text, adding the email for contacts. It applies no ordering, paging or separate permission filter on the contacts or addresses.

**Refused when**

- A type other than Contact or Address is refused as invalid with a permission error.
- A customer the user has no permission for is refused.

**Evidence** [customer.py L1188–1220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1188-L1220) `get_customer_primary`

---

<a id="e-sell-order-042"></a>

### E-SELL-ORDER-042 · Credit precedence

`defaulting` · trigger `called-by:get_credit_limit` · applies to Customer, Customer Credit Limit · confidence high

Start with zero and no bypass. For a supplied customer read its company limit and bypass by parent type. Only for a zero or missing limit try the cached customer group’s company row and combine both bypass flags by logical OR. If still zero or no customer use the cached company limit. The two accessors return the numeric and boolean parts independently.

**Conditions**

- Start with zero and no bypass.
- For a supplied customer read its company limit and bypass by parent type.
- Only for a zero or missing limit try the cached customer group’s company row and combine both bypass flags by logical OR.
- If still zero or no customer use the cached company limit.

**Settings**

- `bypass_credit_limit_check` survives fallback from the customer row. Company `credit_limit` is the final fallback.

**Edge cases**

- Start with zero and no bypass.
- Only for a zero or missing limit try the cached customer group’s company row and combine both bypass flags by logical OR.
- If still zero or no customer use the cached company limit.
- The two accessors return the numeric and boolean parts independently.

**Evidence** [customer.py L1064–1065](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1064-L1065) `get_credit_limit`; [customer.py L1068–1069](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1068-L1069) `is_sales_order_credit_check_bypassed`; [customer.py L1072–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1072-L1101) `get_credit_limit_settings`

**Tests cited** `TestCustomer.test_customer_credit_limit`, `TestCustomer.test_overdue_threshold_row_without_credit_limit`

---

<a id="e-sell-order-043"></a>

### E-SELL-ORDER-043 · Total credit exposure

`calculation` · trigger `called-by:get_customer_outstanding` · applies to Customer, Customer Credit Limit · confidence high

Combine uncancelled general ledger customer debits less credits for the company with the order and independent delivery exposures. Only the ledger term is filtered by an optional cost centre and descendants using inclusive cached tree bounds. Missing sums contribute zero. The order exclusion flag switches to delivered-only calculation.

**Conditions**

- Combine uncancelled general ledger customer debits less credits for the company with the order and independent delivery exposures.
- Only the ledger term is filtered by an optional cost centre and descendants using inclusive cached tree bounds.
- The order exclusion flag switches to delivered-only calculation.

**Edge cases**

- Missing sums contribute zero.

**Formula**

Exposure = sum of debit − sum of credit + order exposure + delivery exposure.

**Evidence** [customer.py L921–944](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L921-L944) `get_customer_outstanding`; [customer.py L1016–1019](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1016-L1019) `get_customer_outstanding`

**Tests cited** `TestCustomer.test_customer_credit_limit`, `TestCustomerOverview.test_credit_used_counts_unbilled_orders`

---

<a id="e-sell-order-044"></a>

### E-SELL-ORDER-044 · Unbilled orders

`calculation` · trigger `called-by:get_sales_order_outstanding` · applies to Customer, Customer Credit Limit · confidence high

In ordinary mode sum the unbilled company-currency fraction of submitted orders for this customer and company with billing below 100 percent and status other than Closed. An empty aggregate yields zero.

**Conditions**

- In ordinary mode sum the unbilled company-currency fraction of submitted orders for this customer and company with billing below 100 percent and status other than Closed.

**Edge cases**

- An empty aggregate yields zero.

**Formula**

Sum of `base_grand_total` × (100 − `per_billed`) / 100.

**Evidence** [customer.py L1022–1032](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1022-L1032) `get_sales_order_outstanding`; [customer.py L1057–1061](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1057-L1061) `get_sales_order_outstanding`

**Tests cited** `TestCustomerOverview.test_credit_used_counts_unbilled_orders`

---

<a id="e-sell-order-045"></a>

### E-SELL-ORDER-045 · Delivered order exposure

`calculation` · trigger `called-by:get_sales_order_outstanding` · applies to Customer, Customer Credit Limit · confidence high

In delivered-only mode join submitted nonclosed orders below full billing for this company and customer to their lines. Require positive base net total, line amount and delivered quantity. Sum only the positive excess of delivered fraction over billed fraction weighted by the line share of base grand total. Return zero for a missing sum.

**Conditions**

- In delivered-only mode join submitted nonclosed orders below full billing for this company and customer to their lines.
- Require positive base net total, line amount and delivered quantity.
- Sum only the positive excess of delivered fraction over billed fraction weighted by the line share of base grand total.
- Return zero for a missing sum.

**Edge cases**

- Return zero for a missing sum.

**Porting notes**

- There is no explicit nonzero ordered quantity guard.

**Formula**

Sum of max(`delivered_qty` / `qty` − `billed_amt` / `amount`, 0) × `base_net_amount` / `base_net_total` × `base_grand_total`.

**Evidence** [customer.py L1022–1056](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1022-L1056) `get_sales_order_outstanding`; [customer.py L1060–1061](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1060-L1061) `get_sales_order_outstanding`

---

<a id="e-sell-order-046"></a>

### E-SELL-ORDER-046 · Net billed delivery quantities

`calculation` · trigger `called-by:get_customer_outstanding` · applies to Customer, Customer Credit Limit · confidence high

For the same customer and company, sum submitted invoice line stock quantities by delivery detail. Include nonreturns and credits flagged to change delivery billing. On returns only, if the referenced detail belongs to a submitted return delivery, prefer its original detail when nonnull so the credit offsets the original row.

**Conditions**

- For the same customer and company, sum submitted invoice line stock quantities by delivery detail.
- On returns only, if the referenced detail belongs to a submitted return delivery, prefer its original detail when nonnull so the credit offsets the original row.

**Edge cases**

- On returns only, if the referenced detail belongs to a submitted return delivery, prefer its original detail when nonnull so the credit offsets the original row.

**Formula**

Billed quantity per resolved detail = sum of signed `stock_qty`.

**Evidence** [customer.py L945–975](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L945-L975) `get_customer_outstanding`

---

<a id="e-sell-order-047"></a>

### E-SELL-ORDER-047 · Independent delivery exposure

`calculation` · trigger `called-by:get_customer_outstanding` · applies to Customer, Customer Credit Limit · confidence high

Use submitted customer and company deliveries outside Closed and Stopped with positive base net total and neither order nor invoice references on the line, accepting null or empty references. Left join billed stock from [E-SELL-ORDER-046](/kb/rules/e-sell-order-1/#e-sell-order-046) and default absent billed and returned quantities to zero. Include only stock exceeding their sum. Prorate the base grand total and return zero for an empty sum.

**Conditions**

- Use submitted customer and company deliveries outside Closed and Stopped with positive base net total and neither order nor invoice references on the line, accepting null or empty references.
- Include only stock exceeding their sum.
- Prorate the base grand total and return zero for an empty sum.

**Edge cases**

- Use submitted customer and company deliveries outside Closed and Stopped with positive base net total and neither order nor invoice references on the line, accepting null or empty references.
- Left join billed stock from [E-SELL-ORDER-046](/kb/rules/e-sell-order-1/#e-sell-order-046) and default absent billed and returned quantities to zero.
- Prorate the base grand total and return zero for an empty sum.

**Formula**

Sum of `base_net_amount` × (`stock_qty` − `billed_qty` − `returned_qty`) / `stock_qty` / `base_net_total` × `base_grand_total`.

**Evidence** [customer.py L976–1019](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L976-L1019) `get_customer_outstanding`

---

<a id="e-sell-order-048"></a>

### E-SELL-ORDER-048 · Credit comparison

`calculation` · trigger `called-by:check_credit_limit` · applies to Customer, Customer Credit Limit · confidence high

Skip a false limit. Compute company exposure with the caller’s order exclusion choice, off by default. Add only positive extra amounts, and only then round at the credit limit field precision for company currency using [E-SELL-ORDER-001](/kb/rules/e-sell-order-1/#e-sell-order-001). Trigger override handling only for a positive limit strictly below exposure.

**Conditions**

- Skip a false limit.
- Compute company exposure with the caller’s order exclusion choice, off by default.
- Add only positive extra amounts, and only then round at the credit limit field precision for company currency using [E-SELL-ORDER-001](/kb/rules/e-sell-order-1/#e-sell-order-001).
- Trigger override handling only for a positive limit strictly below exposure.

**Formula**

Compared amount = exposure when `extra_amount` is nonpositive, otherwise rounded exposure plus extra taken together.

**Evidence** [customer.py L715–731](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L715-L731) `check_credit_limit`

**Tests cited** `TestCustomer.test_customer_credit_limit`, `TestCustomer.test_customer_credit_limit_after_submit`

---

<a id="e-sell-order-049"></a>

### E-SELL-ORDER-049 · Override exceeded credit

`permission` · trigger `called-by:check_credit_limit` · applies to Customer, Customer Credit Limit · confidence high

For a crossed positive limit, allow a user holding the configured controller role. Otherwise find users of that role or Sales Master Manager when unset. Show formatted addresses with parentheses in place of angle brackets. Offer the email action with customer and company only with customer email permission.

**Conditions**

- For a crossed positive limit, allow a user holding the configured controller role.
- Otherwise find users of that role or Sales Master Manager when unset.
- Show formatted addresses with parentheses in place of angle brackets.
- Offer the email action with customer and company only with customer email permission.

**Settings**

- Accounts Settings `credit_controller` grants override. The fallback recipient role alone grants none.

**Refused when**

- If no controller users exist block and refer to the administrator.
- Otherwise block unauthorized users with exposure, limit and controller contacts.

**Edge cases**

- The people listed are the enabled users holding the controller role (or Sales Master Manager when none is set), never Administrator.

**Evidence** [customer.py L728–776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L728-L776) `check_credit_limit`; [customer.py L797–799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L797-L799) `get_credit_controller_users`; [user.py L469–481](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/user.py#L469-L481) `get_users_with_role`

**Tests cited** `TestCustomer.test_customer_credit_limit`

---

<a id="e-sell-order-050"></a>

### E-SELL-ORDER-050 · Request more credit

`integration` · trigger `api:erpnext.selling.doctype.customer.customer.send_emails` · applies to Customer, Customer Credit Limit · confidence high

On POST require customer email permission. Recompute exposure with effective order bypass and format it and the limit in company currency. Mail the credit warning to all configured controller users or Sales Master Manager users if no role is configured. There is no fresh breach test.

**Conditions**

- On POST require customer email permission.
- Recompute exposure with effective order bypass and format it and the limit in company currency.
- Mail the credit warning to all configured controller users or Sales Master Manager users if no role is configured.

**Settings**

- Accounts Settings `credit_controller` selects recipients.

**Refused when**

- Deny sending without customer email permission.

**Evidence** [customer.py L779–794](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L779-L794) `send_emails`; [customer.py L797–799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L797-L799) `get_credit_controller_users`

---

<a id="e-sell-order-051"></a>

### E-SELL-ORDER-051 · Overdue billing control

`validation` · trigger `called-by:check_overdue_billing_threshold` · applies to Customer, Customer Credit Limit · confidence high

Skip when threshold enforcement is off, the resolved threshold is false or overdue does not exceed it. A member of the configured bypass role may proceed even above the threshold.

**Conditions**

- Skip when threshold enforcement is off, the resolved threshold is false or overdue does not exceed it.

**Settings**

- Accounts Settings `enable_overdue_billing_threshold` enables the check.
- Accounts Settings `role_allowed_to_bypass_overdue_billing` grants the exception.

**Refused when**

- Otherwise refuse and display customer, overdue amount and threshold formatted in company currency.

**Evidence** [customer.py L802–826](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L802-L826) `check_overdue_billing_threshold`

**Tests cited** `TestCustomer.test_overdue_billing_threshold_on_submit`, `TestCustomer.test_overdue_billing_threshold_falls_back_to_customer_group`, `TestCustomer.test_overdue_threshold_row_without_credit_limit`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-order-052"></a>

### E-SELL-ORDER-052 · Overdue precedence

`defaulting` · trigger `called-by:get_overdue_billing_threshold` · applies to Customer, Customer Credit Limit · confidence high

Read the company threshold by customer parent and type. For a false value use the cached group’s matching company row. Return a floating amount with no company-level fallback.

**Conditions**

- For a false value use the cached group’s matching company row.
- Return a floating amount with no company-level fallback.

**Edge cases**

- Return a floating amount with no company-level fallback.

**Evidence** [customer.py L829–845](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L829-L845) `get_overdue_billing_threshold`

**Tests cited** `TestCustomer.test_overdue_billing_threshold_falls_back_to_customer_group`, `TestCustomer.test_overdue_threshold_row_without_credit_limit`

---

<a id="e-sell-order-053"></a>

### E-SELL-ORDER-053 · Open invoice basis

`calculation` · trigger `called-by:get_outstanding_invoices_for_customer` · applies to Customer, Customer Credit Limit · confidence high

Join payment ledger rows to invoices by against voucher key. Require customer party type, specified party and company, linked entries and Sales Invoice target. Group by invoice, due date and base grand total and keep only positive company-currency balances including later allocations.

**Conditions**

- Require customer party type, specified party and company, linked entries and Sales Invoice target.
- Group by invoice, due date and base grand total and keep only positive company-currency balances including later allocations.

**Formula**

Outstanding = sum of payment ledger `amount` per invoice.

**Evidence** [customer.py L862–889](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L862-L889) `get_outstanding_invoices_for_customer`

**Tests cited** `TestCustomer.test_get_customer_overdue_amount`, `TestCustomer.test_get_customer_overdue_amount_is_in_company_currency`, `TestCustomer.test_get_customer_overdue_amount_ignores_advance_reconciled_after_submit`

---

<a id="e-sell-order-054"></a>

### E-SELL-ORDER-054 · Past due instalments

`calculation` · trigger `called-by:get_past_due_payable_amounts` · applies to Customer, Customer Credit Limit · confidence high

For the given invoices, the amount that has fallen due is the sum of the company-currency instalment amounts (`base_payment_amount`) of their Sales Invoice payment schedule rows with a due date strictly before today, per invoice. An invoice without such a row has no entry.

**Formula**

Payable = sum of `base_payment_amount` per parent.

**Evidence** [customer.py L892–906](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L892-L906) `get_past_due_payable_amounts`

**Tests cited** `TestCustomer.test_get_customer_overdue_amount_follows_payment_terms`

---

<a id="e-sell-order-055"></a>

### E-SELL-ORDER-055 · Overdue company balance

`calculation` · trigger `called-by:get_customer_overdue_amount` · applies to Customer, Customer Credit Limit · confidence high

A customer's overdue amount is zero without outstanding invoices. Otherwise each invoice contributes an overdue portion and the portions are added without further rounding. If an invoice has no past-due instalment amount, its whole balance counts when it has a due date before today, else nothing. Otherwise the amount already paid is taken as `base_grand_total` less the balance, subtracted from the past-due amount, floored at zero and capped at the balance.

**Edge cases**

- The paid amount is derived from the grand total, not from the rounded total.

**Formula**

paid = base_grand_total - outstanding; portion = min(max(payable_amount - paid, 0), outstanding)

**Evidence** [customer.py L848–859](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L848-L859) `get_customer_overdue_amount`; [customer.py L909–918](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L909-L918) `get_overdue_portion`

**Tests cited** `TestCustomer.test_get_customer_overdue_amount`, `TestCustomer.test_get_customer_overdue_amount_is_in_company_currency`, `TestCustomer.test_get_customer_overdue_amount_follows_payment_terms`, `TestCustomer.test_get_customer_overdue_amount_ignores_advance_reconciled_after_submit`

---

<a id="e-sell-order-056"></a>

### E-SELL-ORDER-056 · Overview access

`permission` · trigger `called-by:check_access` · applies to Customer · confidence high

Require read access to this customer. When a company is supplied and the user has company restrictions, require membership in that set. Accounting visibility requires read access to both Sales Invoice and GL Entry. Receivables additionally require permission on the cached Accounts Receivable Summary report.

**Conditions**

- Require read access to this customer.
- When a company is supplied and the user has company restrictions, require membership in that set.
- Accounting visibility requires read access to both Sales Invoice and GL Entry.
- Receivables additionally require permission on the cached Accounts Receivable Summary report.

**Refused when**

- Deny an unreadable customer.
- Deny a company outside the permitted list and identify it.

**Evidence** [customer_overview.py L79–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L79-L85) `check_access`; [customer_overview.py L88–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L88-L89) `accounts_access`; [customer_overview.py L92–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L92-L93) `receivables_access`

**Tests cited** `TestCustomerOverview.test_invoice_data_needs_accounts_access`, `TestCustomerOverview.test_company_outside_user_permissions_is_refused`, `TestCustomerOverview.test_customer_without_read_access_is_refused`

---

<a id="e-sell-order-057"></a>

### E-SELL-ORDER-057 · Customer overview response

`report` · trigger `api:erpnext.selling.doctype.customer.customer_overview.get_customer_overview` · applies to Customer · confidence high

The customer overview requires access to the customer and company, replaces a period outside Current Fiscal Year, Last 12 Months, This Quarter and Last Fiscal Year by Current Fiscal Year, and uses today as the reference date. It returns customer, company, company currency, period, its date range, the reference date, whether the user has accounting access, and the sections position, trend and pipeline. A section that raises an error is returned as null, flagged in `errors` and logged, and the other sections are still returned.

**Evidence** [customer_overview.py L11–11](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L11-L11) `<module>`; [customer_overview.py L15–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L15-L49) `get_customer_overview`

**Tests cited** `TestCustomerOverview.test_overview_sections`, `TestCustomerOverview.test_unknown_period_falls_back`

---

<a id="e-sell-order-058"></a>

### E-SELL-ORDER-058 · Overview dates

`report` · trigger `called-by:resolve_period` · applies to Customer · confidence high

For Last 12 Months start at the first of the month eleven months earlier. For This Quarter use the first of the current calendar quarter. Both end today. Otherwise find the company fiscal year covering today. Without one use today minus twelve months through today. For Last Fiscal Year return the entire year containing the day before current year start if found, otherwise use current start through the earlier of today and year end.

**Conditions**

- For Last 12 Months start at the first of the month eleven months earlier.
- For This Quarter use the first of the current calendar quarter.
- Otherwise find the company fiscal year covering today.
- Without one use today minus twelve months through today.
- For Last Fiscal Year return the entire year containing the day before current year start if found, otherwise use current start through the earlier of today and year end.

**Edge cases**

- Otherwise find the company fiscal year covering today.
- For Last Fiscal Year return the entire year containing the day before current year start if found, otherwise use current start through the earlier of today and year end.

**Evidence** [customer_overview.py L132–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L132-L151) `resolve_period`

**Tests cited** `TestCustomerOverview.test_last_twelve_months_has_twelve_calendar_buckets`

---

<a id="e-sell-order-059"></a>

### E-SELL-ORDER-059 · Net sales position

`calculation` · trigger `called-by:get_customer_overview` · applies to Customer · confidence high

Without accounts visibility return an empty position. Otherwise query readable submitted nonopening invoices for customer and company posted within inclusive bounds. Sum company net totals including returns, count only nonreturns and default both to zero. Compare against totals with both bounds moved back one year, marking positive change favourable.

**Conditions**

- Without accounts visibility return an empty position.
- Otherwise query readable submitted nonopening invoices for customer and company posted within inclusive bounds.
- Sum company net totals including returns, count only nonreturns and default both to zero.
- Compare against totals with both bounds moved back one year, marking positive change favourable.

**Edge cases**

- Without accounts visibility return an empty position.
- Otherwise query readable submitted nonopening invoices for customer and company posted within inclusive bounds.
- Sum company net totals including returns, count only nonreturns and default both to zero.

**Formula**

Net sales = sum of `base_net_total`. Count = sum of one per nonreturn.

**Evidence** [customer_overview.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L115-L118) `permitted`; [customer_overview.py L121–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L121-L129) `invoice_filters`; [customer_overview.py L154–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L154-L164) `sales_totals`; [customer_overview.py L167–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L167-L168) `net_sales`; [customer_overview.py L171–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L171-L184) `position`

**Tests cited** `TestCustomerOverview.test_overview_sections`, `TestCustomerOverview.test_invoice_data_needs_accounts_access`, `TestCustomerOverview.test_totals_follow_user_permissions`

---

<a id="e-sell-order-060"></a>

### E-SELL-ORDER-060 · Relative movement

`calculation` · trigger `called-by:get_customer_receivables, position, supplier overview` · applies to Customer · confidence high

The relative movement of a figure is null when the previous figure is zero or missing. Otherwise it is the current figure minus the previous one, divided by the absolute value of the previous one, times 100, rounded with `flt` to one decimal using the system rounding method ([E-SELL-ORDER-001](/kb/rules/e-sell-order-1/#e-sell-order-001)). Using the absolute value keeps the sign of the change correct when the previous figure is negative.

**Formula**

(current - previous) / abs(previous) * 100

**Evidence** [customer_overview.py L500–503](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L500-L503) `pct_change`; [customer_overview.py L68–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L68-L72) `get_customer_receivables`

---

<a id="e-sell-order-061"></a>

### E-SELL-ORDER-061 · Monthly trend

`calculation` · trigger `called-by:get_customer_overview` · applies to Customer · confidence high

Without accounting access return null. Group visible submitted nonopening invoices for the customer and company inside inclusive posting dates by posting day, then sum base net totals by month. Emit first-of-month points chronologically from the first to last month inclusive, filling gaps with zero. Flag the reference month and whether it occurs. Exclude that month from the average, retaining empty closed months.

**Conditions**

- Without accounting access return null.
- Group visible submitted nonopening invoices for the customer and company inside inclusive posting dates by posting day, then sum base net totals by month.
- Emit first-of-month points chronologically from the first to last month inclusive, filling gaps with zero.
- Exclude that month from the average, retaining empty closed months.

**Edge cases**

- The average is zero when the period holds no month other than the reference month.

**Formula**

Average = sum of closed monthly totals / closed month count, or zero without closed months.

**Evidence** [customer_overview.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L115-L118) `permitted`; [customer_overview.py L121–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L121-L129) `invoice_filters`; [customer_overview.py L290–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L290-L321) `trend`

**Tests cited** `TestCustomerOverview.test_last_twelve_months_has_twelve_calendar_buckets`

---

<a id="e-sell-order-062"></a>

### E-SELL-ORDER-062 · Pipeline permissions and quotations

`report` · trigger `called-by:get_customer_overview` · applies to Customer · confidence high

The pipeline section of the customer overview is assembled from independent parts: the quotation tile only with read permission on Quotation, the delivery and billing tiles only with read permission on Sales Order, and the unpaid invoices tile only when the viewer has accounting access. The quotation tile counts, and sums `base_grand_total` of, the permission-visible Quotations of the company that are submitted (`docstatus` 1), have `status` Open and are addressed to this Customer (`quotation_to` Customer, `party_name`). The sum is zero when there are none. The overview period does not filter any pipeline tile.

**Edge cases**

- Quotations that are Partially Ordered, Ordered, Lost or Expired are not counted.

**Evidence** [customer_overview.py L324–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L324-L332) `pipeline`; [customer_overview.py L335–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L335-L348) `quotation_tiles`; [customer_overview.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L115-L118) `permitted`; [customer_overview.py L88–89](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L88-L89) `accounts_access`

**Tests cited** `TestCustomerOverview.test_overview_sections`, `TestCustomerOverview.test_invoice_data_needs_accounts_access`

---

<a id="e-sell-order-063"></a>

### E-SELL-ORDER-063 · Order backlog

`calculation` · trigger `called-by:pipeline` · applies to Customer · confidence high

The sales order tiles read the permission-visible submitted Sales Orders of the customer and company whose status is not Closed, Completed or On Hold. The delivery tile takes those with `per_delivered` below 100 and `skip_delivery_note` 0: it reports their number, how many have a `delivery_date` strictly before today, and the undelivered value. The billing tile takes those with `per_billed` below 100 and reports their number and the unbilled value. Empty sums and counts become zero and the values are not rounded.

**Edge cases**

- An order can appear in both tiles.
- The constant that lists the excluded statuses is named OPEN_SO_STATUS although those statuses are excluded.

**Formula**

delivery value = sum(base_grand_total * (100 - per_delivered) / 100); billing value = sum(base_grand_total * (100 - per_billed) / 100)

**Evidence** [customer_overview.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L12-L12) `<module>`; [customer_overview.py L351–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L351-L385) `sales_order_tiles`; [customer_overview.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L115-L118) `permitted`

**Tests cited** `TestCustomerOverview.test_overview_sections`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-order-064"></a>

### E-SELL-ORDER-064 · Unpaid invoices

`calculation` · trigger `called-by:pipeline, get_customer_receivables` · applies to Customer · confidence high

Unpaid invoices are the permission-visible submitted Sales Invoices of the customer and company that are not returns (`is_return` 0) and have `outstanding_amount` above zero. The function returns their value in company currency, their number, and the number whose `due_date` is strictly before the reference date. An invoice whose `party_account_currency` is the company currency contributes its outstanding amount directly; any other contributes outstanding times `conversion_rate`. Empty results are zero.

**Edge cases**

- Opening invoices are included and no date range applies, unlike the period figures of the overview.
- `overdue` here is a count of invoices, not an amount.

**Formula**

value = sum(outstanding_amount * (1 if party_account_currency = company currency else conversion_rate))

**Evidence** [customer_overview.py L388–394](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L388-L394) `base_outstanding`; [customer_overview.py L397–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L397-L414) `unpaid_invoices`; [customer_overview.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L115-L118) `permitted`; [customer_overview.py L61–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L61-L67) `get_customer_receivables`; [customer_overview.py L330–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L330-L331) `pipeline`

**Tests cited** `TestCustomerOverview.test_overview_sections`

---

<a id="e-sell-order-065"></a>

### E-SELL-ORDER-065 · Customer receivables panel

`report` · trigger `api:erpnext.selling.doctype.customer.customer_overview.get_customer_receivables` · applies to Customer · confidence high

The receivables panel returns nothing when the user lacks receivables access. Otherwise it returns, in the company currency: the outstanding amount with the count of unpaid invoices and the days to pay; the overdue amount with its percentage change against the overdue amount as of 30 days earlier, marked so that an increase is unfavourable; reported advances; the credit position; and the ageing of the receivables.

**Evidence** [customer_overview.py L52–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L52-L76) `get_customer_receivables`

**Tests cited** `TestCustomerOverview.test_receivables_ageing_adds_up_to_outstanding`, `TestCustomerOverview.test_historical_overdue_uses_report_date`

---

<a id="e-sell-order-066"></a>

### E-SELL-ORDER-066 · Restrict exposure disclosure

`permission` · trigger `called-by:_unrestricted_read` · applies to Customer · confidence high

The credit panel returns the customer's credit limit, and as used amount the customer's full outstanding only when the user has read permission without any record restriction on GL Entry, Sales Order and Delivery Note; otherwise the used amount is empty.

**Edge cases**

- The used amount is computed without the Sales Order bypass: all unbilled order value counts, even for a customer whose credit check counts only delivered amounts.

**Evidence** [customer_overview.py L96–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L96-L100) `_unrestricted_read`; [customer_overview.py L103–112](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L103-L112) `credit_position`

**Tests cited** `TestCustomerOverview.test_credit_used_counts_unbilled_orders`, `TestCustomerOverview.test_restricted_user_cannot_read_whole_company_credit_usage`

---

<a id="e-sell-order-067"></a>

### E-SELL-ORDER-067 · Collection days

`calculation` · trigger `called-by:collection_days` · applies to Customer · confidence high

Skip nonpositive outstanding. Find the earliest visible submitted nonopening invoice for that customer and company posted strictly after the reference day minus 365 days, ascending by posting date with one result and no upper bound. Count days through reference inclusive or zero if absent. Return null below 30 days or for nonpositive net sales from reference minus history through reference. Round to the nearest integer with ties to even and suppress results above 730.

**Conditions**

- Skip nonpositive outstanding.
- Find the earliest visible submitted nonopening invoice for that customer and company posted strictly after the reference day minus 365 days, ascending by posting date with one result and no upper bound.
- Count days through reference inclusive or zero if absent.
- Return null below 30 days or for nonpositive net sales from reference minus history through reference.
- Round to the nearest integer with ties to even and suppress results above 730.

**Edge cases**

- Count days through reference inclusive or zero if absent.
- Return null below 30 days or for nonpositive net sales from reference minus history through reference.

**Formula**

Days = round(outstanding / (trailing net sales / history)).

**Evidence** [customer_overview.py L187–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L187-L211) `collection_days`

**Tests cited** `TestCustomerOverview.test_credit_balance_has_no_collection_days`

---

<a id="e-sell-order-068"></a>

### E-SELL-ORDER-068 · Receivable balances

`calculation` · trigger `called-by:receivables` · applies to Customer · confidence high

Receivables figures come from the Accounts Receivable report for the company and customer as of the requested date, ageing by due date as on the report date with breaks 30, 60 and 90. `outstanding` is the sum over all rows, including negative ones. The overdue figure and the four range amounts are summed only over rows with positive outstanding (overdue is their `total_due`). The not-due bucket is the positive outstanding sum less the overdue figure, and it is listed first, followed by the ranges 0 to 30, 31 to 60, 61 to 90 and above 90 days.

**Edge cases**

- An item due on the report date already counts in the 0 to 30 range and in the overdue figure, although the billing threshold check treats it as not yet overdue ([E-SELL-ORDER-054](/kb/rules/e-sell-order-1/#e-sell-order-054)).
- An item without a due date is aged by its posting date.

**Formula**

Overdue = positive-row sum of `total_due`. Not due = positive-row outstanding − overdue.

**Evidence** [customer_overview.py L214–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L214-L249) `receivables`; [accounts_receivable.py L837–858](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L837-L858) `ReceivablePayableReport.set_ageing`; [accounts_receivable.py L860–872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/report/accounts_receivable/accounts_receivable.py#L860-L872) `ReceivablePayableReport.get_ageing_data`

**Tests cited** `TestCustomerOverview.test_receivables_ageing_adds_up_to_outstanding`, `TestCustomerOverview.test_historical_overdue_uses_report_date`

---

<a id="e-sell-order-069"></a>

### E-SELL-ORDER-069 · Ageing percentage

`calculation` · trigger `called-by:ageing` · applies to Customer · confidence high

The ageing block returns all buckets, the total of their values, the total of the overdue buckets and the overdue share: overdue divided by total as a percentage rounded to one decimal, or zero when the total is zero.

**Formula**

overdue_pct = round(overdue / total * 100, 1), 0 when total is 0

**Evidence** [customer_overview.py L278–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L278-L287) `ageing`

**Tests cited** `TestCustomerOverview.test_receivables_ageing_adds_up_to_outstanding`

---

<a id="e-sell-order-070"></a>

### E-SELL-ORDER-070 · Advances

`report` · trigger `called-by:reported_advances` · applies to Customer · confidence high

Run Accounts Receivable Summary for customer and company at report date with due-date ageing on that date and 30, 60 and 90 day boundaries. Return the first matching party’s advance. Without a match return null unless Payment Ledger Entry read is unrestricted, then use the floating customer advance from the party advance lookup at that date and company.

**Conditions**

- Run Accounts Receivable Summary for customer and company at report date with due-date ageing on that date and 30, 60 and 90 day boundaries.
- Without a match return null unless Payment Ledger Entry read is unrestricted, then use the floating customer advance from the party advance lookup at that date and company.

**Edge cases**

- Return the first matching party’s advance.
- Without a match return null unless Payment Ledger Entry read is unrestricted, then use the floating customer advance from the party advance lookup at that date and company.

**Evidence** [customer_overview.py L252–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L252-L275) `reported_advances`; [customer_overview.py L96–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L96-L100) `_unrestricted_read`

**Tests cited** `TestCustomerOverview.test_advances_match_summary_report`, `TestCustomerOverview.test_advances_missing_report_row`

---

<a id="e-sell-order-071"></a>

### E-SELL-ORDER-071 · Recent customer transactions

`report` · trigger `api:erpnext.selling.doctype.customer.customer_overview.get_customer_transactions` · applies to Customer · confidence high

The recent transactions list requires access to the customer and company. A `doc_type` of Sales Invoice, Sales Order or Payment Entry limits the list to that type and any other value includes all three. The limit is converted to an integer, 0 or an unreadable value becomes 20, and it is capped at 100 with no lower bound. A type is skipped without read permission, and invoices and payments are also skipped without accounting access. Rows of all types are merged, sorted by date string and then name, both descending, and cut at the limit.

**Evidence** [customer_overview.py L417–437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L417-L437) `get_customer_transactions`

**Tests cited** `TestCustomerOverview.test_transactions_are_capped`

---

<a id="e-sell-order-072"></a>

### E-SELL-ORDER-072 · Transaction rows

`report` · trigger `called-by:get_customer_transactions` · applies to Customer · confidence high

Each transaction type is read with the permission-checked list call, restricted to submitted records of the company for the customer (`customer` for orders and invoices; `party_type` Customer with `party` for payments), newest first by transaction date for Sales Orders or posting date otherwise, then by creation, up to the limit. A row carries name, document type, translated type label, date text, status and amount. Sales Invoices and Sales Orders show `base_grand_total`; Payment Entries show `base_paid_amount` with the status Submitted. Only invoices show an outstanding figure, which is `outstanding_amount` as is when the party account currency is the company currency and multiplied by `conversion_rate` otherwise. A return invoice shows the status Return.

**Edge cases**

- Payment Entries are not filtered by payment type, so refunds appear alongside receipts.
- Amounts are not rounded.

**Evidence** [customer_overview.py L440–477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L440-L477) `_txn_specs`; [customer_overview.py L480–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L480-L497) `_fetch_rows`

**Tests cited** `TestCustomerOverview.test_transactions_are_capped`

---

<a id="e-sell-order-073"></a>

### E-SELL-ORDER-073 · Companies shown for a customer overview

`permission` · trigger `api:erpnext.selling.doctype.customer.customer_overview.get_customer_companies` · applies to Customer · confidence high

After checking access to the customer, the company list is the union of the distinct companies of submitted Sales Invoices, Sales Orders, Quotations addressed to the customer, customer Payment Entries and uncancelled customer GL Entry rows (all filtered to document status 1), taking only types the user can read and using permission-filtered lists. Empty values are removed and the result is sorted.

**Edge cases**

- A company that appears only on draft or cancelled records is not offered.

**Evidence** [customer_overview.py L506–523](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L506-L523) `get_customer_companies`

**Tests cited** `TestCustomerOverview.test_companies_include_journal_entry_receivables`

---

<a id="e-sell-order-074"></a>

### E-SELL-ORDER-074 · Installation party

`defaulting` · trigger `validate` · applies to Installation Note, Installation Note Item · confidence high

Validating an Installation Note first fills party details, as the form would. When `customer` is new or changed, the customer name, `territory` and `customer_group` are copied into fields the caller did not send, and the default address and default contact are filled the same way; a default address the user may not read is skipped unless permissions are ignored. When the customer or `customer_address` changed and `address_display` was not sent, the display text is rendered from the address, or left empty without one. When `contact_person` changed, unsent contact fields are filled from the contact. A value counts as sent on a new record when it is filled and differs from the new-record default, and on a saved record when it was changed. Date, item table and reference checks and then the income account defaults follow.

**Evidence** [installation_note.py L66–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L66-L74) `InstallationNote.validate`; [transaction_base.py L302–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L302-L361) `TransactionBase`

---

<a id="e-sell-order-075"></a>

### E-SELL-ORDER-075 · Item income defaults

`defaulting` · trigger `validate` · applies to Installation Note, Installation Note Item · confidence high

After the other checks, validation walks the rows sorted by item code (blank codes first). For a row with both an item code and an `income_account` that differs from the company `default_income_account`, the account is offered as the Item default for that company: if the Item already has a default row for the company, the account is written only when that row has no income account yet; otherwise a new default row is inserted for the company. The Item cache is cleared after a write.

**Edge cases**

- This writes to the Item master during an ordinary save of the note.

**Evidence** [installation_note.py L72–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L72-L74) `InstallationNote.validate`; [selling_controller.py L1468–1481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1468-L1481) `set_default_income_account_for_item`; [item.py L1733–1746](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1733-L1746) `set_item_default`

---

<a id="e-sell-order-076"></a>

### E-SELL-ORDER-076 · Delivery date floor

`validation` · trigger `validate` · applies to Installation Note, Installation Note Item · confidence high

For every row that names a Delivery Note (`prevdoc_docname`), the note is refused when the posting date of that Delivery Note is later than the installation date (`inst_date`). Installation on the delivery day is allowed and rows without a delivery reference are not checked. This check runs before the item table and reference checks.

**Refused when**

- The installation date is before the delivery date; the item is named.

**Evidence** [installation_note.py L66–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L66-L70) `InstallationNote.validate`; [installation_note.py L152–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L152-L159) `InstallationNote.validate_installation_date`

---

<a id="e-sell-order-077"></a>

### E-SELL-ORDER-077 · Installation items

`validation` · trigger `validate` · applies to Installation Note, Installation Note Item · confidence high

An Installation Note with an empty item table is refused on validation; the user is asked to pull items from a Delivery Note. The check runs after the installation date check and before the reference checks.

**Refused when**

- The item table is empty.

**Evidence** [installation_note.py L66–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L66-L70) `InstallationNote.validate`; [installation_note.py L161–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L161-L163) `InstallationNote.check_item_table`

---

<a id="e-sell-order-078"></a>

### E-SELL-ORDER-078 · Delivery row ownership

`validation` · trigger `validate` · applies to Installation Note, Installation Note Item · confidence high

For each row with a `prevdoc_detail_docname`, the referenced Delivery Note Item must exist and be submitted, and its parent must equal the row `prevdoc_docname`. Then the general previous-document check compares `customer` and `company` with every distinct Delivery Note named, and `item_code` with each referenced Delivery Note Item. A source value that is empty is not compared, and several rows may reference the same Delivery Note Item.

**Refused when**

- The referenced delivery row is missing or not submitted.
- The referenced row does not belong to the named Delivery Note.
- A referenced document cannot be found (invalid reference).
- Customer, company or item differs from the referenced document.

**Edge cases**

- Rows without any reference are accepted.
- A row with `prevdoc_docname` but no detail reference gets only the header comparison, so the submitted state of that Delivery Note is not checked here.

**Evidence** [installation_note.py L76–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L76-L91) `InstallationNote.validate_with_previous_doc`; [installation_note.py L93–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L93-L115) `InstallationNote.validate_prevdoc_references`; [transaction_base.py L108–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L108-L155) `TransactionBase`

**Tests cited** `TestInstallationNote.test_item_must_match_delivery_note_row`, `TestInstallationNote.test_cannot_install_against_cancelled_delivery_note`, `TestInstallationNote.test_cannot_install_against_foreign_delivery_row`

---

<a id="e-sell-order-079"></a>

### E-SELL-ORDER-079 · Serial applicability

`validation` · trigger `on_submit` · applies to Installation Note, Installation Note Item · confidence high

When the note is submitted, each row is checked against the Item flag `has_serial_no`. A serialised item (flag 1) requires a filled `serial_no`; any other item must have no serial text apart from white space. The check is made row by row, immediately before that row serial list is parsed, and it is not made on save.

**Refused when**

- A serialised item has no serial number.
- A serial number is given for an item that is not serialised.

**Evidence** [installation_note.py L117–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L117-L122) `InstallationNote.is_serial_no_added`; [installation_note.py L140–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L140-L145) `InstallationNote.validate_serial_no`; [installation_note.py L168–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L168-L169) `InstallationNote.on_submit`

---

<a id="e-sell-order-080"></a>

### E-SELL-ORDER-080 · Parse installation serials

`validation` · trigger `on_submit` · applies to Installation Note, Installation Note Item · confidence high

On submit, the `serial_no` text of a row is trimmed, split at commas and line breaks, and each non-empty piece is trimmed. A repeated serial number is refused. When the row quantity is not zero, the number of serial numbers must equal its absolute value. Each number must then exist as a Serial No record. The serial list of the referenced Delivery Note Item is parsed the same way but without a count check.

**Refused when**

- A serial number is entered more than once.
- The count of serial numbers differs from the quantity.
- A serial number does not exist.

**Edge cases**

- A piece that holds only spaces survives the empty test and becomes an empty serial number after trimming.
- A fractional quantity can never match the count.

**Evidence** [installation_note.py L124–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L124-L127) `InstallationNote.is_serial_no_exist`; [installation_note.py L129–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L129-L131) `InstallationNote.get_prevdoc_serial_no`; [installation_note.py L140–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L140-L150) `InstallationNote.validate_serial_no`; [utils.py L624–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L624-L641) `get_valid_serial_nos`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-sell-order-081"></a>

### E-SELL-ORDER-081 · Serial membership

`validation` · trigger `on_submit` · applies to Installation Note, Installation Note Item · confidence high

On submit, a row is checked for delivery membership only when it has `serial_no` text. Its serial numbers are then compared with the serial numbers in the `serial_no` text of the referenced Delivery Note Item: when that text holds any, every number of the row must be among them, otherwise the note is refused. A row without serial text is not checked, and no list is carried from one row to another. When the delivery row has no serial text, or the row names no delivery row, no membership check is made.

**Refused when**

- A serial number does not belong to the referenced Delivery Note.

**Open questions**

- Only the `serial_no` text is compared; serial and batch bundles of the delivery row are not read.

**Evidence** [installation_note.py L129–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L129-L131) `InstallationNote.get_prevdoc_serial_no`; [installation_note.py L133–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L133-L138) `InstallationNote.is_serial_no_match`; [installation_note.py L140–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L140-L150) `InstallationNote.validate_serial_no`; [database.py L686–729](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L686-L729) `Database.get_values`

---

<a id="e-sell-order-082"></a>

### E-SELL-ORDER-082 · Installation writeback

`state` · trigger `on_submit` · applies to Installation Note, Installation Note Item · confidence high

Saving the note writes `status` Draft. On submit the serial checks run first, then the Delivery Note figures are recalculated, then `status` is written as Submitted. On cancel the figures are recalculated and `status` becomes Cancelled. For each referenced Delivery Note Item, `installed_qty` is set to the sum of `qty` over Installation Note Item rows that point to it and are submitted, including the rows of the current note on submit and excluding them on cancel, or zero when there are none; the modification stamp of the row is updated. The delivery percentages are refreshed next and the quantity ceiling is checked last.

**Porting notes**

- The writes precede the ceiling check, so a port must run them in one transaction.

**Evidence** [installation_note.py L165–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L165-L175) `InstallationNote`; [installation_note.py L47–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L47-L64) `InstallationNote.__init__`; [status_updater.py L211–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L211-L213) `StatusUpdater.update_prevdoc_status`; [status_updater.py L634–667](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L634-L667) `StatusUpdater`; [status_updater.py L687–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L687-L726) `StatusUpdater._update_children`

**Tests cited** `TestInstallationNote.test_return_does_not_block_note_cancellation`

---

<a id="e-sell-order-083"></a>

### E-SELL-ORDER-083 · Delivery installation progress

`calculation` · trigger `called-by:update_prevdoc_status` · applies to Installation Note, Installation Note Item · confidence high

For each distinct Delivery Note named on the rows, all its Delivery Note Item rows are read. `per_installed` is the sum over rows of the smaller of the absolute `installed_qty` and the absolute `qty`, divided by the sum of absolute `qty`, times 100, rounded to 6 decimals; it is zero when the denominator is zero. A result of 99.999999 or more is stored as 100. `installation_status` is Not Installed below 0.001, Fully Installed at 99.999999 or more and Partly Installed in between. The Delivery Note own status is then recomputed and all values are written directly with a change notification.

**Formula**

per_installed = 100 * sum(min(abs(installed_qty), abs(qty))) / sum(abs(qty))

**Evidence** [installation_note.py L47–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L47-L64) `InstallationNote.__init__`; [status_updater.py L769–830](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L769-L830) `StatusUpdater`; [status_updater.py L728–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L728-L767) `StatusUpdater`; [status_updater.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L12-L12) `<module>`

**Tests cited** `TestInstallationNote.test_return_does_not_block_note_cancellation`

---

<a id="e-sell-order-084"></a>

### E-SELL-ORDER-084 · Installation ceiling

`validation` · trigger `on_submit` · applies to Installation Note, Installation Note Item · confidence high

On submit, but not on cancel, each referenced submitted Delivery Note Item whose installed quantity exceeds its ceiling is checked. The ceiling is the delivered `qty` less `returned_qty` divided by `conversion_factor`; product bundles and non-stock items are included. With a ceiling of zero, any positive installed quantity is refused. Otherwise the allowance percentage is the Item `over_delivery_receipt_allowance`, or the Stock Settings value of the same name when the item has none, and the note is refused when the excess percentage is more than 0.01 above the allowance. No role can bypass the refusal for installation.

**Settings**

- Item and Stock Settings `over_delivery_receipt_allowance`: tolerance in percent.

**Refused when**

- A positive quantity is installed although nothing remains to install.
- The installed quantity exceeds the ceiling plus allowance; the user is told by how much to reduce.

**Formula**

ceiling = qty - returned_qty / conversion_factor; excess % = 100 * (installed_qty - ceiling) / ceiling; maximum = ceiling * (100 + allowance) / 100

**Evidence** [installation_note.py L47–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L47-L64) `InstallationNote.__init__`; [status_updater.py L348–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L348-L348) `StatusUpdater.validate_qty`; [status_updater.py L363–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L363-L364) `StatusUpdater.validate_qty`; [status_updater.py L416–460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L416-L460) `StatusUpdater`; [status_updater.py L476–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L476-L520) `StatusUpdater.check_overflow_with_allowance`; [status_updater.py L901–960](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L901-L960) `get_allowance_for`

**Tests cited** `TestInstallationNote.test_returned_qty_is_not_installable`, `TestInstallationNote.test_full_return_blocks_installation`, `TestInstallationNote.test_return_does_not_block_note_cancellation`, `TestInstallationNote.test_over_installation_blocked_for_non_stock_item`

---

<a id="e-sell-order-085"></a>

### E-SELL-ORDER-085 · Bundle identity

`naming` · trigger `autoname` · applies to Product Bundle, Product Bundle Item · confidence high

A Product Bundle is named after its parent item code (`new_item_code`), so there is at most one bundle per item. Every save, of a disabled bundle too, checks in this order: the parent item, the component items, reverse nesting, component units, component quantities and then whole-number and disabled units.

**Evidence** [product_bundle.py L29–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.py#L29-L30) `ProductBundle.autoname`; [product_bundle.py L32–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.py#L32-L40) `ProductBundle.validate`

---

<a id="e-sell-order-086"></a>

### E-SELL-ORDER-086 · Eligible parent

`validation` · trigger `validate` · applies to Product Bundle, Product Bundle Item · confidence high

The parent item of a Product Bundle must be neither a stock item (`is_stock_item`) nor a fixed asset (`is_fixed_asset`). The stock flag is tested first.

**Refused when**

- The parent item is a stock item.
- The parent item is a fixed asset.

**Evidence** [product_bundle.py L78–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.py#L78-L83) `ProductBundle.validate_main_item`

---

<a id="e-sell-order-087"></a>

### E-SELL-ORDER-087 · Child bundle prohibition

`validation` · trigger `validate` · applies to Product Bundle, Product Bundle Item · confidence high

Components are checked row by row: a row may not use the parent item itself, and may not use an item that names an enabled (`disabled` 0) Product Bundle. An item whose bundle is disabled can be a component.

**Refused when**

- A row uses the bundle parent item.
- A row uses an item that has an enabled Product Bundle.

**Evidence** [product_bundle.py L85–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.py#L85-L98) `ProductBundle.validate_child_items`

**Tests cited** `TestProductBundle.test_child_cannot_be_active_bundle`, `TestProductBundle.test_bundle_cannot_reference_itself`

---

<a id="e-sell-order-088"></a>

### E-SELL-ORDER-088 · Reverse nesting

`validation` · trigger `validate` · applies to Product Bundle, Product Bundle Item · confidence high

The bundle is refused when its parent item is already a component of another enabled Product Bundle, because that bundle would then nest this one. Only one match is looked up and named. The check runs even when the bundle being saved is disabled.

**Refused when**

- The parent item is a component of another enabled bundle, which is named.

**Evidence** [product_bundle.py L100–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.py#L100-L119) `ProductBundle.validate_not_nested`

**Tests cited** `TestProductBundle.test_parent_used_as_component_cannot_become_a_bundle`

---

<a id="e-sell-order-089"></a>

### E-SELL-ORDER-089 · Convertible component

`validation` · trigger `validate` · applies to Product Bundle, Product Bundle Item · confidence high

For each component row with a `uom`, the check is skipped when the item is not found or the unit is its `stock_uom`. Otherwise the unit is accepted when a UOM Conversion Detail row for that unit exists under the item or its template (`variant_of`), whatever its value, or when the global conversion search from the unit to the stock unit returns a non-zero factor.

**Refused when**

- The unit has no conversion to the item stock unit; the user is told to add one or use the stock unit.

**Evidence** [product_bundle.py L121–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.py#L121-L142) `ProductBundle.validate_child_items_uom`

**Tests cited** `TestProductBundle.test_component_uom_must_be_convertible`, `TestProductBundle.test_component_uom_resolved_by_global_conversion_is_allowed`

---

<a id="e-sell-order-090"></a>

### E-SELL-ORDER-090 · Global conversion search

`calculation` · trigger `called-by:validate_child_items_uom` · applies to Product Bundle, Product Bundle Item · confidence high

The global unit conversion factor is 1.0 for identical units. Otherwise it is the value of a positive direct UOM Conversion Factor, returned unrounded; failing that, the reciprocal of a positive inverse factor. Failing that, two positive factors of the same category that share the source unit, and then two that share the target unit, are combined as a ratio, taking the first pair ordered by the two record names. The reciprocal and the ratios are rounded to the precision of the factor `value`. Without any route there is no factor.

**Formula**

shared source: factor(to stock unit) / factor(to row unit); shared target: factor(from row unit) / factor(from stock unit)

**Evidence** [product_bundle.py L136–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.py#L136-L137) `ProductBundle.validate_child_items_uom`; [item.py L1772–1840](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1772-L1840) `get_uom_conv_factor`

**Tests cited** `TestProductBundle.test_component_uom_resolved_by_global_conversion_is_allowed`

---

<a id="e-sell-order-091"></a>

### E-SELL-ORDER-091 · Positive component

`validation` · trigger `validate` · applies to Product Bundle, Product Bundle Item · confidence high

Every component row must have a quantity above zero. The check runs after the unit conversion check and before the whole-number check.

**Refused when**

- A component quantity is zero or negative; the user is asked to raise it or remove the row.

**Evidence** [product_bundle.py L36–37](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.py#L36-L37) `ProductBundle.validate`; [product_bundle.py L144–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.py#L144-L151) `ProductBundle.validate_child_items_qty_non_zero`

---

<a id="e-sell-order-092"></a>

### E-SELL-ORDER-092 · Whole components

`validation` · trigger `validate` · applies to Product Bundle, Product Bundle Item · confidence high

At the end of validation the units of all child rows are collected. A disabled unit (`enabled` 0) refuses the save. For rows whose unit has `must_be_whole_number`, a non-zero `qty` is rounded to the field precision and must then equal its integer part.

**Settings**

- UOM `enabled`: a disabled unit cannot be used.
- UOM `must_be_whole_number`: the quantity must be whole.

**Refused when**

- A unit used on a row is disabled.
- A quantity is fractional for a whole-number unit; row and unit are named.

**Evidence** [product_bundle.py L37–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.py#L37-L40) `ProductBundle.validate`; [transaction_base.py L770–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L770-L795) `validate_uom_is_integer`; [transaction_base.py L825–841](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L825-L841) `validate_qty_is_integer`; [uom.py L10–17](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/uom/uom.py#L10-L17) `validate_uoms_are_enabled`

---

<a id="e-sell-order-093"></a>

### E-SELL-ORDER-093 · Protect used bundles

`validation` · trigger `on_trash` · applies to Product Bundle, Product Bundle Item · confidence high

Deleting a Product Bundle is refused when a submitted item row for the parent item exists on a Delivery Note, Sales Invoice, POS Invoice, Purchase Receipt, Purchase Invoice, Stock Entry, Stock Reconciliation, Sales Order, Purchase Order or Material Request (Stock Entry rows are in the Detail table). Every matching row adds a link to its parent document, so a document can be listed more than once.

**Refused when**

- The bundle parent item appears on submitted documents; they are listed and must be cancelled first.

**Edge cases**

- Draft and cancelled documents do not block, and Quotations are not searched.
- The search is by item code only, so use of the item before the bundle existed also blocks.

**Evidence** [product_bundle.py L42–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.py#L42-L76) `ProductBundle.on_trash`

---

<a id="e-sell-order-094"></a>

### E-SELL-ORDER-094 · Product bundle parent item search

`permission` · trigger `api:erpnext.selling.doctype.product_bundle.product_bundle.get_new_item_code` · applies to Product Bundle, Product Bundle Item · confidence high

The parent item search of a Product Bundle offers items that are neither stock items nor fixed assets and are not already the name of an enabled Product Bundle the user can see. The search text may match anywhere in any Item search field or the name; Item search fields are used when the search field is empty or `name`. Item names and permission filters apply, the requested offset and page length are used and no ordering is applied.

**Evidence** [product_bundle.py L154–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.py#L154-L179) `get_new_item_code`

---

<a id="e-sell-order-095"></a>

### E-SELL-ORDER-095 · Customer identity and naming

`naming` · trigger `autoname` · applies to Customer · confidence high

`Customer` is a standalone document type, not a child table, not a single settings record and not a tree. It is not submittable. The record key is chosen by the controller, which overrides the definition's series naming: the global default `cust_master_name` selects the customer name (with a number suffix on a clash), the series held in `naming_series` (choices `CUST-.YYYY.-`) for Naming Series, or otherwise the naming options of the definition ([E-SELL-ORDER-004](/kb/rules/e-sell-order-1/#e-sell-order-004), [E-SELL-ORDER-005](/kb/rules/e-sell-order-1/#e-sell-order-005)). In addition renaming is allowed, records can be data imported, field changes are tracked, a quick entry dialog is enabled, events can be shown in the timeline, the name is shown in global search, web pages are indexed for search. The title shown for a record comes from `customer_name`. Link searches also look in `customer_group,territory, mobile_no,primary_address, alias`. The record image comes from `image`. Lists sort by `creation` in `DESC` order. Connected documents: `Party Specific Item` through `party` in the group Allowed Items.

**Settings**

- Global `cust_master_name` selects the naming method.

**Evidence** [customer.json L139–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L139-L146) `<module>`; [customer.json L3–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L3-L6) `<module>`; [customer.json L801–814](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L801-L814) `<module>`; [customer.json L938–946](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L938-L946) `<module>`; [customer.py L38–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L38-L113) `Customer`; [customer.py L127–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L127-L134) `Customer.autoname`

**Audit** round 3 (after the re-read): inaccurate, then corrected

---

<a id="e-sell-order-096"></a>

### E-SELL-ORDER-096 · Customer role permissions part 1

`permission` · trigger `validate` · applies to Customer · confidence high

The `Customer` definition grants the following rights by role; a right that is not listed for a role is not granted by this entry. Role Sales User: create, email, print, read, report, share, write. Role Sales Manager: email, print, read, report. Role Sales Master Manager: create, delete, email, export, import, print, read, report, share, write. Role Sales Master Manager at permission level 1: read, write. Role Stock User: email, print, read, report. Role Stock Manager: email, print, read, report. Role Accounts User: email, print, read, report. Role Accounts Manager: email, print, read, report. Role Delivery Manager: select. Role Delivery User: select. Role Employee: select.

**Evidence** [customer.json L817–892](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L817-L892) `<module>`; [customer.py L38–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L38-L113) `Customer`

---

<a id="e-sell-order-097"></a>

### E-SELL-ORDER-097 · Customer role permissions part 2

`permission` · trigger `validate` · applies to Customer · confidence high

The `Customer` definition grants the following rights by role; a right that is not listed for a role is not granted by this entry. Role Fulfillment User: select. Role HR Manager: select. Role HR User: select. Role Maintenance Manager: select. Role Maintenance User: select. Role Projects Manager: select. Role Projects User: select. Role Purchase Master Manager: select. Role Quality Manager: select. Role Support Team: select. Role Website Manager: select.

**Evidence** [customer.json L893–936](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L893-L936) `<module>`; [customer.py L38–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L38-L113) `Customer`

---

<a id="e-sell-order-098"></a>

### E-SELL-ORDER-098 · Customer fields overview_tab to image

`data-model` · trigger `validate` · applies to Customer · confidence high

Definition of the `Customer` fields. The field `overview_tab` is a Tab Break field; shown only when the record has already been saved. The field `overview_html` is a HTML field. The field `naming_series` is a Select with the choices `CUST-.YYYY.-`; settable only once, not copied to duplicates or amendments. The field `customer_name` is a Data field; mandatory, not copied to duplicates or amendments. The field `customer_type` is a Select with the choices `Company`, `Individual`, `Partnership`; mandatory; default `Company`. The field `alias` is a Data field; unique, not copied to duplicates or amendments. The field `gender` is a Link to `Gender`; shown only when `customer_type` is Individual. The field `customer_group` is a Link to `Customer Group`; its picker offers only records where `is_group` = 0. The field `territory` is a Link to `Territory`. The field `image` is a Attach Image field; hidden.

**Evidence** [customer.json L117–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L117-L127) `<module>`; [customer.json L139–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L139-L184) `<module>`; [customer.json L205–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L205-L211) `<module>`; [customer.json L223–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L223-L247) `<module>`; [customer.py L38–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L38-L113) `Customer`

---

<a id="e-sell-order-099"></a>

### E-SELL-ORDER-099 · Customer fields default_currency to loyalty_program_tier

`data-model` · trigger `validate` · applies to Customer · confidence high

Definition of the `Customer` fields. The field `default_currency` is a Link to `Currency`; not copied to duplicates or amendments, not restricted by user permissions. The field `default_bank_account` is a Link to `Bank Account`. The field `default_price_list` is a Link to `Price List`; not restricted by user permissions; its picker offers only records where `selling` = 1. The field `payment_terms` is a Link to `Payment Terms Template`. The field `loyalty_points_tab` is a Section Break field; its section opens expanded when `loyalty_program` has a value. The field `loyalty_program` is a Link to `Loyalty Program`; not copied to duplicates or amendments. The field `loyalty_program_tier` is a Data field; read-only, not copied to duplicates or amendments.

**Evidence** [customer.json L185–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L185-L192) `<module>`; [customer.json L294–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L294-L316) `<module>`; [customer.json L425–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L425-L433) `<module>`; [customer.json L484–499](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L484-L499) `<module>`; [customer.json L631–637](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L631-L637) `<module>`; [customer.py L38–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L38-L113) `Customer`

---

<a id="e-sell-order-100"></a>

### E-SELL-ORDER-100 · Customer fields address_contacts to first_name

`data-model` · trigger `validate` · applies to Customer · confidence high

Definition of the `Customer` fields. The field `address_contacts` is a Section Break field with option `fa fa-map-marker`; shown only when the record has already been saved. The field `address_html` is a HTML field; read-only; shown only when the record has already been saved. The field `contact_html` is a HTML field; read-only; shown only when the record has already been saved. The field `primary_address_and_contact_detail` is a Section Break field; hidden. The field `customer_primary_address` is a Link to `Address`; not copied to duplicates or amendments. The field `primary_address` is a Text Editor field; read-only, hidden, not copied to duplicates or amendments. The field `customer_primary_contact` is a Link to `Contact`; not copied to duplicates or amendments. The field `mobile_no` is a Read Only field with option `Mobile`; hidden, not copied to duplicates or amendments; filled from `customer_primary_contact.mobile_no`. The field `email_id` is a Read Only field with option `Email`; hidden, not copied to duplicates or amendments; filled from `customer_primary_contact.email_id`. The field `first_name` is a Read Only field; hidden, not copied to duplicates or amendments; filled from `customer_primary_contact.first_name`.

**Evidence** [customer.json L323–335](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L323-L335) `<module>`; [customer.json L346–388](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L346-L388) `<module>`; [customer.json L393–408](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L393-L408) `<module>`; [customer.json L687–694](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L687-L694) `<module>`; [customer.py L38–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L38-L113) `Customer`

---

<a id="e-sell-order-101"></a>

### E-SELL-ORDER-101 · Customer fields last_name to companies

`data-model` · trigger `validate` · applies to Customer · confidence high

Definition of the `Customer` fields. The field `last_name` is a Read Only field; hidden, not copied to duplicates or amendments; filled from `customer_primary_contact.last_name`. The field `accounts` is a child table of `Party Account` rows. The field `credit_limits` is a child table of `Customer Credit Limit` rows. The field `is_internal_customer` is a Check field; default `0`. The field `represents_company` is a Link to `Company`; unique, not restricted by user permissions; shown only when `is_internal_customer` is set. The field `companies` is a child table of `Allowed To Transact With` rows; shown only when `is_internal_customer` is set and `represents_company` is filled.

**Evidence** [customer.json L271–293](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L271-L293) `<module>`; [customer.json L413–420](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L413-L420) `<module>`; [customer.json L541–548](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L541-L548) `<module>`; [customer.json L695–702](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L695-L702) `<module>`; [customer.py L38–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L38-L113) `Customer`

---

<a id="e-sell-order-102"></a>

### E-SELL-ORDER-102 · Customer fields tax_id to frequently_bought_html

`data-model` · trigger `validate` · applies to Customer · confidence high

Definition of the `Customer` fields. The field `tax_id` is a Data field. The field `tax_category` is a Link to `Tax Category`. The field `tax_withholding_group` is a Link to `Tax Withholding Group`. The field `tax_withholding_category` is a Link to `Tax Withholding Category`. The field `items_tab` is a Tab Break field; shown only when the record has already been saved. The field `frequently_bought_html` is a HTML field.

**Evidence** [customer.json L248–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L248-L262) `<module>`; [customer.json L561–567](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L561-L567) `<module>`; [customer.json L710–716](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L710-L716) `<module>`; [customer.json L778–788](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L778-L788) `<module>`; [customer.py L38–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L38-L113) `Customer`

---

<a id="e-sell-order-103"></a>

### E-SELL-ORDER-103 · Customer fields party_specific_items_html to is_frozen

`data-model` · trigger `validate` · applies to Customer · confidence high

Definition of the `Customer` fields. The field `party_specific_items_html` is a HTML field. The field `company_restrictions_section` is a Section Break field; at permission level 1. The field `restrict_to_companies` is a Check field; default `0`; at permission level 1. The field `allowed_companies` is a multi-selection stored as `Company Restriction` rows; at permission level 1; shown only when `restrict_to_companies` is set; mandatory when `restrict_to_companies` is set. The field `so_required` is a Check field; default `0`. The field `dn_required` is a Check field; default `0`. The field `disabled` is a Check field; default `0`. The field `is_frozen` is a Check field; default `0`.

**Evidence** [customer.json L263–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L263-L270) `<module>`; [customer.json L456–463](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L456-L463) `<module>`; [customer.json L549–560](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L549-L560) `<module>`; [customer.json L587–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L587-L609) `<module>`; [customer.json L793–797](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L793-L797) `<module>`; [customer.py L38–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L38-L113) `Customer`

---

<a id="e-sell-order-104"></a>

### E-SELL-ORDER-104 · Customer fields on_hold to default_commission_rate

`data-model` · trigger `validate` · applies to Customer · confidence high

Definition of the `Customer` fields. The field `on_hold` is a Check field; default `0`. The field `release_date` is a Date field; shown only when `on_hold` is set. The field `sales_team_tab` is a Tab Break field with option `fa fa-group`; its section opens expanded when `default_sales_partner` has a value. The field `account_manager` is a Link to `User`. The field `sales_team` is a child table of `Sales Team` rows. The field `sales_team_section` is a Section Break field; its section opens expanded when `sales_team` has a value. The field `default_sales_partner` is a Link to `Sales Partner`; not restricted by user permissions. The field `default_commission_rate` is a Float field.

**Evidence** [customer.json L217–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L217-L222) `<module>`; [customer.json L469–483](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L469-L483) `<module>`; [customer.json L500–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L500-L531) `<module>`; [customer.json L610–618](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L610-L618) `<module>`; [customer.py L38–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L38-L113) `Customer`

---

<a id="e-sell-order-105"></a>

### E-SELL-ORDER-105 · Customer fields portal_users to customer_details

`data-model` · trigger `validate` · applies to Customer · confidence high

Definition of the `Customer` fields. The field `portal_users` is a child table of `Portal User` rows. The field `lead_name` is a Link to `Lead`; read-only, not copied to duplicates or amendments. The field `opportunity_name` is a Link to `Opportunity`; read-only, not copied to duplicates or amendments. The field `prospect_name` is a Link to `Prospect`; read-only, not copied to duplicates or amendments. The field `market_segment` is a Link to `Market Segment`. The field `industry` is a Link to `Industry Type`. The field `website` is a Data field. The field `language` is a Link to `Language`. The field `customer_pos_id` is a Data field; read-only, not copied to duplicates or amendments. The field `customer_details` is a Text field.

**Evidence** [customer.json L193–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L193-L204) `<module>`; [customer.json L317–322](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L317-L322) `<module>`; [customer.json L336–340](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L336-L340) `<module>`; [customer.json L434–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L434-L455) `<module>`; [customer.json L532–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L532-L540) `<module>`; [customer.json L568–576](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L568-L576) `<module>`; [customer.json L668–673](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L668-L673) `<module>`; [customer.json L678–686](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L678-L686) `<module>`; [customer.py L38–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L38-L113) `Customer`

---

<a id="e-sell-order-106"></a>

### E-SELL-ORDER-106 · Customer fields supplier_numbers to supplier_numbers

`data-model` · trigger `validate` · applies to Customer · confidence high

Definition of the `Customer` fields. The field `supplier_numbers` is a child table of `Supplier Number At Customer` rows.

**Evidence** [customer.json L703–709](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.json#L703-L709) `<module>`; [customer.py L38–113](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L38-L113) `Customer`

---

<a id="e-sell-order-107"></a>

### E-SELL-ORDER-107 · Customer Credit Limit identity and naming

`data-model` · trigger `validate` · applies to Customer Credit Limit · confidence high

`Customer Credit Limit` is a child table: its rows exist only inside a parent document and it declares no role permissions of its own. It is not submittable. The definition sets no naming rule. In addition a quick entry dialog is enabled, grid rows are editable in place. Lists sort by `creation` in `DESC` order.

**Evidence** [customer_credit_limit.json L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer_credit_limit/customer_credit_limit.json#L5-L5) `<module>`; [customer_credit_limit.json L52–63](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer_credit_limit/customer_credit_limit.json#L52-L63) `<module>`; [customer_credit_limit.py L9–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer_credit_limit/customer_credit_limit.py#L9-L28) `CustomerCreditLimit`

---

<a id="e-sell-order-108"></a>

### E-SELL-ORDER-108 · Customer Credit Limit fields company to bypass_credit_limit_check

`data-model` · trigger `validate` · applies to Customer Credit Limit · confidence high

Definition of the `Customer Credit Limit` fields. The field `company` is a Link to `Company`. The field `credit_limit` is a Currency field. The field `overdue_billing_threshold` is a Currency field; hidden. The field `bypass_credit_limit_check` is a Check field; default `0`.

**Evidence** [customer_credit_limit.json L15–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer_credit_limit/customer_credit_limit.json#L15-L30) `<module>`; [customer_credit_limit.json L35–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer_credit_limit/customer_credit_limit.json#L35-L50) `<module>`; [customer_credit_limit.py L9–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer_credit_limit/customer_credit_limit.py#L9-L28) `CustomerCreditLimit`

---

<a id="e-sell-order-109"></a>

### E-SELL-ORDER-109 · Installation Note identity and naming

`naming` · trigger `validate` · applies to Installation Note · confidence high

`Installation Note` is a standalone document type, not a child table, not a single settings record and not a tree. It is submittable, so records move from draft to submitted to cancelled. Records are named from a naming series held in `naming_series`, whose choices are `MAT-INS-.YYYY.-`. The title shown for a record comes from `customer_name`. The timeline is linked through `customer`. Lists sort by `creation` in `DESC` order.

**Evidence** [installation_note.json L47–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.json#L47-L57) `<module>`; [installation_note.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.json#L3-L3) `<module>`; [installation_note.json L240–246](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.json#L240-L246) `<module>`; [installation_note.json L270–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.json#L270-L274) `<module>`; [installation_note.py L13–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L13-L46) `InstallationNote`

---

<a id="e-sell-order-110"></a>

### E-SELL-ORDER-110 · Installation Note role permissions

`permission` · trigger `validate` · applies to Installation Note · confidence high

The `Installation Note` definition grants the following rights by role; a right that is not listed for a role is not granted by this entry. Role Sales User: amend, cancel, create, delete, email, print, read, report, share, submit, write. Role Sales User at permission level 1: read, report.

**Evidence** [installation_note.json L249–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.json#L249-L268) `<module>`; [installation_note.py L13–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L13-L46) `InstallationNote`

---

<a id="e-sell-order-111"></a>

### E-SELL-ORDER-111 · Installation Note fields naming_series to territory

`data-model` · trigger `validate` · applies to Installation Note · confidence high

Definition of the `Installation Note` fields. The field `naming_series` is a Select with the choices `MAT-INS-.YYYY.-`; mandatory, settable only once, not copied to duplicates or amendments. The field `customer` is a Link to `Customer`; mandatory. The field `customer_address` is a Link to `Address`; shown only when `customer` has a value. The field `contact_person` is a Link to `Contact`; shown only when `customer` has a value. The field `customer_name` is a Data field; read-only. The field `address_display` is a Text Editor field; read-only, hidden. The field `contact_display` is a Small Text field; read-only, hidden. The field `contact_mobile` is a Small Text field with option `Phone`; read-only; shown only when `customer` has a value. The field `contact_email` is a Data field with option `Email`; read-only; shown only when `customer` has a value. The field `territory` is a Link to `Territory`; mandatory; shown only when `customer` has a value.

**Evidence** [installation_note.json L47–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.json#L47-L138) `<module>`; [installation_note.py L13–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L13-L46) `InstallationNote`

---

<a id="e-sell-order-112"></a>

### E-SELL-ORDER-112 · Installation Note fields customer_group to remarks

`data-model` · trigger `validate` · applies to Installation Note · confidence high

Definition of the `Installation Note` fields. The field `customer_group` is a Link to `Customer Group`; shown only when `customer` has a value. The field `inst_date` is a Date field; mandatory. The field `inst_time` is a Time field. The field `status` is a Select with the choices `Draft`, `Submitted`, `Cancelled`; mandatory, read-only, not copied to duplicates or amendments; default `Draft`. The field `company` is a Link to `Company`; mandatory, remembered from the last selection. The field `project` is a Link to `Project`. The field `amended_from` is a Link to `Installation Note`; read-only, not copied to duplicates or amendments, not restricted by user permissions. The field `remarks` is a Small Text field.

**Evidence** [installation_note.json L58–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.json#L58-L70) `<module>`; [installation_note.json L139–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.json#L139-L146) `<module>`; [installation_note.json L153–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.json#L153-L215) `<module>`; [installation_note.json L231–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.json#L231-L236) `<module>`; [installation_note.py L13–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L13-L46) `InstallationNote`

---

<a id="e-sell-order-113"></a>

### E-SELL-ORDER-113 · Installation Note fields items to items

`data-model` · trigger `validate` · applies to Installation Note · confidence high

Definition of the `Installation Note` fields. The field `items` is a child table of `Installation Note Item` rows; mandatory.

**Evidence** [installation_note.json L222–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.json#L222-L230) `<module>`; [installation_note.py L13–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L13-L46) `InstallationNote`

---

<a id="e-sell-order-114"></a>

### E-SELL-ORDER-114 · Installation Note Item identity and naming

`naming` · trigger `validate` · applies to Installation Note Item · confidence high

`Installation Note Item` is a child table: its rows exist only inside a parent document and it declares no role permissions of its own. It is not submittable. Row names are random (`hash`). In addition field changes are tracked, grid rows are editable in place. Lists sort by `creation` in `ASC` order.

**Evidence** [installation_note_item.json L3–6](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note_item/installation_note_item.json#L3-L6) `<module>`; [installation_note_item.json L113–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note_item/installation_note_item.json#L113-L125) `<module>`; [installation_note_item.py L8–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note_item/installation_note_item.py#L8-L31) `InstallationNoteItem`

---

<a id="e-sell-order-115"></a>

### E-SELL-ORDER-115 · Installation Note Item fields item_code to prevdoc_doctype

`data-model` · trigger `validate` · applies to Installation Note Item · confidence high

Definition of the `Installation Note Item` fields. The field `item_code` is a Link to `Item`; mandatory. The field `serial_and_batch_bundle` is a Link to `Serial and Batch Bundle`; not copied to duplicates or amendments. The field `serial_no` is a Small Text field; not copied to duplicates or amendments. The field `qty` is a Float field; mandatory. The field `description` is a Text Editor field; read-only. The field `prevdoc_detail_docname` is a Data field; read-only, hidden, not copied to duplicates or amendments. The field `prevdoc_docname` is a Data field; read-only, hidden, not copied to duplicates or amendments. The field `prevdoc_doctype` is a Data field; read-only, hidden, not copied to duplicates or amendments.

**Evidence** [installation_note_item.json L19–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note_item/installation_note_item.json#L19-L110) `<module>`; [installation_note_item.py L8–31](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note_item/installation_note_item.py#L8-L31) `InstallationNoteItem`

---

<a id="e-sell-order-116"></a>

### E-SELL-ORDER-116 · Product Bundle identity and naming

`data-model` · trigger `validate` · applies to Product Bundle · confidence high

`Product Bundle` is a standalone document type, not a child table, not a single settings record and not a tree. It is not submittable. The definition sets no naming rule; the controller names the record after its parent item code `new_item_code` ([E-SELL-ORDER-085](/kb/rules/e-sell-order-1/#e-sell-order-085)). In addition records can be data imported. Link searches also look in `new_item_code,description`. Lists sort by `creation` in `ASC` order.

**Evidence** [product_bundle.json L3–3](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.json#L3-L3) `<module>`; [product_bundle.json L84–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.json#L84-L84) `<module>`; [product_bundle.json L145–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.json#L145-L147) `<module>`; [product_bundle.py L12–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.py#L12-L28) `ProductBundle`; [product_bundle.py L29–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.py#L29-L30) `ProductBundle.autoname`

---

<a id="e-sell-order-117"></a>

### E-SELL-ORDER-117 · Product Bundle role permissions

`permission` · trigger `validate` · applies to Product Bundle · confidence high

The `Product Bundle` definition grants the following rights by role; a right that is not listed for a role is not granted by this entry. Role Stock Manager: create, delete, email, print, read, report, share, write. Role Stock User: email, print, read, report. Role Sales User: create, delete, email, print, read, report, share, write. Role Accounts Manager: select. Role Accounts User: select. Role Delivery Manager: select. Role Delivery User: select. Role Maintenance Manager: select. Role Maintenance User: select.

**Evidence** [product_bundle.json L91–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.json#L91-L143) `<module>`; [product_bundle.py L12–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.py#L12-L28) `ProductBundle`

---

<a id="e-sell-order-118"></a>

### E-SELL-ORDER-118 · Product Bundle fields new_item_code to about

`data-model` · trigger `validate` · applies to Product Bundle · confidence high

Definition of the `Product Bundle` fields. The field `new_item_code` is a Link to `Item`; mandatory, not copied to duplicates or amendments. The field `description` is a Data field. The field `disabled` is a Check field; not copied to duplicates or amendments; default `0`. The field `items` is a child table of `Product Bundle Item` rows; mandatory. The field `about` is an HTML field that only displays fixed explanatory help about bundles: a bundle groups several items into another item, and the example given is selling a laptop and a backpack together at a special price; the bundle parent item is meant to be a non-stock sales item.

**Evidence** [product_bundle.json L25–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.json#L25-L43) `<module>`; [product_bundle.json L50–58](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.json#L50-L58) `<module>`; [product_bundle.json L63–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.json#L63-L76) `<module>`; [product_bundle.py L12–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.py#L12-L28) `ProductBundle`

---

<a id="e-sell-order-119"></a>

### E-SELL-ORDER-119 · Product Bundle Item identity and naming

`data-model` · trigger `validate` · applies to Product Bundle Item · confidence high

`Product Bundle Item` is a child table: its rows exist only inside a parent document and it declares no role permissions of its own. It is not submittable. The definition sets no naming rule. In addition field changes are tracked, grid rows are editable in place. Lists sort by `creation` in `DESC` order.

**Evidence** [product_bundle_item.json L5–5](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle_item/product_bundle_item.json#L5-L5) `<module>`; [product_bundle_item.json L70–81](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle_item/product_bundle_item.json#L70-L81) `<module>`; [product_bundle_item.py L8–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle_item/product_bundle_item.py#L8-L28) `ProductBundleItem`

---

<a id="e-sell-order-120"></a>

### E-SELL-ORDER-120 · Product Bundle Item fields item_code to uom

`data-model` · trigger `validate` · applies to Product Bundle Item · confidence high

Definition of the `Product Bundle Item` fields. The field `item_code` is a Link to `Item`; mandatory; its picker offers only records where `has_variants` = 0. The field `qty` is a Float field; mandatory. The field `description` is a Text Editor field; filled from `item_code.description` only when empty. The field `rate` is a Float field; hidden. The field `uom` is a Link to `UOM`; read-only; filled from `item_code.stock_uom` only when empty.

**Evidence** [product_bundle_item.json L15–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle_item/product_bundle_item.json#L15-L67) `<module>`; [product_bundle_item.py L8–28](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle_item/product_bundle_item.py#L8-L28) `ProductBundleItem`

---
