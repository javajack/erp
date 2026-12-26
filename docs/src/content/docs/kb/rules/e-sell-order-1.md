---
title: "E-SELL-ORDER: rules 001 to 094"
description: "Rule catalogue for Sales orders, quotations and related selling documents, part 1 of 1."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 1 for [Sales orders, quotations and related selling documents](/kb/trade/e-sell-order/). Source: `frappe/erpnext` at `3eb2a9435466`.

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

Load addresses and contacts, then put the party dashboard response in `dashboard_info` using the customer type, key and loyalty program. This supplies form context without a customer save.

**Conditions**

- This supplies form context without a customer save.

**Open questions**

- Which dashboard measures are returned by the shared party service for each role?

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

In customer name mode trim the string and store it back as `customer_name`. Unless a matching customer key exists outside import, return it as is. For a collision find the maximum suffix among keys matching the name followed by space, hyphen, space and a wildcard. PostgreSQL extracts terminal digits as integers, other databases cast the last space-separated part to unsigned. Default the maximum to zero, increment it and append with the same separator. Alert the user and return the new key.

**Conditions**

- Unless a matching customer key exists outside import, return it as is.
- For a collision find the maximum suffix among keys matching the name followed by space, hyphen, space and a wildcard.
- Default the maximum to zero, increment it and append with the same separator.

**Steps**

1. In customer name mode trim the string and store it back as `customer_name`. Unless a matching customer key exists outside import, return it as is.
2. For a collision find the maximum suffix among keys matching the name followed by space, hyphen, space and a wildcard. PostgreSQL extracts terminal digits as integers, other databases cast the last space-separated part to unsigned. Default the maximum to zero, increment it and append with the same separator. Alert the user and return the new key.

**Refused when**

- Reject a blank trimmed name as required.

**Edge cases**

- Unless a matching customer key exists outside import, return it as is.
- Default the maximum to zero, increment it and append with the same separator.
- Alert the user and return the new key.

**Porting notes**

- The maximum query does not lock the prefix. Concurrent allocations can collide and LIKE wildcards in names can broaden matches.

**Evidence** [customer.py L136–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L136-L188) `Customer.get_customer_name`

**Tests cited** `TestCustomer.test_duplicate_customer`

---

<a id="e-sell-order-006"></a>

### E-SELL-ORDER-006 · Customer validation order

`automation` · trigger `validate` · applies to Customer · confidence high

Record newness and the incoming lead, check the group and render a changed primary address with permission checks unless permissions are ignored. Check lead uniqueness, party accounts, duplicate credit companies and changed limits. Select loyalty, detect group change, check bank and internal status, primary links and prospect, then process portal roles, account currencies and selling price list.

**Conditions**

- Record newness and the incoming lead, check the group and render a changed primary address with permission checks unless permissions are ignored.

**Steps**

1. Record newness and the incoming lead, check the group and render a changed primary address with permission checks unless permissions are ignored.
2. Check lead uniqueness, party accounts, duplicate credit companies and changed limits. Select loyalty, detect group change, check bank and internal status, primary links and prospect, then process portal roles, account currencies and selling price list.

**Edge cases**

- Record newness and the incoming lead, check the group and render a changed primary address with permission checks unless permissions are ignored.

**Evidence** [customer.py L194–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L194-L214) `Customer.validate`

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

For each customer account use its currency or resolve the party account currency if missing. Compare with the first submitted uncancelled general ledger row for that customer and row company, without explicit ordering. Cache per party type, party and company, refreshing missing results. When all three currencies exist, compare customer billing currency against account currency and the default company currency, using the row company if there is no default company.

**Conditions**

- For each customer account use its currency or resolve the party account currency if missing.
- Compare with the first submitted uncancelled general ledger row for that customer and row company, without explicit ordering.
- When all three currencies exist, compare customer billing currency against account currency and the default company currency, using the row company if there is no default company.

**Refused when**

- Reject a conflict with existing ledger currency and require that currency.
- Reject billing currency outside both choices and explain the allowed pair.

**Edge cases**

- For each customer account use its currency or resolve the party account currency if missing.
- Cache per party type, party and company, refreshing missing results.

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

### E-SELL-ORDER-016 · Replace group defaults

`defaulting` · trigger `api:erpnext.selling.doctype.customer.customer.Customer.get_customer_group_details` · applies to Customer · confidence high

On POST load the selected group and empty accounts, credit limits, payment terms and price list. Copy each group account with company and advance account, and each credit row with company, limit, overdue threshold and bypass flag. Copy nonempty terms and default list, then save even if the group supplied nothing.

**Conditions**

- On POST load the selected group and empty accounts, credit limits, payment terms and price list.
- Copy each group account with company and advance account, and each credit row with company, limit, overdue threshold and bypass flag.
- Copy nonempty terms and default list, then save even if the group supplied nothing.

**Steps**

1. On POST load the selected group and empty accounts, credit limits, payment terms and price list.
2. Copy each group account with company and advance account, and each credit row with company, limit, overdue threshold and bypass flag. Copy nonempty terms and default list, then save even if the group supplied nothing.

**Edge cases**

- On POST load the selected group and empty accounts, credit limits, payment terms and price list.

**Evidence** [customer.py L238–266](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L238-L266) `Customer.get_customer_group_details`

**Tests cited** `TestCustomer.test_get_customer_group_details`

---

<a id="e-sell-order-017"></a>

### E-SELL-ORDER-017 · Propagate group changes

`state` · trigger `on_update` · applies to Customer · confidence high

During validation reset the request group-change flag and set it only for a nonlocal customer whose group differs from storage. On update propagate the new customer group through linked documents only under that flag, excluding Lead, Opportunity, POS Profile, Tax Rule and Pricing Rule.

**Conditions**

- During validation reset the request group-change flag and set it only for a nonlocal customer whose group differs from storage.
- On update propagate the new customer group through linked documents only under that flag, excluding Lead, Opportunity, POS Profile, Tax Rule and Pricing Rule.

**Porting notes**

- The flag is request scoped, so nested saves can change it.

**Evidence** [customer.py L268–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L268-L273) `Customer.check_customer_group_change`; [customer.py L358–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L358-L358) `Customer.on_update`; [customer.py L366–371](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L366-L371) `Customer.update_customer_groups`

---

<a id="e-sell-order-018"></a>

### E-SELL-ORDER-018 · Company bank ownership

`validation` · trigger `validate` · applies to Customer · confidence high

