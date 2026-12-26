---
title: "E-ACC-GL: rules 001 to 120"
description: "Rule catalogue for General ledger, payment ledger, party and deferred accounting, part 1 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 4 for [General ledger, payment ledger, party and deferred accounting](/kb/accounting/e-acc-gl/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-gl-001"></a>

### E-ACC-GL-001 · General ledger record

`data-model` · trigger `called-by:DocType` · applies to GL Entry · confidence high

Each standalone, non-submittable row links an account and company to a posting date, transaction date, due date and fiscal year. The party, voucher and opposing voucher use their respective type links to resolve dynamic identifiers. Store opposing text, voucher subtype, read-only voucher detail, cost center, project, finance book and non-copying remarks. Opening and advance indicators offer No then Yes, and `is_cancelled` starts unchecked. There are no required fields or conditional display or requirement expressions in this schema. The controller sets `exclude_from_linked_with`.

**Evidence** [gl_entry.json L1–145](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.json#L1-L145) `<module>`; [gl_entry.json L146–284](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.json#L146-L284) `<module>`; [gl_entry.json L285–410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.json#L285-L410) `<module>`; [gl_entry.py L25–25](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L25-L25) `<module>`

**Audit** round 2: incomplete

---

<a id="e-acc-gl-002"></a>

### E-ACC-GL-002 · Currency families

`data-model` · trigger `called-by:DocType` · applies to GL Entry · confidence high

The debit and credit pairs use company default currency, account currency, transaction currency and company reporting currency respectively. The transaction and reporting exchange rates each have precision 9.

**Evidence** [gl_entry.json L125–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.json#L125-L155) `<module>`; [gl_entry.json L263–305](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.json#L263-L305) `<module>`; [gl_entry.json L349–370](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.json#L349-L370) `<module>`; [gl_entry.py L28–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L28-L71) `<module>`

---

<a id="e-acc-gl-003"></a>

### E-ACC-GL-003 · General ledger access

`permission` · trigger `called-by:DocType` · applies to GL Entry · confidence high

Accounts User and Accounts Manager may read, report, export, print and email GL Entry rows. Auditor may read, report and export only. No listed role receives create, edit or delete rights. Searches use voucher number, account, posting date and against voucher, with newest creation first.

**Evidence** [gl_entry.json L375–410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.json#L375-L410) `<module>`; [gl_entry.py L28–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L28-L71) `<module>`

---

<a id="e-acc-gl-004"></a>

### E-ACC-GL-004 · Contention-free names

`naming` · trigger `autoname` · applies to GL Entry · confidence high

The default metadata requests hash naming. If metadata selects any other method, the controller explicitly assigns a hash name instead. This avoids serializing inserts on a shared series counter.

**Conditions**

- The explicit assignment runs only when metadata differs from hash.

**Evidence** [gl_entry.py L73–76](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L73-L76) `GLEntry.autoname`; [gl_entry.json L1–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.json#L1-L8) `<module>`

**Audit** round 2: faithful

---

<a id="e-acc-gl-005"></a>

### E-ACC-GL-005 · General ledger form

`integration` · trigger `client` · applies to GL Entry · confidence high

Whenever the GL Entry form refreshes, the browser hides the secondary page button. The script supplies no additional field calculations or checks.

**Evidence** [gl_entry.js L1–8](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.js#L1-L8) `<module>`

---

<a id="e-acc-gl-006"></a>

### E-ACC-GL-006 · GL lookup indexes

`data-model` · trigger `on_doctype_update` · applies to GL Entry · confidence high

Schema updates index voucher type followed by number, posting date followed by company, and party type followed by party.

**Evidence** [gl_entry.py L460–463](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L460-L463) `on_doctype_update`

---

<a id="e-acc-gl-007"></a>

### E-ACC-GL-007 · Settlement record

`data-model` · trigger `called-by:DocType` · applies to Payment Ledger Entry · confidence high

This standalone, renameable, non-submittable row has no explicit autoname, required or conditional fields. It stores posting and due dates, company, account, Receivable or Payable classification, cost center, finance book, project, voucher detail and remarks. Party and both voucher numbers resolve dynamically through separate type links. Store the signed amount in company default currency and `amount_in_account_currency` in account currency. The exclusion flag `delinked` defaults off.

**Edge cases**

- The project link exists outside the declared field order.

**Evidence** [payment_ledger_entry.json L1–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.json#L1-L125) `<module>`; [payment_ledger_entry.json L126–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.json#L126-L207) `<module>`; [payment_ledger_entry.py L24–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L24-L53) `<module>`

---

<a id="e-acc-gl-008"></a>

### E-ACC-GL-008 · Settlement access

`permission` · trigger `called-by:DocType` · applies to Payment Ledger Entry · confidence high

Accounts Manager, Accounts User and Auditor each have read, share, report, export, print and email access to Payment Ledger Entry. None has create, edit or delete permission in this definition. Search by source or opposing voucher number and sort by creation descending.

**Evidence** [payment_ledger_entry.json L170–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.json#L170-L207) `<module>`; [payment_ledger_entry.py L24–53](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L24-L53) `<module>`

---

<a id="e-acc-gl-009"></a>

### E-ACC-GL-009 · Settlement form

`integration` · trigger `client` · applies to Payment Ledger Entry · confidence high

The browser registers the Payment Ledger Entry form with no active event handlers. It supplies no defaults, filters, calculations or validation.

**Evidence** [payment_ledger_entry.js L1–7](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.js#L1-L7) `<module>`

---

<a id="e-acc-gl-010"></a>

### E-ACC-GL-010 · Settlement lookup indexes

`data-model` · trigger `on_doctype_update` · applies to Payment Ledger Entry · confidence high

Schema updates create separate composite indexes for opposing and originating vouchers, each with number before type.

**Evidence** [payment_ledger_entry.py L181–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L181-L183) `on_doctype_update`

---

<a id="e-acc-gl-011"></a>

### E-ACC-GL-011 · Validation order and fiscal year

`defaulting` · trigger `validate` · applies to GL Entry · confidence high

The controller suppresses submit comments and fills only a missing fiscal year from the first result for posting date and company. It checks the profit and loss cost center even on reposts. Ordinary vouchers then pass mandatory, cost center, opening, party and currency checks in that order. Reporting conversion runs last even for closing vouchers and reposts.

**Conditions**

- The middle checks require a false `from_repost` flag and a voucher other than Period Closing Voucher.

**Steps**

1. Resolve the fiscal year before cost center checks.
2. Run the applicable row checks before reporting conversion.

**Evidence** [gl_entry.py L78–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L78-L90) `GLEntry.validate`; [gl_entry.py L318–320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L318-L320) `GLEntry.validate_and_set_fiscal_year`

---

<a id="e-acc-gl-012"></a>

### E-ACC-GL-012 · Income and expense cost center

`validation` · trigger `validate` · applies to GL Entry · confidence high

A Profit and Loss account requires a cost center unless the voucher is a Period Closing Voucher. A populated center passes this presence check without a lookup. Neither cancellation nor reposting creates another exemption.

**Conditions**

- The center is absent, the voucher is not a closing voucher and the account report type is Profit and Loss.

**Refused when**

- A missing center stops posting and directs the user to assign one on the voucher or configure a company default.

**Evidence** [gl_entry.py L166–181](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L166-L181) `GLEntry.pl_must_have_cost_center`

---

<a id="e-acc-gl-013"></a>

### E-ACC-GL-013 · Required posting keys

`validation` · trigger `validate` · applies to GL Entry · confidence high

The validator checks account, voucher type, voucher number and company in that order, including on cancelled entries. All must have truthy values.

**Conditions**

- The entry is neither a repost nor a Period Closing Voucher.

**Refused when**

- The first missing value stops validation and the field label identifies what must be supplied.

**Evidence** [gl_entry.py L127–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L127-L131) `GLEntry.check_mandatory`; [gl_entry.py L78–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L78-L88) `GLEntry.validate`

---

<a id="e-acc-gl-014"></a>

### E-ACC-GL-014 · Required settlement party

`validation` · trigger `validate` · applies to GL Entry · confidence high

A live receivable or payable row needs both party type and party unless the request sets `party_not_required`. Missing either part subjects the row to the same check. Other account types bypass this requirement.

**Conditions**

- The entry is neither a repost nor a Period Closing Voucher.
- The entry is not cancelled, at least one part is absent and `party_not_required` is false.

**Refused when**

- A receivable with an incomplete party is rejected with a request for a customer on that voucher and account.
- A payable with an incomplete party is rejected with a request for a supplier on that voucher and account.

**Evidence** [gl_entry.py L133–148](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L133-L148) `GLEntry.check_mandatory`; [gl_entry.py L78–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L78-L88) `GLEntry.validate`

---

<a id="e-acc-gl-015"></a>

### E-ACC-GL-015 · Nonzero side

`validation` · trigger `validate` · applies to GL Entry · confidence high

The validator uses each side’s own field precision when testing its value. Either nonzero result suffices, even if negative. Only a Journal Entry classified as Exchange Gain Or Loss can pass with both zero. Test the rounded debit first and evaluate credit only if it is zero. These checks do not overwrite either amount. Rounding follows [E-ACC-GL-298](/kb/rules/e-acc-gl-3/#e-acc-gl-298) through [E-ACC-GL-302](/kb/rules/e-acc-gl-3/#e-acc-gl-302).

**Conditions**

- The entry is neither a repost nor a Period Closing Voucher.
- Both sides round to zero and the voucher is not an exchange gain or loss journal.

**Refused when**

- A zero pair stops posting and identifies the voucher and account needing a monetary side.

**Evidence** [gl_entry.py L150–164](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L150-L164) `GLEntry.check_mandatory`; [gl_entry.py L78–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L78-L88) `GLEntry.validate`

---

<a id="e-acc-gl-016"></a>

### E-ACC-GL-016 · Center ownership

`validation` · trigger `validate` · applies to GL Entry · confidence high

When a cost center is supplied on an uncancelled row, its cached company must match the entry. Rows without a center bypass the ownership check.

**Conditions**

- The entry is neither a repost nor a Period Closing Voucher.
- The center is present and the row is not cancelled.

**Refused when**

- A different company blocks posting and identifies the incompatible center and company.

**Evidence** [gl_entry.py L251–263](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L251-L263) `GLEntry.validate_cost_center`; [gl_entry.py L78–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L78-L88) `GLEntry.validate`

---

<a id="e-acc-gl-017"></a>

### E-ACC-GL-017 · Center leaf

`validation` · trigger `validate` · applies to GL Entry · confidence high

A supplied cost center must be a leaf for a live transaction. Cancelled rows and absent centers skip this test.

**Conditions**

- The entry is neither a repost nor a Period Closing Voucher.
- A center exists, cancellation is false and the cached group flag is true.

**Refused when**

- A group center stops posting and the error identifies the voucher and unusable group.

**Evidence** [gl_entry.py L251–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L251-L255) `GLEntry.validate_cost_center`; [gl_entry.py L264–269](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L264-L269) `GLEntry.validate_cost_center`; [gl_entry.py L78–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L78-L88) `GLEntry.validate`

---

<a id="e-acc-gl-018"></a>

### E-ACC-GL-018 · Opening restriction

`validation` · trigger `validate` · applies to GL Entry · confidence high

An opening row marked Yes cannot use a Profit and Loss account. Cancelled rows and other opening indicator values bypass this test.

**Conditions**

- The entry is neither a repost nor a Period Closing Voucher.
- The row is uncancelled, `is_opening` equals Yes and the report type is Profit and Loss.

**Refused when**

- An opening profit or loss row is refused with the voucher and disallowed account.

**Evidence** [gl_entry.py L213–223](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L213-L223) `GLEntry.check_pl_account`; [gl_entry.py L78–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L78-L88) `GLEntry.validate`

---

<a id="e-acc-gl-019"></a>

### E-ACC-GL-019 · Party validation order

`validation` · trigger `validate` · applies to GL Entry · confidence high

The entry checks the party for freeze or disablement before testing account and party type compatibility. Both helpers are invoked even with incomplete party details. The request bypass applies to the freeze and disablement helper only. For a live row the registry check excludes reversals but account eligibility still applies to complete party pairs under [E-ACC-GL-169](/kb/rules/e-acc-gl-2/#e-acc-gl-169) and [E-ACC-GL-170](/kb/rules/e-acc-gl-2/#e-acc-gl-170).

**Conditions**

- The entry is neither a repost nor a Period Closing Voucher.
- Registry rejection requires a populated type. The account restriction requires a complete pair and a populated classification.

**Refused when**

- An unknown type stops validation and identifies the unregistered value.
- The user is told that the account cannot take party data and is directed toward receivable or payable accounts, although Equity also passes.

**Evidence** [gl_entry.py L271–273](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L271-L273) `GLEntry.validate_party`; [gl_entry.py L78–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L78-L88) `GLEntry.validate`; [party.py L953–955](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L953-L955) `validate_party_frozen_disabled`; [party.py L974–983](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L974-L983) `validate_account_party_type`; [party.py L985–992](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L985-L992) `validate_account_party_type`

**Tests cited** `TestGLEntry.test_unregistered_party_type_is_rejected_without_a_party`, `TestGLEntry.test_unregistered_party_type_on_untyped_account_is_rejected`, `TestGLEntry.test_validate_account_party_type`, `TestGLEntry.test_validate_account_party_type_shareholder`

---

<a id="e-acc-gl-020"></a>

### E-ACC-GL-020 · Account currency

`defaulting` · trigger `validate` · applies to GL Entry · confidence high

For a live row, resolve the account currency from local cache, falling back to the account company's default. Fill a missing row currency with that result or the posting company's currency. Enforce equality with the resolved account currency. Only if both party fields are supplied does the validator then check historical party currency. A truthy live submitted GL currency for this company and party must agree with the selected currency. Use one match without ordering and retry null cache results.

**Conditions**

- The entry is neither a repost nor a Period Closing Voucher.
- The row is not cancelled. Historical validation also requires party and party type.
- A historical comparison needs a populated historical currency.

**Refused when**

- A different currency stops posting and reports the permitted currency for this account and voucher.
- A mismatch blocks use and asks for a receivable or payable account in the party's historical currency.

**Evidence** [gl_entry.py L275–294](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L275-L294) `GLEntry.validate_currency`; [account.py L595–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/account/account.py#L595-L609) `get_account_currency`; [gl_entry.py L78–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L78-L88) `GLEntry.validate`; [party.py L621–642](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L621-L642) `get_party_gle_currency`; [party.py L669–687](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L669-L687) `validate_party_gle_currency`

**Audit** round 2: incomplete

---

<a id="e-acc-gl-021"></a>

### E-ACC-GL-021 · Reporting conversion

`calculation` · trigger `validate` · applies to GL Entry · confidence high

If the company has no reporting currency, the row remains unchanged. Otherwise obtain the rate from company default currency into reporting currency on transaction date, falling back to posting date. Save the rate and multiply each company amount by it, converting to float without specifying rounding precision. A falsy rate stops validation before either multiplication. Reposts and closing vouchers also run this conversion. The lookup order is specified in [E-ACC-GL-305](/kb/rules/e-acc-gl-3/#e-acc-gl-305) through [E-ACC-GL-308](/kb/rules/e-acc-gl-3/#e-acc-gl-308).

**Conditions**

- The company has a reporting currency.

**Settings**

- Company `reporting_currency` enables the conversion.

**Refused when**

- A missing or zero rate blocks posting and requests a manual exchange record for the currency pair and date.

**Porting notes**

- Exchange-rate resolution follows [E-ACC-GL-305](/kb/rules/e-acc-gl-3/#e-acc-gl-305) through [E-ACC-GL-308](/kb/rules/e-acc-gl-3/#e-acc-gl-308).

**Formula**

Reporting debit = debit × `reporting_currency_exchange_rate`. Reporting credit = credit × `reporting_currency_exchange_rate`.

**Evidence** [gl_entry.py L296–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L296-L316) `GLEntry.set_amount_in_reporting_currency`; [gl_entry.py L78–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L78-L90) `GLEntry.validate`

**Tests cited** `TestGLEntry.test_no_reporting_currency_conversion_without_reporting_currency`

---

<a id="e-acc-gl-022"></a>

### E-ACC-GL-022 · Individual cancellation

`validation` · trigger `on_cancel` · applies to GL Entry · confidence high

Direct cancellation of a single GL Entry always fails. The user must cancel the transaction that generated it.

**Refused when**

- Every individual cancellation is refused with directions to cancel the parent transaction.

**Evidence** [gl_entry.py L322–325](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L322-L325) `GLEntry.on_cancel`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-023"></a>

### E-ACC-GL-023 · Update sequence

`state` · trigger `on_update` · applies to GL Entry · confidence high

For ordinary updates the controller checks account details, mandatory dimensions, balance sign and account freeze in that order. Exchange gain or loss journals then exit. For accounts other than Receivable and Payable it recalculates the named opposing Journal Entry, Sales Invoice, Purchase Invoice or Fees only when outstanding updates are requested and depreciation is not being reversed.

**Conditions**

- The voucher is not a Period Closing Voucher and `from_repost` is false.
- Outstanding refresh also requires a nonexchange voucher, a nonsettlement account, a supported `against_voucher_type`, a populated `against_voucher`, `update_outstanding` equal to Yes and a false `is_reverse_depr_entry`.

**Steps**

1. Pass the advance adjustment flag through the account, balance and freeze checks.
2. Pass account and both party fields into the eligible outstanding calculation.

**Evidence** [gl_entry.py L92–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L92-L125) `GLEntry.on_update`

**Audit** round 2: faithful

---

<a id="e-acc-gl-024"></a>

### E-ACC-GL-024 · Settlement company

`validation` · trigger `validate` · applies to Payment Ledger Entry · confidence high

Validation always compares the account company's cached identity to the company on the settlement row. There is no repost or delinking exception here.

**Refused when**

- A mismatch refuses the row and identifies the account and expected company.

**Evidence** [payment_ledger_entry.py L55–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L55-L62) `PaymentLedgerEntry.validate_account`; [payment_ledger_entry.py L157–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L157-L158) `PaymentLedgerEntry.validate`

---

<a id="e-acc-gl-025"></a>

### E-ACC-GL-025 · Settlement classification

`validation` · trigger `validate` · applies to Payment Ledger Entry · confidence high

The account type recorded on a payment ledger row must equal the cached type of its account. Validation does not infer or replace a missing type.

**Refused when**

- An unequal type stops validation and reports that the account cannot be used as the specified type.

**Evidence** [payment_ledger_entry.py L55–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L55-L59) `PaymentLedgerEntry.validate_account`; [payment_ledger_entry.py L63–64](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L63-L64) `PaymentLedgerEntry.validate_account`; [payment_ledger_entry.py L157–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L157-L158) `PaymentLedgerEntry.validate`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-026"></a>

### E-ACC-GL-026 · Settlement update order

`state` · trigger `on_update` · applies to Payment Ledger Entry · confidence high

Reposts skip the update checks. Otherwise check the account freeze first, including on delinked rows. Only linked rows then undergo account detail checks, company dimension requirements, account dimension filters and the balance sign check in sequence. The freeze and sign checks receive the advance adjustment flag.

**Conditions**

- The `from_repost` flag is false. The checks after freeze additionally require a false `delinked` flag.

**Evidence** [payment_ledger_entry.py L160–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L160-L168) `PaymentLedgerEntry.on_update`

---

<a id="e-acc-gl-027"></a>

### E-ACC-GL-027 · Refresh from settlement

`state` · trigger `on_update` · applies to Payment Ledger Entry · confidence high

A payment ledger update asks for recomputation of the opposing Sales Invoice, Purchase Invoice or Fees using its type, number, account and party pair. This runs independently of the repost and delinking checks. Other targets receive no refresh. The downstream helper returns without a balance change if the number or either party field is missing. No matching result leaves the target untouched. This call does not request schedule changes.

**Conditions**

- The target belongs to `OUTSTANDING_DOCTYPES`, `update_outstanding` is Yes and `is_reverse_depr_entry` is false.
- A resulting invoice or fee lookup also needs the number and both party fields.

**Evidence** [payment_ledger_entry.py L170–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L170-L178) `PaymentLedgerEntry.on_update`; [utils.py L61–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L61-L62) `<module>`; [utils.py L2324–2342](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2324-L2342) `update_voucher_outstanding`; [utils.py L2319–2321](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2319-L2321) `update_voucher_outstanding`; [utils.py L2344–2349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2344-L2349) `update_voucher_outstanding`; [utils.py L2367–2372](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2367-L2372) `update_voucher_outstanding`

**Tests cited** `TestPaymentLedgerEntry.test_payment_against_invoice`, `TestPaymentLedgerEntry.test_partial_payment_against_invoice`

---

<a id="e-acc-gl-028"></a>

### E-ACC-GL-028 · Group account exclusion

`validation` · trigger `on_update` · applies to GL Entry · confidence high

The controller looks up the cached account before accepting the row. An account with `is_group` equal to 1 cannot receive postings.

**Conditions**

- The update is neither a repost nor a Period Closing Voucher.

**Refused when**

- A group account stops the update and the voucher error identifies the group used.

**Evidence** [gl_entry.py L225–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L225-L231) `GLEntry.validate_account_details`; [gl_entry.py L232–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L232-L237) `GLEntry.validate_account_details`; [gl_entry.py L92–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L92-L98) `GLEntry.on_update`

---

<a id="e-acc-gl-029"></a>

### E-ACC-GL-029 · Inactive account exclusion

`validation` · trigger `on_update` · applies to GL Entry · confidence high

The controller rejects an account with document status 2. Other status values pass this particular inactivity check.

**Conditions**

- The update is neither a repost nor a Period Closing Voucher.

**Refused when**

- Status 2 blocks the update and the voucher error identifies the inactive account.

**Evidence** [gl_entry.py L225–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L225-L231) `GLEntry.validate_account_details`; [gl_entry.py L239–242](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L239-L242) `GLEntry.validate_account_details`; [gl_entry.py L92–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L92-L98) `GLEntry.on_update`

---

<a id="e-acc-gl-030"></a>

### E-ACC-GL-030 · Company boundary

`validation` · trigger `on_update` · applies to GL Entry · confidence high

The cached account must belong to the company carried by the ledger row. The controller does not correct a mismatched company.

**Conditions**

- The update is neither a repost nor a Period Closing Voucher.

**Refused when**

- A mismatch blocks the voucher and identifies the account and expected company.

**Evidence** [gl_entry.py L225–231](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L225-L231) `GLEntry.validate_account_details`; [gl_entry.py L244–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L244-L249) `GLEntry.validate_account_details`; [gl_entry.py L92–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L92-L98) `GLEntry.on_update`

---

<a id="e-acc-gl-031"></a>

### E-ACC-GL-031 · Required income statement dimensions

`validation` · trigger `on_update` · applies to GL Entry · confidence high

For each enabled dimension joined to company details, a Profit and Loss account needs a value in the named field when its company requires it. Other companies' requirements are ignored. Cancellation bypasses this test.

**Conditions**

- The update is neither a repost nor a Period Closing Voucher.
- The report type is Profit and Loss, companies match and `mandatory_for_pl` is set on an uncancelled row.

**Settings**

- Accounting Dimension Detail `mandatory_for_pl` makes the value compulsory.

**Refused when**

- A missing value stops the update and identifies the required profit and loss dimension and account.

**Evidence** [gl_entry.py L183–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L183-L186) `GLEntry.validate_dimensions_for_pl_and_bs`; [gl_entry.py L187–198](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L187-L198) `GLEntry.validate_dimensions_for_pl_and_bs`; [accounting_dimension.py L318–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L318-L332) `get_checks_for_pl_and_bs_accounts`; [gl_entry.py L92–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L92-L98) `GLEntry.on_update`

---

<a id="e-acc-gl-032"></a>

### E-ACC-GL-032 · Required balance sheet dimensions

`validation` · trigger `on_update` · applies to GL Entry · confidence high

For a Balance Sheet account, the validator reads enabled dimensions and requires each field mandated for that company. It does not fill in missing values. Cancelled rows are exempt.

**Conditions**

- The update is neither a repost nor a Period Closing Voucher.
- The report type is Balance Sheet, companies match and `mandatory_for_bs` is set on an uncancelled row.

**Settings**

- Accounting Dimension Detail `mandatory_for_bs` makes the value compulsory.

**Refused when**

- A missing mandatory value blocks the update with the balance sheet account and dimension.

**Evidence** [gl_entry.py L183–186](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L183-L186) `GLEntry.validate_dimensions_for_pl_and_bs`; [gl_entry.py L200–211](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L200-L211) `GLEntry.validate_dimensions_for_pl_and_bs`; [accounting_dimension.py L318–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L318-L332) `get_checks_for_pl_and_bs_accounts`; [gl_entry.py L92–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L92-L98) `GLEntry.on_update`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-033"></a>

### E-ACC-GL-033 · Account dimension presence

`validation` · trigger `called-by:save_entries` · applies to GL Entry · confidence high

Group enabled filters by dimension field and applicable account, retaining the first mode and mandatory flag and collecting nonempty allowed values. Even a filter without values participates. A mandatory field must be populated. Use the translated field label or a humanized field name if metadata is missing.

**Conditions**

- The batch is being saved and the account matches a filter.

**Settings**

- The applicable account's `is_mandatory` flag controls presence.
- The filter mode is applied after the presence test under [E-ACC-GL-034](/kb/rules/e-acc-gl-1/#e-acc-gl-034) and [E-ACC-GL-035](/kb/rules/e-acc-gl-1/#e-acc-gl-035).

**Refused when**

- An empty mandatory dimension prevents posting and identifies the account and missing dimension.

**Evidence** [general_ledger.py L914–921](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L914-L921) `validate_allowed_dimensions`; [general_ledger.py L922–928](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L922-L928) `validate_allowed_dimensions`; [general_ledger.py L444–459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L444-L459) `save_entries`; [accounting_dimension_filter.py L71–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L71-L99) `get_dimension_filter_map`; [accounting_dimension_filter.py L102–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L102-L106) `get_dimension_label`; [accounting_dimension_filter.py L109–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L109-L115) `build_map`

---

<a id="e-acc-gl-034"></a>

### E-ACC-GL-034 · Allowed dimension membership

`validation` · trigger `called-by:save_entries` · applies to GL Entry · confidence high

In Allow mode a supplied dimension must belong to the enabled filter's value list for this account. An empty list rules out every populated value. Empty fields bypass membership testing. Group enabled filters by field and account without an explicit sort. Retain the first mode and required flag and collect only populated values, including groups with no values. A blank mandatory field fails before membership testing. Identify the field by translated label or humanize its name when absent from metadata.

**Conditions**

- The batch is being saved and the account matches a filter.
- The mode is Allow and the field has a value.
- The earlier presence check must also pass.

**Refused when**

- An unlisted value blocks posting and identifies the account, dimension and offending value.
- If the field is required and empty, refuse the row and name the missing dimension and account.

**Evidence** [general_ledger.py L914–921](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L914-L921) `validate_allowed_dimensions`; [general_ledger.py L930–939](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L930-L939) `validate_allowed_dimensions`; [general_ledger.py L444–459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L444-L459) `save_entries`; [accounting_dimension_filter.py L71–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L71-L99) `get_dimension_filter_map`; [accounting_dimension_filter.py L102–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L102-L106) `get_dimension_label`; [accounting_dimension_filter.py L109–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L109-L115) `build_map`; [general_ledger.py L922–928](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L922-L928) `validate_allowed_dimensions`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-gl-035"></a>

### E-ACC-GL-035 · Restricted dimension membership

`validation` · trigger `called-by:save_entries` · applies to GL Entry · confidence high

Any filter mode other than Allow forbids the listed values for its account and dimension. Empty fields and unlisted values pass this membership test. Group enabled filters by field and account without an explicit sort. Retain the first mode and required flag and collect only populated values, including groups with no values. A blank mandatory field fails before membership testing. Identify the field by translated label or humanize its name when absent from metadata.

**Conditions**

- The batch is being saved and the account matches a filter.
- The mode differs from Allow and the field has a value.
- The earlier presence check must also pass.

**Refused when**

- A listed value blocks posting and identifies the prohibited value, account and dimension.
- If the field is required and empty, refuse the row and name the missing dimension and account.

**Evidence** [general_ledger.py L914–921](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L914-L921) `validate_allowed_dimensions`; [general_ledger.py L930–930](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L930-L930) `validate_allowed_dimensions`; [general_ledger.py L940–949](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L940-L949) `validate_allowed_dimensions`; [general_ledger.py L444–459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L444-L459) `save_entries`; [accounting_dimension_filter.py L71–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L71-L99) `get_dimension_filter_map`; [accounting_dimension_filter.py L102–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L102-L106) `get_dimension_label`; [accounting_dimension_filter.py L109–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L109-L115) `build_map`; [general_ledger.py L922–928](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L922-L928) `validate_allowed_dimensions`

---

<a id="e-acc-gl-036"></a>

### E-ACC-GL-036 · Group account exclusion

`validation` · trigger `on_update` · applies to Payment Ledger Entry · confidence high

The controller looks up the cached account before accepting the row. An account with `is_group` equal to 1 cannot receive postings.

**Conditions**

- The update is neither a repost nor delinked.

**Refused when**

- A group account stops the update and the voucher error identifies the group used.

**Evidence** [payment_ledger_entry.py L66–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L66-L72) `PaymentLedgerEntry.validate_account_details`; [payment_ledger_entry.py L73–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L73-L78) `PaymentLedgerEntry.validate_account_details`; [payment_ledger_entry.py L160–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L160-L168) `PaymentLedgerEntry.on_update`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-037"></a>

### E-ACC-GL-037 · Inactive account exclusion

`validation` · trigger `on_update` · applies to Payment Ledger Entry · confidence high

The controller rejects an account with document status 2. Other status values pass this particular inactivity check.

**Conditions**

- The update is neither a repost nor delinked.

**Refused when**

- Status 2 blocks the update and the voucher error identifies the inactive account.

**Evidence** [payment_ledger_entry.py L66–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L66-L72) `PaymentLedgerEntry.validate_account_details`; [payment_ledger_entry.py L80–83](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L80-L83) `PaymentLedgerEntry.validate_account_details`; [payment_ledger_entry.py L160–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L160-L168) `PaymentLedgerEntry.on_update`

---

<a id="e-acc-gl-038"></a>

### E-ACC-GL-038 · Company boundary

`validation` · trigger `on_update` · applies to Payment Ledger Entry · confidence high

The cached account must belong to the company carried by the ledger row. The controller does not correct a mismatched company.

**Conditions**

- The update is neither a repost nor delinked.

**Refused when**

- A mismatch blocks the voucher and identifies the account and expected company.

**Evidence** [payment_ledger_entry.py L66–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L66-L72) `PaymentLedgerEntry.validate_account_details`; [payment_ledger_entry.py L85–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L85-L90) `PaymentLedgerEntry.validate_account_details`; [payment_ledger_entry.py L160–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L160-L168) `PaymentLedgerEntry.on_update`

---

<a id="e-acc-gl-039"></a>

### E-ACC-GL-039 · Required income statement dimensions

`validation` · trigger `on_update` · applies to Payment Ledger Entry · confidence high

For each enabled dimension joined to company details, a Profit and Loss account needs a value in the named field when its company requires it. Other companies' requirements are ignored.

**Conditions**

- The update is neither a repost nor delinked.
- The report type is Profit and Loss, companies match and `mandatory_for_pl` is set.

**Settings**

- Accounting Dimension Detail `mandatory_for_pl` makes the value compulsory.

**Refused when**

- A missing value stops the update and identifies the required profit and loss dimension and account.

**Evidence** [payment_ledger_entry.py L129–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L129-L132) `PaymentLedgerEntry.validate_dimensions_for_pl_and_bs`; [payment_ledger_entry.py L133–143](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L133-L143) `PaymentLedgerEntry.validate_dimensions_for_pl_and_bs`; [accounting_dimension.py L318–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L318-L332) `get_checks_for_pl_and_bs_accounts`; [payment_ledger_entry.py L160–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L160-L168) `PaymentLedgerEntry.on_update`

---

<a id="e-acc-gl-040"></a>

### E-ACC-GL-040 · Required balance sheet dimensions

`validation` · trigger `on_update` · applies to Payment Ledger Entry · confidence high

For a Balance Sheet account, the validator reads enabled dimensions and requires each field mandated for that company. It does not fill in missing values.

**Conditions**

- The update is neither a repost nor delinked.
- The report type is Balance Sheet, companies match and `mandatory_for_bs` is set.

**Settings**

- Accounting Dimension Detail `mandatory_for_bs` makes the value compulsory.

**Refused when**

- A missing mandatory value blocks the update with the balance sheet account and dimension.

**Evidence** [payment_ledger_entry.py L129–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L129-L132) `PaymentLedgerEntry.validate_dimensions_for_pl_and_bs`; [payment_ledger_entry.py L145–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L145-L155) `PaymentLedgerEntry.validate_dimensions_for_pl_and_bs`; [accounting_dimension.py L318–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L318-L332) `get_checks_for_pl_and_bs_accounts`; [payment_ledger_entry.py L160–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L160-L168) `PaymentLedgerEntry.on_update`

---

<a id="e-acc-gl-041"></a>

### E-ACC-GL-041 · Account dimension presence

`validation` · trigger `on_update` · applies to Payment Ledger Entry · confidence high

Group enabled filters by dimension field and applicable account, retaining the first mode and mandatory flag and collecting nonempty allowed values. Even a filter without values participates. A mandatory field must be populated. Use the translated field label or a humanized field name if metadata is missing.

**Conditions**

- The row is linked, is not being reposted and its account matches a filter.

**Settings**

- The applicable account's `is_mandatory` flag controls presence.
- The filter mode is applied after the presence test under [E-ACC-GL-042](/kb/rules/e-acc-gl-1/#e-acc-gl-042) and [E-ACC-GL-043](/kb/rules/e-acc-gl-1/#e-acc-gl-043).

**Refused when**

- An empty mandatory dimension prevents posting and identifies the account and missing dimension.

**Evidence** [payment_ledger_entry.py L92–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L92-L99) `PaymentLedgerEntry.validate_allowed_dimensions`; [payment_ledger_entry.py L100–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L100-L106) `PaymentLedgerEntry.validate_allowed_dimensions`; [payment_ledger_entry.py L160–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L160-L168) `PaymentLedgerEntry.on_update`; [accounting_dimension_filter.py L71–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L71-L99) `get_dimension_filter_map`; [accounting_dimension_filter.py L102–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L102-L106) `get_dimension_label`; [accounting_dimension_filter.py L109–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L109-L115) `build_map`

---

<a id="e-acc-gl-042"></a>

### E-ACC-GL-042 · Allowed dimension membership

`validation` · trigger `on_update` · applies to Payment Ledger Entry · confidence high

In Allow mode a supplied dimension must belong to the enabled filter's value list for this account. An empty list rules out every populated value. Empty fields bypass membership testing. Group enabled filters by field and account without an explicit sort. Retain the first mode and required flag and collect only populated values, including groups with no values. A blank mandatory field fails before membership testing. Identify the field by translated label or humanize its name when absent from metadata.

**Conditions**

- The row is linked, is not being reposted and its account matches a filter.
- The mode is Allow and the field has a value.
- The earlier presence check must also pass.

**Refused when**

- An unlisted value blocks posting and identifies the account, dimension and offending value.
- If the field is required and empty, refuse the row and name the missing dimension and account.

**Evidence** [payment_ledger_entry.py L92–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L92-L99) `PaymentLedgerEntry.validate_allowed_dimensions`; [payment_ledger_entry.py L108–117](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L108-L117) `PaymentLedgerEntry.validate_allowed_dimensions`; [payment_ledger_entry.py L160–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L160-L168) `PaymentLedgerEntry.on_update`; [accounting_dimension_filter.py L71–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L71-L99) `get_dimension_filter_map`; [accounting_dimension_filter.py L102–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L102-L106) `get_dimension_label`; [accounting_dimension_filter.py L109–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L109-L115) `build_map`; [payment_ledger_entry.py L100–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L100-L106) `PaymentLedgerEntry.validate_allowed_dimensions`

---

<a id="e-acc-gl-043"></a>

### E-ACC-GL-043 · Restricted dimension membership

`validation` · trigger `on_update` · applies to Payment Ledger Entry · confidence high

Any filter mode other than Allow forbids the listed values for its account and dimension. Empty fields and unlisted values pass this membership test. Group enabled filters by field and account without an explicit sort. Retain the first mode and required flag and collect only populated values, including groups with no values. A blank mandatory field fails before membership testing. Identify the field by translated label or humanize its name when absent from metadata.

**Conditions**

- The row is linked, is not being reposted and its account matches a filter.
- The mode differs from Allow and the field has a value.
- The earlier presence check must also pass.

**Refused when**

- A listed value blocks posting and identifies the prohibited value, account and dimension.
- If the field is required and empty, refuse the row and name the missing dimension and account.

**Evidence** [payment_ledger_entry.py L92–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L92-L99) `PaymentLedgerEntry.validate_allowed_dimensions`; [payment_ledger_entry.py L108–108](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L108-L108) `PaymentLedgerEntry.validate_allowed_dimensions`; [payment_ledger_entry.py L118–127](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L118-L127) `PaymentLedgerEntry.validate_allowed_dimensions`; [payment_ledger_entry.py L160–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L160-L168) `PaymentLedgerEntry.on_update`; [accounting_dimension_filter.py L71–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L71-L99) `get_dimension_filter_map`; [accounting_dimension_filter.py L102–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L102-L106) `get_dimension_label`; [accounting_dimension_filter.py L109–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension_filter/accounting_dimension_filter.py#L109-L115) `build_map`; [payment_ledger_entry.py L100–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L100-L106) `PaymentLedgerEntry.validate_allowed_dimensions`

---

<a id="e-acc-gl-044"></a>

### E-ACC-GL-044 · Required balance direction

`validation` · trigger `on_update` · applies to GL Entry, Payment Ledger Entry · confidence high

Outside advance adjustment, total all uncancelled GL rows for the account across dates in company amounts. Debit constraints allow zero or positive balances and Credit constraints allow zero or negative balances. An absent account or unset direction skips the query. An empty sum converts to zero, and directions other than Debit and Credit do not impose a sign.

**Conditions**

- The GL update is ordinary and nonclosing, or the payment row is linked and not reposted. The account and balance constraint exist and `adv_adj` is false.

**Settings**

- Account `balance_must_be` determines the permitted sign.

**Refused when**

- A negative Debit balance or positive Credit balance blocks posting and names the account and required direction.

**Porting notes**

- The aggregate has no explicit lock or date restriction.

**Formula**

Balance = sum of debit − sum of credit.

**Evidence** [gl_entry.py L328–343](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L328-L343) `validate_balance_type`; [gl_entry.py L92–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L92-L98) `GLEntry.on_update`; [payment_ledger_entry.py L160–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L160-L168) `PaymentLedgerEntry.on_update`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

---

<a id="e-acc-gl-045"></a>

### E-ACC-GL-045 · Frozen account override

`permission` · trigger `on_update` · applies to GL Entry, Payment Ledger Entry · confidence high

A frozen account requires the configured company override role unless this is an advance adjustment. For payment rows the check also runs when delinked. A matching role passes.

**Conditions**

- The GL update is neither closing nor reposted, or the payment update is not reposted. Account `freeze_account` equals Yes and `adv_adj` is false.

**Settings**

- Company `role_allowed_for_frozen_entries` grants the exception.

**Refused when**

- If no override role exists the user is told the account is frozen.
- If a role exists but the user lacks it the user is denied authority over the frozen account.

**Evidence** [gl_entry.py L418–428](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L418-L428) `validate_frozen_account`; [gl_entry.py L92–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L92-L98) `GLEntry.on_update`; [payment_ledger_entry.py L160–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_ledger_entry/payment_ledger_entry.py#L160-L168) `PaymentLedgerEntry.on_update`

---

<a id="e-acc-gl-046"></a>

### E-ACC-GL-046 · GL reference balance

`calculation` · trigger `called-by:GLEntry.on_update` · applies to GL Entry · confidence high

Sum account currency debit less credit for the exact opposing voucher type and number, excluding Invoice Discounting. Restrict to both party fields only when both exist. Match the given account, also accepting the invoice's `debit_to` for Sales Invoice. Treat no sum as zero and negate the result for Purchase Invoice. The GL update excludes reposts, Period Closing Voucher, Exchange Gain Or Loss journals and Receivable or Payable accounts. It requires a numbered Journal Entry, Sales Invoice, Purchase Invoice or Fees target, `update_outstanding` equal to Yes and no `is_reverse_depr_entry` flag. For a journal also sum its own account-currency debit less credit with the same account and optional party scope and a null or empty opposing number. Neither query excludes cancelled rows. Require a nonzero own balance, add it and invert the result when the own balance was negative. Reject a negative journal result unless the helper receives the cancellation flag, which this update call omits.

**Conditions**

- Both party inputs are needed for party filtering. Sales and purchase adjustments depend on the target type.
- The GL update excludes reposts, Period Closing Voucher, Exchange Gain Or Loss journals and Receivable or Payable accounts. It requires a numbered Journal Entry, Sales Invoice, Purchase Invoice or Fees target, `update_outstanding` equal to Yes and no `is_reverse_depr_entry` flag.
- Journal adjustment requires a Journal Entry target. The negative-result check requires false `on_cancel`.

**Refused when**

- A zero or missing original amount is refused as already allocated elsewhere.
- Outside cancellation a negative residual is refused with the voucher and formatted shortfall.

**Edge cases**

- There is no cancellation filter here.

**Formula**

Raw balance = sum of `debit_in_account_currency` − sum of `credit_in_account_currency`. Purchase balance = −raw balance. Journal result = sign of own balance × (own balance + raw balance).

**Evidence** [gl_entry.py L346–377](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L346-L377) `update_outstanding_amt`; [gl_entry.py L100–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L100-L125) `GLEntry.on_update`; [gl_entry.py L92–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L92-L125) `GLEntry.on_update`; [gl_entry.py L378–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L378-L406) `update_outstanding_amt`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-gl-047"></a>

### E-ACC-GL-047 · Journal residual

`validation` · trigger `called-by:GLEntry.on_update` · applies to GL Entry · confidence high

For a Journal Entry target, sum its account currency debit less credit on the specified account where the opposing number is null or empty. Filter on the party pair if complete. Add this signed original to the reference balance and negate the result if the original was negative. Cancellation permits negative residuals. The GL update excludes reposts, Period Closing Voucher, Exchange Gain Or Loss journals and Receivable or Payable accounts. It requires a numbered Journal Entry, Sales Invoice, Purchase Invoice or Fees target, `update_outstanding` equal to Yes and no `is_reverse_depr_entry` flag. The update call omits the cancellation argument, so even a reversal using this path gets the default false.

**Conditions**

- The opposing type is Journal Entry. The negative check requires false `on_cancel`.
- The GL update excludes reposts, Period Closing Voucher, Exchange Gain Or Loss journals and Receivable or Payable accounts. It requires a numbered Journal Entry, Sales Invoice, Purchase Invoice or Fees target, `update_outstanding` equal to Yes and no `is_reverse_depr_entry` flag.

**Refused when**

- A zero or missing original amount is refused as already allocated elsewhere.
- Outside cancellation a negative residual is refused with the voucher and formatted shortfall.

**Formula**

Residual = sign of original × (original + reference balance).

**Evidence** [gl_entry.py L346–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L346-L354) `update_outstanding_amt`; [gl_entry.py L378–406](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L378-L406) `update_outstanding_amt`; [gl_entry.py L100–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L100-L125) `GLEntry.on_update`; [gl_entry.py L92–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L92-L125) `GLEntry.on_update`; [general_ledger.py L845–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L845-L846) `make_reverse_gl_entries`

---

<a id="e-acc-gl-048"></a>

### E-ACC-GL-048 · Save GL residual

`state` · trigger `called-by:GLEntry.on_update` · applies to GL Entry · confidence high

For Sales Invoice, Purchase Invoice and Fees, assign the computed balance to `outstanding_amount` both in memory and directly in storage, then persist a status refresh. Other targets, including journals, receive no write here. The GL update excludes reposts, Period Closing Voucher, Exchange Gain Or Loss journals and Receivable or Payable accounts. It requires a numbered Journal Entry, Sales Invoice, Purchase Invoice or Fees target, `update_outstanding` equal to Yes and no `is_reverse_depr_entry` flag.

**Conditions**

- The opposing type belongs to `OUTSTANDING_DOCTYPES`.
- The GL update excludes reposts, Period Closing Voucher, Exchange Gain Or Loss journals and Receivable or Payable accounts. It requires a numbered Journal Entry, Sales Invoice, Purchase Invoice or Fees target, `update_outstanding` equal to Yes and no `is_reverse_depr_entry` flag.

**Evidence** [gl_entry.py L408–415](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L408-L415) `update_outstanding_amt`; [utils.py L62–62](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L62-L62) `<module>`; [gl_entry.py L100–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L100-L125) `GLEntry.on_update`; [gl_entry.py L92–125](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L92-L125) `GLEntry.on_update`

---

<a id="e-acc-gl-049"></a>

### E-ACC-GL-049 · Rebuild opposing descriptions

`state` · trigger `called-by:update_against_account` · applies to GL Entry · confidence high

Fetch every GL row of the voucher, returning immediately if empty. Round both sides at the first company's debit precision and collect party or, if absent, account for each strictly positive side. For each positive debit use distinct credited names joined with comma and space, and for each positive credit use distinct debited names. Write `against` only when changed. The lookup includes cancelled rows and imposes no explicit order or limit.

**Conditions**

- The voucher has rows. Each side participates only if positive after rounding.

**Edge cases**

- The credit assignment wins if both sides are positive. If neither qualifies, the replacement may be undefined or reused from the preceding row.

**Porting notes**

- Set iteration leaves name ordering unspecified.

**Evidence** [gl_entry.py L431–457](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L431-L457) `update_against_account`; [database.py L846–847](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L846-L847) `Database.get_all`; [__init__.py L1407–1428](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1407-L1428) `get_all`

---

<a id="e-acc-gl-050"></a>

### E-ACC-GL-050 · Batch routing

`state` · trigger `called-by:make_gl_entries` · applies to GL Entry · confidence high

An empty batch does nothing. Cancellation sends the supplied entries to reversal with the advance and outstanding flags and skips construction. Otherwise processing starts from the first voucher. Defaults enable merging and outstanding updates and disable cancellation, advance adjustment and repost mode.

**Conditions**

- The batch is nonempty. The cancel flag selects reversal.

**Evidence** [general_ledger.py L30–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L30-L47) `make_gl_entries`; [general_ledger.py L69–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L69-L70) `make_gl_entries`

**Tests cited** `TestPaymentLedgerEntry.test_reverse_entries_on_cancel_for_immutable_ledger`

---

<a id="e-acc-gl-051"></a>

### E-ACC-GL-051 · Budget preflight

`validation` · trigger `called-by:make_gl_entries` · applies to GL Entry · confidence high

Before building offset entries, validate the entire original batch through the budget controller. Cancellation, closing vouchers and legacy budget mode skip this preflight. Reposting alone does not skip it. The legacy switch defaults off. Budget selection and enforcement follow [E-ACC-GL-341](/kb/rules/e-acc-gl-3/#e-acc-gl-341) through [E-ACC-GL-344](/kb/rules/e-acc-gl-3/#e-acc-gl-344).

**Conditions**

- There are rows, cancel is false, integer `use_legacy_budget_controller` is false and the first voucher is not a Period Closing Voucher.

**Steps**

1. Inspect cancellation, the legacy option and the first voucher type.
2. Run the budget validator once on the original map if all eligibility checks pass.

**Settings**

- Accounts Settings `use_legacy_budget_controller` disables batch preflight.

**Evidence** [general_ledger.py L38–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L38-L45) `make_gl_entries`; [accounts_settings.json L626–632](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L626-L632) `<module>`

---

<a id="e-acc-gl-052"></a>

### E-ACC-GL-052 · Forward posting order

`posting` · trigger `called-by:make_gl_entries` · applies to GL Entry · confidence high

For a new posting, append dimension offsets, check the period and disabled accounts, then normalize the batch. An empty result needs no postings. With multiple rows create payment ledger entries before saving GL entries, except that Period Closing Voucher skips payment creation.

**Conditions**

- Cancellation is false. Saving requires more than one processed row. Payment creation also requires a nonclosing voucher.

**Steps**

1. Pass merging and repost choices to normalization.
2. Forward advance, outstanding and repost choices to both posting stages.

**Refused when**

- A single remaining row stops posting and asks the user to check account selection.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | processed debit accounts | processed credit accounts | processed voucher amounts in each currency | Reverse the supplied rows. |

**Evidence** [general_ledger.py L47–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L47-L68) `make_gl_entries`

**Tests cited** `TestPaymentLedgerEntry.test_payment_against_invoice`, `TestPaymentLedgerEntry.test_partial_payment_against_invoice`, `TestPaymentLedgerEntry.test_cr_note_against_invoice`, `TestPaymentLedgerEntry.test_je_against_inv_and_note`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-053"></a>

### E-ACC-GL-053 · Find dimensions to balance

`defaulting` · trigger `called-by:make_gl_entries` · applies to GL Entry · confidence high

Join enabled accounting dimensions to details for the first company with automatic balancing set to 1. Read each offset account's cached currency. Retain only dimensions having more than one distinct field value across the batch, counting a missing value too. With none, leave the batch alone.

**Conditions**

- The dimension is enabled, the company matches, `automatically_post_balancing_accounting_entry` is set and the value set has multiple members.
- The posting caller requires a nonempty batch and no cancellation.

**Settings**

- Accounting Dimension Detail supplies the balancing flag and `offsetting_account`.

**Evidence** [general_ledger.py L73–79](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L73-L79) `make_acc_dimensions_offsetting_entry`; [general_ledger.py L113–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L113-L138) `get_accounting_dimensions_for_offsetting_entry`; [general_ledger.py L38–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L38-L38) `make_gl_entries`; [general_ledger.py L47–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L47-L51) `make_gl_entries`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-054"></a>

### E-ACC-GL-054 · Offset across dimensions

`posting` · trigger `called-by:make_gl_entries` · applies to GL Entry · confidence high

For each original row make a copy per selected dimension and use its offsetting account and currency. Swap both company and transaction sides and divide by the number of selected dimensions without explicit rounding. Account currency amounts equal the new company figures. Clear party and opposing voucher pairs, replace remarks with a dimension reference and append all copies after the originals. Missing transaction sides become zero through the numeric conversion in [E-ACC-GL-299](/kb/rules/e-acc-gl-3/#e-acc-gl-299). Other copied fields, including opposing text, remain unchanged.

**Conditions**

- The number of selected dimensions is positive.
- The posting caller requires a nonempty batch and no cancellation.

**Steps**

1. Resolve dimensions for the first company and exit if none need balancing.
2. Generate one offset for every original row and selected dimension combination.
3. Extend the batch only after every copy is ready.

**Formula**

For each currency pair the new debit is original credit divided by dimension count and new credit is original debit divided by that count. Account amounts follow company amounts.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | dimension offset for a credit | dimension offset for a debit | equal shares of opposite sides in company and transaction currency | Reverse along with voucher rows. |

**Evidence** [general_ledger.py L73–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L73-L110) `make_acc_dimensions_offsetting_entry`; [general_ledger.py L38–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L38-L38) `make_gl_entries`; [general_ledger.py L47–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L47-L51) `make_gl_entries`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-055"></a>

### E-ACC-GL-055 · Disabled ledger accounts

`validation` · trigger `called-by:make_gl_entries` · applies to GL Entry · confidence high

Intersect populated account names in the batch with disabled nongroup accounts of the first company. Empty intersections pass. The check includes offset entries.

**Conditions**

- At least one named account is disabled, belongs to the first company and has `is_group` equal to 0.
- The posting caller requires a nonempty batch and no cancellation.

**Refused when**

- A nonempty intersection blocks posting and lists the disabled accounts.

**Evidence** [general_ledger.py L141–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L141-L157) `validate_disabled_accounts`; [general_ledger.py L38–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L38-L38) `make_gl_entries`; [general_ledger.py L47–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L47-L51) `make_gl_entries`

---

<a id="e-acc-gl-056"></a>

### E-ACC-GL-056 · Closed accounting periods

`permission` · trigger `called-by:make_gl_entries` · applies to GL Entry · confidence high

For posting and reversal use the first original row's company, voucher type and posting date. Find enabled periods covering that date inclusively with a closed child for that type. Only the first result matters. No match or membership in its configured exempt role permits the operation.

**Conditions**

- The company and document type match, the period is enabled, the child is closed, the date falls within both bounds and the user lacks a matching exemption.

**Settings**

- Accounting Period `exempted_role` can bypass the closure.

**Refused when**

- A matching closure without exemption blocks creation or cancellation and identifies the period.

**Porting notes**

- Overlapping periods have no specified tie order.

**Evidence** [general_ledger.py L160–192](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L160-L192) `validate_accounting_period`; [general_ledger.py L768–768](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L768-L768) `make_reverse_gl_entries`

---

<a id="e-acc-gl-057"></a>

### E-ACC-GL-057 · Normalize a voucher

`state` · trigger `called-by:make_gl_entries` · applies to GL Entry · confidence high

An empty map returns an empty list. Distribute nonclosing rows by cost center, then merge if requested, then normalize negative sides even when merging is disabled. Closing vouchers skip only the distribution step.

**Conditions**

- The map is nonempty. Allocation excludes Period Closing Voucher and `merge_entries` defaults on.
- The posting caller requires a nonempty batch and no cancellation.

**Evidence** [general_ledger.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L195-L207) `process_gl_map`; [general_ledger.py L38–38](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L38-L38) `make_gl_entries`; [general_ledger.py L47–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L47-L51) `make_gl_entries`

---

<a id="e-acc-gl-058"></a>

### E-ACC-GL-058 · Effective allocation

`defaulting` · trigger `called-by:distribute_gl_based_on_cost_center_allocation` · applies to GL Entry · confidence high

For company and main cost center choose a submitted allocation effective on or before posting date. Pick latest `valid_from` and break ties by newest creation. Return its child center and percentage pairs in index order, or an empty list when none qualifies.

**Conditions**

- The company and main center match, docstatus equals 1 and `valid_from` does not exceed posting date.

**Porting notes**

- The lookup is cached per request.

**Evidence** [general_ledger.py L283–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L283-L308) `get_cost_center_allocation_data`

---

<a id="e-acc-gl-059"></a>

### E-ACC-GL-059 · Main center budget and rounding account

`calculation` · trigger `called-by:process_gl_map` · applies to GL Entry · confidence high

Use supplied precision or, if falsy, company debit field precision. Resolve allocations per row using the first company and date. Keep unallocated rows unchanged. For allocated rows check the main center expense before splitting unless reposting. Move the company's round-off account in full to the first child, splitting all others. The budget helper has its own eligibility checks in [E-ACC-GL-345](/kb/rules/e-acc-gl-3/#e-acc-gl-345). This call does not test the legacy switch.

**Conditions**

- The allocation has children. Budget validation requires false `from_repost`. Only the configured rounding account bypasses splitting.
- Distribution requires a nonempty batch other than Period Closing Voucher.

**Settings**

- Company `round_off_account` receives no percentage split.

**Formula**

Expense = rounded debit − rounded credit at the selected precision.

**Evidence** [general_ledger.py L210–245](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L210-L245) `distribute_gl_based_on_cost_center_allocation`; [general_ledger.py L195–201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L195-L201) `process_gl_map`

---

<a id="e-acc-gl-060"></a>

### E-ACC-GL-060 · Transaction precision

`defaulting` · trigger `called-by:make_gl_entries` · applies to GL Entry · confidence high

If transaction currency is available, obtain the precision of `debit_in_transaction_currency` for that currency. Otherwise use the supplied default precision for both sides.

**Conditions**

- The entry has `transaction_currency` for a currency-specific lookup.

**Evidence** [general_ledger.py L248–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L248-L254) `get_transaction_currency_precision`

---

<a id="e-acc-gl-061"></a>

### E-ACC-GL-061 · Cumulative center allocation

`calculation` · trigger `called-by:distribute_gl_based_on_cost_center_allocation` · applies to GL Entry · confidence high

Process children in order, deep-copying the row and substituting each child center. Allocate debit and credit separately in company, account and transaction currencies. Use the supplied precision for company and account amounts and the resolved transaction precision for transaction amounts. Track each field's rounded cumulative total starting at zero. Convert missing source sides to zero and apply [E-ACC-GL-299](/kb/rules/e-acc-gl-3/#e-acc-gl-299) at each rounding step. Use the transaction currency debit field precision when a transaction currency exists and the company precision otherwise.

**Conditions**

- A child center and percentage are available.

**Steps**

1. Add the next percentage to the running percentage.
2. Assign the incremental amount and remember the new target.

**Edge cases**

- The last child receives no special correction if percentages do not total 100.

**Formula**

Target = round(original × cumulative percentage / 100, field precision). Child share = round(target − previous target, field precision).

**Evidence** [general_ledger.py L257–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L257-L280) `split_gl_entry_by_cost_center_allocation`; [general_ledger.py L248–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L248-L254) `get_transaction_currency_precision`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `flt`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-062"></a>

### E-ACC-GL-062 · Merge identity

`data-model` · trigger `called-by:process_gl_map` · applies to GL Entry · confidence high

Build an ordered key from account, cost center, party, party type, voucher detail, opposing voucher number then type, project, finance book, voucher number, advance voucher type then number and any accounting dimensions. Missing fields contribute an empty string. Find the first accumulated row with equal key. A row marked `_skip_merge` is appended without generating or searching a key. Use enabled dimensions only. An explicit null in a present field stays null, distinct from an absent field.

**Conditions**

- The caller requests merging. Only unmarked rows compute a key.

**Porting notes**

- Each lookup scans the accumulated rows, making distinct keys expensive.

**Evidence** [general_ledger.py L311–324](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L311-L324) `merge_similar_entries`; [general_ledger.py L367–384](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L367-L384) `get_merge_properties`; [general_ledger.py L387–392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L387-L392) `get_merge_key`; [general_ledger.py L395–398](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L395-L398) `check_if_in_list`; [accounting_dimension.py L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L301-L315) `get_accounting_dimensions`; [general_ledger.py L313–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L313-L314) `merge_similar_entries`

**Audit** round 2: incomplete

---

<a id="e-acc-gl-063"></a>

### E-ACC-GL-063 · Combine like amounts

`calculation` · trigger `called-by:process_gl_map` · applies to GL Entry · confidence high

On a key match add each debit and credit as floats into the first matching row, separately for company, account and transaction currencies. There is no rounding here. Other fields stay with the first row. Unmatched and skip-marked entries are appended unchanged.

**Conditions**

- The row does not bypass merging and has a matching key.

**Formula**

Each combined monetary field = existing field + incoming field.

**Evidence** [general_ledger.py L316–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L316-L341) `merge_similar_entries`

---

<a id="e-acc-gl-064"></a>

### E-ACC-GL-064 · Prune empty amounts

`validation` · trigger `called-by:process_gl_map` · applies to GL Entry · confidence high

Keep a merged row if either company side rounds to a nonzero amount or it is an Exchange Gain Or Loss Journal Entry. Ignore foreign amounts for this decision. Falsy precision falls back to debit precision for the first company's currency, using the default company for an empty input. When merging is disabled this zero filter does not run. When enabled it also applies to skip-marked rows.

**Conditions**

- Both rounded sides are zero and the journal exception is absent for removal.
- The caller enabled merging.

**Evidence** [general_ledger.py L343–364](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L343-L364) `merge_similar_entries`; [general_ledger.py L195–207](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L195-L207) `process_gl_map`; [general_ledger.py L311–320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L311-L320) `merge_similar_entries`

---

<a id="e-acc-gl-065"></a>

### E-ACC-GL-065 · Move negative sides

`calculation` · trigger `called-by:process_gl_map` · applies to GL Entry · confidence high

Convert both sides to floats independently in company, account and transaction currencies. Equal negative sides both become positive. Otherwise move a negative debit onto credit, then move any resulting negative credit onto debit. Leave nonnegative sides as they are at this stage.

**Conditions**

- A side is negative. The special case requires equal negative sides.

**Formula**

If debit is negative, subtract debit from credit and zero debit. If credit is then negative, subtract credit from debit and zero credit.

**Evidence** [general_ledger.py L401–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L401-L425) `toggle_debit_credit_if_negative`; [general_ledger.py L438–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L438-L441) `toggle_debit_credit_if_negative`

---

<a id="e-acc-gl-066"></a>

### E-ACC-GL-066 · Optional net posting

`calculation` · trigger `called-by:process_gl_map` · applies to GL Entry · confidence high

After sign normalization, net each currency pair only when `post_net_value` is set and both sides are nonzero. The larger side retains the difference and the other becomes zero. Equality clears both. Without this option positive amounts can remain on both sides.

**Conditions**

- The entry requests `post_net_value` and both sides are populated.

**Formula**

Debit becomes max(debit − credit, 0) and credit becomes max(credit − debit, 0) using the same initial values.

**Evidence** [general_ledger.py L401–407](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L401-L407) `toggle_debit_credit_if_negative`; [general_ledger.py L426–441](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L426-L441) `toggle_debit_credit_if_negative`

---

<a id="e-acc-gl-067"></a>

### E-ACC-GL-067 · Save checks and order

`state` · trigger `called-by:make_gl_entries` · applies to GL Entry · confidence high

For a nonrepost batch validate work in progress accounts first. Process debit and credit differences even for reposts and obtain dimension filters. If rows remain, check the freeze date and, except for Period Closing Voucher, closing restrictions, treating any opening row marked Yes as opening the batch. Check allowed dimensions immediately before creating each entry.

**Conditions**

- Work in progress checking requires false `from_repost`. Date checks require remaining rows and closing checks exclude closing vouchers.

**Steps**

1. Correct differences before checking the posting date.
2. Use the first posting date and company for the batch.
3. Validate and submit rows in sequence.

**Evidence** [general_ledger.py L444–459](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L444-L459) `save_entries`

---

<a id="e-acc-gl-068"></a>

### E-ACC-GL-068 · Submit an accounting row

`posting` · trigger `called-by:save_entries` · applies to GL Entry · confidence high

Populate a new GL Entry, bypass permissions, suppress update notifications and propagate repost, reversal and advance adjustment flags. A falsy outstanding choice becomes Yes. Ignore links on a cancelled row or whenever immutable mode is enabled. Submit the document even though the metadata offers no submit action. The immutable switch defaults off. Reversals use the same submit path with reversal true and repost false.

**Conditions**

- Link checks are skipped if `is_cancelled` is set or immutable mode is on.

**Steps**

1. Initialize the document from the supplied row.
2. Install the control flags before invoking submission.

**Settings**

- Accounts Settings `enable_immutable_ledger` suppresses link checks.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | input debit account | input credit account | input sides and currency fields | Submit a separate reversed row. |

**Evidence** [general_ledger.py L462–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L462-L473) `make_entry`; [utils.py L2944–2945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2944-L2945) `is_immutable_ledger_enabled`; [accounts_settings.json L484–490](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L484-L490) `<module>`; [general_ledger.py L845–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L845-L846) `make_reverse_gl_entries`; [gl_entry.json L369–410](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.json#L369-L410) `<module>`

**Tests cited** `TestPaymentLedgerEntry.test_reverse_entries_on_cancel_for_immutable_ledger`

---

<a id="e-acc-gl-069"></a>

### E-ACC-GL-069 · Per-row budget

`validation` · trigger `called-by:save_entries` · applies to GL Entry · confidence high

After submission check expense against budget using the original arguments for a live row or any Journal Entry. Cancelled journals still qualify. Reposts and Period Closing Voucher skip the check. This includes reversal submissions. The helper applies the independent conditions in [E-ACC-GL-345](/kb/rules/e-acc-gl-3/#e-acc-gl-345) and [E-ACC-GL-346](/kb/rules/e-acc-gl-3/#e-acc-gl-346) even when legacy budget mode is off.

**Conditions**

- The entry is not reposted or closing and `is_cancelled` equals 0 or the otherwise eligible entry is a journal.

**Evidence** [general_ledger.py L475–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L475-L480) `make_entry`; [general_ledger.py L462–473](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L462-L473) `make_entry`; [general_ledger.py L845–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L845-L846) `make_reverse_gl_entries`; [budget.py L411–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/budget/budget.py#L411-L425) `validate_expense_against_budget`

---

<a id="e-acc-gl-070"></a>

### E-ACC-GL-070 · Capital work in progress

`validation` · trigger `called-by:validate_cwip_accounts` · applies to GL Entry · confidence high

If any Asset Category enables capital work in progress accounting, inspect all leaf accounts of that type without company filtering. Reject their use in a Journal Entry batch. Other voucher types and reposts bypass the check.

**Conditions**

- The first voucher is Journal Entry, `from_repost` is false, some category enables the feature and a row uses a nongroup Capital Work in Progress account.

**Settings**

- Asset Category `enable_cwip_accounting` activates the global restriction.

**Refused when**

- A matching journal row stops posting and identifies the work in progress account that cannot be updated.

**Evidence** [general_ledger.py L483–507](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L483-L507) `validate_cwip_accounts`; [general_ledger.py L444–446](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L444-L446) `save_entries`

---

<a id="e-acc-gl-071"></a>

### E-ACC-GL-071 · Measure batch imbalances

`calculation` · trigger `called-by:save_entries` · applies to GL Entry · confidence high

Resolve company precision from the first company's default currency and GL debit field. Round and overwrite each company side at that precision and each transaction side at that row's transaction debit precision, falling back to company precision. Sum debit less credit separately and round company total at company precision and transaction total at the maximum transaction precision encountered, starting at zero. Account amounts are untouched. Before summing, select the allowance by the first voucher type. Journal Entry and Payment Entry allow five smallest company units, all others allow half a currency unit. Use [E-ACC-GL-299](/kb/rules/e-acc-gl-3/#e-acc-gl-299) through [E-ACC-GL-302](/kb/rules/e-acc-gl-3/#e-acc-gl-302) for rounding.

**Conditions**

- The batch being saved is nonempty.

**Formula**

Each difference = round(sum of individually rounded debits − sum of individually rounded credits, corresponding aggregate precision). Allowance = 5 / 10^precision for journals and payments, otherwise 0.5.

**Evidence** [general_ledger.py L510–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L510-L520) `process_debit_credit_difference`; [general_ledger.py L543–564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L543-L564) `get_debit_credit_difference`; [general_ledger.py L248–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L248-L254) `get_transaction_currency_precision`; [general_ledger.py L567–573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L567-L573) `get_debit_credit_allowance`; [general_ledger.py L444–448](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L444-L448) `save_entries`

**Tests cited** `TestGLEntry.test_round_off_entry`, `TestGLEntry.test_existing_round_off_entry_is_kept_for_one_cent_imbalance`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-gl-072"></a>

### E-ACC-GL-072 · Imbalance threshold

`validation` · trigger `called-by:save_entries` · applies to GL Entry · confidence high

Journal Entry and Payment Entry tolerate five smallest company units. Other vouchers tolerate half a company currency unit. A difference strictly above the allowance fails except for an Exchange Gain Or Loss journal, which also skips correction in that branch. Within allowance, only an absolute company difference at least one precision unit triggers rounding correction, regardless of transaction imbalance.

**Conditions**

- Compare absolute company difference with the allowance first. Correction requires a value within allowance and at least the precision unit.

**Steps**

1. Compute the tolerance and the signed batch differences.
2. Reject excesses unless the journal exception applies.
3. Request a rounding row for an eligible difference within tolerance.

**Refused when**

- A nonexempt excess stops posting and reports voucher identity and signed difference.

**Formula**

Unit = 1 / 10^precision. Journal and payment allowance = 5 × unit. Other allowance = 0.5.

**Evidence** [general_ledger.py L510–531](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L510-L531) `process_debit_credit_difference`; [general_ledger.py L567–573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L567-L573) `get_debit_credit_allowance`; [general_ledger.py L576–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L576-L581) `raise_debit_credit_not_equal_error`

**Tests cited** `TestGLEntry.test_round_off_entry`

---

<a id="e-acc-gl-073"></a>

### E-ACC-GL-073 · Recheck corrected totals

`validation` · trigger `called-by:save_entries` · applies to GL Entry · confidence high

After the first decision, recompute both differences even if no row was added. Apply the same strict company allowance test again, with the exchange journal exception. A remaining in-tolerance difference causes no further correction. The first voucher selects five smallest company units for Journal Entry or Payment Entry and half a currency unit otherwise.

**Conditions**

- The absolute company difference exceeds allowance and the entry is not an Exchange Gain Or Loss journal.

**Refused when**

- A residual excess stops posting with voucher identity and remaining imbalance.

**Evidence** [general_ledger.py L533–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L533-L540) `process_debit_credit_difference`; [general_ledger.py L576–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L576-L581) `raise_debit_credit_not_equal_error`; [general_ledger.py L510–520](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L510-L520) `process_debit_credit_difference`; [general_ledger.py L567–573](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L567-L573) `get_debit_credit_allowance`

---

<a id="e-acc-gl-074"></a>

### E-ACC-GL-074 · Round-off account

`defaulting` · trigger `called-by:make_round_off_gle` · applies to GL Entry · confidence high

Use the company rounding account or fall back to the default expense account. This ordinary account must resolve even when an opening account may ultimately be used. Start with the company rounding cost center. Unless `use_company_default` is true, a populated stored voucher cost center overrides it when the field exists. Validate the ordinary account and then the center before using the opening account if any row is marked opening Yes.

**Conditions**

- The default expense account is consulted only if the ordinary rounding account is absent.
- The voucher override needs an available, populated field and no forced company default. Any opening row additionally requires the opening account.

**Settings**

- Company `round_off_account` overrides `default_expense_account`.
- Company `round_off_cost_center` is the fallback.
- Company `round_off_for_opening` selects the opening account.

**Refused when**

- When neither resolves the user must configure a company rounding account.
- A missing result prevents correction and requests a company rounding center.
- If an opening row exists without this account, correction stops and asks the user to configure it.

**Evidence** [general_ledger.py L694–716](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L694-L716) `get_round_off_account_and_cost_center`; [general_ledger.py L718–725](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L718-L725) `get_round_off_account_and_cost_center`; [general_ledger.py L584–588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L584-L588) `has_opening_entries`; [general_ledger.py L591–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L591-L609) `make_round_off_gle`

**Tests cited** `TestGLEntry.test_round_off_entry`, `TestGLEntry.test_existing_round_off_entry_is_kept_for_one_cent_imbalance`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-gl-075"></a>

### E-ACC-GL-075 · Round-off cost center

`defaulting` · trigger `called-by:make_round_off_gle` · applies to GL Entry · confidence high

Start with the company's rounding center. Unless the caller forces the company default, use the voucher's stored cost center if its schema has the field and its value is populated. Return the chosen center with ordinary and opening accounts.

**Conditions**

- Override requires false `use_company_default`, field presence and a populated value.

**Settings**

- Company `round_off_cost_center` is the fallback.

**Refused when**

- A missing result prevents correction and requests a company rounding center.

**Evidence** [general_ledger.py L694–697](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L694-L697) `get_round_off_account_and_cost_center`; [general_ledger.py L703–710](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L703-L710) `get_round_off_account_and_cost_center`; [general_ledger.py L718–725](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L718-L725) `get_round_off_account_and_cost_center`

**Tests cited** `TestGLEntry.test_round_off_entry`

---

<a id="e-acc-gl-076"></a>

### E-ACC-GL-076 · Opening correction account

`defaulting` · trigger `called-by:make_round_off_gle` · applies to GL Entry · confidence high

Scan until a row marked opening Yes is found. Any such row forces the company opening adjustment account for the entire batch. Otherwise use the normal rounding account.

**Conditions**

- At least one `is_opening` value equals Yes for the opening path.

**Settings**

- Company `round_off_for_opening` selects the opening account.

**Refused when**

- If an opening row exists without this account, correction stops and asks the user to configure it.

**Evidence** [general_ledger.py L584–588](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L584-L588) `has_opening_entries`; [general_ledger.py L591–609](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L591-L609) `make_round_off_gle`

---

<a id="e-acc-gl-077"></a>

### E-ACC-GL-077 · Reuse an existing adjustment

`calculation` · trigger `called-by:process_debit_credit_difference` · applies to GL Entry · confidence high

Except on Period Closing Voucher, subtract every matching account row's net company and transaction amounts from their respective imbalances. Remember only the last matching row. Round the remaining company difference at company precision. If a match exists and the magnitude is strictly below one unit, remove that row and stop. At exactly one unit retain and adjust it.

**Conditions**

- The voucher is nonclosing. Removal requires an account match and a subunit remainder.

**Edge cases**

- The transaction remainder is not rounded again here. Earlier matches stay in the batch.

**Formula**

Remaining difference = input difference − sum of matching debit less credit. Unit = 1 / 10^precision.

**Evidence** [general_ledger.py L611–628](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L611-L628) `make_round_off_gle`

**Tests cited** `TestGLEntry.test_existing_round_off_entry_is_kept_for_one_cent_imbalance`

---

<a id="e-acc-gl-078"></a>

### E-ACC-GL-078 · Post the adjustment

`posting` · trigger `called-by:process_debit_credit_difference` · applies to GL Entry · confidence high

For a new row copy voucher type, number, company, posting date and remarks from the first entry. Set the adjustment account and center, clear party and opposing voucher pairs and mark opening Yes only for opening batches. Apply company difference to both company and account amounts, and transaction difference independently to transaction amounts. Populate dimensions and append only if no existing row was reused. A new line has no explicit transaction currency copied, so the second difference pass uses company precision for its transaction amounts. A reused line keeps unrelated existing fields.

**Conditions**

- Correction has not exited by removing a matching row. Creation requires no reusable row.

**Steps**

1. Initialize any new adjustment from the first voucher row.
2. Set signed currency pairs and clear party and reference fields.
3. Fill dimensions before appending a newly created adjustment.

**Formula**

For each difference, debit = max(−difference, 0) and credit = max(difference, 0).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | rounding account for a credit surplus | rounding account for a debit surplus | absolute company or transaction imbalance by pair | Swap sides on voucher reversal. |

**Evidence** [general_ledger.py L630–661](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L630-L661) `make_round_off_gle`; [general_ledger.py L533–533](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L533-L533) `process_debit_credit_difference`; [general_ledger.py L543–564](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L543-L564) `get_debit_credit_difference`; [general_ledger.py L248–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L248-L254) `get_transaction_currency_precision`

**Tests cited** `TestGLEntry.test_round_off_entry`, `TestGLEntry.test_existing_round_off_entry_is_kept_for_one_cent_imbalance`

---

<a id="e-acc-gl-079"></a>

### E-ACC-GL-079 · Adjustment dimensions

`defaulting` · trigger `called-by:make_round_off_gle` · applies to GL Entry · confidence high

If the dimension list is nonempty and every field exists on the voucher, copy all stored values, including blanks. Otherwise use company defaults only for enabled dimensions mandatory for the account's Profit and Loss or Balance Sheet report type. Leave other values alone.

**Conditions**

- Copying requires the full field set. Fallback requires matching company, a true `mandatory_for_pl` or `mandatory_for_bs` for the applicable report and a populated `default_dimension`.

**Settings**

- Accounting Dimension Detail supplies the mandatory flags and fallback value.

**Evidence** [general_ledger.py L664–691](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L664-L691) `update_accounting_dimensions`; [accounting_dimension.py L318–332](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L318-L332) `get_checks_for_pl_and_bs_accounts`; [accounting_dimension.py L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L301-L315) `get_accounting_dimensions`

---

<a id="e-acc-gl-080"></a>

### E-ACC-GL-080 · Obtain originals and reverse payment first

`state` · trigger `called-by:make_reverse_gl_entries` · applies to GL Entry, Payment Ledger Entry · confidence high

Use supplied rows as given, otherwise lock and read all uncancelled GL rows for the voucher type and number. When none exist, stop. Immutable mode defaults the reversal date to today unless explicitly supplied. Send the originals to payment cancellation with advance, outstanding, partial and date options before checking accounting period against the originals.

**Conditions**

- Lookup occurs only without supplied entries. Reversal requires at least one original. A missing explicit date defaults to today only in immutable mode.

**Steps**

1. Lock originals if the caller did not supply rows.
2. Select the cancellation date and request payment reversal.
3. Check the original period before continuing with GL reversal.

**Settings**

- Accounts Settings `enable_immutable_ledger` changes the reversal date default.

**Porting notes**

- Only the lookup path explicitly locks rows. Later failures need transaction rollback to undo payment changes.

**Evidence** [general_ledger.py L728–768](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L728-L768) `make_reverse_gl_entries`; [utils.py L2944–2945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2944-L2945) `is_immutable_ledger_enabled`

**Tests cited** `TestPaymentLedgerEntry.test_reverse_entries_on_cancel_for_immutable_ledger`, `TestPaymentLedgerEntry.test_immutable_ledger_reversal_ignores_request_posting_date`

---

<a id="e-acc-gl-081"></a>

### E-ACC-GL-081 · Reversal date gates

`validation` · trigger `called-by:make_reverse_gl_entries` · applies to GL Entry, Payment Ledger Entry · confidence high

After the original accounting period check, validate freeze and closing restrictions using the reversal date when available or the first original posting date otherwise. Use the first company and treat any opening Yes as an opening batch. There is no closing voucher exception here.

**Conditions**

- Original rows exist. The advance flag is passed to the freeze check.

**Evidence** [general_ledger.py L755–758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L755-L758) `make_reverse_gl_entries`; [general_ledger.py L768–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L768-L775) `make_reverse_gl_entries`; [utils.py L2944–2945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2944-L2945) `is_immutable_ledger_enabled`

**Tests cited** `TestPaymentLedgerEntry.test_immutable_ledger_reversal_ignores_request_posting_date`

---

<a id="e-acc-gl-082"></a>

### E-ACC-GL-082 · Partial GL cancellation

`state` · trigger `called-by:make_reverse_gl_entries` · applies to GL Entry, Payment Ledger Entry · confidence high

For partial cancellation update modification time and user on all rows matching company, account, both party fields, both source voucher fields, both opposing voucher fields and voucher detail. Mark them cancelled only outside immutable mode. This update has no live-row predicate.

**Conditions**

- The `partial_cancel` flag is true. Marking requires immutable mode off.

**Settings**

- Accounts Settings `enable_immutable_ledger` keeps originals active.

**Evidence** [general_ledger.py L777–802](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L777-L802) `make_reverse_gl_entries`; [utils.py L2944–2945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2944-L2945) `is_immutable_ledger_enabled`

---

<a id="e-acc-gl-083"></a>

### E-ACC-GL-083 · Full GL cancellation

`state` · trigger `called-by:make_reverse_gl_entries` · applies to GL Entry, Payment Ledger Entry · confidence high

In mutable mode, if every original has a name, mark only uncancelled rows in that name set as cancelled. If any name is missing, mark every live entry for the first voucher type and number. Record time and session user in either case. Immutable full reversal leaves originals untouched.

**Conditions**

- Partial cancellation is false and immutable mode is disabled.

**Settings**

- Accounts Settings `enable_immutable_ledger` prevents these updates.

**Evidence** [general_ledger.py L803–816](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L803-L816) `make_reverse_gl_entries`; [general_ledger.py L902–911](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L902-L911) `set_as_cancel`; [utils.py L2944–2945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2944-L2945) `is_immutable_ledger_enabled`

**Tests cited** `TestPaymentLedgerEntry.test_reverse_entries_on_cancel_for_immutable_ledger`

---

<a id="e-acc-gl-084"></a>

### E-ACC-GL-084 · Mirror general ledger rows

`posting` · trigger `called-by:make_reverse_gl_entries` · applies to GL Entry, Payment Ledger Entry · confidence high

Deep-copy each original, clear its name and exchange debit with credit in company, account and transaction currency, defaulting absent amounts to zero. Replace remarks with a cancellation reference and override the date only if supplied or resolved. Mark the copy cancelled unless immutable mode is active. Submit only if at least one company or account side is nonzero. Force outstanding updates to Yes, propagate the advance flag and mark the entry as a reversal. A changed posting date does not clear the copied fiscal year or transaction date. Validation fills only an absent fiscal year and uses the transaction date first for reporting conversion.

**Conditions**

- At least one company or account amount is truthy. A transaction-only balance does not qualify.

**Steps**

1. Copy each original and clear the name.
2. Exchange the side pairs, replace remarks and apply the cancellation mode and date.
3. Submit only monetary reversals that pass the company or account amount test.

**Settings**

- Accounts Settings `enable_immutable_ledger` keeps mirror rows active.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | original credited account | original debited account | unchanged magnitudes in each pair | Original and mirror offset while both remain active in immutable mode. |

**Evidence** [general_ledger.py L818–846](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L818-L846) `make_reverse_gl_entries`; [utils.py L2944–2945](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2944-L2945) `is_immutable_ledger_enabled`; [gl_entry.py L318–320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L318-L320) `GLEntry.validate_and_set_fiscal_year`; [gl_entry.py L296–306](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/gl_entry/gl_entry.py#L296-L306) `GLEntry.set_amount_in_reporting_currency`

**Tests cited** `TestGLEntry.test_immutable_ledger_can_reverse_historical_unregistered_party`, `TestPaymentLedgerEntry.test_reverse_entries_on_cancel_for_immutable_ledger`, `TestPaymentLedgerEntry.test_immutable_ledger_reversal_ignores_request_posting_date`

---

<a id="e-acc-gl-085"></a>

### E-ACC-GL-085 · Inclusive company freeze

`permission` · trigger `called-by:check_freezing_date` · applies to GL Entry · confidence high

Unless this is an advance adjustment, compare calendar posting date to the company's freeze cutoff. On or before it the user needs the configured role and must not be Administrator. Later dates and an absent cutoff pass. On forward save use the first remaining posting date. On reversal prefer the supplied date or immutable default of today, then the original posting date.

**Conditions**

- The advance flag is false, a cutoff exists, the posting date is at or before it and the user is Administrator or lacks the role.
- Rows must remain for the date checks.

**Settings**

- Company `accounts_frozen_till_date` sets the inclusive boundary and `role_allowed_for_frozen_entries` allows exceptions.

**Refused when**

- An unauthorized attempt to add or change an entry is refused with the cutoff date.

**Evidence** [general_ledger.py L849–870](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L849-L870) `check_freezing_date`; [general_ledger.py L451–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L451-L455) `save_entries`; [general_ledger.py L755–758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L755-L758) `make_reverse_gl_entries`; [general_ledger.py L768–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L768-L775) `make_reverse_gl_entries`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-086"></a>

### E-ACC-GL-086 · Opening after closing

`validation` · trigger `called-by:validate_against_pcv` · applies to GL Entry · confidence high

For an opening batch, any submitted Period Closing Voucher for the company prevents the opening, regardless of either date. Other batches skip this existence check. On forward save use the first remaining posting date. On reversal prefer the supplied date or immutable default of today, then the original posting date. Forward closing vouchers skip this check, but reversals do not.

**Conditions**

- The opening indicator is true and a company closing voucher has docstatus equal to 1.
- Rows must remain for the date checks. Only forward posting exempts Period Closing Voucher here.

**Refused when**

- The user is told an existing submitted close prevents opening and is offered documentation.

**Evidence** [general_ledger.py L873–884](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L873-L884) `validate_opening_entry_against_pcv`; [general_ledger.py L887–889](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L887-L889) `validate_against_pcv`; [general_ledger.py L451–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L451-L455) `save_entries`; [general_ledger.py L755–758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L755-L758) `make_reverse_gl_entries`; [general_ledger.py L768–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L768-L775) `make_reverse_gl_entries`

---

<a id="e-acc-gl-087"></a>

### E-ACC-GL-087 · Latest closed date

`validation` · trigger `called-by:validate_against_pcv` · applies to GL Entry · confidence high

Find the maximum `period_end_date` among submitted company closing vouchers. If it exists, posting must be strictly later. With no end date this restriction does not apply. On forward save use the first remaining posting date. On reversal prefer the supplied date or immutable default of today, then the original posting date. Forward closing vouchers skip this check, but reversals do not.

**Conditions**

- A company closing voucher with docstatus equal to 1 has an end date at or after the proposed posting date.
- Rows must remain for the date checks. Only forward posting exempts Period Closing Voucher here.

**Refused when**

- A posting or amendment up to and including the latest closed day is refused with that day identified.

**Evidence** [general_ledger.py L891–899](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L891-L899) `validate_against_pcv`; [general_ledger.py L451–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L451-L455) `save_entries`; [general_ledger.py L755–758](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L755-L758) `make_reverse_gl_entries`; [general_ledger.py L768–775](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L768-L775) `make_reverse_gl_entries`

---

<a id="e-acc-gl-088"></a>

### E-ACC-GL-088 · Earliest service stop

`validation` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence high

Sales validation invokes the stop check when any item defers revenue. Purchases invoke it during validation. Inspect only items enabled for revenue on sales or expense on purchases. A supplied stop may coincide with service start.

**Conditions**

- The applicable item deferral flag and `service_stop_date` are populated.

**Refused when**

- An earlier stop blocks validation and tells the user that service cannot stop before it begins.

**Evidence** [deferred_revenue.py L31–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L31-L48) `validate_service_stop_date`; [sales_invoice.py L400–404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L400-L404) `SalesInvoice.validate`; [purchase_invoice.py L315–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L315-L316) `PurchaseInvoice.validate`

---

<a id="e-acc-gl-089"></a>

### E-ACC-GL-089 · Latest service stop

`validation` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence high

On deferred revenue sales items and deferred expense purchase items the stop date may equal the service end. No upper limit is checked when the stop is empty.

**Conditions**

- The applicable deferral flag is set and `service_stop_date` is supplied.

**Refused when**

- A stop later than the service end blocks validation and identifies the end as the limit.

**Evidence** [deferred_revenue.py L31–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L31-L46) `validate_service_stop_date`; [deferred_revenue.py L50–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L50-L51) `validate_service_stop_date`; [sales_invoice.py L400–404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L400-L404) `SalesInvoice.validate`; [purchase_invoice.py L315–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L315-L316) `PurchaseInvoice.validate`

---

<a id="e-acc-gl-090"></a>

### E-ACC-GL-090 · Existing service stop

`validation` · trigger `validate` · applies to Sales Invoice, Purchase Invoice · confidence high

Index stored invoice children by name and compare calendar dates for enabled deferred items. A previously populated stop cannot be replaced with a different nonempty date. First assignment, unchanged dates and clearing pass this specific check.

**Conditions**

- Stored rows exist, the item is enabled for the applicable deferral, and both stored and incoming stops are nonempty.

**Refused when**

- Changing the recorded stop blocks validation and identifies the item row.

**Evidence** [deferred_revenue.py L31–45](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L31-L45) `validate_service_stop_date`; [deferred_revenue.py L53–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L53-L59) `validate_service_stop_date`; [sales_invoice.py L400–404](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L400-L404) `SalesInvoice.validate`; [purchase_invoice.py L315–316](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.py#L315-L316) `PurchaseInvoice.validate`

---

<a id="e-acc-gl-091"></a>

### E-ACC-GL-091 · Select processing side

`defaulting` · trigger `on_submit` · applies to Process Deferred Accounting · confidence high

Income runs revenue conversion with optional deferred revenue account filtering. Every other type runs expense conversion with the deferred expense account filter. Add the parent company condition and the applicable item account condition independently only when supplied. Escape both values and pass the process identity and bounds to the converter.

**Conditions**

- The type equals Income for sales. Company and account predicates require their respective values.

**Evidence** [deferred_revenue.py L62–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L62-L73) `build_conditions`; [process_deferred_accounting.py L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L67-L72) `ProcessDeferredAccounting.on_submit`

---

<a id="e-acc-gl-092"></a>

### E-ACC-GL-092 · Find deferred purchases

`automation` · trigger `on_submit` · applies to Process Deferred Accounting · confidence high

Select distinct Purchase Invoice parents joined to submitted items with `enable_deferred_expense` equal to 1 and a strictly positive amount, treating null as zero. Include service periods starting by the upper bound and ending on or after the lower bound and apply supplied predicates. Default missing bounds independently to one month before today and yesterday. Load each whole invoice and book through the upper bound, then notify on the deferred error flag. The process type differs from Income. When supplied, company restricts the parent and account restricts the deferred expense account on the qualifying item. There is no separate parent status test, ordering or row limit. The error notice goes to system managers.

**Conditions**

- An item meets all amount, status, deferral, overlap and optional filter requirements. Notification requires `deferred_accounting_error`.
- The process type differs from Income.

**Edge cases**

- The selection does not separately test parent status.

**Evidence** [deferred_revenue.py L76–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L76-L103) `convert_deferred_expense_to_expense`; [deferred_revenue.py L62–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L62-L73) `build_conditions`; [deferred_revenue.py L673–680](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L673-L680) `send_mail`; [process_deferred_accounting.py L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L67-L72) `ProcessDeferredAccounting.on_submit`

---

<a id="e-acc-gl-093"></a>

### E-ACC-GL-093 · Find deferred sales

`automation` · trigger `on_submit` · applies to Process Deferred Accounting · confidence high

Select distinct Sales Invoice parents joined to submitted items with `enable_deferred_revenue` equal to 1 and positive amount after null becomes zero. Require service start no later than the end bound and service end no earlier than the start bound, plus caller predicates. Default the lower bound to today minus one month and upper to yesterday. Process the entire invoice through the upper bound. Notify after iteration if the error flag is set. The process type is Income. When supplied, company restricts the parent and account restricts the deferred revenue account on the qualifying item. There is no separate parent status test, ordering or row limit. The error notice goes to system managers.

**Conditions**

- An item meets all amount, status, deferral, overlap and optional filter requirements. Notification requires `deferred_accounting_error`.
- The process type is Income.

**Evidence** [deferred_revenue.py L106–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L106-L132) `convert_deferred_revenue_to_income`; [deferred_revenue.py L62–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L62-L73) `build_conditions`; [deferred_revenue.py L673–680](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L673-L680) `send_mail`; [process_deferred_accounting.py L67–72](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L67-L72) `ProcessDeferredAccounting.on_submit`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-gl-094"></a>

### E-ACC-GL-094 · Monthly processing

`automation` · trigger `scheduler:monthly_long` · applies to Process Deferred Accounting · confidence high

When automatic processing is enabled, enumerate all companies and create a Process Deferred Accounting document for Income then Expense per company. Default posting date to today. Use today minus one month through yesterday even if an explicit posting date differs. Insert and submit each document. The automatic switch defaults on. Each attempt has a savepoint. On failure roll back to it in tests or roll back the remaining transaction otherwise, log the type and company against that company and continue. Commit after each attempt outside tests. Earlier successful postings may already have committed.

**Conditions**

- The integer value of `automatically_process_deferred_accounting_entry` is nonzero.
- An exception triggers rollback. Only non-test runs commit.

**Steps**

1. Resolve the posting date and check the automatic processing flag.
2. Derive the service search interval from the current day.
3. Insert and submit income and expense runs for each company, in that order.

**Settings**

- Accounts Settings `automatically_process_deferred_accounting_entry` enables the job.

**Evidence** [deferred_revenue.py L561–593](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L561-L593) `process_deferred_accounting`; [hooks.py L604–606](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L604-L606) `<module>`; [deferred_revenue.py L594–610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L594-L610) `process_deferred_accounting`; [deferred_revenue.py L759–761](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L759-L761) `post_deferred_entry`; [accounts_settings.json L231–236](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L231-L236) `<module>`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-gl-095"></a>

### E-ACC-GL-095 · Isolate company failures

`automation` · trigger `scheduler:monthly_long` · applies to Process Deferred Accounting · confidence high

Create a savepoint per company and processing type. On insertion or submission failure roll back to that point in tests and roll back the current transaction otherwise. Log the type and company with a company reference and continue. Commit after each attempt outside tests.

**Conditions**

- Rollback and logging require an exception. Only non-test runs commit.

**Porting notes**

- Prior item commits may already have released the savepoint.

**Evidence** [deferred_revenue.py L578–610](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L578-L610) `process_deferred_accounting`

---

<a id="e-acc-gl-096"></a>

### E-ACC-GL-096 · Failure notification

`integration` · trigger `called-by:send_mail` · applies to Process Deferred Accounting · confidence high

When either invoice converter finishes with the deferred error flag, email system managers a link to the process. Ask them to investigate logged failures and start a new process for failed invoices. The notifier does not reset the flag.

**Conditions**

- The converter observes `deferred_accounting_error` after processing.

**Evidence** [deferred_revenue.py L673–680](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L673-L680) `send_mail`; [deferred_revenue.py L102–103](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L102-L103) `convert_deferred_expense_to_expense`; [deferred_revenue.py L131–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L131-L132) `convert_deferred_revenue_to_income`

---

<a id="e-acc-gl-097"></a>

### E-ACC-GL-097 · First unbooked date

`defaulting` · trigger `called-by:book_deferred_income_or_expense` · applies to Sales Invoice, Purchase Invoice · confidence high

An explicit prior posting date starts the next period one day later. Otherwise match company, invoice type, invoice number, item and the applicable deferred account. Read the latest uncancelled GL posting and latest journal posting with matching reference and child status below 2. Use one day after the later result, preferring GL on ties. Without history start at service start.

**Conditions**

- The history lookup requires absence of `prev_posting_date`. Sales use the revenue account and other invoices the expense account.

**Steps**

1. Use a supplied prior date directly, otherwise compare the latest eligible GL and journal dates.
2. Advance one day from that date or start at service commencement when no prior date exists.

**Edge cases**

- Draft journal lines can advance this date.

**Evidence** [deferred_revenue.py L135–180](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L135-L180) `get_booking_dates`

---

<a id="e-acc-gl-098"></a>

### E-ACC-GL-098 · End date and final marker

`calculation` · trigger `called-by:book_deferred_income_or_expense` · applies to Sales Invoice, Purchase Invoice · confidence high

Start with month end. If it reaches service end, use service end and mark final. Only otherwise, if month end reaches a supplied stop, use the later of stop and period start and mark final. Cap the result at the posting cutoff, default yesterday, without clearing the final marker. Return three nulls if start is after end.

**Conditions**

- Service end has priority over a stop. The cutoff shortens only a later end. A valid pair requires start no later than end.

**Steps**

1. Find month end and decide whether the service end or stop makes this period final.
2. Cap at the posting date before testing whether the interval is empty.

**Edge cases**

- A cutoff partway through the final month can still produce a final booking.

**Formula**

End = minimum of posting cutoff and the selected end date.

**Evidence** [deferred_revenue.py L135–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L135-L139) `get_booking_dates`; [deferred_revenue.py L181–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L181-L195) `get_booking_dates`

---

<a id="e-acc-gl-099"></a>

### E-ACC-GL-099 · Previously recognized GL amounts

`calculation` · trigger `called-by:get_already_booked_amounts` · applies to Sales Invoice, Purchase Invoice · confidence high

Map each requested item to its deferred revenue account for sales or deferred expense account otherwise. Sum live GL rows matching company, invoice type, number, requested item and account, grouping by item and account. Include only groups matching that item's own account. Sum debits for sales and credits for purchases. Empty input returns an empty map and missing groups contribute zero.

**Conditions**

- Only uncancelled rows with the matching item and deferred account qualify.

**Formula**

Company contribution = sum of the selected side. Second contribution = same sum if invoice and company currencies agree, otherwise sum of the corresponding account currency side.

**Evidence** [deferred_revenue.py L279–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L279-L280) `get_already_booked_amount`; [deferred_revenue.py L283–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L283-L315) `get_already_booked_amounts`; [deferred_revenue.py L341–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L341-L356) `get_already_booked_amounts`

---

<a id="e-acc-gl-100"></a>

### E-ACC-GL-100 · Journal reservations

`calculation` · trigger `called-by:get_already_booked_amounts` · applies to Sales Invoice, Purchase Invoice · confidence high

Also sum Journal Entry Account rows whose parent belongs to the company and has status below 2, including draft journals. Match invoice type, number and item through reference fields and require that item's deferred account. Add sales debits or purchase credits to the corresponding GL totals for the item, returning a company and account pair. Return an empty map without queries for empty input. Initialize every requested item to two zeros and keep those zeros without matching GL or journal groups. Group journal rows by reference detail and account before comparing each group against the mapped account.

**Conditions**

- The journal is not cancelled and company, invoice, detail and account match.
- At least one item is required to run the queries.

**Formula**

Booked pair = GL pair + journal pair. Use company side for both when invoice and company currencies coincide, otherwise use account amounts for the second component.

**Evidence** [deferred_revenue.py L283–295](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L283-L295) `get_already_booked_amounts`; [deferred_revenue.py L317–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L317-L356) `get_already_booked_amounts`; [deferred_revenue.py L296–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L296-L315) `get_already_booked_amounts`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-gl-101"></a>

### E-ACC-GL-101 · Credit note cancellation lock

`validation` · trigger `before_cancel` · applies to Sales Invoice · confidence high

Only returns linked to an original invoice with deferred revenue items pointing to original sales items enter this check. Lock the original Sales Invoice and retain only return items with an uncancelled GL row on their own deferred account and detail. Check booked pairs for the corresponding original items. No affected items or all-zero pairs permit continuation. The return posting lookup uses only voucher type, number and live status before pairing detail with account. The booked totals include draft journals as described in [E-ACC-GL-100](/kb/rules/e-acc-gl-1/#e-acc-gl-100).

**Conditions**

- The document is a return with `return_against`. An enabled item has `sales_invoice_item` and a matching live posting. Either booked component is nonzero for refusal.

**Refused when**

- A nonzero booked amount blocks cancellation and asks the user to cancel or delete recognition entries on the linked sale first.

**Evidence** [deferred_revenue.py L359–391](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L359-L391) `validate_deferred_revenue_return_cancellation`; [sales_invoice.py L723–724](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L723-L724) `SalesInvoice.before_cancel`; [deferred_revenue.py L317–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L317-L356) `get_already_booked_amounts`

---

<a id="e-acc-gl-102"></a>

### E-ACC-GL-102 · Deferred returns by original row

`calculation` · trigger `called-by:book_deferred_income_or_expense` · applies to Sales Invoice, Purchase Invoice · confidence high

For Sales Invoice only, collect submitted returns against this invoice in the same company. Include a return item only when a live GL row matches the sale type, return number, company, item name and deferred revenue account. Group by original sales item. Other document types return an empty map.

**Conditions**

- The document is Sales Invoice, the return is submitted and flagged as a return, and its item has a qualifying posting.

**Formula**

Returned base = sum of negated `base_net_amount`. Returned transaction amount = sum of negated `net_amount`.

**Evidence** [deferred_revenue.py L394–431](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L394-L431) `get_deferred_revenue_returns`

---

<a id="e-acc-gl-103"></a>

### E-ACC-GL-103 · Retained invoice amounts

`calculation` · trigger `called-by:book_deferred_income_or_expense` · applies to Sales Invoice, Purchase Invoice · confidence high

Lock the sales invoice before reading return totals. For each enabled item with returns, work on a shallow copy and subtract returned amounts separately from base and invoice net, flooring each at zero. Pass other enabled rows unchanged into recognition. Purchases use their expense flag and sales their revenue flag. The submitted amounts are not overwritten.

**Conditions**

- Locking requires Sales Invoice. Only enabled items are processed and only a matching return total causes adjustment.

**Edge cases**

- Once an invoice is selected this loop does not repeat the query's item amount or account predicates.

**Formula**

Retained net in each currency = max(0, original net − returned net).

**Evidence** [deferred_revenue.py L434–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L434-L440) `book_deferred_income_or_expense`; [deferred_revenue.py L537–558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L537-L558) `book_deferred_income_or_expense`

---

<a id="e-acc-gl-104"></a>

### E-ACC-GL-104 · Recognition sides and dimensions

`defaulting` · trigger `called-by:book_deferred_income_or_expense` · applies to Sales Invoice, Purchase Invoice · confidence high

Skip a period with either date missing. Resolve currency from the expense account if present, otherwise the income account. For sales credit income and debit deferred revenue, using customer and invoice project. For purchases credit deferred expense and debit expense, using supplier and line project. The detail lookup reads the matching invoice item and returns the debit account only for Debit, otherwise the credit account. For a deferred journal referencing a sales or purchase invoice with a detail number, a truthy debit selects Debit and any other value selects Credit. Compare the selected account and an empty party to the journal row.

**Conditions**

- Period dates must both exist. Sales Invoice selects sales mappings and all other types use purchase mappings.
- The journal lookup requires a Deferred Revenue or Deferred Expense voucher with an invoice reference and detail number.

**Refused when**

- A different account or a nonempty party blocks the deferred journal and identifies the inconsistent reference.

**Porting notes**

- The same selected currency feeds both sides.

**Evidence** [deferred_revenue.py L442–465](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L442-L465) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L764–781](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L764-L781) `get_deferred_booking_accounts`; [journal_entry.py L838–868](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L838-L868) `JournalEntry.validate_reference_doc`

---

<a id="e-acc-gl-105"></a>

### E-ACC-GL-105 · Daily recognition

`calculation` · trigger `called-by:book_deferred_income_or_expense` · applies to Sales Invoice, Purchase Invoice · confidence high

Unless the basis equals Months, allocate nonfinal periods in proportion to inclusive days. Use original service end in the denominator. Round base and invoice amounts at their respective item net field precisions. When account and company currencies agree use the rounded base amount for both. The default basis is Days. Monetary rounding follows [E-ACC-GL-299](/kb/rules/e-acc-gl-3/#e-acc-gl-299) through [E-ACC-GL-302](/kb/rules/e-acc-gl-3/#e-acc-gl-302).

**Conditions**

- Both dates exist, `book_deferred_entries_based_on` differs from Months and `last_gl_entry` is false.

**Settings**

- Accounts Settings `book_deferred_entries_based_on` selects the date basis.

**Formula**

Period amount = round(net × (end − start + 1) / (service end − service start + 1), corresponding net precision).

**Evidence** [deferred_revenue.py L463–480](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L463-L480) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L541–543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L541-L543) `book_deferred_income_or_expense`; [deferred_revenue.py L253–262](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L253-L262) `calculate_amount`; [accounts_settings.json L261–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L261-L268) `<module>`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-106"></a>

### E-ACC-GL-106 · Monthly recognition

`calculation` · trigger `called-by:book_deferred_income_or_expense` · applies to Sales Invoice, Purchase Invoice · confidence high

For a nonfinal Months period, count calendar months touched, then prorate that count by elapsed service days divided by elapsed days between the first and last calendar boundaries. Use date differences without adding a day. Round the resulting month count to one decimal. Divide each net by it, round at the corresponding item net precision and cap at the unbooked amount. Use base for both when account currency equals company currency. Apply the partial-period adjustment in [E-ACC-GL-337](/kb/rules/e-acc-gl-3/#e-acc-gl-337) after this cap. The cap itself leaves the difference unrounded.

**Conditions**

- The basis is Months and `last_gl_entry` is false. Cap each amount when adding prior bookings would exceed its net.

**Settings**

- Accounts Settings `book_deferred_entries_based_on` selects Months.

**Edge cases**

- The divisor has no zero guard.

**Formula**

Months touched = 12 × year difference + month difference + 1. Effective months = round(months touched × service date difference / calendar boundary difference, 1). Share = min(round(net / effective months, net field precision), net − booked).

**Evidence** [deferred_revenue.py L198–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L198-L230) `calculate_monthly_amount`; [deferred_revenue.py L466–476](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L466-L476) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L541–543](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L541-L543) `book_deferred_income_or_expense`; [deferred_revenue.py L231–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L231-L237) `calculate_monthly_amount`

---

<a id="e-acc-gl-107"></a>

### E-ACC-GL-107 · Incomplete calendar month

`calculation` · trigger `called-by:book_deferred_income_or_expense` · applies to Sales Invoice, Purchase Invoice · confidence high

After computing the capped nonfinal monthly shares, scale both if the period does not start on the first day or does not end on the last day. Round only the fraction to one decimal here. Full calendar months keep the computed shares.

**Conditions**

- The period is nonfinal and either calendar boundary is incomplete.

**Edge cases**

- A one-day partial period has zero elapsed days.

**Formula**

Scaled amount = share × round((end − start) / (last day of end month − first day of start month), 1).

**Evidence** [deferred_revenue.py L198–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L198-L204) `calculate_monthly_amount`; [deferred_revenue.py L231–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L231-L237) `calculate_monthly_amount`

---

<a id="e-acc-gl-108"></a>

### E-ACC-GL-108 · Final residual

`calculation` · trigger `called-by:book_deferred_income_or_expense` · applies to Sales Invoice, Purchase Invoice · confidence high

Both date bases book the remainder on a final period. Subtract prior company bookings from base net and round at base net precision. If account currency is company currency reuse this amount, otherwise subtract prior account bookings from invoice net and round at invoice net precision. No lower bound is applied here.

**Conditions**

- The period has `last_gl_entry` set.

**Formula**

Final base = round(`base_net_amount` − booked company amount, base precision). Foreign amount = round(`net_amount` − booked account amount, net precision).

**Evidence** [deferred_revenue.py L198–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L198-L204) `calculate_monthly_amount`; [deferred_revenue.py L238–250](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L238-L250) `calculate_monthly_amount`; [deferred_revenue.py L253–255](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L253-L255) `calculate_amount`; [deferred_revenue.py L263–276](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L263-L276) `calculate_amount`

---

<a id="e-acc-gl-109"></a>

### E-ACC-GL-109 · Frozen or negligible periods

`defaulting` · trigger `called-by:book_deferred_income_or_expense` · applies to Sales Invoice, Purchase Invoice · confidence high

Skip posting when account amount is falsy or base rounds to zero at GL debit precision for company currency. Otherwise normally post at period end. For an end on or before the company freeze date post on the last day of the month containing the day after the freeze. Skipped or shifted periods retain their original end as the next cursor. Normal postings clear that cursor.

**Conditions**

- Skipping requires zero account amount or rounded base. Shifting requires a nonzero posting and a freeze date at least as late as the end.

**Settings**

- Company `accounts_frozen_till_date` shifts recognition even when the adjusted date exceeds the requested cutoff.

**Evidence** [deferred_revenue.py L437–440](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L437-L440) `book_deferred_income_or_expense`; [deferred_revenue.py L482–492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L482-L492) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`

**Audit** round 1: faithful, then none-needed

---

<a id="e-acc-gl-110"></a>

### E-ACC-GL-110 · Recognition loop

`automation` · trigger `called-by:book_deferred_income_or_expense` · applies to Sales Invoice, Purchase Invoice · confidence high

Choose journal or direct posting from the integer company-independent accounts setting and pass the item's cost center and calculated values. Stop processing this item if posting returns a false result. After success or a skipped zero, recurse only while the original end precedes the requested posting date and the period is not final. Continue the outer item loop independently. Both journal switches default off. Missing or nonnumeric values convert to zero. An omitted cutoff has different effects on selection and continuation under [E-ACC-GL-339](/kb/rules/e-acc-gl-3/#e-acc-gl-339).

**Conditions**

- Journal mode requires `book_deferred_entries_via_journal_entry`. Recursion requires no failed posting, an earlier period end and false `last_gl_entry`.

**Steps**

1. Dispatch each nonzero share to the configured posting route.
2. On a failed attempt stop the current item.
3. Continue into the next period only while the cutoff and final marker allow it.

**Settings**

- Accounts Settings `book_deferred_entries_via_journal_entry` selects journals and `submit_journal_entries` supplies the integer submission flag.

**Porting notes**

- Long catch-up intervals consume recursion depth. A null prior cursor causes the next pass to requery history.

**Evidence** [deferred_revenue.py L493–535](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L493-L535) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [deferred_revenue.py L537–558](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L537-L558) `book_deferred_income_or_expense`; [accounts_settings.json L246–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L246-L260) `<module>`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [deferred_revenue.py L434–435](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L434-L435) `book_deferred_income_or_expense`; [deferred_revenue.py L482–492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L482-L492) `book_deferred_income_or_expense`

---

<a id="e-acc-gl-111"></a>

### E-ACC-GL-111 · Direct deferred posting

`posting` · trigger `called-by:book_deferred_income_or_expense` · applies to Sales Invoice, Purchase Invoice · confidence high

A zero account amount returns without posting. Build the invoice's credit line first, then debit, with the same counterparty text, date, project, cost center, item reference, currency and opposing Process Deferred Accounting record. Pass both through the protected posting callback with merging enabled. Invoice status 2 requests cancellation. Process cancellation independently reverses all GL rows pointing to that process without filtering their cancellation state. On process cancellation ignore GL Entry links during link checking and request reversal of the complete result. The ordinary reversal path still applies its own checks.

**Conditions**

- The account amount is nonzero. Cancellation follows invoice status or an explicit cancellation of the process.

**Porting notes**

- Invoice metadata and currency handling follow [E-ACC-GL-309](/kb/rules/e-acc-gl-3/#e-acc-gl-309) and [E-ACC-GL-310](/kb/rules/e-acc-gl-3/#e-acc-gl-310).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | sales deferred revenue or purchase expense | sales income or purchase deferred expense | base on company sides and calculated share on account sides | Reverse matched entries on process cancellation or invoice status 2. |

**Evidence** [deferred_revenue.py L613–631](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L613-L631) `make_gl_entries`; [deferred_revenue.py L633–668](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L633-L668) `make_gl_entries.post`; [deferred_revenue.py L670–670](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L670-L670) `make_gl_entries`; [deferred_revenue.py L455–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L455-L461) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [process_deferred_accounting.py L74–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/process_deferred_accounting/process_deferred_accounting.py#L74-L82) `ProcessDeferredAccounting.on_cancel`

---

<a id="e-acc-gl-112"></a>

### E-ACC-GL-112 · Deferred journal construction

`posting` · trigger `called-by:book_deferred_income_or_expense` · applies to Sales Invoice, Purchase Invoice · confidence medium

Skip zero account amounts. Create a journal dated for recognition in the invoice company, linked to the process and classified as Deferred Revenue for sales or Deferred Expense otherwise. Append credit followed by debit with the same currency, invoice type and number, item reference, center, project and each enabled accounting dimension from the item. Save and submission are separate.

**Conditions**

- The journal route is selected and the account amount is nonzero.

**Open questions**

- The process cancellation query covers GL references to the process. The fate of journals linked by their process field requires journal lifecycle analysis.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | sales deferred revenue or purchase expense | sales income or purchase deferred expense | base and account share on opposite journal lines | Journal cancellation is delegated to the journal controller. |

**Evidence** [deferred_revenue.py L683–736](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L683-L736) `book_revenue_via_journal_entry`; [deferred_revenue.py L455–461](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L455-L461) `book_deferred_income_or_expense._book_deferred_revenue_or_expense`; [accounting_dimension.py L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L301-L315) `get_accounting_dimensions`

---

<a id="e-acc-gl-113"></a>

### E-ACC-GL-113 · Journal submission

`state` · trigger `called-by:book_deferred_income_or_expense` · applies to Sales Invoice, Purchase Invoice · confidence high

Save each nonzero deferred journal inside the posting callback. Submit only when the supplied flag is truthy, otherwise leave the saved draft. The normal caller passes an integer setting. The function's own default is a nonempty No string, which is truthy.

**Conditions**

- The amount is nonzero. Submission requires a truthy submit argument.

**Settings**

- Accounts Settings `submit_journal_entries` controls submission for the ordinary caller.

**Evidence** [deferred_revenue.py L694–698](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L694-L698) `book_revenue_via_journal_entry`; [deferred_revenue.py L738–741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L738-L741) `book_revenue_via_journal_entry.post`; [deferred_revenue.py L537–540](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L537-L540) `book_deferred_income_or_expense`; [deferred_revenue.py L743–743](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L743-L743) `book_revenue_via_journal_entry`

---

<a id="e-acc-gl-114"></a>

### E-ACC-GL-114 · Atomic posting attempt

`automation` · trigger `called-by:post_deferred_entry` · applies to Sales Invoice, Purchase Invoice · confidence high

Before the savepoint, snapshot messages and documents being saved, plus commit, rollback, realtime and webhook queue positions. On callback failure roll back to the savepoint, restore messages and saving state and truncate new before- and after-commit work. Detach and execute new rollback callbacks in before-then-after order. Restore the realtime log length or remove a newly created log, and truncate pending webhooks. Log against the invoice, set `deferred_accounting_error` and return false. On success commit outside tests and return true.

**Conditions**

- Rollback requires a callback exception. Commit requires success and a non-test context.

**Steps**

1. Record the pending effects and savepoint.
2. Run one callback and roll back only this attempt if it fails.
3. Commit successful work outside tests and return the outcome.

**Porting notes**

- A successful item can survive failure of a later item.

**Evidence** [deferred_revenue.py L746–761](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/deferred_revenue.py#L746-L761) `post_deferred_entry`; [linked_with.py L716–727](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/form/linked_with.py#L716-L727) `capture_pending_side_effects`; [linked_with.py L730–752](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/desk/form/linked_with.py#L730-L752) `discard_side_effects_since`

**Audit** round 1: incomplete, then corrected

---

<a id="e-acc-gl-115"></a>

### E-ACC-GL-115 · Party detail endpoint

`permission` · trigger `api:erpnext.accounts.party.get_party_details` · applies to all transactions · confidence high

An absent party returns an empty mapping. Otherwise use Customer by default, request payment terms by default and pass the supplied transaction, currency, dates, addresses and profile into the internal resolver. The public endpoint always passes false for `ignore_permissions` even if the caller requests a bypass.

**Conditions**

- The party must be populated to resolve any details.

**Evidence** [party.py L77–116](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L77-L116) `get_party_details`

**Tests cited** `PartyTestCase.test_currency_should_fall_back_to_the_pos_profile_currency`, `PartyTestCase.test_billing_address_outside_the_company_needs_address_read`

---

<a id="e-acc-gl-116"></a>

### E-ACC-GL-116 · Fallback tax template

`defaulting` · trigger `called-by:get_party_details` · applies to all transactions · confidence high

When requested and the result lacks the `taxes_and_charges` key entirely, write the profile's populated template first. Otherwise, for Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Quotation, Sales Order, Delivery Note, Sales Invoice or POS Invoice with a company, look up the default for the template type linked from the transaction's tax field. Write null if no candidate resolves. An existing empty key prevents fallback. The fallback defaults off. The company lookup requests one default without an explicit sort or disabled filter.

**Conditions**

- The integer `fallback_tax_template` is truthy and the key is absent. Company lookup requires a supported type, company and no profile result.

**Settings**

- POS Profile `taxes_and_charges` precedes the company's default template.

**Evidence** [party.py L118–121](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L118-L121) `get_party_details`; [party.py L124–132](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L124-L132) `get_fallback_tax_template`; [party.py L135–136](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L135-L136) `get_default_tax_template`; [party.py L38–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L38-L51) `<module>`; [party.py L94–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L94-L96) `get_party_details`

---

<a id="e-acc-gl-117"></a>

### E-ACC-GL-117 · Party and company access

`permission` · trigger `called-by:get_party_details` · applies to all transactions · confidence high

Resolve account and due date first, load the party using the lowercased type key, then require select permission for select-only users or read permission otherwise. For Customer and Supplier with a company, a restricted master must list that company among its allowed children. Internal permission bypass skips both checks. The internal defaults are Customer, permission checks enabled and payment terms requested.

**Conditions**

- The internal `ignore_permissions` flag is false. Company restriction requires Customer or Supplier, a company and `restrict_to_companies` enabled.

**Refused when**

- Insufficient party permission denies access to the requested record.
- A missing company allowance for a restricted party blocks use and identifies party and company.

**Evidence** [party.py L158–167](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L158-L167) `_get_party_details`; [party.py L230–238](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L230-L238) `validate_party_company`; [company_restriction.py L260–270](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L260-L270) `validate_masters_for_company`; [company_restriction.py L293–312](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/doctype/company_restriction/company_restriction.py#L293-L312) `get_blocked_masters`; [party.py L139–157](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L139-L157) `_get_party_details`

---

<a id="e-acc-gl-118"></a>

### E-ACC-GL-118 · Party currency precedence

`defaulting` · trigger `called-by:get_party_details` · applies to all transactions · confidence high

Choose party default currency, caller currency, profile currency then company currency in first-populated order. Populate the result only when the other detail setters have not already supplied currency.

**Conditions**

- The result has no currency. Each fallback requires preceding choices to be empty.

**Settings**

- POS Profile currency applies after the party and caller defaults.

**Evidence** [party.py L169–190](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L169-L190) `_get_party_details`; [party.py L210–212](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L210-L212) `_get_party_details`

**Tests cited** `PartyTestCase.test_currency_should_fall_back_to_the_pos_profile_currency`

---

<a id="e-acc-gl-119"></a>

### E-ACC-GL-119 · Assemble taxes and terms

`defaulting` · trigger `called-by:get_party_details` · applies to all transactions · confidence high

Populate addresses, contact, other party data and price list in order. Resolve taxes with the resulting groups and category and the party address pair. Only a truthy template overwrites `taxes_and_charges`. Fetch terms only when requested. A missing category may then inherit from the POS profile without rerunning taxes.

**Conditions**

- A truthy tax result enables replacement. Integer `fetch_payment_terms_template` enables terms. Profile fallback needs a profile and empty `tax_category`.

**Steps**

1. Populate addresses before contact, other defaults and pricing.
2. Resolve taxes using the resulting address and category data.
3. Apply optional payment terms and the late profile category fallback.

**Evidence** [party.py L176–209](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L176-L209) `_get_party_details`; [party.py L224–227](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L224-L227) `_get_party_details`

---

<a id="e-acc-gl-120"></a>

### E-ACC-GL-120 · Sales team projection

`defaulting` · trigger `called-by:get_party_details` · applies to all transactions · confidence high

Only for Customer, return one sales team entry per stored row, preserving sales person and commission rate. A missing or zero allocated percentage becomes null.

**Conditions**

- The party type is Customer.

**Evidence** [party.py L213–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L213-L222) `_get_party_details`

---
