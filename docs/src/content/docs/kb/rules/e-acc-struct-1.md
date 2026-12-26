---
title: "E-ACC-STRUCT: rules 001 to 120"
description: "Rule catalogue for Accounts, periods, cost centres, dimensions, closing and reposting, part 1 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 4 for [Accounts, periods, cost centres, dimensions, closing and reposting](/kb/accounting/e-acc-struct/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-struct-001"></a>

### E-ACC-STRUCT-001 · Maintain nested account boundaries

`state` · trigger `on_update` · applies to Account · confidence high

The tree uses `parent_account` and indexes the pair of left and right boundaries. Updates delegate to the nested tree controller unless the request sets `ignore_update_nsm`.

**Conditions**

- Updates delegate to the nested tree controller unless the request sets `ignore_update_nsm`.

**Evidence** [account.py L90–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L90-L96) `Account.on_update`; [account.py L612–613](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L612-L613) `on_doctype_update`

---

<a id="e-acc-struct-002"></a>

### E-ACC-STRUCT-002 · Authorize changes to freezing

`permission` · trigger `onload,validate` · applies to Account · confidence high

On load the server advertises `can_freeze_account` only to holders of the nonempty company role `role_allowed_for_frozen_entries`. Saving an existing account with a changed `freeze_account` requires that same authorization unless the document sets `ignore_root_company_validation`. New records and unchanged values bypass this check.

**Conditions**

