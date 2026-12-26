---
title: "I-TXN: rules 001 to 121"
description: "Rule catalogue for GST on transactions: validation, tax determination, ineligible credit and overrides, part 1 of 3."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 1 of 3 for [GST on transactions: validation, tax determination, ineligible credit and overrides](/kb/india-gst/i-txn/). Source: `resilient-tech/india-compliance` at `e5fa88154747`.

<a id="i-txn-001"></a>

### I-TXN-001 · Normalize and check registration numbers

`validation` · trigger `validate` · applies to Company, Customer, Supplier, Address · India-specific · confidence high

Validation replaces an empty GSTIN with null. Otherwise it trims and uppercases it and requires 15 characters. Before choosing a category it checks the final character using the alphabet of digits followed by uppercase English letters.

**Conditions**

- The party or address supplies a nonempty GSTIN.

**Steps**

1. Index preceding characters from zero in that alphabet, using minus one for an unknown character. Multiply successive indices alternately by one and two starting with one.
2. Sum the floor quotient and remainder of each product divided by the alphabet length. Select the character at the negative total modulo that length.

**Refused when**

- A different length stops validation with the required GSTIN length.
- A final character mismatch stops validation and identifies a failed check digit.

**Edge cases**

- A GSTIN that consists only of blanks is nonempty, is trimmed to empty text and is then refused for its length.
- A character outside the alphabet before the last position does not by itself stop the check-digit calculation; it takes index minus one and the final character comparison decides.

**Porting notes**

- For parties `validate_party` runs GSTIN normalization, category selection, category compatibility, PAN handling and the previous-number lookup in that order. For an Address `validate` runs GSTIN normalization, category selection, category compatibility, the foreign-category check, `validate_state` and the postal code check in that order.

