---
title: "E-ACC-PINV-JE: rules 001 to 133"
description: "Rule catalogue for Purchase invoice, journal entry, revaluation and related, part 1 of 7."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 7 for [Purchase invoice, journal entry, revaluation and related](/kb/accounting/e-acc-pinv-je/). Source: `frappe/erpnext` at `3eb2a9435466`.

<a id="e-acc-pinv-je-001"></a>

### E-ACC-PINV-JE-001 · Direct balance edits

`validation` · trigger `validate` · applies to Share Balance · confidence high

Direct validation of a Share Balance always fails. Holdings must be managed through Share Transfer.

**Refused when**

- A direct save directs the operator to use a transfer.

**Evidence** [share_balance.py L32–33](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_balance/share_balance.py#L32-L33) `ShareBalance.validate`

---

<a id="e-acc-pinv-je-002"></a>

### E-ACC-PINV-JE-002 · Direct balance deletion

`validation` · trigger `on_trash` · applies to Share Balance · confidence high

Direct removal of a Share Balance always fails. The operator must use Share Transfer.

**Refused when**

- Direct deletion is refused with instructions to use a transfer.

**Evidence** [share_balance.py L35–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_balance/share_balance.py#L35-L36) `ShareBalance.on_trash`

---

<a id="e-acc-pinv-je-003"></a>

### E-ACC-PINV-JE-003 · Contact loading

`integration` · trigger `onload` · applies to Shareholder · confidence high

Loading a shareholder requests the framework's linked address and contact information for the form.

**Evidence** [shareholder.py L34–36](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shareholder/shareholder.py#L34-L36) `Shareholder.onload`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-pinv-je-004"></a>

### E-ACC-PINV-JE-004 · Historical identity lock

`validation` · trigger `validate` · applies to Shareholder · confidence high

When an existing holder changes company or company status, test the previous record. Block changes if it held shares or had any submitted transfer. Search either endpoint and, for a company holder, also any transfer of that company. Stop after one match.

**Conditions**

- When an existing holder changes company or company status, test the previous record.
- Block changes if it held shares or had any submitted transfer.
- Stop after one match.

**Refused when**

- Changing identity with balances or submitted history requires retaining the existing company and classification.

**Porting notes**

- Use the saved version of the holder when testing history, including the previous company flag.

**Evidence** [shareholder.py L38–52](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shareholder/shareholder.py#L38-L52) `Shareholder.validate`; [shareholder.py L72–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shareholder/shareholder.py#L72-L85) `Shareholder.has_submitted_share_transfers`

**Tests cited** `TestShareTransfer.test_shareholders_stay_protected_after_buyback`

---

<a id="e-acc-pinv-je-005"></a>

### E-ACC-PINV-JE-005 · Balance ownership

`permission` · trigger `validate` · applies to Shareholder · confidence high

For a new holder any balances count as a change. For an existing holder compare the child table. Only a save marked `from_share_transfer` may change balances.

**Conditions**

- Only a save marked `from_share_transfer` may change balances.

**Refused when**

- An unmarked balance change is refused and the user is directed to transfers.

**Evidence** [shareholder.py L38–43](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shareholder/shareholder.py#L38-L43) `Shareholder.validate`; [shareholder.py L54–57](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shareholder/shareholder.py#L54-L57) `Shareholder.validate`

**Tests cited** `TestShareTransfer.test_shareholders_stay_protected_after_buyback`

---

<a id="e-acc-pinv-je-006"></a>

### E-ACC-PINV-JE-006 · Protected holders

`validation` · trigger `on_trash` · applies to Shareholder · confidence high

Check current shares and submitted transfers involving either endpoint or, for company holders, the company. Only an unencumbered holder proceeds to contact and address cleanup.

**Conditions**

- Only an unencumbered holder proceeds to contact and address cleanup.

**Refused when**

- Shares or submitted history prevent deletion even after a buyback clears the balance.

**Evidence** [shareholder.py L59–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shareholder/shareholder.py#L59-L66) `Shareholder.on_trash`; [shareholder.py L72–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shareholder/shareholder.py#L72-L85) `Shareholder.has_submitted_share_transfers`

**Tests cited** `TestShareTransfer.test_shareholders_stay_protected_after_buyback`

---

<a id="e-acc-pinv-je-007"></a>

### E-ACC-PINV-JE-007 · Reprice holdings

`calculation` · trigger `before_save` · applies to Shareholder · confidence high

Before saving a holder, overwrite every balance amount using its own quantity and rate without explicit rounding.

**Conditions**

- Before saving a holder, overwrite every balance amount using its own quantity and rate without explicit rounding.

**Formula**

amount = `no_of_shares` × rate

**Evidence** [shareholder.py L68–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shareholder/shareholder.py#L68-L70) `Shareholder.before_save`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-pinv-je-008"></a>

### E-ACC-PINV-JE-008 · Company register

`defaulting` · trigger `validate` · applies to Share Transfer · confidence medium

Before basic checks and folio validation, load a shareholder matching company and `is_company` enabled. If none exists, insert a company holder titled with the company and return it.

**Conditions**

- Before basic checks and folio validation, load a shareholder matching company and `is_company` enabled.
- If none exists, insert a company holder titled with the company and return it.

**Steps**

1. Before basic checks and folio validation, load a shareholder matching company and `is_company` enabled.
2. If none exists, insert a company holder titled with the company and return it.

**Edge cases**

- Submission and cancellation of issues and buybacks call the same lookup, so a missing company holder is also created there.

**Porting notes**

- The lookup and insertion are separate operations. Serialize creation per company if uniqueness matters.

**Open questions**

- Can concurrent validation insert duplicate company holders?

**Evidence** [share_transfer.py L157–160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L157-L160) `ShareTransfer.validate`; [share_transfer.py L331–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L331-L345) `ShareTransfer.get_company_shareholder`; [share_transfer.py L46–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L46-L47) `ShareTransfer.on_submit`; [share_transfer.py L101–107](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L101-L107) `ShareTransfer.on_cancel`

---

<a id="e-acc-pinv-je-009"></a>

### E-ACC-PINV-JE-009 · Repurchase requirements

`validation` · trigger `validate` · applies to Share Transfer · confidence medium

For Purchase clear the recipient and require a sender. If the sender folio is missing, the implementation tries to assign a recipient folio using the cleared recipient. Require an asset account. The folio generator looks up a holder even for this blank identifier, assigns a series value and saves if the load succeeds.

**Conditions**

- For Purchase clear the recipient and require a sender.
- If the sender folio is missing, the implementation tries to assign a recipient folio using the cleared recipient.
- Require an asset account.

**Refused when**

- A repurchase without a sender requires the selling holder.
- A repurchase without an asset account requires one.

**Open questions**

- What does the framework load for this empty recipient?

**Evidence** [share_transfer.py L175–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L175-L183) `ShareTransfer.basic_validations`; [share_transfer.py L246–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L246-L253) `ShareTransfer.autoname_folio`; [share_transfer.py L322–329](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L322-L329) `ShareTransfer.get_shareholder_doc`

---

<a id="e-acc-pinv-je-010"></a>

### E-ACC-PINV-JE-010 · Issue requirements

`validation` · trigger `validate` · applies to Share Transfer · confidence high

For Issue clear the sender and require a recipient. Generate the recipient folio only if missing and require an asset account.

**Conditions**

- For Issue clear the sender and require a recipient.
- Generate the recipient folio only if missing and require an asset account.

**Refused when**

- An issue without a recipient requires the receiving holder.
- An issue without an asset account requires one.

**Evidence** [share_transfer.py L184–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L184-L191) `ShareTransfer.basic_validations`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-pinv-je-011"></a>

### E-ACC-PINV-JE-011 · Transfer parties

`validation` · trigger `validate` · applies to Share Transfer · confidence high

For types other than Purchase and Issue require both endpoints and generate only a missing destination folio.

**Conditions**

- For types other than Purchase and Issue require both endpoints and generate only a missing destination folio.

**Refused when**

- Missing either endpoint requires both transfer parties.

**Evidence** [share_transfer.py L175–176](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L175-L176) `ShareTransfer.basic_validations`; [share_transfer.py L184–184](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L184-L184) `ShareTransfer.basic_validations`; [share_transfer.py L192–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L192-L196) `ShareTransfer.basic_validations`

---

<a id="e-acc-pinv-je-012"></a>

### E-ACC-PINV-JE-012 · Inclusive range

`validation` · trigger `validate` · applies to Share Transfer · confidence high

Every transfer requires an equity or liability account, distinct parties and an inclusive range whose length equals the declared count.

**Conditions**

- The transfer has reached common validation after type-specific checks.

**Refused when**

- A missing financing account requires equity or liability.
- Identical parties require different endpoints.
- A count mismatch requires correction of the share numbers or quantity.

**Edge cases**

- This method does not test that share numbers or quantity are positive, or the root type or company of the accounts; the account restriction is applied only by the form pickers ([E-ACC-PINV-JE-809](/kb/rules/e-acc-pinv-je-7/#e-acc-pinv-je-809)).

**Formula**

`no_of_shares` = `to_no` − `from_no` + 1

**Evidence** [share_transfer.py L197–202](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L197-L202) `ShareTransfer.basic_validations`

**Tests cited** `TestShareTransfer.test_invalid_share_transfer`

---

<a id="e-acc-pinv-je-013"></a>

### E-ACC-PINV-JE-013 · Transfer price

`calculation` · trigger `validate` · applies to Share Transfer · confidence high

The transfer amount equals the number of shares times the rate rounded at amount precision. If the caller supplies a nonzero amount, compare it at the same precision and refuse a mismatch. Replace an omitted, zero or matching amount with the calculated value.

**Conditions**

- The comparison applies only to a nonzero supplied amount. The calculation applies to every transfer.

**Steps**

1. Calculate value at amount precision.
2. Compare only a truthy supplied amount at the same precision, then replace it with the computed value even if originally zero.

**Refused when**

- A rounded mismatch requires reconciling quantity, rate and amount.

**Edge cases**

- A supplied zero amount is replaced even when the computed price is nonzero.

**Formula**

amount = round(rate × `no_of_shares`, amount precision)

**Evidence** [share_transfer.py L203–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L203-L208) `ShareTransfer.basic_validations`

**Tests cited** `TestShareTransfer.test_fractional_rate_submission_after_reload`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-pinv-je-014"></a>

### E-ACC-PINV-JE-014 · Folio reconciliation

`validation` · trigger `validate` · applies to Share Transfer · confidence high

Visit sender then recipient, skipping blanks. Resolve each by name and load its record. Require the transfer company. Save the corresponding transfer folio on a holder lacking one, otherwise require exact agreement.

**Conditions**

- Require the transfer company.
- Save the corresponding transfer folio on a holder lacking one, otherwise require exact agreement.

**Refused when**

- A foreign holder must belong to this company.
- An existing different folio requires matching numbers.

**Evidence** [share_transfer.py L226–244](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L226-L244) `ShareTransfer.folio_no_validation`; [share_transfer.py L322–329](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L322-L329) `ShareTransfer.get_shareholder_doc`

---

<a id="e-acc-pinv-je-015"></a>

### E-ACC-PINV-JE-015 · Allocate folio

`naming` · trigger `called-by:basic_validations` · applies to Share Transfer · confidence high

Load the named holder, or the company holder when `is_company` is requested, assign it a new folio from the FN.##### series, save it and return the number. Validation calls this whenever the document lacks the destination folio, so a holder that already has a folio gets it replaced.

**Conditions**

- Use the company holder when `is_company` is requested and the named holder otherwise.

**Edge cases**

- A missing folio on the document overwrites the holder's existing folio with a new one.
- No caller in this file requests the company holder through `is_company`.

**Evidence** [share_transfer.py L246–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L246-L253) `ShareTransfer.autoname_folio`; [share_transfer.py L188–189](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L188-L189) `ShareTransfer.basic_validations`; [share_transfer.py L195–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L195-L196) `ShareTransfer.basic_validations`

---

<a id="e-acc-pinv-je-016"></a>

### E-ACC-PINV-JE-016 · Range ownership

`validation` · trigger `validate` · applies to Share Transfer · confidence high

Scan balances of the company holder for Issue and the sender otherwise. Skip other share types and strictly disjoint ranges. Stop at the first intersection, classifying full containment of the request as Complete and any other overlap as Partial. No intersection means Outside.

**Conditions**

- Scan balances of the company holder for Issue and the sender otherwise.
- Skip other share types and strictly disjoint ranges.
- No intersection means Outside.

**Refused when**

- Issue rejects complete or partial duplication as existing shares.
- Other movements reject absent or partial coverage as shares unavailable from the sender.

**Edge cases**

- Separate rows are never combined to prove ownership.

**Porting notes**

- The first intersecting row controls the result. Preserve child order and protect validation through submission against concurrent issues.

**Evidence** [share_transfer.py L162–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L162-L173) `ShareTransfer.validate`; [share_transfer.py L210–224](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L210-L224) `ShareTransfer.share_exists`

**Tests cited** `TestShareTransfer.test_issue_rejects_overlapping_share_ranges`, `TestShareTransfer.test_invalid_share_transfer`

---

<a id="e-acc-pinv-je-017"></a>

### E-ACC-PINV-JE-017 · Issue shares

`state` · trigger `on_submit` · applies to Share Transfer · confidence high

On Issue append the type, endpoints, rate, value and count first to the company as issued company shares and then to the recipient without those markers. Save both with `from_share_transfer` enabled. The Purchase and Transfer submission branches are described in [E-ACC-PINV-JE-018](/kb/rules/e-acc-pinv-je-1/#e-acc-pinv-je-018).

**Conditions**

- On Issue append the type, endpoints, rate, value and count first to the company as issued company shares and then to the recipient without those markers.
- Save both with `from_share_transfer` enabled.

**Steps**

1. On Issue append the type, endpoints, rate, value and count first to the company as issued company shares and then to the recipient without those markers.
2. Save both with `from_share_transfer` enabled.

**Evidence** [share_transfer.py L45–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L45-L77) `ShareTransfer.on_submit`

**Tests cited** `TestShareTransfer.test_issue_rejects_overlapping_share_ranges`, `TestShareTransfer.test_fractional_rate_submission_after_reload`

---

<a id="e-acc-pinv-je-018"></a>

### E-ACC-PINV-JE-018 · Buy back or move

`state` · trigger `on_submit` · applies to Share Transfer · confidence high

Purchase removes the range from sender then company. Transfer removes it from sender then appends a recipient balance at transfer terms and saves with `from_share_transfer` enabled. The recipient row copies the share type, inclusive endpoints, rate, amount and count without company or issue markers. Other types apart from Issue have no submission branch.

**Conditions**

- Transfer removes it from sender then appends a recipient balance at transfer terms and saves with `from_share_transfer` enabled.

**Steps**

1. Purchase removes the range from sender then company.
2. Transfer removes it from sender then appends a recipient balance at transfer terms and saves with `from_share_transfer` enabled.

**Evidence** [share_transfer.py L79–98](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L79-L98) `ShareTransfer.on_submit`; [share_transfer.py L45–46](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L45-L46) `ShareTransfer.on_submit`

**Tests cited** `TestShareTransfer.test_shareholders_stay_protected_after_buyback`

---

<a id="e-acc-pinv-je-019"></a>

### E-ACC-PINV-JE-019 · Undo issue or buyback

`state` · trigger `on_cancel` · applies to Share Transfer · confidence high

Cancellation of Issue removes the range from company then recipient. Cancellation of Purchase restores sender then company by appending the transfer data and saving each under `from_share_transfer`. The restored company row has no explicit company or issued marker. Transfer cancellation and the removal of a share range are described in [E-ACC-PINV-JE-020](/kb/rules/e-acc-pinv-je-1/#e-acc-pinv-je-020), [E-ACC-PINV-JE-021](/kb/rules/e-acc-pinv-je-1/#e-acc-pinv-je-021).

**Conditions**

- Cancellation of Purchase restores sender then company by appending the transfer data and saving each under `from_share_transfer`.

**Steps**

1. Cancellation of Issue removes the range from company then recipient.
2. Cancellation of Purchase restores sender then company by appending the transfer data and saving each under `from_share_transfer`.
3. The restored company row has no explicit company or issued marker.

**Edge cases**

- The repurchase undo does not explicitly restore the company or issued flags on the replacement company holding.
- Cancellation does not check current ownership: after later movements, removal takes only whatever still overlaps and restoration appends the full range anyway, which can duplicate shares.

**Evidence** [share_transfer.py L100–138](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L100-L138) `ShareTransfer.on_cancel`

**Tests cited** `TestShareTransfer.test_fractional_rate_submission_after_reload`

---

<a id="e-acc-pinv-je-020"></a>

### E-ACC-PINV-JE-020 · Undo transfer

`state` · trigger `on_cancel` · applies to Share Transfer · confidence high

For Transfer cancellation remove the recipient range, append the range to the sender at transfer terms and save with `from_share_transfer` enabled.

**Conditions**

- For Transfer cancellation remove the recipient range, append the range to the sender at transfer terms and save with `from_share_transfer` enabled.

**Edge cases**

- No check confirms the recipient still holds the range; after a later movement the range is still appended to the sender, which can duplicate shares.

**Evidence** [share_transfer.py L140–155](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L140-L155) `ShareTransfer.on_cancel`

---

<a id="e-acc-pinv-je-021"></a>

### E-ACC-PINV-JE-021 · Subtract interval

`state` · trigger `called-by:remove_shares` · applies to Share Transfer · confidence high

Rebuild the holder's balances in order. Preserve disjoint and other-type entries. Drop fully covered entries and preserve portions strictly before and after the removed inclusive interval as separate rows, left first. Replace the table and save with `from_share_transfer` enabled. Each retained fragment starts just after the removed end or ends just before the removed start and has an inclusive count. Saving recalculates its value at the retained rate.

**Conditions**

- Drop fully covered entries and preserve portions strictly before and after the removed inclusive interval as separate rows, left first.
- Replace the table and save with `from_share_transfer` enabled.

**Steps**

1. Rebuild the holder's balances in order.
2. Preserve disjoint and other-type entries.
3. Drop fully covered entries and preserve portions strictly before and after the removed inclusive interval as separate rows, left first.
4. Replace the table and save with `from_share_transfer` enabled.

**Porting notes**

- A read, rebuild and save can overwrite another transfer's concurrent edits. Lock affected registers consistently.

**Evidence** [share_transfer.py L255–309](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L255-L309) `ShareTransfer.remove_shares`; [share_transfer.py L311–320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L311-L320) `ShareTransfer.return_share_balance_entry`; [shareholder.py L68–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shareholder/shareholder.py#L68-L70) `Shareholder.before_save`

**Tests cited** `TestShareTransfer.test_shareholders_stay_protected_after_buyback`

---

<a id="e-acc-pinv-je-022"></a>

### E-ACC-PINV-JE-022 · Split valuation

`calculation` · trigger `called-by:remove_shares` · applies to Share Transfer · confidence high

Each surviving fragment keeps its original rate and the transfer share type. Initial value uses the transfer rate, but holder save recalculates using the fragment rate. No state markers are copied.

**Steps**

1. Each surviving fragment keeps its original rate and the transfer share type.
2. Initial value uses the transfer rate, but holder save recalculates using the fragment rate.
3. No state markers are copied.

**Edge cases**

- A retained fragment can have a different rate from the transfer. Saving the holder replaces its provisional value.

**Formula**

`no_of_shares` = `to_no` − `from_no` + 1

**Evidence** [share_transfer.py L311–320](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/share_transfer/share_transfer.py#L311-L320) `ShareTransfer.return_share_balance_entry`; [shareholder.py L68–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shareholder/shareholder.py#L68-L70) `Shareholder.before_save`

---

<a id="e-acc-pinv-je-026"></a>

### E-ACC-PINV-JE-026 · Holder presentation

`state` · trigger `client` · applies to Shareholder · confidence high

Clear and hide contacts for local holders. For saved company holders hide company, otherwise render contacts. A non-null defined folio locks title, folio and company, hides contact creation and editing and offers both balance and ledger reports filtered by holder. Validation serializes displayed contact boxes into `contact_list` after removing the edit label.

**Conditions**

- For saved company holders hide company, otherwise render contacts.
- Validation serializes displayed contact boxes into `contact_list` after removing the edit label.

**Steps**

1. Clear and hide contacts for local holders.
2. For saved company holders hide company, otherwise render contacts.
3. A non-null defined folio locks title, folio and company, hides contact creation and editing and offers both balance and ledger reports filtered by holder.
4. Validation serializes displayed contact boxes into `contact_list` after removing the edit label.

**Evidence** [shareholder.js L4–50](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/shareholder/shareholder.js#L4-L50) `<module>`

---

<a id="e-acc-pinv-je-027"></a>

### E-ACC-PINV-JE-027 · Template account type

`validation` · trigger `validate` · applies to Journal Entry Template · confidence high

For each template row with party type, look up the cached account type and permit only Receivable or Payable. Skip this test for missing party types.

**Conditions**

- For each template row with party type, look up the cached account type and permit only Receivable or Payable.
- Skip this test for missing party types.

**Refused when**

- An incompatible type identifies the row and account and limits parties to trade accounts.

**Evidence** [journal_entry_template.py L46–47](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template/journal_entry_template.py#L46-L47) `JournalEntryTemplate.validate`; [journal_entry_template.py L49–61](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template/journal_entry_template.py#L49-L61) `JournalEntryTemplate.validate_party`

---

<a id="e-acc-pinv-je-028"></a>

### E-ACC-PINV-JE-028 · Template party dependency

`validation` · trigger `validate` · applies to Journal Entry Template · confidence high

A template party requires a party type on that row. An absent party passes this dependency.

**Conditions**

- An absent party passes this dependency.

**Refused when**

- An untyped party requires selecting its type for the identified row and account.

**Evidence** [journal_entry_template.py L63–68](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template/journal_entry_template.py#L63-L68) `JournalEntryTemplate.validate_party`

---

<a id="e-acc-pinv-je-029"></a>

### E-ACC-PINV-JE-029 · Template series source

`integration` · trigger `api:erpnext.accounts.doctype.journal_entry_template.journal_entry_template.get_naming_series` · applies to Journal Entry Template · confidence high

Return the `naming_series` options directly from Journal Entry metadata for use by templates.

**Porting notes**

- The framework exposes this method to remote callers. Apply the documented permission checks on the server.

**Evidence** [journal_entry_template.py L71–73](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template/journal_entry_template.py#L71-L73) `get_naming_series`

---

<a id="e-acc-pinv-je-030"></a>

### E-ACC-PINV-JE-030 · Template initialization

`defaulting` · trigger `client` · applies to Journal Entry Template · confidence high

Install dimension filters on load. Only new templates request journal series and, on a nonempty response, split by newline and default to the first option.

**Conditions**

- Only new templates request journal series and, on a nonempty response, split by newline and default to the first option.

**Steps**

1. Install dimension filters on load.
2. Only new templates request journal series and, on a nonempty response, split by newline and default to the first option.

**Evidence** [journal_entry_template.js L4–20](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template/journal_entry_template.js#L4-L20) `<module>`

---

<a id="e-acc-pinv-je-031"></a>

### E-ACC-PINV-JE-031 · Template filters

`defaulting` · trigger `client` · applies to Journal Entry Template · confidence high

Refresh applies model defaults. Select company leaf accounts and, unless `multi_currency` is enabled, restrict currency to company default or null. Filter projects by company and additionally by party for Customer rows. Query party types by row account.

**Conditions**

- Select company leaf accounts and, unless `multi_currency` is enabled, restrict currency to company default or null.

**Steps**

1. Refresh applies model defaults.
2. Select company leaf accounts and, unless `multi_currency` is enabled, restrict currency to company default or null.
3. Filter projects by company and additionally by party for Customer rows.
4. Query party types by row account.

**Evidence** [journal_entry_template.js L21–66](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template/journal_entry_template.js#L21-L66) `<module>`

---

<a id="e-acc-pinv-je-032"></a>

### E-ACC-PINV-JE-032 · Voucher switch

`defaulting` · trigger `client` · applies to Journal Entry Template · confidence high

Leave rows alone without company. Otherwise clear all accounts on voucher change. For Bank Entry or Cash Entry request the corresponding company default and append its account only on a nonempty response. Other types remain cleared.

**Conditions**

- Leave rows alone without company.
- Otherwise clear all accounts on voucher change.
- For Bank Entry or Cash Entry request the corresponding company default and append its account only on a nonempty response.

**Steps**

1. Leave rows alone without company.
2. Otherwise clear all accounts on voucher change.
3. For Bank Entry or Cash Entry request the corresponding company default and append its account only on a nonempty response.
4. Other types remain cleared.

**Evidence** [journal_entry_template.js L67–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry_template/journal_entry_template.js#L67-L111) `<module>`

---

<a id="e-acc-pinv-je-033"></a>

### E-ACC-PINV-JE-033 · Opening portfolio

`report` · trigger `onload` · applies to Opening Invoice Creation Tool · confidence high

Load summary, maxima and temporary account. With no visible companies return null summary and maxima. For each sales and purchase invoice type group submitted opening invoices by visible company, count invoices and total outstanding in company currency. Escape company keys for display. The merging of the two type totals into the returned summary is described in [E-ACC-PINV-JE-034](/kb/rules/e-acc-pinv-je-1/#e-acc-pinv-je-034).

**Conditions**

- The opening tool loads its invoice summary.
- With no visible companies return null summary and maxima.
- For each sales and purchase invoice type group submitted opening invoices by visible company, count invoices and total outstanding in company currency.

**Refused when**

- Loading the tool with a selected company is refused when the user may not read that company.
- Loading the tool with a selected company is refused when the company has no account of type Temporary.

**Edge cases**

- When the user cannot see any companies, both summary and maxima are absent.

**Formula**

Sum `outstanding_amount` unchanged when `party_account_currency` equals `default_currency`, otherwise sum `outstanding_amount` × `conversion_rate`.

**Evidence** [opening_invoice_creation_tool.py L43–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L43-L48) `OpeningInvoiceCreationTool.onload`; [opening_invoice_creation_tool.py L76–114](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L76-L114) `OpeningInvoiceCreationTool.get_opening_invoice_summary`; [opening_invoice_creation_tool.py L385–394](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L385-L394) `get_temporary_opening_account`

**Tests cited** `TestOpeningInvoiceCreationTool.test_explicit_foreign_currency_and_summary`, `TestOpeningInvoiceCreationTool.test_summary_does_not_convert_company_currency_receivable_twice`, `TestOpeningInvoiceCreationTool.test_invoice_summary_shows_permitted_companies`

---

<a id="e-acc-pinv-je-034"></a>

### E-ACC-PINV-JE-034 · Dashboard scales

`calculation` · trigger `called-by:get_opening_invoice_summary` · applies to Opening Invoice Creation Tool · confidence high

Merge each type's totals and company currency under that company. Per type collect only nonzero paid and outstanding values. Omit scales if both collections are empty, otherwise use zero for an empty side. The query supplies no paid figure.

**Conditions**

- The opening tool loads its invoice summary.
- Merge each type's totals and company currency under that company.
- Per type collect only nonzero paid and outstanding values.
- Omit scales if both collections are empty, otherwise use zero for an empty side.

**Steps**

1. Merge each type's totals and company currency under that company.
2. Per type collect only nonzero paid and outstanding values.
3. Omit scales if both collections are empty, otherwise use zero for an empty side.
4. The query supplies no paid figure.

**Formula**

`max_paid` and `max_due` are separate maxima of the collected values.

**Evidence** [opening_invoice_creation_tool.py L51–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L51-L74) `OpeningInvoiceCreationTool.get_opening_invoice_summary`; [opening_invoice_creation_tool.py L51–74](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L51-L74) `OpeningInvoiceCreationTool.get_opening_invoice_summary.prepare_invoice_summary`; [opening_invoice_creation_tool.py L95–99](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L95-L99) `OpeningInvoiceCreationTool.get_opening_invoice_summary`

**Tests cited** `TestOpeningInvoiceCreationTool.test_explicit_foreign_currency_and_summary`

---

<a id="e-acc-pinv-je-035"></a>

### E-ACC-PINV-JE-035 · Import company

`validation` · trigger `api:erpnext.accounts.doctype.opening_invoice_creation_tool.opening_invoice_creation_tool.OpeningInvoiceCreationTool.make_invoices` · applies to Opening Invoice Creation Tool · confidence high

The POST operation validates company before constructing any invoice. It cannot start without a selected company.

**Conditions**

- The POST operation validates company before constructing any invoice.
- It cannot start without a selected company.

**Refused when**

- Missing company requires a company selection.

**Porting notes**

- The framework exposes this method to remote callers. Apply the documented permission checks on the server.

**Evidence** [opening_invoice_creation_tool.py L116–118](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L116-L118) `OpeningInvoiceCreationTool.validate_company`; [opening_invoice_creation_tool.py L299–302](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L299-L302) `OpeningInvoiceCreationTool.make_invoices`

---

<a id="e-acc-pinv-je-036"></a>

### E-ACC-PINV-JE-036 · Normalize openings

`defaulting` · trigger `called-by:get_invoices` · applies to Opening Invoice Creation Tool · confidence high

For each opening row the tool substitutes one for a null or empty quantity. It converts other quantities numerically and rejects nonfinite or nonpositive values. The tool fills missing currency from the company, missing account from the temporary account lookup and missing item name with an opening item label. Each absent date defaults independently to today. The tool sets the party type to Customer for Sales and Supplier otherwise. For a missing account the lookup returns nothing without company. Otherwise it checks Company read access and takes the first Temporary account for that company without explicit order or leaf filter. A supplied account bypasses this lookup.

**Conditions**

- The tool prepares each nonempty row before mandatory checks.
- Only a missing account triggers the company lookup.

**Steps**

1. Default null or empty quantity to one and convert other inputs to numbers.
2. Fill missing currency from company, account from temporary lookup, item name with an opening item label and both missing dates independently with today.
3. Force Customer for Sales and Supplier otherwise.

**Refused when**

- A nonfinite or nonpositive quantity requires a positive number on the indicated row.
- The fallback denies users without read access to the selected company.
- If the company lacks a Temporary account, the operator must add one.

**Edge cases**

- A zero quantity is invalid. Only null and empty inputs receive the default.

**Evidence** [opening_invoice_creation_tool.py L120–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L120-L131) `OpeningInvoiceCreationTool.set_missing_values`; [opening_invoice_creation_tool.py L170–175](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L170-L175) `OpeningInvoiceCreationTool.get_invoices`; [opening_invoice_creation_tool.py L385–394](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L385-L394) `get_temporary_opening_account`

**Tests cited** `TestOpeningInvoiceCreationTool.test_party_currency_does_not_change_company_currency_amount`, `TestOpeningInvoiceCreationTool.test_explicit_foreign_currency_and_summary`, `TestOpeningInvoiceCreationTool.test_invalid_quantity_is_rejected_before_import`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-pinv-je-037"></a>

### E-ACC-PINV-JE-037 · Resolve party

`validation` · trigger `called-by:get_invoices` · applies to Opening Invoice Creation Tool · confidence high

When `create_missing_party` is enabled, a row needs a party ID or a party name. A missing ID is resolved from the name, and the resulting ID is saved on the row. Any populated ID, including one just resolved, is then checked for existence in the party type; if it does not exist it is treated as a display name and resolved again. Party resolution can create and save a new party ([E-ACC-PINV-JE-040](/kb/rules/e-acc-pinv-je-1/#e-acc-pinv-je-040)) before the outstanding amount and temporary account of the row are checked. When the option is off, the ID is mandatory and must exist.

**Conditions**

- With `create_missing_party` enabled use the name when ID is absent and resolve a nonexistent ID as a name.
- Otherwise require an existing ID.

**Refused when**

- Creation enabled without either value requires a name or ID.
- Creation disabled without ID requires an ID.
- Creation disabled with an unknown ID reports the missing party.

**Evidence** [opening_invoice_creation_tool.py L133–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L133-L152) `OpeningInvoiceCreationTool.validate_mandatory_invoice_fields`; [opening_invoice_creation_tool.py L153–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L153-L156) `OpeningInvoiceCreationTool.validate_mandatory_invoice_fields`; [opening_invoice_creation_tool.py L133–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L133-L142) `OpeningInvoiceCreationTool.validate_mandatory_invoice_fields`; [opening_invoice_creation_tool.py L134–134](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L134-L134) `OpeningInvoiceCreationTool.validate_mandatory_invoice_fields`; [opening_invoice_creation_tool.py L138–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L138-L142) `OpeningInvoiceCreationTool.validate_mandatory_invoice_fields`

**Tests cited** `TestOpeningInvoiceCreationTool.test_existing_party_name_is_reused`, `TestOpeningInvoiceCreationTool.test_ambiguous_party_name_requires_party_id`

---

<a id="e-acc-pinv-je-038"></a>

### E-ACC-PINV-JE-038 · Opening account and value

`validation` · trigger `called-by:get_invoices` · applies to Opening Invoice Creation Tool · confidence high

Require truthy outstanding amount and temporary account on each row, then check the cached account type. Zero fails but this check does not exclude negative amounts.

**Conditions**

- Require truthy outstanding amount and temporary account on each row, then check the cached account type.
- Zero fails but this check does not exclude negative amounts.

**Refused when**

- A missing value identifies the row and required amount or account.
- A non-Temporary account requires a temporary one.

**Edge cases**

- The amount check excludes zero but permits a negative opening amount.

**Evidence** [opening_invoice_creation_tool.py L154–159](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L154-L159) `OpeningInvoiceCreationTool.validate_mandatory_invoice_fields`; [opening_invoice_creation_tool.py L161–168](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L161-L168) `OpeningInvoiceCreationTool.validate_temporary_opening_account`

**Tests cited** `TestOpeningInvoiceCreationTool.test_opening_invoice_requires_temporary_account_type`

---

<a id="e-acc-pinv-je-039"></a>

### E-ACC-PINV-JE-039 · Prepare batch

`integration` · trigger `called-by:make_invoices` · applies to Opening Invoice Creation Tool · confidence high

Ignore empty rows. For every other row apply defaults, validate mandatory inputs and construct the invoice. If cached company details exist add row currency and default letterhead. Collect the full list before import.

**Conditions**

- For every other row apply defaults, validate mandatory inputs and construct the invoice.
- If cached company details exist add row currency and default letterhead.
- Collect the full list before import.

**Steps**

1. Ignore empty rows.
2. For every other row apply defaults, validate mandatory inputs and construct the invoice.
3. If cached company details exist add row currency and default letterhead.
4. Collect the full list before import.

**Evidence** [opening_invoice_creation_tool.py L170–194](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L170-L194) `OpeningInvoiceCreationTool.get_invoices`

**Tests cited** `TestOpeningInvoiceCreationTool.test_opening_sales_invoice_creation`, `TestOpeningInvoiceCreationTool.test_opening_purchase_invoice_creation`

---

<a id="e-acc-pinv-je-040"></a>

### E-ACC-PINV-JE-040 · Find or create party

`permission` · trigger `called-by:validate_mandatory_invoice_fields` · applies to Opening Invoice Creation Tool · confidence high

Search the permitted party list by exact type-specific name, requesting at most two IDs. Reuse a unique match. For no match create a customer by name or a supplier by name and default group. Save bypassing mandatory fields with normal permission handling and return the ID.

**Conditions**

- For no match create a customer by name or a supplier by name and default group.
- Save bypassing mandatory fields with normal permission handling and return the ID.

**Settings**

- Buying Settings `supplier_group` supplies new suppliers.

**Refused when**

- Multiple matches require explicit party ID.
- A new supplier without a default group requires configuring Buying Settings.

**Porting notes**

- The search is permission filtered. An invisible existing party may not prevent creation.

**Evidence** [opening_invoice_creation_tool.py L196–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L196-L222) `OpeningInvoiceCreationTool.add_party`

**Tests cited** `TestOpeningInvoiceCreationTool.test_existing_party_name_is_reused`, `TestOpeningInvoiceCreationTool.test_ambiguous_party_name_requires_party_id`, `TestOpeningInvoiceCreationTool.test_missing_party_creation_requires_permission`

---

<a id="e-acc-pinv-je-041"></a>

### E-ACC-PINV-JE-041 · Opening item

`defaulting` · trigger `called-by:get_invoice_dict` · applies to Opening Invoice Creation Tool · confidence high

Use row cost center or company default. Use the temporary account as customer income or otherwise expense. Set default stock unit, conversion factor one, row item name or opening label, row project before tool project and every row dimension. The dimension loop only includes enabled fields. Stock Settings supplies the unit when configured, otherwise the fallback is defined in [E-ACC-PINV-JE-649](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-649).

**Conditions**

- Use row cost center or company default.
- Use the temporary account as customer income or otherwise expense.
- Set default stock unit, conversion factor one, row item name or opening label, row project before tool project and every row dimension.

**Steps**

1. Use row cost center or company default.
2. Use the temporary account as customer income or otherwise expense.
3. Set default stock unit, conversion factor one, row item name or opening label, row project before tool project and every row dimension.

**Refused when**

- If neither cost center exists require the company default.

**Evidence** [opening_invoice_creation_tool.py L224–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L224-L237) `OpeningInvoiceCreationTool.get_invoice_dict`; [opening_invoice_creation_tool.py L224–237](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L224-L237) `OpeningInvoiceCreationTool.get_invoice_dict.get_item_dict`; [opening_invoice_creation_tool.py L251–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L251-L268) `OpeningInvoiceCreationTool.get_invoice_dict`; [opening_invoice_creation_tool.py L251–268](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L251-L268) `OpeningInvoiceCreationTool.get_invoice_dict.get_item_dict`; [accounting_dimension.py L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L301-L315) `get_accounting_dimensions`; [utils.py L935–954](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L935-L954) `get_default_stock_uom`

**Tests cited** `TestOpeningInvoiceCreationTool.test_opening_invoice_with_accounting_dimension`, `TestOpeningInvoiceCreationTool.test_opening_entry_project_linking`

---

<a id="e-acc-pinv-je-042"></a>

### E-ACC-PINV-JE-042 · Preserve imported value

`calculation` · trigger `called-by:get_invoice_dict` · applies to Opening Invoice Creation Tool · confidence high

Round outstanding to invoice item amount precision in row currency. Round the quotient by quantity to rate precision in that currency. If quantity changes at quantity precision or rounded extended value differs from the rounded target, put original quantity in the description and use one unit at target value. Otherwise retain quantity and rounded rate. The final unit rate is written as numeric zero when it is falsy.

**Conditions**

- If quantity changes at quantity precision or rounded extended value differs from the rounded target, put original quantity in the description and use one unit at target value.
- Otherwise retain quantity and rounded rate.

**Steps**

1. Round outstanding to invoice item amount precision in row currency.
2. Round the quotient by quantity to rate precision in that currency.
3. If quantity changes at quantity precision or rounded extended value differs from the rounded target, put original quantity in the description and use one unit at target value.
4. Otherwise retain quantity and rounded rate.

**Edge cases**

- A rounded rate can change the extended value even when the quantity itself is representable.

**Formula**

rate = round(round(`outstanding_amount`, amount precision) / qty, rate precision)

**Evidence** [opening_invoice_creation_tool.py L238–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L238-L249) `OpeningInvoiceCreationTool.get_invoice_dict`; [opening_invoice_creation_tool.py L238–249](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L238-L249) `OpeningInvoiceCreationTool.get_invoice_dict.get_item_dict`; [opening_invoice_creation_tool.py L240–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L240-L256) `OpeningInvoiceCreationTool.get_invoice_dict.get_item_dict`

**Tests cited** `TestOpeningInvoiceCreationTool.test_quantity_rounding_preserves_opening_amount`

---

<a id="e-acc-pinv-je-043"></a>

### E-ACC-PINV-JE-043 · Opening header

`defaulting` · trigger `called-by:get_invoices` · applies to Opening Invoice Creation Tool · confidence high

Create a single-item Sales Invoice for Sales or Purchase Invoice otherwise. Set opening and explicit posting time, disable point of sale, stock update and rounded total. Copy company, header cost center, dates, party under normalized type and invoice number. For purchases copy a supplied supplier invoice date to `bill_date`. Prefer tool dimensions over item dimensions. Only enabled dimension field names participate.

**Conditions**

- Create a single-item Sales Invoice for Sales or Purchase Invoice otherwise.
- Copy company, header cost center, dates, party under normalized type and invoice number.

**Steps**

1. Create a single-item Sales Invoice for Sales or Purchase Invoice otherwise.
2. Set opening and explicit posting time, disable point of sale, stock update and rounded total.
3. Copy company, header cost center, dates, party under normalized type and invoice number.
4. For purchases copy a supplied supplier invoice date to `bill_date`.
5. Prefer tool dimensions over item dimensions.

**Evidence** [opening_invoice_creation_tool.py L270–297](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L270-L297) `OpeningInvoiceCreationTool.get_invoice_dict`; [accounting_dimension.py L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L301-L315) `get_accounting_dimensions`

**Tests cited** `TestOpeningInvoiceCreationTool.test_opening_sales_invoice_creation`, `TestOpeningInvoiceCreationTool.test_opening_purchase_invoice_creation`, `TestOpeningInvoiceCreationTool.test_opening_invoice_with_accounting_dimension`

---

<a id="e-acc-pinv-je-045"></a>

### E-ACC-PINV-JE-045 · Insert opening invoices

`automation` · trigger `called-by:make_invoices` · applies to Opening Invoice Creation Tool · confidence high

For each invoice create a savepoint with an eight-character random suffix. Use supplied invoice number as explicit name when present. Ignore mandatory fields, suppress automatic taxes, insert and submit. Commit each success outside tests, collect its name and publish progress. Error handling, progress and the returned names are described in [E-ACC-PINV-JE-046](/kb/rules/e-acc-pinv-je-1/#e-acc-pinv-je-046).

**Conditions**

- For each invoice create a savepoint with an eight-character random suffix.
- Use supplied invoice number as explicit name when present.
- Commit each success outside tests, collect its name and publish progress.

**Steps**

1. For each invoice create a savepoint with an eight-character random suffix.
2. Use supplied invoice number as explicit name when present.
3. Ignore mandatory fields, suppress automatic taxes, insert and submit.
4. Commit each success outside tests, collect its name and publish progress.

**Evidence** [opening_invoice_creation_tool.py L326–353](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L326-L353) `start_import`

**Tests cited** `TestOpeningInvoiceCreationTool.test_renaming_of_invoice_using_invoice_number_field`, `TestOpeningInvoiceCreationTool.test_opening_invoice_creation_without_taxes`

---

<a id="e-acc-pinv-je-046"></a>

### E-ACC-PINV-JE-046 · Import failures and progress

`automation` · trigger `called-by:start_import` · applies to Opening Invoice Creation Tool · confidence high

When inserting or submitting one opening invoice raises an error, the importer counts it, rolls back the whole open transaction (the savepoint created for the invoice is not named in the rollback), logs the error against the document and publishes progress. Progress carries the one-based count, total and invoice type to the session user, with the cumulative error count only on the last item. After the loop, if there were errors, a warning gives their number and points to the error log. The names of the successful invoices are returned.

**Conditions**

- On exception increment failures, roll back without specifying the savepoint, log against the document and publish progress.
- Report one-based count, total and invoice type to the session user, including cumulative errors only on the last item.
- Warn with error count and log link after failures and return successful names.

**Steps**

1. On exception increment failures, roll back without specifying the savepoint, log against the document and publish progress.
2. Report one-based count, total and invoice type to the session user, including cumulative errors only on the last item.
3. Warn with error count and log link after failures and return successful names.

**Edge cases**

- There is no targeted rollback here, so uncommitted prior work may be lost.
- Outside tests each success is committed, so the rollback discards the failed invoice and anything else not yet committed, such as parties created while the rows were prepared or error logs of earlier failures.
- The logging step refers to the document variable; if building the very first document fails, that variable does not exist and the whole batch aborts, and if a later document cannot be built the error is logged against the previous one.

**Porting notes**

- The savepoint name is never passed to rollback. A failure before document construction can also leave the error handler without a current document.

**Evidence** [opening_invoice_creation_tool.py L354–367](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L354-L367) `start_import`; [opening_invoice_creation_tool.py L370–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L370-L381) `publish`; [opening_invoice_creation_tool.py L339–358](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L339-L358) `start_import`; [opening_invoice_creation_tool.py L138–142](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L138-L142) `OpeningInvoiceCreationTool.validate_mandatory_invoice_fields`; [opening_invoice_creation_tool.py L302–304](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L302-L304) `OpeningInvoiceCreationTool.make_invoices`

---

<a id="e-acc-pinv-je-047"></a>

### E-ACC-PINV-JE-047 · Temporary lookup

`permission` · trigger `api:erpnext.accounts.doctype.opening_invoice_creation_tool.opening_invoice_creation_tool.get_temporary_opening_account` · applies to Opening Invoice Creation Tool · confidence high

Return nothing without company. Otherwise require company read permission and return the first account name matching company and Temporary type. No explicit order or group exclusion is applied.

**Conditions**

- Return nothing without company.
- Otherwise require company read permission and return the first account name matching company and Temporary type.

**Refused when**

- Missing company read access denies lookup.
- No matching account requires creating a temporary opening account.

**Porting notes**

- The framework exposes this method to remote callers. Apply the documented permission checks on the server.

**Evidence** [opening_invoice_creation_tool.py L384–394](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.py#L384-L394) `get_temporary_opening_account`

**Tests cited** `TestOpeningInvoiceCreationTool.test_temporary_opening_account_needs_company_read`

---

<a id="e-acc-pinv-je-048"></a>

### E-ACC-PINV-JE-048 · Opening filters

`defaulting` · trigger `client` · applies to Opening Invoice Creation Tool · confidence high

Limit party types to customers and suppliers. With company selected scope header and row projects and leaf cost centers to company and row accounts to its Temporary leaves. Company changes fetch a new temporary default, refresh rows on success and update dimensions.

**Conditions**

- With company selected scope header and row projects and leaf cost centers to company and row accounts to its Temporary leaves.
- Company changes fetch a new temporary default, refresh rows on success and update dimensions.

**Steps**

1. Limit party types to customers and suppliers.
2. With company selected scope header and row projects and leaf cost centers to company and row accounts to its Temporary leaves.
3. Company changes fetch a new temporary default, refresh rows on success and update dimensions.

**Evidence** [opening_invoice_creation_tool.js L4–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.js#L4-L16) `<module>`; [opening_invoice_creation_tool.js L84–131](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.js#L84-L131) `<module>`

---

<a id="e-acc-pinv-je-049"></a>

### E-ACC-PINV-JE-049 · Opening grid

`defaulting` · trigger `client` · applies to Opening Invoice Creation Tool · confidence high

Changing invoice type clears rows and switches customer or supplier labels. New rows prefer header project and cost center then copy missing choices from the first row. Refresh fills missing temporary account, cost center and company currency, forcing party type by invoice type. Allow editable names and optional IDs only for missing-party creation. Party selection fetches the corresponding name or clears it when absent.

**Conditions**

- New rows prefer header project and cost center then copy missing choices from the first row.
- Refresh fills missing temporary account, cost center and company currency, forcing party type by invoice type.
- Allow editable names and optional IDs only for missing-party creation.
- Party selection fetches the corresponding name or clears it when absent.

**Steps**

1. Changing invoice type clears rows and switches customer or supplier labels.
2. New rows prefer header project and cost center then copy missing choices from the first row.
3. Refresh fills missing temporary account, cost center and company currency, forcing party type by invoice type.
4. Allow editable names and optional IDs only for missing-party creation.
5. Party selection fetches the corresponding name or clears it when absent.

**Evidence** [opening_invoice_creation_tool.js L133–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.js#L133-L137) `<module>`; [opening_invoice_creation_tool.js L160–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.js#L160-L220) `<module>`; [opening_invoice_creation_tool.js L224–254](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.js#L224-L254) `<module>`

---

<a id="e-acc-pinv-je-050"></a>

### E-ACC-PINV-JE-050 · Import interaction

`automation` · trigger `client` · applies to Opening Invoice Creation Tool · confidence high

On form setup the accounting dimensions visible to the user (excluding Project) are fetched, and the dimension fields of the form and of its child tables are filtered according to the accounts entered and the company. Default dimension values for the company are written only when the record is new (`is_new`) and the company and its defaults are present; they are written to header fields that exist, and to rows of a table named `items` or `accounts`, so the `invoices` rows of this tool are not filled by this step. Disable saving and invoke `make_invoices` with the form frozen. When idle show available summaries linking to submitted opening lists by company and type. Reset the dashboard on first progress, show the intermediate completion percentage and clear progress after 1500 milliseconds on completion. Clear the rows only when completion had no errors.

**Conditions**

- The form is being set up or refreshed, or a progress event arrives.
- Dimension defaults need a new record, a selected company and defaults for that company.

**Steps**

1. Fetch dimensions and apply dimension filters and defaults.
2. Disable saving and invoke `make_invoices` with the form frozen.
3. When idle show available summaries linking to submitted opening lists by company and type.
4. Reset the dashboard on first progress, show the intermediate completion percentage and clear progress after 1500 milliseconds on completion.
5. Clear the rows only when completion had no errors.

**Edge cases**

- The default-value step requires a new, unsaved record. This tool is a single-record document (`issingle`), so under the framework's usual loading of single records the step is expected not to run.

**Open questions**

- Whether the framework ever marks this single-record form as new cannot be shown from the cited code.

**Formula**

Progress percentage = count / total × 100

**Evidence** [opening_invoice_creation_tool.js L18–82](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.js#L18-L82) `<module>`; [opening_invoice_creation_tool.js L139–158](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.js#L139-L158) `<module>`; [dimension_tree_filter.js L4–110](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils/dimension_tree_filter.js#L4-L110) `<module>`; [form.js L1791–1793](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/public/js/frappe/form/form.js#L1791-L1793) `<module>`; [opening_invoice_creation_tool.json L91–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/opening_invoice_creation_tool/opening_invoice_creation_tool.json#L91-L92) `<module>`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="e-acc-pinv-je-051"></a>

### E-ACC-PINV-JE-051 · Rounding tolerance

`validation` · trigger `validate` · applies to Exchange Rate Revaluation · confidence high

Validate `rounding_loss_allowance` before totaling results. Allow zero and all positive values strictly below one.

**Conditions**

- Validate `rounding_loss_allowance` before totaling results.
- Allow zero and all positive values strictly below one.

**Refused when**

- A negative allowance or one at least unity requires a value within the permitted interval.

**Evidence** [exchange_rate_revaluation.py L42–44](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L42-L44) `ExchangeRateRevaluation.validate`; [exchange_rate_revaluation.py L46–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L46-L48) `ExchangeRateRevaluation.validate_rounding_loss_allowance`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-pinv-je-052"></a>

### E-ACC-PINV-JE-052 · Gain categories

`calculation` · trigger `validate` · applies to Exchange Rate Revaluation · confidence high

For ordinary rows subtract old from new base balance after rounding each to its own field precision. Preserve supplied gains on `zero_balance` rows. Sum gains at row gain precision into booked for flagged rows and unbooked otherwise, starting at zero. Round the combined sum to header precision. The booked and unbooked figures (`gain_loss_booked`, `gain_loss_unbooked`) are stored as the plain sums and are not rounded again at header precision. For a row that is not flagged, any `gain_loss` value held before validation is overwritten.

**Conditions**

- For ordinary rows subtract old from new base balance after rounding each to its own field precision.
- Sum gains at row gain precision into booked for flagged rows and unbooked otherwise, starting at zero.

**Steps**

1. For ordinary rows subtract old from new base balance after rounding each to its own field precision.
2. Preserve supplied gains on `zero_balance` rows.
3. Sum gains at row gain precision into booked for flagged rows and unbooked otherwise, starting at zero.
4. Round the combined sum to header precision.

**Formula**

`total_gain_loss` = round(`gain_loss_booked` + `gain_loss_unbooked`, header precision)

**Evidence** [exchange_rate_revaluation.py L50–71](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L50-L71) `ExchangeRateRevaluation.set_total_gain_loss`

**Tests cited** `TestExchangeRateRevaluation.test_01_revaluation_of_forex_balance`, `TestExchangeRateRevaluation.test_02_accounts_only_with_base_currency_balance`, `TestExchangeRateRevaluation.test_03_accounts_only_with_account_currency_balance`

---

<a id="e-acc-pinv-je-053"></a>

### E-ACC-PINV-JE-053 · Prune unchanged accounts

`validation` · trigger `before_submit` · applies to Exchange Rate Revaluation · confidence high

Retain only rows with truthy gain or loss before submission. Whenever any survive, display a removal alert even if none was removed.

**Conditions**

- Retain only rows with truthy gain or loss before submission.
- Whenever any survive, display a removal alert even if none was removed.

**Refused when**

- An empty result requires at least one gain or loss.

**Edge cases**

- A nonempty surviving table triggers the alert even when the removed count is zero.

**Evidence** [exchange_rate_revaluation.py L77–78](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L77-L78) `ExchangeRateRevaluation.before_submit`; [exchange_rate_revaluation.py L80–90](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L80-L90) `ExchangeRateRevaluation.remove_accounts_without_gain_loss`

---

<a id="e-acc-pinv-je-054"></a>

### E-ACC-PINV-JE-054 · Revaluation link exclusions

`state` · trigger `on_cancel` · applies to Exchange Rate Revaluation · confidence high

On cancellation exclude general and payment ledger entries from linked document checking. This hook creates no reversing document.

**Conditions**

- On cancellation exclude general and payment ledger entries from linked document checking.

**Steps**

1. On cancellation exclude general and payment ledger entries from linked document checking.
2. This hook creates no reversing document.

**Evidence** [exchange_rate_revaluation.py L92–93](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L92-L93) `ExchangeRateRevaluation.on_cancel`

---

<a id="e-acc-pinv-je-055"></a>

### E-ACC-PINV-JE-055 · Confirm posting

`calculation` · trigger `api:erpnext.accounts.doctype.exchange_rate_revaluation.exchange_rate_revaluation.ExchangeRateRevaluation.check_journal_and_reversal` · applies to Exchange Rate Revaluation · confidence high

Resolve the unrealized gain and loss account and find the distinct journals with submitted child rows referencing this revaluation and a null `reversal_of`. With no such journal `journals_posted` is false. Otherwise it is true only if the uncancelled ledger net of those journals on that account equals `total_gain_loss` exactly. Separately, `reversals_posted` is true as soon as any journal with a submitted row referencing this revaluation has `reversal_of` set, and false otherwise. Both flags are returned.

**Conditions**

- Original journals are those with a null `reversal_of`.
- Reversal journals are those with `reversal_of` set.

**Steps**

1. Find the submitted originals and, if any, compare their ledger net on the unrealized account with `total_gain_loss`.
2. Find submitted reversals by the same reference.
3. Return `journals_posted` and `reversals_posted`.

**Edge cases**

- A single submitted reversal journal marks reversals as posted even when other originals are not reversed.

**Porting notes**

- The framework exposes this method to remote callers. Apply the documented permission checks on the server.

**Formula**

Net = sum of credit − sum of debit.

**Evidence** [exchange_rate_revaluation.py L95–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L95-L156) `ExchangeRateRevaluation.check_journal_and_reversal`

**Tests cited** `TestExchangeRateRevaluation.test_05_revaluation_journal_reversal`

---

<a id="e-acc-pinv-je-056"></a>

### E-ACC-PINV-JE-056 · Detect reversal

`state` · trigger `api:erpnext.accounts.doctype.exchange_rate_revaluation.exchange_rate_revaluation.ExchangeRateRevaluation.check_journal_and_reversal` · applies to Exchange Rate Revaluation · confidence high

Set `reversals_posted` when any submitted journal row refers to this revaluation and its parent has a non-null `reversal_of`. Otherwise return false alongside the original posting indicator. No amount comparison applies to reversals.

**Conditions**

- Set `reversals_posted` when any submitted journal row refers to this revaluation and its parent has a non-null `reversal_of`.
- Otherwise return false alongside the original posting indicator.

**Steps**

1. Set `reversals_posted` when any submitted journal row refers to this revaluation and its parent has a non-null `reversal_of`.
2. Otherwise return false alongside the original posting indicator.
3. No amount comparison applies to reversals.

**Edge cases**

- A referenced reversal suffices without a comparison of the reversed and original amounts.

**Porting notes**

- The framework exposes this method to remote callers. Apply the documented permission checks on the server.

**Evidence** [exchange_rate_revaluation.py L96–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L96-L96) `ExchangeRateRevaluation.check_journal_and_reversal`; [exchange_rate_revaluation.py L137–156](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L137-L156) `ExchangeRateRevaluation.check_journal_and_reversal`

**Tests cited** `TestExchangeRateRevaluation.test_05_revaluation_journal_reversal`

---

<a id="e-acc-pinv-je-057"></a>

### E-ACC-PINV-JE-057 · Scheduled revaluation

`automation` · trigger `scheduler:daily_maintenance,weekly,monthly_long` · applies to Exchange Rate Revaluation · confidence high

For Daily, Weekly or Monthly matches enqueue each enabled company on the long queue. Build today's revaluation with zero allowance and append only calculated rows with nonzero gain or loss. With rows present save, submit and create journals. When enabled submit the returned regular journal first and zero-balance journal second, skipping missing names. Company defaults disable both automatic creation and submission. A company must match the exact frequency. When no gain survives the worker leaves the valuation unsaved.

**Conditions**

- Build today's revaluation with zero allowance and append only calculated rows with nonzero gain or loss.
- With rows present save, submit and create journals.
- When enabled submit the returned regular journal first and zero-balance journal second, skipping missing names.

**Steps**

1. For Daily, Weekly or Monthly matches enqueue each enabled company on the long queue.
2. Build today's revaluation with zero allowance and append only calculated rows with nonzero gain or loss.
3. With rows present save, submit and create journals.
4. When enabled submit the returned regular journal first and zero-balance journal second, skipping missing names.

**Settings**

- Company `auto_exchange_rate_revaluation` enables jobs at `auto_err_frequency`.
- Company `submit_err_jv` submits generated journals.

**Evidence** [exchange_rate_revaluation.py L158–163](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L158-L163) `ExchangeRateRevaluation.fetch_and_calculate_accounts_data`; [utils.py L2104–2160](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2104-L2160) `<module>`; [hooks.py L569–590](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L569-L590) `<module>`; [hooks.py L600–607](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/hooks.py#L600-L607) `<module>`; [company.json L855–872](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.json#L855-L872) `<module>`

---

<a id="e-acc-pinv-je-058"></a>

### E-ACC-PINV-JE-058 · Fetch valuation candidates

`integration` · trigger `api:erpnext.accounts.doctype.exchange_rate_revaluation.exchange_rate_revaluation.ExchangeRateRevaluation.get_accounts_data` · applies to Exchange Rate Revaluation · confidence high

The bulk fetch requires the company and the posting date (`posting_date`). It reads ledger balances with no account or party restriction, using the document allowance (`rounding_loss_allowance`), and calculates replacement balances. The calculation returns one row for every balance it receives, so an empty result can only mean that no balance was found. In that case the user is told that nothing outstanding was found, and the empty list is still returned. The other message, saying that found balances need no revaluation, can never be shown.

**Conditions**

- Company and posting date are both present.

**Steps**

1. Refuse when company or posting date is missing.
2. Read the balances and calculate the replacement balances.
3. When the result is empty, show the message and return the empty list.

**Refused when**

- Missing company or posting date requires both before retrieval.

**Edge cases**

- A result whose rows all have zero gain or loss is returned unchanged and without a message.

**Porting notes**

- The framework exposes this method to remote callers. Apply the documented permission checks on the server.

**Evidence** [exchange_rate_revaluation.py L73–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L73-L75) `ExchangeRateRevaluation.validate_mandatory`; [exchange_rate_revaluation.py L165–183](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L165-L183) `ExchangeRateRevaluation.get_accounts_data`; [exchange_rate_revaluation.py L351–356](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L351-L356) `ExchangeRateRevaluation.throw_invalid_response_message`; [exchange_rate_revaluation.py L283–285](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L283-L285) `ExchangeRateRevaluation.calculate_new_account_balance`; [exchange_rate_revaluation.py L310–311](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L310-L311) `ExchangeRateRevaluation.calculate_new_account_balance`

**Tests cited** `TestExchangeRateRevaluation.test_01_revaluation_of_forex_balance`

---

<a id="e-acc-pinv-je-059"></a>

### E-ACC-PINV-JE-059 · Account universe

`defaulting` · trigger `called-by:get_account_balance_from_gle` · applies to Exchange Rate Revaluation · confidence high

Without company or posting date there is no search. A supplied account bypasses discovery. Otherwise select company balance sheet leaves in Asset, Liability or Equity, excluding Stock and company currency, ordered by account name. The balance query and rounding applied to these accounts are described in [E-ACC-PINV-JE-060](/kb/rules/e-acc-pinv-je-1/#e-acc-pinv-je-060), [E-ACC-PINV-JE-061](/kb/rules/e-acc-pinv-je-1/#e-acc-pinv-je-061).

**Conditions**

- Without company or posting date there is no search.
- Otherwise select company balance sheet leaves in Asset, Liability or Equity, excluding Stock and company currency, ordered by account name.

**Steps**

1. Without company or posting date there is no search.
2. A supplied account bypasses discovery.
3. Otherwise select company balance sheet leaves in Asset, Liability or Equity, excluding Stock and company currency, ordered by account name.

**Evidence** [exchange_rate_revaluation.py L186–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L186-L214) `ExchangeRateRevaluation.get_account_balance_from_gle`

**Tests cited** `TestExchangeRateRevaluation.test_01_revaluation_of_forex_balance`

---

<a id="e-acc-pinv-je-060"></a>

### E-ACC-PINV-JE-060 · Balance snapshot

`calculation` · trigger `called-by:get_account_balance_from_gle` · applies to Exchange Rate Revaluation · confidence high

For selected accounts include uncancelled entries through posting date, applying supplied party and type independently. Group by account and party identity, treating empty party fields as null. Keep only unequal balances with at least one nonzero and order by account. Initially flag exactly one zero. The ledger query has no filter on finance book, company or opening flag, so entries of every finance book and opening entries count towards the balances of the selected accounts.

**Conditions**

- Keep only unequal balances with at least one nonzero and order by account.

**Steps**

1. For selected accounts include uncancelled entries through posting date, applying supplied party and type independently.
2. Group by account and party identity, treating empty party fields as null.
3. Keep only unequal balances with at least one nonzero and order by account.
4. Initially flag exactly one zero.

**Edge cases**

- Equal balances are excluded before tolerance processing, even if nonzero.

**Porting notes**

- Preserve null and empty identity grouping and evaluate the aggregate filter before tolerances.

**Open questions**

- The account selection excludes the type Stock with a not-equal test. Whether accounts whose type is stored as null rather than empty text are also excluded depends on the database.

**Formula**

In each currency balance equals summed debits minus summed credits.

**Evidence** [exchange_rate_revaluation.py L214–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L214-L253) `ExchangeRateRevaluation.get_account_balance_from_gle`; [exchange_rate_revaluation.py L201–208](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L201-L208) `ExchangeRateRevaluation.get_account_balance_from_gle`

**Tests cited** `TestExchangeRateRevaluation.test_01_revaluation_of_forex_balance`, `TestExchangeRateRevaluation.test_02_accounts_only_with_base_currency_balance`, `TestExchangeRateRevaluation.test_03_accounts_only_with_account_currency_balance`

---

<a id="e-acc-pinv-je-061"></a>

### E-ACC-PINV-JE-061 · Tolerance normalization

`calculation` · trigger `called-by:get_account_balance_from_gle` · applies to Exchange Rate Revaluation · confidence medium

When company, posting date and candidate accounts are present, convert the rounding allowance to a floating-point value before processing any ledger results. Round each side independently at currency precision, then replace each rounded value whose magnitude is at most the allowance with zero. Preserve larger rounded values. Set the residual flag (`zero_balance`) when either resulting balance is zero, including when both are zero. The shared precision is the integer currency precision default when present, including zero. Otherwise use the number format precision, defaulting to two decimal places.

**Conditions**

- Company, posting date and at least one candidate account are present.
- For each side, the absolute rounded balance must be at most the allowance for that side to be cleared.

**Steps**

1. Convert the supplied allowance before iterating over results.
2. Apply currency rounding followed by the inclusive threshold to account balance and then base balance.
3. Replace the flag using the two adjusted balances.

**Refused when**

- An unconverted null allowance reaching the numeric conversion causes a type error before the result can be returned. No application-level validation message is supplied here.

**Edge cases**

- The single-account preview defaults the optional allowance to null and forwards it without a numeric fallback. Conversion occurs even if the ledger query returned no balances.

**Open questions**

- Does the request framework normalize an omitted allowance before the preview receives it?

**Formula**

`zero_balance` is true when balance or `balance_in_account_currency` equals zero.

**Evidence** [exchange_rate_revaluation.py L255–272](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L255-L272) `ExchangeRateRevaluation.get_account_balance_from_gle`; [exchange_rate_revaluation.py L191–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L191-L195) `ExchangeRateRevaluation.get_account_balance_from_gle`; [exchange_rate_revaluation.py L214–214](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L214-L214) `ExchangeRateRevaluation.get_account_balance_from_gle`; [exchange_rate_revaluation.py L687–690](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L687-L690) `get_account_details`; [exchange_rate_revaluation.py L711–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L711-L718) `get_account_details`; [utils.py L1328–1334](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L1328-L1334) `get_currency_precision`

**Tests cited** `TestExchangeRateRevaluation.test_02_accounts_only_with_base_currency_balance`, `TestExchangeRateRevaluation.test_03_accounts_only_with_account_currency_balance`

---

<a id="e-acc-pinv-je-062"></a>

### E-ACC-PINV-JE-062 · Ordinary valuation

`calculation` · trigger `called-by:calculate_new_account_balance` · applies to Exchange Rate Revaluation · confidence high

Process unflagged balances first. Use base divided by account balance as current rate, falling back to zero on a zero divisor. Fetch account-to-company rate for posting date and preserve foreign balance. Multiply that balance by the new rate and subtract old base after rounding each base figure at the new base field's company-currency precision. The stored new base balance is the product before comparison rounding. Apply the dated rate selection in [E-ACC-PINV-JE-657](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-657) through [E-ACC-PINV-JE-659](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-659). No guard protects against a rate of zero. The shared lookup returns zero when fetching from a provider is disabled or fails after no stored or pegged rate was found. The new base balance is then zero and the whole old base balance is reported as a loss, or as a gain when it was negative. The lookup is called without a buying or selling side.

**Conditions**

- Multiply that balance by the new rate and subtract old base after rounding each base figure at the new base field's company-currency precision.

**Steps**

1. Process unflagged balances first.
2. Use base divided by account balance as current rate, falling back to zero on a zero divisor.
3. Fetch account-to-company rate for posting date and preserve foreign balance.
4. Multiply that balance by the new rate and subtract old base after rounding each base figure at the new base field's company-currency precision.

**Edge cases**

- A failed or disabled rate lookup values the foreign balance at zero.

**Formula**

`gain_loss` = round(`balance_in_account_currency` × `new_exchange_rate`) − round(balance)

**Evidence** [exchange_rate_revaluation.py L275–308](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L275-L308) `ExchangeRateRevaluation.calculate_new_account_balance`; [utils.py L136–137](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L136-L137) `get_exchange_rate`; [utils.py L203–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/utils.py#L203-L210) `get_exchange_rate`

**Tests cited** `TestExchangeRateRevaluation.test_01_revaluation_of_forex_balance`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-pinv-je-063"></a>

### E-ACC-PINV-JE-063 · Clear residuals

`calculation` · trigger `called-by:calculate_new_account_balance` · applies to Exchange Rate Revaluation · confidence high

For flagged rows reset both new balances and the new rate to zero. If base remains, use zero current rate and negate base rounded at new base precision. Otherwise obtain last ledger rate or zero and negate its product with account balance without further explicit rounding. A flagged row whose two balances were both cleared by the tolerance still goes through the last-rate lookup and ends with a gain of zero.

**Conditions**

- If base remains, use zero current rate and negate base rounded at new base precision.
- Otherwise obtain last ledger rate or zero and negate its product with account balance without further explicit rounding.

**Steps**

1. For flagged rows reset both new balances and the new rate to zero.
2. If base remains, use zero current rate and negate base rounded at new base precision.
3. Otherwise obtain last ledger rate or zero and negate its product with account balance without further explicit rounding.

**Edge cases**

- The lookup failure described in [E-ACC-PINV-JE-064](/kb/rules/e-acc-pinv-je-1/#e-acc-pinv-je-064) can also be raised by a row whose gain would be zero.

**Formula**

For zero base, `gain_loss` = −`current_exchange_rate` × `balance_in_account_currency`.

**Evidence** [exchange_rate_revaluation.py L275–281](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L275-L281) `ExchangeRateRevaluation.calculate_new_account_balance`; [exchange_rate_revaluation.py L310–349](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L310-L349) `ExchangeRateRevaluation.calculate_new_account_balance`; [exchange_rate_revaluation.py L318–330](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L318-L330) `ExchangeRateRevaluation.calculate_new_account_balance`

**Tests cited** `TestExchangeRateRevaluation.test_02_accounts_only_with_base_currency_balance`, `TestExchangeRateRevaluation.test_03_accounts_only_with_account_currency_balance`

---

<a id="e-acc-pinv-je-064"></a>

### E-ACC-PINV-JE-064 · Last ledger rate

`calculation` · trigger `called-by:calculate_new_account_balance` · applies to Exchange Rate Revaluation · confidence high

Without company or account return null. Find latest uncancelled company and account voucher with a positive side in each currency, filtering supplied party and type. Requery by voucher type, number and account alone. Both searches take the first row by descending posting date then creation, without valuation cutoff. Both queries index their first result directly. An empty result can fail before the caller's zero fallback, and the second calculation has no explicit divisor guard. The second query, which computes the rate, filters only by voucher and account. It does not exclude cancelled rows and does not require positive amounts.

**Conditions**

- Without company or account return null.
- Find latest uncancelled company and account voucher with a positive side in each currency, filtering supplied party and type.
- Both searches take the first row by descending posting date then creation, without valuation cutoff.

**Steps**

1. Without company or account return null.
2. Find latest uncancelled company and account voucher with a positive side in each currency, filtering supplied party and type.
3. Requery by voucher type, number and account alone.
4. Both searches take the first row by descending posting date then creation, without valuation cutoff.

**Refused when**

- Either empty query result causes the unguarded first-row lookup to fail. The helper supplies no explanatory application message.

**Edge cases**

- An empty first search is indexed without a guard. A later posting may influence historical results.

**Porting notes**

- Neither search uses the revaluation date. The second lookup can select a different party within a voucher.

**Formula**

Rate = (debit − credit) / (`debit_in_account_currency` − `credit_in_account_currency`).

**Evidence** [exchange_rate_revaluation.py L642–684](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L642-L684) `calculate_exchange_rate_using_last_gle`; [exchange_rate_revaluation.py L672–682](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L672-L682) `calculate_exchange_rate_using_last_gle`

**Tests cited** `TestExchangeRateRevaluation.test_06_last_gle_rate_follows_creation_on_same_day`

---

<a id="e-acc-pinv-je-065"></a>

### E-ACC-PINV-JE-065 · Single account preview

`permission` · trigger `api:erpnext.accounts.doctype.exchange_rate_revaluation.exchange_rate_revaluation.get_account_details` · applies to Exchange Rate Revaluation · confidence high

Return nothing without account. Check access, company and posting date and obtain cached currency and type. Trade accounts require both party fields. Fetch balances with the supplied filters and tolerance. Return currency alone unless the first balance has a nonzero side and calculation returns rows, then add the first calculated balances, rates, zero flag and gain. This tests the first queried balance but returns the first calculated row, which can change because ordinary rows precede residuals. Unlike the bulk fetch, the preview does not require the account to be a foreign-currency balance sheet account, and the ledger query it uses does not filter by company.

**Conditions**

- Return nothing without account.
- Trade accounts require both party fields.
- Fetch balances with the supplied filters and tolerance.
- Return currency alone unless the first balance has a nonzero side and calculation returns rows, then add the first calculated balances, rates, zero flag and gain.

**Refused when**

- Missing account access denies lookup.
- Either missing company or date requires both.
- Receivable or Payable without both party fields requires both identifiers.

**Edge cases**

- A first result with both balances zero leaves only the currency in the response.

**Porting notes**

- The framework exposes this method to remote callers. Apply the documented permission checks on the server.

**Evidence** [exchange_rate_revaluation.py L687–738](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L687-L738) `get_account_details`; [exchange_rate_revaluation.py L282–287](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L282-L287) `ExchangeRateRevaluation.calculate_new_account_balance`; [exchange_rate_revaluation.py L310–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L310-L314) `ExchangeRateRevaluation.calculate_new_account_balance`; [exchange_rate_revaluation.py L195–196](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L195-L196) `ExchangeRateRevaluation.get_account_balance_from_gle`; [exchange_rate_revaluation.py L219–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L219-L230) `ExchangeRateRevaluation.get_account_balance_from_gle`

**Tests cited** `TestExchangeRateRevaluation.test_04_get_account_details_function`

---

<a id="e-acc-pinv-je-066"></a>

### E-ACC-PINV-JE-066 · Unrealized account

`validation` · trigger `called-by:get_for_unrealized_gain_loss_account` · applies to Exchange Rate Revaluation · confidence high

Resolve the company's cached unrealized gain or loss account for journal construction or reconciliation.

**Settings**

- Company `unrealized_exchange_gain_loss_account` supplies the offset.

**Refused when**

- An absent account requires configuring the company.

**Evidence** [exchange_rate_revaluation.py L358–366](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L358-L366) `ExchangeRateRevaluation.get_for_unrealized_gain_loss_account`

---

<a id="e-acc-pinv-je-068"></a>

### E-ACC-PINV-JE-068 · Residual draft

`state` · trigger `called-by:make_jv_entries` · applies to Exchange Rate Revaluation · confidence high

Skip if booked net is zero or no flagged rows exist. Otherwise prepare a multicurrency Exchange Gain Or Loss journal dated and scoped like the revaluation. Use account party and currency, rounded account balance, zero rate, default cost center and source reference. Total the constructed rows and save the draft. A flagged row satisfying neither clearing condition contributes no pair. There is no further check for an empty generated table before totaling and saving. The builder does not call the company-currency conversion and saving runs the normal journal validation. The draft is skipped silently when it is not needed, and it is never submitted by this builder.

**Conditions**

- Skip if booked net is zero or no flagged rows exist.
- Otherwise prepare a multicurrency Exchange Gain Or Loss journal dated and scoped like the revaluation.
- Use account party and currency, rounded account balance, zero rate, default cost center and source reference.

**Steps**

1. Skip if booked net is zero or no flagged rows exist.
2. Otherwise prepare a multicurrency Exchange Gain Or Loss journal dated and scoped like the revaluation.
3. Use account party and currency, rounded account balance, zero rate, default cost center and source reference.
4. Total the constructed rows and save the draft.

**Refused when**

- A missing unrealized gain or loss account in the company refuses creation, as described in [E-ACC-PINV-JE-066](/kb/rules/e-acc-pinv-je-1/#e-acc-pinv-je-066).

**Edge cases**

- Offsetting residuals with a zero booked net produce no draft.

**Evidence** [exchange_rate_revaluation.py L386–419](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L386-L419) `ExchangeRateRevaluation.make_jv_for_zero_balance`; [exchange_rate_revaluation.py L494–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L494-L497) `ExchangeRateRevaluation.make_jv_for_zero_balance`; [exchange_rate_revaluation.py L421–425](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L421-L425) `ExchangeRateRevaluation.make_jv_for_zero_balance`; [exchange_rate_revaluation.py L462–466](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L462-L466) `ExchangeRateRevaluation.make_jv_for_zero_balance`; [exchange_rate_revaluation.py L494–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L494-L497) `ExchangeRateRevaluation.make_jv_for_zero_balance`; [exchange_rate_revaluation.py L395–395](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L395-L395) `ExchangeRateRevaluation.make_jv_for_zero_balance`

**Tests cited** `TestExchangeRateRevaluation.test_02_accounts_only_with_base_currency_balance`, `TestExchangeRateRevaluation.test_03_accounts_only_with_account_currency_balance`

---

<a id="e-acc-pinv-je-069"></a>

### E-ACC-PINV-JE-069 · Foreign residual

`posting` · trigger `called-by:make_jv_for_zero_balance` · applies to Exchange Rate Revaluation · confidence high

When account balance is nonzero and its replacement zero, credit positive balances and debit negative ones at absolute account balance field precision. Pair with unrealized gain or loss at unit rate for absolute gain, debit negative or credit positive. Keep base amounts zero on both rows. Reference the revaluation and use default cost center. Populate the unrealized row balance from the account balance lookup with no explicit date. The unrealized gain or loss row carries the gain only in its account-currency debit or credit, using the stored `gain_loss` without further rounding, while its company-currency `debit` and `credit` are zero. The pair therefore changes the foreign balance of the revalued account and moves no company-currency amount.

**Conditions**

- The zero-balance journal passes the selection conditions of [E-ACC-PINV-JE-068](/kb/rules/e-acc-pinv-je-1/#e-acc-pinv-je-068).
- When account balance is nonzero and its replacement zero, credit positive balances and debit negative ones at absolute account balance field precision.
- Pair with unrealized gain or loss at unit rate for absolute gain, debit negative or credit positive.
- Reference the revaluation and use default cost center.

**Steps**

1. When account balance is nonzero and its replacement zero, credit positive balances and debit negative ones at absolute account balance field precision.
2. Pair with unrealized gain or loss at unit rate for absolute gain, debit negative or credit positive.
3. Keep base amounts zero on both rows.
4. Reference the revaluation and use default cost center.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Negative balance or loss | Positive balance or gain | Absolute account balance and absolute gain in respective account currencies | Separate reverse journal |

**Evidence** [exchange_rate_revaluation.py L421–460](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L421-L460) `ExchangeRateRevaluation.make_jv_for_zero_balance`; [exchange_rate_revaluation.py L448–451](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L448-L451) `ExchangeRateRevaluation.make_jv_for_zero_balance`

**Tests cited** `TestExchangeRateRevaluation.test_03_accounts_only_with_account_currency_balance`

---

<a id="e-acc-pinv-je-070"></a>

### E-ACC-PINV-JE-070 · Base residual

`posting` · trigger `called-by:make_jv_for_zero_balance` · applies to Exchange Rate Revaluation · confidence high

Otherwise when a nonzero base balance becomes zero, credit positive or debit negative magnitude at base field precision. Pair with unit-rate unrealized account debit for loss or credit for gain using absolute gain. Zero account currency amounts on both rows and use default cost center and revaluation reference. Populate the unrealized row balance from the account balance lookup with no explicit date.

**Conditions**

- The zero-balance journal passes the selection conditions of [E-ACC-PINV-JE-068](/kb/rules/e-acc-pinv-je-1/#e-acc-pinv-je-068).
- Otherwise when a nonzero base balance becomes zero, credit positive or debit negative magnitude at base field precision.
- Pair with unit-rate unrealized account debit for loss or credit for gain using absolute gain.
- Zero account currency amounts on both rows and use default cost center and revaluation reference.

**Steps**

1. Otherwise when a nonzero base balance becomes zero, credit positive or debit negative magnitude at base field precision.
2. Pair with unit-rate unrealized account debit for loss or credit for gain using absolute gain.
3. Zero account currency amounts on both rows and use default cost center and revaluation reference.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Negative balance or loss | Positive balance or gain | Absolute base values | Separate reverse journal |

**Evidence** [exchange_rate_revaluation.py L462–492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L462-L492) `ExchangeRateRevaluation.make_jv_for_zero_balance`; [exchange_rate_revaluation.py L479–483](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L479-L483) `ExchangeRateRevaluation.make_jv_for_zero_balance`

**Tests cited** `TestExchangeRateRevaluation.test_02_accounts_only_with_base_currency_balance`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-pinv-je-071"></a>

### E-ACC-PINV-JE-071 · Paired rates

`posting` · trigger `called-by:make_jv_entries` · applies to Exchange Rate Revaluation · confidence high

Skip zero unbooked net or no ordinary accounts. In a multicurrency revaluation journal for the same company and date skip rows rounding to zero account balance. For positive balances debit at new rate and credit at current rate, swapping sides for negatives. Use absolute account balance and each rate at its field precision, retaining party, currency, default cost center and source reference.

**Conditions**

- Skip zero unbooked net or no ordinary accounts.
- In a multicurrency revaluation journal for the same company and date skip rows rounding to zero account balance.
- For positive balances debit at new rate and credit at current rate, swapping sides for negatives.
- Use absolute account balance and each rate at its field precision, retaining party, currency, default cost center and source reference.

**Steps**

1. Skip zero unbooked net or no ordinary accounts.
2. In a multicurrency revaluation journal for the same company and date skip rows rounding to zero account balance.
3. For positive balances debit at new rate and credit at current rate, swapping sides for negatives.
4. Use absolute account balance and each rate at its field precision, retaining party, currency, default cost center and source reference.

**Edge cases**

- A zero net can suppress journal creation even when individual balances have gains or losses.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Revalued account | Same account | Equal account amounts at different rates | Separate reverse journal |

**Evidence** [exchange_rate_revaluation.py L499–569](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L499-L569) `ExchangeRateRevaluation.make_jv_for_revaluation`

**Tests cited** `TestExchangeRateRevaluation.test_01_revaluation_of_forex_balance`

---

<a id="e-acc-pinv-je-072"></a>

### E-ACC-PINV-JE-072 · Rounding offset

`posting` · trigger `called-by:make_jv_for_revaluation` · applies to Exchange Rate Revaluation · confidence high

Convert rows to company currency and total them. Replace unbooked gain with the journal difference by adding the discrepancy. Append a referenced default-cost-center unrealized account row at unit rate, crediting positive difference and debiting negative magnitude. Reconvert, retotal and save. Populate the unrealized row balance from the account balance lookup with no explicit date. The changed `gain_loss_unbooked` value is held in memory for this run only, because the revaluation document is not saved again. When the unbooked value is negative the row is debited with its magnitude.

**Conditions**

- Replace unbooked gain with the journal difference by adding the discrepancy.
- Append a referenced default-cost-center unrealized account row at unit rate, crediting positive difference and debiting negative magnitude.

**Steps**

1. Convert rows to company currency and total them.
2. Replace unbooked gain with the journal difference by adding the discrepancy.
3. Append a referenced default-cost-center unrealized account row at unit rate, crediting positive difference and debiting negative magnitude.
4. Reconvert, retotal and save.

**Edge cases**

- The unrealized account row is appended without a test for a zero difference, so it can carry no amount on either side.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Unrealized loss | Unrealized gain | Absolute journal difference | Separate reverse journal |

**Evidence** [exchange_rate_revaluation.py L571–595](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L571-L595) `ExchangeRateRevaluation.make_jv_for_revaluation`; [exchange_rate_revaluation.py L577–581](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.py#L577-L581) `ExchangeRateRevaluation.make_jv_for_revaluation`

**Tests cited** `TestExchangeRateRevaluation.test_01_revaluation_of_forex_balance`

---

<a id="e-acc-pinv-je-074"></a>

### E-ACC-PINV-JE-074 · Revaluation controls

`integration` · trigger `client` · applies to Exchange Rate Revaluation · confidence high

Limit party types to boot party keys and accounts to company. Only for submitted documents query posting status. Offer journal creation when originals are incomplete, otherwise reversal only if none posted. Freeze for either action and acknowledge creation if either journal name returns.

**Conditions**

- Only for submitted documents query posting status.
- Offer journal creation when originals are incomplete, otherwise reversal only if none posted.
- Freeze for either action and acknowledge creation if either journal name returns.

**Steps**

1. Limit party types to boot party keys and accounts to company.
2. Only for submitted documents query posting status.
3. Offer journal creation when originals are incomplete, otherwise reversal only if none posted.
4. Freeze for either action and acknowledge creation if either journal name returns.

**Evidence** [exchange_rate_revaluation.js L4–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.js#L4-L51) `<module>`; [exchange_rate_revaluation.js L99–122](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.js#L99-L122) `<module>`

---

<a id="e-acc-pinv-je-075"></a>

### E-ACC-PINV-JE-075 · Revaluation fetch

`validation` · trigger `client` · applies to Exchange Rate Revaluation · confidence high

Check allowance on change and validation. Bulk retrieval clears the table on response, adds returned entries and retotals. Account selection or party selection with account fetches individual details including date, party filters and allowance, merges the response and retotals. The allowance must be nonnegative and less than one. Selecting an account triggers lookup even without a party, whereas a party change requires both values. Missing company or posting date blocks lookup.

**Conditions**

- Check allowance on change and validation.
- Account selection or party selection with account fetches individual details including date, party filters and allowance, merges the response and retotals.

**Refused when**

- An allowance outside zero inclusive to one exclusive requires correction.
- Single lookup without company or date requires both.

**Evidence** [exchange_rate_revaluation.js L53–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.js#L53-L85) `<module>`; [exchange_rate_revaluation.js L137–178](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.js#L137-L178) `<module>`

---

<a id="e-acc-pinv-je-076"></a>

### E-ACC-PINV-JE-076 · Rate edits

`calculation` · trigger `client` · applies to Exchange Rate Revaluation · confidence high

When the new exchange rate of a row is edited, the form sets the new base balance to the account-currency balance times that rate, rounded at the precision of `new_balance_in_base_currency`, and sets `gain_loss` to the new base balance minus the old base balance. The header `total_gain_loss` is then recomputed by rounding each row gain at the `gain_loss` precision, adding them, and rounding the sum at the header precision. It is recomputed after rate edits and row removals unless no rows remain, in which case the previous total is left unchanged.

**Conditions**

- Retotal after edits or removals unless no rows remain, which leaves the prior total.

**Steps**

1. Changing rate sets new base to account balance times rate at new base precision then subtracts old base for gain.
2. Retotal after edits or removals unless no rows remain, which leaves the prior total.

**Edge cases**

- Deleting the final account row can leave the displayed gain unchanged.

**Formula**

`total_gain_loss` = sum of row gains rounded individually at gain precision, then rounded at total precision.

**Evidence** [exchange_rate_revaluation.js L87–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.js#L87-L97) `<module>`; [exchange_rate_revaluation.js L125–135](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.js#L125-L135) `<module>`; [exchange_rate_revaluation.js L151–153](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/exchange_rate_revaluation/exchange_rate_revaluation.js#L151-L153) `<module>`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-pinv-je-077"></a>

### E-ACC-PINV-JE-077 · Loan maturity

`calculation` · trigger `validate` · applies to Invoice Discounting · confidence high

Check mandatory terms first. With start and nonzero period set end by adding period days after invoice validation, totaling and status derivation. Without both leave end unchanged in draft. Submission requires both start and a truthy period. The guard admits a negative period and rejects zero.

**Conditions**

- With start and nonzero period set end by adding period days after invoice validation, totaling and status derivation.
- Without both leave end unchanged in draft.

**Steps**

1. Check mandatory terms first.
2. With start and nonzero period set end by adding period days after invoice validation, totaling and status derivation.
3. Without both leave end unchanged in draft.

**Refused when**

- Submitted discounting missing either start or period requires both.

**Formula**

`loan_end_date` = `loan_start_date` + `loan_period` days

**Evidence** [invoice_discounting.py L46–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L46-L51) `InvoiceDiscounting.validate`; [invoice_discounting.py L53–55](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L53-L55) `InvoiceDiscounting.set_end_date`; [invoice_discounting.py L57–59](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L57-L59) `InvoiceDiscounting.validate_mandatory`

**Tests cited** `TestInvoiceDiscounting.test_loan_on_submit`

---

<a id="e-acc-pinv-je-078"></a>

### E-ACC-PINV-JE-078 · Prior discount

`validation` · trigger `validate` · applies to Invoice Discounting · confidence high

Read all submitted discounted child invoice identifiers and reject any selected invoice already in that set. The check does not extend the set during iteration.

**Conditions**

- The check does not extend the set during iteration.

**Refused when**

- An existing discount reports the row, invoice and current row parent as a duplicate.

**Edge cases**

- Selecting an invoice twice in the current document does not add it to the prior-submission set.

**Porting notes**

- This materializes the submitted child population. Concurrent submissions have no explicit lock in this routine.

**Evidence** [invoice_discounting.py L61–75](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L61-L75) `InvoiceDiscounting.validate_invoices`

---

<a id="e-acc-pinv-je-079"></a>

### E-ACC-PINV-JE-079 · Discount ceiling

`validation` · trigger `validate` · applies to Invoice Discounting · confidence high

Compare each requested outstanding amount with the stored sales invoice outstanding. Equality is allowed and this comparison imposes no minimum.

**Conditions**

- Compare each requested outstanding amount with the stored sales invoice outstanding.

**Refused when**

- An excess identifies the invoice and maximum currently outstanding.

**Evidence** [invoice_discounting.py L77–85](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L77-L85) `InvoiceDiscounting.validate_invoices`

---

<a id="e-acc-pinv-je-080"></a>

### E-ACC-PINV-JE-080 · Loan principal

`calculation` · trigger `validate` · applies to Invoice Discounting · confidence high

Sum numeric outstanding amounts over all selected invoices with no explicit currency conversion or rounding. An empty collection contributes zero.

**Conditions**

- Sum numeric outstanding amounts over all selected invoices with no explicit currency conversion or rounding.

**Steps**

1. Sum numeric outstanding amounts over all selected invoices with no explicit currency conversion or rounding.
2. An empty collection contributes zero.

**Formula**

`total_amount` = sum of `outstanding_amount`

**Evidence** [invoice_discounting.py L87–88](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L87-L88) `InvoiceDiscounting.calculate_total_amount`

**Tests cited** `TestInvoiceDiscounting.test_total_amount`

---

<a id="e-acc-pinv-je-081"></a>

### E-ACC-PINV-JE-081 · Discount state

`state` · trigger `validate` · applies to Invoice Discounting · confidence high

Without explicit status use Draft, Sanctioned for submitted and Cancelled for cancelled documents. On cancellation persist with modification timestamp update. With explicit status persist immediately and refresh each linked sales invoice status without changing its modification timestamp. The automatic branch runs at validation and at cancellation, and it does not refresh the linked sales invoices, so submitting or cancelling a discounting by itself leaves their statuses as they were. When a status is refreshed (explicit status only), a submitted invoice that is Unpaid, Partly Paid or Overdue and marked `is_discounted` gets a discounted suffix on its status, but only while a submitted discounting that contains it is Disbursed. The cancellation of an Invoice Discounting does not call the shared parent cancellation.

**Conditions**

- Without explicit status use Draft, Sanctioned for submitted and Cancelled for cancelled documents.
- On cancellation persist with modification timestamp update.
- With explicit status persist immediately and refresh each linked sales invoice status without changing its modification timestamp.

**Steps**

1. Without explicit status use Draft, Sanctioned for submitted and Cancelled for cancelled documents.
2. On cancellation persist with modification timestamp update.
3. With explicit status persist immediately and refresh each linked sales invoice status without changing its modification timestamp.

**Porting notes**

- Journals that reference a cancelled Invoice Discounting are not cancelled or unlinked by its own cancellation code.

**Evidence** [invoice_discounting.py L94–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L94-L97) `InvoiceDiscounting.on_cancel`; [invoice_discounting.py L99–115](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L99-L115) `InvoiceDiscounting.set_status`; [sales_invoice.py L2871–2876](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2871-L2876) `SalesInvoice.set_status`; [sales_invoice.py L2930–2950](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.py#L2930-L2950) `get_discounting_status`

**Tests cited** `TestInvoiceDiscounting.test_loan_on_submit`, `TestInvoiceDiscounting.test_on_disbursed`, `TestInvoiceDiscounting.test_on_close_after_loan_period`

---

<a id="e-acc-pinv-je-082"></a>

### E-ACC-PINV-JE-082 · Mark invoices

`state` · trigger `on_submit,on_cancel` · applies to Invoice Discounting · confidence high

Before ledger work set `is_discounted` on every referenced sales invoice at submission. On cancellation retain it only if another submitted discounted row exists for the invoice, clearing it otherwise.

**Conditions**

- Before ledger work set `is_discounted` on every referenced sales invoice at submission.
- On cancellation retain it only if another submitted discounted row exists for the invoice, clearing it otherwise.

**Steps**

1. Before ledger work set `is_discounted` on every referenced sales invoice at submission.
2. On cancellation retain it only if another submitted discounted row exists for the invoice, clearing it otherwise.

**Evidence** [invoice_discounting.py L90–92](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L90-L92) `InvoiceDiscounting.on_submit`; [invoice_discounting.py L94–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L94-L97) `InvoiceDiscounting.on_cancel`; [invoice_discounting.py L117–126](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L117-L126) `InvoiceDiscounting.update_sales_invoice`

---

<a id="e-acc-pinv-je-083"></a>

### E-ACC-PINV-JE-083 · Shift receivables

`posting` · trigger `on_submit,on_cancel` · applies to Invoice Discounting · confidence high

On submission and on cancellation the code reads, for every invoice row, the sales invoice receivable (`debit_to`), `party_account_currency`, `conversion_rate`, cost center and enabled accounting dimensions. A row whose `outstanding_amount` is zero produces nothing. Otherwise the base amount is the row outstanding multiplied by the invoice `conversion_rate`, rounded at the precision of the row `outstanding_amount` field. The invoice receivable is credited and the receivable credit account (`accounts_receivable_credit`) is debited with that base amount, both for the row customer, with the sales invoice as against voucher, the invoice cost center and dimensions. Each ledger row carries the opposite account as its counterpart (`against`): the credit on the invoice receivable names the receivable credit account, and the debit on the receivable credit account names the invoice receivable. The entries are handed to the general ledger with invoice outstanding updates switched off, and as a reversal when the document is cancelled.

**Conditions**

- The document is being submitted or cancelled.
- The row outstanding amount is not zero.

**Steps**

1. Read the invoice fields and dimensions.
2. Compute the base amount from outstanding and conversion rate.
3. Build the credit to the invoice receivable and the debit to the receivable credit account.
4. Post, or reverse on cancellation, without updating outstanding.

**Edge cases**

- The account-currency amount of the credit row is the base amount when the invoice receivable is in company currency, otherwise the raw outstanding. Currency restrictions and the conversion of an outstanding that is already in company currency are described in [E-ACC-PINV-JE-773](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-773).
- When every row has zero outstanding, an empty list is passed to the ledger.

**Formula**

Base = round(`outstanding_amount` × `conversion_rate`, outstanding precision)

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | receivable credit account (`accounts_receivable_credit`) | invoice receivable (`debit_to`) | row outstanding times invoice conversion rate, rounded at the outstanding precision | cancellation reverses the same pair |

**Evidence** [invoice_discounting.py L128–188](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L128-L188) `InvoiceDiscounting.make_gl_entries`; [invoice_discounting.py L90–97](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L90-L97) `InvoiceDiscounting.on_submit`; [accounting_dimension.py L301–315](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounting_dimension/accounting_dimension.py#L301-L315) `get_accounting_dimensions`

**Tests cited** `TestInvoiceDiscounting.test_gl_entries_in_base_currency`

---

<a id="e-acc-pinv-je-084"></a>

### E-ACC-PINV-JE-084 · Fund loan

`posting` · trigger `client, api:erpnext.accounts.doctype.invoice_discounting.invoice_discounting.InvoiceDiscounting.create_disbursement_entry` · applies to Invoice Discounting · confidence high

Return an unsaved company journal using default cost center. Debit bank for net proceeds and charges account only for nonzero charges. Credit short-term loan for full principal with discounting reference. Set an ordinary journal type and a disbursement remark identifying the discounting. The builder has no status test. The builder does not set a posting date or the multi-currency flag, and the amounts are not converted or rounded. The form offers the action only for a submitted discounting whose status is Sanctioned.

**Conditions**

- Return an unsaved company journal using default cost center.
- Debit bank for net proceeds and charges account only for nonzero charges.
- Credit short-term loan for full principal with discounting reference.

**Steps**

1. Return an unsaved company journal using default cost center.
2. Debit bank for net proceeds and charges account only for nonzero charges.
3. Credit short-term loan for full principal with discounting reference.

**Porting notes**

- The framework exposes this method to remote callers. Apply the documented permission checks on the server.

**Formula**

Bank debit = `total_amount` − `bank_charges`

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Bank and charges | Short-term loan | Account currency principal | An unsaved journal is returned. Journal cancellation after submission is covered by E-ACC-PINV-JE-367. |

**Evidence** [invoice_discounting.py L190–225](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L190-L225) `InvoiceDiscounting.create_disbursement_entry`; [invoice_discounting.py L253–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L253-L253) `InvoiceDiscounting.create_disbursement_entry`; [invoice_discounting.js L63–67](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.js#L63-L67) `<module>`

**Tests cited** `TestInvoiceDiscounting.test_on_disbursed`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-pinv-je-085"></a>

### E-ACC-PINV-JE-085 · Disbursement receivables

`posting` · trigger `api:erpnext.accounts.doctype.invoice_discounting.invoice_discounting.InvoiceDiscounting.create_disbursement_entry` · applies to Invoice Discounting · confidence high

For every invoice row, the disbursement journal gets two further rows, both at the default cost center, both referencing the Invoice Discounting and both carrying the invoice customer. The discounted receivable account (`accounts_receivable_discounted`) is debited and the receivable credit account (`accounts_receivable_credit`) is credited, each with the row `outstanding_amount` as its account-currency amount. No currency conversion is applied by this builder. The journal is returned unsaved.

**Conditions**

- Runs inside the disbursement entry builder, once per row of `invoices`.

**Porting notes**

- The framework exposes this method to remote callers. Apply the documented permission checks on the server.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Discounted receivable | Credit-stage receivable | Each row outstanding in account currency | An unsaved journal is returned. Journal cancellation after submission is covered by E-ACC-PINV-JE-367. |

**Evidence** [invoice_discounting.py L191–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L191-L195) `InvoiceDiscounting.create_disbursement_entry`; [invoice_discounting.py L226–253](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L226-L253) `InvoiceDiscounting.create_disbursement_entry`

**Tests cited** `TestInvoiceDiscounting.test_on_disbursed`

---

<a id="e-acc-pinv-je-086"></a>

### E-ACC-PINV-JE-086 · Settle principal

`posting` · trigger `client, api:erpnext.accounts.doctype.invoice_discounting.invoice_discounting.InvoiceDiscounting.close_loan` · applies to Invoice Discounting · confidence high

The close-loan builder returns an unsaved ordinary Journal Entry for the company, with a settlement remark naming the Invoice Discounting. It debits the short-term loan account (`short_term_loan`) with the full `total_amount`, referencing the Invoice Discounting, and credits the bank account (`bank_account`) with the same amount, without a reference. Both rows use the default cost center. The builder itself does not test the document status. The form offers the action only for a submitted discounting whose status is Disbursed. The amount is always the whole `total_amount`, regardless of what was disbursed or collected.

**Porting notes**

- The framework exposes this method to remote callers. Apply the documented permission checks on the server.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Short-term loan | Bank | Total in account currencies | An unsaved journal is returned. Journal cancellation after submission is covered by E-ACC-PINV-JE-367. |

**Evidence** [invoice_discounting.py L255–280](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L255-L280) `InvoiceDiscounting.close_loan`; [invoice_discounting.py L314–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L314-L314) `InvoiceDiscounting.close_loan`; [invoice_discounting.js L73–77](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.js#L73-L77) `<module>`

**Tests cited** `TestInvoiceDiscounting.test_on_close_after_loan_period`, `TestInvoiceDiscounting.test_on_close_after_loan_period_after_inv_payment`, `TestInvoiceDiscounting.test_on_close_before_loan_period`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-pinv-je-087"></a>

### E-ACC-PINV-JE-087 · Early settlement

`posting` · trigger `api:erpnext.accounts.doctype.invoice_discounting.invoice_discounting.InvoiceDiscounting.close_loan` · applies to Invoice Discounting · confidence high

The close-loan journal moves unpaid invoices only when `loan_end_date` is strictly later than today. In that case each invoice outstanding is read again from the Sales Invoice, and for every positive value the journal credits the discounted receivable account (`accounts_receivable_discounted`) and debits the unpaid receivable account (`accounts_receivable_unpaid`) with that amount. Both rows carry the customer, reference the Invoice Discounting and use the default cost center. When the end date is today or earlier, no receivable rows are added.

**Conditions**

- `loan_end_date` is after today.
- The current `outstanding_amount` of the invoice is above zero.

**Edge cases**

- Settlement on the maturity date omits the receivable transfer.

**Porting notes**

- The framework exposes this method to remote callers. Apply the documented permission checks on the server.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Unpaid receivable | Discounted receivable | Current outstanding in account currencies | An unsaved journal is returned. Journal cancellation after submission is covered by E-ACC-PINV-JE-367. |

**Evidence** [invoice_discounting.py L256–260](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L256-L260) `InvoiceDiscounting.close_loan`; [invoice_discounting.py L282–314](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L282-L314) `InvoiceDiscounting.close_loan`

**Tests cited** `TestInvoiceDiscounting.test_on_close_after_loan_period`, `TestInvoiceDiscounting.test_on_close_after_loan_period_after_inv_payment`, `TestInvoiceDiscounting.test_on_close_before_loan_period`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-pinv-je-089"></a>

### E-ACC-PINV-JE-089 · Payment routing

`defaulting` · trigger `called-by:Payment Entry reference validation and party account default; journal reference validation and payment journal draft` · applies to Invoice Discounting · confidence high

The helper looks for submitted Invoice Discounting documents containing the sales invoice and uses the first result, with no explicit ordering. When that document has status Disbursed it returns `accounts_receivable_discounted`, when Settled it returns `accounts_receivable_unpaid`, and otherwise it returns no account. Its callers then fall back to the receivable account of the invoice. It is used by Payment Entry when it checks or sets the party account of a Sales Invoice, by the Journal Entry reference check for Sales Invoice rows, and when a payment journal is drafted for a Sales Invoice.

**Conditions**

- Only submitted discounting documents are considered.

**Steps**

1. Use the first submitted discounting joined by sales invoice without explicit order.
2. Return discounted receivable for Disbursed and unpaid receivable for Settled.
3. Otherwise return no account.

**Edge cases**

- When several records qualify the query has no explicit order.

**Evidence** [invoice_discounting.py L357–376](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L357-L376) `get_party_account_based_on_invoice_discounting`; [payment_entry.py L823–828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L823-L828) `PaymentEntry.validate_reference_documents`; [payment_entry.py L3567–3571](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_entry/payment_entry.py#L3567-L3571) `set_party_account`; [journal_entry.py L849–853](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L849-L853) `JournalEntry.validate_reference_doc`; [journal_entry.py L1500–1502](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L1500-L1502) `<module>`

**Tests cited** `TestInvoiceDiscounting.test_make_payment_before_loan_period`, `TestInvoiceDiscounting.test_make_payment_before_after_period`

---

<a id="e-acc-pinv-je-090"></a>

### E-ACC-PINV-JE-090 · Discount pickers

`defaulting` · trigger `client` · applies to Invoice Discounting · confidence high

Offer submitted company sales invoices with positive outstanding. Use company leaves for Bank type, Expense charges, Liability borrowing and Receivable stages. On invoice change or removal refresh stage filters to exclude selected invoice debit accounts and recompute total.

**Conditions**

- Offer submitted company sales invoices with positive outstanding.

**Steps**

1. Offer submitted company sales invoices with positive outstanding.
2. Use company leaves for Bank type, Expense charges, Liability borrowing and Receivable stages.
3. On invoice change or removal refresh stage filters to exclude selected invoice debit accounts and recompute total.

**Evidence** [invoice_discounting.js L4–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.js#L4-L51) `<module>`; [invoice_discounting.js L222–230](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.js#L222-L230) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-pinv-je-091"></a>

### E-ACC-PINV-JE-091 · Loan controls

`integration` · trigger `client` · applies to Invoice Discounting · confidence high

Offer invoice search in draft, disbursement for submitted Sanctioned and closure for submitted Disbursed. Open returned journals on success. For positive document status link consolidated voucher ledger from posting through modification date for company, including cancelled entries only on cancellation.

**Conditions**

- For positive document status link consolidated voucher ledger from posting through modification date for company, including cancelled entries only on cancellation.

**Steps**

1. Offer invoice search in draft, disbursement for submitted Sanctioned and closure for submitted Disbursed.
2. Open returned journals on success.
3. For positive document status link consolidated voucher ledger from posting through modification date for company, including cancelled entries only on cancellation.

**Evidence** [invoice_discounting.js L53–84](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.js#L53-L84) `<module>`; [invoice_discounting.js L175–219](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.js#L175-L219) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="e-acc-pinv-je-092"></a>

### E-ACC-PINV-JE-092 · Discount input

`calculation` · trigger `client` · applies to Invoice Discounting · confidence high

Recompute maturity from start plus period days when both exist and either changes. Validation totals numeric row outstanding. Search passes company with optional customer, date and amount bounds. For each result remove blank invoice rows, append the result and refresh filters without deduplication.

**Conditions**

- Recompute maturity from start plus period days when both exist and either changes.
- Search passes company with optional customer, date and amount bounds.
- For each result remove blank invoice rows, append the result and refresh filters without deduplication.

**Steps**

1. Recompute maturity from start plus period days when both exist and either changes.
2. Validation totals numeric row outstanding.
3. Search passes company with optional customer, date and amount bounds.
4. For each result remove blank invoice rows, append the result and refresh filters without deduplication.

**Formula**

`total_amount` = sum of `outstanding_amount`

**Evidence** [invoice_discounting.js L86–111](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.js#L86-L111) `<module>`; [invoice_discounting.js L112–173](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.js#L112-L173) `<module>`

---

<a id="e-acc-pinv-je-093"></a>

### E-ACC-PINV-JE-093 · Discount list

`state` · trigger `client` · applies to Invoice Discounting · confidence high

Use red indicators for Draft and Cancelled, green for Sanctioned, blue for Disbursed and orange for Settled. Each filters by its own status.

**Steps**

1. Use red indicators for Draft and Cancelled, green for Sanctioned, blue for Disbursed and orange for Settled.
2. Each filters by its own status.

**Evidence** [invoice_discounting_list.js L1–16](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting_list.js#L1-L16) `<module>`

---

<a id="e-acc-pinv-je-094"></a>

### E-ACC-PINV-JE-094 · Opening restriction

`validation` · trigger `validate` · applies to Journal Entry · confidence high

Force opening for Opening Entry, default an empty opening flag to No and preserve other explicit values. If opening, check for any submitted company period closure regardless of date. Clear `clearance_date` after this check.

**Conditions**

- Force opening for Opening Entry, default an empty opening flag to No and preserve other explicit values.
- If opening, check for any submitted company period closure regardless of date.
- Clear `clearance_date` after this check.

**Refused when**

- A submitted company closing voucher blocks new opening entries and directs the user to closing guidance.

**Edge cases**

- The closing-voucher check has no date cutoff.

**Evidence** [journal_entry.py L129–139](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L129-L139) `JournalEntry.validate`; [general_ledger.py L873–884](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/general_ledger.py#L873-L884) `validate_opening_entry_against_pcv`

---

<a id="e-acc-pinv-je-095"></a>

### E-ACC-PINV-JE-095 · Journal validation sequence

`automation` · trigger `validate` · applies to Journal Entry · confidence high

Check account company, party, supplier blocks, advances and currencies before conversion, row amount checks and totals. Unless reversing depreciation validate journal references and stock. Validate document references, derive draft counterparties, build remarks and print data, check stock links, nonempty accounts, intercompany totals, depreciation, dimension companies and advance accounts. Invoke withholding validation before title selection. The journal does not run the shared parent validation of accounting documents from this method. It only runs the checks listed here.

**Conditions**

- Check account company, party, supplier blocks, advances and currencies before conversion, row amount checks and totals.
- Unless reversing depreciation validate journal references and stock.
- Invoke withholding validation before title selection.

**Steps**

1. Check account company, party, supplier blocks, advances and currencies before conversion, row amount checks and totals.
2. Unless reversing depreciation validate journal references and stock.
3. Validate document references, derive draft counterparties, build remarks and print data, check stock links, nonempty accounts, intercompany totals, depreciation, dimension companies and advance accounts.
4. Invoke withholding validation before title selection.

**Porting notes**

- Other installed applications (HR and India compliance) attach their own handlers to Journal Entry validation and submission events. They are outside this package.

**Evidence** [journal_entry.py L141–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L141-L169) `JournalEntry.validate`

---

<a id="e-acc-pinv-je-096"></a>

### E-ACC-PINV-JE-096 · Journal title

`defaulting` · trigger `validate` · applies to Journal Entry · confidence high

Replace a missing title or the title of a new amendment with `pay_to_recd_from` when available, otherwise the first row account. Preserve other existing titles.

**Conditions**

- Replace a missing title or the title of a new amendment with `pay_to_recd_from` when available, otherwise the first row account.

**Steps**

1. Replace a missing title or the title of a new amendment with `pay_to_recd_from` when available, otherwise the first row account.
2. Preserve other existing titles.

**Evidence** [journal_entry.py L168–169](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L168-L169) `JournalEntry.validate`; [journal_entry.py L362–363](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L362-L363) `JournalEntry.get_title`

**Tests cited** `TestJournalEntry.test_pay_to_recd_from`

---

<a id="e-acc-pinv-je-097"></a>

### E-ACC-PINV-JE-097 · Posting account ownership

`validation` · trigger `validate` · applies to Journal Entry · confidence high

With a company, validate each populated account against cached company and group status. Blank accounts or missing company bypass this routine.

**Conditions**

- With a company, validate each populated account against cached company and group status.
- Blank accounts or missing company bypass this routine.

**Refused when**

- Another company's account requires a same-company account on the row.
- Group selection requires a single posting account.

**Evidence** [journal_entry.py L171–177](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L171-L177) `JournalEntry.validate_account_company`; [accounts_controller.py L4000–4016](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L4000-L4016) `validate_account_head`

**Tests cited** `TestJournalEntry.test_validate_account_company_mismatch_on_save`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-pinv-je-098"></a>

### E-ACC-PINV-JE-098 · Dedicated advance warning

`validation` · trigger `validate` · applies to Journal Entry · confidence high

Intersect row accounts with both company advance defaults. Warn that matching journals are unsuitable for reconciliation, listing matches without blocking save. Otherwise remain silent.

**Conditions**

- Intersect row accounts with both company advance defaults.
- Warn that matching journals are unsuitable for reconciliation, listing matches without blocking save.
- Otherwise remain silent.

**Settings**

- Company `default_advance_received_account` and `default_advance_paid_account` define warned accounts.

**Evidence** [journal_entry.py L179–191](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L179-L191) `JournalEntry.validate_advance_accounts`

---

<a id="e-acc-pinv-je-099"></a>

### E-ACC-PINV-JE-099 · Large journal dispatch

`automation` · trigger `submit,cancel` · applies to Journal Entry · confidence high

With more than 100 account rows and metadata `queue_in_background` disabled, queue the underlying submission or cancellation action. Otherwise return the direct action result, including at exactly 100 rows. If a queued job already exists for this document, the queue routine only tells the user and adds no second job. In the queued branch the call returns nothing.

**Conditions**

- With more than 100 account rows and metadata `queue_in_background` disabled, queue the underlying submission or cancellation action.
- Otherwise return the direct action result, including at exactly 100 rows.

**Steps**

1. With more than 100 account rows and metadata `queue_in_background` disabled, queue the underlying submission or cancellation action.
2. Otherwise return the direct action result, including at exactly 100 rows.

**Edge cases**

- Exactly 100 rows take the direct branch.

**Porting notes**

- The public call can return before posting finishes. Guard dependent actions until the worker completes.

**Evidence** [journal_entry.py L197–201](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L197-L201) `JournalEntry.submit`; [journal_entry.py L203–204](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L203-L204) `JournalEntry.before_cancel`; [journal_entry.py L206–210](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L206-L210) `JournalEntry.cancel`; [submission_queue.py L166–177](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/core/doctype/submission_queue/submission_queue.py#L166-L177) `queue_submission`

**Tests cited** `TestJournalEntry.test_cancel_large_entry_queued_in_background`

---

<a id="e-acc-pinv-je-101"></a>

### E-ACC-PINV-JE-101 · Submission sequence

`automation` · trigger `on_submit` · applies to Journal Entry · confidence high

Validate bank references before ledger posting. Then check credit, update assets, intercompany links and discounting in order. Run withholding submission, payment request update and schedule synchronization last.

**Conditions**

- Validate bank references before ledger posting.

**Steps**

1. Validate bank references before ledger posting.
2. Then check credit, update assets, intercompany links and discounting in order.
3. Run withholding submission, payment request update and schedule synchronization last.

**Evidence** [journal_entry.py L217–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L217-L226) `JournalEntry.on_submit`

**Tests cited** `TestJournalEntry.test_credit_limit_for_customer`

---

<a id="e-acc-pinv-je-102"></a>

### E-ACC-PINV-JE-102 · Periodic adjustment

`posting` · trigger `client, api:erpnext.accounts.doctype.journal_entry.journal_entry.JournalEntry.get_balance_for_periodic_accounting` · applies to Journal Entry · confidence high

Reject perpetual inventory and require a periodic difference account. For Periodic Accounting Entry choose all company Stock leaves under Asset when requested, otherwise require the selected stock account. Other types select none. Clear existing rows after these checks. At posting date or today compare the company-currency ledger balance ignoring account permission with active company stock value differences summed through that date, defaulting to zero. Restrict stock only for multiple company Stock leaves and nonempty matching mapped leaf warehouses. Round both balances separately at journal row account-debit precision then round stock less ledger at difference precision. Alert and skip zero. For a positive gap debit stock and credit the difference account, reversing for negatives. Append stock first with absolute account amounts and zero opposite sides. The form reaches this through the Get Balance button. The option for all stock asset accounts (`for_all_stock_asset_accounts`) is on by default, and the single stock asset account field is shown only when the option is off.

**Conditions**

- Perpetual inventory must be off and a difference account present.
- Only Periodic Accounting Entry selects accounts.
- All-account mode requires no manual selection.
- Warehouse restriction needs multiple stock leaves and a nonempty match.
- Only nonzero rounded gaps produce rows.

**Refused when**

- A perpetual company cannot use periodic adjustment.
- A missing periodic difference account must be supplied.
- Single-account mode requires the stock asset account.

**Porting notes**

- The framework exposes this method to remote callers. Apply the documented permission checks on the server.

**Formula**

Gap = round(round(stock, row precision) − round(ledger, row precision), difference precision).

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Stock for positive, difference for negative | Difference for positive, stock for negative | Absolute rounded gap | Journal cancellation reverses posted rows |

**Evidence** [journal_entry.py L228–264](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L228-L264) `JournalEntry.get_balance_for_periodic_accounting`; [journal_entry.py L266–275](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L266-L275) `JournalEntry.validate_company_for_periodic_accounting`; [journal_entry.py L277–296](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L277-L296) `JournalEntry.get_stock_accounts_for_periodic_accounting`; [utils.py L2045–2079](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2045-L2079) `get_stock_and_account_balance`; [utils.py L225–234](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L225-L234) `get_balance_on`; [utils.py L314–344](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L314-L344) `get_balance_on`; [utils.py L63–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L63-L96) `get_stock_value_on`; [journal_entry.js L62–70](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.js#L62-L70) `<module>`; [journal_entry.json L564–583](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.json#L564-L583) `<module>`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-pinv-je-105"></a>

### E-ACC-PINV-JE-105 · Repost journal

`automation` · trigger `on_update_after_submit` · applies to Journal Entry · confidence high

After a submitted journal is updated, nothing happens when the caller set the flag `ignore_reposting_on_reconciliation`. Otherwise the saved version is compared with the current one only on the enabled accounting dimensions, `cost_center` and `project`, both on the header and on the rows of `accounts`; changes to any other field, including accounts or amounts, do not trigger a repost. When one of those values changed, Journal Entry must be among the distinct Repost Allowed Types and the deferred-accounting check must pass. The system then creates, inserts and submits a Repost Accounting Ledger for the company with this voucher type and number, ignoring permissions.

**Conditions**

- The journal is submitted and is being updated.
- The reconciliation flag is not set.
- A dimension, cost center or project value differs.

**Steps**

1. Skip when the reconciliation flag is set.
2. Compare the dimension, cost center and project values of header and rows.
3. On a difference, validate the voucher type and deferred accounting.
4. Insert and submit the repost document.

**Refused when**

- A disallowed voucher type requires enabling repost in Accounts Settings.
- A matching deferred sales item blocks reposting.

**Edge cases**

- Rows are compared by position against the saved rows, so a row added at the end is not examined and a current table shorter than the saved one fails on indexing.
- The deferred check looks for submitted sales invoice items with deferred revenue whose parent equals the journal name, and passes no purchase names, so it normally matches nothing.

**Porting notes**

- The Purchase Invoice side of this comparison is described in [E-ACC-PINV-JE-230](/kb/rules/e-acc-pinv-je-2/#e-acc-pinv-je-230).

**Evidence** [journal_entry.py L193–195](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L193-L195) `JournalEntry.validate_for_repost`; [journal_entry.py L298–307](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L298-L307) `JournalEntry.on_update_after_submit`; [repost_accounting_ledger.py L443–457](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L443-L457) `get_allowed_types_from_settings`; [repost_accounting_ledger.py L470–497](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L470-L497) `validate_docs_for_deferred_accounting`; [repost_accounting_ledger.py L500–515](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/repost_accounting_ledger/repost_accounting_ledger.py#L500-L515) `validate_docs_for_voucher_types`; [accounts_controller.py L3596–3622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3596-L3622) `AccountsController.check_if_fields_updated`; [accounts_controller.py L5496–5505](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L5496-L5505) `check_if_child_table_updated`; [accounts_controller.py L3616–3622](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3616-L3622) `AccountsController.repost_accounting_entries`

**Tests cited** `TestJournalEntry.test_update_after_submit_with_fractional_totals`, `TestJournalEntry.test_repost_accounting_entries`

---

<a id="e-acc-pinv-je-106"></a>

### E-ACC-PINV-JE-106 · Journal unwinding

`state` · trigger `on_cancel` · applies to Journal Entry · confidence high

Run parent cancellation then exclude general, stock, payment, advance and withholding ledger records, both repost families and their items and unreconciliation documents and entries from linked checks. Append preexisting exclusions when the tuple differs. Reverse posting and withholding, unlink advances, assets, reciprocal journals and adjustments. Update discounting, cancel payment requests and synchronize schedules. The withholding part of cancellation visits every row of `tax_withholding_entries`: for a row whose status is Settled or Duplicate it first releases the matching references held by other submitted entries, and then it recomputes the row status. The shared parent cancellation is described in [E-ACC-PINV-JE-769](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-769).

**Steps**

1. Run parent cancellation then exclude general, stock, payment, advance and withholding ledger records, both repost families and their items and unreconciliation documents and entries from linked checks.
2. Append preexisting exclusions when the tuple differs.
3. Reverse posting and withholding, unlink advances, assets, reciprocal journals and adjustments.
4. Update discounting, cancel payment requests and synchronize schedules.

**Evidence** [journal_entry.py L309–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L309-L341) `JournalEntry.on_cancel`; [tax_withholding_entry.py L1162–1166](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L1162-L1166) `TaxWithholdingController.on_cancel`; [tax_withholding_entry.py L254–256](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/tax_withholding_entry/tax_withholding_entry.py#L254-L256) `TaxWithholdingEntry._clear_old_references`

---

<a id="e-acc-pinv-je-107"></a>

### E-ACC-PINV-JE-107 · Payment reference cleanup

`integration` · trigger `on_trash` · applies to Journal Entry · confidence high

Run parent trash handling first. If it succeeds and the journal has a payment order, clear the payment reference to null only on rows whose parent is that order and whose payment reference is this journal. Without an order skip this write. Parent cleanup is detailed in [E-ACC-PINV-JE-663](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-663) through [E-ACC-PINV-JE-664](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-664).

**Conditions**

- Parent deletion handling succeeds.
- A payment order exists and both its name and the journal reference match.

**Evidence** [journal_entry.py L343–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L343-L347) `JournalEntry.on_trash`; [payment_order.py L326–333](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L326-L333) `clear_payment_reference`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-pinv-je-108"></a>

### E-ACC-PINV-JE-108 · Payment coordination

`integration` · trigger `on_submit,on_cancel` · applies to Journal Entry · confidence high

Pass the cancellation flag to the payment order request updater, defaulting false on submit. Deduplicate reference type and name pairs and synchronize outstanding schedules once per sales or purchase invoice pair, ignoring other types. Only a linked payment order updates requests. Cancellation restores Payment Ordered status on allocated requests and clears order references before schedule synchronization.

**Conditions**

- Pass the cancellation flag to the payment order request updater, defaulting false on submit.

**Steps**

1. Pass the cancellation flag to the payment order request updater, defaulting false on submit.
2. Deduplicate reference type and name pairs and synchronize outstanding schedules once per sales or purchase invoice pair, ignoring other types.

**Evidence** [journal_entry.py L217–226](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L217-L226) `JournalEntry.on_submit`; [journal_entry.py L339–341](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L339-L341) `JournalEntry.on_cancel`; [journal_entry.py L343–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L343-L347) `JournalEntry.on_trash`; [journal_entry.py L349–354](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L349-L354) `JournalEntry.update_payment_order_requests`; [journal_entry.py L356–360](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L356-L360) `JournalEntry.sync_payment_schedules`; [payment_order.py L326–345](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L326-L345) `clear_payment_reference`; [payment_order.py L348–375](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L348-L375) `get_payment_request_allocations`; [payment_order.py L193–197](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/payment_order/payment_order.py#L193-L197) `set_payment_requests_as_ordered`

---

<a id="e-acc-pinv-je-109"></a>

### E-ACC-PINV-JE-109 · Reciprocal totals

`validation` · trigger `validate` · applies to Journal Entry · confidence high

Only compare a linked Inter Company Journal Entry when both company default currencies coincide. Compare each credit at total credit precision against the other's debit at total debit precision in both directions.

**Conditions**

- Only compare a linked Inter Company Journal Entry when both company default currencies coincide.

**Refused when**

- Unequal cross-totals require matching the linked journal's opposite totals.

**Evidence** [journal_entry.py L365–381](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L365-L381) `JournalEntry.validate_inter_company_accounts`

**Tests cited** `TestJournalEntry.test_inter_company_jv`

---

<a id="e-acc-pinv-je-110"></a>

### E-ACC-PINV-JE-110 · Depreciation classification

`validation` · trigger `validate` · applies to Journal Entry · confidence high

Every row typed Depreciation requires the Depreciation Entry voucher and an Expense root. Other account types bypass these checks.

**Conditions**

- The account type is Depreciation.

**Refused when**

- A different voucher requires depreciation classification.
- An incorrect root requires an expense account.

**Evidence** [journal_entry.py L383–392](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L383-L392) `JournalEntry.validate_depr_account_and_depr_entry_voucher_type`

---

<a id="e-acc-pinv-je-111"></a>

### E-ACC-PINV-JE-111 · Stock account parity

`validation` · trigger `validate` · applies to Journal Entry · confidence high

Skip reverse depreciation, periodic vouchers and companies without perpetual inventory. For each company leaf stock account appearing in the supplied rows, or every such stock account for an empty table, compare base ledger balance ignoring account permissions with stock value as of posting date or today. With multiple stock accounts pass only mapped leaf warehouses, otherwise an empty warehouse list. Compare both at journal row account debit precision. Deduplicate accounts. An empty warehouse list leaves stock unrestricted within company, including when multiple accounts have no matching warehouses.

**Conditions**

- Skip reverse depreciation, periodic vouchers and companies without perpetual inventory.
- For each company leaf stock account appearing in the supplied rows, or every such stock account for an empty table, compare base ledger balance ignoring account permissions with stock value as of posting date or today.
- With multiple stock accounts pass only mapped leaf warehouses, otherwise an empty warehouse list.

**Settings**

- Perpetual inventory enables the restriction.

**Refused when**

- Equal balances restrict changes to stock transactions. A mismatch passes this check.

**Edge cases**

- A mismatch passes this check. Equality at the specified precision is the blocking case.

**Evidence** [journal_entry.py L150–152](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L150-L152) `JournalEntry.validate`; [journal_entry.py L394–412](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L394-L412) `JournalEntry.validate_stock_accounts`; [utils.py L2008–2015](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2008-L2015) `get_stock_accounts`; [utils.py L2045–2079](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2045-L2079) `get_stock_and_account_balance`; [utils.py L2042–2042](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L2042-L2042) `get_stock_accounts`; [utils.py L72–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/utils.py#L72-L96) `get_stock_value_on`

**Tests cited** `TestJournalEntry.test_jv_against_stock_account`

---

<a id="e-acc-pinv-je-112"></a>

### E-ACC-PINV-JE-112 · Apply depreciation

`state` · trigger `on_submit` · applies to Journal Entry · confidence high

On submission of a Depreciation Entry process each named Asset reference with Expense root and a truthy base debit. For calculated depreciation link the first unlinked active schedule row for the journal book with matching posting date and amounts rounded separately at debit precision. Even without a match subtract the debit from the first matching finance book or the first book if absent or unmatched. Synchronize the header from the persisted asset default book, using company default when unset and first row on no match. Otherwise reduce the asset header directly. Refresh status and persist for each book the opening count plus its active schedule rows with journal links.

**Conditions**

- Submission is for Depreciation Entry with a named asset, Expense root and nonzero debit.
- Only calculated assets use the book path.
- Linking requires an active schedule with matching book or unset book when omitted, matching date and rounded debit and no previous journal.

**Evidence** [journal_entry.py L414–416](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L414-L416) `JournalEntry.update_asset_value`; [journal_entry.py L418–439](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L418-L439) `JournalEntry.update_asset_on_depreciation`; [journal_entry.py L217–222](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L217-L222) `JournalEntry.on_submit`; [journal_entry.py L441–452](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L441-L452) `JournalEntry.update_value_after_depreciation`; [journal_entry.py L454–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L454-L464) `JournalEntry.update_journal_entry_link_on_depr_schedule`; [asset.py L814–823](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L814-L823) `Asset.set_total_booked_depreciations`; [asset.py L1002–1020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1002-L1020) `Asset.sync_value_after_depreciation`; [asset_depreciation_schedule.py L363–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L363-L368) `get_depr_schedule`; [asset_depreciation_schedule.py L372–380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L372-L380) `get_asset_depr_schedule_doc`; [asset_depreciation_schedule.py L383–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L383-L403) `get_asset_depr_schedule_name`

**Audit** round 1 (before the re-read): incomplete

---

<a id="e-acc-pinv-je-113"></a>

### E-ACC-PINV-JE-113 · Book selection

`calculation` · trigger `called-by:update_asset_on_depreciation` · applies to Journal Entry · confidence high

Select the first book matching a supplied finance book or default to the first row on absence or no match. Reduce and persist that book's value without explicit rounding.

**Conditions**

- Select the first book matching a supplied finance book or default to the first row on absence or no match.
- Reduce and persist that book's value without explicit rounding.

**Steps**

1. Select the first book matching a supplied finance book or default to the first row on absence or no match.
2. Reduce and persist that book's value without explicit rounding.

**Edge cases**

- A supplied finance book that cannot be matched falls back to the first row.

**Formula**

`value_after_depreciation` = prior value − `depr_amount`

**Evidence** [journal_entry.py L441–452](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L441-L452) `JournalEntry.update_value_after_depreciation`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-pinv-je-114"></a>

### E-ACC-PINV-JE-114 · Schedule link

`state` · trigger `called-by:update_asset_on_depreciation` · applies to Journal Entry · confidence high

Search the asset's active schedule for the journal finance book. Link only the first unlinked row on posting date with depreciation amount equal to debit at row debit precision. Leave unmatched schedules untouched. Select at most one noncancelled Active schedule for the asset with no explicit order. Require an unset book when none is supplied.

**Conditions**

- Link only the first unlinked row on posting date with depreciation amount equal to debit at row debit precision.

**Steps**

1. Search the asset's active schedule for the journal finance book.
2. Link only the first unlinked row on posting date with depreciation amount equal to debit at row debit precision.
3. Leave unmatched schedules untouched.

**Evidence** [journal_entry.py L454–464](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L454-L464) `JournalEntry.update_journal_entry_link_on_depr_schedule`; [asset_depreciation_schedule.py L363–368](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L363-L368) `get_depr_schedule`; [asset_depreciation_schedule.py L372–380](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L372-L380) `get_asset_depr_schedule_doc`; [asset_depreciation_schedule.py L383–403](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L383-L403) `get_asset_depr_schedule_name`

---

<a id="e-acc-pinv-je-115"></a>

### E-ACC-PINV-JE-115 · Record disposal

`state` · trigger `on_submit` · applies to Journal Entry · confidence high

For Asset Disposal set disposal date to posting date and scrap journal to this journal for each distinct named asset reference. Reload and refresh each affected asset status once.

**Conditions**

- For Asset Disposal set disposal date to posting date and scrap journal to this journal for each distinct named asset reference.

**Steps**

1. For Asset Disposal set disposal date to posting date and scrap journal to this journal for each distinct named asset reference.
2. Reload and refresh each affected asset status once.

**Evidence** [journal_entry.py L466–485](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L466-L485) `JournalEntry.update_asset_on_disposal`

---

<a id="e-acc-pinv-je-116"></a>

### E-ACC-PINV-JE-116 · Mutual journal links

`state` · trigger `on_submit,on_cancel` · applies to Journal Entry · confidence high

For linked intercompany journals set the other journal's reference to this name on submission. On cancellation clear both references. Other vouchers leave links unchanged. The other journal is written without checking whether it already points to a different entry, and neither write tests its document status.

**Conditions**

- For linked intercompany journals set the other journal's reference to this name on submission.
- On cancellation clear both references.

**Steps**

1. For linked intercompany journals set the other journal's reference to this name on submission.
2. On cancellation clear both references.
3. Other vouchers leave links unchanged.

**Evidence** [journal_entry.py L487–494](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L487-L494) `JournalEntry.update_inter_company_jv`; [journal_entry.py L605–613](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L605-L613) `JournalEntry.unlink_inter_company_jv`

**Tests cited** `TestJournalEntry.test_inter_company_jv`

---

<a id="e-acc-pinv-je-117"></a>

### E-ACC-PINV-JE-117 · Fund or settle discount

`state` · trigger `on_submit` · applies to Journal Entry, Invoice Discounting · confidence high

For each distinct discounting reference use only the first row with matching name and short-term loan account. On submission positive credit moves Sanctioned to Disbursed, otherwise positive debit moves Disbursed to Settled. No matching movement leaves status unchanged. After gathering names by reference type the inner scan does not retest type. A zero first match still ends the scan. A change persists and refreshes invoice statuses without updating their modification timestamps. The credit and debit tested are the company-currency amounts of the row.

**Conditions**

- The journal is submitted.
- For each distinct discounting reference use only the first row with matching name and short-term loan account.
- On submission positive credit moves Sanctioned to Disbursed, otherwise positive debit moves Disbursed to Settled.

**Steps**

1. For each distinct discounting reference use only the first row with matching name and short-term loan account.
2. On submission positive credit moves Sanctioned to Disbursed, otherwise positive debit moves Disbursed to Settled.
3. No matching movement leaves status unchanged.

**Refused when**

- An unexpected starting state reports row, discounting and required status.

**Edge cases**

- A later matching loan row does not replace the first match.

**Evidence** [journal_entry.py L496–524](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L496-L524) `JournalEntry.update_invoice_discounting`; [journal_entry.py L496–504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L496-L504) `JournalEntry.update_invoice_discounting._validate_invoice_discounting_status`; [journal_entry.py L536–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L536-L538) `JournalEntry.update_invoice_discounting`; [journal_entry.py L506–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L506-L514) `JournalEntry.update_invoice_discounting`; [journal_entry.py L536–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L536-L538) `JournalEntry.update_invoice_discounting`; [invoice_discounting.py L99–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L99-L106) `InvoiceDiscounting.set_status`

**Tests cited** `TestInvoiceDiscounting.test_on_disbursed`, `TestInvoiceDiscounting.test_on_close_after_loan_period`

---

<a id="e-acc-pinv-je-118"></a>

### E-ACC-PINV-JE-118 · Restore discount state

`state` · trigger `on_cancel` · applies to Journal Entry, Invoice Discounting · confidence high

For each distinct discounting reference use the first matching reference name and loan account. Outside submitted state positive credit restores Disbursed to Sanctioned, otherwise positive debit restores Settled to Disbursed. Without either movement leave status alone. After gathering names by reference type the inner scan does not retest type. A zero first match still ends the scan. A change persists and refreshes invoice statuses without updating their modification timestamps.

**Conditions**

- The journal is being cancelled.
- For each distinct discounting reference use the first matching reference name and loan account.
- Outside submitted state positive credit restores Disbursed to Sanctioned, otherwise positive debit restores Settled to Disbursed.
- Without either movement leave status alone.

**Steps**

1. For each distinct discounting reference use the first matching reference name and loan account.
2. Outside submitted state positive credit restores Disbursed to Sanctioned, otherwise positive debit restores Settled to Disbursed.
3. Without either movement leave status alone.

**Refused when**

- Wrong prior status requires the indicated starting state for the linked discounting.

**Evidence** [journal_entry.py L496–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L496-L514) `JournalEntry.update_invoice_discounting`; [journal_entry.py L496–504](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L496-L504) `JournalEntry.update_invoice_discounting._validate_invoice_discounting_status`; [journal_entry.py L525–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L525-L538) `JournalEntry.update_invoice_discounting`; [journal_entry.py L506–514](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L506-L514) `JournalEntry.update_invoice_discounting`; [journal_entry.py L536–538](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L536-L538) `JournalEntry.update_invoice_discounting`; [invoice_discounting.py L99–106](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/invoice_discounting/invoice_discounting.py#L99-L106) `InvoiceDiscounting.set_status`

---

<a id="e-acc-pinv-je-119"></a>

### E-ACC-PINV-JE-119 · Release advances

`state` · trigger `on_cancel` · applies to Journal Entry · confidence high

For each advance marked Yes referencing a purchase or sales invoice, ask the invoice to delink this journal. Clear row reference type and name and persist. Ignore other references. The invoice deletes advance children by matching reference name alone and persists the sum of surviving allocations rounded individually at allocated amount precision without touching its modification timestamp.

**Conditions**

- For each advance marked Yes referencing a purchase or sales invoice, ask the invoice to delink this journal.

**Steps**

1. For each advance marked Yes referencing a purchase or sales invoice, ask the invoice to delink this journal.
2. Clear row reference type and name and persist.
3. Ignore other references.

**Evidence** [journal_entry.py L540–547](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L540-L547) `JournalEntry.unlink_advance_entry_reference`; [accounts_controller.py L3043–3057](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L3043-L3057) `AccountsController.delink_advance_entries`

---

<a id="e-acc-pinv-je-120"></a>

### E-ACC-PINV-JE-120 · Restore depreciation

`state` · trigger `on_cancel` · applies to Journal Entry · confidence high

For depreciation expense debits referencing assets with calculated depreciation, search active schedules in book order. Clear the first matching journal link and restore the debit to that book. Without a match restore the designated book or first book. Synchronize calculated values, otherwise add directly to asset value. Refresh status and booked totals. Use the default book's persisted value for the header and recount linked active rows per book plus the opening count as in [E-ACC-PINV-JE-112](/kb/rules/e-acc-pinv-je-1/#e-acc-pinv-je-112). Only schedules with status Active are searched, so if the schedule that recorded this journal is no longer Active, nothing is unlinked and the debit is restored to the designated or first book.

**Conditions**

- For depreciation expense debits referencing assets with calculated depreciation, search active schedules in book order.
- Without a match restore the designated book or first book.
- Synchronize calculated values, otherwise add directly to asset value.

**Steps**

1. For depreciation expense debits referencing assets with calculated depreciation, search active schedules in book order.
2. Clear the first matching journal link and restore the debit to that book.
3. Without a match restore the designated book or first book.
4. Synchronize calculated values, otherwise add directly to asset value.
5. Refresh status and booked totals.

**Evidence** [journal_entry.py L549–594](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L549-L594) `JournalEntry.unlink_asset_reference`; [asset.py L814–823](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L814-L823) `Asset.set_total_booked_depreciations`; [asset.py L1002–1020](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/asset.py#L1002-L1020) `Asset.sync_value_after_depreciation`; [asset_depreciation_schedule.py L363–369](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset_depreciation_schedule/asset_depreciation_schedule.py#L363-L369) `get_depr_schedule`

---

<a id="e-acc-pinv-je-121"></a>

### E-ACC-PINV-JE-121 · Scrap guard

`validation` · trigger `on_cancel` · applies to Journal Entry · confidence high

An ordinary Journal Entry with a named Asset reference checks the asset's scrap journal. This branch does not target the Asset Disposal voucher type. Scrap journals are created as Asset Disposal vouchers, so this refusal does not cover them; see [E-ACC-PINV-JE-786](/kb/rules/e-acc-pinv-je-7/#e-acc-pinv-je-786).

**Conditions**

- An ordinary Journal Entry with a named Asset reference checks the asset's scrap journal.

**Refused when**

- When this journal is the recorded scrap journal, require restoring the asset instead.

**Evidence** [journal_entry.py L595–603](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L595-L603) `JournalEntry.unlink_asset_reference`; [depreciation.py L455–455](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/assets/doctype/asset/depreciation.py#L455-L455) `create_journal_entry_for_scrap`

---

<a id="e-acc-pinv-je-123"></a>

### E-ACC-PINV-JE-123 · Clear adjustment links

`state` · trigger `on_cancel` · applies to Journal Entry · confidence high

Set the journal reference to null on all asset value adjustments pointing to this entry regardless of their status. Because cancellation is refused while a submitted adjustment is linked, this normally reaches only draft or cancelled adjustments, unless the caller set the flag that skips that refusal.

**Evidence** [journal_entry.py L629–635](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L629-L635) `JournalEntry.unlink_asset_adjustment_entry`; [journal_entry.py L616–617](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L616-L617) `JournalEntry.has_asset_adjustment_entry`

---

<a id="e-acc-pinv-je-124"></a>

### E-ACC-PINV-JE-124 · Recognized parties

`validation` · trigger `validate` · applies to Journal Entry · confidence high

Every supplied party type must exist in the Party Type registry even on accounts without a trade classification.

**Conditions**

- Every supplied party type must exist in the Party Type registry even on accounts without a trade classification.

**Refused when**

- An unknown type identifies the invalid row and classification.

**Evidence** [journal_entry.py L637–641](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L637-L641) `JournalEntry.validate_party`

**Tests cited** `TestJournalEntry.test_unregistered_party_type_on_untyped_account_is_rejected`, `TestJournalEntry.test_registered_party_type_on_untyped_account_is_accepted`

---

<a id="e-acc-pinv-je-125"></a>

### E-ACC-PINV-JE-125 · Trade parties

`validation` · trigger `validate` · applies to Journal Entry · confidence high

Receivable and Payable rows require both party fields unless `party_not_required` is set. Even with that exemption, a supplied type must match account classification except Employee, which may use either.

**Conditions**

- Receivable and Payable rows require both party fields unless `party_not_required` is set.
- Even with that exemption, a supplied type must match account classification except Employee, which may use either.

**Refused when**

- Missing party details require both type and identity.
- A nonemployee type mismatch requires compatible account classifications.

**Evidence** [journal_entry.py L642–663](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L642-L663) `JournalEntry.validate_party`

---

<a id="e-acc-pinv-je-126"></a>

### E-ACC-PINV-JE-126 · Customer exposure

`validation` · trigger `on_submit` · applies to Journal Entry · confidence high

After posting, check each distinct named Customer with positive base debit. Prefer a nonzero company-specific customer limit, then group limit then company default. Combine the customer bypass with the group bypass only if consulting that group. A missing or zero limit ends the check. Compare rounded company exposure under [E-ACC-PINV-JE-667](/kb/rules/e-acc-pinv-je-6/#e-acc-pinv-je-667) at customer credit limit precision with a positive limit. Only strict excess blocks and a user holding the configured credit controller role may override. List controller contacts using that role or Sales Master Manager when unset and offer an email action only with Customer email permission.

**Conditions**

- A named customer has a positive debit.
- The rounded exposure strictly exceeds a positive limit and the configured override role is absent or not held.

**Refused when**

- If no controller users exist, direct the user to an administrator to extend the limit.
- Otherwise report the excess and list users who can extend the limit.

**Evidence** [journal_entry.py L665–681](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L665-L681) `JournalEntry.check_credit_limit`; [journal_entry.py L217–220](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L217-L220) `JournalEntry.on_submit`; [customer.py L715–776](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L715-L776) `check_credit_limit`; [customer.py L797–800](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L797-L800) `get_credit_controller_users`; [customer.py L1064–1101](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/selling/doctype/customer/customer.py#L1064-L1101) `get_credit_limit`

**Tests cited** `TestJournalEntry.test_credit_limit_for_customer`

---

<a id="e-acc-pinv-je-127"></a>

### E-ACC-PINV-JE-127 · Bank evidence

`validation` · trigger `on_submit` · applies to Journal Entry · confidence high

Bank Entry requires both cheque number and date. Across all voucher types a supplied date requires a number.

**Conditions**

- A Bank Entry requires both the cheque number and the cheque date.
- A supplied cheque date requires a number on any voucher type.

**Refused when**

- A bank voucher missing either value requires both reference fields.
- A dated reference without number requires a number.

**Evidence** [journal_entry.py L683–692](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L683-L692) `JournalEntry.validate_cheque_info`

---

<a id="e-acc-pinv-je-128"></a>

### E-ACC-PINV-JE-128 · Advance indication

`validation` · trigger `validate` · applies to Journal Entry · confidence high

Outside sales or purchase invoices and journal references, inspect positive customer credits and supplier debits. Explicit No produces a nonblocking advance reminder. Only the alternative branch checks order rows for a missing affirmative indication. This check runs before the journal recalculates the company-currency `debit` and `credit` from the account-currency amounts, so it reads those values as they arrived. A draft created with account-currency amounts only is not caught on its first save; it is caught on a later validation, once the values are filled.

**Conditions**

- Outside sales or purchase invoices and journal references, inspect positive customer credits and supplier debits.
- Only the alternative branch checks order rows for a missing affirmative indication.

**Refused when**

- An order payment with an advance value other than Yes or No requires marking it as advance.

**Evidence** [journal_entry.py L694–712](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L694-L712) `JournalEntry.validate_entries_for_advance`; [journal_entry.py L144–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L144-L146) `JournalEntry.validate`

**Tests cited** `TestJournalEntry.test_jv_against_sales_order`, `TestJournalEntry.test_jv_against_purchase_order`

---

<a id="e-acc-pinv-je-129"></a>

### E-ACC-PINV-JE-129 · Advance direction

`validation` · trigger `validate` · applies to Journal Entry · confidence high

For rows marked as advances outside invoice and journal references enforce customer credit and supplier debit direction. Other parties are unaffected. The same ordering as in [E-ACC-PINV-JE-128](/kb/rules/e-acc-pinv-je-1/#e-acc-pinv-je-128) applies: the company-currency amounts are tested before they are recalculated.

**Conditions**

- For rows marked as advances outside invoice and journal references enforce customer credit and supplier debit direction.

**Refused when**

- A positive customer debit requires a credit.
- A positive supplier credit requires a debit.

**Evidence** [journal_entry.py L694–696](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L694-L696) `JournalEntry.validate_entries_for_advance`; [journal_entry.py L714–718](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L714-L718) `JournalEntry.validate_entries_for_advance`; [journal_entry.py L144–146](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L144-L146) `JournalEntry.validate`

**Tests cited** `TestJournalEntry.test_jv_against_sales_order`, `TestJournalEntry.test_jv_against_purchase_order`

---

<a id="e-acc-pinv-je-132"></a>

### E-ACC-PINV-JE-132 · Reference accumulation

`calculation` · trigger `validate` · applies to Journal Entry · confidence high

Clear an orphan reference name or type. For complete sales and purchase invoice or order references aggregate by name alone, retaining the last account and type. Deferred Revenue and Deferred Expense initialize totals but add nothing. Only that one side of each row is added; an amount on the opposite side is not netted off.

**Steps**

1. Clear an orphan reference name or type.
2. For complete sales and purchase invoice or order references aggregate by name alone, retaining the last account and type.
3. Deferred Revenue and Deferred Expense initialize totals but add nothing.

**Edge cases**

- Two reference types sharing a name can contribute to the same aggregate.

**Porting notes**

- Keys omit reference type. Identical names across different document types collide.

**Formula**

Sum `credit_in_account_currency` for sales or `debit_in_account_currency` for purchases.

**Evidence** [journal_entry.py L782–805](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L782-L805) `JournalEntry.validate_reference_doc`; [journal_entry.py L820–828](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L820-L828) `JournalEntry.validate_reference_doc`

**Tests cited** `TestJournalEntry.test_jv_against_sales_order`, `TestJournalEntry.test_jv_against_purchase_order`

**Audit** round 1 (before the re-read): faithful

---

<a id="e-acc-pinv-je-133"></a>

### E-ACC-PINV-JE-133 · Order payment direction

`validation` · trigger `validate` · applies to Journal Entry · confidence high

For order references restrict positive base movements according to order side. Zero on the prohibited side passes.

**Conditions**

- For order references restrict positive base movements according to order side.

**Refused when**

- A sales order rejects debit linkage.
- A purchase order rejects credit linkage.

**Evidence** [journal_entry.py L807–818](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/journal_entry/journal_entry.py#L807-L818) `JournalEntry.validate_reference_doc`

**Tests cited** `TestJournalEntry.test_jv_against_sales_order`, `TestJournalEntry.test_jv_against_purchase_order`

---