- The validation bypass in [E-ACC-STRUCT-004](/kb/rules/e-acc-struct-1/#e-acc-struct-004) applies only to the save check. Loading still tests role membership.
- On load the server advertises `can_freeze_account` only to holders of the nonempty company role `role_allowed_for_frozen_entries`.
- Saving an existing account with a changed `freeze_account` requires that same authorization unless the document sets `ignore_root_company_validation`.

**Steps**

1. On load the server advertises `can_freeze_account` only to holders of the nonempty company role `role_allowed_for_frozen_entries`.
2. Saving an existing account with a changed `freeze_account` requires that same authorization unless the document sets `ignore_root_company_validation`.
3. New records and unchanged values bypass this check.

**Settings**

- Company `role_allowed_for_frozen_entries` controls both visibility and modification.

**Refused when**

- A user lacking the configured role cannot change the frozen state and receives an authorization error.

**Evidence** [account.py L98–100](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L98-L100) `Account.onload`; [account.py L102–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L102-L106) `Account.is_allowed_to_set_frozen_value`; [account.py L374–383](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L374-L383) `Account.validate_frozen_accounts_modifier`; [account.py L113–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L113-L129) `Account.validate`

**Tests cited** `TestAccount.test_freeze_account_without_frozen_entries_role`, `TestAccount.test_freeze_parent_company_account_syncs_to_child_company`

---

<a id="e-acc-struct-003"></a>

### E-ACC-STRUCT-003 · Derive the account key

`naming` · trigger `autoname` · applies to Account · confidence high

Join the trimmed account name and company abbreviation with a space, hyphen and space. Prefix the similarly separated, stringified and trimmed `account_number` only when nonempty.

**Conditions**

- Prefix the similarly separated, stringified and trimmed `account_number` only when nonempty.

**Refused when**

- A missing company abbreviation stops naming and identifies the company as absent or missing its abbreviation.

**Evidence** [account.py L108–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L108-L111) `Account.autoname`; [utils.py L1720–1731](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1720-L1731) `get_autoname_with_number`

**Tests cited** `TestAccount.test_account_sync`

---

<a id="e-acc-struct-004"></a>

### E-ACC-STRUCT-004 · Order account checks

`validation` · trigger `validate` · applies to Account · confidence high

If `allow_unverified_charts` is set locally, skip the entire Account validation routine. Otherwise check parent, parent type, root, number, disabling and group conversion in that order. Derive classifications before checking mandatory values, freeze authorization, balance direction and currency. Synchronize across companies before the receivable or payable warning and stock type restriction.

**Conditions**

- If `allow_unverified_charts` is set locally, skip the entire Account validation routine.
- Derive classifications before checking mandatory values, freeze authorization, balance direction and currency.
- Synchronize across companies before the receivable or payable warning and stock type restriction.

**Steps**

1. If `allow_unverified_charts` is set locally, skip the entire Account validation routine.
2. Otherwise check parent, parent type, root, number, disabling and group conversion in that order.
3. Derive classifications before checking mandatory values, freeze authorization, balance direction and currency.
4. Synchronize across companies before the receivable or payable warning and stock type restriction.

**Edge cases**

- Otherwise check parent, parent type, root, number, disabling and group conversion in that order.

**Evidence** [account.py L113–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L113-L129) `Account.validate`

---

<a id="e-acc-struct-005"></a>

### E-ACC-STRUCT-005 · Prevent repeated classification

`validation` · trigger `validate` · applies to Account · confidence high

When a parent is supplied, compare its type with the child for direct or indirect income, direct or indirect expense, current asset and current liability. Other child types bypass this restriction.

**Conditions**

- The account validation bypass in [E-ACC-STRUCT-004](/kb/rules/e-acc-struct-1/#e-acc-struct-004) is inactive.
- When a parent is supplied, compare its type with the child for direct or indirect income, direct or indirect expense, current asset and current liability.
- The parent and child have the same restricted type.

**Refused when**

- An identical type in this set is refused because that classification belongs on the parent.

**Evidence** [account.py L131–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L131-L143) `Account.validate_parent_child_account_type`; [account.py L113–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L113-L129) `Account.validate`

---

<a id="e-acc-struct-006"></a>

### E-ACC-STRUCT-006 · Validate the parent link

`validation` · trigger `validate` · applies to Account · confidence high

When `parent_account` is supplied, read its cached identity, group flag and company. Check these in order before accepting the tree link. A missing link skips this lookup.

**Conditions**

- The account validation bypass in [E-ACC-STRUCT-004](/kb/rules/e-acc-struct-1/#e-acc-struct-004) is inactive.
- When `parent_account` is supplied, read its cached identity, group flag and company.
- Check these in order before accepting the tree link.
- A missing link skips this lookup.
- The parent must exist, differ from the current account, be a group and share the company.

**Steps**

1. When `parent_account` is supplied, read its cached identity, group flag and company.
2. Check these in order before accepting the tree link.
3. A missing link skips this lookup.

**Refused when**

- A nonexistent parent is identified and refused.
- An account cannot name itself as its parent.
- A ledger parent is rejected because children require a group.
- A parent belonging to another company is rejected with the expected company.

**Edge cases**

- A missing link skips this lookup.

**Evidence** [account.py L145–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L145-L168) `Account.validate_parent`; [account.py L113–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L113-L129) `Account.validate`

**Tests cited** `TestAccount.test_add_account_to_a_group`

---

<a id="e-acc-struct-007"></a>

### E-ACC-STRUCT-007 · Inherit classifications

`defaulting` · trigger `validate` · applies to Account · confidence high

For a linked parent, copy each populated `report_type` and `root_type` independently, retaining the child's value when the parent's is empty. Check the report change before the fallback. When only the root classification is present, choose Balance Sheet for Asset, Liability or Equity and Profit and Loss otherwise.

**Conditions**

- The account validation bypass in [E-ACC-STRUCT-004](/kb/rules/e-acc-struct-1/#e-acc-struct-004) is inactive.
- For a linked parent, copy each populated `report_type` and `root_type` independently, retaining the child's value when the parent's is empty.
- Check the report change before the fallback.
- When only the root classification is present, choose Balance Sheet for Asset, Liability or Equity and Profit and Loss otherwise.

**Steps**

1. For a linked parent, copy each populated `report_type` and `root_type` independently, retaining the child's value when the parent's is empty.
2. Check the report change before the fallback.
3. When only the root classification is present, choose Balance Sheet for Asset, Liability or Equity and Profit and Loss otherwise.

**Evidence** [account.py L170–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L170-L181) `Account.set_root_and_report_type`; [account.py L197–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L197-L200) `Account.set_root_and_report_type`; [account.py L113–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L113-L129) `Account.validate`

**Tests cited** `TestAccount.test_move_account_with_ledger_entries_to_another_report_type`

---

<a id="e-acc-struct-008"></a>

### E-ACC-STRUCT-008 · Propagate changed classification

`state` · trigger `validate` · applies to Account · confidence high

For a saved group with a prior snapshot, update `report_type` and `root_type` independently only if each differs from its saved value. Each database update targets all accounts strictly inside both current tree boundaries. Leaves and new groups do not cascade.

**Conditions**

- The account validation bypass in [E-ACC-STRUCT-004](/kb/rules/e-acc-struct-1/#e-acc-struct-004) is inactive.
- For a saved group with a prior snapshot, update `report_type` and `root_type` independently only if each differs from its saved value.

**Steps**

1. For a saved group with a prior snapshot, update `report_type` and `root_type` independently only if each differs from its saved value.
2. Each database update targets all accounts strictly inside both current tree boundaries.
3. Leaves and new groups do not cascade.

**Porting notes**

- Direct updates skip descendant save handlers and have no company predicate.

**Evidence** [account.py L183–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L183-L195) `Account.set_root_and_report_type`; [account.py L113–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L113-L129) `Account.validate`

**Tests cited** `TestAccount.test_move_account_with_ledger_entries_in_closed_period`

---

<a id="e-acc-struct-009"></a>

### E-ACC-STRUCT-009 · Protect closed report classifications

`validation` · trigger `validate` · applies to Account · confidence high

Only changes of `report_type` on existing accounts trigger this guard. Scan submitted company closings by ascending end date and take the first that is In Progress or Failed or has an Account Closing Balance joined to an account within the old inclusive tree bounds. A matching balance row suffices regardless of amount. Without a match the change proceeds.

**Conditions**

- The account validation bypass in [E-ACC-STRUCT-004](/kb/rules/e-acc-struct-1/#e-acc-struct-004) is inactive.
- Only changes of `report_type` on existing accounts trigger this guard.
- Without a match the change proceeds.
- The prior report type differs and a qualifying submitted closing exists.

**Steps**

1. Only changes of `report_type` on existing accounts trigger this guard.
2. Scan submitted company closings by ascending end date and take the first that is In Progress or Failed or has an Account Closing Balance joined to an account within the old inclusive tree bounds.
3. A matching balance row suffices regardless of amount.
4. Without a match the change proceeds.

**Refused when**

- An unfinished or failed close blocks the change and names the voucher and status to resolve.
- A matching closing balance blocks the change and directs cancellation from the latest closing back through the blocker.

**Edge cases**

- Without a match the change proceeds.

**Evidence** [account.py L202–232](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L202-L232) `Account.validate_report_type_change`; [account.py L13–13](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L13-L13) `<module>`; [account.py L563–574](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L563-L574) `get_blocking_period_closing_voucher`; [account.py L577–592](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L577-L592) `has_closing_balance`; [account.py L113–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L113-L129) `Account.validate`

**Tests cited** `TestAccount.test_move_account_with_ledger_entries_in_closed_period`, `TestAccount.test_move_account_with_opening_entry_dated_after_closed_period`, `TestAccount.test_move_account_with_closed_entries_that_net_to_zero`, `TestAccount.test_move_account_while_period_closing_failed`

---

<a id="e-acc-struct-010"></a>

### E-ACC-STRUCT-010 · Warn about changed party ledgers

`validation` · trigger `validate` · applies to Account · confidence high

If an existing Receivable or Payable changes to any different type and at least one uncancelled general ledger entry exists for it, display and record a comment warning that the former party report may be wrong. The warning allows the save. Otherwise no warning is recorded.

**Conditions**

- The account validation bypass in [E-ACC-STRUCT-004](/kb/rules/e-acc-struct-1/#e-acc-struct-004) is inactive.
- If an existing Receivable or Payable changes to any different type and at least one uncancelled general ledger entry exists for it, display and record a comment warning that the former party report may be wrong.

**Steps**

1. If an existing Receivable or Payable changes to any different type and at least one uncancelled general ledger entry exists for it, display and record a comment warning that the former party report may be wrong.
2. The warning allows the save.
3. Otherwise no warning is recorded.

**Edge cases**

- Otherwise no warning is recorded.

**Evidence** [account.py L234–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L234-L250) `Account.validate_receivable_payable_account_type`; [account.py L113–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L113-L129) `Account.validate`

---

<a id="e-acc-struct-011"></a>

### E-ACC-STRUCT-011 · Keep used stock accounts classified

`validation` · trigger `validate` · applies to Account · confidence high

Only a change away from Stock on an existing account requires examining the company warehouse account map. Select warehouses mapped to this account and count uncancelled stock ledger entries for those warehouses. No mapped warehouses or no such entries permits the change.

**Conditions**

- The account validation bypass in [E-ACC-STRUCT-004](/kb/rules/e-acc-struct-1/#e-acc-struct-004) is inactive.
- Only a change away from Stock on an existing account requires examining the company warehouse account map.
- The account was Stock and is changing to another type.

**Steps**

1. Only a change away from Stock on an existing account requires examining the company warehouse account map.
2. Select warehouses mapped to this account and count uncancelled stock ledger entries for those warehouses.
3. No mapped warehouses or no such entries permits the change.

**Refused when**

- An active stock movement at any mapped warehouse blocks removal of the stock type and explains why.

**Evidence** [account.py L252–265](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L252-L265) `Account.validate_stock_account_type_change`; [account.py L267–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L267-L280) `Account.stock_ledger_entry_exists`; [account.py L113–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L113-L129) `Account.validate`

**Tests cited** `TestAccount.test_stock_account_type_change_with_ledger_entries`

---

<a id="e-acc-struct-012"></a>

### E-ACC-STRUCT-012 · Protect account roots

`validation` · trigger `validate` · applies to Account · confidence high

The saved parent determines editability, even if a parent has just been assigned. Any proposed parentless account must have its group flag set.

**Conditions**

- The account validation bypass in [E-ACC-STRUCT-004](/kb/rules/e-acc-struct-1/#e-acc-struct-004) is inactive.
- The saved parent determines editability, even if a parent has just been assigned.
- Any proposed parentless account must have its group flag set.

**Refused when**

- An edit of a saved root raises `RootNotEditable` and tells the user roots are protected.
- A proposed root ledger is refused because the root must be a group.

**Evidence** [account.py L282–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L282-L289) `Account.validate_root_details`; [account.py L113–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L113-L129) `Account.validate`

---

<a id="e-acc-struct-013"></a>

### E-ACC-STRUCT-013 · Require an ancestor account

`validation` · trigger `validate` · applies to Account · confidence high

Skip company synchronization and validation when either local or document flags set `ignore_root_company_validation`. When there is an ancestor and the company does not allow independent child creation, require an account with the same `account_name` in the returned root company, regardless of number. Child companies do not enter the root propagation branch.

**Conditions**

- The account validation bypass in [E-ACC-STRUCT-004](/kb/rules/e-acc-struct-1/#e-acc-struct-004) is inactive.
- Skip company synchronization and validation when either local or document flags set `ignore_root_company_validation`.
- When there is an ancestor and the company does not allow independent child creation, require an account with the same `account_name` in the returned root company, regardless of number.

**Steps**

1. Skip company synchronization and validation when either local or document flags set `ignore_root_company_validation`.
2. When there is an ancestor and the company does not allow independent child creation, require an account with the same `account_name` in the returned root company, regardless of number.
3. Child companies do not enter the root propagation branch.

**Settings**

- Company `allow_account_creation_against_child_company` exempts the child.

**Refused when**

- If the name is missing at the root, the user must create it there first.

**Evidence** [account.py L291–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L291-L304) `Account.validate_root_company_and_sync_account_to_children`; [account.py L113–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L113-L129) `Account.validate`

---

<a id="e-acc-struct-014"></a>

### E-ACC-STRUCT-014 · Find counterpart parents

`automation` · trigger `validate` · applies to Account · confidence high

Only a company without ancestors and an account with a parent start downward synchronization, unless either `ignore_root_company_validation` flag is active. Find accounts in descendant companies matching the parent name and, if supplied, parent number. Map company to matching parent key and pass all descendants for processing only if the map is nonempty. No descendants or no matches ends the operation.

**Conditions**

- The account validation bypass in [E-ACC-STRUCT-004](/kb/rules/e-acc-struct-1/#e-acc-struct-004) is inactive.
- Only a company without ancestors and an account with a parent start downward synchronization, unless either `ignore_root_company_validation` flag is active.
- Find accounts in descendant companies matching the parent name and, if supplied, parent number.
- Map company to matching parent key and pass all descendants for processing only if the map is nonempty.

**Steps**

1. Only a company without ancestors and an account with a parent start downward synchronization, unless either `ignore_root_company_validation` flag is active.
2. Find accounts in descendant companies matching the parent name and, if supplied, parent number.
3. Map company to matching parent key and pass all descendants for processing only if the map is nonempty.
4. No descendants or no matches ends the operation.

**Evidence** [account.py L291–300](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L291-L300) `Account.validate_root_company_and_sync_account_to_children`; [account.py L305–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L305-L328) `Account.validate_root_company_and_sync_account_to_children`; [account.py L113–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L113-L129) `Account.validate`

**Tests cited** `TestAccount.test_account_sync`

---

<a id="e-acc-struct-015"></a>

### E-ACC-STRUCT-015 · Check every descendant parent

`validation` · trigger `called-by:validate_root_company_and_sync_account_to_children` · applies to Account · confidence high

For every descendant passed to synchronization require a mapped parent. When the original parent is a group, the matching parent must also be a group.

**Conditions**

- For every descendant passed to synchronization require a mapped parent.
- When the original parent is a group, the matching parent must also be a group.

**Refused when**

- A missing match stops creation and identifies the parent to create in the child chart.
- A ledger counterpart of a group stops creation and prompts conversion of the counterpart to a group.

**Evidence** [account.py L435–459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L435-L459) `Account.create_account_for_child_company`

---

<a id="e-acc-struct-016"></a>

### E-ACC-STRUCT-016 · Copy missing child accounts

`automation` · trigger `called-by:create_account_for_child_company` · applies to Account · confidence high

Find a descendant account by company and name and additionally by number when the source number is populated. If missing, copy the document, suppress recursive root validation, substitute the descendant company and mapped parent and save. Preserve explicitly supplied currency, otherwise use the descendant company currency. Announce the new account.

**Conditions**

- Find a descendant account by company and name and additionally by number when the source number is populated.
- If missing, copy the document, suppress recursive root validation, substitute the descendant company and mapped parent and save.

**Steps**

1. Find a descendant account by company and name and additionally by number when the source number is populated.
2. If missing, copy the document, suppress recursive root validation, substitute the descendant company and mapped parent and save.
3. Preserve explicitly supplied currency, otherwise use the descendant company currency.
4. Announce the new account.

**Evidence** [account.py L460–482](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L460-L482) `Account.create_account_for_child_company`

**Tests cited** `TestAccount.test_account_sync`, `TestAccount.test_account_currency_sync`

---

<a id="e-acc-struct-017"></a>

### E-ACC-STRUCT-017 · Refresh existing child accounts

`state` · trigger `called-by:create_account_for_child_company` · applies to Account · confidence high

For an existing child account, suppress recursive root validation and copy only differences in `account_type`, `freeze_account` and `balance_must_be`. Save only if at least one changed. Currency and parent are left untouched by this branch.

**Conditions**

- For an existing child account, suppress recursive root validation and copy only differences in `account_type`, `freeze_account` and `balance_must_be`.
- Save only if at least one changed.

**Steps**

1. For an existing child account, suppress recursive root validation and copy only differences in `account_type`, `freeze_account` and `balance_must_be`.
2. Save only if at least one changed.
3. Currency and parent are left untouched by this branch.

**Evidence** [account.py L483–494](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L483-L494) `Account.create_account_for_child_company`

**Tests cited** `TestAccount.test_freeze_parent_company_account_syncs_to_child_company`

---

<a id="e-acc-struct-018"></a>

### E-ACC-STRUCT-018 · Protect company defaults

`validation` · trigger `validate` · applies to Account · confidence high

Check a saved account newly marked disabled and accounts being converted to groups. Compare the account key with the company's default bank, cash, receivable, payable, expense, income, stock received but unbilled, stock adjustment, write off, payment discount, unrealized profit or loss, exchange and unrealized exchange gain or loss, rounding, deferred revenue and expense, accumulated depreciation, depreciation expense and disposal accounts. Stop at the first match. Enabling alone skips this guard.

**Conditions**

- The account validation bypass in [E-ACC-STRUCT-004](/kb/rules/e-acc-struct-1/#e-acc-struct-004) is inactive.
- Enabling alone skips this guard.
- The saved account is newly disabled or is being converted to a group and is a company default.

**Steps**

1. Check a saved account newly marked disabled and accounts being converted to groups.
2. Compare the account key with the company's default bank, cash, receivable, payable, expense, income, stock received but unbilled, stock adjustment, write off, payment discount, unrealized profit or loss, exchange and unrealized exchange gain or loss, rounding, deferred revenue and expense, accumulated depreciation, depreciation expense and disposal accounts.
3. Stop at the first match.
4. Enabling alone skips this guard.

**Refused when**

- A match identifies the company and default role preventing disabling if disabled is set, otherwise preventing group conversion.

**Evidence** [account.py L330–336](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L330-L336) `Account.validate_disabled`; [account.py L345–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L345-L345) `Account.validate_group_or_ledger`; [account.py L352–372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L352-L372) `Account.validate_default_accounts_in_company`; [account.py L836–857](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L836-L857) `get_company_default_account_fields`; [account.py L113–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L113-L129) `Account.validate`; [account.py L348–348](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L348-L348) `Account.validate_group_or_ledger`

---

<a id="e-acc-struct-019"></a>

### E-ACC-STRUCT-019 · Guard changes between groups and ledgers

`validation` · trigger `validate` · applies to Account · confidence high

Only an existing record changing its integer group flag is checked. Any general ledger row counts, including cancelled entries. Group conversion also checks company defaults and requires a blank account type unless `exclude_account_type_check` is set. Ledger conversion checks direct children with document status other than 2.

**Conditions**

- The account validation bypass in [E-ACC-STRUCT-004](/kb/rules/e-acc-struct-1/#e-acc-struct-004) is inactive.
- Only an existing record changing its integer group flag is checked.
- Group conversion also checks company defaults and requires a blank account type unless `exclude_account_type_check` is set.

**Steps**

1. Only an existing record changing its integer group flag is checked.
2. Any general ledger row counts, including cancelled entries.
3. Group conversion also checks company defaults and requires a blank account type unless `exclude_account_type_check` is set.
4. Ledger conversion checks direct children with document status other than 2.

**Refused when**

- Any transaction prevents the change, with a ledger conversion warning in either direction.
- A selected type without the bypass prevents becoming a group.
- A remaining child prevents becoming a ledger.

**Evidence** [account.py L338–350](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L338-L350) `Account.validate_group_or_ledger`; [account.py L519–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L519-L520) `Account.check_gle_exists`; [account.py L522–527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L522-L527) `Account.check_if_child_exists`; [account.py L113–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L113-L129) `Account.validate`

---

<a id="e-acc-struct-020"></a>

### E-ACC-STRUCT-020 · Enforce the requested balance side

`validation` · trigger `validate` · applies to Account · confidence high

For a nonlocal record with `balance_must_be` set, obtain the balance from `get_balance_on` for this account. Positive means debit and negative means credit. Zero permits either direction and local records skip the check.

**Conditions**

- The account validation bypass in [E-ACC-STRUCT-004](/kb/rules/e-acc-struct-1/#e-acc-struct-004) is inactive.
- Zero permits either direction and local records skip the check.
- Credit conflicts with a strictly positive balance and Debit with a strictly negative balance.

**Steps**

1. For a nonlocal record with `balance_must_be` set, obtain the balance from `get_balance_on` for this account.
2. Positive means debit and negative means credit.
3. Zero permits either direction and local records skip the check.

**Refused when**

- A positive balance blocks a Credit constraint and reports the existing debit.
- A negative balance blocks a Debit constraint and reports the existing credit.

**Edge cases**

- Zero permits either direction and local records skip the check.

**Evidence** [account.py L385–402](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L385-L402) `Account.validate_balance_must_be_debit_or_credit`; [account.py L113–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L113-L129) `Account.validate`

---

<a id="e-acc-struct-021"></a>

### E-ACC-STRUCT-021 · Choose and protect currency

`defaulting` · trigger `validate` · applies to Account · confidence high

Mark currency explicit initially. If `account_currency` is empty, use Company `default_currency` and mark it implicit. Read one uncancelled general ledger currency for the account. Only a populated, different ledger currency triggers another existence lookup without a cancellation filter.

**Conditions**

- The account validation bypass in [E-ACC-STRUCT-004](/kb/rules/e-acc-struct-1/#e-acc-struct-004) is inactive.
- If `account_currency` is empty, use Company `default_currency` and mark it implicit.
- Only a populated, different ledger currency triggers another existence lookup without a cancellation filter.
- A populated uncancelled ledger currency differs and an entry still exists.

**Steps**

1. Mark currency explicit initially.
2. If `account_currency` is empty, use Company `default_currency` and mark it implicit.
3. Read one uncancelled general ledger currency for the account.
4. Only a populated, different ledger currency triggers another existence lookup without a cancellation filter.

**Settings**

- Company `default_currency` supplies the omitted currency.

**Refused when**

- If the currencies differ and a ledger row still exists, past postings in another currency prevent the change.

**Evidence** [account.py L404–417](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L404-L417) `Account.validate_account_currency`; [account.py L113–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L113-L129) `Account.validate`

**Tests cited** `TestAccount.test_validate_account_currency`, `TestAccount.test_account_currency_sync`

---

<a id="e-acc-struct-022"></a>

### E-ACC-STRUCT-022 · Reserve a number per company

`validation` · trigger `validate,called-by:set_account_name_and_number` · applies to Account · confidence high

Use the supplied `account_number` or fall back to the document's number if falsy. For a populated value, look for the same number in this company excluding the current key. Empty values after fallback skip the search.

**Conditions**

- During ordinary validation the bypass in [E-ACC-STRUCT-004](/kb/rules/e-acc-struct-1/#e-acc-struct-004) is inactive. The direct rename path also invokes this check.
- Use the supplied `account_number` or fall back to the document's number if falsy.
- Empty values after fallback skip the search.

**Steps**

1. Use the supplied `account_number` or fall back to the document's number if falsy.
2. For a populated value, look for the same number in this company excluding the current key.
3. Empty values after fallback skip the search.

**Refused when**

- A duplicate number is rejected with the conflicting account and number.

**Evidence** [account.py L419–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L419-L433) `Account.validate_account_number`; [account.py L113–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L113-L129) `Account.validate`; [account.py L697–697](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L697-L697) `set_account_name_and_number`

**Tests cited** `TestAccount.test_update_account_number_with_spaces`

---

<a id="e-acc-struct-023"></a>

### E-ACC-STRUCT-023 · Convert a group to a ledger

`state` · trigger `api:erpnext.accounts.doctype.account.account.Account.convert_group_to_ledger` · applies to Account · confidence high

Check direct children whose document status is not 2 before looking for any general ledger row, including cancelled rows. If both lookups are empty, clear `is_group`, save and return 1.

**Conditions**

- Check direct children whose document status is not 2 before looking for any general ledger row, including cancelled rows.
- If both lookups are empty, clear `is_group`, save and return 1.

**Refused when**

- Remaining children prevent making a ledger.
- An existing transaction prevents making a ledger.

**Evidence** [account.py L496–505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L496-L505) `Account.convert_group_to_ledger`; [account.py L519–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L519-L520) `Account.check_gle_exists`; [account.py L522–527](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L522-L527) `Account.check_if_child_exists`

---

<a id="e-acc-struct-024"></a>

### E-ACC-STRUCT-024 · Convert a ledger to a group

`state` · trigger `api:erpnext.accounts.doctype.account.account.Account.convert_ledger_to_group` · applies to Account · confidence high

Check all general ledger rows for this account. When none exist and `account_type` is blank or `exclude_account_type_check` is set, set `is_group`, save and return 1.

**Conditions**

- When none exist and `account_type` is blank or `exclude_account_type_check` is set, set `is_group`, save and return 1.

**Refused when**

- Any transaction blocks group conversion.
- A selected account type prevents conversion unless the bypass is set.

**Evidence** [account.py L507–516](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L507-L516) `Account.convert_ledger_to_group`; [account.py L519–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L519-L520) `Account.check_gle_exists`

---

<a id="e-acc-struct-025"></a>

### E-ACC-STRUCT-025 · Require both classifications

`validation` · trigger `validate` · applies to Account · confidence high

After classification, the account must have a root type and report type. Test the root first.

**Conditions**

- The account validation bypass in [E-ACC-STRUCT-004](/kb/rules/e-acc-struct-1/#e-acc-struct-004) is inactive.
- After classification, the account must have a root type and report type.

**Refused when**

- An absent root type prompts the user to specify it.
- An absent report type prompts the user to specify it.

**Evidence** [account.py L529–534](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L529-L534) `Account.validate_mandatory`; [account.py L113–129](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L113-L129) `Account.validate`

---

<a id="e-acc-struct-026"></a>

### E-ACC-STRUCT-026 · Protect posted accounts

`validation` · trigger `on_trash` · applies to Account · confidence high

If no ledger entry references the account, pass the true argument to nested tree deletion. Even cancelled ledger rows count in this search.

**Conditions**

- If no ledger entry references the account, pass the true argument to nested tree deletion.

**Refused when**

- An account with transactions cannot be removed.

**Edge cases**

- If no ledger entry references the account, pass the true argument to nested tree deletion.
- Even cancelled ledger rows count in this search.

**Evidence** [account.py L536–541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L536-L541) `Account.on_trash`; [account.py L519–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L519-L520) `Account.check_gle_exists`

---

<a id="e-acc-struct-027"></a>

### E-ACC-STRUCT-027 · Search parent groups

`integration` · trigger `api:erpnext.accounts.doctype.account.account.get_parent_account` · applies to Account · confidence high

Sanitize the search inputs and list permitted group accounts in the filtered company with document status other than 2. Match the requested field using the search text surrounded by wildcards. Return names as lists ordered by name using the requested offset and page length.

**Steps**

1. Sanitize the search inputs and list permitted group accounts in the filtered company with document status other than 2.
2. Match the requested field using the search text surrounded by wildcards.
3. Return names as lists ordered by name using the requested offset and page length.

**Evidence** [account.py L544–560](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L544-L560) `get_parent_account`

---

<a id="e-acc-struct-028"></a>

### E-ACC-STRUCT-028 · Resolve cached account currency

`defaulting` · trigger `called-by:get_account_currency` · applies to Account · confidence high

Without an account key return no value. Cache results locally by account, using the cached account currency when populated and otherwise the associated company's `default_currency`.

**Conditions**

- Without an account key return no value.
- Cache results locally by account, using the cached account currency when populated and otherwise the associated company's `default_currency`.

**Settings**

- Company `default_currency` backs accounts without currency.

**Edge cases**

- Without an account key return no value.

**Evidence** [account.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L595-L609) `get_account_currency`; [account.py L600–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L600-L607) `get_account_currency.generator`

---

<a id="e-acc-struct-029"></a>

### E-ACC-STRUCT-029 · Build a replacement key

`naming` · trigger `called-by:set_account_name_and_number` · applies to Account · confidence high

Look up the company and join trimmed account name and company abbreviation with spaced hyphens. Prepend the trimmed string number with the same separator if nonempty.

**Conditions**

- Prepend the trimmed string number with the same separator if nonempty.

**Refused when**

- If company lookup fails, report a nonexistent company.

**Evidence** [account.py L616–625](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L616-L625) `get_account_autoname`

**Tests cited** `TestAccount.test_rename_account`

---

<a id="e-acc-struct-030"></a>

### E-ACC-STRUCT-030 · Coordinate a controlled rename

`naming` · trigger `api:erpnext.accounts.doctype.account.account.update_account_number` · applies to Account · confidence high

Accept POST and warn if the deprecated `from_descendant` flag is true, ignoring its value for authorization. Check system idleness, load the cached account, require write permission and check ancestor restrictions. Keep the old name and number, change the current account first and then synchronize descendants if any. Return the current account's replacement key when provided.

**Conditions**

- Accept POST and warn if the deprecated `from_descendant` flag is true, ignoring its value for authorization.
- Check system idleness, load the cached account, require write permission and check ancestor restrictions.
- Keep the old name and number, change the current account first and then synchronize descendants if any.
- Return the current account's replacement key when provided.

**Steps**

1. Accept POST and warn if the deprecated `from_descendant` flag is true, ignoring its value for authorization.
2. Check system idleness, load the cached account, require write permission and check ancestor restrictions.
3. Keep the old name and number, change the current account first and then synchronize descendants if any.
4. Return the current account's replacement key when provided.

**Refused when**

- Missing write access prevents renaming the source account.

**Evidence** [account.py L628–653](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L628-L653) `update_account_number`

**Tests cited** `TestAccount.test_account_rename_sync`, `TestAccount.test_child_company_account_rename_from_request_ignores_from_descendant`, `TestAccount.test_update_account_number_with_deprecated_from_descendant`, `TestAccount.test_parent_company_account_checks_run_before_child_company_rename`

---

<a id="e-acc-struct-031"></a>

### E-ACC-STRUCT-031 · Prevent independent renames

`permission` · trigger `called-by:update_account_number` · applies to Account · confidence high

Unless `allow_account_creation_against_child_company` is enabled, search every ancestor for the existing name and number together. No such match permits a direct rename.

**Conditions**

- Unless `allow_account_creation_against_child_company` is enabled, search every ancestor for the existing name and number together.

**Settings**

- Company `allow_account_creation_against_child_company` bypasses the ancestor check.

**Refused when**

- On a match, direct the user to rename through the ancestor or enable independent child creation.

**Evidence** [account.py L656–683](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L656-L683) `validate_rename_in_child_company`

**Tests cited** `TestAccount.test_child_company_account_rename_sync`, `TestAccount.test_child_company_account_rename_from_request_ignores_from_descendant`

---

<a id="e-acc-struct-032"></a>

### E-ACC-STRUCT-032 · Store normalized identity

`naming` · trigger `called-by:update_account_number` · applies to Account · confidence high

Convert proposed name and number to strings and trim both. Validate the number before writing both fields directly. Rebuild the key and force a rename only when different, returning that key. Otherwise return no replacement.

**Conditions**

- Validate the number before writing both fields directly.
- Rebuild the key and force a rename only when different, returning that key.

**Steps**

1. Convert proposed name and number to strings and trim both.
2. Validate the number before writing both fields directly.
3. Rebuild the key and force a rename only when different, returning that key.
4. Otherwise return no replacement.

**Refused when**

- An empty trimmed account name is refused as missing.

**Edge cases**

- Otherwise return no replacement.

**Evidence** [account.py L692–705](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L692-L705) `set_account_name_and_number`

**Tests cited** `TestAccount.test_rename_account`, `TestAccount.test_update_account_number_with_spaces`

---

<a id="e-acc-struct-033"></a>

### E-ACC-STRUCT-033 · Propagate the rename

`automation` · trigger `called-by:update_account_number` · applies to Account · confidence high

Select accounts in descendant companies with the old account name, narrowing by old number only if populated. For every match load its cached document, check write permission and apply the shared name and number change directly, without repeating the ancestor check.

**Conditions**

- Select accounts in descendant companies with the old account name, narrowing by old number only if populated.
- For every match load its cached document, check write permission and apply the shared name and number change directly, without repeating the ancestor check.

**Refused when**

- Missing write permission on a matched child prevents its rename.

**Evidence** [account.py L794–805](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L794-L805) `sync_update_account_number_in_child`; [account.py L686–689](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L686-L689) `update_child_company_account_number`

**Tests cited** `TestAccount.test_account_rename_sync`, `TestAccount.test_child_company_account_rename_sync`

---

<a id="e-acc-struct-034"></a>

### E-ACC-STRUCT-034 · Merge into the surviving account

`state` · trigger `api:erpnext.accounts.doctype.account.account.merge_account` · applies to Account · confidence high

On POST require an idle system, load both accounts, require write permission on target and source, then check compatibility and resulting balance. If the source is a group ancestor of the destination, first save the destination under the source's parent. Force a merging rename of source into target and return the target key.

**Conditions**

- On POST require an idle system, load both accounts, require write permission on target and source, then check compatibility and resulting balance.
- If the source is a group ancestor of the destination, first save the destination under the source's parent.

**Steps**

1. On POST require an idle system, load both accounts, require write permission on target and source, then check compatibility and resulting balance.
2. If the source is a group ancestor of the destination, first save the destination under the source's parent.
3. Force a merging rename of source into target and return the target key.

**Refused when**

- Lack of write access to either record prevents the merge.
- A missing destination is refused as an unknown account.

**Evidence** [account.py L708–730](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L708-L730) `merge_account`

**Tests cited** `TestAccount.test_merge_account`, `TestAccount.test_merge_group_account_into_direct_child`, `TestAccount.test_merge_group_into_its_grandchild`

---

<a id="e-acc-struct-035"></a>

### E-ACC-STRUCT-035 · Match merge properties

`validation` · trigger `called-by:merge_account` · applies to Account · confidence high

Compare integer group flags, root types, companies and string currencies. Compare string account types only for ledger accounts, using an empty type for groups.

**Conditions**

- Compare string account types only for ledger accounts, using an empty type for groups.
- Every applicable property must match.

**Refused when**

- A mismatch raises `InvalidAccountMergeError` describing the properties that must agree.

**Evidence** [account.py L733–741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L733-L741) `validate_accounts_can_be_merged`; [account.py L777–784](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L777-L784) `get_merge_properties`

**Tests cited** `TestAccount.test_merge_account`, `TestAccount.test_merge_ledgers_with_different_account_type`

---

<a id="e-acc-struct-036"></a>

### E-ACC-STRUCT-036 · Test the surviving balance

`calculation` · trigger `called-by:merge_account` · applies to Account · confidence high

Skip the calculation without a target `balance_must_be`. If either account's tree boundaries inclusively contain the other, take only the enclosing balance from `get_balance_on`, checking the source first. Otherwise sum both balances. Zero is acceptable.

**Conditions**

- Skip the calculation without a target `balance_must_be`.
- If either account's tree boundaries inclusively contain the other, take only the enclosing balance from `get_balance_on`, checking the source first.
- The surviving balance cannot have the opposite sign from the required side.

**Steps**

1. Skip the calculation without a target `balance_must_be`.
2. If either account's tree boundaries inclusively contain the other, take only the enclosing balance from `get_balance_on`, checking the source first.
3. Otherwise sum both balances.
4. Zero is acceptable.

**Refused when**

- A positive result for Credit or negative result for Debit blocks the merge and identifies actual and required sides.

**Edge cases**

- Otherwise sum both balances.
- Zero is acceptable.

**Formula**

Combined balance equals the enclosing balance for containment and the source plus destination balances for disjoint trees.

**Evidence** [account.py L744–762](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L744-L762) `validate_balance_after_merge`; [account.py L765–774](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L765-L774) `get_balance_after_merge`

**Tests cited** `TestAccount.test_merge_into_account_with_balance_must_be`

---

<a id="e-acc-struct-037"></a>

### E-ACC-STRUCT-037 · Find the root company

`integration` · trigger `api:erpnext.accounts.doctype.account.account.get_root_company` · applies to Account · confidence high

Order company ancestors by ascending left boundary. Return a list containing only the first ancestor, or an empty list if none exists.

**Conditions**

- Return a list containing only the first ancestor, or an empty list if none exists.

**Evidence** [account.py L787–791](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L787-L791) `get_root_company`

---

<a id="e-acc-struct-038"></a>

### E-ACC-STRUCT-038 · Require a quiet ledger

`validation` · trigger `called-by:update_account_number,merge_account` · applies to Account · confidence high

Skip in tests. Read a general ledger modification time with a nonwaiting update lock. Treat a query timeout as an update one second ago. A missing timestamp or one at least five minutes old passes.

**Conditions**

- Skip in tests.

**Steps**

1. Skip in tests.
2. Read a general ledger modification time with a nonwaiting update lock.
3. Treat a query timeout as an update one second ago.
4. A missing timestamp or one at least five minutes old passes.

**Refused when**

- An update strictly newer than five minutes ago prevents the operation and prompts a five minute wait.

**Edge cases**

- A missing timestamp or one at least five minutes old passes.

**Porting notes**

- The query has no explicit sort order and relies on framework ordering and lock semantics.

**Evidence** [account.py L808–833](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L808-L833) `_ensure_idle_system`

---

<a id="e-acc-struct-039"></a>

### E-ACC-STRUCT-039 · Filter and protect form fields

`defaulting` · trigger `client` · applies to Account · confidence high

Select same-company group parents and fetch their report and root types. When the root type is present, restrict categories to that type or blank, and clear any category on root change. Show the name and enable group, company and number only on new forms. Make existing roots read only. Show freezing on ledgers only with `can_freeze_account` and apply the ledger type handler to show tax rate for Tax and warehouse for Stock.

**Conditions**

- When the root type is present, restrict categories to that type or blank, and clear any category on root change.
- Show the name and enable group, company and number only on new forms.
- Make existing roots read only.
- Show freezing on ledgers only with `can_freeze_account` and apply the ledger type handler to show tax rate for Tax and warehouse for Stock.

**Steps**

1. Select same-company group parents and fetch their report and root types.
2. When the root type is present, restrict categories to that type or blank, and clear any category on root change.
3. Show the name and enable group, company and number only on new forms.
4. Make existing roots read only.
5. Show freezing on ledgers only with `can_freeze_account` and apply the ledger type handler to show tax rate for Tax and warehouse for Stock.

**Evidence** [account.js L4–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.js#L4-L83) `<module>`

---

<a id="e-acc-struct-040"></a>

### E-ACC-STRUCT-040 · Offer form actions

`permission` · trigger `client` · applies to Account · confidence high

On saved nonroots offer chart navigation and group to ledger conversion for groups. Only ledger users with GL Entry read access see the reverse conversion and General Ledger route for this account, company and today's fiscal year. Refresh after conversions. Saved forms offer merge and identity updates with write access.

**Conditions**

- Only ledger users with GL Entry read access see the reverse conversion and General Ledger route for this account, company and today's fiscal year.
- Refresh after conversions.

**Steps**

1. On saved nonroots offer chart navigation and group to ledger conversion for groups.
2. Only ledger users with GL Entry read access see the reverse conversion and General Ledger route for this account, company and today's fiscal year.
3. Refresh after conversions.
4. Saved forms offer merge and identity updates with write access.

**Evidence** [account.js L41–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.js#L41-L69) `<module>`; [account.js L85–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.js#L85-L137) `<module>`

---

<a id="e-acc-struct-041"></a>

### E-ACC-STRUCT-041 · Collect merge and rename choices

`integration` · trigger `client` · applies to Account · confidence high

Default the required merge destination to the current key and submit old and new keys. For renaming, prefill the required title and optional number and skip an unchanged pair. On success open the returned account or, for a rename with no returned key, update the local fields.

**Conditions**

- For renaming, prefill the required title and optional number and skip an unchanged pair.

**Steps**

1. Default the required merge destination to the current key and submit old and new keys.
2. For renaming, prefill the required title and optional number and skip an unchanged pair.
3. On success open the returned account or, for a rename with no returned key, update the local fields.

**Evidence** [account.js L139–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.js#L139-L224) `<module>`

---

<a id="e-acc-struct-042"></a>

### E-ACC-STRUCT-042 · Control tree additions

`permission` · trigger `client` · applies to Account · confidence high

Default the company from tree preferences and on change fetch the first root ancestor or blank and the child creation override. The primary add action requires create access and refuses a populated root ancestor. Adding a child also requires an expandable node that permits additions, but allows the child creation override when an ancestor exists.

**Conditions**

- The primary add action requires create access and refuses a populated root ancestor.
- Adding a child also requires an expandable node that permits additions, but allows the child creation override when an ancestor exists.

**Steps**

1. Default the company from tree preferences and on change fetch the first root ancestor or blank and the child creation override.
2. The primary add action requires create access and refuses a populated root ancestor.
3. Adding a child also requires an expandable node that permits additions, but allows the child creation override when an ancestor exists.

**Settings**

- Company `allow_account_creation_against_child_company` enables the child action.

**Refused when**

- Clearing the company prompts selection of one.
- Primary creation under an ancestor directs the user to the root company.

**Evidence** [account_tree.js L3–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account_tree.js#L3-L55) `<module>`; [account_tree.js L269–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account_tree.js#L269-L308) `<module>`

---

<a id="e-acc-struct-043"></a>

### E-ACC-STRUCT-043 · Display chart balances

`calculation` · trigger `client` · applies to Account · confidence high

Flag numbered, foreign currency and frozen nonroot nodes. Only GL Entry readers fetch balances, and only when `show_balance_in_coa` is enabled and there is no cached tree data. Request the company including default book balances and retain nonempty results. Where a company balance is defined, show its absolute value and prefix the absolute account amount when currencies differ. Label a positive chosen amount debit and all others credit.

**Conditions**

- Only GL Entry readers fetch balances, and only when `show_balance_in_coa` is enabled and there is no cached tree data.
- Where a company balance is defined, show its absolute value and prefix the absolute account amount when currencies differ.

**Steps**

1. Flag numbered, foreign currency and frozen nonroot nodes.
2. Only GL Entry readers fetch balances, and only when `show_balance_in_coa` is enabled and there is no cached tree data.
3. Request the company including default book balances and retain nonempty results.
4. Where a company balance is defined, show its absolute value and prefix the absolute account amount when currencies differ.
5. Label a positive chosen amount debit and all others credit.

**Settings**

- Accounts Settings `show_balance_in_coa` controls retrieval.

**Formula**

The sign basis is `balance_in_account_currency` when truthy, otherwise balance.

**Evidence** [account_tree.js L56–141](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account_tree.js#L56-L141) `<module>`

---

<a id="e-acc-struct-044"></a>

### E-ACC-STRUCT-044 · Configure chart entry and drilldowns

`defaulting` · trigger `client` · applies to Account · confidence high

Allow company creation with create rights. Require a new account name, offer number, group, metadata type and category and currency, show tax rate only for tax ledgers and root classification only for parentless groups. Clear root classification when group is unselected. Forward company to the cost tree, opening invoice tool and financial reports. Nonroot ledger navigation requires GL Entry read access and supplies current fiscal dates and the account label when a parent label exists.

**Conditions**

- Require a new account name, offer number, group, metadata type and category and currency, show tax rate only for tax ledgers and root classification only for parentless groups.
- Clear root classification when group is unselected.
- Nonroot ledger navigation requires GL Entry read access and supplies current fiscal dates and the account label when a parent label exists.

**Steps**

1. Allow company creation with create rights.
2. Require a new account name, offer number, group, metadata type and category and currency, show tax rate only for tax ledgers and root classification only for parentless groups.
3. Clear root classification when group is unselected.
4. Forward company to the cost tree, opening invoice tool and financial reports.
5. Nonroot ledger navigation requires GL Entry read access and supplies current fiscal dates and the account label when a parent label exists.

**Evidence** [account_tree.js L143–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account_tree.js#L143-L219) `<module>`; [account_tree.js L220–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account_tree.js#L220-L268) `<module>`; [account_tree.js L309–328](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account_tree.js#L309-L328) `<module>`

---

<a id="e-acc-struct-045"></a>

### E-ACC-STRUCT-045 · Update tree branches

`state` · trigger `client` · applies to Account · confidence high

Writers may rename nonroot nodes using the current name and number as defaults and requiring a name. They may convert a leaf to a group or a loaded expandable nonroot with no displayed children to a ledger. Call the document conversion method or identity API and reload the parent branch on success when present.

**Conditions**

- Call the document conversion method or identity API and reload the parent branch on success when present.

**Steps**

1. Writers may rename nonroot nodes using the current name and number as defaults and requiring a name.
2. They may convert a leaf to a group or a loaded expandable nonroot with no displayed children to a ledger.
3. Call the document conversion method or identity API and reload the parent branch on success when present.

**Evidence** [account_tree.js L329–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account_tree.js#L329-L431) `<module>`

---

<a id="e-acc-struct-046"></a>

### E-ACC-STRUCT-046 · Refresh category references

`automation` · trigger `after_rename` · applies to Account Category · confidence high

Find Financial Report Row formulas containing the old name via a wildcard search. If any exist, invoke `FormulaFieldUpdater` for `account_category` with the old to new mapping excluding like and not like operators. Report the number of changed formulas only if any were updated. The merge argument does not change this path.

**Conditions**

- If any exist, invoke `FormulaFieldUpdater` for `account_category` with the old to new mapping excluding like and not like operators.
- Report the number of changed formulas only if any were updated.

**Steps**

1. Find Financial Report Row formulas containing the old name via a wildcard search.
2. If any exist, invoke `FormulaFieldUpdater` for `account_category` with the old to new mapping excluding like and not like operators.
3. Report the number of changed formulas only if any were updated.
4. The merge argument does not change this path.

**Evidence** [account_category.py L27–56](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_category/account_category.py#L27-L56) `AccountCategory.after_rename`

---

<a id="e-acc-struct-047"></a>

### E-ACC-STRUCT-047 · Load distinct categories

`integration` · trigger `called-by:import_account_categories` · applies to Account Category · confidence high

Read `account_categories`.json under the template path if it exists. Skip empty input, missing category names and names already stored or seen in this batch. Preserve other supplied fields but set the record type to Account Category and key to `account_category_name`. Bulk insert only when new rows remain.

**Conditions**

- Read `account_categories`.json under the template path if it exists.
- Skip empty input, missing category names and names already stored or seen in this batch.
- Bulk insert only when new rows remain.

**Steps**

1. Read `account_categories`.json under the template path if it exists.
2. Skip empty input, missing category names and names already stored or seen in this batch.
3. Preserve other supplied fields but set the record type to Account Category and key to `account_category_name`.
4. Bulk insert only when new rows remain.

**Evidence** [account_category.py L59–69](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_category/account_category.py#L59-L69) `import_account_categories`; [account_category.py L72–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_category/account_category.py#L72-L96) `create_account_categories`; [account_category.py L10–10](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account_category/account_category.py#L10-L10) `<module>`

---

<a id="e-acc-struct-048"></a>

### E-ACC-STRUCT-048 · Batch chart creation

`automation` · trigger `called-by:create_charts` · applies to Account · confidence high

Use a truthy custom chart in preference to template or company lookup. If a chart exists, set `ignore_update_nsm` during recursive insertion from parentless roots, rebuild the entire Account tree once and clear the flag. An empty result does nothing.

**Conditions**

- If a chart exists, set `ignore_update_nsm` during recursive insertion from parentless roots, rebuild the entire Account tree once and clear the flag.

**Steps**

1. Use a truthy custom chart in preference to template or company lookup.
2. If a chart exists, set `ignore_update_nsm` during recursive insertion from parentless roots, rebuild the entire Account tree once and clear the flag.
3. An empty result does nothing.

**Edge cases**

- An empty result does nothing.

**Porting notes**

- No finally block restores the request flag after an exception.

**Evidence** [chart_of_accounts.py L13–18](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/chart_of_accounts.py#L13-L18) `create_charts`; [chart_of_accounts.py L69–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/chart_of_accounts.py#L69-L74) `create_charts`

---

<a id="e-acc-struct-049"></a>

### E-ACC-STRUCT-049 · Insert chart nodes

`defaulting` · trigger `called-by:create_charts` · applies to Account · confidence high

Walk nonmetadata nodes depth first in mapping order. Take `root_type` at each root and pass it down, choosing Balance Sheet for Asset, Liability and Equity and Profit and Loss otherwise. Assign company, actual inserted parent key, group classification, trimmed number, type, category and tax rate. Use the adjusted key as title except that importer nodes supply `account_name`. Only custom charts supply node currency, otherwise use company `default_currency`. Ignore insert permissions for all nodes and mandatory checks for roots or with `allow_unverified_charts`. Record the comparison key before descending.

**Conditions**

- Use the adjusted key as title except that importer nodes supply `account_name`.
- Only custom charts supply node currency, otherwise use company `default_currency`.
- Ignore insert permissions for all nodes and mandatory checks for roots or with `allow_unverified_charts`.
- Record the comparison key before descending.

**Steps**

1. Walk nonmetadata nodes depth first in mapping order.
2. Take `root_type` at each root and pass it down, choosing Balance Sheet for Asset, Liability and Equity and Profit and Loss otherwise.
3. Assign company, actual inserted parent key, group classification, trimmed number, type, category and tax rate.
4. Use the adjusted key as title except that importer nodes supply `account_name`.
5. Only custom charts supply node currency, otherwise use company `default_currency`.
6. Ignore insert permissions for all nodes and mandatory checks for roots or with `allow_unverified_charts`.
7. Record the comparison key before descending.

**Settings**

- Company `default_currency` applies to template creation.

**Evidence** [chart_of_accounts.py L20–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/chart_of_accounts.py#L20-L67) `create_charts._import_accounts`

---

<a id="e-acc-struct-050"></a>

### E-ACC-STRUCT-050 · Disambiguate repeated titles

`naming` · trigger `called-by:create_charts` · applies to Account · confidence high

Trim and lowercase the title and optionally prefix the number with a spaced hyphen. Transliterate the result to ASCII to form a comparison key. If already present, append a space and the prior occurrence count to the original title. Return the title and unchanged comparison key.

**Conditions**

- If already present, append a space and the prior occurrence count to the original title.

**Steps**

1. Trim and lowercase the title and optionally prefix the number with a spaced hyphen.
2. Transliterate the result to ASCII to form a comparison key.
3. If already present, append a space and the prior occurrence count to the original title.
4. Return the title and unchanged comparison key.

**Evidence** [chart_of_accounts.py L77–87](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/chart_of_accounts.py#L77-L87) `add_suffix_if_duplicate`

---

<a id="e-acc-struct-051"></a>

### E-ACC-STRUCT-051 · Infer group status

`calculation` · trigger `called-by:identify_is_group` · applies to Account · confidence high

Honor a truthy `is_group` value. Otherwise any key outside `account_name`, `account_number`, `account_type`, `account_category`, `root_type`, `is_group`, `tax_rate` and `account_currency` makes a group. An explicit false does not override children.

**Steps**

1. Honor a truthy `is_group` value.
2. Otherwise any key outside `account_name`, `account_number`, `account_type`, `account_category`, `root_type`, `is_group`, `tax_rate` and `account_currency` makes a group.
3. An explicit false does not override children.

**Edge cases**

- Otherwise any key outside `account_name`, `account_number`, `account_type`, `account_category`, `root_type`, `is_group`, `tax_rate` and `account_currency` makes a group.

**Formula**

In the absence of a truthy flag, group equals 1 for any nonmetadata key and 0 otherwise.

**Evidence** [chart_of_accounts.py L90–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/chart_of_accounts.py#L90-L98) `identify_is_group`; [chart_of_accounts.py L285–295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/chart_of_accounts.py#L285-L295) `get_chart_metadata_fields`

---

<a id="e-acc-struct-052"></a>

### E-ACC-STRUCT-052 · Resolve chart source

`integration` · trigger `api:erpnext.accounts.doctype.account.chart_of_accounts.chart_of_accounts.get_chart` · applies to Account · confidence high

An existing company takes precedence and requires company permission before copying its account tree. Otherwise Standard and Standard with Numbers select built-in charts. For any other name scan JSON files in directory order, verified first and unverified only with `allow_unverified_charts`. Return the first matching tree without checking disabled status, or no value if absent.

**Conditions**

- An existing company takes precedence and requires company permission before copying its account tree.
- For any other name scan JSON files in directory order, verified first and unverified only with `allow_unverified_charts`.
- Return the first matching tree without checking disabled status, or no value if absent.

**Steps**

1. An existing company takes precedence and requires company permission before copying its account tree.
2. Otherwise Standard and Standard with Numbers select built-in charts.
3. For any other name scan JSON files in directory order, verified first and unverified only with `allow_unverified_charts`.
4. Return the first matching tree without checking disabled status, or no value if absent.

**Refused when**

- Insufficient permission on the source company blocks copying.

**Edge cases**

- Otherwise Standard and Standard with Numbers select built-in charts.

**Evidence** [chart_of_accounts.py L101–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/chart_of_accounts.py#L101-L134) `get_chart`

---

<a id="e-acc-struct-053"></a>

### E-ACC-STRUCT-053 · List country templates

`integration` · trigger `api:erpnext.accounts.doctype.account.chart_of_accounts.chart_of_accounts.get_charts_for_country` · applies to Account · confidence high

When a country code exists, scan existing verified folders and, with `allow_unverified_charts`, unverified folders for JSON filenames starting with the code or country name. For nonempty files append names whose disabled value defaults to or equals No, or include disabled entries too under that flag. Append Standard and Standard with Numbers unless exactly one chart was found and `with_standard` is false.

**Conditions**

- When a country code exists, scan existing verified folders and, with `allow_unverified_charts`, unverified folders for JSON filenames starting with the code or country name.
- Append Standard and Standard with Numbers unless exactly one chart was found and `with_standard` is false.

**Steps**

1. When a country code exists, scan existing verified folders and, with `allow_unverified_charts`, unverified folders for JSON filenames starting with the code or country name.
2. For nonempty files append names whose disabled value defaults to or equals No, or include disabled entries too under that flag.
3. Append Standard and Standard with Numbers unless exactly one chart was found and `with_standard` is false.

**Evidence** [chart_of_accounts.py L137–140](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/chart_of_accounts.py#L137-L140) `get_charts_for_country`; [chart_of_accounts.py L141–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/chart_of_accounts.py#L141-L147) `get_charts_for_country._get_chart_name`; [chart_of_accounts.py L149–171](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/chart_of_accounts.py#L149-L171) `get_charts_for_country`

---

<a id="e-acc-struct-054"></a>

### E-ACC-STRUCT-054 · Export a company hierarchy

`integration` · trigger `called-by:get_chart` · applies to Account · confidence high

Read all company accounts ordered by left then right boundary. Starting at blank parent, recurse by parent key and index siblings by account title. Include populated number, type, tax rate and currency, with root type only at the top. Mark empty groups explicitly and carry their number even when absent. An empty company gives an empty mapping.

**Conditions**

- Include populated number, type, tax rate and currency, with root type only at the top.
- Mark empty groups explicitly and carry their number even when absent.

**Steps**

1. Read all company accounts ordered by left then right boundary.
2. Starting at blank parent, recurse by parent key and index siblings by account title.
3. Include populated number, type, tax rate and currency, with root type only at the top.
4. Mark empty groups explicitly and carry their number even when absent.
5. An empty company gives an empty mapping.

**Edge cases**

- An empty company gives an empty mapping.

**Porting notes**

- A repeated sibling title overwrites the previous subtree. The recursive filter rescans the full list.

**Evidence** [chart_of_accounts.py L174–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/chart_of_accounts.py#L174-L197) `get_account_tree_from_existing_company`; [chart_of_accounts.py L200–228](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/chart_of_accounts.py#L200-L228) `build_account_tree`

---

<a id="e-acc-struct-055"></a>

### E-ACC-STRUCT-055 · Look up a bank title

`validation` · trigger `api:erpnext.accounts.doctype.account.chart_of_accounts.chart_of_accounts.validate_bank_account` · applies to Account · confidence high

Recursively collect every nonmetadata chart key without restricting account type or group status. Return whether the requested bank title matches one of them exactly. A missing chart returns false.

**Conditions**

- Recursively collect every nonmetadata chart key without restricting account type or group status.

**Steps**

1. Recursively collect every nonmetadata chart key without restricting account type or group status.
2. Return whether the requested bank title matches one of them exactly.
3. A missing chart returns false.

**Edge cases**

- A missing chart returns false.

**Evidence** [chart_of_accounts.py L231–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/chart_of_accounts.py#L231-L237) `validate_bank_account`; [chart_of_accounts.py L238–243](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/chart_of_accounts.py#L238-L243) `validate_bank_account._get_account_names`; [chart_of_accounts.py L245–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/chart_of_accounts.py#L245-L247) `validate_bank_account`

---

<a id="e-acc-struct-056"></a>

### E-ACC-STRUCT-056 · Flatten a chart for the tree

`integration` · trigger `api:erpnext.accounts.doctype.account.chart_of_accounts.chart_of_accounts.build_tree_from_json` · applies to Account · confidence high

Use supplied chart data when truthy, otherwise resolve the template. Return nothing for an empty result. Visit nonmetadata nodes parent first, using `account_name` in importer mode or the mapping key otherwise. Prefix a truthy number after trimming it with a spaced hyphen separator. Return the display value, parent display value or null and expandability from group detection for each node.

**Conditions**

- Use supplied chart data when truthy, otherwise resolve the template.
- Prefix a truthy number after trimming it with a spaced hyphen separator.

**Steps**

1. Use supplied chart data when truthy, otherwise resolve the template.
2. Return nothing for an empty result.
3. Visit nonmetadata nodes parent first, using `account_name` in importer mode or the mapping key otherwise.
4. Prefix a truthy number after trimming it with a spaced hyphen separator.
5. Return the display value, parent display value or null and expandability from group detection for each node.

**Evidence** [chart_of_accounts.py L250–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/chart_of_accounts.py#L250-L260) `build_tree_from_json`; [chart_of_accounts.py L261–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/chart_of_accounts.py#L261-L279) `build_tree_from_json._import_accounts`; [chart_of_accounts.py L281–282](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/chart_of_accounts.py#L281-L282) `build_tree_from_json`

---

<a id="e-acc-struct-057"></a>

### E-ACC-STRUCT-057 · Expand regional chart files

`automation` · trigger `module-load` · applies to Account · confidence high

For each sibling JSON file whose name starts with syscohada, produce a country copy for each of bj, bf, cm, cf, ci, cg, km, ga, gn, gw, gq, ml, ne, cd, sn, td and tg. Replace `country_code` and substitute the code for syscohada in the output filename. Write indented JSON, overwriting existing copies.

**Conditions**

- Only JSON filenames beginning with syscohada qualify.

**Steps**

1. For each sibling JSON file whose name starts with syscohada, produce a country copy for each of bj, bf, cm, cf, ci, cg, km, ga, gn, gw, gq, ml, ne, cd, sn, td and tg.
2. Replace `country_code` and substitute the code for syscohada in the output filename.
3. Write indented JSON, overwriting existing copies.

**Porting notes**

- This is top-level file generation.

**Evidence** [syscohada_chart_of_accounts.py L4–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/verified/syscohada_chart_of_accounts.py#L4-L36) `<module>`

---

<a id="e-acc-struct-058"></a>

### E-ACC-STRUCT-058 · Standard · Asset

`defaulting` · trigger `called-by:get_chart` · applies to Account · confidence high

The Standard template supplies the following translated account hierarchy for the Asset root. Brackets enclose children in creation order and bullets separate siblings. Application of Funds (Assets) contains [Current Assets contains [Accounts Receivable contains [Debtors (type Receivable, category Trade Receivables)] • Bank Accounts (type Bank, category Cash and Cash Equivalents, explicit group) • Cash In Hand (type Cash, category Cash and Cash Equivalents) contains [Cash (type Cash, category Cash and Cash Equivalents)] • Loans and Advances (Assets) contains [Employee Advances (type Payable, category Other Receivables)] • Securities and Deposits contains [Earnest Money (category Other Current Assets)] • Prepaid Expenses (category Other Current Assets) • Short-term Investments (category Short-term Investments) • Stock Assets (type Stock, category Stock Assets) contains [Stock In Hand (type Stock, category Stock Assets)] • Tax Assets (category Other Current Assets, explicit group)] • Fixed Assets contains [Capital Equipment (type Fixed Asset, category Tangible Assets) • Electronic Equipment (type Fixed Asset, category Tangible Assets) • Furniture and Fixtures (type Fixed Asset, category Tangible Assets) • Office Equipment (type Fixed Asset, category Tangible Assets) • Plants and Machineries (type Fixed Asset, category Tangible Assets) • Buildings (type Fixed Asset, category Tangible Assets) • Software (type Fixed Asset, category Intangible Assets) • Accumulated Depreciation (type Accumulated Depreciation, category Tangible Assets) • CWIP Account (type Capital Work in Progress, category Tangible Assets)] • Investments (category Long-term Investments, explicit group) • Temporary Accounts contains [Temporary Opening (type Temporary, category Other Non-current Assets)]].

**Steps**

1. The Standard template supplies the following translated account hierarchy for the Asset root.
2. Brackets enclose children in creation order and bullets separate siblings.
3. Application of Funds (Assets) contains [Current Assets contains [Accounts Receivable contains [Debtors (type Receivable, category Trade Receivables)] • Bank Accounts (type Bank, category Cash and Cash Equivalents, explicit group) • Cash In Hand (type Cash, category Cash and Cash Equivalents) contains [Cash (type Cash, category Cash and Cash Equivalents)] • Loans and Advances (Assets) contains [Employee Advances (type Payable, category Other Receivables)] • Securities and Deposits contains [Earnest Money (category Other Current Assets)] • Prepaid Expenses (category Other Current Assets) • Short-term Investments (category Short-term Investments) • Stock Assets (type Stock, category Stock Assets) contains [Stock In Hand (type Stock, category Stock Assets)] • Tax Assets (category Other Current Assets, explicit group)] • Fixed Assets contains [Capital Equipment (type Fixed Asset, category Tangible Assets) • Electronic Equipment (type Fixed Asset, category Tangible Assets) • Furniture and Fixtures (type Fixed Asset, category Tangible Assets) • Office Equipment (type Fixed Asset, category Tangible Assets) • Plants and Machineries (type Fixed Asset, category Tangible Assets) • Buildings (type Fixed Asset, category Tangible Assets) • Software (type Fixed Asset, category Intangible Assets) • Accumulated Depreciation (type Accumulated Depreciation, category Tangible Assets) • CWIP Account (type Capital Work in Progress, category Tangible Assets)] • Investments (category Long-term Investments, explicit group) • Temporary Accounts contains [Temporary Opening (type Temporary, category Other Non-current Assets)]].

**Evidence** [standard_chart_of_accounts.py L8–80](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/verified/standard_chart_of_accounts.py#L8-L80) `get`

---

<a id="e-acc-struct-059"></a>

### E-ACC-STRUCT-059 · Standard · Expense

`defaulting` · trigger `called-by:get_chart` · applies to Account · confidence high

The Standard template supplies the following translated account hierarchy for the Expense root. Brackets enclose children in creation order and bullets separate siblings. Expenses contains [Direct Expenses contains [Stock Expenses contains [Cost of Goods Sold (type Cost of Goods Sold, category Cost of Goods Sold) • Expenses Included In Asset Valuation (type Expenses Included In Asset Valuation, category Other Direct Costs) • Expenses Included In Valuation (type Expenses Included In Valuation, category Other Direct Costs) • Stock Adjustment (type Stock Adjustment, category Other Direct Costs)]] • Indirect Expenses contains [Administrative Expenses (category Operating Expenses) • Commission on Sales (category Operating Expenses) • Depreciation (type Depreciation, category Operating Expenses) • Entertainment Expenses (category Operating Expenses) • Freight and Forwarding Charges (type Chargeable, category Operating Expenses) • Legal Expenses (category Operating Expenses) • Marketing Expenses (type Chargeable, category Operating Expenses) • Miscellaneous Expenses (type Chargeable, category Operating Expenses) • Office Maintenance Expenses (category Operating Expenses) • Office Rent (category Operating Expenses) • Postal Expenses (category Operating Expenses) • Print and Stationery (category Operating Expenses) • Round Off (type Round Off, category Operating Expenses) • Salary (category Operating Expenses) • Sales Expenses (category Operating Expenses) • Telephone Expenses (category Operating Expenses) • Travel Expenses (category Operating Expenses) • Utility Expenses (category Operating Expenses) • Write Off (category Operating Expenses) • Exchange Gain/Loss (category Operating Expenses) • Interest Expense (category Finance Costs) • Bank Charges (category Finance Costs) • Gain/Loss on Asset Disposal (category Other Operating Income) • Impairment (category Operating Expenses) • Tax Expense (category Tax Expense)]].

**Steps**

1. The Standard template supplies the following translated account hierarchy for the Expense root.
2. Brackets enclose children in creation order and bullets separate siblings.
3. Expenses contains [Direct Expenses contains [Stock Expenses contains [Cost of Goods Sold (type Cost of Goods Sold, category Cost of Goods Sold) • Expenses Included In Asset Valuation (type Expenses Included In Asset Valuation, category Other Direct Costs) • Expenses Included In Valuation (type Expenses Included In Valuation, category Other Direct Costs) • Stock Adjustment (type Stock Adjustment, category Other Direct Costs)]] • Indirect Expenses contains [Administrative Expenses (category Operating Expenses) • Commission on Sales (category Operating Expenses) • Depreciation (type Depreciation, category Operating Expenses) • Entertainment Expenses (category Operating Expenses) • Freight and Forwarding Charges (type Chargeable, category Operating Expenses) • Legal Expenses (category Operating Expenses) • Marketing Expenses (type Chargeable, category Operating Expenses) • Miscellaneous Expenses (type Chargeable, category Operating Expenses) • Office Maintenance Expenses (category Operating Expenses) • Office Rent (category Operating Expenses) • Postal Expenses (category Operating Expenses) • Print and Stationery (category Operating Expenses) • Round Off (type Round Off, category Operating Expenses) • Salary (category Operating Expenses) • Sales Expenses (category Operating Expenses) • Telephone Expenses (category Operating Expenses) • Travel Expenses (category Operating Expenses) • Utility Expenses (category Operating Expenses) • Write Off (category Operating Expenses) • Exchange Gain/Loss (category Operating Expenses) • Interest Expense (category Finance Costs) • Bank Charges (category Finance Costs) • Gain/Loss on Asset Disposal (category Other Operating Income) • Impairment (category Operating Expenses) • Tax Expense (category Tax Expense)]].

**Evidence** [standard_chart_of_accounts.py L81–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/verified/standard_chart_of_accounts.py#L81-L139) `get`

---

<a id="e-acc-struct-060"></a>

### E-ACC-STRUCT-060 · Standard · Income

`defaulting` · trigger `called-by:get_chart` · applies to Account · confidence high

The Standard template supplies the following translated account hierarchy for the Income root. Brackets enclose children in creation order and bullets separate siblings. Income contains [Direct Income contains [Sales (category Revenue from Operations) • Service (category Revenue from Operations)] • Indirect Income (explicit group) contains [Interest Income (category Investment Income) • Interest on Fixed Deposits (category Investment Income)]].

**Steps**

1. The Standard template supplies the following translated account hierarchy for the Income root.
2. Brackets enclose children in creation order and bullets separate siblings.
3. Income contains [Direct Income contains [Sales (category Revenue from Operations) • Service (category Revenue from Operations)] • Indirect Income (explicit group) contains [Interest Income (category Investment Income) • Interest on Fixed Deposits (category Investment Income)]].

**Evidence** [standard_chart_of_accounts.py L140–151](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/verified/standard_chart_of_accounts.py#L140-L151) `get`

---

<a id="e-acc-struct-061"></a>

### E-ACC-STRUCT-061 · Standard · Liability

`defaulting` · trigger `called-by:get_chart` · applies to Account · confidence high

The Standard template supplies the following translated account hierarchy for the Liability root. Brackets enclose children in creation order and bullets separate siblings. Source of Funds (Liabilities) contains [Current Liabilities contains [Accounts Payable contains [Creditors (type Payable, category Trade Payables) • Payroll Payable (category Other Payables)] • Accrued Expenses (category Other Current Liabilities) • Customer Advances (category Other Current Liabilities) • Stock Liabilities contains [Stock Received But Not Billed (type Stock Received But Not Billed, category Trade Payables) • Asset Received But Not Billed (type Asset Received But Not Billed, category Trade Payables)] • Duties and Taxes (type Tax, category Current Tax Liabilities, explicit group) • Short-term Provisions (category Short-term Provisions) • Loans (Liabilities) contains [Secured Loans (category Long-term Borrowings) • Unsecured Loans (category Long-term Borrowings) • Bank Overdraft Account (category Short-term Borrowings)]] • Non-Current Liabilities (explicit group) contains [Long-term Provisions (category Long-term Provisions) • Employee Benefits Obligation (category Other Non-current Liabilities)]].

**Steps**

1. The Standard template supplies the following translated account hierarchy for the Liability root.
2. Brackets enclose children in creation order and bullets separate siblings.
3. Source of Funds (Liabilities) contains [Current Liabilities contains [Accounts Payable contains [Creditors (type Payable, category Trade Payables) • Payroll Payable (category Other Payables)] • Accrued Expenses (category Other Current Liabilities) • Customer Advances (category Other Current Liabilities) • Stock Liabilities contains [Stock Received But Not Billed (type Stock Received But Not Billed, category Trade Payables) • Asset Received But Not Billed (type Asset Received But Not Billed, category Trade Payables)] • Duties and Taxes (type Tax, category Current Tax Liabilities, explicit group) • Short-term Provisions (category Short-term Provisions) • Loans (Liabilities) contains [Secured Loans (category Long-term Borrowings) • Unsecured Loans (category Long-term Borrowings) • Bank Overdraft Account (category Short-term Borrowings)]] • Non-Current Liabilities (explicit group) contains [Long-term Provisions (category Long-term Provisions) • Employee Benefits Obligation (category Other Non-current Liabilities)]].

**Evidence** [standard_chart_of_accounts.py L152–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/verified/standard_chart_of_accounts.py#L152-L188) `get`

---

<a id="e-acc-struct-062"></a>

### E-ACC-STRUCT-062 · Standard · Equity

`defaulting` · trigger `called-by:get_chart` · applies to Account · confidence high

The Standard template supplies the following translated account hierarchy for the Equity root. Brackets enclose children in creation order and bullets separate siblings. Equity contains [Capital Stock (type Equity, category Share Capital) • Dividends Paid (type Equity, category Reserves and Surplus) • Opening Balance Equity (type Equity, category Reserves and Surplus) • Retained Earnings (type Equity, category Reserves and Surplus) • Revaluation Surplus (type Equity, category Reserves and Surplus)].

**Steps**

1. The Standard template supplies the following translated account hierarchy for the Equity root.
2. Brackets enclose children in creation order and bullets separate siblings.
3. Equity contains [Capital Stock (type Equity, category Share Capital) • Dividends Paid (type Equity, category Reserves and Surplus) • Opening Balance Equity (type Equity, category Reserves and Surplus) • Retained Earnings (type Equity, category Reserves and Surplus) • Revaluation Surplus (type Equity, category Reserves and Surplus)].

**Evidence** [standard_chart_of_accounts.py L189–200](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/verified/standard_chart_of_accounts.py#L189-L200) `get`

---

<a id="e-acc-struct-063"></a>

### E-ACC-STRUCT-063 · Standard with Numbers · Asset

`defaulting` · trigger `called-by:get_chart` · applies to Account · confidence high

The Standard with Numbers template supplies the following translated account hierarchy for the Asset root. Brackets enclose children in creation order and bullets separate siblings. Application of Funds (Assets) (1000) contains [Current Assets (1100-1600) contains [Accounts Receivable (1300) contains [Debtors (1310, type Receivable, category Trade Receivables)] • Bank Accounts (1200, type Bank, category Cash and Cash Equivalents, explicit group) • Cash In Hand (1100, type Cash, category Cash and Cash Equivalents) contains [Cash (1110, type Cash, category Cash and Cash Equivalents)] • Loans and Advances (Assets) (1600) contains [Employee Advances (1610, type Payable, category Other Receivables)] • Securities and Deposits (1650) contains [Earnest Money (1651, category Other Current Assets)] • Prepaid Expenses (1660, category Other Current Assets) • Short-term Investments (1670, category Short-term Investments) • Stock Assets (1400, type Stock, category Stock Assets) contains [Stock In Hand (1410, type Stock, category Stock Assets)] • Tax Assets (1500, category Other Current Assets, explicit group)] • Fixed Assets (1700) contains [Capital Equipment (1710, type Fixed Asset, category Tangible Assets) • Electronic Equipment (1720, type Fixed Asset, category Tangible Assets) • Furniture and Fixtures (1730, type Fixed Asset, category Tangible Assets) • Office Equipment (1740, type Fixed Asset, category Tangible Assets) • Plants and Machineries (1750, type Fixed Asset, category Tangible Assets) • Buildings (1760, type Fixed Asset, category Tangible Assets) • Software (1770, type Fixed Asset, category Intangible Assets) • Accumulated Depreciation (1780, type Accumulated Depreciation, category Tangible Assets) • CWIP Account (1790, type Capital Work in Progress, category Tangible Assets)] • Investments (1800, category Long-term Investments, explicit group) • Temporary Accounts (1900) contains [Temporary Opening (1910, type Temporary, category Other Non-current Assets)]].

**Steps**

1. The Standard with Numbers template supplies the following translated account hierarchy for the Asset root.
2. Brackets enclose children in creation order and bullets separate siblings.
3. Application of Funds (Assets) (1000) contains [Current Assets (1100-1600) contains [Accounts Receivable (1300) contains [Debtors (1310, type Receivable, category Trade Receivables)] • Bank Accounts (1200, type Bank, category Cash and Cash Equivalents, explicit group) • Cash In Hand (1100, type Cash, category Cash and Cash Equivalents) contains [Cash (1110, type Cash, category Cash and Cash Equivalents)] • Loans and Advances (Assets) (1600) contains [Employee Advances (1610, type Payable, category Other Receivables)] • Securities and Deposits (1650) contains [Earnest Money (1651, category Other Current Assets)] • Prepaid Expenses (1660, category Other Current Assets) • Short-term Investments (1670, category Short-term Investments) • Stock Assets (1400, type Stock, category Stock Assets) contains [Stock In Hand (1410, type Stock, category Stock Assets)] • Tax Assets (1500, category Other Current Assets, explicit group)] • Fixed Assets (1700) contains [Capital Equipment (1710, type Fixed Asset, category Tangible Assets) • Electronic Equipment (1720, type Fixed Asset, category Tangible Assets) • Furniture and Fixtures (1730, type Fixed Asset, category Tangible Assets) • Office Equipment (1740, type Fixed Asset, category Tangible Assets) • Plants and Machineries (1750, type Fixed Asset, category Tangible Assets) • Buildings (1760, type Fixed Asset, category Tangible Assets) • Software (1770, type Fixed Asset, category Intangible Assets) • Accumulated Depreciation (1780, type Accumulated Depreciation, category Tangible Assets) • CWIP Account (1790, type Capital Work in Progress, category Tangible Assets)] • Investments (1800, category Long-term Investments, explicit group) • Temporary Accounts (1900) contains [Temporary Opening (1910, type Temporary, category Other Non-current Assets)]].

**Evidence** [standard_chart_of_accounts_with_account_number.py L8–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/verified/standard_chart_of_accounts_with_account_number.py#L8-L139) `get`

---

<a id="e-acc-struct-064"></a>

### E-ACC-STRUCT-064 · Standard with Numbers · Expense

`defaulting` · trigger `called-by:get_chart` · applies to Account · confidence high

The Standard with Numbers template supplies the following translated account hierarchy for the Expense root. Brackets enclose children in creation order and bullets separate siblings. Expenses (5000) contains [Direct Expenses (5100) contains [Stock Expenses (5110) contains [Cost of Goods Sold (5111, type Cost of Goods Sold, category Cost of Goods Sold) • Expenses Included In Asset Valuation (5112, type Expenses Included In Asset Valuation, category Other Direct Costs) • Expenses Included In Valuation (5118, type Expenses Included In Valuation, category Other Direct Costs) • Stock Adjustment (5119, type Stock Adjustment, category Other Direct Costs)]] • Indirect Expenses (5200) contains [Administrative Expenses (5201, category Operating Expenses) • Commission on Sales (5202, category Operating Expenses) • Depreciation (5203, type Depreciation, category Operating Expenses) • Entertainment Expenses (5204, category Operating Expenses) • Freight and Forwarding Charges (5205, type Chargeable, category Operating Expenses) • Legal Expenses (5206, category Operating Expenses) • Marketing Expenses (5207, type Chargeable, category Operating Expenses) • Office Maintenance Expenses (5208, category Operating Expenses) • Office Rent (5209, category Operating Expenses) • Postal Expenses (5210, category Operating Expenses) • Print and Stationery (5211, category Operating Expenses) • Round Off (5212, type Round Off, category Operating Expenses) • Salary (5213, category Operating Expenses) • Sales Expenses (5214, category Operating Expenses) • Telephone Expenses (5215, category Operating Expenses) • Travel Expenses (5216, category Operating Expenses) • Utility Expenses (5217, category Operating Expenses) • Write Off (5218, category Operating Expenses) • Exchange Gain/Loss (5219, category Operating Expenses) • Interest Expense (5220, category Finance Costs) • Bank Charges (5221, category Finance Costs) • Gain/Loss on Asset Disposal (5222, category Other Operating Income) • Miscellaneous Expenses (5223, type Chargeable, category Operating Expenses) • Impairment (5224, category Operating Expenses) • Tax Expense (5225, category Tax Expense)]].

**Steps**

1. The Standard with Numbers template supplies the following translated account hierarchy for the Expense root.
2. Brackets enclose children in creation order and bullets separate siblings.
3. Expenses (5000) contains [Direct Expenses (5100) contains [Stock Expenses (5110) contains [Cost of Goods Sold (5111, type Cost of Goods Sold, category Cost of Goods Sold) • Expenses Included In Asset Valuation (5112, type Expenses Included In Asset Valuation, category Other Direct Costs) • Expenses Included In Valuation (5118, type Expenses Included In Valuation, category Other Direct Costs) • Stock Adjustment (5119, type Stock Adjustment, category Other Direct Costs)]] • Indirect Expenses (5200) contains [Administrative Expenses (5201, category Operating Expenses) • Commission on Sales (5202, category Operating Expenses) • Depreciation (5203, type Depreciation, category Operating Expenses) • Entertainment Expenses (5204, category Operating Expenses) • Freight and Forwarding Charges (5205, type Chargeable, category Operating Expenses) • Legal Expenses (5206, category Operating Expenses) • Marketing Expenses (5207, type Chargeable, category Operating Expenses) • Office Maintenance Expenses (5208, category Operating Expenses) • Office Rent (5209, category Operating Expenses) • Postal Expenses (5210, category Operating Expenses) • Print and Stationery (5211, category Operating Expenses) • Round Off (5212, type Round Off, category Operating Expenses) • Salary (5213, category Operating Expenses) • Sales Expenses (5214, category Operating Expenses) • Telephone Expenses (5215, category Operating Expenses) • Travel Expenses (5216, category Operating Expenses) • Utility Expenses (5217, category Operating Expenses) • Write Off (5218, category Operating Expenses) • Exchange Gain/Loss (5219, category Operating Expenses) • Interest Expense (5220, category Finance Costs) • Bank Charges (5221, category Finance Costs) • Gain/Loss on Asset Disposal (5222, category Other Operating Income) • Miscellaneous Expenses (5223, type Chargeable, category Operating Expenses) • Impairment (5224, category Operating Expenses) • Tax Expense (5225, category Tax Expense)]].

**Evidence** [standard_chart_of_accounts_with_account_number.py L140–235](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/verified/standard_chart_of_accounts_with_account_number.py#L140-L235) `get`

---

<a id="e-acc-struct-065"></a>

### E-ACC-STRUCT-065 · Standard with Numbers · Income

`defaulting` · trigger `called-by:get_chart` · applies to Account · confidence high

The Standard with Numbers template supplies the following translated account hierarchy for the Income root. Brackets enclose children in creation order and bullets separate siblings. Income (4000) contains [Direct Income (4100) contains [Sales (4110, category Revenue from Operations) • Service (4120, category Revenue from Operations)] • Indirect Income (4200, explicit group) contains [Interest Income (4210, category Investment Income) • Interest on Fixed Deposits (4220, category Investment Income)]].

**Steps**

1. The Standard with Numbers template supplies the following translated account hierarchy for the Income root.
2. Brackets enclose children in creation order and bullets separate siblings.
3. Income (4000) contains [Direct Income (4100) contains [Sales (4110, category Revenue from Operations) • Service (4120, category Revenue from Operations)] • Indirect Income (4200, explicit group) contains [Interest Income (4210, category Investment Income) • Interest on Fixed Deposits (4220, category Investment Income)]].

**Evidence** [standard_chart_of_accounts_with_account_number.py L236–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/verified/standard_chart_of_accounts_with_account_number.py#L236-L253) `get`

---

<a id="e-acc-struct-066"></a>

### E-ACC-STRUCT-066 · Standard with Numbers · Liability

`defaulting` · trigger `called-by:get_chart` · applies to Account · confidence high

The Standard with Numbers template supplies the following translated account hierarchy for the Liability root. Brackets enclose children in creation order and bullets separate siblings. Source of Funds (Liabilities) (2000) contains [Current Liabilities (2100-2400) contains [Accounts Payable (2100) contains [Creditors (2110, type Payable, category Trade Payables) • Payroll Payable (2120, category Other Payables)] • Accrued Expenses (2150, category Other Current Liabilities) • Customer Advances (2160, category Other Current Liabilities) • Stock Liabilities (2200) contains [Stock Received But Not Billed (2210, type Stock Received But Not Billed, category Trade Payables) • Asset Received But Not Billed (2211, type Asset Received But Not Billed, category Trade Payables)] • Duties and Taxes (2300, type Tax, category Current Tax Liabilities, explicit group) contains [TDS Payable (2310, category Current Tax Liabilities)] • Short-term Provisions (2350, category Short-term Provisions) • Loans (Liabilities) (2400) contains [Secured Loans (2410, category Long-term Borrowings) • Unsecured Loans (2420, category Long-term Borrowings) • Bank Overdraft Account (2430, category Short-term Borrowings)]] • Non-Current Liabilities (2500, explicit group) contains [Long-term Provisions (2510, category Long-term Provisions) • Employee Benefits Obligation (2520, category Other Non-current Liabilities)]].

**Steps**

1. The Standard with Numbers template supplies the following translated account hierarchy for the Liability root.
2. Brackets enclose children in creation order and bullets separate siblings.
3. Source of Funds (Liabilities) (2000) contains [Current Liabilities (2100-2400) contains [Accounts Payable (2100) contains [Creditors (2110, type Payable, category Trade Payables) • Payroll Payable (2120, category Other Payables)] • Accrued Expenses (2150, category Other Current Liabilities) • Customer Advances (2160, category Other Current Liabilities) • Stock Liabilities (2200) contains [Stock Received But Not Billed (2210, type Stock Received But Not Billed, category Trade Payables) • Asset Received But Not Billed (2211, type Asset Received But Not Billed, category Trade Payables)] • Duties and Taxes (2300, type Tax, category Current Tax Liabilities, explicit group) contains [TDS Payable (2310, category Current Tax Liabilities)] • Short-term Provisions (2350, category Short-term Provisions) • Loans (Liabilities) (2400) contains [Secured Loans (2410, category Long-term Borrowings) • Unsecured Loans (2420, category Long-term Borrowings) • Bank Overdraft Account (2430, category Short-term Borrowings)]] • Non-Current Liabilities (2500, explicit group) contains [Long-term Provisions (2510, category Long-term Provisions) • Employee Benefits Obligation (2520, category Other Non-current Liabilities)]].

**Evidence** [standard_chart_of_accounts_with_account_number.py L254–331](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/verified/standard_chart_of_accounts_with_account_number.py#L254-L331) `get`

---

<a id="e-acc-struct-067"></a>

### E-ACC-STRUCT-067 · Standard with Numbers · Equity

`defaulting` · trigger `called-by:get_chart` · applies to Account · confidence high

The Standard with Numbers template supplies the following translated account hierarchy for the Equity root. Brackets enclose children in creation order and bullets separate siblings. Equity (3000) contains [Capital Stock (3100, type Equity, category Share Capital) • Dividends Paid (3200, type Equity, category Reserves and Surplus) • Opening Balance Equity (3300, type Equity, category Reserves and Surplus) • Retained Earnings (3400, type Equity, category Reserves and Surplus) • Revaluation Surplus (3500, type Equity, category Reserves and Surplus)].

**Steps**

1. The Standard with Numbers template supplies the following translated account hierarchy for the Equity root.
2. Brackets enclose children in creation order and bullets separate siblings.
3. Equity (3000) contains [Capital Stock (3100, type Equity, category Share Capital) • Dividends Paid (3200, type Equity, category Reserves and Surplus) • Opening Balance Equity (3300, type Equity, category Reserves and Surplus) • Retained Earnings (3400, type Equity, category Reserves and Surplus) • Revaluation Surplus (3500, type Equity, category Reserves and Surplus)].

**Evidence** [standard_chart_of_accounts_with_account_number.py L332–361](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/chart_of_accounts/verified/standard_chart_of_accounts_with_account_number.py#L332-L361) `get`

---

<a id="e-acc-struct-068"></a>

### E-ACC-STRUCT-068 · Preview or validate a file

`integration` · trigger `api:erpnext.accounts.doctype.chart_of_accounts_importer.chart_of_accounts_importer.get_coa` · applies to Chart of Accounts Importer · confidence high

Saving with an attachment calls `get_coa` in validation mode. Require importer permission, resolve the file, translate the all-accounts parent to null, read positional rows, check columns and accounts and build the forest. Validation mode returns `show_import_button` set to 1. Otherwise flatten in importer mode and return only direct children of the requested display parent. The root flag does not alter selection.

**Conditions**

- Require importer permission, resolve the file, translate the all-accounts parent to null, read positional rows, check columns and accounts and build the forest.
- Otherwise flatten in importer mode and return only direct children of the requested display parent.
- Document validation invokes the lookup only with an attached file.

**Steps**

1. During form validation, call the lookup only when an upload is attached.
2. Require importer permission, resolve the file, translate the all-accounts parent to null, read positional rows, check columns and accounts and build the forest.
3. Validation mode returns `show_import_button` set to 1.
4. Otherwise flatten in importer mode and return only direct children of the requested display parent.
5. The root flag does not alter selection.

**Refused when**

- A user without importer access cannot preview or validate the file.

**Edge cases**

- Otherwise flatten in importer mode and return only direct children of the requested display parent.

**Evidence** [chart_of_accounts_importer.py L39–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L39-L41) `ChartofAccountsImporter.validate`; [chart_of_accounts_importer.py L169–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L169-L197) `get_coa`

---

<a id="e-acc-struct-069"></a>

### E-ACC-STRUCT-069 · Normalize spreadsheet rows

`validation` · trigger `called-by:generate_data_from_rows` · applies to Chart of Accounts Importer · confidence high

Read CSV from the full path or use the corresponding Excel content reader. Drop rows where every stringified cell trims to empty. Check data rows before the header, requiring eight columns throughout. Dictionary mode maps scrubbed header strings to values. Positional mode replaces both parent title and parent number from the row's own title and number whenever the parent title is missing, leaving other rows unchanged.

**Conditions**

- Drop rows where every stringified cell trims to empty.
- Check data rows before the header, requiring eight columns throughout.

**Steps**

1. Read CSV from the full path or use the corresponding Excel content reader.
2. Drop rows where every stringified cell trims to empty.
3. Check data rows before the header, requiring eight columns throughout.
4. Dictionary mode maps scrubbed header strings to values.
5. Positional mode replaces both parent title and parent number from the row's own title and number whenever the parent title is missing, leaving other rows unchanged.

**Refused when**

- No remaining data prompts a blank file error.
- Any row of the wrong width prompts comparison with the supplied template.

**Evidence** [chart_of_accounts_importer.py L44–54](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L44-L54) `validate_columns`; [chart_of_accounts_importer.py L131–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L131-L136) `generate_data_from_csv`; [chart_of_accounts_importer.py L139–147](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L139-L147) `generate_data_from_excel`; [chart_of_accounts_importer.py L150–166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L150-L166) `generate_data_from_rows`

---

<a id="e-acc-struct-070"></a>

### E-ACC-STRUCT-070 · Authorize chart replacement

`permission` · trigger `api:erpnext.accounts.doctype.chart_of_accounts_importer.chart_of_accounts_importer.validate_company` · applies to Chart of Accounts Importer · confidence high

Require importer access. Refuse child companies unless `allow_account_creation_against_child_company` is enabled. Look for any company general ledger row, including cancelled entries. Finally compare the company account count with a permission-filtered count.

**Conditions**

- Require importer access.
- Refuse child companies unless `allow_account_creation_against_child_company` is enabled.
- The company must have no general ledger rows and the two access counts must match.

**Steps**

1. Require importer access.
2. Refuse child companies unless `allow_account_creation_against_child_company` is enabled.
3. Look for any company general ledger row, including cancelled entries.
4. Finally compare the company account count with a permission-filtered count.

**Settings**

- Company `allow_account_creation_against_child_company` permits independent import.

**Refused when**

- Importer access is required to check eligibility.
- A restricted child requires parent import or enabling independent creation.
- Existing transactions prevent chart replacement.
- Unequal counts prevent removal because the user lacks access to some accounts.

**Evidence** [chart_of_accounts_importer.py L57–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L57-L79) `validate_company`; [chart_of_accounts_importer.py L487–501](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L487-L501) `validate_user_perms`

---

<a id="e-acc-struct-071"></a>

### E-ACC-STRUCT-071 · Replace a company's chart

`automation` · trigger `api:erpnext.accounts.doctype.chart_of_accounts_importer.chart_of_accounts_importer.import_coa` · applies to Chart of Accounts Importer · confidence high

Require Accounts Manager and company write access. Resolve and validate the file, reread positional rows, check width and build the forest before checking company eligibility. Clear existing data, set the local `ignore_root_company_validation` flag, create the custom chart in importer mode and reset defaults.

**Conditions**

- Require Accounts Manager and company write access.
- Resolve and validate the file, reread positional rows, check width and build the forest before checking company eligibility.

**Steps**

1. Require Accounts Manager and company write access.
2. Resolve and validate the file, reread positional rows, check width and build the forest before checking company eligibility.
3. Clear existing data, set the local `ignore_root_company_validation` flag, create the custom chart in importer mode and reset defaults.

**Refused when**

- Users outside the allowed role cannot import.
- A caller without company write access cannot replace accounts.

**Porting notes**

- No local reset of the root validation bypass follows creation.

**Evidence** [chart_of_accounts_importer.py L82–109](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L82-L109) `import_coa`

---

<a id="e-acc-struct-072"></a>

### E-ACC-STRUCT-072 · Restrict uploaded files

`permission` · trigger `called-by:get_file` · applies to Chart of Accounts Importer · confidence high

Resolve the file by URL and strip leading dots from its extension. Accept only csv, xlsx or xls and return the file document with that extension.

**Conditions**

- Accept only csv, xlsx or xls and return the file document with that extension.

**Refused when**

- An unresolved URL raises a permission error.
- Another extension prompts use of CSV or Excel.

**Evidence** [chart_of_accounts_importer.py L112–128](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L112-L128) `get_file`

---

<a id="e-acc-struct-073"></a>

### E-ACC-STRUCT-073 · Index imported nodes

`validation` · trigger `called-by:build_forest` · applies to Chart of Accounts Importer · confidence high

Check row widths and number data rows starting at 2. Read title, parent title, number, parent number, group flag, type, root type and currency in order. Prefix titles with their respective trimmed numbers and a spaced hyphen if supplied. Key parent links and metadata by the resulting title, retaining the unprefixed title, populated metadata and the original group flag only if its integer value equals 1. Later duplicate keys replace earlier values.

**Conditions**

- Prefix titles with their respective trimmed numbers and a spaced hyphen if supplied.
- Key parent links and metadata by the resulting title, retaining the unprefixed title, populated metadata and the original group flag only if its integer value equals 1.

**Steps**

1. Check row widths and number data rows starting at 2.
2. Read title, parent title, number, parent number, group flag, type, root type and currency in order.
3. Prefix titles with their respective trimmed numbers and a spaced hyphen if supplied.
4. Key parent links and metadata by the resulting title, retaining the unprefixed title, populated metadata and the original group flag only if its integer value equals 1.
5. Later duplicate keys replace earlier values.

**Refused when**

- After scanning, report each row with a missing account title and reject the file.

**Evidence** [chart_of_accounts_importer.py L200–215](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L200-L215) `build_forest`; [chart_of_accounts_importer.py L236–279](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L236-L279) `build_forest`

---

<a id="e-acc-struct-074"></a>

### E-ACC-STRUCT-074 · Resolve unordered ancestry

`calculation` · trigger `called-by:build_forest` · applies to Chart of Accounts Importer · confidence high

For each indexed title follow parent links until a placed node, empty link or self-link. A self-link denotes a root. Reverse the collected path and attach each node to its already placed parent or to the forest if no parent has been placed. Mark each placement to avoid repeat work.

**Conditions**

- For each indexed title follow parent links until a placed node, empty link or self-link.
- Reverse the collected path and attach each node to its already placed parent or to the forest if no parent has been placed.

**Steps**

1. For each indexed title follow parent links until a placed node, empty link or self-link.
2. A self-link denotes a root.
3. Reverse the collected path and attach each node to its already placed parent or to the forest if no parent has been placed.
4. Mark each placement to avoid repeat work.

**Refused when**

- A repeated unplaced title on a path identifies a cycle and stops import.
- An unknown nonempty parent stops import and names the missing parent.

**Formula**

The placement order is the reverse of each as yet unplaced ancestor path.

**Evidence** [chart_of_accounts_importer.py L217–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L217-L234) `build_forest.return_parent`; [chart_of_accounts_importer.py L281–289](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L281-L289) `build_forest`

---

<a id="e-acc-struct-075"></a>

### E-ACC-STRUCT-075 · Download the chart template

`integration` · trigger `api:erpnext.accounts.doctype.chart_of_accounts_importer.chart_of_accounts_importer.download_template` · applies to Chart of Accounts Importer · confidence high

Require importer access and build the requested template. An exact CSV choice returns text with the importer document type. Otherwise write temporary UTF-8 CSV, read it into a workbook, remove the temporary file and return binary `coa_importer_template`.xlsx.

**Conditions**

- Require importer access and build the requested template.

**Steps**

1. Require importer access and build the requested template.
2. An exact CSV choice returns text with the importer document type.
3. Otherwise write temporary UTF-8 CSV, read it into a workbook, remove the temporary file and return binary `coa_importer_template`.xlsx.

**Refused when**

- Missing importer access prevents download.

**Edge cases**

- Otherwise write temporary UTF-8 CSV, read it into a workbook, remove the temporary file and return binary `coa_importer_template`.xlsx.

**Evidence** [chart_of_accounts_importer.py L314–326](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L314-L326) `download_template`; [chart_of_accounts_importer.py L292–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L292-L311) `build_response_as_excel`

---

<a id="e-acc-struct-076"></a>

### E-ACC-STRUCT-076 · Seed template rows

`defaulting` · trigger `called-by:download_template` · applies to Chart of Accounts Importer · confidence high

Write columns for account name, parent account, account number, parent account number, group flag, account type, root type and currency. Blank templates start with groups for Asset, Liability, Expense, Income and Equity in order, then Bank, Cash and Stock groups under Asset. Append leaf rows in this order with the indicated roots. Cost of Goods Sold and Depreciation use Expense, Fixed Asset uses Asset, Payable uses Liability, Receivable uses Asset, Stock Adjustment uses Expense and Bank, Cash and Stock use Asset. Leave other cells empty. For any other template append company `default_currency` to each stripped, comma-split sample line.

**Steps**

1. Write columns for account name, parent account, account number, parent account number, group flag, account type, root type and currency.
2. Blank templates start with groups for Asset, Liability, Expense, Income and Equity in order, then Bank, Cash and Stock groups under Asset.
3. Append leaf rows in this order with the indicated roots.
4. Cost of Goods Sold and Depreciation use Expense, Fixed Asset uses Asset, Payable uses Liability, Receivable uses Asset, Stock Adjustment uses Expense and Bank, Cash and Stock use Asset.
5. Leave other cells empty.
6. For any other template append company `default_currency` to each stripped, comma-split sample line.

**Settings**

- Company `default_currency` fills the sample currency.

**Evidence** [chart_of_accounts_importer.py L329–357](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L329-L357) `get_template`; [chart_of_accounts_importer.py L360–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L360-L368) `get_sample_template`; [chart_of_accounts_importer.py L440–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L440-L441) `get_root_types`; [chart_of_accounts_importer.py L451–452](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L451-L452) `get_mandatory_group_accounts`; [chart_of_accounts_importer.py L455–466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L455-L466) `get_mandatory_account_types`

---

<a id="e-acc-struct-077"></a>

### E-ACC-STRUCT-077 · Validate named columns

`validation` · trigger `called-by:validate_accounts` · applies to Chart of Accounts Importer · confidence high

Read dictionary rows and retain the first occurrence of each raw title for root validation. If a supplied parent is already indexed, mark that indexed row as a group. Later parents are not revisited by this pass.

**Conditions**

- If a supplied parent is already indexed, mark that indexed row as a group.

**Steps**

1. Read dictionary rows and retain the first occurrence of each raw title for root validation.
2. If a supplied parent is already indexed, mark that indexed row as a group.
3. Later parents are not revisited by this pass.

**Refused when**

- A missing account name on any row requires a name on every row.
- An absent parent column prompts adding the header or downloading the template.

**Evidence** [chart_of_accounts_importer.py L371–392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L371-L392) `validate_accounts`

---

<a id="e-acc-struct-078"></a>

### E-ACC-STRUCT-078 · Require account types

`validation` · trigger `called-by:validate_accounts` · applies to Chart of Accounts Importer · confidence high

Check all rows for Cost of Goods Sold, Depreciation, Fixed Asset, Payable, Receivable, Stock Adjustment, Bank, Cash and Stock. This test checks presence only, without enforcing template roots or group status. Return success and row count when complete.

**Conditions**

- This test checks presence only, without enforcing template roots or group status.
- Return success and row count when complete.

**Steps**

1. Check all rows for Cost of Goods Sold, Depreciation, Fixed Asset, Payable, Receivable, Stock Adjustment, Bank, Cash and Stock.
2. This test checks presence only, without enforcing template roots or group status.
3. Return success and row count when complete.

**Refused when**

- Missing types are listed together and must be supplied.

**Evidence** [chart_of_accounts_importer.py L394–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L394-L406) `validate_accounts`; [chart_of_accounts_importer.py L455–466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L455-L466) `get_mandatory_account_types`

---

<a id="e-acc-struct-079"></a>

### E-ACC-STRUCT-079 · Check root coverage

`validation` · trigger `called-by:validate_accounts` · applies to Chart of Accounts Importer · confidence high

Treat rows without a parent as roots. Collect missing or invalid classifications for named roots, then check that Asset, Liability, Expense, Income and Equity are all represented before reporting individual errors.

**Conditions**

- Treat rows without a parent as roots.
- Collect missing or invalid classifications for named roots, then check that Asset, Liability, Expense, Income and Equity are all represented before reporting individual errors.

**Refused when**

- Missing root classes are listed for creation first.
- A named root without a type requires one.
- An unsupported named root classification prompts selection from the permitted set.

**Evidence** [chart_of_accounts_importer.py L409–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L409-L428) `validate_root`; [chart_of_accounts_importer.py L431–437](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L431-L437) `validate_missing_roots`; [chart_of_accounts_importer.py L440–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L440-L441) `get_root_types`

---

<a id="e-acc-struct-080"></a>

### E-ACC-STRUCT-080 · Map a root to its report

`defaulting` · trigger `called-by:get_report_type` · applies to Chart of Accounts Importer · confidence high

For Asset, Liability and Equity return Balance Sheet. Every other input returns Profit and Loss.

**Evidence** [chart_of_accounts_importer.py L444–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L444-L448) `get_report_type`

---

<a id="e-acc-struct-081"></a>

### E-ACC-STRUCT-081 · Clear company accounting links

`state` · trigger `called-by:import_coa` · applies to Chart of Accounts Importer · confidence high

Blank every Company field linked to Account. Delete company sales and purchase tax templates bypassing permissions. Directly delete Party Account, Mode of Payment Account and Tax Withholding Account rows for the company. Delete company accounts through document deletion in descending left boundary order so children go first.

**Steps**

1. Blank every Company field linked to Account.
2. Delete company sales and purchase tax templates bypassing permissions.
3. Directly delete Party Account, Mode of Payment Account and Tax Withholding Account rows for the company.
4. Delete company accounts through document deletion in descending left boundary order so children go first.

**Evidence** [chart_of_accounts_importer.py L469–484](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L469-L484) `unset_existing_data`

**Tests cited** `TestChartofAccountsImporter.test_unset_existing_data_as_accounts_manager`

---

<a id="e-acc-struct-082"></a>

### E-ACC-STRUCT-082 · Repopulate company defaults

`defaulting` · trigger `called-by:import_coa` · applies to Chart of Accounts Importer · confidence high

Select one company ledger each of type Receivable and Payable in `default_currency` and one Service Received But Not Billed ledger without a currency filter for the provisional default. Save the company with these results and enable `update_default_account` before calling its default setter. Only if a cash default exists call the mode of payment setter. Install country fixtures then request default tax template creation.

**Conditions**

- Select one company ledger each of type Receivable and Payable in `default_currency` and one Service Received But Not Billed ledger without a currency filter for the provisional default.
- Save the company with these results and enable `update_default_account` before calling its default setter.
- Only if a cash default exists call the mode of payment setter.

**Steps**

1. Select one company ledger each of type Receivable and Payable in `default_currency` and one Service Received But Not Billed ledger without a currency filter for the provisional default.
2. Save the company with these results and enable `update_default_account` before calling its default setter.
3. Only if a cash default exists call the mode of payment setter.
4. Install country fixtures then request default tax template creation.

**Settings**

- Company `default_currency` restricts both party defaults.

**Porting notes**

- No ordering is specified for multiple candidates.

**Evidence** [chart_of_accounts_importer.py L504–541](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.py#L504-L541) `set_default_accounts`

---

<a id="e-acc-struct-083"></a>

### E-ACC-STRUCT-083 · Run the importer form

`state` · trigger `client` · applies to Chart of Accounts Importer · confidence high

Clear company and file on load and disable ordinary saving. Require company while blank, hide the upload section until selected and validate a selected company by GET. When an attachment exists build and open the preview and offer import with file and company. Successful import changes the action to a reload reset. Removing the file clears the indicator and preview contents.

**Conditions**

- Require company while blank, hide the upload section until selected and validate a selected company by GET.
- When an attachment exists build and open the preview and offer import with file and company.

**Steps**

1. Clear company and file on load and disable ordinary saving.
2. Require company while blank, hide the upload section until selected and validate a selected company by GET.
3. When an attachment exists build and open the preview and offer import with file and company.
4. Successful import changes the action to a reload reset.
5. Removing the file clears the indicator and preview contents.

**Evidence** [chart_of_accounts_importer.js L1–29](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.js#L1-L29) `<module>`; [chart_of_accounts_importer.js L100–150](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.js#L100-L150) `<module>`

---

<a id="e-acc-struct-084"></a>

### E-ACC-STRUCT-084 · Choose template options

`integration` · trigger `client` · applies to Chart of Accounts Importer · confidence high

Require Excel or CSV, sample or blank and the hidden company defaulted from the form. Post those choices to `download_template` and close the dialog.

**Conditions**

- Require Excel or CSV, sample or blank and the hidden company defaulted from the form.

**Refused when**

- Missing template choice stops download and requests a template type.

**Evidence** [chart_of_accounts_importer.js L31–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.js#L31-L98) `<module>`

---

<a id="e-acc-struct-085"></a>

### E-ACC-STRUCT-085 · Search the preview

`integration` · trigger `client` · applies to Chart of Accounts Importer · confidence high

Build a read-only tree via `get_coa`. Only when expansion state and filtering helpers exist, debounce searches by 300 milliseconds, deep load on the first nonempty search and suppress stale input. Enable expansion on collapsed or partial trees and collapse on expanded or partial trees.

**Conditions**

- Build a read-only tree via `get_coa`.
- Only when expansion state and filtering helpers exist, debounce searches by 300 milliseconds, deep load on the first nonempty search and suppress stale input.

**Steps**

1. Build a read-only tree via `get_coa`.
2. Only when expansion state and filtering helpers exist, debounce searches by 300 milliseconds, deep load on the first nonempty search and suppress stale input.
3. Enable expansion on collapsed or partial trees and collapse on expanded or partial trees.

**Evidence** [chart_of_accounts_importer.js L152–248](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/chart_of_accounts_importer/chart_of_accounts_importer.js#L152-L248) `<module>`

---

<a id="e-acc-struct-086"></a>

### E-ACC-STRUCT-086 · Derive dimension identity

`defaulting` · trigger `before_insert` · applies to Accounting Dimension · confidence high

Default an empty label to the reference document type as text. If the field name is missing, apply framework scrubbing to the resulting label. Preserve populated values.

**Conditions**

- If the field name is missing, apply framework scrubbing to the resulting label.

**Steps**

1. Default an empty label to the reference document type as text.
2. If the field name is missing, apply framework scrubbing to the resulting label.
3. Preserve populated values.

**Evidence** [accounting_dimension.py L41–42](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L41-L42) `AccountingDimension.before_insert`; [accounting_dimension.py L134–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L134-L139) `AccountingDimension.set_fieldname_and_label`

---

<a id="e-acc-struct-087"></a>

### E-ACC-STRUCT-087 · Require a unique standalone reference

`validation` · trigger `validate` · applies to Accounting Dimension · confidence high

Validate reference eligibility before checking the column, changed field conflicts and company defaults. Exclude Accounting Dimension, Project, Cost Center, Accounting Dimension Detail, Company, Account and Finance Book plus the framework core list of DefaultValue, DocType, DocField, DocPerm, DocType Action, DocType Link, User, Role, Has Role, Page, Module Def, Print Format, Report, Customize Form, Customize Form Field, Property Setter, Custom Field and Client Script. Disabled definitions still occupy their reference.

**Conditions**

- Validate reference eligibility before checking the column, changed field conflicts and company defaults.
- The reference must be standalone, outside the reserved set, unused at creation and unchanged thereafter.

**Steps**

1. Validate reference eligibility before checking the column, changed field conflicts and company defaults.
2. Exclude Accounting Dimension, Project, Cost Center, Accounting Dimension Detail, Company, Account and Finance Book plus the framework core list of DefaultValue, DocType, DocField, DocPerm, DocType Action, DocType Link, User, Role, Has Role, Page, Module Def, Print Format, Report, Customize Form, Customize Form Field, Property Setter, Custom Field and Client Script.
3. Disabled definitions still occupy their reference.

**Refused when**

- A reserved type is refused as ineligible.
- A child table or singleton is refused because a standalone type is required.
- A new definition for an already configured reference is refused as a duplicate.
- Changing the persisted reference on update requires creating a new definition.

**Evidence** [accounting_dimension.py L44–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L44-L49) `AccountingDimension.validate`; [accounting_dimension.py L51–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L51-L79) `AccountingDimension.validate_doctype`; [accounting_dimension.py L81–86](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L81-L86) `AccountingDimension.validate_document_type_change`; [__init__.py L105–124](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/__init__.py#L105-L124) `<module>`

**Tests cited** `TestAccountingDimension.test_child_table_not_allowed_as_dimension`, `TestAccountingDimension.test_single_doctype_not_allowed_as_dimension`

---

<a id="e-acc-struct-088"></a>

### E-ACC-STRUCT-088 · Detect column clashes

`validation` · trigger `validate` · applies to Accounting Dimension · confidence high

Require a field name composed of Unicode word characters. Only if the name changed, read fresh field metadata for each target. Warn with all existing matches that no additional column will be added there and the existing value will serve as the dimension. The warning does not block saving.

**Conditions**

- Require a field name composed of Unicode word characters.
- Only if the name changed, read fresh field metadata for each target.
- The warning does not block saving.

**Steps**

1. Require a field name composed of Unicode word characters.
2. Only if the name changed, read fresh field metadata for each target.
3. Warn with all existing matches that no additional column will be added there and the existing value will serve as the dimension.
4. The warning does not block saving.

**Refused when**

- A nonword character raises an invalid column error identifying the offending characters.

**Evidence** [accounting_dimension.py L44–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L44-L48) `AccountingDimension.validate`; [accounting_dimension.py L88–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L88-L107) `AccountingDimension.validate_fieldname_conflict`; [schema.py L9–9](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/schema.py#L9-L9) `<module>`; [schema.py L400–409](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/schema.py#L400-L409) `validate_column_name`

**Tests cited** `TestAccountingDimension.test_resave_does_not_warn_about_its_own_fields`

---

<a id="e-acc-struct-089"></a>

### E-ACC-STRUCT-089 · Deduplicate company defaults

`validation` · trigger `validate` · applies to Accounting Dimension · confidence high

Track every company encountered in `dimension_defaults` in row order, including empty values. A company may occur only once.

**Conditions**

- A company may occur only once.
- No company may be repeated.

**Refused when**

- A repeated company stops saving and identifies the duplicate.

**Evidence** [accounting_dimension.py L109–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L109-L115) `AccountingDimension.validate_dimension_defaults`

---

<a id="e-acc-struct-090"></a>

### E-ACC-STRUCT-090 · Schedule field creation

`automation` · trigger `on_update` · applies to Accounting Dimension · confidence high

Clear the document cache first. In tests create fields immediately, otherwise queue creation on the long queue after commit. Refresh filter options immediately after this dispatch.

**Conditions**

- In tests create fields immediately, otherwise queue creation on the long queue after commit.
- Refresh filter options immediately after this dispatch.

**Steps**

1. Clear the document cache first.
2. In tests create fields immediately, otherwise queue creation on the long queue after commit.
3. Refresh filter options immediately after this dispatch.

**Evidence** [accounting_dimension.py L117–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L117-L126) `AccountingDimension.on_update`

**Tests cited** `TestAccountingDimension.test_dimension_lookups_refresh_after_changes`, `TestAccountingDimension.test_dimension_filter_options_follow_dimensions`

---

<a id="e-acc-struct-091"></a>

### E-ACC-STRUCT-091 · Resolve dimension targets

`integration` · trigger `called-by:get_doctypes_with_dimensions` · applies to Accounting Dimension · confidence high

Read the `accounting_dimension_doctypes` hook across applications. The application contributes GL Entry, Payment Ledger Entry, Sales Invoice, Purchase Invoice, Payment Entry, Asset, Stock Entry, Budget, Delivery Note, Sales Invoice Item, Purchase Invoice Item, Purchase Order Item, Sales Order Item, Journal Entry Account, Journal Entry Template Account, Material Request Item, Request for Quotation Item, Delivery Note Item, Purchase Receipt Item, Stock Entry Detail, Payment Entry Deduction, Sales Taxes and Charges, Purchase Taxes and Charges, Shipping Rule, Landed Cost Item, Landed Cost Taxes and Charges, Asset Value Adjustment, Asset Repair, Asset Capitalization, Loyalty Program, Stock Reconciliation, POS Profile, Opening Invoice Creation Tool, Opening Invoice Creation Tool Item, Subscription, Subscription Plan, POS Invoice, POS Invoice Item, Purchase Order, Purchase Receipt, Sales Order, Subcontracting Order, Subcontracting Order Item, Subcontracting Receipt, Subcontracting Receipt Item, Account Closing Balance, Supplier Quotation, Supplier Quotation Item, Payment Reconciliation, Payment Reconciliation Allocation, Payment Request, Asset Movement Item, Asset Depreciation Schedule, Advance Taxes and Charges.

**Evidence** [accounting_dimension.py L297–298](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L297-L298) `get_doctypes_with_dimensions`; [hooks.py L645–700](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L645-L700) `<module>`

---

<a id="e-acc-struct-092"></a>

### E-ACC-STRUCT-092 · Create missing links

`automation` · trigger `called-by:on_update` · applies to Accounting Dimension · confidence high

A missing or empty target list falls back to hooked types. For each target use fresh metadata and skip existing names. Give the Administrator-owned Link the dimension name, label and reference type. Place it after `dimension_col_break` if the enabled count plus one is even, otherwise after `accounting_dimensions_section`. Enable `allow_on_submit` only for repostable types including their child types. Use special Budget creation or ordinary custom field creation bypassing validation. Publish progress and clear each target cache even for a skipped field.

**Conditions**

- For each target use fresh metadata and skip existing names.
- Place it after `dimension_col_break` if the enabled count plus one is even, otherwise after `accounting_dimensions_section`.
- Enable `allow_on_submit` only for repostable types including their child types.

**Steps**

1. A missing or empty target list falls back to hooked types.
2. For each target use fresh metadata and skip existing names.
3. Give the Administrator-owned Link the dimension name, label and reference type.
4. Place it after `dimension_col_break` if the enabled count plus one is even, otherwise after `accounting_dimensions_section`.
5. Enable `allow_on_submit` only for repostable types including their child types.
6. Use special Budget creation or ordinary custom field creation bypassing validation.
7. Publish progress and clear each target cache even for a skipped field.

**Edge cases**

- A missing or empty target list falls back to hooked types.

**Formula**

Progress percent equals processed targets times 100 divided by total targets.

**Evidence** [accounting_dimension.py L142–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L142-L176) `make_dimension_in_accounting_doctypes`

**Tests cited** `TestAccountingDimension.test_dimension_lookups_refresh_after_changes`

---

<a id="e-acc-struct-093"></a>

### E-ACC-STRUCT-093 · Integrate Budget selection

`automation` · trigger `called-by:make_dimension_in_accounting_doctypes` · applies to Accounting Dimension · confidence high

Place the Budget link after `cost_center` and display it only when `budget_against` equals the reference type. Create it bypassing validation. Append a newline and reference type to an existing Budget options setter, save and clear cache. Otherwise insert a text options setter ignoring permissions with blank, Cost Center, Project and the reference in order.

**Conditions**

- Place the Budget link after `cost_center` and display it only when `budget_against` equals the reference type.

**Steps**

1. Place the Budget link after `cost_center` and display it only when `budget_against` equals the reference type.
2. Create it bypassing validation.
3. Append a newline and reference type to an existing Budget options setter, save and clear cache.
4. Otherwise insert a text options setter ignoring permissions with blank, Cost Center, Project and the reference in order.

**Edge cases**

- Otherwise insert a text options setter ignoring permissions with blank, Cost Center, Project and the reference in order.

**Evidence** [accounting_dimension.py L179–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L179-L208) `add_dimension_to_budget_doctype`

---

<a id="e-acc-struct-094"></a>

### E-ACC-STRUCT-094 · Remove field metadata and filters

`automation` · trigger `on_trash` · applies to Accounting Dimension · confidence high

Delete immediately in tests, otherwise enqueue after commit on the long queue. Directly delete target Custom Fields and Property Setters by field name. Read the Budget options setter, skip its first three entries, remove one matching type if present and restore the blank, Cost Center and Project prefix. Delete all matching dimension filters ignoring permissions, refresh choices excluding this type and clear each target cache.

**Conditions**

- Delete immediately in tests, otherwise enqueue after commit on the long queue.
- Read the Budget options setter, skip its first three entries, remove one matching type if present and restore the blank, Cost Center and Project prefix.

**Steps**

1. Delete immediately in tests, otherwise enqueue after commit on the long queue.
2. Directly delete target Custom Fields and Property Setters by field name.
3. Read the Budget options setter, skip its first three entries, remove one matching type if present and restore the blank, Cost Center and Project prefix.
4. Delete all matching dimension filters ignoring permissions, refresh choices excluding this type and clear each target cache.

**Porting notes**

- Cleanup assumes the Budget setter exists and does not check field ownership.

**Evidence** [accounting_dimension.py L128–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L128-L132) `AccountingDimension.on_trash`; [accounting_dimension.py L211–247](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L211-L247) `delete_accounting_dimension`

**Tests cited** `TestAccountingDimension.test_dimension_filter_options_follow_dimensions`

---

<a id="e-acc-struct-095"></a>

### E-ACC-STRUCT-095 · Refresh filter choices

`state` · trigger `called-by:update_dimension_filter_options` · applies to Accounting Dimension · confidence high

List reference types by creation order including disabled dimensions, omitting a supplied exclusion. Prefix blank, Cost Center and Project. Write newline-separated text options for `accounting_dimension` only if metadata differs.

**Conditions**

- Write newline-separated text options for `accounting_dimension` only if metadata differs.

**Steps**

1. List reference types by creation order including disabled dimensions, omitting a supplied exclusion.
2. Prefix blank, Cost Center and Project.
3. Write newline-separated text options for `accounting_dimension` only if metadata differs.

**Evidence** [accounting_dimension.py L250–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L250-L263) `update_dimension_filter_options`

**Tests cited** `TestAccountingDimension.test_dimension_filter_options_follow_dimensions`

---

<a id="e-acc-struct-096"></a>

### E-ACC-STRUCT-096 · Toggle dimension editability

`permission` · trigger `api:erpnext.accounts.doctype.accounting_dimension.accounting_dimension.disable_dimension` · applies to Accounting Dimension · confidence high

Require dimension write permission on POST. Run inline in tests and enqueue otherwise. Decode the supplied JSON and set `read_only` to 1 for a truthy disabled flag and 0 otherwise. Save matching custom fields by target and supplied field name and clear each target cache even without a match.

**Conditions**

- Require dimension write permission on POST.
- Save matching custom fields by target and supplied field name and clear each target cache even without a match.

**Steps**

1. Require dimension write permission on POST.
2. Run inline in tests and enqueue otherwise.
3. Decode the supplied JSON and set `read_only` to 1 for a truthy disabled flag and 0 otherwise.
4. Save matching custom fields by target and supplied field name and clear each target cache even without a match.

**Refused when**

- Missing write permission blocks the site-wide change.

**Porting notes**

- The worker uses the supplied field name and disabled flag.

**Evidence** [accounting_dimension.py L266–274](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L266-L274) `disable_dimension`; [accounting_dimension.py L277–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L277-L294) `toggle_disabling`

---

<a id="e-acc-struct-097"></a>

### E-ACC-STRUCT-097 · Cache enabled dimensions

`integration` · trigger `called-by:get_accounting_dimensions` · applies to Accounting Dimension · confidence high

Cache label, field name, disabled flag and reference type for enabled dimensions in the database value cache. Return field names by default or copies of the cached records when `as_list` is false.

**Conditions**

- Return field names by default or copies of the cached records when `as_list` is false.

**Evidence** [accounting_dimension.py L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L301-L315) `get_accounting_dimensions`

**Tests cited** `TestAccountingDimension.test_dimension_lookups_refresh_after_changes`

---

<a id="e-acc-struct-098"></a>

### E-ACC-STRUCT-098 · Enforce company dimension requirements

`validation` · trigger `called-by:validate_dimensions_for_pl_and_bs` · applies to Accounting Dimension, Accounting Dimension Detail · confidence high

Join enabled dimensions to details by parent. Cache labels, disabled flags, field names, defaults, companies and both mandatory flags, reusing the result only while both caches reference the same object. Return copies. For uncancelled ledger rows in the matching company, test the flag for the account's report classification. No other company or cancellation triggers the requirement.

**Conditions**

- Cache labels, disabled flags, field names, defaults, companies and both mandatory flags, reusing the result only while both caches reference the same object.
- The account report, company and corresponding mandatory flag must match, the ledger row must be active and the dimension must be empty for refusal.

**Steps**

1. Join enabled dimensions to details by parent.
2. Cache labels, disabled flags, field names, defaults, companies and both mandatory flags, reusing the result only while both caches reference the same object.
3. Return copies.
4. For uncancelled ledger rows in the matching company, test the flag for the account's report classification.
5. No other company or cancellation triggers the requirement.

**Refused when**

- A missing dimension with `mandatory_for_pl` enabled on a Profit and Loss account identifies the dimension and account requiring it.
- A missing dimension with `mandatory_for_bs` enabled on a Balance Sheet account identifies the dimension and account requiring it.

**Evidence** [accounting_dimension.py L318–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L318-L332) `get_checks_for_pl_and_bs_accounts`; [gl_entry.py L183–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L183-L211) `GLEntry.validate_dimensions_for_pl_and_bs`

**Tests cited** `TestAccountingDimension.test_dimension_lookups_refresh_after_changes`, `TestAccountingDimension.test_mandatory`

---

<a id="e-acc-struct-099"></a>

### E-ACC-STRUCT-099 · Expand dimension subtrees

`integration` · trigger `called-by:get_dimension_with_children` · applies to Accounting Dimension · confidence high

Treat a single string as one selection. For each selection fetch the tree boundaries and append all names with left boundary at least the selected left and right boundary at most its right, ordered by left boundary. Include the selected node and preserve duplicates across overlapping subtrees.

**Steps**

1. Treat a single string as one selection.
2. For each selection fetch the tree boundaries and append all names with left boundary at least the selected left and right boundary at most its right, ordered by left boundary.
3. Include the selected node and preserve duplicates across overlapping subtrees.

**Evidence** [accounting_dimension.py L335–346](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L335-L346) `get_dimension_with_children`

---

<a id="e-acc-struct-100"></a>

### E-ACC-STRUCT-100 · Assemble filters and defaults

`integration` · trigger `called-by:get_dimensions` · applies to Accounting Dimension · confidence high

Select label, field name and reference for enabled dimensions only. Separately join all details to parents, even disabled ones, and map company then field name to default, overwriting earlier matches. If `with_cost_center_and_project` is truthy append Cost Center then Project to filters. For string flags accept only trimmed case-insensitive true. Return filters and the defaults map.

**Conditions**

- Select label, field name and reference for enabled dimensions only.
- If `with_cost_center_and_project` is truthy append Cost Center then Project to filters.
- For string flags accept only trimmed case-insensitive true.

**Steps**

1. Select label, field name and reference for enabled dimensions only.
2. Separately join all details to parents, even disabled ones, and map company then field name to default, overwriting earlier matches.
3. If `with_cost_center_and_project` is truthy append Cost Center then Project to filters.
4. For string flags accept only trimmed case-insensitive true.
5. Return filters and the defaults map.

**Evidence** [accounting_dimension.py L349–382](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L349-L382) `get_dimensions`

**Tests cited** `TestAccountingDimension.test_dimension_lookups_refresh_after_changes`, `TestAccountingDimension.test_client_dimension_defaults_only_for_companies_the_user_can_see`

---

<a id="e-acc-struct-101"></a>

### E-ACC-STRUCT-101 · Limit client defaults

`permission` · trigger `api:erpnext.accounts.doctype.accounting_dimension.accounting_dimension.get_dimensions_for_user` · applies to Accounting Dimension · confidence high

The method override routes remote `get_dimensions` calls through `get_dimensions_for_user`. Obtain permitted companies with a list query, pass the caller's built-in dimension choice through and return unchanged filters but defaults only for visible companies.

**Conditions**

- Obtain permitted companies with a list query, pass the caller's built-in dimension choice through and return unchanged filters but defaults only for visible companies.

**Refused when**

- A caller lacking company list access receives a permission error.

**Evidence** [accounting_dimension.py L385–396](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L385-L396) `get_dimensions_for_user`; [hooks.py L95–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L95-L98) `<module>`

**Tests cited** `TestAccountingDimension.test_client_dimension_defaults_only_for_companies_the_user_can_see`, `TestAccountingDimension.test_client_dimension_lookup_refuses_website_users`

---

<a id="e-acc-struct-102"></a>

### E-ACC-STRUCT-102 · Backfill a target

`automation` · trigger `called-by:create_accounting_dimensions_for_doctype` · applies to Accounting Dimension · confidence high

Load all dimensions including disabled ones and return immediately when none exist. For each missing Custom Field by type and name create a Link after `accounting_dimensions_section` using the stored label and reference, bypassing validation. Clear the target cache after processing.

**Conditions**

- Load all dimensions including disabled ones and return immediately when none exist.
- For each missing Custom Field by type and name create a Link after `accounting_dimensions_section` using the stored label and reference, bypassing validation.
- Clear the target cache after processing.

**Steps**

1. Load all dimensions including disabled ones and return immediately when none exist.
2. For each missing Custom Field by type and name create a Link after `accounting_dimensions_section` using the stored label and reference, bypassing validation.
3. Clear the target cache after processing.

**Evidence** [accounting_dimension.py L399–423](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L399-L423) `create_accounting_dimensions_for_doctype`

---

<a id="e-acc-struct-103"></a>

### E-ACC-STRUCT-103 · Find a ledger dimension key

`integration` · trigger `called-by:get_dimension_fieldname` · applies to Accounting Dimension · confidence high

Scrub Cost Center and Project directly. For other references read the configured field name by document type without checking disabled status.

**Conditions**

- For other references read the configured field name by document type without checking disabled status.

**Evidence** [accounting_dimension.py L426–433](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L426-L433) `get_dimension_fieldname`

---

<a id="e-acc-struct-104"></a>

### E-ACC-STRUCT-104 · Balance varying dimensions

`posting` · trigger `called-by:make_gl_entries` · applies to Accounting Dimension, Accounting Dimension Detail · confidence high

For a nonempty noncancellation batch select enabled dimensions flagged for automatic balancing for the first row's company and having more than one distinct value across rows, counting missing values. If none qualify leave the batch unchanged. Otherwise append a copy of every original row per qualifying dimension using its offsetting account and currency. Swap debit and credit and divide each by the qualifying count, using company amounts also for account currency and independently splitting transaction amounts without explicit rounding. Clear party, party type and both against voucher references and identify the dimension in remarks.

**Conditions**

- If none qualify leave the batch unchanged.
- Swap debit and credit and divide each by the qualifying count, using company amounts also for account currency and independently splitting transaction amounts without explicit rounding.

**Steps**

1. For a nonempty noncancellation batch select enabled dimensions flagged for automatic balancing for the first row's company and having more than one distinct value across rows, counting missing values.
2. If none qualify leave the batch unchanged.
3. Otherwise append a copy of every original row per qualifying dimension using its offsetting account and currency.
4. Swap debit and credit and divide each by the qualifying count, using company amounts also for account currency and independently splitting transaction amounts without explicit rounding.
5. Clear party, party type and both against voucher references and identify the dimension in remarks.

**Settings**

- Accounting Dimension Detail `automatically_post_balancing_accounting_entry` opts a company in.

**Edge cases**

- Otherwise append a copy of every original row per qualifying dimension using its offsetting account and currency.

**Formula**

Offset debit equals source credit divided by qualifying count and offset credit equals source debit divided by that count.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Dimension offset account for source credits | Dimension offset account for source debits | Equal opposite shares in company and transaction currencies | Cancellation invokes batch reversal instead of generating offsets. |

**Evidence** [accounting_dimension_detail.py L18–27](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_detail/accounting_dimension_detail.py#L18-L27) `<module>`; [general_ledger.py L38–49](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L38-L49) `make_gl_entries`; [general_ledger.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L69-L70) `make_gl_entries`; [general_ledger.py L73–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L73-L110) `make_acc_dimensions_offsetting_entry`; [general_ledger.py L113–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L113-L138) `get_accounting_dimensions_for_offsetting_entry`

---

<a id="e-acc-struct-105"></a>

### E-ACC-STRUCT-105 · Populate dimension forms

`defaulting` · trigger `client` · applies to Accounting Dimension · confidence high

Exclude core types, Accounting Dimension, Project, Cost Center, Accounting Dimension Detail, Company, child tables and singletons from reference choices. Set label from reference selection and flag an already registered reference. Lowercase labels and replace spaces and hyphens with underscores for the field name. Copy the reference onto added detail rows and restrict offset accounts to company Asset or Liability ledgers.

**Steps**

1. Exclude core types, Accounting Dimension, Project, Cost Center, Accounting Dimension Detail, Company, child tables and singletons from reference choices.
2. Set label from reference selection and flag an already registered reference.
3. Lowercase labels and replace spaces and hyphens with underscores for the field name.
4. Copy the reference onto added detail rows and restrict offset accounts to company Asset or Liability ledgers.

**Evidence** [accounting_dimension.js L4–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.js#L4-L34) `<module>`; [accounting_dimension.js L62–91](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.js#L62-L91) `<module>`

---

<a id="e-acc-struct-106"></a>

### E-ACC-STRUCT-106 · Switch an existing dimension

`state` · trigger `client` · applies to Accounting Dimension · confidence high

Only saved dimensions offer reference list navigation and an enable or disable button. Subtract the disabled flag from 1 and call `disable_dimension` with the updated form. Save and announce the new state in the callback.

**Conditions**

- Only saved dimensions offer reference list navigation and an enable or disable button.

**Steps**

1. Only saved dimensions offer reference list navigation and an enable or disable button.
2. Subtract the disabled flag from 1 and call `disable_dimension` with the updated form.
3. Save and announce the new state in the callback.

**Formula**

New disabled value equals 1 minus the current flag.

**Evidence** [accounting_dimension.js L36–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.js#L36-L59) `<module>`

---

<a id="e-acc-struct-107"></a>

### E-ACC-STRUCT-107 · Clear unused restrictions

`defaulting` · trigger `before_save` · applies to Accounting Dimension Filter, Allowed Dimension · confidence high

When `apply_restriction_on_values` is off, set `allow_or_restrict` to Restrict and empty the dimension rows. Otherwise preserve both fields.

**Conditions**

- When `apply_restriction_on_values` is off, set `allow_or_restrict` to Restrict and empty the dimension rows.

**Edge cases**

- Otherwise preserve both fields.

**Evidence** [accounting_dimension_filter.py L32–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L32-L36) `AccountingDimensionFilter.before_save`

---

<a id="e-acc-struct-108"></a>

### E-ACC-STRUCT-108 · Prevent overlapping account filters

`validation` · trigger `validate` · applies to Accounting Dimension Filter, Allowed Dimension · confidence high

Use the configured dimension field name or scrub the selected reference if lookup is empty. Compare every account with those of other filters for this reference, including disabled filters and all companies. This query does not compare rows within the current document.

**Conditions**

- Use the configured dimension field name or scrub the selected reference if lookup is empty.
- Another filter for the same reference already lists the account.

**Steps**

1. Use the configured dimension field name or scrub the selected reference if lookup is empty.
2. Compare every account with those of other filters for this reference, including disabled filters and all companies.
3. This query does not compare rows within the current document.

**Refused when**

- A previously assigned account stops the save with the row, account and dimension.

**Evidence** [accounting_dimension_filter.py L38–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L38-L43) `AccountingDimensionFilter.validate`; [accounting_dimension_filter.py L45–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L45-L68) `AccountingDimensionFilter.validate_applicable_accounts`

---

<a id="e-acc-struct-109"></a>

### E-ACC-STRUCT-109 · Build account restrictions

`integration` · trigger `called-by:get_dimension_filter_map` · applies to Accounting Dimension Filter, Allowed Dimension · confidence high

Join enabled filters to applicable accounts and left join values so accounts with no values survive. Group by field name and account. Keep mandatory and mode from the first occurrence, appending every truthy dimension value without deduplicating.

**Conditions**

- Keep mandatory and mode from the first occurrence, appending every truthy dimension value without deduplicating.

**Steps**

1. Join enabled filters to applicable accounts and left join values so accounts with no values survive.
2. Group by field name and account.
3. Keep mandatory and mode from the first occurrence, appending every truthy dimension value without deduplicating.

**Evidence** [accounting_dimension_filter.py L71–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L71-L99) `get_dimension_filter_map`; [accounting_dimension_filter.py L109–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L109-L115) `build_map`

**Tests cited** `TestAccountingDimensionFilter.test_allowed_dimension_validation`, `TestAccountingDimensionFilter.test_mandatory_dimension_validation`

---

<a id="e-acc-struct-110"></a>

### E-ACC-STRUCT-110 · Apply restrictions at posting

`validation` · trigger `called-by:validate_allowed_dimensions` · applies to Accounting Dimension Filter, Allowed Dimension · confidence high

Only test entries whose account matches the rule. Resolve the translated ledger field label or expand the field name if metadata is missing. Test mandatory presence first. For a supplied value, Allow requires membership and every other mode forbids membership. Optional blanks pass.

**Conditions**

- Only test entries whose account matches the rule.
- Resolve the translated ledger field label or expand the field name if metadata is missing.
- For a supplied value, Allow requires membership and every other mode forbids membership.

**Steps**

1. Only test entries whose account matches the rule.
2. Resolve the translated ledger field label or expand the field name if metadata is missing.
3. Test mandatory presence first.
4. For a supplied value, Allow requires membership and every other mode forbids membership.
5. Optional blanks pass.

**Refused when**

- A missing mandatory dimension identifies the required label and account.
- An unlisted supplied value in Allow mode is rejected with value, label and account.
- A listed supplied value outside Allow mode is rejected with value, label and account.

**Evidence** [accounting_dimension_filter.py L102–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L102-L106) `get_dimension_label`; [general_ledger.py L914–949](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L914-L949) `validate_allowed_dimensions`

**Tests cited** `TestAccountingDimensionFilter.test_allowed_dimension_validation`, `TestAccountingDimensionFilter.test_mandatory_dimension_validation`, `TestAccountingDimensionFilter.test_mandatory_dimension_message_uses_translated_label`, `TestAccountingDimensionFilter.test_invalid_dimension_message_uses_translated_label`, `TestAccountingDimensionFilter.test_message_names_dimension_whose_field_is_missing`

---

<a id="e-acc-struct-111"></a>

### E-ACC-STRUCT-111 · Filter accounts and dimension values

`defaulting` · trigger `client` · applies to Accounting Dimension Filter, Allowed Dimension · confidence high

Restrict accounts to the form company. On load and reference change restrict dimension values to nongroups for trees with `is_group` and to this company when the type has a company field. Reference changes replace the table with one row and relabel the value column. New rows inherit the dimension. Turning off restrictions clears values and selects Restrict.

**Conditions**

- On load and reference change restrict dimension values to nongroups for trees with `is_group` and to this company when the type has a company field.

**Steps**

1. Restrict accounts to the form company.
2. On load and reference change restrict dimension values to nongroups for trees with `is_group` and to this company when the type has a company field.
3. Reference changes replace the table with one row and relabel the value column.
4. New rows inherit the dimension.
5. Turning off restrictions clears values and selects Restrict.

**Evidence** [accounting_dimension_filter.js L4–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.js#L4-L84) `<module>`

---

<a id="e-acc-struct-112"></a>

### E-ACC-STRUCT-112 · Limit period dates

`validation` · trigger `validate` · applies to Accounting Period · confidence high

Validate dates before overlap even on disabled records. Require the start on or before the end and the end no later than today. Same-day periods are allowed.

**Conditions**

- Validate dates before overlap even on disabled records.
- Require the start on or before the end and the end no later than today.

**Steps**

1. Validate dates before overlap even on disabled records.
2. Require the start on or before the end and the end no later than today.
3. Same-day periods are allowed.

**Refused when**

- A reversed interval is refused as starting too late.
- A future end is refused with the offending date.

**Evidence** [accounting_period.py L39–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_period/accounting_period.py#L39-L41) `AccountingPeriod.validate`; [accounting_period.py L43–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_period/accounting_period.py#L43-L52) `AccountingPeriod.validate_dates`

---

<a id="e-acc-struct-113"></a>

### E-ACC-STRUCT-113 · Name a company period

`naming` · trigger `autoname` · applies to Accounting Period · confidence high

Join `period_name` and the cached company abbreviation with a space, hyphen and space in that order.

**Evidence** [accounting_period.py L57–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_period/accounting_period.py#L57-L59) `AccountingPeriod.autoname`

---

<a id="e-acc-struct-114"></a>

### E-ACC-STRUCT-114 · Prevent overlapping closures

`validation` · trigger `validate` · applies to Accounting Period · confidence high

Skip disabled proposals. For other records find another enabled period of the same company starting on or before the proposed end and ending on or after the proposed start. Shared endpoints count as overlap.

**Conditions**

- Skip disabled proposals.
- For other records find another enabled period of the same company starting on or before the proposed end and ending on or after the proposed start.

**Steps**

1. Skip disabled proposals.
2. For other records find another enabled period of the same company starting on or before the proposed end and ending on or after the proposed start.
3. Shared endpoints count as overlap.

**Refused when**

- A match raises `OverlapError` naming the first conflicting period.

**Evidence** [accounting_period.py L61–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_period/accounting_period.py#L61-L83) `AccountingPeriod.validate_overlap`

**Tests cited** `TestAccountingPeriod.test_overlap`

---

<a id="e-acc-struct-115"></a>

### E-ACC-STRUCT-115 · Initialize closed types

`defaulting` · trigger `api:erpnext.accounts.doctype.accounting_period.accounting_period.AccountingPeriod.get_doctypes_for_closing` · applies to Accounting Period, Closed Document · confidence medium

Return every `period_closing_doctypes` hook entry as a document type marked closed. Before insertion, attempt to append these defaults only when `closed_documents` is empty. Leave partially filled lists unchanged.

**Conditions**

- Before insertion, attempt to append these defaults only when `closed_documents` is empty.

**Steps**

1. Return every `period_closing_doctypes` hook entry as a document type marked closed.
2. Before insertion, attempt to append these defaults only when `closed_documents` is empty.
3. Leave partially filled lists unchanged.

**Porting notes**

- The producer constructs plain mappings but the bootstrap consumer reads attributes.
- The ordinary browser flow supplies the table before insertion. The server-only empty case is not demonstrated by the period tests.

**Open questions**

- Does inserting with an empty table encounter an attribute error in this runtime?

**Evidence** [accounting_period.py L85–95](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_period/accounting_period.py#L85-L95) `AccountingPeriod.get_doctypes_for_closing`; [accounting_period.py L54–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_period/accounting_period.py#L54-L55) `AccountingPeriod.before_insert`; [accounting_period.py L97–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_period/accounting_period.py#L97-L106) `AccountingPeriod.bootstrap_doctypes_for_closing`

---

<a id="e-acc-struct-116"></a>

### E-ACC-STRUCT-116 · Select the transaction date

`validation` · trigger `validate` · applies to Accounting Period, all hooked transactions · confidence high

The validate hook covers Sales Invoice, Purchase Invoice, Journal Entry, Bank Clearance, Stock Entry, Dunning, Invoice Discounting, Payment Entry, Period Closing Voucher, Process Deferred Accounting, Asset, Asset Capitalization, Asset Repair, Delivery Note, Landed Cost Voucher, Purchase Receipt, Stock Reconciliation, Subcontracting Receipt. Skip Bank Clearance and Asset records classified as Existing Asset. Use `available_for_use_date` for other assets, `completion_date` for Asset Repair and `period_end_date` for Period Closing Voucher. Otherwise use `posting_date`.

**Conditions**

- Skip Bank Clearance and Asset records classified as Existing Asset.

**Steps**

1. The validate hook covers Sales Invoice, Purchase Invoice, Journal Entry, Bank Clearance, Stock Entry, Dunning, Invoice Discounting, Payment Entry, Period Closing Voucher, Process Deferred Accounting, Asset, Asset Capitalization, Asset Repair, Delivery Note, Landed Cost Voucher, Purchase Receipt, Stock Reconciliation, Subcontracting Receipt.
2. Skip Bank Clearance and Asset records classified as Existing Asset.
3. Use `available_for_use_date` for other assets, `completion_date` for Asset Repair and `period_end_date` for Period Closing Voucher.
4. Otherwise use `posting_date`.

**Edge cases**

- Otherwise use `posting_date`.

**Evidence** [accounting_period.py L109–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_period/accounting_period.py#L109-L122) `validate_accounting_period_on_doc_save`; [hooks.py L406–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L406-L425) `<module>`; [hooks.py L437–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L437-L439) `<module>`

---

<a id="e-acc-struct-117"></a>

### E-ACC-STRUCT-117 · Enforce a closed transaction type

`validation` · trigger `validate` · applies to Accounting Period, Closed Document · confidence high

Join enabled company periods to closed child rows for this document type containing the selected date inclusively. If any match, use only the first period. Allow a holder of its populated `exempted_role` through. Without a match there is no block.

**Conditions**

- If any match, use only the first period.
- Without a match there is no block.

**Steps**

1. Join enabled company periods to closed child rows for this document type containing the selected date inclusively.
2. If any match, use only the first period.
3. Allow a holder of its populated `exempted_role` through.
4. Without a match there is no block.

**Settings**

- Accounting Period `exempted_role` permits an exception.

**Refused when**

- A nonexempt transaction in a matching period raises `ClosedAccountingPeriod` with the type and period name.

**Edge cases**

- Without a match there is no block.

**Evidence** [accounting_period.py L124–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_period/accounting_period.py#L124-L153) `validate_accounting_period_on_doc_save`

**Tests cited** `TestAccountingPeriod.test_accounting_period`, `TestAccountingPeriod.test_accounting_period_exempted_role`

---

<a id="e-acc-struct-118"></a>

### E-ACC-STRUCT-118 · Check a ledger batch

`validation` · trigger `called-by:validate_accounting_period` · applies to Accounting Period, Closed Document · confidence high

Match the first ledger row's company, voucher type and posting date to enabled periods and closed types using inclusive bounds. An authorized user matching the first result's populated exemption passes. No matches also pass.

**Conditions**

- The first row matches a closed type and enabled company period and the caller lacks the applicable exemption.

**Steps**

1. Match the first ledger row's company, voucher type and posting date to enabled periods and closed types using inclusive bounds.
2. An authorized user matching the first result's populated exemption passes.
3. No matches also pass.

**Refused when**

- An unexempted match refuses accounting entries and identifies the closed period.

**Evidence** [accounting_period.py L30–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_period/accounting_period.py#L30-L36) `<module>`; [general_ledger.py L160–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L160-L192) `validate_accounting_period`

**Tests cited** `TestAccountingPeriod.test_accounting_period_exempted_role`

---

<a id="e-acc-struct-119"></a>

### E-ACC-STRUCT-119 · Populate the period form

`defaulting` · trigger `client` · applies to Accounting Period · confidence high

On load request defaults only for an empty table or a single row with undefined document type. When a result arrives replace the rows with its types and closed flags. Use the closing type query for subsequent choices.

**Conditions**

- On load request defaults only for an empty table or a single row with undefined document type.
- When a result arrives replace the rows with its types and closed flags.

**Steps**

1. On load request defaults only for an empty table or a single row with undefined document type.
2. When a result arrives replace the rows with its types and closed flags.
3. Use the closing type query for subsequent choices.

**Evidence** [accounting_period.js L4–34](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_period/accounting_period.js#L4-L34) `<module>`

---

<a id="e-acc-struct-120"></a>

### E-ACC-STRUCT-120 · Keep tax sources exclusive

`validation` · trigger `validate` · applies to Accounts Settings · confidence high

Before updating defaults reject simultaneous automatic item tax and taxes and charges template selection. If `add_taxes_from_item_tax_template` or `enable_common_party_accounting` changed, write each changed value to its same-named database default with fallback 0 and mark caches for clearing.

**Conditions**

- Before updating defaults reject simultaneous automatic item tax and taxes and charges template selection.
- If `add_taxes_from_item_tax_template` or `enable_common_party_accounting` changed, write each changed value to its same-named database default with fallback 0 and mark caches for clearing.

**Settings**

- Accounts Settings `add_taxes_from_item_tax_template` excludes `add_taxes_from_taxes_and_charges_template`.
- Accounts Settings `enable_common_party_accounting` updates the shared default.

**Refused when**

- Selecting both automatic tax sources blocks saving and identifies the incompatible settings.

**Evidence** [accounts_settings.py L119–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L119-L135) `AccountsSettings.validate`; [accounts_settings.py L200–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.py#L200-L208) `AccountsSettings.validate_auto_tax_settings`

---