**Evidence** [party.py L18–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/party.py#L18-L23) `validate_party`; [address.py L52–58](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/address.py#L52-L58) `validate`; [__init__.py L379–407](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L379-L407) `<module>`; [__init__.py L558–577](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L558-L577) `<module>`

**Tests cited** `TestUtils.test_validate_new_party`

---

<a id="i-txn-002"></a>

### I-TXN-002 · Select party category

`defaulting` · trigger `validate` · applies to Company, Customer, Supplier, Address · India-specific · confidence high

Keep Overseas unconditionally and Deemed Export with a GSTIN. Otherwise prefer a category returned by the nonthrowing GSTIN lookup when eligible, falling back to local inference if skipped or empty. Only a change writes the category and raises a green alert. Autofill defaults on, API and sandbox off. Use [I-TXN-300](/kb/rules/i-txn-3/#i-txn-300) for lookup and fallback.

**Conditions**

- A GSTIN exists, it or the category changed, autofill is active and the request is outside import for remote lookup.
- The autofill lookup also counts a record that has never been saved as changed.

**Settings**

- GST Settings requires `autofill_party_info` and `enable_api`, no `sandbox_mode` and either `api_secret` or site `ic_api_secret`.

**Edge cases**

- A GSTIN lookup that reports the registration as unregistered yields the category Unregistered, which the compatibility check of [I-TXN-004](/kb/rules/i-txn-1/#i-txn-004) then refuses because a GSTIN is present.
- Deemed Export without a GSTIN is not protected and is re-inferred.
- During a data import no lookup is made and the category is inferred locally.

**Evidence** [party.py L26–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/party.py#L26-L41) `set_gst_category`; [party.py L44–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/party.py#L44-L64) `fetch_or_guess_gst_category`; [__init__.py L992–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L992-L1017) `<module>`; [gst_settings.json L292–297](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L292-L297) `<module>`; [gst_settings.json L201–207](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L201-L207) `<module>`; [gst_settings.json L322–328](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L322-L328) `<module>`; [document.py L958–961](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L958-L961) `<module>`; [gstin_info.py L37–39](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L37-L39) `<module>`

**Tests cited** `TestUtils.test_gstin_info_fetched_only_when_gstin_or_category_changes`, `TestUtils.test_validate_deemed_export_party`

---

<a id="i-txn-003"></a>

### I-TXN-003 · Infer category locally

`defaulting` · trigger `validate` · applies to Company, Customer, Supplier, Address · India-specific · confidence high

Without GSTIN use Overseas for a known foreign country or a missing country with existing Overseas, otherwise Unregistered. With a GSTIN match in order Tax Deductor, Tax Collector, regular registration, UIN Holders, OIDAR or other Overseas. A regular match preserves Registered Regular, Registered Composition, SEZ, Deemed Export or Input Service Distributor and otherwise becomes Registered Regular. Both overseas patterns give Overseas and no match gives Registered Regular.

**Conditions**

- No protected category or lookup result has decided the category.

**Edge cases**

- Customer and Supplier records are passed to inference with whatever `country` they carry; with none, a party without GSTIN becomes Unregistered unless it is already Overseas.

**Evidence** [party.py L44–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/party.py#L44-L64) `fetch_or_guess_gst_category`; [__init__.py L513–551](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L513-L551) `<module>`; [__init__.py L1448–1476](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1448-L1476) `<module>`

**Tests cited** `TestUtils.test_validate_new_party_with_tcs`, `TestUtils.test_validate_oidar_party`, `TestUtils.test_guess_gst_category_for_oidar`

---

<a id="i-txn-004"></a>

### I-TXN-004 · Require compatible category

`validation` · trigger `validate` · applies to Company, Customer, Supplier, Address · India-specific · confidence high

Only Unregistered and Overseas can lack GSTIN. With GSTIN, regular, composition, SEZ, deemed export and input service distributor use the registered patterns. Overseas accepts nonresident or OIDAR patterns, UIN Holders use the international body pattern, and Tax Deductor and Tax Collector use their respective special formats.

**Conditions**

- Category selection has finished.

**Refused when**

- Without GSTIN another category is refused with both allowed alternatives.
- Unregistered with a GSTIN is refused as inconsistent.
- A pattern mismatch requires correction of the registration or category.

**Porting notes**

- See the chapter for the character positions. An unknown category with a GSTIN can fail on missing pattern access.

**Evidence** [party.py L18–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/party.py#L18-L23) `validate_party`; [address.py L52–58](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/address.py#L52-L58) `validate`; [__init__.py L417–450](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L417-L450) `<module>`; [__init__.py L1448–1476](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1448-L1476) `<module>`

**Tests cited** `TestUtils.test_validate_new_party`, `TestUtils.test_validate_new_party_with_tcs`

---

<a id="i-txn-005"></a>

### I-TXN-005 · Derive or validate PAN

`validation` · trigger `validate` · applies to Customer, Company, Supplier · India-specific · confidence high

A GSTIN replaces PAN with characters three through twelve if these are five uppercase letters, four digits and one uppercase letter, otherwise with empty text. Without GSTIN leave an absent PAN alone and trim and uppercase a supplied PAN before applying that same pattern.

**Conditions**

- Company, Customer or Supplier validation reaches PAN handling.

**Refused when**

- A supplied standalone PAN outside the pattern is refused as malformed.

**Edge cases**

- The setup wizard applies the same PAN handling to the new company before saving it, after clearing a GSTIN that fails validation.

**Evidence** [party.py L67–82](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/party.py#L67-L82) `validate_pan`; [__init__.py L453–462](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L453-L462) `<module>`; [__init__.py L1478–1478](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1478-L1478) `<module>`; [setup_wizard.py L82–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/setup_wizard.py#L82-L85) `setup_company_taxes`; [setup_wizard.py L99–104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/setup_wizard.py#L99-L104) `update_company_info`

**Tests cited** `TestUtils.test_oidar_gstin_on_address_does_not_set_pan`

---

<a id="i-txn-006"></a>

### I-TXN-006 · Offer related records after a registration change

`state` · trigger `validate` · applies to Company, Customer, Supplier, Address · India-specific · confidence high

When a saved party or address has its GSTIN replaced, `get_docs_with_previous_gstin` looks up the Address, Supplier, Customer and Company records that still carry the previous number, in that order of types. The lookup applies the current user's permissions, and the record being saved is excluded by matching both its type and its name. Only if matches remain are `previous_gstin` and the names grouped by type, as `docs_with_previous_gstin`, returned with the response so that the form can offer to update them. Nothing on the other records is changed by this step.

**Conditions**

- A request exists, `in_update_docs_with_previous_gstin` is false and a nonempty former GSTIN differs from the new one.
- A new record has no former number and triggers nothing. Removing the GSTIN (new value empty) still counts as a replacement.

**Refused when**

- A user without select or read permission on one of the four record types gets a permission error from the lookup, which interrupts the save.

**Porting notes**

- The list query uses framework visibility and default pagination.

**Open questions**

- Whether a missing read permission on Company (or another of the four types) really interrupts an ordinary party save was inferred from the query engine and not demonstrated by a test.

**Evidence** [party.py L85–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/party.py#L85-L98) `set_docs_with_previous_gstin`; [party.py L101–110](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/party.py#L101-L110) `get_docs_with_previous_gstin`; [party.py L18–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/party.py#L18-L23) `validate_party`; [hooks.py L162–167](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L162-L167) `<module>`; [qb_query.py L26–41](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L26-L41) `<module>`; [qb_query.py L193–211](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L193-L211) `<module>`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `<module>`; [__init__.py L1402–1405](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1402-L1405) `<module>`; [query.py L1501–1512](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1501-L1512) `<module>`

---

<a id="i-txn-007"></a>

### I-TXN-007 · Propagate replacement registration

`state` · trigger `api:india_compliance.gst_india.overrides.party.update_docs_with_previous_gstin, client: confirmation shown after saving a Company or party form` · applies to Company, Customer, Supplier, Address · India-specific · confidence high

This method copies a new GSTIN (`gstin`) and GST category (`gst_category`) to the records that still carried the old one. It first sets a request flag that stops the saves it performs from offering the same update again, then parses a JSON mapping of document types to lists of record names. Each record is loaded, given both values and saved, so the normal save checks and permissions apply. In the browser, after a save whose response lists such records, the user is shown them and asked to confirm; only on confirmation is the method called, sending an empty text for a cleared GSTIN. After the loop a green success alert is shown, even when the mapping is empty.

**Conditions**

- The caller supplies the registration, the category and a JSON mapping of document types to record names.
- The browser prompt appears only when the save response carries a list of records with the previous GSTIN.

**Steps**

1. Set `in_update_docs_with_previous_gstin`.
2. For every listed record load it, set `gstin` and `gst_category`, and save.
3. Show the success alert.

**Refused when**

- Any load or save exception stops the loop, clears the last message and reports the affected type, name and underlying failure.

**Edge cases**

- The method itself performs no permission check and relies on the save.
- The follow-up offer is also skipped outside a web request.

**Porting notes**

- A failure raises an error inside one request; whether earlier saves are rolled back depends on the framework transaction, so preserve all-or-nothing behaviour deliberately.

**Evidence** [party.py L113–132](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/party.py#L113-L132) `update_docs_with_previous_gstin`; [party.py L85–87](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/party.py#L85-L87) `set_docs_with_previous_gstin`; [party.js L5–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/party.js#L5-L37) `<module>`

---

<a id="i-txn-008"></a>

### I-TXN-008 · Create linked primary address

`defaulting` · trigger `after_insert` · applies to Customer, Supplier · India-specific · confidence high

Without the special first line no address is created. Otherwise insert an Address titled with the party name and linked to its type and name. Copy both lines, city, state, postal code, country, GSTIN, category and primary and shipping flags. Persist the new name in the party-specific primary address link and the rendered text in `primary_address`. Render the inserted address as a mapping with the country template or the default template and restricted globals. The party-specific link uses the lowercase party type followed by the primary address suffix.

**Conditions**

- The inserted party supplies `_address_line1`.
- The browser quick-entry form moves the first address line into `_address_line1` before saving the party.

**Refused when**

- If neither template exists, the renderer asks for a default address template.
- A template syntax error identifies the invalid template.
- The inserted Address runs the full address validation of [I-TXN-009](/kb/rules/i-txn-1/#i-txn-009) to [I-TXN-011](/kb/rules/i-txn-1/#i-txn-011) and the normal create permission check; any failure there stops the party creation.

**Edge cases**

- The two primary-address fields are written directly to the database after the party was inserted, without another party validation.

**Evidence** [party.py L135–149](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/party.py#L135-L149) `create_primary_address`; [party.py L152–169](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/party.py#L152-L169) `make_address`; [address.py L164–183](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L164-L183) `<module>`; [address.py L269–290](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L269-L290) `<module>`; [hooks.py L185–188](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L185-L188) `<module>`; [hooks.py L320–326](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L320-L326) `<module>`; [quick_entry.js L213–219](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/quick_entry.js#L213-L219) `<module>`; [hooks.py L164–167](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L164-L167) `<module>`

---

<a id="i-txn-009"></a>

### I-TXN-009 · Limit foreign categories

`validation` · trigger `validate` · applies to Address · India-specific · confidence high

An address outside India must use Overseas. The reverse implication does not apply to an Indian address.

**Conditions**

- The country differs from India.

**Refused when**

- Any other foreign category stops validation with a request to choose Overseas.

**Edge cases**

- An Indian address may carry the Overseas category (high seas sales). An address with an empty country also counts as outside India and must be Overseas.

**Evidence** [address.py L52–58](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/address.py#L52-L58) `validate`; [address.py L61–68](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/address.py#L61-L68) `validate_overseas_gst_category`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-010"></a>

### I-TXN-010 · Set state registration fields

`validation` · trigger `validate` · applies to Address · India-specific · confidence high

Outside India clear `gst_state` and `gst_state_number` and stop. Within India use the exact state name as `gst_state` and look up its two-character number in `STATE_NUMBERS`, preserving leading zeros. Compare it to the first two characters of any GSTIN. The chapter lists the complete state mapping.

**Conditions**

- State checks follow the country and category check.

**Refused when**

- A missing Indian state is refused as required.
- An unlisted name is refused with a request to select an available state.
- A conflicting GSTIN prefix is refused with the expected state and number.

**Edge cases**

- Other Territory and Other Countries are accepted state names for an Indian address, with numbers 97 and 96, and have no postal range so the interval check of [I-TXN-011](/kb/rules/i-txn-1/#i-txn-011) is skipped for them.

**Evidence** [address.py L71–104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/address.py#L71-L104) `validate_state`; [__init__.py L101–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L101-L140) `<module>`; [__init__.py L202–239](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L202-L239) `<module>`

---

<a id="i-txn-011"></a>

### I-TXN-011 · Check Indian postal prefixes

`validation` · trigger `validate` · applies to Address · India-specific · confidence high

Require six digits starting with a nonzero digit. Where the state has a range mapping, the integer first three digits must fall in at least one inclusive interval. Unmapped states bypass only the interval check. The prefix refusal omits the address link for unsaved addresses. Uploads use the narrower check in [I-TXN-285](/kb/rules/i-txn-3/#i-txn-285).

**Conditions**

- After the state check, the address is Indian and has a postal code.

**Refused when**

- Bad format stops validation with the length and leading digit rule.
- An out-of-range prefix is refused with the state and a reference to the master codes.

**Porting notes**

- Use the chapter’s state table for the exact inclusive intervals.

**Evidence** [address.py L52–58](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/address.py#L52-L58) `validate`; [__init__.py L465–510](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L465-L510) `<module>`; [__init__.py L1479–1479](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1479-L1479) `<module>`; [__init__.py L202–239](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L202-L239) `<module>`; [address.py L78–81](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/address.py#L78-L81) `validate_state`

**Tests cited** `TestUtils.test_validate_pincode`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-txn-012"></a>

### I-TXN-012 · Promote linked unregistered parties

`state` · trigger `on_update` · applies to Address · India-specific · confidence high

Derive PAN from the address number as in [I-TXN-005](/kb/rules/i-txn-1/#i-txn-005). Write GSTIN, category and derived PAN directly to each qualifying party. Skip other links and send one alert only if any party changed.

**Conditions**

- The address GSTIN changed to a nonempty value and the link identifies an Unregistered Customer or Supplier with absent or matching PAN.
- The address is saved (on update), including its first save, which counts as a GSTIN change.

**Edge cases**

- Every qualifying link of the address is updated, and the party's previous `gstin` is overwritten without being examined; only its category and `pan` are tested.
- If the address GSTIN holds no valid PAN the derived PAN is empty text, so only parties without a PAN qualify.
- A link that names a party record that does not exist makes the lookup fail, because the two values cannot be unpacked.

**Porting notes**

- Direct database writes bypass party save validation.

**Evidence** [address.py L14–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/address.py#L14-L49) `update_party_gstin_and_gst_category`; [document.py L958–961](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L958-L961) `<module>`; [__init__.py L461–462](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L461-L462) `<module>`

**Tests cited** `TestUtils.test_oidar_gstin_on_address_does_not_set_pan`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-013"></a>

### I-TXN-013 · Default transporter registration

`defaulting` · trigger `validate` · applies to Supplier · India-specific · confidence high

Copy GSTIN to the transporter identifier, alert the user and leave the identifier check immediately. Nontransporters and suppliers missing both numbers get no default. This happens before shared party normalization and reverse charge derivation. A copied value bypasses the supplier’s separate transporter format and length checks.

**Conditions**

- A transporter has GSTIN and lacks `gst_transporter_id`.

**Evidence** [supplier.py L9–11](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/supplier.py#L9-L11) `validate`; [supplier.py L14–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/supplier.py#L14-L34) `validate_gst_transporter_id`; [hooks.py L320–326](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L320-L326) `<module>`; [supplier.py L35–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/supplier.py#L35-L37) `validate_gst_transporter_id`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-014"></a>

### I-TXN-014 · Compare transporter identities

`validation` · trigger `validate` · applies to Supplier · India-specific · confidence high

When both numbers exist compare characters three through twelve before normalization. Trim and uppercase the supplied identifier and require 15 characters and the registered pattern in [I-TXN-004](/kb/rules/i-txn-1/#i-txn-004). Transporter validation skips the check digit.

**Conditions**

- The supplier is marked `is_transporter` and has its own `gst_transporter_id`.

**Refused when**

- Different embedded PAN portions stop saving with both values.
- Incorrect length stops saving with the required transporter identifier length.
- A failed registered pattern stops saving as an invalid transporter identifier.

**Edge cases**

- The embedded PAN comparison runs on the raw values before trimming and uppercasing and is case sensitive, so an identifier typed in lower case or with leading spaces can be refused as a PAN mismatch even though it is the same number.
- The comparison is skipped when the supplier has no `gstin`; the trimming, length and pattern checks still run on the identifier.

**Evidence** [supplier.py L20–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/supplier.py#L20-L23) `validate_gst_transporter_id`; [supplier.py L35–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/supplier.py#L35-L61) `validate_gst_transporter_id`; [__init__.py L393–407](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L393-L407) `<module>`; [__init__.py L1448–1453](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1448-L1453) `<module>`; [supplier.py L14–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/supplier.py#L14-L23) `validate_gst_transporter_id`

---

<a id="i-txn-015"></a>

### I-TXN-015 · Derive supplier reverse charge

`defaulting` · trigger `validate` · applies to Supplier · India-specific · confidence high

When a supplier has a tax category, saving the supplier reads the category's `is_reverse_charge` value and writes it, converted to an integer, into `is_reverse_charge_applicable`. This overwrites whatever the user had set, so a category without reverse charge turns the supplier flag off. A missing or invalid lookup result becomes zero. Without a tax category the flag is left unchanged. The write happens after the transporter checks and before the shared party validation.

**Conditions**

- The supplier has a tax category.

**Edge cases**

- A manual tick of `is_reverse_charge_applicable` is lost on every save while a tax category without reverse charge is selected.

**Evidence** [supplier.py L9–11](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/supplier.py#L9-L11) `validate`; [supplier.py L64–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/supplier.py#L64-L72) `apply_reverse_charge_by_tax_category`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `<module>`; [hooks.py L320–326](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L320-L326) `<module>`

---

<a id="i-txn-016"></a>

### I-TXN-016 · Clear deleted company selections

`state` · trigger `on_trash` · applies to Company · India-specific · confidence high

Find singleton company selections matching the deleted name in GST Invoice Management System, GST Return Export, GSTR-1 and Purchase Reconciliation Tool. Blank company and `company_gstin` for those singletons and clear their document caches. Other selections stay intact.

**Conditions**

- The deleted company is Indian.

**Evidence** [company.py L10–15](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L10-L15) `<module>`; [company.py L24–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L24-L29) `on_trash`; [company.py L32–56](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L32-L56) `clear_company_from_single_doctypes`

**Tests cited** `TestCompany.test_company_is_cleared_from_gst_settings`

---

<a id="i-txn-017"></a>

### I-TXN-017 · Remove deleted company settings

`state` · trigger `on_trash` · applies to Company · India-specific · confidence high

Filter its rows from GST Settings accounts, credentials and applicable e-invoice companies. Reconsider e-invoicing only if that last count changed and save settings with mandatory checks suppressed.

**Conditions**

- The deleted company is Indian.

**Settings**

- GST Settings retains other companies in `gst_accounts`, credentials and `e_invoice_applicable_companies`.

**Edge cases**

- The settings are saved through the ordinary document save, so the settings validations run as part of deleting the company.
- All accounts, credentials and applicability rows of the company are removed in one save, also when the company had none.

**Evidence** [company.py L17–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L17-L21) `<module>`; [company.py L24–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L24-L29) `on_trash`; [company.py L59–73](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L59-L73) `remove_gst_settings_for_company`

**Tests cited** `TestCompany.test_company_is_cleared_from_gst_settings`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-018"></a>

### I-TXN-018 · Disable empty restricted e-invoicing

`state` · trigger `on_trash` · applies to Company · India-specific · confidence high

Switch off e-invoicing and issue an orange alert naming the removed company. Preserve the selection restriction and leave e-invoicing alone if any condition fails. All three switches default off. This deletion path tests flags directly without requiring API credentials.

**Conditions**

- Removal changed the company list, now empty, with API, e-invoice and company restriction enabled.

**Settings**

- GST Settings `enable_api`, `enable_e_invoice` and `apply_e_invoice_only_for_selected_companies` must all be set.

**Evidence** [company.py L69–70](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L69-L70) `remove_gst_settings_for_company`; [company.py L76–90](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L76-L90) `disable_e_invoice_if_not_applicable`; [gst_settings.json L201–207](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L201-L207) `<module>`; [gst_settings.json L259–264](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L259-L264) `<module>`; [gst_settings.json L330–337](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L330-L337) `<module>`

**Tests cited** `TestCompany.test_company_is_cleared_from_gst_settings`

---

<a id="i-txn-019"></a>

### I-TXN-019 · Install Indian company defaults

`automation` · trigger `on_update` · applies to Company · India-specific · confidence high

When a Company is saved for India with the country-change flag set, the application installs its GST defaults. Outside the setup wizard it first builds tax templates using the company `default_gst_rate`; inside the wizard the wizard makes that call itself. In both cases it then requests the accounts Customs Duty Payable under Duties and Taxes, Customs Duty Expense under Stock Expenses, GST Expense under Indirect Expenses and ISD Distribution Provisional under Tax Assets, linking them through `default_customs_payable_account`, `default_customs_expense_account`, `default_gst_expense_account` and `default_isd_provisional_account` under [I-TXN-020](/kb/rules/i-txn-1/#i-txn-020).

**Conditions**

- The request flag `country_change` is set and `country` is India. ERPNext sets the flag when an existing company changes country, or when the saved company has no accounts yet and chart creation is not suppressed; otherwise nothing is installed.

**Edge cases**

- A post-installation patch separately requests the customs, GST expense and ISD accounts for every existing Indian company, whatever the country-change flag.

**Evidence** [company.py L93–97](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L93-L97) `make_company_fixtures`; [company.py L100–107](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L100-L107) `create_company_fixtures`; [company.py L110–123](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L110-L123) `make_default_customs_accounts`; [company.py L126–132](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L126-L132) `make_default_gst_expense_accounts`; [company.py L135–141](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L135-L141) `make_default_isd_provisional_account`; [company.py L699–703](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L699-L703) `<module>`; [company.py L441–443](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/setup/doctype/company/company.py#L441-L443) `<module>`; [hooks.py L179–182](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L179-L182) `<module>`; [update_company_fixtures.py L16–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/post_install/update_company_fixtures.py#L16-L30) `execute`

**Tests cited** `TestCompany.test_tax_defaults_setup`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-020"></a>

### I-TXN-020 · Create missing default accounts

`defaulting` · trigger `called-by:create_company_fixtures` · applies to Company · India-specific · confidence high

`create_default_company_account` looks for one group account of the requested parent name in the company and does nothing at all if none exists. Otherwise it inserts a non-group account of type Tax below it, ignoring permissions, mandatory fields, root company validation and duplicates. If a company field was named and that company default is still empty, it then writes the account's name to the field without changing the company modification time. A duplicate insert is not an error, so an account that already exists under the same record name is still linked to an empty default.

**Conditions**

- A group account with the given parent name exists in this company.

**Edge cases**

- The account type is Tax even for the two expense accounts.
- A company default that is already filled is left unchanged, although the insert is still attempted.
- The parent lookup applies no disabled filter and no explicit ordering.

**Evidence** [company.py L349–382](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L349-L382) `create_default_company_account`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-txn-021"></a>

### I-TXN-021 · Authorize tax setup

`permission` · trigger `api:india_compliance.gst_india.overrides.company.make_default_tax_templates, client: make_default_tax_template on the Company form, called-by:create_company_fixtures and the setup wizard` · applies to Company · India-specific · confidence high

This method creates the default GST tax setup of a company. The caller must have write permission on that `Company` record. It loads the shipped defaults for the given rate (`gst_rate`; an empty or zero rate means 18, scaling is in [I-TXN-022](/kb/rules/i-txn-1/#i-txn-022)), reuses active default tax categories ([I-TXN-023](/kb/rules/i-txn-1/#i-txn-023)) and drops templates for categories the company already covers ([I-TXN-024](/kb/rules/i-txn-1/#i-txn-024)), hands the result to the detailed-data importer, and then registers the default accounts in `GST Settings` ([I-TXN-025](/kb/rules/i-txn-1/#i-txn-025)). On the Company form the action does nothing unless the company country is India, passes `default_gst_rate`, and reports success afterwards.

**Conditions**

- The caller supplies a company and optionally a GST rate.
- Automatic company setup calls it only outside the setup wizard; the wizard calls it itself with the chosen rate.

**Steps**

1. Check write permission on the company.
2. Load defaults for the rate.
3. Reuse existing categories and remove covered templates.
4. Import categories and templates.
5. Update `GST Settings`.

**Settings**

- `GST Settings` `gst_accounts` receives the default account rows.

**Refused when**

- Missing Company write access prevents setup with a permission failure.

**Evidence** [company.py L144–151](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L144-L151) `make_default_tax_templates`; [company.py L212–222](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L212-L222) `get_tax_defaults`; [company.py L100–103](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L100-L103) `create_company_fixtures`; [company.js L38–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/company.js#L38-L48) `<module>`; [setup_wizard.py L131–131](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/setup_wizard.py#L131-L131) `<module>`; [company.py L252–257](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L252-L257) `update_gst_settings`

**Tests cited** `TestCompany.test_tax_templates_use_existing_default_tax_category`

---

<a id="i-txn-022"></a>

### I-TXN-022 · Scale shipped tax rates

`calculation` · trigger `called-by:make_default_tax_templates` · applies to Company · India-specific · confidence high

Use 18 for any false input and round to three places. At 18 return the loaded tax defaults unchanged. Otherwise visit all tax rows of wildcard sales and purchase templates and replace each account rate based on its original magnitude. Apply [I-TXN-289](/kb/rules/i-txn-3/#i-txn-289) at both rounding steps. A truthy nonnumeric input converts to zero after the default test.

**Conditions**

- Default setup receives an optional rate. Only a converted rate different from 18 triggers substitution.

**Edge cases**

- The replacement does not restore the original sign.
- Item tax templates are not rescaled. A truthy value that converts to zero, such as the text 0, replaces every transaction template rate by zero.

**Formula**

New rate = requested rounded rate if absolute original rate equals 18, otherwise half the requested rounded rate rounded to three places.

**Evidence** [company.py L212–222](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L212-L222) `get_tax_defaults`; [company.py L225–235](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L225-L235) `modify_tax_defaults`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `<module>`

**Tests cited** `TestCompany.test_get_tax_defaults`

---

<a id="i-txn-023"></a>

### I-TXN-023 · Reuse active default categories

`defaulting` · trigger `called-by:make_default_tax_templates` · applies to Company · India-specific · confidence high

Index existing defaults globally by both flags, treating missing incoming flags as zero. Remove matching incoming defaults and map their titles to existing names. Preserve unmatched and nondefault categories. There is no company filter, explicit sort or limit. The last existing category returned for a flag pair wins.

**Conditions**

- A shipped default matches an enabled India Compliance default on interstate and reverse charge flags.

**Evidence** [company.py L154–168](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L154-L168) `reuse_existing_tax_defaults`; [company.py L171–191](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L171-L191) `replace_default_tax_categories`

**Tests cited** `TestCompany.test_tax_templates_use_existing_default_tax_category`

---

<a id="i-txn-024"></a>

### I-TXN-024 · Avoid template duplication

`defaulting` · trigger `called-by:make_default_tax_templates` · applies to Company · India-specific · confidence high

For each template type separately collect set categories on enabled templates for this company. Apply title replacements and keep only templates whose resolved category is absent, writing that category into each retained template.

**Conditions**

- The wildcard setup contains sales or purchase templates.

**Edge cases**

- The existing set is not expanded during this pass.

**Evidence** [company.py L159–168](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L159-L168) `reuse_existing_tax_defaults`; [company.py L194–209](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L194-L209) `get_missing_tax_templates`

**Tests cited** `TestCompany.test_tax_templates_use_existing_default_tax_category`

---

<a id="i-txn-025"></a>

### I-TXN-025 · Register complete account groups

`defaulting` · trigger `called-by:make_default_tax_templates` · applies to Company · India-specific · confidence high

Collect configured central, state and integrated account links across all GST Settings rows. Look up company accounts named Input Tax or Output Tax followed by CGST, SGST or IGST, with and without the RCM suffix. If none exist notify and skip saving. Otherwise append only complete triples with no link already in the original collection, in order Input, Output, Purchase Reverse Charge and Sales Reverse Charge, using input then output for the RCM pairs. Save, bypassing mandatory checks only during installation. Resolve links under [I-TXN-288](/kb/rules/i-txn-3/#i-txn-288). Even a nonempty lookup with no qualifying triple triggers a save.

**Conditions**

- Setup has imported company tax defaults.

**Settings**

- GST Settings `gst_accounts` supplies the duplicate check and receives each new triple.

**Edge cases**

- The duplicate list is built once, before any triple is appended, from the central, state and integrated links of every company row; a second row of the same account type for the company can therefore be added when its links differ, and lookups then use the first one.
- No group of type Output Refund is registered, and cess accounts are never filled in by this step.
- The final save is an ordinary GST Settings save and can fail on its validations.

**Evidence** [company.py L238–315](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L238-L315) `update_gst_settings`; [company.py L318–346](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L318-L346) `add_accounts_in_gst_settings`; [__init__.py L800–802](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L800-L802) `<module>`; [company.py L279–309](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L279-L309) `update_gst_settings`

**Tests cited** `TestCompany.test_tax_defaults_setup`

---

<a id="i-txn-026"></a>

### I-TXN-026 · List printable company attributes

`integration` · trigger `api:india_compliance.gst_india.overrides.company.get_default_print_options, client: choices for print_label in the Company bank and registration print tables` · applies to Company · India-specific · confidence high

This method returns a fixed list of print labels for the Company form. When the integer value of `for_bank` is not zero it returns, in this order, the labels for account number, bank name, branch, IFSC code and UPI ID. When it is zero it returns the labels for MSME number, MSME type, LLPIN and LUT number. It performs no permission check because the lists are static. The Company form requests the bank list for `bank_details_for_printing` and the registration list for `registration_details_for_printing`, and lets a user keep a label that is not in the list.

**Conditions**

- `for_bank` defaults to one.

**Edge cases**

- Text that cannot be converted to an integer fails at the conversion.

**Evidence** [company.py L385–391](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/company.py#L385-L391) `get_default_print_options`; [company.js L12–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/company.js#L12-L35) `<module>`

---

<a id="i-txn-027"></a>

### I-TXN-027 · Keep one enabled default per scenario

`validation` · trigger `validate` · applies to Tax Category · India-specific · confidence high

Check other enabled defaults for identical `is_inter_state` and `is_reverse_charge` values. Ignore the current name, disabled categories and ordinary user categories.

**Conditions**

- The category is enabled and marked `is_india_compliance_default`.

**Refused when**

- A matching default blocks save with a link to the conflicting category.

**Porting notes**

- An existence query alone does not serialize concurrent inserts.

**Evidence** [tax_category.py L5–25](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/tax_category.py#L5-L25) `validate`

**Tests cited** `TestTaxCategoryAutoSelection.test_duplicate_india_compliance_default_is_blocked`, `TestTaxCategoryAutoSelection.test_disabled_default_does_not_conflict`, `TestTaxCategoryAutoSelection.test_active_default_allowed_when_existing_default_is_disabled`, `TestTaxCategoryAutoSelection.test_plain_user_tax_category_is_allowed`

---

<a id="i-txn-028"></a>

### I-TXN-028 · Pass classification to item creation

`state` · trigger `before_insert, before_validate` · applies to Fee Category, Clinical Procedure Template, Observation Template, Therapy Type, Healthcare Service Unit Type, Therapy Plan Template, Medication Linked Item · India-specific · confidence high

Store the code in the request flag `cross_app_hsn_code` for subsequent item validation. A missing field or blank value leaves any flag alone.

**Conditions**

- The source document has a nonempty `gst_hsn_code`.

**Edge cases**

- The flag lives for the rest of the request. If no Item is validated after it is set, the next Item validated in that request receives the code.

**Evidence** [cross_app_hsn_code.py L4–7](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/cross_app_hsn_code.py#L4-L7) `before_update`; [hooks.py L362–374](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L362-L374) `<module>`

**Tests cited** `TestCrossAppHSNCode.test_doctype_without_hsn_field_is_skipped`, `TestCrossAppHSNCode.test_hsn_code_is_passed_on_to_the_item`

---

<a id="i-txn-029"></a>

### I-TXN-029 · Consume pending classification

`defaulting` · trigger `validate` · applies to Item · India-specific · confidence high

Overwrite the item’s `gst_hsn_code` with the pending value and delete the flag before classification validation. Otherwise preserve the item value.

**Conditions**

- The `cross_app_hsn_code` flag is set.

**Edge cases**

- The pending value is taken from a shared request flag, so it applies to whichever Item is validated first, whether or not that Item was created from the source record.

**Evidence** [item.py L8–11](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/item.py#L8-L11) `validate`; [item.py L14–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/item.py#L14-L22) `update_hsn_code`

**Tests cited** `TestCrossAppHSNCode.test_hsn_code_is_passed_on_to_the_item`

---

<a id="i-txn-030"></a>

### I-TXN-030 · Validate sales item classification

`validation` · trigger `validate` · applies to Item · India-specific · confidence high

Require a code whose length is four, six or eight and at least the configured integer minimum. Other items skip this check. Validation defaults on with a minimum of six. Here length is tested as supplied without transaction space removal or a numeric character test.

**Conditions**

- The item is a sales item and HSN validation is enabled.

**Settings**

- GST Settings `validate_hsn_code` activates the check and `min_hsn_digits` narrows allowed lengths.

**Refused when**

- An absent code is refused as mandatory.
- A disallowed length is refused with the acceptable lengths.

**Edge cases**

- If the configured minimum exceeds 8 no length is allowed, so every nonempty code of a sales item is refused.

**Evidence** [item.py L25–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/item.py#L25-L30) `validate_hsn_code`; [gst_hsn_code.py L115–133](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_hsn_code/gst_hsn_code.py#L115-L133) `<module>`; [__init__.py L632–643](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L632-L643) `<module>`; [__init__.py L1529–1529](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1529-L1529) `<module>`; [gst_settings.json L130–145](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L130-L145) `<module>`; [__init__.py L1529–1529](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1529-L1529) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-031"></a>

### I-TXN-031 · Inherit classification taxes

`defaulting` · trigger `validate` · applies to Item · India-specific · confidence high

Append each GST HSN Code tax row in order with `item_tax_template`, `tax_category`, `valid_from`, `minimum_net_rate` and `maximum_net_rate`. Existing taxes prevent all inheritance. Inheritance also runs for nonsales items and when validation is disabled. The master lookup uses the exact code.

**Conditions**

- The item has a classification and its tax table is empty.

**Refused when**

- A classification code with no GST HSN Code record stops the Item save with a not-found error from the record load.

**Edge cases**

- The browser applies its own, narrower copy of this default under [I-TXN-306](/kb/rules/i-txn-3/#i-txn-306).

**Evidence** [item.py L8–11](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/item.py#L8-L11) `validate`; [item.py L33–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/item.py#L33-L49) `set_taxes_from_hsn_code`; [item.py L25–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/item.py#L25-L30) `validate_hsn_code`

---

<a id="i-txn-032"></a>

### I-TXN-032 · Normalize template treatment and rate

`validation` · trigger `validate` · applies to Item Tax Template · India-specific · confidence high

Convert the GST rate to a number. Force it to zero for every treatment other than Taxable. Taxable requires a positive rate at most 100. Apply [I-TXN-289](/kb/rules/i-txn-3/#i-txn-289) without precision before treatment and range checks, so missing and invalid rates become zero.

**Conditions**

- Template validation runs before row comparisons.

**Refused when**

- Taxable with zero is refused because it needs a rate.
- A negative rate or one above 100 is refused with the allowed range.

**Evidence** [item_tax_template.py L9–12](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/item_tax_template.py#L9-L12) `validate`; [item_tax_template.py L15–24](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/item_tax_template.py#L15-L24) `validate_zero_tax_options`; [item_tax_template.py L27–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/item_tax_template.py#L27-L29) `validate_tax_rates`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `<module>`

**Tests cited** `TestTransaction.test_validate_zero_tax_options`, `TestTransaction.test_validate_tax_rates`

---

<a id="i-txn-033"></a>

### I-TXN-033 · Check component rate magnitudes

`validation` · trigger `validate` · applies to Item Tax Template · India-specific · confidence high

Compare the absolute row rate, default zero, exactly against half the GST rate for local accounts or the full rate for interstate accounts. Ignore other accounts and skip when neither set exists. For each row test local mismatch first. If it passes, also test integrated membership even on a local account. Record expected rates by index with later discrepancies replacing earlier ones at that index. Round only the displayed rates by the system method in [I-TXN-289](/kb/rules/i-txn-3/#i-txn-289).

**Conditions**

- Taxes exist and a nonthrowing combined sales and purchase lookup yields intra-state or interstate accounts.

**Refused when**

- Any mismatch blocks saving with all offending indices and expected percentages rounded to two places.
- A template without a company is refused by the account lookup, which asks for the company even though missing account groups are tolerated.

**Edge cases**

- A template whose treatment is not Taxable has its rate forced to 0 before this check, so any GST account row with a nonzero rate is refused.

**Evidence** [item_tax_template.py L31–65](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/item_tax_template.py#L31-L65) `validate_tax_rates`; [item_tax_template.py L15–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/item_tax_template.py#L15-L18) `validate_zero_tax_options`; [__init__.py L796–797](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L796-L797) `<module>`

**Tests cited** `TestTransaction.test_item_tax_template_for_foreign_company`, `TestTransaction.test_item_tax_template_for_indian_company`, `TestTransaction.test_validate_tax_rates`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-034"></a>

### I-TXN-034 · Supply template account choices

`integration` · trigger `api:india_compliance.gst_india.overrides.item_tax_template.get_valid_gst_accounts` · applies to Item Tax Template · India-specific · confidence high

The endpoint `get_valid_gst_accounts` returns four lists for a company, in this order: all GST accounts of the sales and purchase groups, the intra-state accounts, the inter-state accounts, and the accounts whose template rate is negative. The first three come from the account lookup of [I-TXN-048](/kb/rules/i-txn-1/#i-txn-048) with missing groups tolerated, keeping blank and repeated entries. The negative list holds all Sales Reverse Charge accounts, then all Output Refund accounts, and then all Purchase Reverse Charge accounts only if the single looked-up purchase template tax row using one of them has `add_deduct_tax` equal to Add. That lookup is made only when purchase reverse charge accounts exist, filters only on the parent type and the account head, and has no disabled filter or explicit ordering.

**Conditions**

- The caller can read Item Tax Template.

**Refused when**

- Lack of template read access causes a permission refusal.

**Edge cases**

- The browser uses these lists as described in [I-TXN-305](/kb/rules/i-txn-3/#i-txn-305).

**Porting notes**

- Mixed purchase conventions depend on which row the database returns.

**Evidence** [item_tax_template.py L68–75](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/item_tax_template.py#L68-L75) `get_valid_gst_accounts`; [item_tax_template.py L78–109](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/item_tax_template.py#L78-L109) `get_accounts_with_negative_rate`; [item_tax_template.py L97–104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/item_tax_template.py#L97-L104) `get_accounts_with_negative_rate`

---

<a id="i-txn-035"></a>

### I-TXN-035 · Maintain reconciliation email default

`state` · trigger `after_rename, on_trash` · applies to Email Template · India-specific · confidence high

On rename replace the matching Property Setter value with the new name. On deletion set it to null. Clear the tool cache only after a match.

**Conditions**

- The Purchase Reconciliation Tool property `default_email_template` equals the former template name.

**Edge cases**

- The new name is the second positional argument of the rename event. Only the Property Setter value is changed.

**Evidence** [email_template.py L4–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/email_template.py#L4-L8) `after_rename`; [email_template.py L11–12](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/email_template.py#L11-L12) `on_trash`; [__init__.py L137–153](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/setup/__init__.py#L137-L153) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-036"></a>

### I-TXN-036 · Require company registration on GST accounts

`validation` · trigger `validate` · applies to GL Entry · India-specific · confidence high

Block posting in this case and direct the user to repair transaction registrations through the GST balance report. A cancellation, supplied number, other company or non-GST account bypasses the check. Use [I-TXN-040](/kb/rules/i-txn-1/#i-txn-040) for registration and [I-TXN-111](/kb/rules/i-txn-1/#i-txn-111) for the configured head collection, independently of the rounding switch.

**Conditions**

- The entry is uncancelled, lacks `company_gstin`, passes the Indian registration test and uses a configured company GST account.

**Settings**

- GST Settings `gst_accounts` identifies the company’s covered accounts.

**Refused when**

- Posting to a covered account without company registration under these conditions requires a GSTIN repair.

**Edge cases**

- The check applies to every ledger row validation, whatever voucher type creates the row.

**Evidence** [gl_entry.py L10–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/gl_entry.py#L10-L23) `validate`; [__init__.py L906–917](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L906-L917) `<module>`; [transaction.py L195–202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L195-L202) `is_indian_registered_company`; [__init__.py L903–904](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L903-L904) `<module>`

**Tests cited** `TestGLEntryValidate.test_submit_gst_transaction_with_company_gstin`, `TestGLEntryValidate.test_submit_non_gst_transaction`, `TestGLEntryValidate.test_submit_transaction_without_company_gstin_on_gst_accounts_throws`, `TestGLEntryValidate.test_cancel_transaction_without_company_gstin_on_gst_accounts`

---

<a id="i-txn-037"></a>

### I-TXN-037 · Carry registration to ledger

`defaulting` · trigger `called-by:AccountsController.get_gl_dict` · applies to GL Entry · India-specific · confidence high

Copy that registration into the regional ledger dictionary. A missing value leaves any existing dictionary entry unchanged.

**Conditions**

- The source document supplies `company_gstin`.

**Edge cases**

- The ledger builder applies this before merging the caller's own row values, so a `company_gstin` passed by the caller overrides the document value.

**Evidence** [gl_entry.py L26–28](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/gl_entry.py#L26-L28) `update_gl_dict_with_regional_fields`; [hooks.py L383–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L383-L385) `<module>`; [accounts_controller.py L1724–1741](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/accounts_controller.py#L1724-L1741) `<module>`

**Tests cited** `TestRegionalOverrides.test_update_gl_dict_with_regional_fields`

---

<a id="i-txn-038"></a>

### I-TXN-038 · Classify journal accounts

`state` · trigger `validate` · applies to Journal Entry · India-specific · confidence high

Assign `gst_tax_type` from the account map for each journal line, clearing unmatched values. Without rows or a map skip assignment. Use the global map and suffix rules in [I-TXN-051](/kb/rules/i-txn-1/#i-txn-051). Only registration under [I-TXN-040](/kb/rules/i-txn-1/#i-txn-040) gates this journal path, so opening status is no exemption.

**Conditions**

- The company passes the Indian registration test and both account rows and a tax map exist.

**Evidence** [journal_entry.py L23–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/journal_entry.py#L23-L30) `validate`; [journal_entry.py L10–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/journal_entry.py#L10-L20) `set_gst_tax_type`; [transaction.py L195–202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L195-L202) `is_indian_registered_company`; [__init__.py L868–894](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L868-L894) `<module>`

**Tests cited** `TestJournalEntry.test_gst_tax_type_set_in_journal_entry`

---

<a id="i-txn-039"></a>

### I-TXN-039 · Resolve journal registration

`validation` · trigger `validate` · applies to Journal Entry · India-specific · confidence high

Check permission on the company and gather distinct populated GSTINs from linked addresses, including distributor registrations. Prepend the company default if populated and absent from the list. Use the sole resulting GSTIN if the lookup returns exactly one. Leave an already supplied number or an untyped journal alone. The distinct address query has no disabled filter, explicit order or limit. A company default alone can therefore suffice. Even with no new mapping, existing typed rows can trigger the requirement.

**Conditions**

- An Indian registered company journal lacks `company_gstin` and any account row has a GST type.

**Refused when**

- Zero or multiple choices prevent saving and require an explicit company GSTIN.
- Lack of access to the company prevents listing its registrations.

**Edge cases**

- A `company_gstin` that the user supplied is never checked against the company's registrations.
- The browser offers the same choices, fills the field only when exactly one exists and marks it required when a row uses a GST account ([I-TXN-308](/kb/rules/i-txn-3/#i-txn-308)).

**Evidence** [journal_entry.py L23–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/journal_entry.py#L23-L30) `validate`; [journal_entry.py L33–39](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/journal_entry.py#L33-L39) `set_or_validate_company_gstin`; [journal_entry.py L42–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/journal_entry.py#L42-L43) `has_gst_accounts`; [__init__.py L237–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L237-L269) `<module>`; [journal_entry.py L10–20](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/journal_entry.py#L10-L20) `set_gst_tax_type`

**Tests cited** `TestJournalEntry.test_auto_set_company_gstin_for_single_linked_gstin`, `TestJournalEntry.test_validate_mandatory_company_gstin_if_multiple_gstins`

---

<a id="i-txn-040"></a>

### I-TXN-040 · Determine registration and validation bypass

`validation` · trigger `called-by:ignore_gst_validations` · applies to all transactions · India-specific · confidence high

Any `company_gstin` on the document establishes registration immediately. Otherwise require cached company country India and a category different from Unregistered. Skip ordinary GST checks for a failed registration test or `is_opening` equal to Yes.

**Conditions**

- A transaction is evaluated for GST handling.

**Edge cases**

- A company with a blank GST category and country India counts as registered, because only the exact value Unregistered or another country fails the test.
- A document that carries a `company_gstin` is treated as registered without looking at the company at all.

**Evidence** [transaction.py L195–202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L195-L202) `is_indian_registered_company`; [transaction.py L2032–2034](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2032-L2034) `ignore_gst_validations`

**Tests cited** `TestTransaction.test_transaction_for_unregistered_company`, `TestTransaction.test_transaction_for_foreign_company`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-041"></a>

### I-TXN-041 · Identify automatic scope exceptions

`state` · trigger `before_validate, validate, after_mapping, before_update_after_submit` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Give Opening Entry priority when `is_opening` is Yes. Otherwise a nonempty company GSTIN equal to the party GSTIN sets Same GSTIN. Each returns an affirmative scope exclusion before return or user rules. Run before the validation bypass test, again during active validation after any new document address refresh, and on mapping with a source. These writes require the reason field. Submitted synchronization also computes this result for the flag comparison in [I-TXN-121](/kb/rules/i-txn-1/#i-txn-121) without writing it. Apply [I-TXN-040](/kb/rules/i-txn-1/#i-txn-040) to registration and compare `company_gstin` with `billing_address_gstin` on sales invoices or `supplier_gstin` on purchase invoices.

**Conditions**

- A registered Indian Sales Invoice or Purchase Invoice is being classified.
- The setter requires `out_of_scope_reason` and mapping requires a source. Validation repeats the setter only outside bypass. Submitted comparison requires active checks, status one and support for the exclusion flag.

**Evidence** [transaction.py L2056–2066](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2056-L2066) `get_out_of_scope`; [__init__.py L95–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L95-L98) `<module>`; [transaction.py L1759–1763](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1759-L1763) `before_validate_transaction`; [transaction.py L1804–1815](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1804-L1815) `validate_transaction`; [transaction.py L1961–1966](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1961-L1966) `after_mapping`; [transaction.py L2037–2041](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2037-L2041) `set_out_of_scope_of_gst`; [transaction.py L2160–2171](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2160-L2171) `sync_address_dependent_fields_after_submit`; [transaction.py L195–202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L195-L202) `is_indian_registered_company`; [transaction.py L975–991](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L975-L991) `_get_address_fields`; [transaction.py L1009–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1009-L1017) `_get_address_fields`; [get_item_details.py L41–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L41-L48) `<module>`

**Tests cited** `TestTransaction.test_out_of_scope_of_gst_set_by_ic`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="i-txn-042"></a>

### I-TXN-042 · Resolve inherited and manual exclusions

`state` · trigger `before_validate, validate, after_mapping, before_update_after_submit` · applies to all transactions · India-specific · confidence high

A return linked by `return_against` inherits only a Marked by User reason from its original, otherwise clearing exclusion. Without a link clear stale automatic reasons or an unticked exclusion. Treat any remaining tick as Marked by User. Run before the validation bypass test, again during active validation after any new document address refresh, and on mapping with a source. These writes require the reason field. Submitted synchronization also computes this result for the flag comparison in [I-TXN-121](/kb/rules/i-txn-1/#i-txn-121) without writing it. The original lookup uses the same document type and the link alone, including when no return flag is set. A missing original clears both fields to zero and empty text respectively.

**Conditions**

- No automatic exception won.
- The setter requires `out_of_scope_reason` and mapping requires a source. Validation repeats the setter only outside bypass. Submitted comparison requires active checks, status one and support for the exclusion flag.

**Evidence** [transaction.py L2068–2077](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2068-L2077) `get_out_of_scope`; [__init__.py L95–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L95-L98) `<module>`; [transaction.py L1759–1763](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1759-L1763) `before_validate_transaction`; [transaction.py L1804–1815](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1804-L1815) `validate_transaction`; [transaction.py L1961–1966](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1961-L1966) `after_mapping`; [transaction.py L2037–2041](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2037-L2041) `set_out_of_scope_of_gst`; [transaction.py L2160–2171](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2160-L2171) `sync_address_dependent_fields_after_submit`

**Tests cited** `TestTransaction.test_out_of_scope_of_gst`, `TestTransaction.test_out_of_scope_of_gst_set_by_ic`

---

<a id="i-txn-043"></a>

### I-TXN-043 · Control automatic tax insertion

`state` · trigger `before_validate, validate, after_mapping` · applies to all transactions · India-specific · confidence high

Write the derived flag and reason. For nonopening exclusions disable automatic taxes if still enabled, record ownership through `out_of_scope_skips_taxes` and zero supported `is_reverse_charge` and `is_export_with_gst` fields. For opening or included transactions consume that ownership marker and clear `dont_auto_add_taxes` only when this logic set it. Run before the validation bypass test, again during active validation after any new document address refresh, and on mapping with a source. These writes require the reason field. Even if suppression was already active, reset both supported payment fields to zero for nonopening exclusions.

**Conditions**

- The setter requires `out_of_scope_reason` and mapping requires a source. Validation repeats the setter only outside bypass.

**Evidence** [transaction.py L2037–2053](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2037-L2053) `set_out_of_scope_of_gst`; [transaction.py L2080–2087](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2080-L2087) `untick_gst_payment`; [__init__.py L95–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L95-L98) `<module>`; [transaction.py L1759–1763](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1759-L1763) `before_validate_transaction`; [transaction.py L1804–1815](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1804-L1815) `validate_transaction`; [transaction.py L1961–1966](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1961-L1966) `after_mapping`

**Tests cited** `TestTransaction.test_out_of_scope_of_gst`, `TestTransaction.test_out_of_scope_of_gst_set_by_ic`, `TestTransaction.test_out_of_scope_of_gst_exceptions`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="i-txn-044"></a>

### I-TXN-044 · Prepare validation

`defaulting` · trigger `before_validate` · applies to Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice · India-specific · confidence high

First recompute whether the document is out of the scope of GST through `set_out_of_scope_of_gst` ([I-TXN-041](/kb/rules/i-txn-1/#i-txn-041) to [I-TXN-043](/kb/rules/i-txn-1/#i-txn-043)); this happens before the bypass test, so it also runs on bypassed documents. Then return false on bypass. Otherwise derive a missing `place_of_supply`, consider automatic reverse charge and mark `_party_address_not_set` only on a new document lacking its mapped party address. Existing documents never get this marker here. The nine types in [I-TXN-275](/kb/rules/i-txn-3/#i-txn-275) use this hook. A derived place follows [I-TXN-084](/kb/rules/i-txn-1/#i-txn-084) or [I-TXN-085](/kb/rules/i-txn-1/#i-txn-085).

**Conditions**

- Scope classification runs first. Further preparation requires active GST validation.

**Evidence** [transaction.py L1759–1776](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1759-L1776) `before_validate_transaction`; [hooks.py L189–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L189-L192) `<module>`; [hooks.py L220–225](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L220-L225) `<module>`; [hooks.py L239–244](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L239-L244) `<module>`; [hooks.py L250–255](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L250-L255) `<module>`; [hooks.py L266–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L266-L269) `<module>`; [hooks.py L284–287](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L284-L287) `<module>`; [hooks.py L331–348](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L331-L348) `<module>`

**Tests cited** `TestTransaction.test_place_of_supply_is_set`, `TestPlaceOfSupply.test_correct_place_of_supply_on_address_update_by_erpnext`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-045"></a>

### I-TXN-045 · Trigger unregistered supplier reverse charge

`defaulting` · trigger `before_validate` · applies to all transactions · India-specific · confidence high

Invoke reverse charge setup unless a truthy `grand_total` is at or below the threshold. A missing or zero total therefore passes and a negative nonzero amount is compared as signed. Failure leaves existing flags alone. The switch defaults off and the threshold defaults to 5000.

**Conditions**

- Shared validation is active. The transaction is outside sales, has an Unregistered supplier, is in scope and has a place of supply. Automatic reverse charge is enabled.

**Settings**

- GST Settings `enable_rcm_for_unregistered_supplier` enables the test and `rcm_threshold` supplies the cutoff.

**Edge cases**

- The check runs in `before_validate`, so it reads whatever `grand_total` the document already carries, before this save recalculates totals. A new document submitted without totals therefore counts as passing the threshold.
- Sales documents are skipped entirely by this test.

**Evidence** [transaction.py L1629–1649](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1629-L1649) `set_reverse_charge_as_per_gst_settings`; [transaction.py L1759–1768](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1759-L1768) `before_validate_transaction`; [gst_settings.json L384–390](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L384-L390) `<module>`; [gst_settings.json L405–411](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L405-L411) `<module>`; [transaction.py L1630–1631](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1630-L1631) `set_reverse_charge_as_per_gst_settings`

**Tests cited** `TestTransaction.test_transaction_with_rcm_to_unregistered_supplier`, `TestTransaction.test_rcm_transaction_with_returns`

---

<a id="i-txn-046"></a>

### I-TXN-046 · Install reverse charge template

`defaulting` · trigger `before_validate` · applies to all transactions · India-specific · confidence high

Set `is_reverse_charge` even if no default purchase template is found. With a default, restrict existing account heads to recognized purchase and reverse charge accounts. Leave taxes alone if any recognized account is inapplicable or the same template already covers every applicable account. Otherwise replace the entire table with default template taxes or an empty list. Use [I-TXN-089](/kb/rules/i-txn-1/#i-txn-089) for geography, [I-TXN-088](/kb/rules/i-txn-1/#i-txn-088) for default lookup and [I-TXN-047](/kb/rules/i-txn-1/#i-txn-047) for account sets. Compare against the intersection of existing and recognized heads without removing any rows during comparison. Replacement writes the template name and loads rows under [I-TXN-266](/kb/rules/i-txn-3/#i-txn-266).

**Conditions**

- Automatic reverse charge setup was requested.

**Refused when**

- A blank company stops the account lookup and asks for the company to be set.
- Missing GST Settings account rows of the needed type (Input or Purchase Reverse Charge) for the company stop setup, naming the type and company.

**Edge cases**

- When a default template exists but Input or Purchase Reverse Charge accounts are not configured, the whole save is refused from `before_validate`. With no default template the accounts are never read.
- Replacement discards every existing row, including non-GST charges entered by hand.
- Recognized accounts that are inapplicable to this inter-state status (central and state heads for an inter-state supply, integrated for an intra-state one) are what block replacement.

**Evidence** [transaction.py L1652–1687](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1652-L1687) `set_reverse_charge`; [transaction.py L229–264](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L229-L264) `get_applicable_gst_accounts`; [__init__.py L785–815](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L785-L815) `get_gst_accounts_by_type`; [hooks.py L268–268](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L268-L268) `<module>`

**Tests cited** `TestTransaction.test_transaction_with_rcm_to_unregistered_supplier`

---

<a id="i-txn-047"></a>

### I-TXN-047 · Partition applicable accounts

`defaulting` · trigger `called-by:set_reverse_charge` · applies to all transactions · India-specific · confidence high

This helper returns two sets of GST account heads for a company: all configured heads, and the heads applicable to the supply. It reads the Output group for sales or the Input group for purchases, and also the matching reverse charge group when `is_reverse_charge` is passed (off by default). A required group that is not configured stops the lookup, under the rules of [I-TXN-048](/kb/rules/i-txn-1/#i-txn-048). Empty account slots are ignored. For interstate supply the central and state heads are left out of the applicable set, and for local supply the integrated head is left out; both cess heads are in both sets. Its caller is the automatic reverse charge step of [I-TXN-046](/kb/rules/i-txn-1/#i-txn-046), which asks for purchase accounts with reverse charge.

**Conditions**

- The caller supplies direction and interstate status, optionally reverse charge.

**Evidence** [transaction.py L229–264](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L229-L264) `get_applicable_gst_accounts`

**Tests cited** `TestTransaction.test_transaction_with_rcm_to_unregistered_supplier`

---

<a id="i-txn-048"></a>

### I-TXN-048 · Build ordered validation groups

`defaulting` · trigger `called-by:GSTAccounts.setup_defaults, get_valid_gst_accounts, validate_tax_rates` · applies to all transactions · India-specific · confidence high

For sales request Output, Sales Reverse Charge and Output Refund, then for purchases Input and Purchase Reverse Charge. Use the first matching company and type row per group. Append all component values, central then state to the local list and integrated to the interstate list, retaining duplicates and empty slots. Missing groups contribute nothing in tolerant mode. The sales reverse charge switch defaults off.

**Conditions**

- Sales and purchase switches default off and missing configuration errors default on.

**Settings**

- GST Settings `gst_accounts` supplies groups. Missing Sales Reverse Charge is tolerated when `enable_reverse_charge_in_sales` is off.

**Refused when**

- An absent company always requires company selection.
- A required missing group with errors enabled stops lookup naming company and type unless the sales exception applies.

**Evidence** [transaction.py L267–289](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L267-L289) `get_valid_accounts`; [__init__.py L785–815](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L785-L815) `<module>`; [__init__.py L15–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L21) `<module>`; [gst_settings.json L265–271](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L265-L271) `<module>`

**Tests cited** `TestTransaction.test_item_tax_template_for_indian_company`

---

<a id="i-txn-049"></a>

### I-TXN-049 · Enter shared validation

`state` · trigger `validate` · applies to Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Payment Entry · India-specific · confidence high

On bypass still classify tax rows, update item treatments and reset item GST details, then return false. Otherwise refresh late addresses on new documents, recompute scope, classify taxes and treatments, check repeated items and validate an existing supply place or derive a missing one. Item treatment and detail wrappers operate only on sales and purchase quotations, orders, receipts or deliveries, invoices and POS Invoice. The nine types in [I-TXN-275](/kb/rules/i-txn-3/#i-txn-275) enter directly or through their document handlers. Only customer payments with tax rows also enter here, with sales mode assigned later. A freshly derived place skips the supplied-place check in this pass.

**Conditions**

- The document enters `validate_transaction`.

**Edge cases**

- A customer payment with tax rows has `is_export_with_gst` forced to 1 before shared validation starts, because GST rows are presumed to mean export with tax.

**Evidence** [transaction.py L1804–1825](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1804-L1825) `validate_transaction`; [transaction.py L1884–1888](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1884-L1888) `update_item_gst_details`; [transaction.py L1891–1895](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1891-L1895) `update_item_gst_treatment`; [transaction.py L62–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L62-L72) `<module>`; [get_item_details.py L41–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L41-L48) `<module>`; [payment_entry.py L21–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L21-L21) `<module>`; [payment_entry.py L76–86](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L76-L86) `validate`

**Tests cited** `TestTransaction.test_gst_details_reset_when_transaction_becomes_ineligible`, `TestTransaction.test_item_gst_details_for_non_gst_transactions`

---

<a id="i-txn-050"></a>

### I-TXN-050 · Repair late party address changes

`defaulting` · trigger `validate` · applies to all transactions · India-specific · confidence high

Request fresh GST details with supply place replacement. Only when the returned place differs apply all details, recalculate taxes and totals and tell the user why they changed. An identical place suppresses even a template change.

**Conditions**

- A new document marked `_party_address_not_set` now has its mapped party address.

**Evidence** [transaction.py L1779–1801](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1779-L1801) `_update_place_of_supply_and_taxes`

**Tests cited** `TestPlaceOfSupply.test_correct_place_of_supply_on_address_update_by_erpnext`

---

<a id="i-txn-051"></a>

### I-TXN-051 · Map tax accounts to components

`state` · trigger `validate, called-by:validate_transaction, journal entry validate, payment entry validate, Bill of Entry validate, CustomEwaybillController.validate` · applies to all transactions · India-specific · confidence high

When validation is bypassed clear all `gst_tax_type` values. Otherwise map nonempty configured accounts across companies to `cgst`, `sgst`, `igst`, `cess` or `cess_non_advol`, appending the suffix `_rcm` for types ending in Reverse Charge or `_refund` for Refund. Later assignments win and unknown heads get null.

**Conditions**

- Tax rows exist.

**Settings**

- GST Settings `gst_accounts` supplies the global map.

**Edge cases**

- On documents for which GST validation is bypassed every existing `gst_tax_type` is cleared to empty.
- A document without tax rows is left untouched.

**Evidence** [transaction.py L292–300](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L292-L300) `set_gst_tax_type`; [__init__.py L868–894](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L868-L894) `<module>`; [__init__.py L15–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L29) `<module>`; [transaction.py L1804–1818](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1804-L1818) `validate_transaction`; [journal_entry.py L22–28](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/journal_entry.py#L22-L28) `validate`; [payment_entry.py L85–86](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L85-L86) `validate`; [custom_transaction_controller.py L137–137](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/custom_transaction_controller.py#L137-L137) `CustomEwaybillController.validate`; [bill_of_entry.py L74–74](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L74-L74) `BillofEntry.validate`

**Tests cited** `TestTransaction.test_gst_details_set_correctly`, `TestTransaction.test_gst_details_reset_when_transaction_becomes_ineligible`

---

<a id="i-txn-052"></a>

### I-TXN-052 · Keep repeated item templates consistent

`validation` · trigger `validate, before_update_after_submit` · applies to all transactions · India-specific · confidence high

Remember the first template per item code, falling back to item name. Compare every subsequent occurrence including blank templates. With no frozen tax row skip this test.

**Conditions**

- Items exist and at least one tax row sets `dont_recompute_tax`.

**Refused when**

- Any difference blocks saving with the list of inconsistent item keys.

**Edge cases**

- An item key is appended to the refusal list once for every later row that differs, so the same item can be named several times.

**Evidence** [transaction.py L547–576](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L547-L576) `validate_items`; [transaction.py L2116–2117](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2116-L2117) `before_update_after_submit`

**Tests cited** `TestTransaction.test_transaction_for_items_with_duplicate_taxes`, `TestTransaction.test_transaction_for_items_with_different_tax_templates`

---

<a id="i-txn-053"></a>

### I-TXN-053 · Handle missing mandatory values

`validation` · trigger `called-by:validate_transaction, validate_company_address_field, get_ineligibility_reason, CustomEwaybillController.validate_gst_details` · applies to all transactions · India-specific · confidence high

Check truthiness in order. The first missing value returns false when `ignore_mandatory` is active or the caller disabled throwing. All present falls through without an explicit success value.

**Conditions**

- A caller supplies one field or an ordered collection.

**Refused when**

- Otherwise the first absent value raises a mandatory error with its translated label and the caller’s message or a GST requirement.

**Evidence** [transaction.py L205–226](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L205-L226) `validate_mandatory_fields`

**Tests cited** `TestTransaction.test_validate_mandatory_company_address`, `TestTransaction.test_validate_mandatory_gst_category`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-txn-054"></a>

### I-TXN-054 · Gate validation on address and category

`validation` · trigger `validate` · applies to all transactions · India-specific · confidence high

Require `company_address` on detailed sales and `billing_address` on detailed purchases. Then require `company_gstin` and `place_of_supply`, followed by `gst_category` except on a Quotation not addressed to a Customer, where blank becomes Unregistered. Each suppressed mandatory failure returns false immediately.

**Conditions**

- Ordinary validation reached the mandatory checks.

**Refused when**

- A missing required company address requests the link needed to fetch registration.
- Missing registration or supply place identifies the mandatory field.
- Missing required category directs the user to party or address setup.

**Evidence** [transaction.py L1827–1849](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1827-L1849) `validate_transaction`; [transaction.py L1707–1725](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1707-L1725) `validate_company_address_field`; [transaction.py L62–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L62-L72) `<module>`

**Tests cited** `TestTransaction.test_validate_mandatory_company_address`, `TestTransaction.test_validate_mandatory_gst_category`, `TestQuotationTransaction.test_quotation_to_lead`

---

<a id="i-txn-055"></a>

### I-TXN-055 · Order specialized checks

`validation` · trigger `validate` · applies to all transactions · India-specific · confidence high

After the mandatory checks, shared validation runs the remaining checks in a fixed order, and the first refusal stops the rest. Sales documents and Payment Entry use the billing GSTIN (`billing_address_gstin`) and apply the OIDAR buyer check; all other documents use `supplier_gstin`. Payment Entry is treated as a sale but skips the three sales-only checks for distributor status, classification codes and reverse charge buyer. It also falls outside the document types that get refund checks and detailed item processing.

**Conditions**

- The mandatory checks succeeded.

**Steps**

1. Check overseas eligibility with `validate_overseas_gst_category` ([I-TXN-058](/kb/rules/i-txn-1/#i-txn-058)).
2. On sales documents, check the distributor exclusion, classification codes and the reverse charge buyer ([I-TXN-059](/kb/rules/i-txn-1/#i-txn-059) to [I-TXN-062](/kb/rules/i-txn-1/#i-txn-062)).
3. On sales documents and Payment Entry, refuse OIDAR buyers ([I-TXN-063](/kb/rules/i-txn-1/#i-txn-063)).
4. Check the registration status, then the transporter identifier, then the e-commerce operator GSTIN ([I-TXN-064](/kb/rules/i-txn-1/#i-txn-064) to [I-TXN-067](/kb/rules/i-txn-1/#i-txn-067)).
5. Check that the GST category fits the GSTIN ([I-TXN-004](/kb/rules/i-txn-1/#i-txn-004)), then run the GST account checks ([I-TXN-068](/kb/rules/i-txn-1/#i-txn-068) to [I-TXN-078](/kb/rules/i-txn-1/#i-txn-078)).
6. If `is_reverse_charge` is set, check the reverse charge balance ([I-TXN-091](/kb/rules/i-txn-1/#i-txn-091) to [I-TXN-093](/kb/rules/i-txn-1/#i-txn-093)); otherwise check the refund accounts ([I-TXN-094](/kb/rules/i-txn-1/#i-txn-094) and [I-TXN-095](/kb/rules/i-txn-1/#i-txn-095)).
7. Rebuild taxable values, check item-wise tax detail, update item GST components and finally verify item tax templates ([I-TXN-096](/kb/rules/i-txn-1/#i-txn-096) to [I-TXN-110](/kb/rules/i-txn-1/#i-txn-110)).

**Evidence** [transaction.py L1851–1881](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1851-L1881) `validate_transaction`; [transaction.py L1145–1148](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1145-L1148) `validate_gst_refund_accounts`; [transaction.py L62–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L62-L72) `<module>`; [transaction.py L1884–1888](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1884-L1888) `update_item_gst_details`

---

<a id="i-txn-057"></a>

### I-TXN-057 · Constrain overseas sales destinations

`validation` · trigger `validate, before_update_after_submit (address or place change)` · applies to all transactions · India-specific · confidence high

On sales documents the place of supply 96-Other Countries is reserved for the GST category Overseas. An Overseas document with any other place of supply is accepted only when it has a shipping address (`shipping_address_name`) whose country is India, which treats it as a domestic consumer supply. Both checks run only for the sales document types; purchases, Payment Entry, stock movements and subcontracting documents skip them. The same two checks repeat on a submitted sales document when its party address or `place_of_supply` changes, under [I-TXN-122](/kb/rules/i-txn-2/#i-txn-122).

**Conditions**

- The document belongs to sales.

**Refused when**

- A sales document with place of supply 96-Other Countries and another GST category is refused; the user is told to select a party address outside India (the field label of the party address) or a place of supply within India.
- An Overseas sales document with a domestic place of supply and no Indian shipping address is refused, asking for a shipping address in India.

**Evidence** [transaction.py L592–625](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L592-L625) `validate_place_of_supply`; [__init__.py L1489–1489](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1489-L1489) `<module>`; [transaction.py L2195–2199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2195-L2199) `sync_address_dependent_fields_after_submit`

**Tests cited** `TestTransaction.test_place_of_supply_for_exports`, `TestTransaction.test_other_countries_place_of_supply_requires_overseas`

---

<a id="i-txn-058"></a>

### I-TXN-058 · Define overseas and unpaid export scope

`validation` · trigger `validate, before_update_after_submit (address or place change), Address validate` · applies to all transactions · India-specific · confidence high

A document counts as overseas when its GST category is SEZ, or, on sales documents and Payment Entry, when the category is Overseas and the place of supply is 96-Other Countries, or, on other document types, when the category is Overseas. Saving such a document is refused unless GST Settings `enable_overseas_transactions` is on (off by default). Even when the setting is on, a POS Invoice cannot be overseas. Elsewhere, an overseas document without `is_export_with_gst` is treated as an export without payment of GST.

**Conditions**

- The document has a GST category that makes it overseas under this definition.

**Settings**

- GST Settings `enable_overseas_transactions` permits overseas processing.

**Refused when**

- Disabled overseas processing blocks the qualifying category.
- A qualifying POS Invoice is refused for the overseas or SEZ selection.

**Edge cases**

- The same function is applied when an Address is saved; an Address has no place of supply and is not a sales type, so both SEZ and Overseas addresses need the setting.

**Evidence** [transaction.py L755–769](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L755-L769) `validate_overseas_gst_category`; [transaction.py L1183–1184](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1183-L1184) `is_export_without_payment_of_gst`; [__init__.py L580–591](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L580-L591) `<module>`; [__init__.py L608–609](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L608-L609) `<module>`; [gst_settings.json L279–284](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L279-L284) `<module>`; [transaction.py L1851–1851](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1851-L1851) `validate_transaction`; [transaction.py L2198–2199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2198-L2199) `sync_address_dependent_fields_after_submit`; [address.py L52–56](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/address.py#L52-L56) `validate`

**Tests cited** `TestTransaction.test_validate_overseas_gst_category`, `TestTransaction.test_export_without_payment_of_gst`

---

<a id="i-txn-059"></a>

### I-TXN-059 · Exclude distributor outward supply

`validation` · trigger `validate` · applies to all transactions · India-specific · confidence high

Read the linked address category from cache. Only Input Service Distributor triggers this restriction and an absent link bypasses this specific test.

**Conditions**

- The sales document has `company_address`.

**Refused when**

- A distributor address blocks outward supply with a link to the address.

**Evidence** [transaction.py L1728–1742](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1728-L1742) `validate_isd_not_supplier`; [__init__.py L93–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L93-L93) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-txn-060"></a>

### I-TXN-060 · Clean and enforce submitted classifications

`validation` · trigger `validate, before_update_after_submit` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice · India-specific · confidence high

Remove every ordinary space from each item code, converting an absent code to empty text. Collect missing rows separately from lengths outside four, six or eight filtered by the integer minimum. On submission append missing indices after invalid ones and enforce even if the caller requested warnings. The check defaults on with a minimum of six. A missing or nonnumeric minimum converts to zero. No digit-content test runs here. This settings gate applies on active sales validation and sales quotation or order child updates. Electronic requests instead follow [I-TXN-245](/kb/rules/i-txn-3/#i-txn-245).

**Conditions**

- HSN validation is enabled. The combined refusal applies at docstatus one.

**Settings**

- GST Settings `validate_hsn_code` enables this and `min_hsn_digits` sets the lower bound.

**Refused when**

- Any submitted defect blocks submission with the optional message prefix, valid lengths and row indices.

**Evidence** [transaction.py L689–695](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L689-L695) `validate_hsn_codes`; [transaction.py L703–731](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L703-L731) `_validate_hsn_codes`; [__init__.py L632–643](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L632-L643) `<module>`; [__init__.py L1529–1529](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1529-L1529) `<module>`; [gst_settings.json L130–145](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L130-L145) `<module>`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `<module>`; [transaction.py L1853–1857](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1853-L1857) `validate_transaction`; [transaction.py L2116–2121](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2116-L2121) `before_update_after_submit`; [__init__.py L1489–1489](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1489-L1489) `<module>`

**Tests cited** `TestTransaction.test_missing_hsn_code`, `TestTransaction.test_invalid_hsn_digits`, `TestTransaction.test_invalid_hsn_digits_with_8_digit_setting`

---

<a id="i-txn-061"></a>

### I-TXN-061 · Separate draft classification warnings

`validation` · trigger `validate` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice · India-specific · confidence high

Show missing rows first and invalid lengths second, each with the optional message prefix. By default both are notices. A caller enabling throw turns each reached notice into an exception. Use the normalization and length selection of [I-TXN-060](/kb/rules/i-txn-1/#i-txn-060).

**Conditions**

- Checking is enabled and status differs from submitted.

**Refused when**

- In strict mode missing classifications require entry for the listed rows.
- In strict mode invalid lengths require an allowed length for the listed rows.

**Edge cases**

- When the caller asks for an exception and both kinds of defect exist, the missing-code message stops the operation first and the length message is never reached.
- Each classification code is rewritten on the item row with ordinary spaces removed, and a missing code is stored as empty text, even when only warnings are shown.

**Evidence** [transaction.py L734–752](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L734-L752) `_validate_hsn_codes`; [transaction.py L689–695](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L689-L695) `validate_hsn_codes`; [transaction.py L703–714](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L703-L714) `_validate_hsn_codes`; [transaction.py L1853–1855](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1853-L1855) `validate_transaction`

**Tests cited** `TestTransaction.test_missing_hsn_code`, `TestTransaction.test_invalid_hsn_digits`

---

<a id="i-txn-062"></a>

### I-TXN-062 · Require registered reverse charge buyers

`validation` · trigger `validate` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice · India-specific · confidence high

On a sales document marked as reverse charge (`is_reverse_charge`), the customer's billing GSTIN (`billing_address_gstin`) must be present, otherwise saving is refused. A sale without reverse charge skips the requirement. The check is made during validation of sales document types only, not on Payment Entry.

**Conditions**

- A sale selects `is_reverse_charge`.

**Refused when**

- An absent customer number blocks reverse charge as unavailable for this buyer.

**Evidence** [transaction.py L698–700](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L698-L700) `validate_sales_reverse_charge`; [transaction.py L1853–1860](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1853-L1860) `validate_transaction`

**Tests cited** `TestTransaction.test_reverse_charge_for_sales_transaction`

---

<a id="i-txn-063"></a>

### I-TXN-063 · Exclude online service provider buyers

`validation` · trigger `validate, before_update_after_submit` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Payment Entry · India-specific · confidence high

Reject an OIDAR number beginning with two nines followed by two digits, three uppercase letters, five digits, OS and one uppercase alphanumeric character. Missing or nonmatching numbers pass this test. Apply this to active sales and customer payments with tax rows after the mandatory checks. Repeat on submitted sales under [I-TXN-122](/kb/rules/i-txn-2/#i-txn-122). Identify both document type and registration on failure.

**Conditions**

- Active sales validation or customer Payment Entry validation with taxes reaches the billing check, or a submitted sale passes [I-TXN-121](/kb/rules/i-txn-1/#i-txn-121) with changed party address or supply place. The refusal requires a populated matching billing registration.

**Refused when**

- A match blocks the document and identifies the disallowed customer GSTIN.

**Evidence** [transaction.py L772–782](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L772-L782) `validate_sales_to_oidar`; [__init__.py L1457–1457](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1457-L1457) `<module>`; [transaction.py L1851–1865](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1851-L1865) `validate_transaction`; [transaction.py L2160–2171](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2160-L2171) `sync_address_dependent_fields_after_submit`; [transaction.py L2180–2183](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2180-L2183) `sync_address_dependent_fields_after_submit`; [transaction.py L2192–2202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2192-L2202) `sync_address_dependent_fields_after_submit`; [payment_entry.py L21–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L21-L21) `<module>`; [payment_entry.py L76–86](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L76-L86) `validate`; [__init__.py L457–458](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L457-L458) `<module>`; [get_item_details.py L41–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L41-L48) `<module>`

**Tests cited** `TestTransaction.test_sales_to_oidar_is_blocked`, `TestTransaction.test_sales_to_oidar_is_blocked_after_submit`, `TestAdvancePaymentEntry.test_advance_from_oidar_party_with_gst_is_blocked`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="i-txn-064"></a>

### I-TXN-064 · Refresh party GSTIN status

`automation` · trigger `validate, before_update_after_submit (address or place change)` · applies to all transactions · India-specific · confidence high

Prefer `transaction_date` over `posting_date`. With a date and production API refresh a missing record, a status outside Active and Cancelled or an age in days at least the interval. The caller leaves the refresh helper’s document status at zero. Queue refresh after commit on the short queue with the document, validation callback and job identifier based on GSTIN, date and hour. Otherwise validate stored data synchronously. Validation defaults on and the refresh interval defaults to 30 days. API access requires `enable_api` and either `api_secret` or the site secret `ic_api_secret`. API and sandbox switches default off. The check also runs on a submitted document whose party address or place of supply changed, for a populated party `gstin`, under [I-TXN-122](/kb/rules/i-txn-2/#i-txn-122).

**Conditions**

- GST Settings validation is enabled and the party has a GSTIN.

**Settings**

- GST Settings `validate_gstin_status` gates checking. Refresh requires API access outside `sandbox_mode` and uses `gstin_status_refresh_interval`.

**Porting notes**

- Queued validation cannot prevent the originating commit.

**Evidence** [transaction.py L1690–1695](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1690-L1695) `validate_gstin_status`; [gstin.py L120–153](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L120-L153) `<module>`; [gstin.py L226–245](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L226-L245) `<module>`; [gst_settings.json L201–207](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L201-L207) `<module>`; [gst_settings.json L322–328](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L322-L328) `<module>`; [gst_settings.json L376–383](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L376-L383) `<module>`; [gst_settings.json L419–425](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L419-L425) `<module>`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `<module>`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `<module>`; [transaction.py L2192–2205](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2192-L2205) `sync_address_dependent_fields_after_submit`

**Tests cited** `TestSpecificTransactions.test_saved_gstin_status_is_validated`

---

<a id="i-txn-065"></a>

### I-TXN-065 · Check registration dates

`validation` · trigger `validate, before_update_after_submit, called-by:create_or_update_gstin_status` · applies to all transactions · India-specific · confidence high

Skip absent records or dates. Require a registration date no later than the transaction. Accept Active. Accept Cancelled only for a date strictly before cancellation. Synchronous violations throw, while the callback’s default mode logs them. For Cancelled with no cancellation date the day difference treats the missing date as today. Read the current record by GSTIN for synchronous validation. The queued callback uses the newly saved record.

**Conditions**

- [I-TXN-064](/kb/rules/i-txn-1/#i-txn-064) selects a stored status or the worker supplies the refreshed record under [I-TXN-267](/kb/rules/i-txn-3/#i-txn-267). Checks require both the record and transaction date.

**Refused when**

- Missing registration date requires verification of the number.
- An earlier transaction requires a date on or after registration.
- A cancelled number on or after cancellation requires an earlier document date.
- Other statuses are refused with the recorded status.

**Evidence** [transaction.py L1690–1695](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1690-L1695) `validate_gstin_status`; [gstin.py L130–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L130-L139) `<module>`; [gstin.py L184–223](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L184-L223) `<module>`; [data.py L119–127](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L127) `<module>`; [data.py L340–347](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L340-L347) `<module>`; [gstin.py L97–114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L97-L114) `<module>`; [gstin.py L141–153](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.py#L141-L153) `<module>`

**Tests cited** `TestSpecificTransactions.test_saved_gstin_status_is_validated`

---

<a id="i-txn-066"></a>

### I-TXN-066 · Normalize transaction transporter ID

`validation` · trigger `validate, before_update_after_submit (transporter change)` · applies to all transactions · India-specific · confidence high

Trim and uppercase the supplied transporter identifier and store it back. The transporter switch skips checksum validation. An empty value is ignored. The same normalization and length check run again on a submitted document without an `ewaybill` when a transporter field changes, under [I-TXN-119](/kb/rules/i-txn-1/#i-txn-119).

**Conditions**

- The document supplies `gst_transporter_id`.

**Refused when**

- Length other than 15 stops validation with the required length.

**Evidence** [transaction.py L1698–1704](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1698-L1704) `validate_gst_transporter_id`; [__init__.py L393–407](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L393-L407) `<module>`; [transaction.py L2135–2157](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2135-L2157) `validate_transporter_fields_after_submit`

---

<a id="i-txn-067"></a>

### I-TXN-067 · Validate marketplace registration

`validation` · trigger `validate` · applies to all transactions · India-specific · confidence high

Normalize and checksum the marketplace GSTIN as in [I-TXN-001](/kb/rules/i-txn-1/#i-txn-001) and additionally require the TCS pattern described in [I-TXN-004](/kb/rules/i-txn-1/#i-txn-004). Store the validated value and leave blank input alone.

**Conditions**

- The document supplies `ecommerce_gstin`.

**Refused when**

- An operator number outside the collector pattern blocks saving with a format error.

**Evidence** [transaction.py L1898–1902](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1898-L1902) `validate_ecommerce_gstin`; [__init__.py L408–414](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L408-L414) `<module>`; [__init__.py L1461–1464](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1461-L1464) `<module>`

**Tests cited** `TestTransaction.test_ecommerce_gstin`

---

<a id="i-txn-068"></a>

### I-TXN-068 · Choose account validation rows

`validation` · trigger `called-by:validate_transaction, before_update_after_submit, sync_address_dependent_fields_after_submit` · applies to all transactions · India-specific · confidence high

Skip all account tests if no such rows exist. Otherwise use the caller’s sales flag, default false, to load directional account lists tolerantly. Record used heads and the first index among recognized types.

**Conditions**

- The caller selects sales or purchase validation and at least one typed tax row has a nonzero amount.

**Steps**

1. Check direction, identical registrations, scope, reverse charge and direction-specific restrictions.
2. Then check geography, charge basis and missing item template accounts.

**Evidence** [transaction.py L314–333](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L314-L333) `GSTAccounts.validate`; [transaction.py L335–348](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L335-L348) `GSTAccounts.setup_defaults`; [transaction.py L350–353](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L350-L353) `GSTAccounts.has_gst_tax_rows`; [transaction.py L540–541](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L540-L541) `GSTAccounts._get_matched_idx`; [transaction.py L304–305](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L304-L305) `GSTAccounts.__init__`

**Tests cited** `TestTransaction.test_invalid_gst_account_type`

---

<a id="i-txn-069"></a>

### I-TXN-069 · Check account direction

`validation` · trigger `called-by:GSTAccounts.validate` · applies to all transactions · India-specific · confidence high

Each account head must belong to the directional list. The shared refusal mechanism uses the invalid account heading unless the check supplies another title.

**Conditions**

- A nonzero typed tax row is being checked.
- Account checking has passed the row selection in [I-TXN-068](/kb/rules/i-txn-1/#i-txn-068).

**Refused when**

- An unlisted head stops validation with its row and account.

**Evidence** [transaction.py L355–368](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L355-L368) `GSTAccounts.validate_invalid_account_for_transaction`; [transaction.py L543–544](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L543-L544) `GSTAccounts._throw`

**Tests cited** `TestTransaction.test_invalid_gst_account_type`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-070"></a>

### I-TXN-070 · Block self taxation

`validation` · trigger `called-by:GSTAccounts.validate` · applies to all transactions · India-specific · confidence high

Compare `billing_address_gstin` for sales or `supplier_gstin` otherwise with `company_gstin`. Missing or unequal numbers pass this test.

**Conditions**

- Nonzero GST rows exist and the party GSTIN is populated.
- Account checking has passed the row selection in [I-TXN-068](/kb/rules/i-txn-1/#i-txn-068).

**Refused when**

- Equal registrations prohibit GST and identify the first GST row.

**Evidence** [transaction.py L370–380](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L370-L380) `GSTAccounts.validate_for_same_party_gstin`

**Tests cited** `TestTransaction.test_validate_same_company_and_party_gstin`

---

<a id="i-txn-071"></a>

### I-TXN-071 · Exclude taxed out-of-scope rows

`validation` · trigger `called-by:GSTAccounts.validate` · applies to all transactions · India-specific · confidence high

Allow the rows through this test only when `is_out_of_scope_of_gst` is false. The check reads the document’s current exclusion reason.

**Conditions**

- Nonzero GST rows exist.
- Account checking has passed the row selection in [I-TXN-068](/kb/rules/i-txn-1/#i-txn-068).

**Refused when**

- An excluded transaction with GST is refused with the first row and reason.

**Evidence** [transaction.py L382–390](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L382-L390) `GSTAccounts.validate_for_out_of_scope`

**Tests cited** `TestTransaction.test_out_of_scope_of_gst`

---

<a id="i-txn-072"></a>

### I-TXN-072 · Restrict reverse charge heads

`validation` · trigger `called-by:GSTAccounts.validate` · applies to all transactions · India-specific · confidence high

Search in row order for a reverse charge component. Payment Entry and reverse charge documents bypass the search. The refusal tests the truthiness of the first matching index, so a missing or zero index suppresses it.

**Conditions**

- Nonzero GST rows exist outside Payment Entry without `is_reverse_charge`.
- Account checking has passed the row selection in [I-TXN-068](/kb/rules/i-txn-1/#i-txn-068).

**Refused when**

- A match blocks saving with the first reverse charge row that requires the flag.

**Evidence** [transaction.py L392–405](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L392-L405) `GSTAccounts.validate_reverse_charge_accounts`; [__init__.py L23–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L23-L29) `<module>`; [transaction.py L540–541](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L540-L541) `GSTAccounts._get_matched_idx`

**Tests cited** `TestTransaction.test_purchase_with_reverse_charge_account`

---

<a id="i-txn-073"></a>

### I-TXN-073 · Keep unpaid exports untaxed

`validation` · trigger `called-by:GSTAccounts.validate` · applies to all transactions · India-specific · confidence high

A qualifying overseas document without `is_export_with_gst` cannot carry these charges. Other sales and purchases pass this test. Use the SEZ and Overseas predicate in [I-TXN-058](/kb/rules/i-txn-1/#i-txn-058).

**Conditions**

- Nonzero GST rows exist in sales mode.
- Account checking has passed the row selection in [I-TXN-068](/kb/rules/i-txn-1/#i-txn-068).

**Refused when**

- An unpaid export with GST is refused at the first GST row.

**Evidence** [transaction.py L407–416](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L407-L416) `GSTAccounts.validate_sales_transaction`; [transaction.py L1183–1184](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1183-L1184) `is_export_without_payment_of_gst`

**Tests cited** `TestTransaction.test_export_without_payment_of_gst`

---

<a id="i-txn-074"></a>

### I-TXN-074 · Limit supplier input claims

`validation` · trigger `called-by:GSTAccounts.validate` · applies to all transactions · India-specific · confidence high

Composition suppliers preclude input GST even under reverse charge. Other suppliers need a GSTIN unless reverse charge is selected. Sales skip these checks.

**Conditions**

- Nonzero GST rows exist in purchase mode.
- Account checking has passed the row selection in [I-TXN-068](/kb/rules/i-txn-1/#i-txn-068).

**Refused when**

- A composition purchase is refused with the first disallowed input row.
- A missing supplier GSTIN without reverse charge blocks GST and identifies the first row.

**Evidence** [transaction.py L418–435](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L418-L435) `GSTAccounts.validate_purchase_transaction`

**Tests cited** `TestTransaction.test_purchase_from_composition_dealer`, `TestTransaction.test_purchase_from_unregistered_supplier`

---

<a id="i-txn-075"></a>

### I-TXN-075 · Match accounts to supply geography

`validation` · trigger `called-by:GSTAccounts.validate, CustomGSTAccounts.validate` · applies to all transactions · India-specific · confidence high

Use `company_address` on sales and `billing_address` on purchases. For Stock Entry returns or Asset Movement Receipt use `bill_to_address`, otherwise use `bill_from_address` on those types. Skip all geography checks for an SEZ company address. Check each head and then require the first two local account entries as a subset of used accounts for local supply.

**Conditions**

- Typed nonzero taxes exist and the selected company address is outside SEZ.
- Account checking has passed the row selection in [I-TXN-068](/kb/rules/i-txn-1/#i-txn-068).

**Refused when**

- Interstate use of a central or state head is refused by row.
- Local use of an integrated head is refused by row.
- A nonempty local selection lacking either required head is refused for incomplete pairing.

**Edge cases**

- The pairing requirement looks only at the first two entries of the local account list, which are the central and state heads of the first account group that exists (Output on sales, Input on purchases). A local document whose GST rows use only other groups' heads, for example only reverse charge heads or only cess, is refused as lacking one of the pair.
- An empty central or state slot in that first group can never appear among the used heads, so every local document with GST rows is then refused.

**Evidence** [transaction.py L308–312](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L308-L312) `GSTAccounts._company_address_field`; [transaction.py L437–466](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L437-L466) `GSTAccounts.validate_for_invalid_account_type`; [__init__.py L1546–1555](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1546-L1555) `<module>`; [__init__.py L1496–1496](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1496-L1496) `<module>`; [transaction.py L272–289](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L272-L289) `get_valid_accounts`; [transaction.py L347–348](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L347-L348) `GSTAccounts.setup_defaults`

**Tests cited** `TestTransaction.test_invalid_gst_account_outstate`, `TestTransaction.test_invalid_gst_account_instate`, `TestTransaction.test_invalid_intra_state_supply`

---

<a id="i-txn-076"></a>

### I-TXN-076 · Limit prior-row tax bases

`validation` · trigger `called-by:GSTAccounts.validate` · applies to all transactions · India-specific · confidence high

Disallow On Previous Row Amount. For On Previous Row Total collect numeric `row_id` values and allow at most one distinct reference across all rows. Also check each row’s quantity basis before the final reference count. Normalize references under [I-TXN-289](/kb/rules/i-txn-3/#i-txn-289), including missing or invalid references as zero.

**Conditions**

- Nonzero typed GST rows exist.
- Account checking has passed the row selection in [I-TXN-068](/kb/rules/i-txn-1/#i-txn-068).

**Refused when**

- The amount basis is refused with the offending index.
- Multiple prior totals are refused with a request for a single common row.

**Evidence** [transaction.py L468–493](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L468-L493) `GSTAccounts.validate_for_charge_type`; [data.py L1148–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1148-L1163) `<module>`

**Tests cited** `TestTransaction.test_invalid_charge_type_in_taxes`, `TestTransaction.test_invalid_row_id_for_taxes`

---

<a id="i-txn-077"></a>

### I-TXN-077 · Restrict quantity-based cess

`validation` · trigger `called-by:GSTAccounts.validate, CustomGSTAccounts.validate, BillofEntry validation of tax rows` · applies to all transactions · India-specific · confidence high

Only types containing `cess_non_advol` permit On Item Quantity. Those types permit only that basis or Actual. Untyped rows skip the check.

**Conditions**

- The row has a GST type.
- Account checking has passed the row selection in [I-TXN-068](/kb/rules/i-txn-1/#i-txn-068).

**Refused when**

- Quantity basis on another type is refused by row.
- Other bases on non-ad-valorem cess are refused with the two accepted choices.

**Evidence** [transaction.py L496–519](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L496-L519) `GSTAccounts.validate_charge_type_for_cess_non_advol_accounts`; [bill_of_entry.py L233–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L233-L233) `BillofEntry.validate_taxes`

**Tests cited** `TestTransaction.test_invalid_charge_type_for_cess_non_advol`

---

<a id="i-txn-078"></a>

### I-TXN-078 · Warn about absent template accounts

`validation` · trigger `called-by:GSTAccounts.validate` · applies to all transactions · India-specific · confidence high

For every item row that has an item tax template, the system reads all account heads (`tax_type`) listed in that template and shows an orange warning, naming the item row, account and template, for each GST head used on the document that the template does not list. Rows without a template are skipped and the warning does not block saving. The template query is cached for the request and filters only by the template name. The order in which missing accounts are reported is not defined, because the used heads form a set.

**Conditions**

- A checked item has an item tax template.
- Account checking has passed the row selection in [I-TXN-068](/kb/rules/i-txn-1/#i-txn-068).

**Evidence** [transaction.py L521–538](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L521-L538) `GSTAccounts.validate_missing_accounts_in_item_tax_template`; [__init__.py L860–865](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L860-L865) `<module>`; [__init__.py L859–865](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L859-L865) `<module>`; [__init__.py L1528–1534](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1528-L1534) `<module>`; [transaction.py L348–348](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L348-L348) `GSTAccounts.setup_defaults`

**Tests cited** `TestTransaction.test_invalid_item_tax_template`, `TestTransaction.test_valid_item_tax_template`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-079"></a>

### I-TXN-079 · Map registration and address roles

`defaulting` · trigger `called-by:get_gst_details, validate_place_of_supply, before_validate_transaction, _update_place_of_supply_and_taxes, reset_gst_details_on_cross_mapping, get_out_of_scope` · applies to all transactions · India-specific · confidence high

The system picks which fields hold the company GSTIN, party GSTIN, party address and party GST category. Sales documents and Payment Entry use `company_gstin`, `billing_address_gstin`, `customer_address` and `gst_category`. Purchases, Subcontracting Order and Subcontracting Receipt use `company_gstin`, `supplier_gstin`, `supplier_address` and `gst_category`. For an inward Stock Entry (a return) or Asset Movement (purpose Receipt) the company side is `bill_to_gstin` and the party side is `bill_from_gstin`, `bill_from_address` and `bill_from_gst_category`. All other Stock Entry and Asset Movement cases, including when no party details are passed, use `bill_from_gstin` for the company and `bill_to_gstin`, `bill_to_address` and `bill_to_gst_category` for the party.

**Conditions**

- Direction and document type select the field names.

**Evidence** [transaction.py L975–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L975-L1017) `_get_address_fields`; [__init__.py L1546–1555](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1546-L1555) `<module>`; [__init__.py L1496–1496](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1496-L1496) `<module>`; [get_item_details.py L41–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L41-L48) `<module>`; [transaction.py L604–604](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L604-L604) `validate_place_of_supply`; [transaction.py L1772–1772](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1772-L1772) `before_validate_transaction`

**Tests cited** `TestAssetMovementGST.test_inward_movement_bills_the_company`, `TestAssetMovementGST.test_gst_details_for_asset_movement`

---

<a id="i-txn-080"></a>

### I-TXN-080 · Refresh regional party data

`integration` · trigger `called-by:get_regional_address_details (ERPNext party detail lookup), api:erpnext.accounts.party.get_party_details` · applies to all transactions · India-specific · confidence high

When ERPNext loads party details for Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice, Supplier Quotation, Purchase Order, Purchase Receipt or Purchase Invoice, it first sets the tax category and then calls this India override. The override runs the GST lookup of [I-TXN-082](/kb/rules/i-txn-1/#i-txn-082) with `update_place_of_supply` enabled, so the place of supply is always recalculated, and merges the result into the party details. An empty result adds nothing.

**Conditions**

- The document type is one of the listed transaction types.

**Evidence** [transaction.py L812–813](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L812-L813) `update_party_details`; [hooks.py L404–406](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L404-L406) `<module>`; [party.py L341–347](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L341-L347) `<module>`; [party.py L38–51](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/party.py#L38-L51) `<module>`

**Tests cited** `TestRegionalOverrides.test_get_regional_address_details`

---

<a id="i-txn-081"></a>

### I-TXN-081 · Load subcontract supplier details

`permission` · trigger `api:india_compliance.gst_india.overrides.transaction.get_party_details_for_subcontracting, client: supplier change on subcontracting documents and Stock Entry` · applies to Stock Entry, Subcontracting Order, Subcontracting Receipt · India-specific · confidence high

This method fills supplier address and GST details when the supplier changes on a subcontracting document or stock entry. It parses the party details and requires read permission on the `Supplier` document type. The address field is `supplier_address`, except on a `Stock Entry`, where an inward movement uses `bill_from_address` and an outward one `bill_to_address`. The default address of the supplier is the first enabled address linked to it, primary ones first, or empty; fields that fetch from that link are set from the address, or to empty when there is no address or record. The GST lookup of [I-TXN-082](/kb/rules/i-txn-1/#i-txn-082) is then run with the place of supply recalculated, and the method returns the whole input updated with these results.

**Conditions**

- The caller provides JSON or structured party details, document type and company.
- A movement is inward when it is a return, or for `Asset Movement` when the purpose is Receipt.

**Refused when**

- Lack of Supplier read access stops the lookup with a permission error.

**Edge cases**

- If the GST lookup does not apply it adds nothing, and the address fields are still returned.
- When the Stock Entry is a material transfer return, the browser sends the company GSTIN in `bill_to_gstin`.

**Porting notes**

- The return relies on framework dictionary update returning the updated mapping.

**Evidence** [transaction.py L816–839](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L816-L839) `get_party_details_for_subcontracting`; [address.py L143–160](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.py#L143-L160) `<module>`; [__init__.py L95–137](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/__init__.py#L95-L137) `<module>`; [frappedict.py L40–49](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/types/frappedict.py#L40-L49) `<module>`; [__init__.py L1552–1555](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1552-L1555) `is_inward_transaction`; [transaction.py L860–863](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L860-L863) `get_gst_details`; [transaction.js L417–446](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/transaction.js#L417-L446) `<module>`

**Tests cited** `TestAddressMappingAfterMapping.test_sco_to_se_place_of_supply_follows_bill_to`

---

<a id="i-txn-082"></a>

### I-TXN-082 · Initialize GST lookup

`defaulting` · trigger `api:india_compliance.gst_india.overrides.transaction.get_gst_details, client, called-by:update_party_details, get_party_details_for_subcontracting, _update_place_of_supply_and_taxes, reset_gst_details_on_cross_mapping, payment entry update_party_details` · applies to all transactions · India-specific · confidence high

The GST lookup first parses the given party details. It returns an empty result unless the details carry `company_gstin` or the company passes the Indian registration check. Payment Entry is treated as a sales type, together with Quotation, Sales Order, Delivery Note, Sales Invoice and POS Invoice. When the mapped party address field is empty and the customer (sales) or supplier (other types) is a non-empty text name, the party's `gst_category` and GSTIN are read from the Customer or Supplier record, the GSTIN under the mapped party registration field, and merged into both the working data and the output. No permission check is made.

**Conditions**

- The caller passes party details, document type and company.

**Edge cases**

- The party record fallback always writes the generic `gst_category`, even where the document type reads `bill_from_gst_category` or `bill_to_gst_category`.
- A quotation that carries no `customer` value gets no party fallback.

**Evidence** [transaction.py L843–882](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L843-L882) `get_gst_details`; [transaction.py L1020–1033](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1020-L1033) `get_party_gst_details`; [get_item_details.py L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L41-L41) `<module>`; [__init__.py L1489–1489](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1489-L1489) `<module>`; [transaction.py L812–813](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L812-L813) `update_party_details`; [transaction.py L1792–1792](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1792-L1792) `_update_place_of_supply_and_taxes`; [transaction.py L2020–2025](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2020-L2025) `reset_gst_details_on_cross_mapping`; [payment_entry.py L137–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L137-L140) `update_party_details`; [transaction.py L994–1007](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L994-L1007) `_get_address_fields`

**Tests cited** `TestTaxCategoryAutoSelection.test_no_template_when_company_not_registered`

---

<a id="i-txn-083"></a>

### I-TXN-083 · Preserve supplied place and reverse charge choices

`defaulting` · trigger `called-by:get_gst_details` · applies to all transactions · India-specific · confidence high

Reuse a truthy `place_of_supply` unless `update_place_of_supply` is requested, default false. Otherwise derive it into both working and returned data. Outside sales mode fetch Supplier `is_reverse_charge_applicable` into both as `is_reverse_charge` only if that key was absent, preserving explicit false. Payment Entry returns here without templates.

**Conditions**

- The GST lookup passed the company gate.
- The lookup passed [I-TXN-082](/kb/rules/i-txn-1/#i-txn-082).

**Evidence** [transaction.py L884–906](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L884-L906) `get_gst_details`

**Tests cited** `TestPlaceOfSupply.test_pos_payment_entry_for_overseas_customer`

---

<a id="i-txn-084"></a>

### I-TXN-084 · Find sales destination

`defaulting` · trigger `called-by:get_place_of_supply` · applies to all transactions · India-specific · confidence high

For Overseas use 96-Other Countries unless the shipping address is Indian with a GST state number, then use its number and state. Otherwise start with `customer_address`. On nonpayments configured for shipping with a shipping link use that address and prefer its GSTIN over billing GSTIN. With neither number use the chosen address’s populated GST state number and name. Otherwise use the customer number or fallback company number, mapping its first two characters to a state. Return number and name separated by a hyphen or no value if unresolved. For prefix resolution, left-pad the lookup key with zeros to two characters and use the first match from [I-TXN-290](/kb/rules/i-txn-3/#i-txn-290). Keep the original prefix for output. The address basis defaults to Billing Address.

**Conditions**

- The lookup needs a fresh sales or Payment Entry place.

**Settings**

- Accounts Settings `determine_address_tax_category_from` selects Shipping Address.

**Evidence** [transaction.py L888–890](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L888-L890) `get_gst_details`; [__init__.py L675–709](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L675-L709) `<module>`; [__init__.py L729–760](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L729-L760) `<module>`; [__init__.py L69–75](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L69-L75) `<module>`; [accounts_settings.json L124–130](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/accounts_settings/accounts_settings.json#L124-L130) `<module>`

**Tests cited** `TestPlaceOfSupply.test_pos_sales_invoice`, `TestPlaceOfSupply.test_pos_payment_entry_for_overseas_customer`

---

<a id="i-txn-085"></a>

### I-TXN-085 · Find purchase and movement destination

`defaulting` · trigger `called-by:get_place_of_supply` · applies to all transactions · India-specific · confidence high

For Stock Entry and Asset Movement lacking `bill_to_gstin` prefer the bill-to address’s populated state number and name. Otherwise use `bill_to_gstin` then `bill_from_gstin`. Purchases and subcontracting orders or receipts prefer `company_gstin` then `supplier_gstin`. Resolve the first two characters and join number to state with a hyphen, returning nothing for a missing or unknown code. For prefix resolution, left-pad the lookup key with zeros to two characters and use the first match from [I-TXN-290](/kb/rules/i-txn-3/#i-txn-290). Keep the original prefix for output.

**Conditions**

- The lookup needs a fresh place outside sales and payments.

**Evidence** [transaction.py L888–890](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L888-L890) `get_gst_details`; [__init__.py L711–735](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L711-L735) `<module>`; [__init__.py L1490–1496](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1490-L1496) `<module>`; [__init__.py L69–75](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L69-L75) `<module>`

**Tests cited** `TestAssetMovementGST.test_place_of_supply_falls_back_to_unregistered_bill_to_address`, `TestAddressMappingAfterMapping.test_sco_to_se_place_of_supply_follows_bill_to`, `TestPlaceOfSupply.test_place_of_supply_when_purchase_order_created_from_sales_order`

---

<a id="i-txn-086"></a>

### I-TXN-086 · Explicitly remove inapplicable taxes

`defaulting` · trigger `called-by:get_gst_details` · applies to all transactions · India-specific · confidence high

After Payment Entry returns, a set exclusion flag with any reason except Opening Entry and Same GSTIN clears each supported reverse charge and export payment flag in the result. Return an empty template name and empty taxes for that exclusion, equal nonempty mapped registrations unless permitted, or sales without export tax payment where the category is SEZ anywhere or Overseas at 96-Other Countries. For every non-sales type, including movements and subcontracting even if they use sales templates, also clear for Registered Composition regardless of reverse charge. An absent mapped party registration also clears taxes on these types unless reverse charge is selected. Equal registrations are permitted on Asset Movement and nonreturn Material Transfer or Material Issue Stock Entry. Otherwise proceed to template selection.

**Conditions**

- The lookup passed [I-TXN-082](/kb/rules/i-txn-1/#i-txn-082).
- Payment Entry has already exited under [I-TXN-083](/kb/rules/i-txn-1/#i-txn-083).

**Evidence** [transaction.py L908–941](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L908-L941) `get_gst_details`; [transaction.py L2080–2087](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2080-L2087) `untick_gst_payment`; [__init__.py L1537–1564](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1537-L1564) `<module>`; [__init__.py L95–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L95-L98) `<module>`; [transaction.py L865–869](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L865-L869) `get_gst_details`; [transaction.py L904–906](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L904-L906) `get_gst_details`; [transaction.py L943–949](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L943-L949) `get_gst_details`; [transaction.py L1183–1184](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1183-L1184) `is_export_without_payment_of_gst`; [__init__.py L580–591](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L580-L591) `<module>`; [__init__.py L608–609](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L608-L609) `<module>`; [__init__.py L1490–1496](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1490-L1496) `<module>`

**Tests cited** `TestTransaction.test_out_of_scope_of_gst`, `TestTransaction.test_export_without_payment_of_gst`, `TestTransaction.test_purchase_from_unregistered_supplier`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="i-txn-087"></a>

### I-TXN-087 · Prefer explicit tax category

`defaulting` · trigger `called-by:get_gst_details` · applies to all transactions · India-specific · confidence high

Choose Sales Taxes and Charges Template for sales, subcontracting orders and receipts, Stock Entry and Asset Movement. Others use the purchase template. A company and category match immediately supplies `taxes_and_charges` and its rows even without a place or company number. The query does not filter disabled templates. A miss permits fallback. Template row access follows [I-TXN-266](/kb/rules/i-txn-3/#i-txn-266). Each lookup takes a single match without specifying its own order.

**Conditions**

- Tax removal did not apply and `tax_category` is set.
- The lookup passed [I-TXN-082](/kb/rules/i-txn-1/#i-txn-082).
- Payment Entry has already exited under [I-TXN-083](/kb/rules/i-txn-1/#i-txn-083).

**Evidence** [transaction.py L943–957](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L943-L957) `get_gst_details`; [transaction.py L1036–1046](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1036-L1046) `get_tax_template_based_on_category`; [__init__.py L1490–1496](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1490-L1496) `<module>`

**Tests cited** `TestTaxCategoryAutoSelection.test_explicit_tax_category_overrides_auto_selection`, `TestTaxCategoryAutoSelection.test_explicit_tax_category_without_template_falls_back`

---

<a id="i-txn-088"></a>

### I-TXN-088 · Select geographic default

`defaulting` · trigger `called-by:get_gst_details` · applies to all transactions · India-specific · confidence high

Find an enabled Tax Category marked `is_india_compliance_default` matching integer truth values for interstate and reverse charge. Find an enabled company template of the selected type for that category. Return its name and tax rows on success. Missing prerequisites, category or template leave the accumulated result without replacement taxes. Template row access follows [I-TXN-266](/kb/rules/i-txn-3/#i-txn-266). Each lookup takes a single match without specifying its own order.

**Conditions**

- No explicit template matched and both supply place and mapped company registration exist.
- The lookup passed [I-TXN-082](/kb/rules/i-txn-1/#i-txn-082).
- Payment Entry has already exited under [I-TXN-083](/kb/rules/i-txn-1/#i-txn-083).

**Evidence** [transaction.py L959–972](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L959-L972) `get_gst_details`; [transaction.py L1049–1070](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1049-L1070) `get_tax_template`

**Tests cited** `TestTaxCategoryAutoSelection.test_user_tax_category_does_not_hijack_selection`, `TestTaxCategoryAutoSelection.test_in_state_default_selection`, `TestTaxCategoryAutoSelection.test_disabled_default_is_not_auto_selected`, `TestTaxCategoryAutoSelection.test_out_state_default_selection`, `TestTaxCategoryAutoSelection.test_purchase_reverse_charge_default_selection`, `TestTaxCategoryAutoSelection.test_explicit_tax_category_without_template_falls_back`

---

<a id="i-txn-089"></a>

### I-TXN-089 · Classify interstate supply

`defaulting` · trigger `called-by:get_gst_details, set_reverse_charge, GSTAccounts.validate_for_invalid_account_type, subcontracting set_taxes, e-Waybill threshold lookup, GST breakup rendering, GSTR-3B inward data` · applies to all transactions · India-specific · confidence high

Use party `gst_category` except for Stock Entry and Asset Movement, which use the bill-from category inward and bill-to category outward. SEZ always qualifies. Otherwise a missing place is local and a populated place is interstate exactly when its first two characters differ from the source code. Resolve the source by [I-TXN-090](/kb/rules/i-txn-1/#i-txn-090).

**Conditions**

- A supply is being classified.

**Edge cases**

- A SEZ party makes the supply interstate even when the place of supply is empty.

**Evidence** [transaction.py L628–643](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L628-L643) `is_inter_state_supply`; [__init__.py L1546–1555](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1546-L1555) `<module>`; [__init__.py L1496–1496](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1496-L1496) `<module>`; [subcontracting_transaction.py L197–200](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/subcontracting_transaction.py#L197-L200) `set_taxes`; [e_waybill.py L2036–2043](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L2036-L2043) `<module>`; [jinja.py L189–191](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/jinja.py#L189-L191) `<module>`; [gstr3b_inward_data.py L537–537](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L537-L537) `<module>`

**Tests cited** `TestTransaction.test_invalid_gst_account_outstate`, `TestTransaction.test_invalid_gst_account_instate`

---

<a id="i-txn-090"></a>

### I-TXN-090 · Determine origin state

`defaulting` · trigger `called-by:is_inter_state_supply, get_intrastate_threshold` · applies to all transactions · India-specific · confidence high

Sales and payments take the company GSTIN prefix. Stock Entry and Asset Movement use the bill-from address state number for an Unregistered sender with an address, otherwise the first two characters of bill-from or fallback bill-to GSTIN. All remaining types, including subcontracting orders and receipts, use 96 for Overseas, the supplier address state number for Unregistered with address, otherwise the supplier or fallback company GSTIN prefix. Intrastate waybill thresholds request the source independently even when a missing place prevented comparison. Each GSTIN prefix uses the first two characters. No further fallback follows a linked state lookup or protects a missing final GSTIN from slicing.

**Conditions**

- A non-SEZ supply with a place needs a source comparison, or the intrastate waybill threshold is requested.

**Evidence** [transaction.py L646–676](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L646-L676) `get_source_state_code`; [__init__.py L1496–1496](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1496-L1496) `<module>`; [transaction.py L628–643](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L628-L643) `is_inter_state_supply`; [e_waybill.py L2036–2057](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L2036-L2057) `<module>`; [get_item_details.py L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L41-L41) `<module>`

**Tests cited** `TestTransaction.test_purchase_with_different_place_of_supply`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="i-txn-091"></a>

### I-TXN-091 · Check ordinary reverse charge counterparts

`validation` · trigger `validate` · applies to all transactions · India-specific · confidence high

Convert `base_tax_amount_after_discount_amount` to a number, negating it for returns. A type without rcm must be Add, the missing-key default, and strictly positive after normalization. Accumulate the normalized amount. Use [I-TXN-289](/kb/rules/i-txn-3/#i-txn-289) for numeric conversion without precision.

**Conditions**

- Reverse charge is selected and a tax has both GST type and truthy `tax_amount`.
- Shared validation reaches the reverse charge branch after the account checks.

**Refused when**

- A different mode or nonpositive normalized amount stops validation with row, head and expected positive sign, negative on returns.

**Evidence** [transaction.py L1073–1077](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1073-L1077) `validate_reverse_charge_transaction`; [transaction.py L1079–1088](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1079-L1088) `validate_reverse_charge_transaction._throw_tax_error`; [transaction.py L1090–1105](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1090-L1105) `validate_reverse_charge_transaction`; [transaction.py L1872–1877](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1872-L1877) `validate_transaction`

**Tests cited** `TestTransaction.test_reverse_charge_transaction`, `TestTransaction.test_rcm_transaction_with_returns`

---

<a id="i-txn-092"></a>

### I-TXN-092 · Sign reverse charge entries

`validation` · trigger `validate` · applies to all transactions · India-specific · confidence high

Normalize the base amount after discount by reversing returns. Deduct requires a positive normalized value and subtracts it from booked reverse charge. Any other mode rejects positive normalized values and adds the signed value, including zero. Use [I-TXN-289](/kb/rules/i-txn-3/#i-txn-289) for numeric conversion without precision.

**Conditions**

- A reverse charge document has a nonzero typed tax with rcm in its type.
- Shared validation reaches the reverse charge branch after the account checks.

**Refused when**

- A nonpositive deduction requires positive tax on ordinary documents and negative tax on returns.
- A positive normalized addition requires a negative ordinary tax or positive return tax.

**Evidence** [transaction.py L1090–1099](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1090-L1099) `validate_reverse_charge_transaction`; [transaction.py L1107–1119](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1107-L1119) `validate_reverse_charge_transaction`; [transaction.py L1872–1877](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1872-L1877) `validate_transaction`; [transaction.py L1073–1088](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1073-L1088) `validate_reverse_charge_transaction`

**Tests cited** `TestTransaction.test_reverse_charge_transaction`, `TestTransaction.test_rcm_transaction_with_returns`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-093"></a>

### I-TXN-093 · Balance reverse charge

`validation` · trigger `validate` · applies to all transactions · India-specific · confidence high

Round the combined ordinary and signed booked totals once to the tax table’s `base_tax_amount_after_discount_amount` precision. Only zero balances. Use [I-TXN-289](/kb/rules/i-txn-3/#i-txn-289) for numeric conversion and rounding.

**Conditions**

- The reverse charge rows passed sign validation.
- Shared validation reaches the reverse charge branch after the account checks.

**Refused when**

- A nonzero rounded sum refuses the transaction with an explanation of the mismatch and setup guidance.

**Edge cases**

- A reverse charge document without any tax row that has both a GST type and a nonzero `tax_amount` sums to zero and passes.

**Evidence** [transaction.py L1121–1142](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1121-L1142) `validate_reverse_charge_transaction`; [transaction.py L1872–1877](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1872-L1877) `validate_transaction`; [transaction.py L1073–1092](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1073-L1092) `validate_reverse_charge_transaction`

**Tests cited** `TestTransaction.test_reverse_charge_transaction`

---

<a id="i-txn-094"></a>

### I-TXN-094 · Validate output refund signs

`validation` · trigger `validate` · applies to all transactions · India-specific · confidence high

Ignore components outside `TAX_TYPES`. Test refund signs on `tax_amount` before summing base amounts. Ordinary sales allow zero or negative refund, returns zero or positive. Any refund row activates balancing even at zero.

**Conditions**

- Sales refund checking runs outside reverse charge.

**Refused when**

- A positive ordinary refund or negative return refund blocks saving with row, head and expected sign.

**Evidence** [transaction.py L1145–1175](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1145-L1175) `validate_gst_refund_accounts`; [__init__.py L23–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L23-L29) `<module>`; [transaction.py L1874–1877](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1874-L1877) `validate_transaction`; [get_item_details.py L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L41-L41) `<module>`

**Tests cited** `TestTransaction.test_validate_gst_refund_accounts`, `TestTransaction.test_validate_gst_refund_accounts_for_credit_note`

---

<a id="i-txn-095"></a>

### I-TXN-095 · Balance sales refunds

`validation` · trigger `validate` · applies to Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice · India-specific · confidence high

Sum numeric `base_tax_amount_after_discount_amount` over all recognized types including refunds and ignore unrelated charges. Round the sum at that field’s tax row precision. Without refunds no zero-sum restriction applies. Only sales outside reverse charge reach this test. First enforce [I-TXN-094](/kb/rules/i-txn-1/#i-txn-094) on `tax_amount`. A zero refund still activates balancing. Apply [I-TXN-289](/kb/rules/i-txn-3/#i-txn-289) to conversions and rounding.

**Conditions**

- Active sales validation reaches the non-reverse-charge branch. At least one refund row exists and every refund is nonpositive on ordinary sales or nonnegative on returns.

**Refused when**

- A positive ordinary refund or negative return refund blocks saving with row, head and expected sign.
- A nonzero rounded sum requires matching GST and refund amounts.

**Evidence** [transaction.py L1145–1160](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1145-L1160) `validate_gst_refund_accounts`; [transaction.py L1174–1180](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1174-L1180) `validate_gst_refund_accounts`; [transaction.py L1874–1877](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1874-L1877) `validate_transaction`; [get_item_details.py L41–41](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L41-L41) `<module>`; [__init__.py L23–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L23-L29) `<module>`; [transaction.py L1162–1173](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1162-L1173) `validate_gst_refund_accounts`

**Tests cited** `TestTransaction.test_validate_gst_refund_accounts`, `TestTransaction.test_validate_gst_refund_accounts_with_none_tax_amount`, `TestTransaction.test_validate_gst_refund_accounts_for_credit_note`, `TestTransaction.test_validate_gst_refund_accounts_with_other_charges`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="i-txn-096"></a>

### I-TXN-096 · Locate taxable charges

`calculation` · trigger `validate, before_update_after_submit` · applies to Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice · India-specific · confidence high

If any recognized GST row has a nonzero amount use the first such row based on On Previous Row Total. When all GST amounts are zero consider all recognized rows for that basis. Take the referenced row by integer `row_id` minus one. No qualifying reference means zero charges, except that with no GST rows use the final tax row and remove signed withholding. Use [I-TXN-275](/kb/rules/i-txn-3/#i-txn-275) for document and caller gates, and [I-TXN-276](/kb/rules/i-txn-3/#i-txn-276) for reference conversion. Empty tax tables leave charges zero.

**Conditions**

- The detailed document passes [I-TXN-275](/kb/rules/i-txn-3/#i-txn-275). A populated tax table triggers the reference search.

**Formula**

Charges = referenced `base_total` minus `base_net_total` minus withholding. Only without GST rows sum `base_tax_amount_after_discount_amount` on `is_tax_withholding_account` rows, negative for Deduct and positive otherwise.

**Evidence** [transaction.py L88–127](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L88-L127) `update_taxable_values`; [transaction.py L62–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L62-L72) `<module>`; [transaction.py L183–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L183-L192) `get_tds_amount`; [__init__.py L15–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L29) `<module>`

**Tests cited** `TestTransaction.test_taxable_value_with_charges`, `TestTransaction.test_taxable_value_with_charges_after_tax`, `TestTransaction.test_taxable_value_with_charges_before_and_after_tax`, `TestSpecificTransactions.test_taxable_value_excludes_tcs_without_gst_rows`

---

<a id="i-txn-097"></a>

### I-TXN-097 · Distribute charges over items

`calculation` · trigger `validate, before_update_after_submit` · applies to Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice · India-specific · confidence high

Initialize each `taxable_value` to `base_net_amount`. If charges exist weight by base net amount over `base_net_total` when nonzero, otherwise quantity over `total_qty` when nonzero, otherwise equally by item count. Sum rounded allocations and add the full remaining difference to the last item. Use [I-TXN-275](/kb/rules/i-txn-3/#i-txn-275) for entry conditions and [I-TXN-289](/kb/rules/i-txn-3/#i-txn-289) for share rounding. Apply the residual without rounding again.

**Conditions**

- Detailed taxable values are being refreshed.

**Edge cases**

- When there are charges or a nonzero residual but the document has no items, there is no last row to receive the residual and the code fails with an unhandled programming error.
- The residual is added to the last item row even if that row's own weight is zero.
- When there are no charges, every item's taxable value is still reset to its base net amount.

**Formula**

Item addition = item weight times (charges divided by total weight), rounded to the item `taxable_value` precision, plus any last-item residual.

**Evidence** [transaction.py L128–158](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L128-L158) `update_taxable_values`

**Tests cited** `TestTransaction.test_taxable_value_with_charges`, `TestTransaction.test_credit_note_without_quantity`, `TestTransaction.test_taxable_value_with_charges_before_and_after_tax`

---

<a id="i-txn-098"></a>

### I-TXN-098 · Require usable Actual item taxes

`validation` · trigger `validate, before_update_after_submit` · applies to Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice · India-specific · confidence high

Skip other details. Each selected detail with a nonzero amount needs a nonzero rate to support item reporting. Use [I-TXN-275](/kb/rules/i-txn-3/#i-txn-275) for document scope. Missing temporary rows require no check.

**Conditions**

- A detailed document has temporary item tax details with a GST type and charge type Actual.

**Refused when**

- An amount without rate blocks validation and identifies the Actual tax row as unsuitable for reporting.

**Evidence** [transaction.py L161–180](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L161-L180) `validate_item_wise_tax_detail`

**Tests cited** `TestTransaction.test_invalid_charge_type_as_actual`, `TestTransaction.test_invalid_item_wise_tax_details`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-txn-099"></a>

### I-TXN-099 · Prioritize document-wide treatments

`state` · trigger `validate, before_update_after_submit` · applies to Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice · India-specific · confidence high

First assign Out of Scope to every item for excluded documents, otherwise Zero-Rated for overseas sales, otherwise Taxable for imports even without GST rows. Import means purchase of goods from Overseas or SEZ, or Overseas purchase without goods. Any nonzero quantity with a present code not starting with 99 makes the document contain goods. Stop at the first match. Use [I-TXN-058](/kb/rules/i-txn-1/#i-txn-058) for overseas scope. The goods test compares quantity directly to zero, so even a missing quantity differs from zero. Read the bound document’s items, or assets on Asset Movement when the controller is reused, defaulting a missing collection to empty.

**Conditions**

- A detailed transaction enters item treatment selection.

**Evidence** [transaction.py L1891–1895](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1891-L1895) `update_item_gst_treatment`; [transaction.py L1539–1558](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1539-L1558) `ItemGSTTreatment.set`; [transaction.py L1567–1569](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1567-L1569) `ItemGSTTreatment.set_for_out_of_scope`; [transaction.py L1571–1573](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1571-L1573) `ItemGSTTreatment.set_for_overseas`; [transaction.py L1575–1577](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1575-L1577) `ItemGSTTreatment.set_for_import_transactions`; [__init__.py L612–629](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L612-L629) `<module>`; [__init__.py L1077–1082](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1077-L1082) `<module>`; [__init__.py L92–92](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L92-L92) `<module>`; [__init__.py L1530–1530](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1530-L1530) `<module>`; [get_item_details.py L41–48](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/stock/get_item_details.py#L41-L48) `<module>`; [__init__.py L580–591](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L580-L591) `<module>`; [__init__.py L1528–1534](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1528-L1534) `<module>`; [transaction.py L1532–1533](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1532-L1533) `ItemGSTTreatment.__init__`; [transaction.py L1536–1537](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1536-L1537) `ItemGSTTreatment._items`

**Tests cited** `TestTransaction.test_out_of_scope_of_gst`, `TestTransaction.test_import_service_purchase_transaction_are_taxable`, `TestTransaction.test_import_purchase_transaction_with_non_gst_charge_is_taxable`, `TestTransaction.test_gst_treatment_for_exports`

---

<a id="i-txn-100"></a>

### I-TXN-100 · Normalize treatment without GST

`defaulting` · trigger `validate, before_update_after_submit` · applies to Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice · India-specific · confidence high

Fetch treatment by distinct nonempty template names in one query, skipping the query for an empty set. Prefer template treatment then existing item treatment. Preserve Exempted or Non-GST and replace anything else with Nil-Rated. A recognized type counts even with zero tax.

**Conditions**

- No document-wide treatment matched and no tax type belongs to `TAX_TYPES`.

**Evidence** [transaction.py L1560–1565](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1560-L1565) `ItemGSTTreatment.set`; [transaction.py L1579–1585](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1579-L1585) `ItemGSTTreatment.set_for_no_taxes`; [transaction.py L1587–1600](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1587-L1600) `ItemGSTTreatment.update_gst_treatment_map`; [__init__.py L1778–1779](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1778-L1779) `<module>`

**Tests cited** `TestTransaction.test_regular_purchase_without_gst_taxes_is_nil_rated`, `TestTransaction.test_item_gst_details_for_non_gst_transactions`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-101"></a>

### I-TXN-101 · Set treatment with GST rows

`defaulting` · trigger `validate, before_update_after_submit` · applies to Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice · India-specific · confidence high

Use each item’s template treatment when both template and treatment exist. Otherwise default to Taxable unless the first ordinary GST component outside Actual and On Item Quantity has rate exactly zero, in which case default to Nil-Rated. Later rates cannot change the default.

**Conditions**

- No overriding treatment applies and GST taxes exist.

**Evidence** [transaction.py L1560–1565](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1560-L1565) `ItemGSTTreatment.set`; [transaction.py L1587–1600](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1587-L1600) `ItemGSTTreatment.update_gst_treatment_map`; [transaction.py L1602–1609](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1602-L1609) `ItemGSTTreatment.set_default_treatment`; [transaction.py L1611–1626](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1611-L1626) `ItemGSTTreatment.get_default_treatment`

**Tests cited** `TestTransaction.test_gst_details_set_correctly`, `TestItemUpdate.test_sales_gst_treatment_recomputed_when_item_updated_after_submit`, `TestItemUpdate.test_purchase_gst_treatment_recomputed_when_item_updated_after_submit`

---

<a id="i-txn-102"></a>

### I-TXN-102 · Reset and populate component fields

`state` · trigger `validate, before_update_after_submit` · applies to all transactions · India-specific · confidence high

Reset count and each ordinary central, state, integrated, cess and quantity cess rate and amount to zero per item before testing bypass. If enabled, resolve precisions, prepare temporary details, allocate only ordinary GST components and validate amounts. Missing rows and reverse charge or refund types are excluded. The ordinary preparation hook does nothing, leaving allocation dependent on existing temporary rows. Movement controllers can supply their own details under [I-TXN-233](/kb/rules/i-txn-2/#i-txn-233). Use the bound document’s assets on Asset Movement and items otherwise, stopping without updates on an empty collection. The same step also runs before an update after submission (`before_update_after_submit`), when `through_update_item` marks a change to the items of a submitted order or quotation under [I-TXN-118](/kb/rules/i-txn-1/#i-txn-118).

**Conditions**

- The detailed document has items.

**Porting notes**

- Preserve item order and the component-specific precision rules in [I-TXN-103](/kb/rules/i-txn-1/#i-txn-103) and [I-TXN-105](/kb/rules/i-txn-1/#i-txn-105).

**Evidence** [transaction.py L1884–1888](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1884-L1888) `update_item_gst_details`; [transaction.py L1227–1243](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1227-L1243) `ItemGSTDetails.update`; [transaction.py L1246–1253](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1246-L1253) `ItemGSTDetails.get_item_defaults`; [transaction.py L1317–1321](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1317-L1321) `ItemGSTDetails.set_item_defaults`; [transaction.py L1473–1477](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1473-L1477) `ItemGSTDetails.is_gst_tax_row`; [__init__.py L15–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L29) `<module>`; [__init__.py L1528–1534](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1528-L1534) `<module>`; [transaction.py L1514–1516](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1514-L1516) `ItemGSTDetails.set_temp_item_wise_tax_detail_object`; [transaction.py L1190–1191](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1190-L1191) `ItemGSTDetails.__init__`; [transaction.py L1194–1195](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1194-L1195) `ItemGSTDetails._items`; [transaction.py L2108–2126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2108-L2126) `before_update_after_submit`

**Tests cited** `TestTransaction.test_gst_details_set_correctly`, `TestTransaction.test_gst_details_reset_when_transaction_becomes_ineligible`

---

<a id="i-txn-103"></a>

### I-TXN-103 · Resolve component precision

`defaulting` · trigger `called-by:ItemGSTDetails.update, ItemGSTDetails.get` · applies to all transactions · India-specific · confidence high

Use the assets child definition for Asset Movement and items otherwise. For each available component amount field use its precision for company currency, falling back on a false value to integer `float_precision` or three. Omit undefined fields. Prefer explicit truthy field precision converted to integer. For currency fields otherwise use configured currency precision when available, then the number format precision, preferring a populated currency format when `use_number_format_from_currency` is enabled. Other fields use the float fallback directly. Bulk work resolves these precisions once. An absent or empty currency precision invokes format lookup. Otherwise convert the configured value to integer.

**Conditions**

- Item GST amounts need rounding.

**Settings**

- The framework `float_precision` default controls fallback precision.

**Edge cases**

- A configured precision of zero is treated as missing, so the component amounts are then rounded to `float_precision` (or three) instead of to whole units.

**Porting notes**

- Preserve item order and the component-specific precision rules in [I-TXN-103](/kb/rules/i-txn-1/#i-txn-103) and [I-TXN-105](/kb/rules/i-txn-1/#i-txn-105).

**Evidence** [transaction.py L1454–1471](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1454-L1471) `ItemGSTDetails.get_tax_amount_precisions`; [__init__.py L1528–1534](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1528-L1534) `<module>`; [meta.py L940–967](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/meta.py#L940-L967) `<module>`; [transaction.py L1205–1214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1205-L1214) `ItemGSTDetails.get`; [data.py L1410–1413](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1410-L1413) `<module>`

**Tests cited** `TestTransaction.test_rounding_gst_details`, `TestCustomTaxController.test_get_items_fieldname_for_asset_movement`

---

<a id="i-txn-104"></a>

### I-TXN-104 · Calculate raw component amount

`calculation` · trigger `called-by:ItemGSTDetails.set_item_name_wise_tax_details, ItemGSTDetails.get_item_name_wise_tax_details, ItemGSTDetails.validate_item_gst_details` · applies to all transactions · India-specific · confidence high

Item GST amounts are computed from the rate passed in, without reading the item tax template at this stage. Cess on quantity (`cess_non_advol`) is rate times item `qty`; every other component is rate times `taxable_value` divided by 100. The result is not rounded here. The live allocator takes the rate from each temporary detail row, and the discrepancy check takes the rate stored on the item. Two separate rate readers exist: one returns the `item_tax_rate` override for the tax account when the key is present (even if zero) and otherwise the tax row rate, but the live allocator does not call it.

**Conditions**

- An item and ordinary component are being evaluated.

**Porting notes**

- The row-level parse cache is written under a name-mangled attribute but looked up by the unmangled string, so it is never hit and the JSON is parsed on every call. The result is the same, only slower.
- The `item_tax_rate` override reader has no call in the allocation path; the rate already on the detail row is used.

**Formula**

Raw amount = rate times qty for `cess_non_advol`, otherwise rate times (`taxable_value` divided by 100).

**Evidence** [transaction.py L1479–1485](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1479-L1485) `ItemGSTDetails.get_item_tax_rate`; [transaction.py L1487–1490](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1487-L1490) `ItemGSTDetails.get_item_tax_amount`; [transaction.py L1508–1512](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1508-L1512) `ItemGSTDetails.get_tax_details`; [transaction.py L1527–1528](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1527-L1528) `ItemGSTDetails.tax_details_field`

**Tests cited** `TestTransaction.test_gst_details_set_correctly`

---

<a id="i-txn-105"></a>

### I-TXN-105 · Diffuse component rounding

`calculation` · trigger `called-by:ItemGSTDetails.set_item_name_wise_tax_details, ItemGSTDetails.get_item_name_wise_tax_details` · applies to all transactions · India-specific · confidence high

Maintain a separate unrounded running sum and prior rounded cumulative allocation per type, initially zero. Add the raw amount, round the cumulative result, allocate its rounded change and save the new cumulative result as the baseline. Round both times using [I-TXN-289](/kb/rules/i-txn-3/#i-txn-289). Missing component precision means numeric conversion alone.

**Conditions**

- A component amount is allocated in item detail order.

**Porting notes**

- Preserve item order and the component-specific precision rules in [I-TXN-103](/kb/rules/i-txn-1/#i-txn-103) and [I-TXN-105](/kb/rules/i-txn-1/#i-txn-105).

**Formula**

Allocation = round(round(running sum, component precision) minus prior rounded cumulative allocation, component precision).

**Evidence** [transaction.py L1492–1506](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1492-L1506) `ItemGSTDetails.diffuse_rounding_error`

**Tests cited** `TestTransaction.test_rounding_gst_details`, `TestTransaction.test_rounding_gst_details_across_many_items`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-txn-106"></a>

### I-TXN-106 · Allocate live item details

`calculation` · trigger `validate, before_update_after_submit` · applies to all transactions · India-specific · confidence high

Seed a difference by type with summed numeric `base_tax_amount_after_discount_amount`. Iterate temporary detail pairs, skipping nonordinary taxes and nonzero calculated amounts without a rate. Diffuse each calculated amount, subtract it from the difference and add it to the item component. The last rate for that component replaces earlier rates. Remember the last item receiving any nonzero allocation. A missing temporary collection allocates nothing. Add to the numerically converted current amount without another rounding step. The same step also runs before an update after submission (`before_update_after_submit`), when `through_update_item` marks a change to the items of a submitted order or quotation under [I-TXN-118](/kb/rules/i-txn-1/#i-txn-118).

**Conditions**

- Live GST detail processing is active, either while saving or during a marked item update of a submitted order or quotation.

**Edge cases**

- A nonzero calculated amount with a zero rate cannot arise from numeric inputs, since the amount is rate times a base, so that skip does not filter Actual charges in practice.
- When several tax rows of one component reach the same item, amounts add up but only the last rate is kept, even if that rate is zero.

**Porting notes**

- Preserve item order and the component-specific precision rules in [I-TXN-103](/kb/rules/i-txn-1/#i-txn-103) and [I-TXN-105](/kb/rules/i-txn-1/#i-txn-105).

**Formula**

Outstanding difference per component = tax row total minus cumulative allocations.

**Evidence** [transaction.py L1255–1305](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1255-L1305) `ItemGSTDetails.set_item_name_wise_tax_details`; [transaction.py L1523–1524](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1523-L1524) `ItemGSTDetails.tax_amount_field`; [transaction.py L2108–2126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2108-L2126) `before_update_after_submit`

**Tests cited** `TestTransaction.test_gst_details_set_correctly`, `TestTransaction.test_rounding_gst_details_across_many_items`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="i-txn-107"></a>

### I-TXN-107 · Tie items to posted tax totals

`calculation` · trigger `validate, before_update_after_submit` · applies to all transactions · India-specific · confidence high

Apply every component residual to the same last taxed item, even if its most recent allocation was another component. Without such an item leave differences unapplied. Use [I-TXN-289](/kb/rules/i-txn-3/#i-txn-289) for this final addition at the component precision. With no precision convert without rounding. The same step also runs before an update after submission (`before_update_after_submit`), when `through_update_item` marks a change to the items of a submitted order or quotation under [I-TXN-118](/kb/rules/i-txn-1/#i-txn-118).

**Conditions**

- Differences exist and an item received nonzero tax.

**Edge cases**

- The residual is not limited to rounding: any part of a tax row total that no item detail claimed is also added to the last taxed item. A large residual is then refused by [I-TXN-109](/kb/rules/i-txn-1/#i-txn-109).
- The last taxed item can receive an amount for a component whose rate on that item is zero.

**Porting notes**

- Preserve item order and the component-specific precision rules in [I-TXN-103](/kb/rules/i-txn-1/#i-txn-103) and [I-TXN-105](/kb/rules/i-txn-1/#i-txn-105).

**Formula**

Final component = round(previous component plus difference, component amount precision).

**Evidence** [transaction.py L1307–1315](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1307-L1315) `ItemGSTDetails.set_item_name_wise_tax_details`; [transaction.py L1302–1305](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1302-L1305) `ItemGSTDetails.set_item_name_wise_tax_details`; [transaction.py L2108–2126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2108-L2126) `before_update_after_submit`

**Tests cited** `TestTransaction.test_item_gst_details_tie_to_rounded_tax_row`

---

<a id="i-txn-108"></a>

### I-TXN-108 · Reconstruct stored item taxes in bulk

`calculation` · trigger `called-by:_update_gst_details, update_gst_details` · applies to all transactions · India-specific · confidence high

Return an empty mapping for no documents. Resolve precision once and skip documents lacking items or taxes. After the reconstruction hook index ordinary tax rows and items by row name and initialize results per item. The ordinary reconstruction hook is empty. Absent stored details thus leave defaults. No live discrepancy check runs here.

**Conditions**

- A caller provides documents, type and company for bulk processing.

**Steps**

1. Join stored `item_wise_tax_details` by `tax_row` and `item_row`, skipping missing partners. Diffuse the calculated tax and reduce the component difference before skipping nonzero amounts without rates.
2. Keep the last rate, accumulate amounts and round each remaining difference into the last item with any nonzero allocation. Return results keyed by item name across documents.

**Edge cases**

- Repeated row names overwrite earlier document results.

**Porting notes**

- Preserve item order and the component-specific precision rules in [I-TXN-103](/kb/rules/i-txn-1/#i-txn-103) and [I-TXN-105](/kb/rules/i-txn-1/#i-txn-105).
- The migration caller compiles rows in batches, skips empty results and commits each populated batch independently.

**Formula**

Difference = summed `base_tax_amount_after_discount_amount` less diffused amounts by component.

**Evidence** [transaction.py L1198–1225](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1198-L1225) `ItemGSTDetails.get`; [transaction.py L1323–1410](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1323-L1410) `ItemGSTDetails.get_item_name_wise_tax_details`; [transaction.py L1412–1420](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1412-L1420) `ItemGSTDetails.get_tax_detail_by_item_name`; [transaction.py L1523–1524](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1523-L1524) `ItemGSTDetails.tax_amount_field`; [improve_item_tax_template.py L343–360](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/post_install/improve_item_tax_template.py#L343-L360) `_update_gst_details`; [transaction.py L1518–1520](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1518-L1520) `ItemGSTDetails.build_item_wise_tax_detail_from_data`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-txn-109"></a>

### I-TXN-109 · Bound component discrepancies

`validation` · trigger `validate, before_update_after_submit` · applies to all transactions · India-specific · confidence high

For each item and ordinary component compare its stored amount with the unrounded amount calculated from the final rate. Group absolute differences strictly greater than one by row and uppercase component. Equality passes. Use quantity for non-ad-valorem cess and taxable value divided by 100 for the other four components. Check the amounts after the residual assignment in [I-TXN-107](/kb/rules/i-txn-1/#i-txn-107). The same step also runs before an update after submission (`before_update_after_submit`), when `through_update_item` marks a change to the items of a submitted order or quotation under [I-TXN-118](/kb/rules/i-txn-1/#i-txn-118).

**Conditions**

- Live item allocations have completed.

**Refused when**

- Any excess blocks the save, or the item update of a submitted order or quotation, with the affected row indices and components.

**Edge cases**

- Two rows of the same component at different rates on one item sum their amounts while keeping only the last rate, so such an item can be refused.
- The expected amount uses the unrounded product, so only a difference of more than one currency unit is reported. A document that bypasses GST validation is never checked.

**Porting notes**

- Preserve item order and the component-specific precision rules in [I-TXN-103](/kb/rules/i-txn-1/#i-txn-103) and [I-TXN-105](/kb/rules/i-txn-1/#i-txn-105).

**Formula**

Absolute difference = absolute value of (stored amount minus rate times the applicable multiplier).

**Evidence** [transaction.py L1422–1451](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1422-L1451) `ItemGSTDetails.validate_item_gst_details`; [transaction.py L74–74](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L74-L74) `<module>`; [transaction.py L1488–1490](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1488-L1490) `ItemGSTDetails.get_item_tax_amount`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`; [transaction.py L2108–2126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2108-L2126) `before_update_after_submit`

**Tests cited** `TestTransaction.test_invalid_item_gst_details`, `TestTransaction.test_rounding_gst_details_across_many_items`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="i-txn-110"></a>

### I-TXN-110 · Reconcile treatment and applied GST

`validation` · trigger `validate, before_update_after_submit` · applies to Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice, Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice · India-specific · confidence high

A nonzero sum of integrated, central and state rates means GST applies, irrespective of cess. Only Taxable and Zero-Rated treatments qualify. Imports may have a qualifying treatment without applied GST. Report unexpected charges before missing charges.

**Conditions**

- Detailed documents have items and taxes. Exclude zero taxable values and Zero-Rated items without `is_export_with_gst`.

**Refused when**

- Tax on other treatments blocks saving with row indices and template correction guidance.
- Missing tax on qualifying nonimport items blocks saving with row indices and advice to check template accounts.

**Evidence** [transaction.py L1910–1958](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1910-L1958) `validate_item_tax_template`; [__init__.py L91–91](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L91-L91) `<module>`

**Tests cited** `TestTransaction.test_non_taxable_items_with_tax`, `TestTransaction.test_validate_item_tax_template`, `TestTransaction.test_import_service_purchase_transaction_are_taxable`

---

<a id="i-txn-111"></a>

### I-TXN-111 · Extend rounding accounts

`defaulting` · trigger `called-by:erpnext.controllers.taxes_and_totals.get_regional_round_off_accounts (also through the whitelisted get_round_off_applicable_accounts), CustomTaxController.update_tax_amount` · applies to all transactions · India-specific · confidence high

Parse a string document before checking currency. Only after all gates pass parse a string account list and extend it with every company GST account without deduplication. Otherwise return the original input unchanged. The setting defaults off. Append populated values in settings row order and component order across all groups matching the company.

**Conditions**

- Company country is India, rounding is enabled and no supplied document has a nonzero `conversion_rate` different from one.

**Settings**

- GST Settings `round_off_gst_values` enables this extension.

**Refused when**

- An account lookup without a company asks for company selection.

**Edge cases**

- A list passed by the caller is extended in place.
- When any gate fails, an account list passed as a JSON string is returned still as a string.

**Evidence** [transaction.py L785–801](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L785-L801) `get_regional_round_off_accounts`; [transaction.py L804–809](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L804-L809) `_is_multicurrency_doc`; [hooks.py L380–382](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L380-L382) `<module>`; [gst_settings.json L108–113](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L108-L113) `<module>`; [__init__.py L898–917](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L898-L917) `<module>`; [__init__.py L15–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L21) `<module>`; [taxes_controller.py L190–190](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/taxes_controller.py#L190-L190) `CustomTaxController.update_tax_amount`; [taxes_and_totals.py L1485–1492](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/controllers/taxes_and_totals.py#L1485-L1492) `<module>`

**Tests cited** `TestSpecificTransactions.test_multicurrency_invoice_skips_gst_round_off`, `TestSpecificTransactions.test_single_currency_invoice_still_rounds_off_gst`, `TestSpecificTransactions.test_is_multicurrency_doc`, `TestRegionalOverrides.test_get_regional_round_off_accounts`, `TestRegionalOverrides.test_get_regional_round_off_accounts_with_round_off_unchecked`

---

<a id="i-txn-112"></a>

### I-TXN-112 · Protect filed sales periods

`validation` · trigger `Sales Invoice on_submit, before_cancel, before_update_after_submit; Payment Entry on_submit, before_cancel` · applies to Sales Invoice, Payment Entry · India-specific · confidence high

This guard uses the posting date (`posting_date`) and the date up to which GSTR-1 is filed for the company GSTIN. When restriction is enabled, an action on a document dated on or before that date is refused unless the current user is Administrator or holds the configured role; with no filed-up-to date nothing is refused. When the action is allowed, the period's GSTR-1 data is marked as stale, and with restriction enabled a comment is also added to the return log if the date is on or before the filed-up-to date ([I-TXN-265](/kb/rules/i-txn-3/#i-txn-265)). With restriction disabled (the default) only the stale marking happens. It runs when a Sales Invoice is submitted or cancelled, when its shipping bill fields, party address or place of supply change after submit, and when a customer Payment Entry with a nonzero typed tax row is submitted or a Payment Entry with such a row is cancelled.

**Conditions**

- The caller passes the action name, which defaults to submit.
- On Sales Invoice GST validation is not bypassed.

**Settings**

- GST Settings `restrict_changes_after_gstr_1` activates blocking and `role_allowed_to_modify` grants an exception.

**Refused when**

- A restricted action stops with action, document type and formatted filed-through date.

**Porting notes**

- When no filed-up-to date exists, the final comment comparison converts the empty value into a date, which the framework turns into today, so a comment can be written for a period never filed.

**Evidence** [transaction.py L679–686](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L679-L686) `validate_backdated_transaction`; [gst_settings.py L640–674](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L640-L674) `<module>`; [gst_settings.json L570–577](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L570-L577) `<module>`; [sales_invoice.py L117–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L117-L120) `on_submit`; [sales_invoice.py L147–150](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L147-L150) `before_cancel`; [sales_invoice.py L189–195](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L189-L195) `validate_shipping_fields_after_submit`; [transaction.py L2192–2193](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2192-L2193) `sync_address_dependent_fields_after_submit`; [payment_entry.py L93–94](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L93-L94) `on_submit`; [payment_entry.py L105–115](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/payment_entry.py#L105-L115) `validate_backdated_transaction`; [data.py L119–128](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L128) `<module>`

**Tests cited** `TestSpecificTransactions.test_backdated_transaction`, `TestSpecificTransactions.test_backdated_transaction_with_comment`, `TestSpecificTransactions.test_post_submit_edit_flags_gstr1_for_refresh`, `TestSpecificTransactions.test_block_post_submit_edit_after_gstr1_filed`, `TestSpecificTransactions.test_restriction_precedes_tax_change_validation_after_gstr1_filed`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-txn-113"></a>

### I-TXN-113 · Clear inherited electronic identifiers

`state` · trigger `before_insert` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Null each supported ewaybill, `e_waybill_status`, irn and `einvoice_status` field. Unamended documents and unsupported fields are untouched.

**Conditions**

- The new document has `amended_from`.

**Evidence** [transaction.py L1745–1756](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1745-L1756) `clear_e_invoice_e_waybill_on_amend`; [hooks.py L169–174](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L169-L174) `<module>`; [hooks.py L189–196](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L189-L196) `<module>`; [hooks.py L220–232](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L220-L232) `<module>`; [hooks.py L250–262](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L250-L262) `<module>`; [hooks.py L266–280](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L266-L280) `<module>`; [hooks.py L293–299](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L293-L299) `<module>`; [hooks.py L308–316](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L308-L316) `<module>`

---

<a id="i-txn-114"></a>

### I-TXN-114 · Remove refetched excluded taxes

`state` · trigger `after_mapping` · applies to all transactions · India-specific · confidence high

Clear the template name, remove rows whose account heads appear in the GST map and recalculate totals. Leave other charges in place. Without a source skip mapping work.

**Conditions**

- A source exists and the target is excluded for a reason other than Opening Entry after scope recomputation.

**Porting notes**

- Removal renumbers rows without repairing references.

**Evidence** [transaction.py L1961–1978](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1961-L1978) `after_mapping`; [__init__.py L95–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L95-L98) `<module>`

**Tests cited** `TestTransaction.test_out_of_scope_of_gst`, `TestTransaction.test_out_of_scope_of_gst_set_by_ic`

---

<a id="i-txn-115"></a>

### I-TXN-115 · Recompute cross-direction details

`defaulting` · trigger `after_mapping` · applies to all transactions · India-specific · confidence high

Refetch dependent fields from the target’s own party address when linked. Request GST details with place replacement and merge only a nonempty result. Same-direction mappings skip this refresh. The metadata lookup initializes configured target fields to null even if the linked record is missing. It replaces them from the corresponding source fields when found.

**Conditions**

- Source and target differ in sales membership and target GST validation is active.

**Evidence** [transaction.py L1980–1981](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1980-L1981) `after_mapping`; [transaction.py L1991–2029](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1991-L2029) `reset_gst_details_on_cross_mapping`; [__init__.py L95–137](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/utils/__init__.py#L95-L137) `<module>`

**Tests cited** `TestPlaceOfSupply.test_gst_details_recomputed_through_sales_order_to_delivery_note`, `TestPlaceOfSupply.test_gst_details_recomputed_on_cross_mapping_sales_order_to_purchase_order`, `TestPlaceOfSupply.test_place_of_supply_when_sales_order_mapped_from_purchase_order`, `TestPlaceOfSupply.test_place_of_supply_when_purchase_receipt_mapped_from_delivery_note`, `TestPlaceOfSupply.test_place_of_supply_when_delivery_note_mapped_from_purchase_receipt`

---

<a id="i-txn-116"></a>

### I-TXN-116 · Copy transport fields from logistics sources

`defaulting` · trigger `after_mapping` · applies to all transactions · India-specific · confidence high

Copy every invoice waybill field by name including transporter, driver, both names, receipt number and date, vehicle, distance, transporter GST identifier, mode, vehicle type and layout fields. Other sources do not copy these fields through this hook. The source values are written as they stand, so an empty source value replaces anything already on the target. Only the source type is tested; the target type is not.

**Conditions**

- The mapping source is Delivery Note or Purchase Receipt.

**Evidence** [transaction.py L1982–1988](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1982-L1988) `after_mapping`; [custom_fields.py L1651–1703](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1651-L1703) `<module>`; [custom_fields.py L1705–1805](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L1705-L1805) `<module>`

**Tests cited** `TestSpecificTransactions.test_copy_e_waybill_fields_from_dn_to_si`, `TestSpecificTransactions.test_copy_e_waybill_fields_from_si_to_return`

---

<a id="i-txn-117"></a>

### I-TXN-117 · Flag submitted child changes

`state` · trigger `on_change` · applies to Quotation Item, Sales Order Item, Supplier Quotation Item, Purchase Order Item · India-specific · confidence high

Mark the request `through_update_item` so parent validation can detect changes persisted earlier. Do nothing for ordinary child saves.

**Conditions**

- The child row sets `ignore_validate_update_after_submit`.
- The row belongs to a quotation or order covered by the child change hook.

**Porting notes**

- The request flag is not tied to a particular parent.

**Evidence** [transaction.py L2090–2105](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2090-L2105) `on_change_item`; [hooks.py L247–249](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L247-L249) `<module>`; [hooks.py L290–292](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L290-L292) `<module>`; [hooks.py L340–352](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L340-L352) `<module>`

**Tests cited** `TestItemUpdate.test_gst_details_recomputed_when_item_updated_after_submit`

---

<a id="i-txn-118"></a>

### I-TXN-118 · Revalidate changed order or quotation items

`state` · trigger `before_update_after_submit` · applies to Quotation, Sales Order, Supplier Quotation, Purchase Order · India-specific · confidence high

Without the child marker run only submitted address synchronization. With it normalize treatments, check repeated items, check sales classifications, validate directional accounts and item tax details, then recalculate taxable values and GST components and verify templates. Bypassed transactions do neither.

**Conditions**

- GST validation is active. The item path requires the request marker, otherwise only address synchronization runs.

**Evidence** [transaction.py L2108–2126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2108-L2126) `before_update_after_submit`

**Tests cited** `TestItemUpdate.test_gst_details_recomputed_when_item_updated_after_submit`, `TestItemUpdate.test_sales_gst_treatment_recomputed_when_item_updated_after_submit`, `TestItemUpdate.test_purchase_gst_treatment_recomputed_when_item_updated_after_submit`

---

<a id="i-txn-119"></a>

### I-TXN-119 · Lock transport details after waybill

`validation` · trigger `before_update_after_submit` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Watch transporter, `gst_transporter_id`, `lr_no`, `lr_date`, `vehicle_no`, distance, `mode_of_transport` and `gst_vehicle_type`. When changed without a waybill validate the transporter identifier again. Otherwise unchanged fields need no action.

**Conditions**

- Submitted status, active GST validation, a supported waybill type and an actual change to a supported transport field are required.

**Refused when**

- An existing waybill prevents ordinary edits and directs the user to portal-aware transporter or vehicle actions.

**Evidence** [transaction.py L2135–2157](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2135-L2157) `validate_transporter_fields_after_submit`; [__init__.py L43–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L43-L52) `<module>`; [__init__.py L88–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L88-L93) `<module>`; [custom_fields.py L2198–2210](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/custom_fields.py#L2198-L2210) `<module>`; [hooks.py L169–173](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L169-L173) `<module>`; [hooks.py L189–193](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L189-L193) `<module>`; [hooks.py L220–229](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L220-L229) `<module>`; [hooks.py L250–259](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L250-L259) `<module>`; [hooks.py L266–272](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L266-L272) `<module>`; [hooks.py L293–298](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L293-L298) `<module>`; [hooks.py L308–315](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L308-L315) `<module>`

**Tests cited** `TestTransaction.test_transporter_details_after_submit`, `TestSubcontractingTransaction.test_transporter_details_after_submit`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-txn-120"></a>

### I-TXN-120 · Resynchronize address fields

`state` · trigger `before_update_after_submit` · applies to Quotation, Sales Order, Supplier Quotation, Purchase Order, Delivery Note, Sales Invoice, Purchase Invoice, Purchase Receipt · India-specific · confidence high

Read GSTIN and category from each changed address in customer then supplier order. Update supported `billing_address_gstin` or `supplier_gstin` and `gst_category`. An empty link or missing values produce an empty registration and Unregistered category. Only fields supported by metadata and changed against the prior document qualify. A populated dangling address can fail when unpacking the lookup result.

**Conditions**

- The transaction is submitted, validation is active and a supported customer or supplier address changed.
- Orders and quotations reach this path only without the child change marker in [I-TXN-118](/kb/rules/i-txn-1/#i-txn-118).

**Edge cases**

- Only customer and supplier address links are watched. A changed company, billing or shipping address does not refresh registration numbers here, and a changed party address does not re-derive `place_of_supply` or taxes.

**Evidence** [transaction.py L2160–2166](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2160-L2166) `sync_address_dependent_fields_after_submit`; [transaction.py L2129–2132](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2129-L2132) `<module>`; [transaction.py L2211–2225](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2211-L2225) `sync_gst_details_from_address`; [__init__.py L88–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L88-L93) `<module>`; [hooks.py L189–194](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L189-L194) `<module>`; [hooks.py L250–260](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L250-L260) `<module>`; [hooks.py L266–273](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L266-L273) `<module>`; [transaction.py L2108–2114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2108-L2114) `before_update_after_submit`; [purchase_invoice.py L104–105](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L104-L105) `before_update_after_submit`; [transaction.py L2180–2181](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2180-L2181) `sync_address_dependent_fields_after_submit`

**Tests cited** `TestTransaction.test_sync_address_dependent_fields_after_submit`, `TestTransaction.test_sync_defaults_gst_category_to_unregistered`, `TestTransaction.test_sync_persists_on_save_after_submit`

---

<a id="i-txn-121"></a>

### I-TXN-121 · Protect scope and issued references

`validation` · trigger `before_update_after_submit` · applies to Quotation, Sales Order, Supplier Quotation, Purchase Order, Delivery Note, Sales Invoice, Purchase Invoice, Purchase Receipt · India-specific · confidence high

After address synchronization compare the recomputed exclusion flag with the stored flag wherever supported, even without an address change. If neither address nor supply place changed stop. Otherwise check electronic references before applying the Sales Invoice filing restriction for update.

**Conditions**

- The transaction is submitted and validation is active.
- Orders and quotations reach this path only without the child change marker in [I-TXN-118](/kb/rules/i-txn-1/#i-txn-118).

**Refused when**

- A scope transition requires cancellation and amendment.
- An existing ewaybill or irn prevents an address or supply place change until cancellation.

**Evidence** [transaction.py L2160–2193](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2160-L2193) `sync_address_dependent_fields_after_submit`; [hooks.py L189–194](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L189-L194) `<module>`; [hooks.py L250–260](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L250-L260) `<module>`; [hooks.py L266–273](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L266-L273) `<module>`; [transaction.py L2108–2114](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2108-L2114) `before_update_after_submit`; [purchase_invoice.py L104–105](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L104-L105) `before_update_after_submit`

**Tests cited** `TestTransaction.test_block_tax_changing_address_after_submit`, `TestTransaction.test_block_address_or_pos_change_when_ewaybill_or_irn_exists`, `TestSpecificTransactions.test_restriction_precedes_tax_change_validation_after_gstr1_filed`

---