When a default bank account is supplied, read its company-account flag. A blank account bypasses the check.

**Conditions**

- When a default bank account is supplied, read its company-account flag.

**Refused when**

- Reject a missing or false flag and tell the user to select a company account.

**Edge cases**

- A blank account bypasses the check.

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

Check for a name clash, ensure primary contact then address, and process conversion if the stored validation flag for the lead differs from the current lead. Only for a new record inherit contact links and communications. Finally propagate group changes and link portal contacts.

**Conditions**

- Check for a name clash, ensure primary contact then address, and process conversion if the stored validation flag for the lead differs from the current lead.
- Only for a new record inherit contact links and communications.

**Evidence** [customer.py L346–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L346-L360) `Customer.on_update`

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

---

<a id="e-sell-order-024"></a>

### E-SELL-ORDER-024 · Primary contact creation

`automation` · trigger `on_update` · applies to Customer · confidence high

Mark a selected contact primary. Without a selection, skip creation if a Dynamic Link connects any contact to the lead. Otherwise create a contact only if mobile, email, first or last name exists, and persist its key plus the customer mobile and email.

**Conditions**

- Without a selection, skip creation if a Dynamic Link connects any contact to the lead.
- Otherwise create a contact only if mobile, email, first or last name exists, and persist its key plus the customer mobile and email.

**Edge cases**

- Otherwise create a contact only if mobile, email, first or last name exists, and persist its key plus the customer mobile and email.

**Evidence** [customer.py L373–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L373-L381) `Customer.create_primary_contact`; [customer.py L383–390](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L383-L390) `Customer.lead_has_contact`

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

For a newly inserted customer with a first address line, insert a linked address titled from the party name, using both lines, city, state, postal code and country. The helper also accepts supplier names and defaults both primary and shipping flags on. Pass through the permission override when flags exist. Store the new address key and rendered display. Otherwise mark an existing primary address primary if selected.

**Conditions**

- For a newly inserted customer with a first address line, insert a linked address titled from the party name, using both lines, city, state, postal code and country.
- The helper also accepts supplier names and defaults both primary and shipping flags on.
- Pass through the permission override when flags exist.
- Otherwise mark an existing primary address primary if selected.

**Refused when**

- Refuse address creation and list any missing city or country.

**Edge cases**

- Otherwise mark an existing primary address primary if selected.

**Evidence** [customer.py L392–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L392-L402) `Customer.create_primary_address`; [customer.py L1149–1185](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1149-L1185) `make_address`

**Tests cited** `TestCustomer.test_primary_address_text_follows_primary_address`

---

<a id="e-sell-order-028"></a>

### E-SELL-ORDER-028 · Lead conversion

`state` · trigger `after_insert` · applies to Customer · confidence medium

On insertion or a lead change detected on update, skip a blank lead. Set the lead to Converted and invoke its prospect refresh. For each quotation and opportunity naming that lead as a Lead party, retain only writable records. Recheck type and party in the bulk write, replacing each party type with Customer and party key with this customer.

**Conditions**

- On insertion or a lead change detected on update, skip a blank lead.
- For each quotation and opportunity naming that lead as a Lead party, retain only writable records.
- Recheck type and party in the bulk write, replacing each party type with Customer and party key with this customer.

**Edge cases**

- On insertion or a lead change detected on update, skip a blank lead.

**Open questions**

- What additional prospect changes does the Lead controller make?

**Evidence** [customer.py L190–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L190-L192) `Customer.after_insert`; [customer.py L351–352](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L351-L352) `Customer.on_update`; [customer.py L404–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L404-L414) `Customer.update_lead_status`; [customer.py L416–429](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L416-L429) `Customer.link_lead_records`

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

For a new customer with a lead and history carry-forward enabled, copy comments and then link communications from that lead with the permission override. Otherwise leave history alone.

**Conditions**

- For a new customer with a lead and history carry-forward enabled, copy comments and then link communications from that lead with the permission override.
- Otherwise leave history alone.

**Settings**

- CRM Settings `carry_forward_communication_and_comments` enables inheritance.

**Edge cases**

- Otherwise leave history alone.

**Evidence** [customer.py L354–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L354-L356) `Customer.on_update`; [customer.py L458–467](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L458-L467) `Customer.copy_communication`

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

`defaulting` · trigger `api:erpnext.selling.doctype.customer.customer.Customer.set_loyalty_program` · applies to Customer · confidence high

Return names of all automatic opt-in programs beginning by today and ending today or later, treating a null end as 2500-01-01. Each specified group and territory must contain the customer value in its own node or descendants, independent of viewer permissions. During validation keep an existing choice, assign a sole match, prompt for manual choice on multiple matches and leave empty if none.

**Conditions**

- Each specified group and territory must contain the customer value in its own node or descendants, independent of viewer permissions.
- During validation keep an existing choice, assign a sole match, prompt for manual choice on multiple matches and leave empty if none.

**Edge cases**

- Return names of all automatic opt-in programs beginning by today and ending today or later, treating a null end as 2500-01-01.
- During validation keep an existing choice, assign a sole match, prompt for manual choice on multiple matches and leave empty if none.

**Evidence** [customer.py L563–578](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L563-L578) `Customer.set_loyalty_program`; [customer.py L675–700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L675-L700) `get_loyalty_programs`; [customer.py L703–705](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L703-L705) `get_nested_links`

---

<a id="e-sell-order-037"></a>

### E-SELL-ORDER-037 · Start quotation

`integration` · trigger `api:erpnext.selling.doctype.customer.customer.make_quotation` · applies to Customer · confidence high

Map customer key to quotation party on the optional target and set the recipient type to Customer. Apply nonempty default price list and currency independently, then populate missing values, set other charges and recalculate taxes and totals. Return the mapped document.

**Conditions**

- Map customer key to quotation party on the optional target and set the recipient type to Customer.

**Edge cases**

- Apply nonempty default price list and currency independently, then populate missing values, set other charges and recalculate taxes and totals.
- Return the mapped document.

**Evidence** [customer.py L581–604](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L581-L604) `make_quotation`

**Tests cited** `TestCustomer.test_quotation_from_customer_uses_actual_exchange_rate`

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

For opportunity and payment mapping prefer the primary address unless missing or disabled, then request the default address. Prefer primary contact or otherwise request the default contact. Only write found values, including full name, email and mobile from the selected contact.

**Conditions**

- For opportunity and payment mapping prefer the primary address unless missing or disabled, then request the default address.
- Prefer primary contact or otherwise request the default contact.
- Only write found values, including full name, email and mobile from the selected contact.

**Edge cases**

- For opportunity and payment mapping prefer the primary address unless missing or disabled, then request the default address.
- Prefer primary contact or otherwise request the default contact.

**Open questions**

- How are ties among default addresses and contacts ordered by the shared contacts service?

**Evidence** [customer.py L656–672](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L656-L672) `_set_missing_values`

---

<a id="e-sell-order-041"></a>

### E-SELL-ORDER-041 · Search primary records

`permission` · trigger `api:erpnext.selling.doctype.customer.customer.get_customer_primary` · applies to Customer · confidence high

Sanitize search inputs, allow only Contact or Address and check customer access. Join the requested table by name to Dynamic Link parents matching Customer and the supplied party. Return names containing the search pattern plus email for contacts, without explicit ordering, pagination, parent-type constraint or separate contact permission filter.

**Conditions**

- Sanitize search inputs, allow only Contact or Address and check customer access.
- Return names containing the search pattern plus email for contacts, without explicit ordering, pagination, parent-type constraint or separate contact permission filter.

**Refused when**

- Deny an unsupported target type as invalid.
- Deny a customer the caller cannot access.

**Edge cases**

- Return names containing the search pattern plus email for contacts, without explicit ordering, pagination, parent-type constraint or separate contact permission filter.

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

Use submitted customer and company deliveries outside Closed and Stopped with positive base net total and neither order nor invoice references on the line, accepting null or empty references. Left join billed stock from [E-SELL-ORDER-045](/kb/rules/e-sell-order-1/#e-sell-order-045) and default absent billed and returned quantities to zero. Include only stock exceeding their sum. Prorate the base grand total and return zero for an empty sum.

**Conditions**

- Use submitted customer and company deliveries outside Closed and Stopped with positive base net total and neither order nor invoice references on the line, accepting null or empty references.
- Include only stock exceeding their sum.
- Prorate the base grand total and return zero for an empty sum.

**Edge cases**

- Use submitted customer and company deliveries outside Closed and Stopped with positive base net total and neither order nor invoice references on the line, accepting null or empty references.
- Left join billed stock from [E-SELL-ORDER-045](/kb/rules/e-sell-order-1/#e-sell-order-045) and default absent billed and returned quantities to zero.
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

- Otherwise find users of that role or Sales Master Manager when unset.

**Evidence** [customer.py L728–776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L728-L776) `check_credit_limit`; [customer.py L797–799](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L797-L799) `get_credit_controller_users`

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

For the supplied invoice keys group Sales Invoice payment schedules by parent. Include only due dates strictly before today, returning floating sums keyed by invoice. No matching schedule leaves the key absent.

**Conditions**

- For the supplied invoice keys group Sales Invoice payment schedules by parent.
- Include only due dates strictly before today, returning floating sums keyed by invoice.

**Edge cases**

- No matching schedule leaves the key absent.

**Formula**

Payable = sum of `base_payment_amount` per parent.

**Evidence** [customer.py L892–906](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L892-L906) `get_past_due_payable_amounts`

**Tests cited** `TestCustomer.test_get_customer_overdue_amount_follows_payment_terms`

---

<a id="e-sell-order-055"></a>

### E-SELL-ORDER-055 · Overdue company balance

`calculation` · trigger `called-by:get_customer_overdue_amount` · applies to Customer, Customer Credit Limit · confidence high

Return zero without positive outstanding invoices. For each, if the payable sum is absent count its entire balance only when the invoice has a due date before today. Otherwise subtract implied payments from past due instalments, floor at zero and cap at outstanding. Sum the resulting portions without additional rounding.

**Conditions**

- Return zero without positive outstanding invoices.
- For each, if the payable sum is absent count its entire balance only when the invoice has a due date before today.
- Otherwise subtract implied payments from past due instalments, floor at zero and cap at outstanding.
- Sum the resulting portions without additional rounding.

**Edge cases**

- Return zero without positive outstanding invoices.
- For each, if the payable sum is absent count its entire balance only when the invoice has a due date before today.
- Otherwise subtract implied payments from past due instalments, floor at zero and cap at outstanding.

**Formula**

Paid = `base_grand_total` − outstanding. Scheduled portion = min(outstanding, max(payable − paid, 0)).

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

### E-SELL-ORDER-057 · Overview response

`report` · trigger `api:erpnext.selling.doctype.customer.customer_overview.<module>` · applies to Customer · confidence high

After access checks normalize unknown periods to Current Fiscal Year. Use today as the reference and return party, company, cached currency, period, date strings and accounting permission. Evaluate position, trend and pipeline independently. A failed section becomes null with an error flag and a logged exception, leaving other results available.

**Conditions**

- After access checks normalize unknown periods to Current Fiscal Year.
- A failed section becomes null with an error flag and a logged exception, leaving other results available.

**Edge cases**

- Use today as the reference and return party, company, cached currency, period, date strings and accounting permission.
- A failed section becomes null with an error flag and a logged exception, leaving other results available.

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

`calculation` · trigger `called-by:permitted` · applies to Customer · confidence high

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

`calculation` · trigger `called-by:pct_change` · applies to Customer · confidence high

Return null for a false prior amount. Otherwise divide the signed change by the magnitude of the prior amount and express as a percentage rounded to one decimal by [E-SELL-ORDER-001](/kb/rules/e-sell-order-1/#e-sell-order-001).

**Conditions**

- Return null for a false prior amount.
- Otherwise divide the signed change by the magnitude of the prior amount and express as a percentage rounded to one decimal by [E-SELL-ORDER-001](/kb/rules/e-sell-order-1/#e-sell-order-001).

**Edge cases**

- Return null for a false prior amount.
- Otherwise divide the signed change by the magnitude of the prior amount and express as a percentage rounded to one decimal by [E-SELL-ORDER-001](/kb/rules/e-sell-order-1/#e-sell-order-001).

**Formula**

(current − previous) / abs(previous) × 100.

**Evidence** [customer_overview.py L500–503](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L500-L503) `pct_change`

---

<a id="e-sell-order-061"></a>

### E-SELL-ORDER-061 · Monthly trend

`calculation` · trigger `called-by:permitted` · applies to Customer · confidence high

Without accounting access return null. Group visible submitted nonopening invoices for the customer and company inside inclusive posting dates by posting day, then sum base net totals by month. Emit first-of-month points chronologically from the first to last month inclusive, filling gaps with zero. Flag the reference month and whether it occurs. Exclude that month from the average, retaining empty closed months.

**Conditions**

- Without accounting access return null.
- Group visible submitted nonopening invoices for the customer and company inside inclusive posting dates by posting day, then sum base net totals by month.
- Emit first-of-month points chronologically from the first to last month inclusive, filling gaps with zero.
- Exclude that month from the average, retaining empty closed months.

**Edge cases**

- Without accounting access return null.
- Emit first-of-month points chronologically from the first to last month inclusive, filling gaps with zero.
- Exclude that month from the average, retaining empty closed months.

**Formula**

Average = sum of closed monthly totals / closed month count, or zero without closed months.

**Evidence** [customer_overview.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L115-L118) `permitted`; [customer_overview.py L121–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L121-L129) `invoice_filters`; [customer_overview.py L290–321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L290-L321) `trend`

**Tests cited** `TestCustomerOverview.test_last_twelve_months_has_twelve_calendar_buckets`

---

<a id="e-sell-order-062"></a>

### E-SELL-ORDER-062 · Pipeline permissions and quotations

`report` · trigger `called-by:pipeline` · applies to Customer · confidence high

Independently include quotation and sales order tiles with read permission and unpaid invoices with accounts access. For quotations count readable submitted Open records addressed to this Customer in this company and sum their company grand totals, defaulting the sum to zero. The overview period does not filter these tiles.

**Conditions**

- Independently include quotation and sales order tiles with read permission and unpaid invoices with accounts access.
- For quotations count readable submitted Open records addressed to this Customer in this company and sum their company grand totals, defaulting the sum to zero.

**Edge cases**

- For quotations count readable submitted Open records addressed to this Customer in this company and sum their company grand totals, defaulting the sum to zero.

**Evidence** [customer_overview.py L324–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L324-L332) `pipeline`; [customer_overview.py L335–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L335-L348) `quotation_tiles`; [customer_overview.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L115-L118) `permitted`

**Tests cited** `TestCustomerOverview.test_overview_sections`, `TestCustomerOverview.test_invoice_data_needs_accounts_access`

---

<a id="e-sell-order-063"></a>

### E-SELL-ORDER-063 · Order backlog

`calculation` · trigger `called-by:<module>` · applies to Customer · confidence high

From readable submitted company orders for the customer exclude Closed, Completed and On Hold. Count delivery candidates below full delivery without delivery skipping and count those dated for delivery strictly before the reference day. Independently count orders below full billing. Sum remaining company grand total shares separately, defaulting empty figures to zero.

**Conditions**

- From readable submitted company orders for the customer exclude Closed, Completed and On Hold.
- Count delivery candidates below full delivery without delivery skipping and count those dated for delivery strictly before the reference day.

**Edge cases**

- Sum remaining company grand total shares separately, defaulting empty figures to zero.

**Formula**

Delivery = sum of `base_grand_total` × (100 − `per_delivered`) / 100. Billing substitutes `per_billed`.

**Evidence** [customer_overview.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L12-L12) `<module>`; [customer_overview.py L351–385](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L351-L385) `sales_order_tiles`; [customer_overview.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L115-L118) `permitted`

**Tests cited** `TestCustomerOverview.test_overview_sections`

---

<a id="e-sell-order-064"></a>

### E-SELL-ORDER-064 · Unpaid invoices

`calculation` · trigger `called-by:base_outstanding` · applies to Customer · confidence high

Count readable submitted nonreturn invoices for the customer and company with positive balances, with a separate count due strictly before the reference date. Sum outstanding directly for company-currency accounts and multiply by invoice conversion rate otherwise. Empty figures yield zero.

**Conditions**

- Count readable submitted nonreturn invoices for the customer and company with positive balances, with a separate count due strictly before the reference date.
- Sum outstanding directly for company-currency accounts and multiply by invoice conversion rate otherwise.

**Edge cases**

- Sum outstanding directly for company-currency accounts and multiply by invoice conversion rate otherwise.
- Empty figures yield zero.

**Formula**

Value = sum of `outstanding_amount` × (one for company currency, else `conversion_rate`).

**Evidence** [customer_overview.py L388–394](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L388-L394) `base_outstanding`; [customer_overview.py L397–414](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L397-L414) `unpaid_invoices`; [customer_overview.py L115–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L115-L118) `permitted`

**Tests cited** `TestCustomerOverview.test_overview_sections`

---

<a id="e-sell-order-065"></a>

### E-SELL-ORDER-065 · Receivables panel

`report` · trigger `api:erpnext.selling.doctype.customer.customer_overview.get_customer_receivables` · applies to Customer · confidence high

After access checks return null without receivables access. Otherwise return company currency, current net outstanding with unpaid count and collection days, overdue compared with thirty days earlier, advances, credit and ageing. Mark a positive overdue change unfavourable.

**Conditions**

- After access checks return null without receivables access.
- Otherwise return company currency, current net outstanding with unpaid count and collection days, overdue compared with thirty days earlier, advances, credit and ageing.

**Edge cases**

- After access checks return null without receivables access.
- Otherwise return company currency, current net outstanding with unpaid count and collection days, overdue compared with thirty days earlier, advances, credit and ageing.

**Evidence** [customer_overview.py L52–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L52-L76) `get_customer_receivables`

**Tests cited** `TestCustomerOverview.test_receivables_ageing_adds_up_to_outstanding`, `TestCustomerOverview.test_historical_overdue_uses_report_date`

---

<a id="e-sell-order-066"></a>

### E-SELL-ORDER-066 · Restrict exposure disclosure

`permission` · trigger `called-by:_unrestricted_read` · applies to Customer · confidence high

Return the floating credit limit. Show full customer exposure only when GL Entry, Sales Order and Delivery Note each have read permission and no match conditions. Otherwise return null usage.

**Conditions**

- Show full customer exposure only when GL Entry, Sales Order and Delivery Note each have read permission and no match conditions.
- Otherwise return null usage.

**Edge cases**

- Return the floating credit limit.
- Otherwise return null usage.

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

Run Accounts Receivable for the company and customer as of the requested report date using due-date ageing at report date and breaks at 30, 60 and 90 days. Sum outstanding over all rows including credits. For overdue and bucket amounts sum only rows with positive outstanding. Present not due then the four report ranges in order.

**Conditions**

- Run Accounts Receivable for the company and customer as of the requested report date using due-date ageing at report date and breaks at 30, 60 and 90 days.
- For overdue and bucket amounts sum only rows with positive outstanding.

**Formula**

Overdue = positive-row sum of `total_due`. Not due = positive-row outstanding − overdue.

**Evidence** [customer_overview.py L214–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L214-L249) `receivables`

**Tests cited** `TestCustomerOverview.test_receivables_ageing_adds_up_to_outstanding`, `TestCustomerOverview.test_historical_overdue_uses_report_date`

---

<a id="e-sell-order-069"></a>

### E-SELL-ORDER-069 · Ageing percentage

`calculation` · trigger `called-by:ageing` · applies to Customer · confidence high

Retain all buckets. Sum their values separately for all and overdue buckets, returning zero percentage for zero total and otherwise rounding to one decimal with [E-SELL-ORDER-001](/kb/rules/e-sell-order-1/#e-sell-order-001).

**Conditions**

- Sum their values separately for all and overdue buckets, returning zero percentage for zero total and otherwise rounding to one decimal with [E-SELL-ORDER-001](/kb/rules/e-sell-order-1/#e-sell-order-001).

**Edge cases**

- Sum their values separately for all and overdue buckets, returning zero percentage for zero total and otherwise rounding to one decimal with [E-SELL-ORDER-001](/kb/rules/e-sell-order-1/#e-sell-order-001).

**Formula**

Overdue percentage = overdue / total × 100.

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

### E-SELL-ORDER-071 · Recent transactions

`report` · trigger `api:erpnext.selling.doctype.customer.customer_overview.get_customer_transactions` · applies to Customer · confidence high

Check access. Accept one of Sales Invoice, Sales Order or Payment Entry and query all three for any other selection. Require type read and additionally accounting access for invoices and payments. Coerce limit to integer, substitute 20 for false and cap at 100 without a lower bound. Fetch up to that limit per type, merge by descending date string then descending name and slice again at that limit.

**Conditions**

- Accept one of Sales Invoice, Sales Order or Payment Entry and query all three for any other selection.
- Require type read and additionally accounting access for invoices and payments.
- Coerce limit to integer, substitute 20 for false and cap at 100 without a lower bound.

**Evidence** [customer_overview.py L417–437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L417-L437) `get_customer_transactions`

**Tests cited** `TestCustomerOverview.test_transactions_are_capped`

---

<a id="e-sell-order-072"></a>

### E-SELL-ORDER-072 · Transaction rows

`report` · trigger `called-by:_txn_specs` · applies to Customer · confidence high

List submitted company records by customer or Customer party for payments, newest transaction date for orders or posting date otherwise, then newest creation, within the supplied limit. Return name, type, translated label, date string and status. Orders and invoices show base grand total, payments show base paid amount with Submitted status. Only invoices show outstanding, scaled by conversion rate unless account and company currency agree, and returns override invoice status to Return.

**Conditions**

- List submitted company records by customer or Customer party for payments, newest transaction date for orders or posting date otherwise, then newest creation, within the supplied limit.
- Orders and invoices show base grand total, payments show base paid amount with Submitted status.
- Only invoices show outstanding, scaled by conversion rate unless account and company currency agree, and returns override invoice status to Return.

**Edge cases**

- List submitted company records by customer or Customer party for payments, newest transaction date for orders or posting date otherwise, then newest creation, within the supplied limit.
- Return name, type, translated label, date string and status.
- Only invoices show outstanding, scaled by conversion rate unless account and company currency agree, and returns override invoice status to Return.

**Evidence** [customer_overview.py L440–477](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L440-L477) `_txn_specs`; [customer_overview.py L480–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L480-L497) `_fetch_rows`

**Tests cited** `TestCustomerOverview.test_transactions_are_capped`

---

<a id="e-sell-order-073"></a>

### E-SELL-ORDER-073 · Available overview companies

`permission` · trigger `api:erpnext.selling.doctype.customer.customer_overview.get_customer_companies` · applies to Customer · confidence high

After customer access, union visible distinct companies across readable submitted customer orders, invoices, quotations addressed to the customer, customer payments and uncancelled customer ledger rows. Remove null and sort ascending. This lookup uses individual type access.

**Conditions**

- After customer access, union visible distinct companies across readable submitted customer orders, invoices, quotations addressed to the customer, customer payments and uncancelled customer ledger rows.

**Edge cases**

- Remove null and sort ascending.

**Evidence** [customer_overview.py L506–523](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer_overview.py#L506-L523) `get_customer_companies`

**Tests cited** `TestCustomerOverview.test_companies_include_journal_entry_receivables`

---

<a id="e-sell-order-074"></a>

### E-SELL-ORDER-074 · Installation party

`defaulting` · trigger `validate` · applies to Installation Note, Installation Note Item · confidence high

For a changed nonblank customer fill unsent name, territory, group, default contact and default address, skipping addresses without read permission unless permissions are ignored. On party or address change render an unsent display from the selected address subject to the same permission override. Fill unsent contact details when the person changes. Then check dates, presence of items and references before income defaults.

**Conditions**

- For a changed nonblank customer fill unsent name, territory, group, default contact and default address, skipping addresses without read permission unless permissions are ignored.
- On party or address change render an unsent display from the selected address subject to the same permission override.
- Fill unsent contact details when the person changes.
- Then check dates, presence of items and references before income defaults.

**Edge cases**

- For a changed nonblank customer fill unsent name, territory, group, default contact and default address, skipping addresses without read permission unless permissions are ignored.

**Evidence** [installation_note.py L66–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L66-L74) `InstallationNote.validate`; [transaction_base.py L316–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L316-L361) `TransactionBase.set_customer_details`

---

<a id="e-sell-order-075"></a>

### E-SELL-ORDER-075 · Item income defaults

`defaulting` · trigger `validate` · applies to Installation Note, Installation Note Item · confidence high

Visit items sorted by code with blank keys first. Only for rows supplying both code and income account different from the cached company default, pass the row account as the item’s company income default.

**Conditions**

- Visit items sorted by code with blank keys first.
- Only for rows supplying both code and income account different from the cached company default, pass the row account as the item’s company income default.

**Edge cases**

- Visit items sorted by code with blank keys first.

**Evidence** [installation_note.py L72–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L72-L74) `InstallationNote.validate`; [selling_controller.py L1468–1481](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/selling_controller.py#L1468-L1481) `set_default_income_account_for_item`

---

<a id="e-sell-order-076"></a>

### E-SELL-ORDER-076 · Delivery date floor

`validation` · trigger `validate` · applies to Installation Note, Installation Note Item · confidence high

For every row naming a delivery compare its posting date to the installation date. Same-day installation passes and unreferenced rows are skipped.

**Conditions**

- For every row naming a delivery compare its posting date to the installation date.
- Same-day installation passes and unreferenced rows are skipped.

**Refused when**

- Reject an earlier installation and identify the item.

**Edge cases**

- Same-day installation passes and unreferenced rows are skipped.

**Evidence** [installation_note.py L68–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L68-L68) `InstallationNote.validate`; [installation_note.py L152–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L152-L159) `InstallationNote.validate_installation_date`

---

<a id="e-sell-order-077"></a>

### E-SELL-ORDER-077 · Installation items

`validation` · trigger `validate` · applies to Installation Note, Installation Note Item · confidence high

Require a nonempty installation item table before checking delivery references.

**Conditions**

- Require a nonempty installation item table before checking delivery references.

**Refused when**

- If empty ask the user to bring in delivery items.

**Evidence** [installation_note.py L69–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L69-L69) `InstallationNote.validate`; [installation_note.py L161–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L161-L163) `InstallationNote.check_item_table`

---

<a id="e-sell-order-078"></a>

### E-SELL-ORDER-078 · Delivery row ownership

`validation` · trigger `validate` · applies to Installation Note, Installation Note Item · confidence high

When a detail key exists look up its parent and submission state, then require that parent to equal the named delivery. Compare referenced delivery customer and company and detail item code against nonblank source values. Repeated detail references are allowed.

**Conditions**

- When a detail key exists look up its parent and submission state, then require that parent to equal the named delivery.

**Refused when**

- Reject a missing or nonsubmitted detail and require submitted delivery.
- Reject a detail outside the specified delivery and identify the row.
- Reject an unresolved document reference as invalid.
- Reject different customer, company or item and require a matching value.

**Evidence** [installation_note.py L76–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L76-L91) `InstallationNote.validate_with_previous_doc`; [installation_note.py L93–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L93-L115) `InstallationNote.validate_prevdoc_references`; [transaction_base.py L129–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L129-L155) `TransactionBase.validate_with_previous_doc`

**Tests cited** `TestInstallationNote.test_item_must_match_delivery_note_row`, `TestInstallationNote.test_cannot_install_against_cancelled_delivery_note`, `TestInstallationNote.test_cannot_install_against_foreign_delivery_row`

---

<a id="e-sell-order-079"></a>

### E-SELL-ORDER-079 · Serial applicability

`validation` · trigger `on_submit` · applies to Installation Note, Installation Note Item · confidence high

For each installation row read the item serialization flag. An exact value of one requires a truthy serial field. Other values forbid nonblank trimmed serial text.

**Conditions**

- For each installation row read the item serialization flag.
- An exact value of one requires a truthy serial field.

**Refused when**

- Reject missing serials on a serialized item.
- Reject serials for an unserialized item.

**Evidence** [installation_note.py L117–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L117-L122) `InstallationNote.is_serial_no_added`; [installation_note.py L140–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L140-L145) `InstallationNote.validate_serial_no`; [installation_note.py L168–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L168-L169) `InstallationNote.on_submit`

---

<a id="e-sell-order-080"></a>

### E-SELL-ORDER-080 · Parse installation serials

`validation` · trigger `on_submit` · applies to Installation Note, Installation Note Item · confidence high

For a truthy row serial field trim the whole string, split commas and newlines and trim each initially nonempty token. Require distinct tokens and, for a nonzero quantity, exactly its absolute count. Check each key for existence. Parse the delivery detail serial list the same way without a count requirement.

**Conditions**

- For a truthy row serial field trim the whole string, split commas and newlines and trim each initially nonempty token.
- Require distinct tokens and, for a nonzero quantity, exactly its absolute count.
- Check each key for existence.
- Parse the delivery detail serial list the same way without a count requirement.

**Refused when**

- Reject a repeated serial and name it.
- Reject the wrong count and state the required count and item.
- Reject an unknown serial and name it.

**Evidence** [installation_note.py L124–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L124-L127) `InstallationNote.is_serial_no_exist`; [installation_note.py L129–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L129-L131) `InstallationNote.get_prevdoc_serial_no`; [installation_note.py L140–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L140-L150) `InstallationNote.validate_serial_no`; [utils.py L624–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L624-L641) `get_valid_serial_nos`

---

<a id="e-sell-order-081"></a>

### E-SELL-ORDER-081 · Serial membership

`validation` · trigger `on_submit` · applies to Installation Note, Installation Note Item · confidence high

Only if the delivery detail has parsed serials, require membership of each current serial in that list. The current list is initialized before iteration and replaced only on rows with serial text, so a blank row can reuse the prior list.

**Conditions**

- Only if the delivery detail has parsed serials, require membership of each current serial in that list.
- The current list is initialized before iteration and replaced only on rows with serial text, so a blank row can reuse the prior list.

**Refused when**

- Reject a serial outside the referenced delivery and identify both.

**Edge cases**

- The current list is initialized before iteration and replaced only on rows with serial text, so a blank row can reuse the prior list.

**Evidence** [installation_note.py L129–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L129-L131) `InstallationNote.get_prevdoc_serial_no`; [installation_note.py L133–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L133-L138) `InstallationNote.is_serial_no_match`; [installation_note.py L140–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L140-L150) `InstallationNote.validate_serial_no`

---

<a id="e-sell-order-082"></a>

### E-SELL-ORDER-082 · Installation writeback

`state` · trigger `on_submit` · applies to Installation Note, Installation Note Item · confidence high

On update store Draft. On submission check serials first. On submission and cancellation recompute each referenced delivery detail’s installed quantity as the sum of linked submitted installation quantities, forcing the current parent in on submit and out on cancel, defaulting to zero. Refresh delivery percentages and check overflow before writing Submitted or Cancelled respectively.

**Conditions**

- On update store Draft.
- On submission check serials first.
- On submission and cancellation recompute each referenced delivery detail’s installed quantity as the sum of linked submitted installation quantities, forcing the current parent in on submit and out on cancel, defaulting to zero.
- Refresh delivery percentages and check overflow before writing Submitted or Cancelled respectively.

**Edge cases**

- On submission and cancellation recompute each referenced delivery detail’s installed quantity as the sum of linked submitted installation quantities, forcing the current parent in on submit and out on cancel, defaulting to zero.
- Refresh delivery percentages and check overflow before writing Submitted or Cancelled respectively.

**Porting notes**

- Keep the dependent writes transactional because the quantity check follows them.

**Evidence** [installation_note.py L165–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L165-L166) `InstallationNote.on_update`; [installation_note.py L168–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L168-L171) `InstallationNote.on_submit`; [installation_note.py L173–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L173-L175) `InstallationNote.on_cancel`; [installation_note.py L47–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L47-L64) `InstallationNote.__init__`; [status_updater.py L211–213](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L211-L213) `StatusUpdater.update_prevdoc_status`; [status_updater.py L634–667](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L634-L667) `StatusUpdater.update_qty`; [status_updater.py L687–726](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L687-L726) `StatusUpdater._update_children`

**Tests cited** `TestInstallationNote.test_return_does_not_block_note_cancellation`

---

<a id="e-sell-order-083"></a>

### E-SELL-ORDER-083 · Delivery installation progress

`calculation` · trigger `called-by:update_prevdoc_status` · applies to Installation Note, Installation Note Item · confidence high

For each distinct nonempty delivery reference fetch all its delivery rows. Cap absolute installed quantity at absolute delivered quantity per row. Use zero if the denominator vanishes, otherwise round percentage to six decimals with ties to even. Snap at or above 99.999999 to 100. Below 0.001 label Not Installed, at completion Fully Installed, otherwise Partly Installed. Recompute parent status and persist with notification.

**Conditions**

- For each distinct nonempty delivery reference fetch all its delivery rows.
- Use zero if the denominator vanishes, otherwise round percentage to six decimals with ties to even.
- Below 0.001 label Not Installed, at completion Fully Installed, otherwise Partly Installed.
- Recompute parent status and persist with notification.

**Edge cases**

- Use zero if the denominator vanishes, otherwise round percentage to six decimals with ties to even.
- Below 0.001 label Not Installed, at completion Fully Installed, otherwise Partly Installed.

**Formula**

`per_installed` = 100 × sum of min(abs(`installed_qty`), abs(`qty`)) / sum of abs(`qty`).

**Evidence** [installation_note.py L47–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L47-L64) `InstallationNote.__init__`; [installation_note.py L168–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L168-L171) `InstallationNote.on_submit`; [installation_note.py L173–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L173-L175) `InstallationNote.on_cancel`; [status_updater.py L729–767](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L729-L767) `StatusUpdater._calculate_target_parent_percentage`; [status_updater.py L769–830](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L769-L830) `StatusUpdater._update_percent_field_in_targets`; [status_updater.py L12–12](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L12-L12) `<module>`

**Tests cited** `TestInstallationNote.test_return_does_not_block_note_cancellation`

---

<a id="e-sell-order-084"></a>

### E-SELL-ORDER-084 · Installation ceiling

`validation` · trigger `on_submit` · applies to Installation Note, Installation Note Item · confidence high

Skip on cancellation. Check referenced submitted delivery details including bundles and nonstock items only when installed exceeds delivered less returned stock divided by the conversion factor. For a nonzero ceiling use item allowance or, when false, the global quantity allowance. Installation receives no delivery bypass role.

**Conditions**

- Skip on cancellation.
- Check referenced submitted delivery details including bundles and nonstock items only when installed exceeds delivered less returned stock divided by the conversion factor.
- For a nonzero ceiling use item allowance or, when false, the global quantity allowance.

**Settings**

- Item then Stock Settings `over_delivery_receipt_allowance` sets tolerance.

**Refused when**

- Reject positive installations against zero remaining capacity and require reduction.
- Reject excess percentage more than 0.01 above allowance and give the reduction to the allowed maximum.

**Formula**

Ceiling = `qty` − `returned_qty` / `conversion_factor`. Excess percentage = 100 × (`installed_qty` − ceiling) / ceiling. Maximum = ceiling × (100 + allowance) / 100.

**Evidence** [installation_note.py L47–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L47-L64) `InstallationNote.__init__`; [installation_note.py L168–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L168-L171) `InstallationNote.on_submit`; [installation_note.py L173–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/installation_note/installation_note.py#L173-L175) `InstallationNote.on_cancel`; [status_updater.py L346–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L346-L349) `StatusUpdater.validate_qty`; [status_updater.py L363–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L363-L364) `StatusUpdater.validate_qty`; [status_updater.py L416–460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L416-L460) `StatusUpdater.validate_qty`; [status_updater.py L476–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L476-L520) `StatusUpdater.check_overflow_with_allowance`; [status_updater.py L901–952](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/status_updater.py#L901-L952) `get_allowance_for`

**Tests cited** `TestInstallationNote.test_returned_qty_is_not_installable`, `TestInstallationNote.test_full_return_blocks_installation`, `TestInstallationNote.test_return_does_not_block_note_cancellation`, `TestInstallationNote.test_over_installation_blocked_for_non_stock_item`

---

<a id="e-sell-order-085"></a>

### E-SELL-ORDER-085 · Bundle identity

`naming` · trigger `autoname` · applies to Product Bundle, Product Bundle Item · confidence high

Use the parent item code as bundle key. Validation checks parent eligibility, components, reverse nesting, conversion, positivity and whole units in that order.

**Evidence** [product_bundle.py L29–30](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.py#L29-L30) `ProductBundle.autoname`; [product_bundle.py L32–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.py#L32-L40) `ProductBundle.validate`

---

<a id="e-sell-order-086"></a>

### E-SELL-ORDER-086 · Eligible parent

`validation` · trigger `validate` · applies to Product Bundle, Product Bundle Item · confidence high

Read the parent item’s stock flag first and fixed asset flag second. Both must be false.

**Conditions**

- Both must be false.

**Refused when**

- Reject a stock parent and identify it.
- Reject a fixed asset parent and identify it.

**Evidence** [product_bundle.py L78–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.py#L78-L83) `ProductBundle.validate_main_item`

---

<a id="e-sell-order-087"></a>

### E-SELL-ORDER-087 · Child bundle prohibition

`validation` · trigger `validate` · applies to Product Bundle, Product Bundle Item · confidence high

For each component compare its key to the parent, then search enabled bundles by component name. Disabled child bundles alone do not prevent use.

**Conditions**

- For each component compare its key to the parent, then search enabled bundles by component name.

**Refused when**

- Reject self-reference by row.
- Reject an enabled bundle component and ask for its removal.

**Evidence** [product_bundle.py L85–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.py#L85-L98) `ProductBundle.validate_child_items`

**Tests cited** `TestProductBundle.test_child_cannot_be_active_bundle`, `TestProductBundle.test_bundle_cannot_reference_itself`

---

<a id="e-sell-order-088"></a>

### E-SELL-ORDER-088 · Reverse nesting

`validation` · trigger `validate` · applies to Product Bundle, Product Bundle Item · confidence high

Join components to enabled bundles other than the current bundle and take one unordered match using this parent code as component. Even a disabled current bundle runs this check.

**Refused when**

- Reject a match and identify the containing bundle.

**Evidence** [product_bundle.py L100–119](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.py#L100-L119) `ProductBundle.validate_not_nested`

**Tests cited** `TestProductBundle.test_parent_used_as_component_cannot_become_a_bundle`

---

<a id="e-sell-order-089"></a>

### E-SELL-ORDER-089 · Convertible component

`validation` · trigger `validate` · applies to Product Bundle, Product Bundle Item · confidence high

Skip absent units, unresolved items and stock units. Accept an existing conversion detail under the item or its variant template regardless of value, or a truthy global conversion from the supplied unit to stock unit.

**Conditions**

- Skip absent units, unresolved items and stock units.

**Refused when**

- Otherwise refuse the row and require a configured conversion or stock unit.

**Edge cases**

- Skip absent units, unresolved items and stock units.

**Evidence** [product_bundle.py L121–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.py#L121-L142) `ProductBundle.validate_child_items_uom`

**Tests cited** `TestProductBundle.test_component_uom_must_be_convertible`, `TestProductBundle.test_component_uom_resolved_by_global_conversion_is_allowed`

---

<a id="e-sell-order-090"></a>

### E-SELL-ORDER-090 · Global conversion search

`calculation` · trigger `called-by:validate_child_items_uom` · applies to Product Bundle, Product Bundle Item · confidence high

Use unity for identical units, then a positive direct factor, then reciprocal of a positive inverse factor. Otherwise try positive same-category pairs with common source then common destination, taking the first ordered by both record names. Round reciprocal and pair results to conversion value precision per [E-SELL-ORDER-001](/kb/rules/e-sell-order-1/#e-sell-order-001). No route yields no factor.

**Conditions**

- Use unity for identical units, then a positive direct factor, then reciprocal of a positive inverse factor.
- Otherwise try positive same-category pairs with common source then common destination, taking the first ordered by both record names.

**Edge cases**

- Otherwise try positive same-category pairs with common source then common destination, taking the first ordered by both record names.

**Formula**

Common source ratio = factor to stock / factor to submitted unit. Common destination ratio = factor from submitted unit / factor from stock.

**Evidence** [product_bundle.py L136–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.py#L136-L137) `ProductBundle.validate_child_items_uom`; [item.py L1772–1839](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/item/item.py#L1772-L1839) `get_uom_conv_factor`

**Tests cited** `TestProductBundle.test_component_uom_resolved_by_global_conversion_is_allowed`

---

<a id="e-sell-order-091"></a>

### E-SELL-ORDER-091 · Positive component

`validation` · trigger `validate` · applies to Product Bundle, Product Bundle Item · confidence high

Require every bundle line to have quantity strictly greater than zero before unit checks.

**Conditions**

- Require every bundle line to have quantity strictly greater than zero before unit checks.

**Refused when**

- Reject zero or negative quantity and request an increase or removal.

**Edge cases**

- Require every bundle line to have quantity strictly greater than zero before unit checks.

**Evidence** [product_bundle.py L144–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.py#L144-L151) `ProductBundle.validate_child_items_qty_non_zero`

---

<a id="e-sell-order-092"></a>

### E-SELL-ORDER-092 · Whole components

`validation` · trigger `validate` · applies to Product Bundle, Product Bundle Item · confidence high

Check unit enablement and cache the subset of distinct nonblank units requiring whole numbers. For each such component round nonzero quantity to its field precision per [E-SELL-ORDER-001](/kb/rules/e-sell-order-1/#e-sell-order-001) and compare it with integer truncation. Other units bypass the integer test.

**Conditions**

- For each such component round nonzero quantity to its field precision per [E-SELL-ORDER-001](/kb/rules/e-sell-order-1/#e-sell-order-001) and compare it with integer truncation.

**Settings**

- UOM `must_be_whole_number` activates integer checking.

**Refused when**

- Reject fractional quantities after rounding and identify row and unit.

**Evidence** [product_bundle.py L37–40](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.py#L37-L40) `ProductBundle.validate`; [transaction_base.py L770–795](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L770-L795) `get_whole_number_uoms`; [transaction_base.py L825–841](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/utilities/transaction_base.py#L825-L841) `validate_qty_is_integer`

---

<a id="e-sell-order-093"></a>

### E-SELL-ORDER-093 · Protect used bundles

`validation` · trigger `on_trash` · applies to Product Bundle, Product Bundle Item · confidence high

Search submitted item rows by parent item code across delivery notes, sales and POS invoices, purchase receipts and invoices, stock entries, stock reconciliations, sales and purchase orders and material requests. Use Detail for stock entries and Item for the rest. Collect a parent link per match without deduplication.

**Conditions**

- Use Detail for stock entries and Item for the rest.
- Collect a parent link per match without deduplication.

**Refused when**

- Block deletion if any match exists and list documents to cancel.

**Evidence** [product_bundle.py L42–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.py#L42-L76) `ProductBundle.on_trash`

---

<a id="e-sell-order-094"></a>

### E-SELL-ORDER-094 · Bundle parent search

`permission` · trigger `api:erpnext.selling.doctype.product_bundle.product_bundle.get_new_item_code` · applies to Product Bundle, Product Bundle Item · confidence high

Sanitize search arguments. List visible enabled bundle names and exclude them from visible nonstock, nonasset items. When search field is missing or name, use Item metadata search fields. Split fields on commas and append name. Match the input anywhere in any such field. Return keys and item names using supplied offset and page length with ordering suppressed.

**Conditions**

- List visible enabled bundle names and exclude them from visible nonstock, nonasset items.
- When search field is missing or name, use Item metadata search fields.
- Split fields on commas and append name.
- Return keys and item names using supplied offset and page length with ordering suppressed.

**Edge cases**

- When search field is missing or name, use Item metadata search fields.
- Return keys and item names using supplied offset and page length with ordering suppressed.

**Evidence** [product_bundle.py L154–179](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/product_bundle/product_bundle.py#L154-L179) `get_new_item_code`

---
