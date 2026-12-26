---
title: "I-EINV-EWB: rules 130 to 249"
description: "Rule catalogue for E-invoice, e-way bill, GSTIN and PAN checks and the government API clients, part 2 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 4 for [E-invoice, e-way bill, GSTIN and PAN checks and the government API clients](/kb/india-gst/i-einv-ewb/). Source: `resilient-tech/india-compliance` at `e5fa88154747`.

<a id="i-einv-ewb-130"></a>

### I-EINV-EWB-130 · Record return operation

`state` · trigger `called-by:GSTR-1 reset, upload, filing status and proceed-to-file handlers; IMS save and reset handlers` · applies to GSTR Action · India-specific · confidence high

Without a token the parent record is left unchanged. Otherwise a child row is added to its actions with the request type, request id, token and current time, plus the status when one is given. The parent is saved with link validation switched off. The save keeps the normal permission check and validations of the parent.

**Conditions**

- A token is present.

**Steps**

1. Stop without a token.
2. Append the action row.
3. Switch off link validation and save the parent.

**Edge cases**

- An empty status is left off the row.
- Link checks are skipped because the referenced integration requests may later be purged.

**Evidence** [gstr_action.py L12–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_action/gstr_action.py#L12-L29) `set_gstr_actions`; [generate_gstr_1.py L845–845](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/generate_gstr_1.py#L845-L845) `<module>`; [gst_invoice_management_system.py L452–452](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L452-L452) `<module>`; [gst_invoice_management_system.py L475–475](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_invoice_management_system/gst_invoice_management_system.py#L475-L475) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-einv-ewb-131"></a>

### I-EINV-EWB-131 · Manual PAN refresh

`integration` · trigger `api:india_compliance.gst_india.doctype.pan.pan.PAN.update_pan_status` · applies to PAN · India-specific · confidence high

The document method asks for a strict refresh and then announces completion. The lookup exits unconditionally in this revision, so this message does not establish a status change.

**Conditions**

- The document method asks for a strict refresh and then announces completion.

**Evidence** [pan.py L40–46](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/pan/pan.py#L40-L46) `PAN.update_pan_status`; [pan.py L113–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/pan/pan.py#L113-L120) `fetch_pan_status`

---

<a id="i-einv-ewb-132"></a>

### I-EINV-EWB-132 · PAN identity

`naming` · trigger `before_save` · applies to PAN · India-specific · confidence high

Before saving, the document assigns its name from the uppercase form of pan. The assignment does not normalize the stored field itself.

**Conditions**

- Before saving, the document assigns its name from the uppercase form of pan.

**Evidence** [pan.py L48–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/pan/pan.py#L48-L49) `PAN.before_save`

---

<a id="i-einv-ewb-133"></a>

### I-EINV-EWB-133 · Public PAN cache

`integration` · trigger `api:india_compliance.gst_india.doctype.pan.pan.get_pan_status; client (PAN status on party forms and its refresh button)` · applies to PAN · India-specific · confidence high

Unless forced, a stored status and update time are returned as a pair. A miss or forced lookup calls the disabled fetch path and returns two empty strings when no document results, even if an older record exists.

**Conditions**

- Without a forced update, a stored PAN record answers the call.
- The browser asks only when the PAN has exactly 10 characters.

**Steps**

1. Return the stored status and time unless forced.
2. Otherwise run the fetch, which is strict only when forced.
3. Return the new values, or two empty strings when nothing was fetched.

**Edge cases**

- A forced refresh returns two empty strings even if an older record exists, because the fetch path is disabled.

**Evidence** [pan.py L52–66](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/pan/pan.py#L52-L66) `get_pan_status`; [pan.py L69–73](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/pan/pan.py#L69-L73) `fetch_and_update_pan_status`; [pan.py L113–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/pan/pan.py#L113-L120) `fetch_pan_status`; [utils.js L236–241](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L236-L241) `set_pan_status`

---

<a id="i-einv-ewb-134"></a>

### I-EINV-EWB-134 · Dormant status mapping

`state` · trigger `called-by:fetch_and_update_pan_status` · applies to PAN · India-specific · confidence high

The inactive fetch path currently yields no data and prevents writes. If supplied a result, `EF40077` would cause one retry unless already repeated. `EF40124`, `EF40026` and `EF40119` map to Valid, `EF40089` to Invalid and `EF40024` to Not Linked. Unknown or blank status causes no write. A recognized status updates or creates the PAN with current time ignoring permissions.

**Conditions**

- If supplied a result, `EF40077` would cause one retry unless already repeated.
- A recognized status updates or creates the PAN with current time ignoring permissions.

**Steps**

1. The inactive fetch path currently yields no data and prevents writes.
2. If supplied a result, `EF40077` would cause one retry unless already repeated.
3. `EF40124`, `EF40026` and `EF40119` map to Valid, `EF40089` to Invalid and `EF40024` to Not Linked.
4. Unknown or blank status causes no write.
5. A recognized status updates or creates the PAN with current time ignoring permissions.

**Evidence** [pan.py L69–110](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/pan/pan.py#L69-L110) `fetch_and_update_pan_status`; [pan.py L119–120](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/pan/pan.py#L119-L120) `fetch_pan_status`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-einv-ewb-135"></a>

### I-EINV-EWB-135 · Disabled PAN transport

`integration` · trigger `called-by:fetch_pan_status` · applies to PAN · India-specific · confidence high

An unconditional return prevents all network traffic here. The unreachable branch would post a pre-login PAN and generated Aadhaar to the income tax entity service and return the first message or an empty mapping, suppressing exceptions unless strict.

**Conditions**

- The unreachable branch would post a pre-login PAN and generated Aadhaar to the income tax entity service and return the first message or an empty mapping, suppressing exceptions unless strict.
- Only the unreachable strict exception path reports the lookup failure with exception details and trace.

**Refused when**

- Only the unreachable strict exception path reports the lookup failure with exception details and trace.

**Edge cases**

- The unreachable branch would post a pre-login PAN and generated Aadhaar to the income tax entity service and return the first message or an empty mapping, suppressing exceptions unless strict.

**Evidence** [pan.py L113–145](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/pan/pan.py#L113-L145) `fetch_pan_status`

---

<a id="i-einv-ewb-136"></a>

### I-EINV-EWB-136 · Dormant check digit

`calculation` · trigger `called-by:generate_random_aadhar_number, verhoeff_checksum` · applies to PAN · India-specific · confidence high

The unused helper draws 11 independent digits from zero through nine and appends a Verhoeff digit. Starting at zero it scans right to left, permuting by the one-based position modulo eight, then multiplying the running state by that digit in the Verhoeff table. The permutation cycle maps digits in order to one, five, seven, six, two, eight, three, zero, nine, four. The inverse state is appended. Apply the stated permutation repeatedly to each digit as many times as the one-based position modulo eight. Zero repetitions preserve the digit.

**Steps**

1. The unused helper draws 11 independent digits from zero through nine and appends a Verhoeff digit.
2. Starting at zero it scans right to left, permuting by the one-based position modulo eight, then multiplying the running state by that digit in the Verhoeff table.
3. The permutation cycle maps digits in order to one, five, seven, six, two, eight, three, zero, nine, four.
4. The inverse state is appended.

**Edge cases**

- The unused helper draws 11 independent digits from zero through nine and appends a Verhoeff digit.
- Starting at zero it scans right to left, permuting by the one-based position modulo eight, then multiplying the running state by that digit in the Verhoeff table.
- The permutation cycle maps digits in order to one, five, seven, six, two, eight, three, zero, nine, four.

**Formula**

Represent each digit by its remainder modulo five and a flag for the upper five. Combine flags by exclusive or and add the right remainder to the left modulo five, subtracting instead if the left flag is set. Inversion negates the remainder only when the flag is clear.

**Evidence** [pan.py L148–154](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/pan/pan.py#L148-L154) `generate_random_aadhar_number`; [pan.py L157–166](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/pan/pan.py#L157-L166) `verhoeff_checksum`; [pan.py L12–36](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/pan/pan.py#L12-L36) `<module>`

---

<a id="i-einv-ewb-137"></a>

### I-EINV-EWB-137 · State and registration

`validation` · trigger `validate` · applies to Turnover Record · India-specific · confidence high

Validation checks a supplied GSTIN after local uppercasing and trimming for length 15 and check digit. It resolves the state from the first two original characters and fills a missing state. Without GSTIN this stage leaves the state alone. Overlap validation precedes period labeling. The original GSTIN is not rewritten here. State resolution zero-pads the prefix to two places, returning the first matching state or no state for an unknown code.

**Conditions**

- Validation checks a supplied GSTIN after local uppercasing and trimming for length 15 and check digit.
- It resolves the state from the first two original characters and fills a missing state.
- Without GSTIN this stage leaves the state alone.

**Refused when**

- Wrong length reports the required registration length.
- A supplied state differing from the registration state blocks the record.
- A checksum mismatch blocks validation before state comparison.

**Edge cases**

- It resolves the state from the first two original characters and fills a missing state.

**Evidence** [turnover_record.py L17–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.py#L17-L21) `TurnoverRecord.validate`; [turnover_record.py L27–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.py#L27-L35) `TurnoverRecord.validate_and_set_gst_state`; [__init__.py L379–406](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L379-L406) `<module>`; [__init__.py L69–76](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L69-L76) `<module>`; [__init__.py L558–577](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L558-L577) `<module>`; [__init__.py L101–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L101-L140) `<module>`

**Tests cited** `TestTurnoverRecord.test_record_validations`

---

<a id="i-einv-ewb-138"></a>

### I-EINV-EWB-138 · Inclusive turnover overlap

`validation` · trigger `validate` · applies to Turnover Record · India-specific · confidence high

A turnover record conflicts with another record of the same company and GST state when the other starts no later than this one ends and ends no earlier than this one starts. The record itself is excluded from the search. Sharing a boundary date counts, and the registration number plays no part. Any one conflicting record stops the save and is linked in the message.

**Conditions**

- The check runs on every save.

**Refused when**

- An overlap stops saving and links the existing turnover record.

**Edge cases**

- Nothing checks that the start date is on or before the end date.
- The search has no ordering, so which conflict is linked is not fixed.

**Evidence** [turnover_record.py L37–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.py#L37-L53) `TurnoverRecord.validate_duplicate_record`; [database.py L1320–1353](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L1320-L1353) `<module>`; [database.py L590–619](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L590-L619) `<module>`; [database.py L687–701](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L687-L701) `<module>`; [query.py L367–371](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L367-L371) `<module>`

**Tests cited** `TestTurnoverRecord.test_record_validations`

---

<a id="i-einv-ewb-139"></a>

### I-EINV-EWB-139 · Turnover label

`defaulting` · trigger `validate` · applies to Turnover Record · India-specific · confidence high

The record joins the third and fourth characters of each date representation with a hyphen, then adds a space and the GST state to form `period_state`.

**Conditions**

- The record joins the third and fourth characters of each date representation with a hyphen, then adds a space and the GST state to form `period_state`.

**Evidence** [turnover_record.py L23–25](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.py#L23-L25) `TurnoverRecord.set_period_state`

---

<a id="i-einv-ewb-140"></a>

### I-EINV-EWB-140 · Turnover reference period

`calculation` · trigger `called-by:get_turnover_amount, upsert_turnover_record, the ISD distribution recipient lookup and the turnover backfill patch` · applies to Turnover Record · India-specific · confidence high

The period helper uses the posting date or today. From cached active fiscal years without a company filter, ordered by descending start date, it takes the first year containing that day inclusively and shifts both boundaries back one year. The separate amount reader calls this helper and returns one amount for the company and state where start is no later than period end and end is no earlier than period start. Creation descending selects one match without proration, and no match yields null.

**Conditions**

- The posting date, or today when none is given, must fall in an active fiscal year.

**Steps**

1. The period helper uses the posting date or today.
2. From cached active fiscal years without a company filter, ordered by descending start date, it takes the first year containing that day inclusively and shifts both boundaries back one year.
3. The separate amount reader calls this helper and returns one amount for the company and state where start is no later than period end and end is no earlier than period start.
4. Creation descending selects one match without proration, and no match yields null.

**Refused when**

- A date outside all active fiscal years raises a fiscal-year error identifying the date.

**Edge cases**

- The ISD distribution form replaces the recipient branch turnover with this result, so a missing record clears the value; it does so only when a party address and company are set.
- The fiscal year lookup is not restricted to the company.

**Formula**

The start and end are each the corresponding fiscal boundary minus one calendar year.

**Evidence** [turnover_record.py L56–62](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.py#L56-L62) `get_relevant_period`; [turnover_record.py L65–75](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.py#L65-L75) `get_turnover_amount`; [utils.py L66–96](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L66-L96) `<module>`; [utils.py L99–170](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/utils.py#L99-L170) `<module>`; [database.py L543–555](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L543-L555) `<module>`; [database.py L590–619](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L590-L619) `<module>`; [database.py L687–701](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L687-L701) `<module>`; [query.py L279–303](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L279-L303) `<module>`; [query.py L1473–1491](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1473-L1491) `<module>`; [isd.py L343–348](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L343-L348) `_resolve_recipient_branch_turnover`

**Tests cited** `TestTurnoverRecord.test_relevant_period_is_the_preceding_financial_year`, `TestTurnoverRecord.test_lookup_resolves_a_record_filed_for_part_of_the_relevant_period`, `TestTurnoverRecord.test_each_company_keeps_its_own_turnover_for_a_state`

**Audit** round 1 (before the re-read): inaccurate, then corrected

---

<a id="i-einv-ewb-141"></a>

### I-EINV-EWB-141 · Turnover upsert

`state` · trigger `called-by:_upsert_turnover_records (queued after ISD bulk invoice creation) and the turnover backfill patch` · applies to Turnover Record · India-specific · confidence high

For the prior fiscal period, a supplied GSTIN replaces the given state with the state of its first two digits, and the amount is converted and rounded to the field precision. If a record of the same company and state overlaps the period, only its amount is changed and saved. Otherwise a new record is inserted. Both writes bypass permissions but run the record validations. A failed write, including a negative amount or a missing state, is logged and swallowed, leaving the old figure.

**Conditions**

- A turnover record upsert is requested.

**Steps**

1. Derive the relevant period.
2. Override the state from the GSTIN when given.
3. Convert and round the amount.
4. Update the overlapping record, else insert.
5. Log any write failure.

**Refused when**

- A negative amount is refused by the field rule and only logged.
- Other write failures are logged with company, period, state and GSTIN and are not raised.
- Period, rounding and lookup errors happen before the handler and propagate.

**Edge cases**

- An update leaves the stored GSTIN and dates as they are, so another registration in the same state overwrites the amount.
- The bulk distribution queues one upsert for every row with non-zero turnover, even when that row invoice failed to save.

**Porting notes**

- Selection and insertion have no explicit lock.

**Formula**

Stored turnover is the converted signed amount rounded at the amount field precision.

**Evidence** [turnover_record.py L78–116](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.py#L78-L116) `upsert_turnover_record`; [turnover_record.py L56–62](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.py#L56-L62) `get_relevant_period`; [__init__.py L69–76](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L69-L76) `<module>`; [data.py L1123–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1163) `<module>`; [database.py L543–555](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L543-L555) `<module>`; [database.py L590–619](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L590-L619) `<module>`; [database.py L687–701](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L687-L701) `<module>`; [query.py L279–303](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L279-L303) `<module>`; [query.py L1473–1491](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1473-L1491) `<module>`; [document.py L1134–1139](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1134-L1139) `Document._validate_non_negative`; [isd.py L575–582](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L575-L582) `_upsert_turnover_records`; [isd.py L502–524](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L502-L524) `<module>`; [turnover_record.json L36–43](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.json#L36-L43) `<module>`

**Tests cited** `TestTurnoverRecord.test_upsert_updates_the_overlapping_record`, `TestTurnoverRecord.test_record_validations`

---

<a id="i-einv-ewb-142"></a>

### I-EINV-EWB-142 · Sales turnover backfill

`calculation` · trigger `called-by:get_turnover_by_gstin in the turnover backfill patch` · applies to Turnover Record · India-specific · confidence high

Missing GSTIN returns zero. Otherwise the query joins submitted in-scope Sales Invoices to their items, with optional original invoice and refund totals grouped by parent. It requires the company GSTIN and applies company and each inclusive posting date bound only when supplied. It orders by posting date, invoice name and item code descending without a limit. The outer sum uses all signed item taxable values, including returns, without refund subtraction or currency conversion. It converts the sum to float without additional rounding, returning zero for a null sum.

**Conditions**

- Otherwise the query joins submitted in-scope Sales Invoices to their items, with optional original invoice and refund totals grouped by parent.
- It requires the company GSTIN and applies company and each inclusive posting date bound only when supplied.
- It orders by posting date, invoice name and item code descending without a limit.
- The outer sum uses all signed item taxable values, including returns, without refund subtraction or currency conversion.
- It converts the sum to float without additional rounding, returning zero for a null sum.

**Edge cases**

- No GST treatment filter is applied, so nil-rated, exempt, non-GST and export lines all count.
- Credit notes reduce the sum through their negative values.
- The patch records a figure only when the sum is non-zero.

**Formula**

Turnover is the sum of signed item taxable values in the filtered base query.

**Evidence** [turnover_record.py L119–132](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.py#L119-L132) `get_turnover_from_sales_invoices`; [gstr_1_data.py L81–116](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L81-L116) `<module>`; [gstr_1_data.py L139–177](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L139-L177) `<module>`; [gstr_1_data.py L117–138](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L117-L138) `<module>`; [gstr_1_data.py L179–188](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L179-L188) `<module>`; [data.py L1123–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1163) `<module>`; [create_turnover_records_for_isd_recipients.py L38–40](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/v15/create_turnover_records_for_isd_recipients.py#L38-L40) `get_turnover_by_gstin`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-einv-ewb-143"></a>

### I-EINV-EWB-143 · Open log reference

`automation` · trigger `client` · applies to e-Invoice Log, e-Waybill Log · India-specific · confidence high

Both lists hide the name column and offer navigation only for rows with `reference_name`. The action opens the form identified by `reference_doctype` and `reference_name`.

**Conditions**

- The row has a `reference_name`.

**Evidence** [e_invoice_log_list.js L4–24](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_invoice_log/e_invoice_log_list.js#L4-L24) `<module>`; [e_waybill_log_list.js L4–24](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log_list.js#L4-L24) `<module>`

---

<a id="i-einv-ewb-144"></a>

### I-EINV-EWB-144 · Refresh log button

`automation` · trigger `client` · applies to e-Waybill Log · India-specific · confidence high

On refresh the form offers a server fetch by log name. It freezes the interface during retrieval, then refreshes the form and displays success on callback.

**Evidence** [e_waybill_log.js L4–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_waybill_log/e_waybill_log.js#L4-L19) `<module>`

---

<a id="i-einv-ewb-145"></a>

### I-EINV-EWB-145 · Confirm item overwrite

`automation` · trigger `client` · applies to GST HSN Code · India-specific · confidence high

Only saved classifications offer bulk tax updates. The browser asks for confirmation of replacement across matching items before sending the current taxes and record name. A truthy response triggers a scheduling notice.

**Conditions**

- The classification record is already saved and the user confirms the prompt.

**Steps**

1. Ask for confirmation.
2. Send the current taxes and record name to the server method.
3. Show the scheduling notice when the response is truthy.

**Evidence** [gst_hsn_code.js L4–30](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_hsn_code/gst_hsn_code.js#L4-L30) `<module>`

---

<a id="i-einv-ewb-146"></a>

### I-EINV-EWB-146 · Account and credential selectors

`defaulting` · trigger `client` · applies to GST Settings · India-specific · confidence high

Setup limits account and credential companies to India and queries registration by credential company. The five account selectors allow only non-group Tax accounts belonging to the row company. The server checks access to the company and returns all distinct populated registrations on linked addresses, including ISD, with no explicit ordering or limit. It prepends a populated company default only if missing from that list. Without a company the query helper shows a yellow selection prompt and supplies no query. The account fields cover central, state, integrated, cess and non-ad-valorem cess accounts. For the address lookup, the default order is newest creation first. PostgreSQL omits that order for a distinct result.

**Conditions**

- The five account selectors allow only non-group Tax accounts belonging to the row company.
- The registration query needs a selected company and permission to read it.

**Refused when**

- A failed company permission check stops the lookup with a permission error.

**Evidence** [gst_settings.js L16–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.js#L16-L34) `<module>`; [gst_settings.js L68–79](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.js#L68-L79) `<module>`; [utils.js L135–156](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L135-L156) `<module>`; [__init__.py L236–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L236-L269) `<module>`; [__init__.py L1402–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1402-L1429) `<module>`; [qb_query.py L26–47](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L26-L47) `<module>`; [qb_query.py L156–181](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L156-L181) `<module>`; [qb_query.py L194–213](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L194-L213) `<module>`; [query.py L342–345](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L342-L345) `<module>`; [query.py L358–371](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L358-L371) `<module>`; [query.py L1336–1369](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1336-L1369) `<module>`; [address.json L241–242](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.json#L241-L242) `<module>`; [utils.py L114–132](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/utils.py#L114-L132) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-einv-ewb-147"></a>

### I-EINV-EWB-147 · Dependent form controls

`defaulting` · trigger `client` · applies to GST Settings · India-specific · confidence high

Refresh loads state options from boot and explains the selected nil or exempt treatment, clearing unknown descriptions. Treatment changes also refresh the explanation. Enabling print attachment turns on fetching if off and enabling automatic reconciliation turns on retained login if off. Saving merges the document into current browser settings. The state choices apply to the intrastate threshold grid. The descriptions distinguish skipping wholly non-taxable invoices while reporting mixed non-taxable lines as other charges, always using other charges at zero taxable amount, and treating those values as taxable with a warning about zero-rated return data. Turning off either controlling switch leaves its dependent choice alone.

**Conditions**

- Enabling print attachment turns on fetching if off and enabling automatic reconciliation turns on retained login if off.

**Evidence** [gst_settings.js L35–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.js#L35-L48) `<module>`; [gst_settings.js L54–66](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.js#L54-L66) `<module>`; [gst_settings.js L4–14](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.js#L4-L14) `<module>`; [gst_settings.js L151–154](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.js#L151-L154) `<module>`

---

<a id="i-einv-ewb-148"></a>

### I-EINV-EWB-148 · Account offer

`automation` · trigger `client` · applies to GST Settings · India-specific · confidence high

Only `can_show_promo` displays the blue account-page link on load. Dismissing it calls the promotion dismissal endpoint.

**Conditions**

- The form load data carries `can_show_promo`.

**Evidence** [gst_settings.js L81–95](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.js#L81-L95) `<module>`; [gst_settings.js L35–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.js#L35-L35) `<module>`

---

<a id="i-einv-ewb-149"></a>

### I-EINV-EWB-149 · Address repair control

`automation` · trigger `client` · applies to GST Settings · India-specific · confidence high

Refresh offers category repair only with write access, the missing-category flag, active API and `autofill_party_info`. A confirmation launches the server job. The address link opens the list filtered to unset category. The access check uses current browser settings and requires the API switch plus a secret or boot configuration flag. Write permission is tested at level zero. The dialog closes on success.

**Conditions**

- The user has write permission on GST Settings, the load data reports addresses without a category, the API is enabled with a secret or boot flag, and `autofill_party_info` is on.

**Steps**

1. Show the repair button.
2. On click, show a confirmation whose action queues the server job and closes on success.
3. On the address link, open the Address list filtered to an unset category.

**Settings**

- GST Settings `enable_api` and `autofill_party_info` must be on for the button to appear.

**Porting notes**

- Each use of the button attaches another document-wide click handler for the address link.

**Evidence** [gst_settings.js L97–130](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.js#L97-L130) `<module>`; [gst_settings.js L36–40](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.js#L36-L40) `<module>`; [utils.js L378–385](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L378-L385) `<module>`

---

<a id="i-einv-ewb-150"></a>

### I-EINV-EWB-150 · Synchronize waybill switches

`defaulting` · trigger `client` · applies to GST Settings · India-specific · confidence high

Changes to `enable_e_invoice`, `auto_generate_e_invoice` or `generate_e_waybill_with_e_invoice` do nothing while invoicing is off. Otherwise `auto_generate_e_waybill` takes the conjunction of automatic invoicing and combined generation and `auto_cancel_e_waybill` copies `auto_cancel_e_invoice`. Separate changes to invoice cancellation or its reason always copy the corresponding waybill value.

**Conditions**

- Changes to the three invoicing switches take effect only while `enable_e_invoice` is on. Changes to invoice cancellation or its reason are copied unconditionally.

**Settings**

- GST Settings `auto_generate_e_waybill`, `auto_cancel_e_waybill` and `reason_for_e_waybill_cancellation` are overwritten from their invoice counterparts.

**Edge cases**

- Turning e-invoicing off leaves the waybill switches at their last values.

**Evidence** [gst_settings.js L49–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.js#L49-L53) `<module>`; [gst_settings.js L132–149](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.js#L132-L149) `<module>`

---

<a id="i-einv-ewb-151"></a>

### I-EINV-EWB-151 · Registration controls

`permission` · trigger `client` · applies to GSTIN · India-specific · confidence high

Refresh disables form editing but exposes separate document calls for registration and transporter status refresh.

**Evidence** [gstin.js L4–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstin/gstin.js#L4-L16) `<module>`

---

<a id="i-einv-ewb-152"></a>

### I-EINV-EWB-152 · PAN controls

`permission` · trigger `client` · applies to PAN · India-specific · confidence high

Refresh disables editing on the PAN form. The browser does not install the inactive refresh button.

**Evidence** [pan.js L4–12](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/pan/pan.js#L4-L12) `<module>`

---

<a id="i-einv-ewb-153"></a>

### I-EINV-EWB-153 · New turnover form

`defaulting` · trigger `client` · applies to Turnover Record · India-specific · confidence high

Only a new record defaults the company from the user and both dates from today's fiscal year. An absent fiscal result leaves the date inputs undefined. The lookup uses the fiscal year from boot only after setup and only if today lies between its dates inclusive. There is no server fallback for today.

**Conditions**

- The record is new.
- A date default needs completed setup and a boot fiscal year containing today.

**Edge cases**

- An absent fiscal result leaves the date inputs undefined.

**Evidence** [turnover_record.js L4–14](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.js#L4-L14) `<module>`; [utils.js L546–580](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/public/js/utils.js#L546-L580) `<module>`

---

<a id="i-einv-ewb-154"></a>

### I-EINV-EWB-154 · Turnover selectors

`defaulting` · trigger `client` · applies to Turnover Record · India-specific · confidence high

Refresh populates states from boot and queries GSTIN options by company, using empty lists for missing state options or an empty server result. A company change reloads registrations and a GSTIN change assigns its derived state. The server checks access to the company and returns all distinct populated registrations on linked addresses, including ISD, with no explicit ordering or limit. It prepends a populated company default only if missing from that list. With no company the query helper warns and returns no query, so unpacking it can fail before the empty-list fallback. The state comes from the boot map keyed by the first two registration characters and is undefined for a missing, short or unmatched value. For the address lookup, the default order is newest creation first. PostgreSQL omits that order for a distinct result.

**Conditions**

- The registration query needs a selected company and permission to read it.

**Refused when**

- A failed company permission check stops the lookup with a permission error.
- An absent company produces a selection prompt and can cause a client lookup failure.

**Edge cases**

- An empty server result gives an empty option list.

**Evidence** [turnover_record.js L15–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.js#L15-L31) `<module>`; [utils.js L135–156](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L135-L156) `<module>`; [__init__.py L236–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L236-L269) `<module>`; [utils.js L371–376](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L371-L376) `<module>`; [__init__.py L1402–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1402-L1429) `<module>`; [qb_query.py L26–47](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L26-L47) `<module>`; [qb_query.py L156–181](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L156-L181) `<module>`; [qb_query.py L194–213](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L194-L213) `<module>`; [query.py L342–345](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L342-L345) `<module>`; [query.py L358–371](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L358-L371) `<module>`; [query.py L1336–1369](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1336-L1369) `<module>`; [address.json L241–242](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/contacts/doctype/address/address.json#L241-L242) `<module>`; [utils.py L114–132](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/utils.py#L114-L132) `<module>`

---

<a id="i-einv-ewb-155"></a>

### I-EINV-EWB-155 · Desk access to autofill

`permission` · trigger `api:india_compliance.gst_india.utils.gstin_info.get_gstin_info` · applies to GSTIN · India-specific · confidence high

The endpoint parses a serialized document context before checking the session user. Only users with Desk access can request GSTIN information, with error propagation enabled by default.

**Conditions**

- The session user has Desk access.

**Refused when**

- A user without Desk access receives a permission denial.

**Evidence** [gstin_info.py L51–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L51-L59) `get_gstin_info`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-einv-ewb-156"></a>

### I-EINV-EWB-156 · Autofill source order

`integration` · trigger `called-by:_get_gstin_info` · applies to GSTIN · India-specific · confidence high

The service validates a trimmed uppercase registration and returns an empty mapping for no input. It prefers an archived response. Only on a miss does the shared `gst_server_error` cache suppress retrieval. A live public lookup immediately queues a status update on the long queue with a formatted reply, without after-commit deferral. An archived hit queues no update. A reply for a registration the portal does not know is accepted and marked Invalid rather than raised.

**Conditions**

- The service validates a trimmed uppercase registration and returns an empty mapping for no input.
- Only on a miss does the shared `gst_server_error` cache suppress retrieval.
- The browser-facing endpoint parses a serialized document context and requires the session user to have Desk access before this service runs.

**Steps**

1. The service validates a trimmed uppercase registration and returns an empty mapping for no input.
2. It prefers an archived response.
3. Only on a miss does the shared `gst_server_error` cache suppress retrieval.
4. A live public lookup schedules a long registration update using the formatted response.
5. An archived hit returns without contacting the portal or queueing a status update.

**Refused when**

- A nonempty registration of length other than 15 fails before lookup.
- An invalid check digit prevents retrieval.
- A user without Desk access is refused with a permission error at the endpoint.

**Edge cases**

- The cached server failure returns an empty mapping even when the caller asked for errors.
- The public lookup is unsupported in sandbox mode and follows the chosen error policy.
- For the portal code FO8000 the reply carries the queried registration with status Invalid.

**Evidence** [gstin_info.py L62–79](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L62-L79) `_get_gstin_info`; [__init__.py L393–406](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L393-L406) `<module>`; [gstin_info.py L266–279](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L266-L279) `get_formatted_response_for_status`; [__init__.py L558–577](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L558-L577) `<module>`; [public.py L17–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/public.py#L17-L19) `PublicAPI.setup`; [public.py L45–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/public.py#L45-L60) `PublicAPI.is_ignored_error`; [gstin_info.py L51–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L51-L59) `get_gstin_info`

**Tests cited** `TestGstinInfo.test_get_gstin_info`

---

<a id="i-einv-ewb-157"></a>

### I-EINV-EWB-157 · Autofill failure cache

`state` · trigger `called-by:_get_gstin_info` · applies to GSTIN · India-specific · confidence high

A provider server failure caches `gst_server_error` for 60 seconds even in strict mode. With `throw_error` disabled the service logs the exception, removes the last message and returns an empty mapping.

**Conditions**

- A provider server failure caches `gst_server_error` for 60 seconds even in strict mode.
- With `throw_error` disabled the service logs the exception, removes the last message and returns an empty mapping.

**Refused when**

- With `throw_error` enabled the original lookup exception reaches the caller.

**Edge cases**

- With `throw_error` disabled the service logs the exception, removes the last message and returns an empty mapping.

**Evidence** [gstin_info.py L81–90](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L81-L90) `_get_gstin_info`

---

<a id="i-einv-ewb-158"></a>

### I-EINV-EWB-158 · Party identity

`defaulting` · trigger `called-by:_get_gstin_info` · applies to GSTIN · India-specific · confidence high

The display name uses a truthy trade name only for Proprietorship or Hindu Undivided Family, otherwise the legal name. Either choice is title-cased with an empty fallback, keeping SEZ, GST, CGST, SGST, IGST, CESS and HSN uppercase and preserving words ending in IDC in the all-capitals branch. Legal and trade fields retain raw text or empty strings. The result includes GSTIN, category and status. Only a truthy primary address creates the address list, with that address first and separately exposed as permanent, followed by any additional addresses. Without a primary address the additional ones are ignored.

**Conditions**

- The display name uses a truthy trade name only for Proprietorship or Hindu Undivided Family, otherwise the legal name.
- Either choice is title-cased with an empty fallback, keeping SEZ, GST, CGST, SGST, IGST, CESS and HSN uppercase and preserving words ending in IDC in the all-capitals branch.
- Only a truthy primary address creates the address list, with that address first and separately exposed as permanent.
- Without a primary address no address list is returned.

**Edge cases**

- Additional addresses are ignored when the primary address is absent.

**Evidence** [gstin_info.py L92–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L92-L111) `_get_gstin_info`; [gstin_info.py L41–42](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L41-L42) `<module>`; [__init__.py L973–989](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L973-L989) `<module>`; [__init__.py L13–13](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L13-L13) `<module>`

**Tests cited** `TestGstinInfo.test_get_gstin_info`, `TestGstinInfo.test_business_name_falls_back_to_legal_name`

---

<a id="i-einv-ewb-159"></a>

### I-EINV-EWB-159 · Category translation

`defaulting` · trigger `called-by:_get_gstin_info` · applies to GSTIN · India-specific · confidence high

Regular and Composition become Registered Regular and Registered Composition. Distributor, deductor and electronic commerce collector become Input Service Distributor, Tax Deductor and Tax Collector. Both SEZ forms map to SEZ, UN bodies and foreign diplomatic posts to UIN Holders, the nonresident online services or gaming category to Overseas and `URP` to Unregistered. An unknown dty gives an empty category.

**Steps**

1. Regular and Composition become Registered Regular and Registered Composition.
2. Distributor, deductor and electronic commerce collector become Input Service Distributor, Tax Deductor and Tax Collector.
3. Both SEZ forms map to SEZ, UN bodies and foreign diplomatic posts to UIN Holders, the nonresident online services or gaming category to Overseas and `URP` to Unregistered.
4. An unknown dty gives an empty category.

**Edge cases**

- An unknown dty gives an empty category.

**Evidence** [gstin_info.py L27–39](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L27-L39) `<module>`; [gstin_info.py L96–103](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L96-L103) `_get_gstin_info`

**Tests cited** `TestGstinInfo.test_tcs_gstin_info`, `TestGstinInfo.test_oidar_gstin_info`

---

<a id="i-einv-ewb-160"></a>

### I-EINV-EWB-160 · Archived party lookup

`integration` · trigger `called-by:get_archived_gstin_info` · applies to GSTIN · India-specific · confidence high

A zero or missing `archive_party_info_days` disables reuse. Otherwise the query takes one Completed Integration Request for the public commonapi search URL containing the GSTIN in request data and modified strictly after now minus that many days. It returns the decoded result. Empty output or invalid JSON counts as a miss. The framework selects by creation descending with a limit of one. It does not retry older matches on decoding failure.

**Conditions**

- Otherwise the query takes one Completed Integration Request for the public commonapi search URL containing the GSTIN in request data and modified strictly after now minus that many days.
- The framework selects by creation descending with a limit of one.

**Settings**

- GST Settings `archive_party_info_days` sets the rolling cutoff; its shipped default is 7 and zero disables reuse.

**Porting notes**

- The GSTIN is a substring match in the request data. Modification time filters results but does not rank them.

**Evidence** [gstin_info.py L114–144](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L114-L144) `get_archived_gstin_info`; [base.py L29–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L29-L29) `<module>`; [public.py L9–11](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/public.py#L9-L11) `<module>`; [database.py L543–555](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L543-L555) `<module>`; [database.py L590–619](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L590-L619) `<module>`; [database.py L687–701](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L687-L701) `<module>`; [query.py L279–303](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L279-L303) `<module>`; [query.py L1473–1491](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1473-L1491) `<module>`; [gst_settings.json L368–375](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L368-L375) `<module>`

---

<a id="i-einv-ewb-161"></a>

### I-EINV-EWB-161 · Address cleanup

`defaulting` · trigger `called-by:_get_address` · applies to GSTIN · India-specific · confidence high

The service strips whitespace and commas from dst, stcd, pncd, bno, flno, bnm, st, loc, city, `landMark` and locality in that order, clearing exact repeats among district, building name, street, location, city, landmark and locality. It joins nonempty title-cased building number, floor and building name on the first line and location and city on the second with comma-space separators. Street leads the second if the first is longer, otherwise it ends the first. District and state become title-cased city and state, pncd supplies postal code and country is India. An absent nested address starts as an empty mapping and each falsy part becomes an empty string. Cleanup mutates the supplied address mapping. Title casing preserves abbreviations as described in [I-EINV-EWB-158](/kb/rules/i-einv-ewb-2/#i-einv-ewb-158).

**Conditions**

- It joins nonempty title-cased building number, floor and building name on the first line and location and city on the second with comma-space separators.
- Street leads the second if the first is longer, otherwise it ends the first.

**Steps**

1. The service strips whitespace and commas from dst, stcd, pncd, bno, flno, bnm, st, loc, city, `landMark` and locality in that order, clearing exact repeats among district, building name, street, location, city, landmark and locality.
2. It joins nonempty title-cased building number, floor and building name on the first line and location and city on the second with comma-space separators.
3. Street leads the second if the first is longer, otherwise it ends the first.
4. District and state become title-cased city and state, pncd supplies postal code and country is India.

**Edge cases**

- Street leads the second if the first is longer, otherwise it ends the first.

**Evidence** [gstin_info.py L147–159](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L147-L159) `_get_address`; [gstin_info.py L162–191](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L162-L191) `_extract_address_lines`; [gstin_info.py L44–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L44-L47) `<module>`; [__init__.py L973–989](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L973-L989) `<module>`

**Tests cited** `TestGstinInfo.test_get_gstin_info`

---

<a id="i-einv-ewb-162"></a>

### I-EINV-EWB-162 · Fit optional address parts

`defaulting` · trigger `called-by:_extract_address_lines` · applies to GSTIN · India-specific · confidence high

The service splits existing lines and street at commas and compares trimmed parts without case. It tries title-cased landmark then locality, omitting known or empty parts. Each candidate goes before location and city only if the complete comma-separated second line fits its configured length or database string limit. Only accepted parts join the duplicate set. The field limit is converted to integer, falling back to the database limit on zero. Repeated parts within a single candidate can survive. The preexisting street and city text is never shortened here. Title casing preserves abbreviations as described in [I-EINV-EWB-158](/kb/rules/i-einv-ewb-2/#i-einv-ewb-158).

**Conditions**

- The service splits existing lines and street at commas and compares trimmed parts without case.
- Each candidate goes before location and city only if the complete comma-separated second line fits its configured length or database string limit.
- Only accepted parts join the duplicate set.

**Steps**

1. The service splits existing lines and street at commas and compares trimmed parts without case.
2. It tries title-cased landmark then locality, omitting known or empty parts.
3. Each candidate goes before location and city only if the complete comma-separated second line fits its configured length or database string limit.
4. Only accepted parts join the duplicate set.

**Edge cases**

- It tries title-cased landmark then locality, omitting known or empty parts.

**Evidence** [gstin_info.py L193–214](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L193-L214) `_extract_address_lines`; [gstin_info.py L180–191](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L180-L191) `_extract_address_lines`; [__init__.py L973–989](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L973-L989) `<module>`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

**Tests cited** `TestGstinInfo.test_get_gstin_info`

---

<a id="i-einv-ewb-163"></a>

### I-EINV-EWB-163 · Status provider selection

`integration` · trigger `called-by:fetch_gstin_status` · applies to GSTIN · India-specific · confidence high

GSTIN validation occurs outside service error handling. A cached server failure skips non-strict lookups. Strict requests by default, disabled invoicing or a missing GSTIN on the first combined credential select public lookup, which rejects sandbox, defaults missing names to empty and parses dates day first. Otherwise the service writes the credential registration on the context and returns the queried GSTIN, invoice status, block flag and registration and cancellation dates with no day-first preference. Both paths ignore date parsing errors. Strict service errors propagate, while non-strict errors log the trace and clear the last message, caching provider server errors for 60 seconds.

**Conditions**

- GSTIN validation occurs outside service error handling.
- Otherwise the service writes the credential registration on the context and returns the queried GSTIN, invoice status, block flag and registration and cancellation dates with no day-first preference.
- Strict service errors propagate, while non-strict errors log the trace and clear the last message, caching provider server errors for 60 seconds.

**Steps**

1. GSTIN validation occurs outside service error handling.
2. A cached server failure skips non-strict lookups.
3. Strict requests by default, disabled invoicing or a missing GSTIN on the first combined credential select public lookup, which rejects sandbox, defaults missing names to empty and parses dates day first.
4. Otherwise the service writes the credential registration on the context and returns the queried GSTIN, invoice status, block flag and registration and cancellation dates with no day-first preference.
5. Both paths ignore date parsing errors.
6. Strict service errors propagate, while non-strict errors log the trace and clear the last message, caching provider server errors for 60 seconds.

**Settings**

- GST Settings must enable invoicing and provide a combined credential registration for non-strict invoice lookup.

**Refused when**

- A supplied GSTIN of the wrong length fails before lookup.
- An incorrect check digit fails before lookup.
- Sandbox public lookup raises an unsupported-operation error subject to the selected error policy.
- Strict service failures propagate to the caller.

**Edge cases**

- The invoice portal client needs the API and the job scheduler enabled; a reply carrying a tolerated portal error code has no status or dates.
- The public lookup also needs the API enabled.

**Evidence** [gstin_info.py L217–250](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L217-L250) `fetch_gstin_status`; [gstin_info.py L266–279](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L266-L279) `get_formatted_response_for_status`; [gst_settings.py L163–181](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L163-L181) `GSTSettings.get_gstin_with_credentials`; [public.py L17–19](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/public.py#L17-L19) `PublicAPI.setup`; [__init__.py L393–406](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L393-L406) `<module>`; [__init__.py L558–577](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L558-L577) `<module>`; [gstin_info.py L252–263](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L252-L263) `fetch_gstin_status`; [__init__.py L920–940](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L920-L940) `<module>`; [e_invoice.py L59–61](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L59-L61) `EInvoiceAPI.setup`; [e_invoice.py L20–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L20-L35) `<module>`; [base.py L66–69](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/base.py#L66-L69) `BaseAPI.__init__`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="i-einv-ewb-164"></a>

### I-EINV-EWB-164 · Status failure policy

`integration` · trigger `called-by:fetch_gstin_status` · applies to GSTIN · India-specific · confidence high

Non-strict failures log a traceback and clear the last message. Only a provider server failure on that path caches `gst_server_error` for 60 seconds.

**Conditions**

- Only a provider server failure on that path caches `gst_server_error` for 60 seconds.
- Strict lookup failures propagate their original error immediately.

**Refused when**

- Strict lookup failures propagate their original error immediately.

**Evidence** [gstin_info.py L252–263](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L252-L263) `fetch_gstin_status`

---

<a id="i-einv-ewb-165"></a>

### I-EINV-EWB-165 · Transporter verification

`integration` · trigger `called-by:fetch_transporter_id_status` · applies to GSTIN · India-specific · confidence high

Disabled `enable_e_waybill` or no matching credential registration returns no result. Otherwise the service uses that company registration to fetch transporter details and maps truthy `transin` to Active and other replies to Invalid. Non-strict failures log a trace, clear the message and return nothing. It sets the context company GSTIN from the first combined row even if blank. Strict handling defaults on in this provider. The result is a mapping holding only the queried transporter identifier under `gstin` and the `transporter_id_status`.

**Conditions**

- Otherwise the service uses that company registration to fetch transporter details and maps truthy `transin` to Active and other replies to Invalid.
- Strict mode propagates the transporter request error.

**Steps**

1. Disabled `enable_e_waybill` or no matching credential registration returns no result.
2. Otherwise the service uses that company registration to fetch transporter details and maps truthy `transin` to Active and other replies to Invalid.
3. Non-strict failures log a trace, clear the message and return nothing.
4. Return the queried transporter identifier under `gstin` with `transporter_id_status`.

**Settings**

- GST Settings — Disabled `enable_e_waybill` or no matching credential registration returns no result.

**Refused when**

- Strict mode propagates the transporter request error.

**Edge cases**

- Disabled `enable_e_waybill` or no matching credential registration returns no result.
- Otherwise the service uses that company registration to fetch transporter details and maps truthy `transin` to Active and other replies to Invalid.
- When the portal answers that it could not retrieve details for the registration, the reply has no `transin` and is reported Invalid.
- Unlike the status lookup, this function neither reads nor sets the server error cache.

**Evidence** [gstin_info.py L282–319](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L282-L319) `fetch_transporter_id_status`; [gst_settings.py L163–181](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L163-L181) `GSTSettings.get_gstin_with_credentials`; [e_waybill.py L25–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L25-L35) `<module>`; [e_waybill.py L94–103](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_waybill.py#L94-L103) `EWaybillAPI.is_ignored_error`

**Tests cited** `TestGSTIN.test_validate_gst_transporter_id`

---

<a id="i-einv-ewb-166"></a>

### I-EINV-EWB-166 · Return filing status

`integration` · trigger `called-by:get_gstr_1_return_status` · applies to GSTIN · India-specific · confidence medium

The reader requests the financial year of the target period. It returns the first `GSTR1` entry matching `ret_prd` or Not Filed if no entry matches. The history lookup defaults to strict. An absent response or test skip leaves no iterable and can cause a failure before the fallback.

**Conditions**

- It returns the first `GSTR1` entry matching `ret_prd` or Not Filed if no entry matches.

**Edge cases**

- It returns the first `GSTR1` entry matching `ret_prd` or Not Filed if no entry matches.

**Porting notes**

- The reader expects an iterable even when the lookup can return nothing.

**Evidence** [gstin_info.py L343–351](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L343-L351) `get_gstr_1_return_status`; [gstin_info.py L354–354](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L354-L354) `<module>`; [gstin_info.py L355–376](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L355-L376) `update_gstr_returns_info`

**Tests cited** `TestGstinInfo.test_march_gstr_1_is_found_in_its_own_financial_year`

---

<a id="i-einv-ewb-167"></a>

### I-EINV-EWB-167 · Refresh public return history

`automation` · trigger `called-by:update_gstr_returns_info` · applies to GSTIN · India-specific · confidence high

The request-cached lookup skips tests and defaults to the preceding period's financial year. On a truthy public response it queues return-log processing after commit with company, GSTIN and EFiledlist defaulting to an empty list, then returns that list. Empty responses do nothing. Non-strict exceptions are logged and the last message cleared. Error propagation defaults on. The worker handles outward returns before summary returns under [I-EINV-EWB-432](/kb/rules/i-einv-ewb-4/#i-einv-ewb-432) and [I-EINV-EWB-433](/kb/rules/i-einv-ewb-4/#i-einv-ewb-433).

**Conditions**

- The code is not running tests.
- Return-log processing is queued only for a truthy public response.

**Steps**

1. Default the financial year to that of the preceding period.
2. Request the return history from the public API.
3. On failure rethrow in strict mode, otherwise log it and clear the last message.
4. Queue return-log processing after commit and return the filed list.

**Refused when**

- Strict mode rethrows a failed history request.

**Edge cases**

- An empty response does nothing.

**Evidence** [gstin_info.py L354–391](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L354-L391) `update_gstr_returns_info`; [gst_return_log.py L218–220](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L218-L220) `<module>`

**Tests cited** `TestGstinInfo.test_failed_returns_lookup_is_logged_once_per_request`

---

<a id="i-einv-ewb-168"></a>

### I-EINV-EWB-168 · Latest filed summary

`integration` · trigger `called-by:get_latest_3b_filed_period` · applies to GSTIN · India-specific · confidence high

The query limits GST Return Log to the supplied company and GSTIN, `GSTR3B` and Filed. It sorts descending by year followed by month extracted from `return_period` and returns a list containing at most the first period.

**Conditions**

- The filing is marked Filed for the requested company and registration.

**Edge cases**

- It sorts descending by year followed by month extracted from `return_period` and returns a list containing at most the first period.

**Evidence** [gstin_info.py L394–414](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L394-L414) `get_latest_3b_filed_period`

---

<a id="i-einv-ewb-169"></a>

### I-EINV-EWB-169 · Filing preference authority

`permission` · trigger `api:india_compliance.gst_india.utils.gstin_info.get_and_update_filing_preference` · applies to GSTIN · India-specific · confidence high

The OTP-aware endpoint requires GST Return Log access and checks read permission in the company resolved from a nonempty GSTIN. All requires company context. It caches the yearly `GSTR1API` request per request, updates yearly logs and returns the requested preference. Company resolution requires Company read permission and prefers a direct GSTIN match over a single address link without explicit ordering. A requested or invalid OTP returns the challenge response before log synchronization.

**Conditions**

- The OTP-aware endpoint requires GST Return Log access and checks read permission in the company resolved from a nonempty GSTIN.
- All requires company context.
- Missing company read access denies company data.
- Missing GST Return Log permission prevents lookup.

**Refused when**

- An unlinked registration reports that no company was found.
- Missing company read access denies company data.
- All without a company requires company context.
- Missing GST Return Log permission prevents lookup.
- Missing permission to read Company prevents registration resolution.

**Edge cases**

- It caches the yearly `GSTR1API` request per request, updates yearly logs and returns the requested preference.

**Evidence** [gstin_info.py L422–424](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L422-L424) `<module>`; [gstin_info.py L425–433](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L425-L433) `get_and_update_filing_preference`; [gstin_info.py L434–436](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L434-L436) `<module>`; [gstin_info.py L437–441](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L437-L441) `fetch_filing_preference`; [__init__.py L299–327](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L299-L327) `<module>`; [__init__.py L350–368](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L350-L368) `<module>`; [__init__.py L274–296](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L274-L296) `<module>`; [taxpayer_base.py L33–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L33-L48) `otp_handler`; [taxpayer_base.py L524–525](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L524-L525) `TaxpayerBaseAPI.fetch_filing_preference`

**Tests cited** `TestGstinPermission.test_decorator_honours_doctype_override`, `TestGstinPermission.test_all_sentinel_fails_closed_without_company`

---

<a id="i-einv-ewb-170"></a>

### I-EINV-EWB-170 · Synchronize filing preferences

`state` · trigger `called-by:create_or_update_logs_for_year` · applies to GSTIN · India-specific · confidence high

The updater preloads yearly log names and preferences. It skips absent preferences and unchanged rows, updates changed preferences while clearing `is_latest_data` and inserts missing rows with return type and period from the name and the registration. It then finds logs of this registration with no preference across `GSTR1` and `GSTR3B`, excluding period ALL, and bulk-updates each by name without changing modification times. The final patch skips an empty selection. It looks up each log using the fiscal year of its own period and writes even a null result.

**Conditions**

- A period whose quarter is absent from the response is skipped.
- A changed preference marks the log data as stale.

**Steps**

1. Preload the yearly log names with their preferences.
2. Skip periods without a preference and rows already holding it.
3. Update a changed preference and clear `is_latest_data`; insert a missing log with return type, period and registration only.
4. Fill logs with no preference for the registration, excluding period ALL, without changing modification times.

**Edge cases**

- Logs inserted here carry no company, and a later outward return sync that finds them updates filing details only, so the company stays blank.
- The backfill writes a null preference back when no quarter matches.

**Evidence** [gstin_info.py L444–490](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L444-L490) `create_or_update_logs_for_year`; [update_return_logs_with_filing_preference.py L10–31](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/patches/v15/update_return_logs_with_filing_preference.py#L10-L31) `<module>`; [gst_return_log.py L243–265](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_log/gst_return_log.py#L243-L265) `process_gstr_1_returns_info`

---

<a id="i-einv-ewb-171"></a>

### I-EINV-EWB-171 · Filing quarter

`calculation` · trigger `called-by:get_filing_preference` · applies to GSTIN · India-specific · confidence high

April through June form quarter one, July through September two, October through December three and January through March four. The first matching Q-prefixed quarter maps preference Q to Quarterly and anything else to Monthly. No match returns nothing. The month is converted from the initial two period characters with an integer fallback through floating point, using zero if conversion fails.

**Conditions**

- Only the first record with the corresponding quarter label determines the preference.

**Steps**

1. April through June form quarter one, July through September two, October through December three and January through March four.
2. The first matching Q-prefixed quarter maps preference Q to Quarterly and anything else to Monthly.
3. No match returns nothing.

**Refused when**

- A month outside 1 through 12 raises a range error.

**Edge cases**

- No match returns nothing.

**Formula**

The quarter is one plus the count of complete three-month intervals from April modulo a year.

**Evidence** [gstin_info.py L493–499](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L493-L499) `get_filing_preference`; [gstin_info.py L538–548](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L538-L548) `get_financial_quarter`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`

---

<a id="i-einv-ewb-172"></a>

### I-EINV-EWB-172 · Filing year

`calculation` · trigger `called-by:get_fy, get_previous_period_fy` · applies to GSTIN · India-specific · confidence high

The first two period characters give the month and the rest give the year. Before April the label joins the prior year to the current final two digits. Otherwise it joins the year to its last two digits incremented numerically without padding. Default lookup uses one month before now.

**Conditions**

- Before April the label joins the prior year to the current final two digits.
- Otherwise it joins the year to its last two digits incremented numerically without padding.
- Default lookup uses one month before now.

**Steps**

1. The first two period characters give the month and the rest give the year.
2. Before April the label joins the prior year to the current final two digits.
3. Otherwise it joins the year to its last two digits incremented numerically without padding.
4. Default lookup uses one month before now.

**Edge cases**

- Otherwise it joins the year to its last two digits incremented numerically without padding.

**Formula**

Start year equals period year minus one for months below 4 and period year otherwise.

**Evidence** [gstin_info.py L507–513](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L507-L513) `get_fy`; [gstin_info.py L516–519](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L516-L519) `get_previous_period_fy`

**Tests cited** `TestGstinInfo.test_march_gstr_1_is_found_in_its_own_financial_year`

---

<a id="i-einv-ewb-173"></a>

### I-EINV-EWB-173 · Annual log keys

`naming` · trigger `called-by:get_logs_for_year` · applies to GSTIN · India-specific · confidence high

The generator chooses the year before the period year for January through March, otherwise the period year. For `GSTR1` then `GSTR3B` it iterates January through December, assigning the next year to the first three months. It joins type, two-digit month plus full year and GSTIN with hyphens.

**Conditions**

- The generator chooses the year before the period year for January through March, otherwise the period year.
- For `GSTR1` then `GSTR3B` it iterates January through December, assigning the next year to the first three months.
- It joins type, two-digit month plus full year and GSTIN with hyphens.

**Edge cases**

- The generator chooses the year before the period year for January through March, otherwise the period year.

**Evidence** [gstin_info.py L522–535](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstin_info.py#L522-L535) `get_logs_for_year`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-einv-ewb-174"></a>

### I-EINV-EWB-174 · Bulk invoice launch

`automation` · trigger `api:india_compliance.gst_india.utils.e_invoice.enqueue_bulk_e_invoice_generation` · applies to Sales Invoice · India-specific · confidence high

Sales Invoice submit permission, active API access and `enable_e_invoice` are required. Only a string starting with an opening square bracket is parsed as a list. Otherwise the name becomes a singleton. The caller receives the job ID. Fewer than five names use the short queue and others use long with 240 seconds per name in either case.

**Conditions**

- The caller has submit permission on Sales Invoice.
- API access is enabled and `enable_e_invoice` is on.

**Steps**

1. Check permission and settings.
2. Parse the names.
3. Queue the job and return its ID.

**Settings**

- GST Settings `enable_e_invoice` and API access must be on.

**Refused when**

- Missing Sales Invoice submit permission denies scheduling.
- Disabled API or invoice access prompts activation.

**Edge cases**

- A name that does not start with an opening square bracket is treated as one document.

**Evidence** [e_invoice.py L99–119](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L99-L119) `enqueue_bulk_e_invoice_generation`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `<module>`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `<module>`

---

<a id="i-einv-ewb-175"></a>

### I-EINV-EWB-175 · Independent bulk attempts

`automation` · trigger `called-by:enqueue_bulk_e_invoice_generation, generate_pending_e_invoices` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

The bulk worker sets the bulk flag and runs strict generation for each name in turn, Sales Invoice by default. A portal server error is handled inside generation and does not count as a failure here. Any other error, including already-generated and not-applicable, is logged with its trace against the document and followed by a red alert request. Bulk mode suppresses the message and the direct form push. Each attempt is committed outside tests, so one failure does not stop the rest.

**Conditions**

- The worker has a list of document names.

**Steps**

1. Set the bulk flag.
2. Run generation for each name.
3. Log and report an escaping error.
4. Commit after each attempt.

**Edge cases**

- Each document is permission checked for submit inside generation, under the user of the job.

**Evidence** [e_invoice.py L122–138](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L122-L138) `generate_e_invoices`; [__init__.py L166–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L166-L192) `<module>`; [__init__.py L206–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L206-L233) `<module>`; [e_invoice.py L142–146](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L142-L146) `generate_e_invoice`; [__init__.py L166–186](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L166-L186) `run_or_report_failure`; [e_invoice.py L225–235](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L225-L235) `generate_e_invoice`

**Tests cited** `TestBulkGeneration.test_einvoice_bulk_all_succeed`, `TestBulkGeneration.test_einvoice_bulk_first_fails_second_succeeds`, `TestBulkGeneration.test_einvoice_bulk_all_fail`, `TestBulkGeneration.test_einvoice_bulk_gsp_error_continues`, `TestBulkGeneration.test_einvoice_bulk_runtime_error_continues`

---

<a id="i-einv-ewb-176"></a>

### I-EINV-EWB-176 · Invoice type gate

`validation` · trigger `called-by:generate_e_invoice, handle_duplicate_irn_error, cancel_e_invoice, mark_e_invoice_as_generated, mark_e_invoice_as_cancelled, EInvoiceData` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Only Sales Invoice and Purchase Invoice can enter electronic invoice actions. Type validation precedes document loading.

**Conditions**

- Only Sales Invoice and Purchase Invoice can enter electronic invoice actions.

**Refused when**

- Other types raise an inapplicability error naming the unsupported type.

**Evidence** [e_invoice.py L533–540](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L533-L540) `validate_e_invoice_doctype`; [e_invoice.py L10–10](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_invoice.py#L10-L10) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-einv-ewb-177"></a>

### I-EINV-EWB-177 · Start generation

`permission` · trigger `api:india_compliance.gst_india.utils.e_invoice.generate_e_invoice` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

The endpoint defaults to Sales Invoice and strict handling. After checking the type it loads with submit permission and runs load hooks. It checks for an existing IRN before the reporting deadline.

**Conditions**

- The document type is allowed for e-invoicing.
- The caller has submit permission.
- The document has no IRN.

**Refused when**

- Missing submit permission prevents access.
- An existing IRN raises an already-generated notice identifying the document.

**Evidence** [e_invoice.py L141–156](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L141-L156) `generate_e_invoice`; [__init__.py L79–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L79-L85) `<module>`

**Tests cited** `TestEInvoiceWorkflow.test_ui_manual_already_generated_raises`, `TestEInvoiceWorkflow.test_auto_gen_ui_already_generated_skips_with_warning`

---

<a id="i-einv-ewb-178"></a>

### I-EINV-EWB-178 · Reporting deadline

`validation` · trigger `api:india_compliance.gst_india.utils.e_invoice.generate_e_invoice; client (form Generate button); called-by:generate_e_invoices, auto_generate_e_invoice` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

When `e_invoice_reporting_time_limit_days` is non-zero, today must not be later than the posting date plus that many days, so the last day is still allowed. A sandbox Purchase Invoice alone is exempt. The refusal is a validation error inside the generation attempt, so the invoice status is also set to Failed.

**Conditions**

- The limit setting is non-zero.
- The document is not a Purchase Invoice in sandbox mode.

**Settings**

- GST Settings — With a nonzero `e_invoice_reporting_time_limit_days` the last permitted date is posting date plus the configured days, inclusive.

**Refused when**

- A later current date reports the exceeded reporting interval.

**Edge cases**

- Bulk, automatic and retry runs are subject to the same limit.
- An existing IRN is checked before the limit.

**Evidence** [e_invoice.py L158–167](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L158-L167) `generate_e_invoice`; [e_invoice_actions.js L66–78](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_invoice_actions.js#L66-L78) `add_e_invoice_generation_buttons`; [e_invoice.py L130–138](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L130-L138) `generate_e_invoices`; [e_invoice.py L723–730](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L723-L730) `auto_generate_e_invoice`; [e_invoice.py L247–251](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L247-L251) `generate_e_invoice`

**Tests cited** `TestPurchaseInvoiceEInvoice.test_sandbox_self_invoice_skips_reporting_time_limit`

---

<a id="i-einv-ewb-179"></a>

### I-EINV-EWB-179 · Generation dispatch

`integration` · trigger `api:india_compliance.gst_india.utils.e_invoice.generate_e_invoice; client (form Generate button); called-by:generate_e_invoices, auto_generate_e_invoice` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

After payload validation, the endpoint checks the invoice outage marker, ignored in non-test sandbox. A marked outage enters the server-error handler, requesting yellow feedback and requesting a version for Failed where supported, or Auto-Retry with the pending switch set when retries are enabled outside sandbox or in tests. With no outage, a pending web response plus a shared slow marker or a site call aged at least 5 and under 60 seconds queues generation after commit by document type and name with throwing disabled. It removes stale entries before counting, treats Redis errors in that probe as no slow call and alerts AJAX callers to the delay. It selects gst when configured, otherwise short. Without a busy portal it calls the invoice API immediately.

**Conditions**

- After payload validation, the endpoint checks the invoice outage marker, ignored in non-test sandbox.
- A marked outage enters the server-error handler, requesting yellow feedback and requesting a version for Failed where supported, or Auto-Retry with the pending switch set when retries are enabled outside sandbox or in tests.
- With no outage, a pending web response plus a shared slow marker or a site call aged at least 5 and under 60 seconds queues generation after commit by document type and name with throwing disabled.
- It removes stale entries before counting, treats Redis errors in that probe as no slow call and alerts AJAX callers to the delay.
- It selects gst when configured, otherwise short.
- Without a busy portal it calls the invoice API immediately.
- There must be a request outside after-response processing for the busy check to defer work.

**Steps**

1. After payload validation, the endpoint checks the invoice outage marker, ignored in non-test sandbox.
2. A marked outage enters the server-error handler, requesting yellow feedback and requesting a version for Failed where supported, or Auto-Retry with the pending switch set when retries are enabled outside sandbox or in tests.
3. With no outage, a pending web response plus a shared slow marker or a site call aged at least 5 and under 60 seconds queues generation after commit by document type and name with throwing disabled.
4. It removes stale entries before counting, treats Redis errors in that probe as no slow call and alerts AJAX callers to the delay.
5. It selects gst when configured, otherwise short.
6. Without a busy portal it calls the invoice API immediately.

**Settings**

- GST Settings `sandbox_mode` suppresses the outage check outside tests. The retry switch `enable_retry_einv_ewb_generation` permits pending retries.

**Refused when**

- An active outage signals a server failure, handled without rethrowing under [I-EINV-EWB-182](/kb/rules/i-einv-ewb-2/#i-einv-ewb-182).

**Porting notes**

- Version requests are subject to the framework guards in [I-EINV-EWB-444](/kb/rules/i-einv-ewb-4/#i-einv-ewb-444).

**Evidence** [e_invoice.py L169–186](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L169-L186) `generate_e_invoice`; [__init__.py L109–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L109-L140) `<module>`; [__init__.py L1380–1394](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1380-L1394) `<module>`; [__init__.py L1293–1299](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1293-L1299) `<module>`; [__init__.py L1286–1299](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1286-L1299) `<module>`; [__init__.py L1314–1328](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1314-L1328) `<module>`; [__init__.py L1341–1344](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1341-L1344) `<module>`; [__init__.py L1379–1394](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1379-L1394) `<module>`; [__init__.py L1397–1428](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1397-L1428) `<module>`; [__init__.py L1302–1311](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1302-L1311) `<module>`; [e_invoice.py L225–227](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L225-L227) `generate_e_invoice`; [__init__.py L166–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L166-L192) `<module>`; [__init__.py L206–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L206-L233) `<module>`; [__init__.py L1355–1357](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1355-L1357) `<module>`; [document.py L1932–1955](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1932-L1955) `<module>`; [e_invoice_actions.js L66–78](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_invoice_actions.js#L66-L78) `add_e_invoice_generation_buttons`; [e_invoice.py L130–138](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L130-L138) `generate_e_invoices`; [e_invoice.py L723–730](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L723-L730) `auto_generate_e_invoice`

**Tests cited** `TestPortalBusy.test_slow_inflight_call_is_busy`, `TestPortalBusy.test_worker_is_never_busy`, `TestPortalBusy.test_not_busy_once_the_response_is_out`, `TestPortalRouting.test_dedicated_queue_when_the_bench_has_one`, `TestRequestTimeout.test_slow_inflight_call_is_seen_before_it_returns`, `TestRequestTimeout.test_stale_inflight_entries_are_not_counted`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="i-einv-ewb-180"></a>

### I-EINV-EWB-180 · Duplicate dispatch

`integration` · trigger `api:india_compliance.gst_india.utils.e_invoice.generate_e_invoice; client (form Generate button); called-by:generate_e_invoices, auto_generate_e_invoice` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Only an initial `DUPIRN` result transfers control to duplicate recovery using its description, outgoing buyer registration, total invoice value and loaded document. This returns immediately instead of continuing through registration correction. The internal call supplies the actual document and omits the type argument, so the preliminary type check there defaults to Sales Invoice. Signed-data comparison uses the actual document type.

**Conditions**

- Only an initial `DUPIRN` result transfers control to duplicate recovery using its description, outgoing buyer registration, total invoice value and loaded document.

**Edge cases**

- Recovery returns at once instead of continuing to the registration correction.
- Errors raised during recovery, such as mismatched details, are handled like other validation errors of the attempt and set the status to Failed.
- A portal server error during recovery is handled like one during generation.

**Evidence** [e_invoice.py L188–198](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L188-L198) `generate_e_invoice`; [e_invoice.py L272–282](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L272-L282) `<module>`; [e_invoice.py L298–302](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L298-L302) `handle_duplicate_irn_error`; [e_invoice.py L329–330](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L329-L330) `handle_duplicate_irn_error`; [e_invoice_actions.js L66–78](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_invoice_actions.js#L66-L78) `add_e_invoice_generation_buttons`; [e_invoice.py L130–138](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L130-L138) `generate_e_invoices`; [e_invoice.py L723–730](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L723-L730) `auto_generate_e_invoice`; [e_invoice.py L247–251](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L247-L251) `generate_e_invoice`

**Tests cited** `TestEInvoice.test_e_invoice_for_duplicate_irn`, `TestPurchaseInvoiceEInvoice.test_duplicate_irn_for_purchase_invoice`

---

<a id="i-einv-ewb-181"></a>

### I-EINV-EWB-181 · Correct stale registration

`integration` · trigger `api:india_compliance.gst_india.utils.e_invoice.generate_e_invoice; client (form Generate button); called-by:generate_e_invoices, auto_generate_e_invoice` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

On 3001 the client synchronizes the submitted buyer GSTIN. On 3028 or 3029 it searches the error for two digits, five uppercase letters, four digits, one uppercase letter, one nonzero digit or uppercase letter, Z and an uppercase alphanumeric. Only `ACT` after synchronization leads to one repeat with unchanged data. The caller checks the first matching substring for the two search codes. It does not repeat the duplicate or synchronization branches after retry. The final result must have an IRN.

**Conditions**

- On 3001 the client synchronizes the submitted buyer GSTIN.
- On 3028 or 3029 it searches the error for two digits, five uppercase letters, four digits, one uppercase letter, one nonzero digit or uppercase letter, Z and an uppercase alphanumeric.
- Only `ACT` after synchronization leads to one repeat with unchanged data.
- A missing match reports the unidentifiable registration and available error.

**Steps**

1. On 3001 the client synchronizes the submitted buyer GSTIN.
2. On 3028 or 3029 it searches the error for two digits, five uppercase letters, four digits, one uppercase letter, one nonzero digit or uppercase letter, Z and an uppercase alphanumeric.
3. Only `ACT` after synchronization leads to one repeat with unchanged data.

**Refused when**

- A missing match reports the unidentifiable registration and available error.
- A status other than `ACT` reports the original generation error.
- A missing message can fail before the no-match diagnostic.
- A final reply without an IRN is refused as a failed generation.

**Edge cases**

- Only `ACT` after synchronization leads to one repeat with unchanged data.

**Evidence** [e_invoice.py L200–220](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L200-L220) `generate_e_invoice`; [__init__.py L1464–1464](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1464-L1464) `<module>`; [e_invoice.py L188–198](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L188-L198) `generate_e_invoice`; [e_invoice.py L220–223](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L220-L223) `generate_e_invoice`; [e_invoice_actions.js L66–78](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_invoice_actions.js#L66-L78) `add_e_invoice_generation_buttons`; [e_invoice.py L130–138](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L130-L138) `generate_e_invoices`; [e_invoice.py L723–730](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L723-L730) `auto_generate_e_invoice`; [e_invoice.py L145–146](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/nic/e_invoice.py#L145-L146) `EInvoiceAPI.sync_gstin_info`

**Tests cited** `TestEInvoice.test_generate_e_invoice_with_cancelled_shipping_gstin_enriched`, `TestEInvoice.test_generate_e_invoice_with_cancelled_shipping_gstin_standard`

---

<a id="i-einv-ewb-182"></a>

### I-EINV-EWB-182 · Generation result and outage

`state` · trigger `api:india_compliance.gst_india.utils.e_invoice.generate_e_invoice; client (form Generate button); called-by:generate_e_invoices, auto_generate_e_invoice` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

A successful IRN goes to persistence with the client's sandbox flag. Provider server exceptions return without rethrowing. With `enable_retry_einv_ewb_generation` on outside sandbox or in tests they set `is_retry_einv_ewb_generation_pending` without touching modification time and choose Auto-Retry. Otherwise they choose Failed. Where the status field exists the handler writes it and requests versioning. A yellow notice indicates automatic retry or manual retry later. The handler removes a final exception-marked message first. The title distinguishes exact gateway timeout and provider server classes, with no mapped title for other subclasses. Retry feedback specifies five-minute intervals. Ordinary success logging follows the exception handlers, so a failure there does not enter their status rollback.

**Conditions**

- A successful IRN goes to persistence with the client's sandbox flag.
- Provider server exceptions return without rethrowing.
- With `enable_retry_einv_ewb_generation` on outside sandbox or in tests they set `is_retry_einv_ewb_generation_pending` without touching modification time and choose Auto-Retry.
- Otherwise they choose Failed.
- Where the status field exists the handler writes it and requests versioning.

**Steps**

1. A successful IRN goes to persistence with the client's sandbox flag.
2. Provider server exceptions return without rethrowing.
3. With `enable_retry_einv_ewb_generation` on outside sandbox or in tests they set `is_retry_einv_ewb_generation_pending` without touching modification time and choose Auto-Retry.
4. Otherwise they choose Failed.
5. Where the status field exists the handler writes it and requests versioning.
6. A yellow notice indicates automatic retry or manual retry later.

**Settings**

- GST Settings — With `enable_retry_einv_ewb_generation` on outside sandbox or in tests they set `is_retry_einv_ewb_generation_pending` without touching modification time and choose Auto-Retry.

**Refused when**

- A result without Irn raises generation failure before persistence.
- Unexpected failures in the protected request set Failed where supported and propagate.

**Edge cases**

- A successful IRN goes to persistence with the client's sandbox flag.
- With `enable_retry_einv_ewb_generation` on outside sandbox or in tests they set `is_retry_einv_ewb_generation_pending` without touching modification time and choose Auto-Retry.
- Otherwise they choose Failed.

**Porting notes**

- Version requests are subject to the framework guards in [I-EINV-EWB-444](/kb/rules/i-einv-ewb-4/#i-einv-ewb-444).

**Evidence** [e_invoice.py L222–227](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L222-L227) `generate_e_invoice`; [e_invoice.py L269–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L269-L269) `generate_e_invoice`; [__init__.py L1397–1428](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1397-L1428) `<module>`; [e_invoice.py L265–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L265-L269) `generate_e_invoice`; [exceptions.py L1–15](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/exceptions.py#L1-L15) `<module>`; [document.py L1932–1955](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1932-L1955) `<module>`; [e_invoice_actions.js L66–78](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_invoice_actions.js#L66-L78) `add_e_invoice_generation_buttons`; [e_invoice.py L130–138](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L130-L138) `generate_e_invoices`; [e_invoice.py L723–730](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L723-L730) `auto_generate_e_invoice`

**Tests cited** `TestPurchaseInvoiceEInvoice.test_server_down_retries_purchase_invoice`, `TestEInvoiceWorkflow.test_ui_manual_gsp_server_error_never_raises`, `TestEInvoiceWorkflow.test_auto_gen_ui_gsp_error_shows_warning`, `TestEInvoiceWorkflow.test_auto_gen_server_gsp_error`, `TestServerErrorFeedback.test_sales_invoice_gets_status_and_retry_message`, `TestServerErrorFeedback.test_retry_disabled_fails_the_document`

---

<a id="i-einv-ewb-183"></a>

### I-EINV-EWB-183 · Duplicate and inapplicable attempts

`state` · trigger `api:india_compliance.gst_india.utils.e_invoice.generate_e_invoice; client (form Generate button); called-by:generate_e_invoices, auto_generate_e_invoice` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Already generated leaves status alone. Inapplicability rolls back outside tests, sets Not Applicable where supported and requests a version. Strict callers receive the original exception. Otherwise the last message is cleared and the user receives a duplicate warning or inapplicability notice. Rollback precedes the field check. An absent status field skips the write, version and helper commit. A write asks for update notification only while a web response is pending. Bulk mode suppresses individual messages. For supported fields the helper requests versioning even in tests, then commits only outside tests. The version guards are in [I-EINV-EWB-444](/kb/rules/i-einv-ewb-4/#i-einv-ewb-444).

**Conditions**

- Inapplicability rolls back outside tests, sets Not Applicable where supported and requests a version.
- Otherwise the last message is cleared and the user receives a duplicate warning or inapplicability notice.
- Strict duplicate attempts report the existing generation.
- Strict out-of-scope attempts report the applicability failure.
- Tests skip rollback and commit. A missing field prevents the status and version writes.

**Steps**

1. Already generated leaves status alone.
2. Inapplicability rolls back outside tests, sets Not Applicable where supported and requests a version.
3. Strict callers receive the original exception.
4. Otherwise the last message is cleared and the user receives a duplicate warning or inapplicability notice.

**Refused when**

- Strict duplicate attempts report the existing generation.
- Strict out-of-scope attempts report the applicability failure.

**Edge cases**

- Otherwise the last message is cleared and the user receives a duplicate warning or inapplicability notice.

**Evidence** [e_invoice.py L229–245](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L229-L245) `generate_e_invoice`; [__init__.py L1755–1775](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1755-L1775) `<module>`; [__init__.py L109–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L109-L111) `<module>`; [__init__.py L166–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L166-L192) `<module>`; [__init__.py L206–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L206-L233) `<module>`; [document.py L1932–1955](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1932-L1955) `<module>`; [__init__.py L189–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L189-L192) `<module>`; [e_invoice_actions.js L66–78](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_invoice_actions.js#L66-L78) `add_e_invoice_generation_buttons`; [e_invoice.py L130–138](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L130-L138) `generate_e_invoices`; [e_invoice.py L723–730](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L723-L730) `auto_generate_e_invoice`

**Tests cited** `TestEInvoiceWorkflow.test_ui_manual_already_generated_raises`, `TestEInvoiceWorkflow.test_ui_manual_not_applicable_raises`, `TestEInvoiceWorkflow.test_auto_gen_ui_already_generated_skips_with_warning`, `TestEInvoiceWorkflow.test_auto_gen_ui_not_applicable_skips_with_message`, `TestEInvoiceWorkflow.test_auto_gen_server_already_generated`, `TestEInvoiceWorkflow.test_auto_gen_server_not_applicable`

---

<a id="i-einv-ewb-184"></a>

### I-EINV-EWB-184 · Failed attempts

`state` · trigger `api:india_compliance.gst_india.utils.e_invoice.generate_e_invoice; client (form Generate button); called-by:generate_e_invoices, auto_generate_e_invoice` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Validation, missing mandatory data and unexpected errors roll back outside tests, set Failed where supported and request a version. Only non-strict validation and mandatory failures clear the last message and send a red repair and manual-generation notice. Rollback precedes the field check. An absent status field skips the write, version and helper commit. A write asks for update notification only while a web response is pending. Bulk mode suppresses individual messages. For supported fields the helper requests versioning even in tests, then commits only outside tests. The version guards are in [I-EINV-EWB-444](/kb/rules/i-einv-ewb-4/#i-einv-ewb-444).

**Conditions**

- Validation, missing mandatory data and unexpected errors roll back outside tests, set Failed where supported and request a version.
- Only non-strict validation and mandatory failures clear the last message and send a red repair and manual-generation notice.
- Strict validation and mandatory failures propagate the underlying detail.
- Tests skip rollback and commit. A missing field prevents the status and version writes.

**Refused when**

- Strict validation and mandatory failures propagate the underlying detail.
- Unexpected failures always propagate after the status write.

**Edge cases**

- Validation, missing mandatory data and unexpected errors roll back outside tests, set Failed where supported and request a version.

**Evidence** [e_invoice.py L247–267](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L247-L267) `generate_e_invoice`; [__init__.py L1755–1775](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1755-L1775) `<module>`; [__init__.py L109–111](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L109-L111) `<module>`; [__init__.py L166–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L166-L192) `<module>`; [__init__.py L206–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L206-L233) `<module>`; [document.py L1932–1955](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1932-L1955) `<module>`; [__init__.py L189–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L189-L192) `<module>`; [e_invoice_actions.js L66–78](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_invoice_actions.js#L66-L78) `add_e_invoice_generation_buttons`; [e_invoice.py L130–138](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L130-L138) `generate_e_invoices`; [e_invoice.py L723–730](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L723-L730) `auto_generate_e_invoice`

**Tests cited** `TestEInvoiceWorkflow.test_ui_manual_validation_error_raises`, `TestEInvoiceWorkflow.test_ui_manual_mandatory_error_raises`, `TestEInvoiceWorkflow.test_ui_manual_unhandled_exception_raises`, `TestEInvoiceWorkflow.test_auto_gen_ui_validation_error_shows_warning`, `TestEInvoiceWorkflow.test_auto_gen_ui_mandatory_error_shows_warning`, `TestEInvoiceWorkflow.test_auto_gen_ui_unhandled_exception_raises`

---

<a id="i-einv-ewb-185"></a>

### I-EINV-EWB-185 · Load duplicate evidence

`integration` · trigger `api:india_compliance.gst_india.utils.e_invoice.handle_duplicate_irn_error` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

The OTP-aware endpoint parses serialized IRN data and converts the current amount to float only in that branch. It wraps dictionary input, discards a truthy supplied document unless it is a real Document, validates type and loads with submit permission if necessary. The default NIC lookup uses the IRN. With `taxpayer_api` it uses taxpayer detail data falling back to error content. This float conversion strips commas and defaults malformed input to zero without rounding. OTP requests and invalid OTP exceptions return their attached replies.

**Conditions**

- The OTP-aware endpoint parses serialized IRN data and converts the current amount to float only in that branch.
- It wraps dictionary input, discards a truthy supplied document unless it is a real Document, validates type and loads with submit permission if necessary.
- With `taxpayer_api` it uses taxpayer detail data falling back to error content.
- The supplied document type must be Sales Invoice or Purchase Invoice.

**Steps**

1. A fresh load retrieves the document, checks the requested permission and then runs load hooks.
2. The OTP-aware endpoint parses serialized IRN data and converts the current amount to float only in that branch.
3. It wraps dictionary input, discards a truthy supplied document unless it is a real Document, validates type and loads with submit permission if necessary.
4. The default NIC lookup uses the IRN.
5. With `taxpayer_api` it uses taxpayer detail data falling back to error content.

**Refused when**

- A reload without submit permission fails.
- Any other type is refused as unsupported for electronic invoicing.

**Edge cases**

- The document type that is validated is the `doctype` argument, which defaults to Sales Invoice, even when a Document object is passed in; a passed Document is not reloaded or permission-checked.

**Evidence** [e_invoice.py L272–312](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L272-L312) `handle_duplicate_irn_error`; [data.py L1123–1163](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1123-L1163) `<module>`; [taxpayer_base.py L33–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/api_classes/taxpayer_base.py#L33-L48) `otp_handler`; [e_invoice.py L533–540](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L533-L540) `validate_e_invoice_doctype`; [e_invoice.py L10–10](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_invoice.py#L10-L10) `<module>`; [__init__.py L79–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L79-L85) `<module>`; [e_invoice.py L274–282](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L274-L282) `handle_duplicate_irn_error`

**Tests cited** `TestEInvoice.test_e_invoice_for_duplicate_irn`

---

<a id="i-einv-ewb-186"></a>

### I-EINV-EWB-186 · Duplicate recovery outcome

`integration` · trigger `api:india_compliance.gst_india.utils.e_invoice.handle_duplicate_irn_error; called-by:generate_e_invoice; client (continuation after error 2283)` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

When the IRN lookup returns error 2283 and `fetch_e_invoice_details_from_gst_portal` is on, nothing is written and the reply is returned with the original IRN data, buyer registration, amount, document identity and `taxpayer_api` turned on for a second call. Otherwise a returned signed invoice is compared with the current invoice. Any remaining error then makes the original IRN data replace the reply. A result without an IRN is refused, else it is recorded as generated with the client sandbox flag.

**Conditions**

- The fallback needs error 2283 and the portal fetch setting.

**Steps**

1. Return the continuation data for the fallback.
2. Compare the signed invoice when present.
3. Fall back to the original IRN data on an error reply.
4. Refuse a result without IRN.
5. Record the generation.

**Settings**

- GST Settings — On error 2283 with `fetch_e_invoice_details_from_gst_portal` enabled the endpoint returns the reply enriched with original IRN input, current registration and amount, document identity and `taxpayer_api` enabled for a subsequent call.

**Refused when**

- A missing IRN after the fallback reports failed generation.

**Edge cases**

- Only the form Generate button follows up the continuation; bulk, automatic and retry runs ignore it, leaving the IRN unlinked and the status unchanged.
- With the fallback data there is no signed invoice to compare, so registration and amount are not checked.

**Porting notes**

- An error reply can fall back to the submitted duplicate evidence without comparing a signed payload.

**Evidence** [e_invoice.py L313–338](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L313-L338) `handle_duplicate_irn_error`; [e_invoice.py L304–312](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L304-L312) `handle_duplicate_irn_error`; [e_invoice_actions.js L73–81](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_invoice_actions.js#L73-L81) `add_e_invoice_generation_buttons`

**Tests cited** `TestEInvoice.test_handle_duplicate_irn_response_standard_api`, `TestEInvoice.test_handle_duplicate_irn_response_enriched_api`

---

<a id="i-einv-ewb-187"></a>

### I-EINV-EWB-187 · Duplicate identity comparison

`validation` · trigger `called-by:handle_duplicate_irn_error` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

The duplicate check decodes the earlier signed invoice without verifying its signature and compares buyer GSTIN and total invoice value exactly with the current ones. A registration mismatch names the billing registration field of the doctype, `billing_address_gstin` on a sale and `company_gstin` on a self-invoice, and shows the earlier value. An amount mismatch shows the earlier amount formatted in the default currency. Any mismatch stops the link and names the earlier document number.

**Conditions**

- A signed invoice was returned for the IRN.

**Steps**

1. Decode the signed data.
2. Compare the registration and then the total.
3. Raise one message listing every difference.

**Refused when**

- Any mismatch is refused with the differences and advice to issue a new invoice and to cancel on the portal or correct the return.

**Evidence** [e_invoice.py L341–376](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L341-L376) `verify_e_invoice_details`; [e_invoice.py L341–351](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L341-L351) `verify_e_invoice_details`; [e_waybill.py L20–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L20-L32) `<module>`; [e_waybill.py L51–58](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L51-L58) `<module>`; [e_waybill.py L41–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L41-L49) `<module>`; [e_invoice.py L350–353](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L350-L353) `verify_e_invoice_details`

**Tests cited** `TestEInvoice.test_e_invoice_for_duplicate_irn`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-einv-ewb-188"></a>

### I-EINV-EWB-188 · Link invoice and log

`state` · trigger `called-by:log_and_process_e_invoice_generation` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

The processor writes the IRN and the status, taking a supplied `einvoice_status` or Generated, and requests a version before decoding. A signed invoice is decoded without signature verification and stored as JSON with four-space indentation, else the decoded field is written as empty. The log gets the IRN, document reference, acknowledgement number and time, signed invoice, QR code and the sandbox flag, which defaults to false. The time is parsed strictly without day-first preference and converted from Indian time to the system zone.

**Conditions**

- The caller has an invoice result.

**Steps**

1. Write IRN and status and request a version.
2. Decode the signed invoice when present.
3. Parse the acknowledgement time and write the log.

**Refused when**

- An unreadable acknowledgement time raises a parse error before the log is written.

**Edge cases**

- A missing time stays empty.
- An absent signed invoice writes an empty decoded field, which can replace earlier content on a reused log.
- When the system zone is Indian, only the zone information is dropped.

**Porting notes**

- Version requests are subject to the framework guards in [I-EINV-EWB-444](/kb/rules/i-einv-ewb-4/#i-einv-ewb-444).

**Evidence** [e_invoice.py L379–412](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L379-L412) `log_and_process_e_invoice_generation`; [__init__.py L920–940](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L920-L940) `<module>`; [__init__.py L6–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L6-L6) `<module>`; [document.py L1932–1955](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1932-L1955) `<module>`; [e_invoice.py L399–410](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L399-L410) `log_and_process_e_invoice_generation`

**Tests cited** `TestEInvoice.test_generate_e_invoice_with_goods_item`, `TestEInvoice.test_generate_e_invoice_with_service_item`, `TestEInvoice.test_credit_note_e_invoice_with_goods_item`, `TestEInvoice.test_debit_note_e_invoice_with_goods_item`, `TestPurchaseInvoiceEInvoice.test_rcm_domestic_e_invoice_workflow`, `TestEInvoice.test_mark_e_invoice_as_generated`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="i-einv-ewb-189"></a>

### I-EINV-EWB-189 · Combined success

`automation` · trigger `called-by:log_and_process_e_invoice_generation` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Only a returned `EwbNo` reloads the earlier image of the document and records the e-Waybill as generated through the IRN. In every case the processor then raises a green alert with the caller message or the default success text and returns the notifier result. Bulk mode suppresses the message, and delivery of the updated document follows [I-EINV-EWB-401](/kb/rules/i-einv-ewb-4/#i-einv-ewb-401).

**Steps**

1. Record the e-Waybill when its number is present.
2. Notify the user.

**Edge cases**

- Manual linking passes its own update message and never carries an e-Waybill number.

**Evidence** [e_invoice.py L414–420](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L414-L420) `log_and_process_e_invoice_generation`; [__init__.py L224–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L224-L233) `<module>`; [e_invoice.py L494–494](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L494-L494) `mark_e_invoice_as_generated`

**Tests cited** `TestEInvoice.test_generate_e_invoice_with_goods_item`

---

<a id="i-einv-ewb-190"></a>

### I-EINV-EWB-190 · Cancel invoice endpoint

`permission` · trigger `api:india_compliance.gst_india.utils.e_invoice.cancel_e_invoice; client (Cancel button, cancelled invoice headline and cancel dialog)` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

After type validation the endpoint loads the invoice with cancel access, parses the supplied values and invokes cancellation. Sales Invoice is the default type.

**Conditions**

- The doctype must be Sales Invoice or Purchase Invoice.
- The user needs cancel permission on the document.
- The form offers it only with an IRN whose acknowledgement is under one day old.

**Steps**

1. A fresh load retrieves the document, checks the requested permission and then runs load hooks.
2. After type validation the endpoint loads the invoice with cancel access, parses the supplied values and invokes cancellation.
3. Sales Invoice is the default type.

**Refused when**

- Cancel permission is required before any portal cancellation.
- Any other type is refused as unsupported for electronic invoicing.

**Edge cases**

- The server does not require a submitted or cancelled document status.
- The form dialog preselects the configured cancel reason or Data Entry Mistake and requires a remark.

**Evidence** [e_invoice.py L423–429](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L423-L429) `cancel_e_invoice`; [e_invoice.py L533–540](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L533-L540) `validate_e_invoice_doctype`; [e_invoice.py L10–10](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_invoice.py#L10-L10) `<module>`; [__init__.py L79–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L79-L85) `<module>`; [e_invoice_actions.js L103–106](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_invoice_actions.js#L103-L106) `can_cancel_irn`; [e_invoice_actions.js L278–295](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_invoice_actions.js#L278-L295) `get_cancel_e_invoice_dialog_fields`

**Tests cited** `TestEInvoice.test_cancel_e_invoice`

---

<a id="i-einv-ewb-191"></a>

### I-EINV-EWB-191 · Portal cancellation order

`integration` · trigger `called-by:cancel_e_invoice, auto_cancel_e_invoice` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

The IRN is first checked for cancellability. An attached e-Waybill is then cancelled on the portal, committed outside tests and the earlier document image reloaded. The IRN cancel request carries the IRN, the reason code and the remark, or the reason when no remark is given. The reasons Duplicate, Data Entry Mistake, Order Cancelled and Others map to codes 1, 2, 3 and 4.

**Conditions**

- The IRN passes the cancellation window check.

**Steps**

1. Check the window.
2. Cancel the e-Waybill and commit.
3. Send the IRN cancel request.
4. Record the cancellation.

**Refused when**

- A failed e-Waybill cancellation stops before the IRN request.
- A failed IRN request propagates and the invoice keeps its IRN.

**Edge cases**

- Automatic cancellation sends the configured reason and an empty remark, so the reason text is sent as remark.
- An unknown reason text fails the code lookup.

**Porting notes**

- The intermediate commit preserves a successful waybill cancellation if IRN cancellation fails.

**Evidence** [e_invoice.py L432–449](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L432-L449) `_cancel_e_invoice`; [e_invoice.py L1–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_invoice.py#L1-L6) `<module>`; [__init__.py L189–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L189-L192) `<module>`; [e_invoice.py L1288–1295](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1288-L1295) `auto_cancel_e_invoice`; [e_waybill.py L406–407](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L406-L407) `_cancel_e_waybill`

**Tests cited** `TestEInvoice.test_cancel_e_invoice`, `TestEInvoice.test_irn_cancel_failure_after_e_waybill_cancel_is_retryable`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-einv-ewb-192"></a>

### I-EINV-EWB-192 · Clear cancelled registration

`state` · trigger `called-by:_cancel_e_invoice, mark_e_invoice_as_cancelled` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

The log keyed by the old IRN receives cancellation flag, reason, remark falling back to reason and parsed `CancelDate` except error 9999 uses now. The processor writes the supplied status or Cancelled, clears `irn` to an empty string, requests versioning and sends a green alert. Date parsing is strict without a day-first preference, including manual input. Empty input yields null. The function returns the notifier result and bulk delivery follows [I-EINV-EWB-401](/kb/rules/i-einv-ewb-4/#i-einv-ewb-401).

**Steps**

1. Update the log keyed by the old IRN.
2. Write the status and clear the IRN.
3. Request a version and notify.

**Refused when**

- A malformed nonempty cancellation time fails parsing unless the already-cancelled code selects now.

**Edge cases**

- The log stores the reason label, not the numeric portal code.
- The status is the supplied one or Cancelled.
- An empty cancel date stays empty.

**Porting notes**

- Version requests are subject to the framework guards in [I-EINV-EWB-444](/kb/rules/i-einv-ewb-4/#i-einv-ewb-444).

**Evidence** [e_invoice.py L452–476](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L452-L476) `log_and_process_e_invoice_cancellation`; [__init__.py L920–940](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L920-L940) `<module>`; [__init__.py L6–6](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L6-L6) `<module>`; [e_invoice.py L505–515](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L505-L515) `mark_e_invoice_as_cancelled`; [__init__.py L224–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L224-L233) `<module>`; [document.py L1932–1955](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/document.py#L1932-L1955) `<module>`

**Tests cited** `TestEInvoice.test_cancel_e_invoice`, `TestEInvoice.test_mark_e_invoice_as_cancelled`

---

<a id="i-einv-ewb-193"></a>

### I-EINV-EWB-193 · Manual invoice link

`state` · trigger `api:india_compliance.gst_india.utils.e_invoice.mark_e_invoice_as_generated; client (Mark as Generated dialog)` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

With submit permission, the endpoint records an IRN obtained elsewhere from the entered IRN, acknowledgement number and date, with status Manually Generated. No portal call is made. No sandbox flag is passed, so the log stores false whatever the account mode, and there is no signed invoice or e-Waybill. The server checks neither the document status nor an existing IRN, so a later entry overwrites the earlier one.

**Conditions**

- The doctype must be Sales Invoice or Purchase Invoice.
- The user needs submit permission.

**Steps**

1. Load the document with submit permission.
2. Build the result from the entered values.
3. Run the normal generation recording.

**Refused when**

- Missing submit access prevents linking.
- Any other type is refused as unsupported for electronic invoicing.

**Edge cases**

- The form offers the action only on a submitted, eligible invoice without IRN, with all three fields mandatory.
- A later validation of a document holding an IRN sets its status to Not Applicable, see [I-EINV-EWB-201](/kb/rules/i-einv-ewb-2/#i-einv-ewb-201).

**Evidence** [e_invoice.py L479–494](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L479-L494) `mark_e_invoice_as_generated`; [e_invoice.py L533–540](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L533-L540) `validate_e_invoice_doctype`; [e_invoice.py L10–10](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_invoice.py#L10-L10) `<module>`; [__init__.py L79–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L79-L85) `<module>`; [e_invoice.py L379–379](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L379-L379) `log_and_process_e_invoice_generation`; [e_invoice.py L399–412](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L399-L412) `log_and_process_e_invoice_generation`; [e_invoice.py L479–479](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L479-L479) `<module>`; [e_invoice.py L480–494](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L480-L494) `mark_e_invoice_as_generated`; [e_invoice_actions.js L56–66](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_invoice_actions.js#L56-L66) `add_e_invoice_generation_buttons`; [e_invoice_actions.js L222–241](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_invoice_actions.js#L222-L241) `get_generated_e_invoice_dialog_fields`

**Tests cited** `TestEInvoice.test_mark_e_invoice_as_generated`

---

<a id="i-einv-ewb-194"></a>

### I-EINV-EWB-194 · Manual invoice cancellation

`state` · trigger `api:india_compliance.gst_india.utils.e_invoice.mark_e_invoice_as_cancelled; client (Mark as Cancelled dialog)` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

After type validation and a cancel-authorized load, only document status 2 proceeds. It parses `cancelled_on` and passes the values to cancellation processing with Manually Cancelled status. Other document states are unchanged.

**Conditions**

- The doctype must be Sales Invoice or Purchase Invoice.
- The user needs cancel permission.
- The document status must be cancelled (2).

**Steps**

1. Load with cancel permission.
2. Stop unless the document is cancelled.
3. Parse the entered reason, remark and time.
4. Record a cancellation with status Manually Cancelled.

**Refused when**

- Missing cancel access prevents the update.
- Any other type is refused as unsupported for electronic invoicing.

**Edge cases**

- Other states return without any message or change.
- The server does not check that an IRN is still linked; the form offers the action only with an IRN on a cancelled document.
- The dialog preselects Others with a remark that the invoice was removed from the return, and the current time.

**Evidence** [e_invoice.py L497–515](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L497-L515) `mark_e_invoice_as_cancelled`; [e_invoice.py L533–540](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L533-L540) `validate_e_invoice_doctype`; [e_invoice.py L10–10](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_invoice.py#L10-L10) `<module>`; [__init__.py L79–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L79-L85) `<module>`; [e_invoice_actions.js L14–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_invoice_actions.js#L14-L23) `<module>`; [e_invoice_actions.js L283–304](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/e_invoice_actions.js#L283-L304) `get_cancel_e_invoice_dialog_fields`

**Tests cited** `TestEInvoice.test_mark_e_invoice_as_cancelled`

---

<a id="i-einv-ewb-195"></a>

### I-EINV-EWB-195 · Invoice log upsert

`state` · trigger `called-by:log_e_invoice` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence medium

The logger consumes explicit name or defaults to the IRN. If the log is missing, the logger creates a new record and clears the lookup message. It applies the remaining fields, saves without permission checks and updates the document's `e_invoice_info` load metadata. It creates missing onload storage and merges fields into existing nonempty invoice information, preserving unrelated keys.

**Steps**

1. Take the given log name or the IRN.
2. Load the log or start a new one.
3. Apply the fields and save without permission checks.
4. Merge the fields into the document load data.

**Edge cases**

- The log is named after its IRN field. A cancellation passes the IRN only as the name, so when no log exists the new record has no IRN value and the save should fail on the required name after the portal call.

**Porting notes**

- The lookup and creation are separate operations.

**Open questions**

- The cancellation path with a missing log was traced through naming code but not run.

**Evidence** [e_invoice.py L518–530](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L518-L530) `log_e_invoice`; [__init__.py L96–106](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L96-L106) `<module>`; [naming.py L218–225](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/naming.py#L218-L225) `<module>`; [e_invoice_log.json L3–3](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/e_invoice_log/e_invoice_log.json#L3-L3) `<module>`

**Tests cited** `TestEInvoice.test_generate_e_invoice_with_goods_item`, `TestEInvoice.test_cancel_e_invoice`, `TestEInvoice.test_mark_e_invoice_as_cancelled`, `TestEInvoice.test_mark_e_invoice_as_generated`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-einv-ewb-196"></a>

### I-EINV-EWB-196 · Self-invoice party

`defaulting` · trigger `called-by:validate_e_invoice_applicability, validate_fields_and_set_status_for_e_invoice, EInvoiceData; mirrored in the client` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Only an in-scope Purchase Invoice subject to reverse charge with no supplier GSTIN is a self-invoice. Its party address is `supplier_address`. Sales use `customer_address`. Other purchases use `billing_address` in this helper.

**Conditions**

- Only an in-scope Purchase Invoice subject to reverse charge with no supplier GSTIN is a self-invoice.

**Steps**

1. Only an in-scope Purchase Invoice subject to reverse charge with no supplier GSTIN is a self-invoice.
2. Its party address is `supplier_address`.
3. Sales use `customer_address`.
4. Other purchases use `billing_address` in this helper.

**Edge cases**

- The browser version also requires e-invoicing to be enabled.
- The server rule has no start date condition.

**Porting notes**

- A comment dates the legal duty from 2027, but the code applies it on any posting date.

**Open questions**

- Whether self-invoice e-invoicing should be limited to documents from the legal effective date is not decided by this code.

**Evidence** [e_invoice.py L544–550](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L544-L550) `is_rcm_self_invoice`; [e_invoice.py L553–556](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L553-L556) `get_party_address_field`; [e_waybill.py L20–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L20-L32) `<module>`; [e_waybill.py L41–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L41-L49) `<module>`; [utils.js L392–398](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/utils.js#L392-L398) `is_rcm_self_invoice`

**Tests cited** `TestPurchaseInvoiceEInvoice.test_rcm_domestic_e_invoice_workflow`, `TestPurchaseInvoiceEInvoice.test_e_invoice_applicability_for_purchase_invoice`

---

<a id="i-einv-ewb-197"></a>

### I-EINV-EWB-197 · Initial applicability

`validation` · trigger `called-by:validate_fields_and_set_status_for_e_invoice (not throwing), EInvoiceData.validate_transaction (throwing)` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

An existing IRN ends evaluation first. Otherwise an out-of-scope transaction ends it next. With `throw` disabled either returns no affirmative result.

**Conditions**

- No IRN is stored yet.
- The transaction is within GST scope.

**Refused when**

- Strict mode identifies the already registered document.
- Strict mode reports the GST scope reason for exclusion.

**Edge cases**

- In non-strict mode both cases return no value.

**Evidence** [e_invoice.py L559–577](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L559-L577) `validate_e_invoice_applicability`; [e_invoice.py L560–562](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L560-L562) `validate_e_invoice_applicability._throw`

**Tests cited** `TestEInvoice.test_validate_e_invoice_applicability`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-einv-ewb-198"></a>

### I-EINV-EWB-198 · Party eligibility

`validation` · trigger `called-by:validate_e_invoice_applicability` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

A purchase requires reverse charge without supplier GSTIN and must be in scope. Other invoices require either 96-Other Countries or a billing GSTIN. The `enable_e_invoice` switch must then be active. Each failure stops evaluation silently in non-strict mode.

**Conditions**

- A purchase requires reverse charge without supplier GSTIN and must be in scope.
- Other invoices require either 96-Other Countries or a billing GSTIN.
- The `enable_e_invoice` switch must then be active.

**Settings**

- GST Settings — The `enable_e_invoice` switch must then be active.

**Refused when**

- An ineligible purchase is told the unregistered reverse-charge or imported-service requirement.
- A domestic sale lacking billing GSTIN is excluded as a consumer invoice.
- A disabled feature reports that invoicing is off.

**Evidence** [e_invoice.py L579–595](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L579-L595) `validate_e_invoice_applicability`; [e_invoice.py L544–550](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L544-L550) `is_rcm_self_invoice`

**Tests cited** `TestEInvoice.test_validate_e_invoice_applicability`, `TestPurchaseInvoiceEInvoice.test_e_invoice_applicability_for_purchase_invoice`

---

<a id="i-einv-ewb-199"></a>

### I-EINV-EWB-199 · Non-taxable exclusion

`validation` · trigger `called-by:validate_e_invoice_applicability` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Only Do Not Generate in `nil_exempt_e_invoice_treatment` requires at least one Taxable or Zero-Rated item. Other choices pass this stage even for entirely non-taxable lists.

**Conditions**

- Only Do Not Generate in `nil_exempt_e_invoice_treatment` requires at least one Taxable or Zero-Rated item.
- Other choices pass this stage even for entirely non-taxable lists.
- Strict mode reports that all items are non-taxable under the exclusion setting. Otherwise the check returns no approval.

**Settings**

- GST Settings — Only Do Not Generate in `nil_exempt_e_invoice_treatment` requires at least one Taxable or Zero-Rated item.

**Refused when**

- Strict mode reports that all items are non-taxable under the exclusion setting. Otherwise the check returns no approval.

**Edge cases**

- Only Do Not Generate in `nil_exempt_e_invoice_treatment` requires at least one Taxable or Zero-Rated item.

**Evidence** [e_invoice.py L597–606](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L597-L606) `validate_e_invoice_applicability`; [__init__.py L91–91](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L91-L91) `<module>`

**Tests cited** `TestEInvoice.test_do_not_generate_for_nil_only_invoice`, `TestEInvoice.test_generate_e_invoice_with_nil_exempted_item`, `TestEInvoice.test_request_data_for_nil_only_invoice_with_other_charges`, `TestEInvoice.test_request_data_for_nil_only_invoice_with_taxable_values`, `TestEInvoice.test_request_data_for_mixed_invoice_with_do_not_generate`

---

<a id="i-einv-ewb-200"></a>

### I-EINV-EWB-200 · Invoice date eligibility

`validation` · trigger `called-by:validate_e_invoice_applicability` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

A company-specific start date must resolve even for sandbox Purchase Invoice. That sandbox path then accepts any posting date. All other postings must be on or after the resolved start. Non-strict failure returns no approval. Selected-company mode requires a matching row. Purchases use the later of the resulting general or company date and the mandatory purchase date.

**Conditions**

- A company-specific start date must resolve even for sandbox Purchase Invoice.
- All other postings must be on or after the resolved start.
- An absent date reports company ineligibility.

**Refused when**

- An absent date reports company ineligibility.
- An earlier posting reports the earliest allowed date.

**Edge cases**

- A company-specific start date must resolve even for sandbox Purchase Invoice.
- That sandbox path then accepts any posting date.
- Non-strict failure returns no approval.

**Evidence** [e_invoice.py L608–624](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L608-L624) `validate_e_invoice_applicability`; [gst_settings.py L556–578](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L556-L578) `get_e_invoice_applicability_date`

**Tests cited** `TestEInvoice.test_validate_e_invoice_applicability`, `TestPurchaseInvoiceEInvoice.test_e_invoice_applicability_for_purchase_invoice`

---

<a id="i-einv-ewb-201"></a>

### I-EINV-EWB-201 · Validation status

`state` · trigger `validate; on_update_after_submit; before_cancel` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

The status helper runs from invoice validation, after the transaction check does not return false, and again for address edits after submit and during cancellation. A cancelled invoice with an IRN becomes Pending Cancellation and one without keeps its status. Otherwise a disabled `enable_e_invoice` or a failed non-strict eligibility check gives Not Applicable. An existing IRN fails that check, so a document that already holds an IRN and is validated again is set to Not Applicable.

**Conditions**

- The invoice validators skip the helper when the transaction check returns false.

**Steps**

1. Handle a cancelled document and stop.
2. Set Not Applicable when disabled or ineligible.
3. Otherwise run the checks in [I-EINV-EWB-202](/kb/rules/i-einv-ewb-2/#i-einv-ewb-202).

**Settings**

- GST Settings — Other records become Not Applicable when `enable_e_invoice` is off or non-strict eligibility fails.

**Refused when**

- A sales invoice marked both as return and debit note is rejected before the helper.
- An invalid sales invoice number is rejected before the helper.

**Edge cases**

- Purchase validation has no number check before the helper.
- The transaction check returns false for opening entries, for companies without document GSTIN that are foreign or Unregistered, and for ignored mandatory gaps.

**Evidence** [e_invoice.py L627–641](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L627-L641) `validate_fields_and_set_status_for_e_invoice`; [sales_invoice.py L62–70](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L62-L70) `<module>`; [purchase_invoice.py L68–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L68-L85) `<module>`; [transaction.py L195–202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L195-L202) `<module>`; [transaction.py L2032–2034](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2032-L2034) `<module>`; [transaction.py L1804–1849](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1804-L1849) `<module>`; [transaction.py L1707–1725](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L1707-L1725) `<module>`; [transaction.py L205–226](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L205-L226) `<module>`; [sales_invoice.py L62–84](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L62-L84) `<module>`; [e_invoice.py L628–632](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L628-L632) `validate_fields_and_set_status_for_e_invoice`; [e_invoice.py L564–570](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L564-L570) `validate_e_invoice_applicability`; [e_invoice.py L684–684](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L684-L684) `set_e_invoice_status_after_submit`; [e_invoice.py L698–699](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L698-L699) `before_invoice_cancel`

**Tests cited** `TestEInvoice.test_validate_e_invoice_applicability`, `TestPurchaseInvoiceEInvoice.test_e_invoice_applicability_for_purchase_invoice`, `TestPurchaseInvoiceEInvoice.test_rcm_domestic_credit_note`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-einv-ewb-202"></a>

### I-EINV-EWB-202 · Eligible save requirements

`validation` · trigger `validate; on_update_after_submit` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

On the eligible path a reverse-charge self-invoice first requires a valid document name under [I-EINV-EWB-217](/kb/rules/i-einv-ewb-2/#i-einv-ewb-217). Require the supplier address for that self-invoice or customer address for sales unless mandatory checks are ignored. The invoice still checks item codes under [I-EINV-EWB-438](/kb/rules/i-einv-ewb-4/#i-einv-ewb-438). For Overseas with supply place 96-Other Countries or any Overseas self-invoice, look up the party address country. India needs no code, otherwise require a nonempty uppercase country code of length two. Only a submitted document without IRN becomes Pending. Drafts receive no pending assignment.

**Conditions**

- The document is not cancelled, invoicing is enabled and applicability passed.
- Only submissions without an IRN receive Pending.

**Refused when**

- An invalid self-invoice number fails the length or character check.
- A missing required address identifies the field to supply.
- A missing foreign code prompts Country setup.
- A foreign code of the wrong length requires a two-character correction.
- A submitted invoice with missing or invalid item codes is refused.

**Evidence** [e_invoice.py L643–668](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L643-L668) `validate_fields_and_set_status_for_e_invoice`; [transaction.py L205–226](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L205-L226) `<module>`; [__init__.py L1529–1529](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1529-L1529) `<module>`; [e_invoice.py L544–550](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L544-L550) `is_rcm_self_invoice`; [e_invoice.py L553–556](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L553-L556) `get_party_address_field`; [e_waybill.py L20–32](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L20-L32) `<module>`; [e_waybill.py L41–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L41-L49) `<module>`; [e_invoice.py L627–641](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L627-L641) `validate_fields_and_set_status_for_e_invoice`; [__init__.py L604–609](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L604-L609) `<module>`; [__init__.py L1085–1116](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1085-L1116) `<module>`; [__init__.py L1245–1277](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1245-L1277) `<module>`; [__init__.py L1481–1483](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1481-L1483) `<module>`; [e_invoice.py L684–684](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L684-L684) `set_e_invoice_status_after_submit`

**Tests cited** `TestPurchaseInvoiceEInvoice.test_rcm_domestic_e_invoice_workflow`, `TestPurchaseInvoiceEInvoice.test_rcm_import_of_services`

---

<a id="i-einv-ewb-203"></a>

### I-EINV-EWB-203 · Reassess address edits

`state` · trigger `on_update_after_submit` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

The update hook skips ignored GST validation including opening entries, existing IRNs and Cancelled or Manually Cancelled status. It runs only on a customer or supplier address change or changed `place_of_supply`. It repeats save checks and writes the result directly, retaining Failed or Auto-Retry if the new result would be Pending. A change counts only for an existing field. Validation is ignored for opening entries or, absent a document company GSTIN, a non-Indian or Unregistered company.

**Conditions**

- GST validation applies and no IRN is stored.
- The status is not Cancelled or Manually Cancelled.
- The customer or supplier address, or the place of supply, changed.

**Steps**

1. Stop for ignored validation, an IRN or a cancelled e-Invoice status.
2. Stop unless an address field or the place of supply changed.
3. Run the save checks again.
4. Restore Failed or Auto-Retry when the result would be Pending.
5. Write the status directly.

**Refused when**

- The repeated checks can refuse the update for a missing party address, bad HSN codes, a bad self-invoice number or a missing country code.

**Edge cases**

- A result of Not Applicable replaces Failed or Auto-Retry.

**Evidence** [e_invoice.py L671–690](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L671-L690) `set_e_invoice_status_after_submit`; [transaction.py L2129–2132](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2129-L2132) `<module>`; [transaction.py L2032–2034](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L2032-L2034) `<module>`; [hooks.py L237–237](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L237-L237) `<module>`; [hooks.py L276–279](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L276-L279) `<module>`; [__init__.py L88–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L88-L93) `<module>`; [transaction.py L195–202](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L195-L202) `<module>`; [e_invoice.py L649–665](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L649-L665) `validate_fields_and_set_status_for_e_invoice`

**Tests cited** `TestEInvoice.test_invoice_update_after_submit`

---

<a id="i-einv-ewb-204"></a>

### I-EINV-EWB-204 · Cancellation preparation

`automation` · trigger `before_cancel` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Sales cancellation runs this sequence unconditionally and purchase cancellation requires an IRN or waybill. It runs load hooks, enforces invoice cancellation restrictions, dispatches eligible portal cancellation and then recomputes invoice status unless GST checks are ignored.

**Conditions**

- Sales cancellation runs this sequence unconditionally and purchase cancellation requires an IRN or waybill.
- It runs load hooks, enforces invoice cancellation restrictions, dispatches eligible portal cancellation and then recomputes invoice status unless GST checks are ignored.

**Evidence** [e_invoice.py L693–699](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L693-L699) `before_invoice_cancel`; [sales_invoice.py L144–145](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L144-L145) `<module>`; [purchase_invoice.py L97–101](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L97-L101) `<module>`

**Tests cited** `TestEInvoice.test_auto_cancel_e_invoice`

---

<a id="i-einv-ewb-205"></a>

### I-EINV-EWB-205 · Protect final invoices

`validation` · trigger `before_cancel` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

No IRN bypasses the restriction. Otherwise only an explicit false result from the non-strict cancellation check together with `restrict_cancel_if_e_invoice_final` blocks source cancellation. The check returns false for a missing acknowledgement or an acknowledgement more than one day old. At equality the check falls through and does not block cancellation.

**Conditions**

- Otherwise only an explicit false result from the non-strict cancellation check together with `restrict_cancel_if_e_invoice_final` blocks source cancellation.
- A linked IRN and an enabled restriction are both required. The check reads the timestamp from loaded invoice details.

**Steps**

1. No IRN bypasses the restriction.
2. Otherwise only an explicit false result from the non-strict cancellation check together with `restrict_cancel_if_e_invoice_final` blocks source cancellation.
3. The check returns false for a missing acknowledgement or an acknowledgement more than one day old.
4. At equality the check falls through and does not block cancellation.

**Settings**

- GST Settings — Otherwise only an explicit false result from the non-strict cancellation check together with `restrict_cancel_if_e_invoice_final` blocks source cancellation.

**Refused when**

- When restriction is enabled and the linked invoice has no acknowledgement time or is past its cancellation deadline, the user is told to issue a return.

**Edge cases**

- The acknowledgement time is read from load data that exists only with API access, e-invoicing on and a matching log, so with these off a linked IRN counts as not cancellable and the restriction blocks cancellation.
- With the restriction off the invoice can be cancelled whatever the age of the IRN.

**Evidence** [e_invoice.py L702–714](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L702-L714) `validate_cancellation_based_on_e_invoice`; [e_invoice.py L755–762](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L755-L762) `validate_if_e_invoice_can_be_cancelled`; [sales_invoice.py L50–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L50-L59) `onload`

**Tests cited** `TestEInvoice.test_cancellation_when_e_invoice_not_cancellable`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-einv-ewb-206"></a>

### I-EINV-EWB-206 · Defer portal cancellation

`automation` · trigger `before_cancel` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

On invoice cancellation require enabled API access with a settings or site secret. Either linked IRN with invoicing and its automatic cancellation enabled, or linked waybill with waybill features and its automatic cancellation enabled, must have the respective acknowledgement or creation timestamp no more than one day old, including equality. Register one combined action by type and name, only after commit. A rollback dispatches nothing. AJAX uses after-response processing unless the portal is busy under [I-EINV-EWB-179](/kb/rules/i-einv-ewb-2/#i-einv-ewb-179), otherwise the action queues on gst if configured or short. The wrapper logs failures against the document, requests a red alert and commits outside tests. Sales invokes this sequence before cancellation. Purchase requires at least one identifier. If either identifier qualifies, the worker reloads once and prefers invoice cancellation under [I-EINV-EWB-213](/kb/rules/i-einv-ewb-2/#i-einv-ewb-213).

**Conditions**

- Invoice cancellation passes the final-invoice restriction under [I-EINV-EWB-205](/kb/rules/i-einv-ewb-2/#i-einv-ewb-205).
- API access is enabled. At least one linked identifier satisfies both feature switches and its inclusive age test.
- Dispatch requires a successful commit. A busy portal or non-AJAX call selects the queue.
- The purchase hook also requires an IRN or waybill.

**Steps**

1. On invoice cancellation require enabled API access with a settings or site secret.
2. Either linked IRN with invoicing and its automatic cancellation enabled, or linked waybill with waybill features and its automatic cancellation enabled, must have the respective acknowledgement or creation timestamp no more than one day old, including equality.
3. Register one combined action by type and name, only after commit.
4. A rollback dispatches nothing.
5. AJAX uses after-response processing unless the portal is busy under [I-EINV-EWB-179](/kb/rules/i-einv-ewb-2/#i-einv-ewb-179), otherwise the action queues on gst if configured or short.
6. The wrapper logs failures against the document, requests a red alert and commits outside tests.

**Settings**

- API access needs `enable_api` and either `api_secret` or `ic_api_secret`. Each feature has its own enable and automatic cancellation switches.

**Evidence** [e_invoice.py L734–747](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L734-L747) `cancel_e_waybill_e_invoice`; [e_invoice.py L693–699](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L693-L699) `before_invoice_cancel`; [e_invoice.py L1271–1279](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1271-L1279) `can_auto_cancel_e_invoice`; [e_waybill.py L1993–2002](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1993-L2002) `can_auto_cancel_e_waybill`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `<module>`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `<module>`; [__init__.py L109–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L109-L140) `<module>`; [__init__.py L1286–1299](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1286-L1299) `<module>`; [__init__.py L1314–1328](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1314-L1328) `<module>`; [__init__.py L1341–1344](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1341-L1344) `<module>`; [__init__.py L1379–1394](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1379-L1394) `<module>`; [__init__.py L166–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L166-L192) `<module>`; [__init__.py L206–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L206-L233) `<module>`; [__init__.py L143–163](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L143-L163) `<module>`; [utils.py L220–239](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/utils.py#L220-L239) `<module>`; [sales_invoice.py L144–145](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L144-L145) `<module>`; [purchase_invoice.py L97–101](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L97-L101) `<module>`; [e_invoice.py L1255–1268](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1255-L1268) `auto_cancel_e_invoice_e_waybill`

**Tests cited** `TestEInvoice.test_auto_cancel_e_invoice`, `TestEWaybill.test_portal_cancel_is_deferred_to_after_commit`, `TestEWaybill.test_portal_cancel_is_enqueued_outside_the_desk`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="i-einv-ewb-207"></a>

### I-EINV-EWB-207 · Submission priority

`automation` · trigger `on_submit` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Both submit handlers require active API access. Sales also skips ignored GST checks and runs backdate and transaction validation first. Only `auto_generate_e_invoice` with Pending invoice status dispatches non-strict generation and returns true. Otherwise sales alone dispatches standalone waybill generation when `auto_generate_e_waybill` is enabled, waybill status is Pending and the invoice is neither debit note nor return.

**Conditions**

- Both submit handlers require active API access.
- Sales also skips ignored GST checks and runs backdate and transaction validation first.
- Only `auto_generate_e_invoice` with Pending invoice status dispatches non-strict generation and returns true.
- Otherwise sales alone dispatches standalone waybill generation when `auto_generate_e_waybill` is enabled, waybill status is Pending and the invoice is neither debit note nor return.

**Steps**

1. Both submit handlers require active API access.
2. Sales also skips ignored GST checks and runs backdate and transaction validation first.
3. Only `auto_generate_e_invoice` with Pending invoice status dispatches non-strict generation and returns true.
4. Otherwise sales alone dispatches standalone waybill generation when `auto_generate_e_waybill` is enabled, waybill status is Pending and the invoice is neither debit note nor return.

**Settings**

- GST Settings — Only `auto_generate_e_invoice` with Pending invoice status dispatches non-strict generation and returns true.
- GST Settings — Otherwise sales alone dispatches standalone waybill generation when `auto_generate_e_waybill` is enabled, waybill status is Pending and the invoice is neither debit note nor return.

**Edge cases**

- Sales also skips ignored GST checks and runs backdate and transaction validation first.
- Only `auto_generate_e_invoice` with Pending invoice status dispatches non-strict generation and returns true.
- Otherwise sales alone dispatches standalone waybill generation when `auto_generate_e_waybill` is enabled, waybill status is Pending and the invoice is neither debit note nor return.

**Evidence** [e_invoice.py L717–731](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L717-L731) `auto_generate_e_invoice`; [sales_invoice.py L115–141](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L115-L141) `<module>`; [purchase_invoice.py L91–94](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L91-L94) `<module>`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `<module>`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `<module>`

**Tests cited** `TestPurchaseInvoiceEInvoice.test_rcm_domestic_e_invoice_workflow`

---

<a id="i-einv-ewb-208"></a>

### I-EINV-EWB-208 · Commit and response boundary

`automation` · trigger `on_submit` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

An AJAX submit with a responsive portal registers the action after commit to run after the response, setting and finally clearing `in_after_response`. The framework executes that callback immediately without a request or in tests. Other submits enqueue after commit on gst when configured or short otherwise. Only queued AJAX actions alert the user about the delay. The wrapper logs an escaping exception with traceback and reference, reloads for error notification and commits in its finalizer outside tests.

**Conditions**

- An AJAX submit with a responsive portal registers the action after commit to run after the response, setting and finally clearing `in_after_response`.
- The framework executes that callback immediately without a request or in tests.
- Other submits enqueue after commit on gst when configured or short otherwise.
- Only queued AJAX actions alert the user about the delay.

**Steps**

1. An AJAX submit with a responsive portal registers the action after commit to run after the response, setting and finally clearing `in_after_response`.
2. The framework executes that callback immediately without a request or in tests.
3. Other submits enqueue after commit on gst when configured or short otherwise.
4. Only queued AJAX actions alert the user about the delay.

**Edge cases**

- Other submits enqueue after commit on gst when configured or short otherwise.

**Evidence** [e_invoice.py L717–731](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L717-L731) `auto_generate_e_invoice`; [__init__.py L122–163](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L122-L163) `<module>`; [__init__.py L1392–1394](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1392-L1394) `<module>`; [utils.py L220–239](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/utils.py#L220-L239) `<module>`; [__init__.py L109–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L109-L140) `<module>`; [__init__.py L1286–1299](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1286-L1299) `<module>`; [__init__.py L1314–1328](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1314-L1328) `<module>`; [__init__.py L1341–1344](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1341-L1344) `<module>`; [__init__.py L1379–1394](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1379-L1394) `<module>`; [__init__.py L166–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L166-L192) `<module>`; [__init__.py L206–233](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L206-L233) `<module>`

**Tests cited** `TestPortalRouting.test_desk_healthy_runs_after_response`, `TestPortalRouting.test_desk_slow_portal_goes_to_queue`, `TestPortalRouting.test_desk_slow_inflight_call_goes_to_queue`, `TestPortalRouting.test_outside_desk_goes_to_queue`, `TestPortalRouting.test_dedicated_queue_when_the_bench_has_one`, `TestPortalRouting.test_desk_user_is_told_it_was_queued`

---

<a id="i-einv-ewb-209"></a>

### I-EINV-EWB-209 · IRN cancellation window

`validation` · trigger `called-by:_cancel_e_invoice (strict), validate_cancellation_based_on_e_invoice (non-strict)` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

A linked IRN requires an acknowledgement timestamp from loaded invoice information. Exactly 24 hours remains eligible. Missing time or a later instant returns false in non-strict mode. Success falls through without a true value.

**Conditions**

- A linked IRN requires an acknowledgement timestamp from loaded invoice information.
- Missing time or a later instant returns false in non-strict mode.
- Success falls through without a true value.
- Missing IRN fails even in non-strict mode.
- Strict mode rejects missing or expired acknowledgement time with the cancellation window.

**Refused when**

- Missing IRN fails even in non-strict mode.
- Strict mode rejects missing or expired acknowledgement time with the cancellation window.

**Edge cases**

- Missing time or a later instant returns false in non-strict mode.

**Evidence** [e_invoice.py L750–764](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L750-L764) `validate_if_e_invoice_can_be_cancelled`

**Tests cited** `TestEInvoice.test_cancellation_when_e_invoice_not_cancellable`

---

<a id="i-einv-ewb-210"></a>

### I-EINV-EWB-210 · Retry probe

`automation` · trigger `scheduler:every five minutes` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

The scheduled worker runs every five minutes. It does nothing in sandbox mode outside tests, or unless `enable_retry_einv_ewb_generation` and `is_retry_einv_ewb_generation_pending` are both set. It clears the pending flag without touching the modified time, removes both portal down markers, then retries e-invoices and after them e-Waybills. Saving GST Settings after changing the enable switch also stops or resumes the scheduled job.

**Conditions**

- Production mode, or tests.
- Retry is enabled and a retry is pending.

**Steps**

1. Check the gates.
2. Clear the flag.
3. Clear the down markers.
4. Retry e-invoices, then e-Waybills.

**Settings**

- GST Settings — The scheduled worker skips sandbox outside tests and requires both `enable_retry_einv_ewb_generation` and `is_retry_einv_ewb_generation_pending`.

**Edge cases**

- A further portal failure during the run sets the pending flag again for the next run.

**Evidence** [e_invoice.py L767–783](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L767-L783) `retry_e_invoice_e_waybill_generation`; [hooks.py L504–508](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L504-L508) `<module>`; [hooks.py L505–507](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L505-L507) `<module>`; [gst_settings.py L153–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.py#L153-L161) `GSTSettings.update_retry_e_invoice_e_waybill_scheduled_job`; [__init__.py L1410–1411](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1410-L1411) `handle_server_errors`

**Tests cited** `TestPurchaseInvoiceEInvoice.test_server_down_retries_purchase_invoice`, `TestEWaybill.test_gst_error_retry_enabled`, `TestEWaybill.test_gst_error_retry_disabled`

---

<a id="i-einv-ewb-211"></a>

### I-EINV-EWB-211 · Retry selection

`automation` · trigger `scheduler:every five minutes` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

For Sales Invoice then Purchase Invoice the worker retrieves all submitted names in Auto-Retry. Each nonempty group is handed to bulk invoice generation with its type. There is no explicit order or page size in this retry scan. The batch wrapper commits per attempt outside tests under [I-EINV-EWB-175](/kb/rules/i-einv-ewb-2/#i-einv-ewb-175). The scan bypasses list permissions and uses the default creation-descending order with no row limit. Each attempt still loads its document with submit permission.

**Conditions**

- For Sales Invoice then Purchase Invoice the worker retrieves all submitted names in Auto-Retry.
- Each nonempty group is handed to bulk invoice generation with its type.
- The retry job requires enabled retries, a pending marker and production mode or testing.

**Evidence** [e_invoice.py L786–795](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L786-L795) `generate_pending_e_invoices`; [e_invoice.py L10–10](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_invoice.py#L10-L10) `<module>`; [e_invoice.py L122–138](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L122-L138) `generate_e_invoices`; [__init__.py L166–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L166-L192) `<module>`; [__init__.py L1402–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1402-L1429) `<module>`; [qb_query.py L26–47](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L26-L47) `<module>`; [qb_query.py L156–181](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L156-L181) `<module>`; [qb_query.py L194–213](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L194-L213) `<module>`; [query.py L342–345](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L342-L345) `<module>`; [query.py L358–371](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L358-L371) `<module>`; [query.py L1336–1369](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L1336-L1369) `<module>`; [sales_invoice.json L2420–2421](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/sales_invoice/sales_invoice.json#L2420-L2421) `<module>`; [__init__.py L79–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L79-L85) `<module>`; [e_invoice.py L767–783](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L767-L783) `retry_e_invoice_e_waybill_generation`; [database.py L845–847](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/database.py#L845-L847) `<module>`; [purchase_invoice.json L1789–1790](https://github.com/frappe/erpnext/blob/3eb2a9435466b6b12667f37d0ef8318ba4f0ca35/erpnext/accounts/doctype/purchase_invoice/purchase_invoice.json#L1789-L1790) `<module>`; [e_invoice.py L141–141](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L141-L141) `<module>`; [e_invoice.py L142–145](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L142-L145) `generate_e_invoice`; [utils.py L114–132](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/utils.py#L114-L132) `<module>`

**Tests cited** `TestPurchaseInvoiceEInvoice.test_server_down_retries_purchase_invoice`

---

<a id="i-einv-ewb-212"></a>

### I-EINV-EWB-212 · Invoice load metadata

`integration` · trigger `onload:Sales Invoice, Purchase Invoice` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

The log lookup by IRN returns sandbox marker and acknowledgement timestamp as a mapping, or no result. Sales and purchase load hooks populate invoice information only with API access, enabled invoicing, an IRN and a matching log. For a linked bill both require enabled waybills and a matching log, and purchases additionally require purchase waybill support or automatic cancellation.

**Conditions**

- Sales and purchase load hooks populate invoice information only with API access, enabled invoicing, an IRN and a matching log.
- For a linked bill both require enabled waybills and a matching log, and purchases additionally require purchase waybill support or automatic cancellation.

**Settings**

- The settings for API access, invoice and waybill enablement, purchase waybills and automatic waybill cancellation control loading.

**Evidence** [e_invoice.py L798–804](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L798-L804) `get_e_invoice_info`; [sales_invoice.py L42–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L42-L59) `<module>`; [purchase_invoice.py L48–65](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L48-L65) `<module>`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `<module>`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `<module>`

---

<a id="i-einv-ewb-213"></a>

### I-EINV-EWB-213 · Combined cancellation worker

`automation` · trigger `called-by:cancel_e_waybill_e_invoice (deferred from the Sales Invoice and Purchase Invoice before_cancel hooks, after commit)` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

The deferred worker `auto_cancel_e_invoice_e_waybill` reloads the invoice (`Sales Invoice` unless another `doctype` is passed) requiring cancel permission. It returns without action when the invoice has neither an `irn` nor an `ewaybill`, or when API access is not enabled. It then tries automatic e-invoice cancellation first, and tries automatic waybill cancellation only when the e-invoice attempt did not return true, because cancelling an IRN also cancels its waybill. Consequently an invoice whose IRN is no longer eligible can still have its waybill cancelled on its own when the waybill conditions hold.

**Conditions**

- The caller of the worker queues it only when API access is enabled and at least one of the two automatic cancellations is currently eligible ([I-EINV-EWB-206](/kb/rules/i-einv-ewb-2/#i-einv-ewb-206)).
- The worker loads the document with cancel permission.
- At least one of `irn` and `ewaybill` is populated and API access is enabled.

**Steps**

1. Load the invoice with cancel permission, which also runs its load hooks.
2. Stop if both identifiers are empty.
3. Read GST Settings and stop if API access is not enabled.
4. Attempt automatic e-invoice cancellation ([I-EINV-EWB-214](/kb/rules/i-einv-ewb-2/#i-einv-ewb-214)).
5. If that attempt did nothing, attempt automatic waybill cancellation with the same settings.

**Refused when**

- A user without cancel permission on the invoice cannot have it processed.

**Edge cases**

- An error raised while cancelling the e-invoice or its linked waybill propagates, so the separate waybill attempt is not made.
- If the IRN is cancelled automatically, its linked waybill is cancelled with it even when automatic waybill cancellation is switched off ([I-EINV-EWB-214](/kb/rules/i-einv-ewb-2/#i-einv-ewb-214)).

**Evidence** [e_invoice.py L1255–1268](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1255-L1268) `auto_cancel_e_invoice_e_waybill`; [__init__.py L999–1008](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L999-L1008) `<module>`; [__init__.py L1016–1017](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1016-L1017) `<module>`; [__init__.py L79–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L79-L85) `<module>`; [e_invoice.py L734–747](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L734-L747) `cancel_e_waybill_e_invoice`; [e_invoice.py L435–439](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L435-L439) `_cancel_e_invoice`

**Tests cited** `TestEInvoice.test_auto_cancel_e_invoice`

---

<a id="i-einv-ewb-214"></a>

### I-EINV-EWB-214 · Automatic IRN cancellation

`automation` · trigger `called-by:auto_cancel_e_invoice` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Automatic e-invoice cancellation applies only when the invoice has an `irn`, `enable_e_invoice` and `auto_cancel_e_invoice` are both on, and the acknowledgement time (`acknowledged_on`) read from the loaded e-invoice information plus one day is not earlier than now (exact equality still qualifies). A missing acknowledgement time disqualifies. When eligible, the service cancels with the reason configured in `reason_for_e_invoice_cancellation` and a blank remark, so the reason text is also sent as the remark, and returns true; otherwise it returns nothing and changes nothing. Settings passed by the caller take precedence over the cached GST Settings. If the invoice has a linked waybill, that waybill is cancelled first with the same reason and that cancellation is committed before the IRN request is made.

**Conditions**

- `irn` is populated.
- `enable_e_invoice` and `auto_cancel_e_invoice` are enabled.
- The load hook has supplied e-invoice information, which it does only when API access and `enable_e_invoice` are on and an e-invoice log exists for the IRN.

**Steps**

1. Check the identifier, both switches and the one-day window.
2. Build the values from the configured reason and an empty remark.
3. Run the ordinary e-invoice cancellation, which revalidates cancellability and cancels any linked waybill first.
4. Return true.

**Settings**

- GST Settings `enable_e_invoice` and `auto_cancel_e_invoice` gate the automation.
- GST Settings `reason_for_e_invoice_cancellation` supplies the reason; the form offers Duplicate, Order Cancelled and Data Entry Mistake, defaults to Data Entry Mistake and requires a value when automatic cancellation is on.

**Refused when**

- Failures of the ordinary e-invoice or waybill cancellation propagate to the caller.

**Edge cases**

- The linked waybill is cancelled here even when `auto_cancel_e_waybill` is off.
- If the linked waybill cancellation fails, the IRN cancellation request is not reached.

**Evidence** [e_invoice.py L1271–1279](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1271-L1279) `can_auto_cancel_e_invoice`; [e_invoice.py L1282–1297](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1282-L1297) `auto_cancel_e_invoice`; [e_invoice.py L432–439](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L432-L439) `_cancel_e_invoice`; [sales_invoice.py L42–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L42-L59) `onload`; [purchase_invoice.py L48–65](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/purchase_invoice.py#L48-L65) `onload`; [gst_settings.json L627–635](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L627-L635) `<module>`; [e_invoice.py L441–445](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L441-L445) `_cancel_e_invoice`

**Tests cited** `TestEInvoice.test_auto_cancel_e_invoice`

---

<a id="i-einv-ewb-215"></a>

### I-EINV-EWB-215 · Shared transaction inputs

`defaulting` · trigger `called-by:EInvoiceData.get_data, EWaybillData.get_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The builder reads cached GST Settings and sandbox mode. It uses `customer_name` except for Purchase Invoice, Purchase Receipt, Subcontracting Receipt and Stock Entry which use `supplier_name`. Stock Entry with no supplier name but a subcontracting inward order reads that order's customer. It reads assets for Asset Movement and items otherwise, defaulting empty. Posting date precedes transaction date.

**Conditions**

- It uses `customer_name` except for Purchase Invoice, Purchase Receipt, Subcontracting Receipt and Stock Entry which use `supplier_name`.
- Stock Entry with no supplier name but a subcontracting inward order reads that order's customer.
- It reads assets for Asset Movement and items otherwise, defaulting empty.

**Steps**

1. The builder reads cached GST Settings and sandbox mode.
2. It uses `customer_name` except for Purchase Invoice, Purchase Receipt, Subcontracting Receipt and Stock Entry which use `supplier_name`.
3. Stock Entry with no supplier name but a subcontracting inward order reads that order's customer.
4. It reads assets for Asset Movement and items otherwise, defaulting empty.
5. Posting date precedes transaction date.

**Edge cases**

- The builder reads cached GST Settings and sandbox mode.
- It reads assets for Asset Movement and items otherwise, defaulting empty.

**Evidence** [e_invoice.py L828–834](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L828-L834) `EInvoiceData.get_data`; [e_waybill.py L1269–1281](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1269-L1281) `EWaybillData.get_data`; [transaction_data.py L39–77](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L39-L77) `<module>`; [__init__.py L1528–1534](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1528-L1534) `<module>`

**Tests cited** `TestEWaybill.test_e_waybill_for_asset_movement`, `TestSubcontractingInwardEWaybill.test_e_waybill_data_for_subcontracting_delivery`

---

<a id="i-einv-ewb-216"></a>

### I-EINV-EWB-216 · Shared document dates

`validation` · trigger `called-by:EInvoiceData.get_data, EWaybillData.get_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Before portal generation the builder rejects document status above one, validates the selected number, then checks posting or transaction date against today. It compares against the transport receipt date only when both receipt number and date exist. Both dates absent means today for the comparison. The later output formatter leaves an absent date blank.

**Conditions**

- Before portal generation the builder rejects document status above one, validates the selected number, then checks posting or transaction date against today.
- It compares against the transport receipt date only when both receipt number and date exist.

**Refused when**

- Cancelled transactions cannot generate either document.
- A future document date is rejected as later than today.
- A document later than the transport receipt is rejected with the date conflict.

**Evidence** [e_invoice.py L836–838](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L836-L838) `EInvoiceData.validate_transaction`; [e_waybill.py L1376–1377](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1376-L1377) `EWaybillData.validate_transaction`; [transaction_data.py L260–283](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L260-L283) `<module>`; [transaction_data.py L74–77](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L74-L77) `<module>`; [transaction_data.py L119–119](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L119-L119) `<module>`; [data.py L119–132](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L119-L132) `<module>`; [data.py L711–739](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L711-L739) `<module>`

**Tests cited** `TestEInvoice.test_validate_transaction`, `TestEWaybill.test_validate_transaction`

---

<a id="i-einv-ewb-217"></a>

### I-EINV-EWB-217 · Portal number grammar

`validation` · trigger `called-by:EInvoiceData.get_data, EWaybillData.get_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The shared validator tests the selected portal document number before dispatch. It permits at most 16 characters, starting with an alphanumeric word character excluding underscore and continuing with ASCII letters, digits, hyphens or slashes. Warning mode displays defects without raising. The default field is the document name. Only a non-return Purchase Invoice waybill with a populated supplier bill number substitutes that field. Missing values become empty and fail the pattern.

**Conditions**

- The shared validator tests the selected portal document number before dispatch.
- It permits at most 16 characters, starting with an alphanumeric word character excluding underscore and continuing with ASCII letters, digits, hyphens or slashes.
- Warning mode displays defects without raising.
- Strict validation reports excess length and invalid characters together when both apply.

**Refused when**

- Status above one prevents generation as cancelled.
- Strict validation reports excess length and invalid characters together when both apply.

**Evidence** [e_invoice.py L836–838](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L836-L838) `EInvoiceData.validate_transaction`; [e_waybill.py L1469–1470](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1469-L1470) `EWaybillData.get_doc_no_field`; [transaction_data.py L257–268](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L257-L268) `<module>`; [__init__.py L1243–1277](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1243-L1277) `<module>`; [__init__.py L1481–1483](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1481-L1483) `<module>`; [e_waybill.py L842–844](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L842-L844) `get_e_waybill_doc_no`; [e_waybill.py L847–851](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L847-L851) `get_e_waybill_doc_no_field`

**Tests cited** `TestEWaybill.test_invalid_doc_no_stops_before_the_portal`, `TestEWaybill.test_purchase_invoice_doc_no_is_the_bill_no`, `TestEWaybill.test_unregistered_purchase_without_bill_no_checks_the_name`

---

<a id="i-einv-ewb-218"></a>

### I-EINV-EWB-218 · Upload classification

`validation` · trigger `called-by:EInvoiceData.get_data, EWaybillData.get_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The validator strips spaces from each `gst_hsn_code`, collecting missing and wrong-length rows separately. Allowed lengths are 4, 6 and 8. On drafts these calls issue separate notices without throwing. On submission missing rows follow invalid-length rows in the combined list. Missing values become empty strings on the child rows. Asset Movement reads assets while other types read items, defaulting to an empty list.

**Conditions**

- The validator strips spaces from each `gst_hsn_code`, collecting missing and wrong-length rows separately.
- On drafts these calls issue separate notices without throwing.
- On submission missing rows follow invalid-length rows in the combined list.

**Refused when**

- Submitted invoices or waybills with either defect are refused with affected row numbers and permitted lengths.

**Edge cases**

- The validator strips spaces from each `gst_hsn_code`, collecting missing and wrong-length rows separately.
- On submission missing rows follow invalid-length rows in the combined list.

**Evidence** [e_invoice.py L656–660](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L656-L660) `validate_fields_and_set_status_for_e_invoice`; [e_waybill.py L1376–1377](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1376-L1377) `EWaybillData.validate_transaction`; [transaction_data.py L284–288](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L284-L288) `<module>`; [transaction.py L703–752](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L703-L752) `<module>`; [__init__.py L1529–1529](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1529-L1529) `<module>`; [__init__.py L1528–1534](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1528-L1534) `<module>`; [e_invoice.py L836–838](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L836-L838) `EInvoiceData.validate_transaction`

**Tests cited** `TestEInvoice.test_validate_transaction`, `TestEWaybill.test_validate_transaction`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-einv-ewb-219"></a>

### I-EINV-EWB-219 · Shared monetary rounding

`calculation` · trigger `called-by:EInvoiceData.get_data, EWaybillData.get_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · confidence high

The upload builder rounds the magnitude at two decimal places unless overridden and restores a negative sign only for a nonzero result. The system `rounding_method` selects ordinary banker, legacy banker by default or commercial rounding. Legacy rounding scales by the precision power of ten and rounds to eight places, then to an integer with half ties upward at nonzero precision or even at zero precision, then unscales. The magnitude operation expects a numeric value. This helper does not convert missing inputs to zero.

**Conditions**

- The upload builder rounds the magnitude at two decimal places unless overridden and restores a negative sign only for a nonzero result.
- Legacy rounding scales by the precision power of ten and rounds to eight places, then to an integer with half ties upward at nonzero precision or even at zero precision, then unscales.

**Steps**

1. The upload builder rounds the magnitude at two decimal places unless overridden and restores a negative sign only for a nonzero result.
2. The system `rounding_method` selects ordinary banker, legacy banker by default or commercial rounding.
3. Legacy rounding scales by the precision power of ten and rounds to eight places, then to an integer with half ties upward at nonzero precision or even at zero precision, then unscales.

**Refused when**

- Unknown system methods cause an invalid rounding method error.

**Edge cases**

- The upload builder rounds the magnitude at two decimal places unless overridden and restores a negative sign only for a nonzero result.
- Legacy rounding scales by the precision power of ten and rounds to eight places, then to an integer with half ties upward at nonzero precision or even at zero precision, then unscales.

**Formula**

The signed rounded amount is the input sign times the rounded magnitude, with zero unsigned.

**Evidence** [e_invoice.py L830–834](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L830-L834) `EInvoiceData.get_data`; [e_waybill.py L1275–1281](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1275-L1281) `EWaybillData.get_data`; [transaction_data.py L522–526](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L522-L526) `<module>`; [data.py L1242–1279](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1279) `<module>`

**Tests cited** `TestEInvoice.test_progressive_item_tax_amount`

---

<a id="i-einv-ewb-220"></a>

### I-EINV-EWB-220 · Alternative rounding modes

`calculation` · trigger `called-by:EInvoiceData.get_data, EWaybillData.get_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · confidence high

Commercial rounding adds one unit in the last place to the magnitude before rounding, unless that unit reaches a quarter of the rounding step, when exact decimal half-up rounding is used. Banker rounding scales the magnitude and first rounds to 12 places. A fraction within epsilon of one half goes to the even integer when epsilon is below one half. Any other value goes to the nearest integer, and both methods keep zero.

**Conditions**

- The system rounding method selects the branch.

**Steps**

1. Return zero for zero.
2. Commercial: apply the small addition or the exact decimal path.
3. Banker: scale, clean, test the half tie, round and unscale.

**Edge cases**

- The half tie test uses a strict comparison with epsilon.
- A magnitude that scales to zero returns zero before the logarithm.

**Formula**

The banker tolerance is two raised to the difference between the base-two logarithm of the scaled magnitude and 52.0.

**Evidence** [e_invoice.py L830–834](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L830-L834) `EInvoiceData.get_data`; [transaction_data.py L522–526](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L522-L526) `<module>`; [data.py L1282–1337](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1282-L1337) `<module>`; [e_waybill.py L1275–1278](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1275-L1278) `EWaybillData.get_data`; [data.py L1242–1255](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1242-L1255) `<module>`

---

<a id="i-einv-ewb-221"></a>

### I-EINV-EWB-221 · Header totals

`calculation` · trigger `called-by:EInvoiceData.get_data, EWaybillData.get_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The builder sums signed individually rounded `taxable_value` over all rows and separately over Taxable and Zero-Rated rows. It reports absolute rounded totals and the absolute rounded signed difference as non-taxable. For each central, state, integrated and both cess components it sums absolute row amounts then rounds, skipping reverse-charge taxes when exclusion is enabled by the waybill builder. It extracts the place code before the hyphen and formats the document date using the builder date format. All five tax totals start at zero and missing tax keys contribute zero. Each rounding here uses two places under [I-EINV-EWB-219](/kb/rules/i-einv-ewb-2/#i-einv-ewb-219). Totals precede grouping. The header also stores company GSTIN, name and zero other charges. Company and party names use the default text limits. A missing party name triggers a lookup using that same falsy value as the document key. The grand total, foreign total, rounding adjustment and discount are set as described in [I-EINV-EWB-222](/kb/rules/i-einv-ewb-2/#i-einv-ewb-222).

**Conditions**

- For each central, state, integrated and both cess components it sums absolute row amounts then rounds, skipping reverse-charge taxes when exclusion is enabled by the waybill builder.
- It extracts the place code before the hyphen and formats the document date using the builder date format.
- The builder is preparing invoice or non-IRN waybill data. The IRN waybill path skips these calculations.

**Steps**

1. The builder sums signed individually rounded `taxable_value` over all rows and separately over Taxable and Zero-Rated rows.
2. It reports absolute rounded totals and the absolute rounded signed difference as non-taxable.
3. For each central, state, integrated and both cess components it sums absolute row amounts then rounds, skipping reverse-charge taxes when exclusion is enabled by the waybill builder.
4. It extracts the place code before the hyphen and formats the document date using the builder date format.

**Edge cases**

- The builder sums signed individually rounded `taxable_value` over all rows and separately over Taxable and Zero-Rated rows.

**Formula**

Non-taxable value is the absolute rounded difference between all signed line values and eligible signed line values.

**Evidence** [e_invoice.py L830–834](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L830-L834) `EInvoiceData.get_data`; [e_waybill.py L1260–1264](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1260-L1264) `EWaybillData.__init__`; [transaction_data.py L79–147](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L79-L147) `<module>`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`; [__init__.py L91–91](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L91-L91) `<module>`; [transaction_data.py L523–526](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L523-L526) `<module>`; [e_invoice.py L828–834](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L828-L834) `EInvoiceData.get_data`; [e_waybill.py L1269–1281](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1269-L1281) `EWaybillData.get_data`; [transaction_data.py L37–55](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L37-L55) `<module>`; [transaction_data.py L29–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L29-L33) `<module>`; [transaction_data.py L529–539](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L529-L539) `<module>`; [transaction_data.py L581–604](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L581-L604) `<module>`

**Tests cited** `TestEInvoice.test_generate_e_invoice_with_nil_exempted_item`, `TestEInvoice.test_request_data_with_nil_exempted_item_as_other_charges`, `TestEWaybill.test_e_waybill_for_non_taxable_items`

---

<a id="i-einv-ewb-222"></a>

### I-EINV-EWB-222 · Currency and refund adjustments

`calculation` · trigger `called-by:EInvoiceData.get_data, EWaybillData.get_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The builder uses the absolute rounded `base_grand_total` if `disable_rounded_total` is true or absent, otherwise `base_rounded_total`. It subtracts each refund tax's `base_tax_amount_after_discount_amount` then rounds again. Non-INR currency adds absolute rounded `grand_total` in invoice currency, otherwise that output is blank. Returns negate the rounded `base_rounding_adjustment`. Only cash or non-trade discount supplies absolute rounded `base_discount_amount`. Each rounding uses two places under [I-EINV-EWB-219](/kb/rules/i-einv-ewb-2/#i-einv-ewb-219). A missing or falsy adjustment becomes zero. Missing currency defaults to INR, and other discounts contribute zero. The refund subtraction uses signed amounts without per-row rounding and changes only the base total.

**Conditions**

- The builder uses the absolute rounded `base_grand_total` if `disable_rounded_total` is true or absent, otherwise `base_rounded_total`.
- Non-INR currency adds absolute rounded `grand_total` in invoice currency, otherwise that output is blank.
- Only cash or non-trade discount supplies absolute rounded `base_discount_amount`.
- The builder is preparing invoice or non-IRN waybill data. The IRN waybill path skips these calculations.

**Steps**

1. The builder uses the absolute rounded `base_grand_total` if `disable_rounded_total` is true or absent, otherwise `base_rounded_total`.
2. It subtracts each refund tax's `base_tax_amount_after_discount_amount` then rounds again.
3. Non-INR currency adds absolute rounded `grand_total` in invoice currency, otherwise that output is blank.
4. Returns negate the rounded `base_rounding_adjustment`.
5. Only cash or non-trade discount supplies absolute rounded `base_discount_amount`.

**Edge cases**

- The builder uses the absolute rounded `base_grand_total` if `disable_rounded_total` is true or absent, otherwise `base_rounded_total`.
- Non-INR currency adds absolute rounded `grand_total` in invoice currency, otherwise that output is blank.
- Returns negate the rounded `base_rounding_adjustment`.

**Formula**

Adjusted grand total is the rounded difference between the selected absolute rounded base total and summed signed refund tax amounts.

**Evidence** [e_invoice.py L830–834](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L830-L834) `EInvoiceData.get_data`; [e_waybill.py L1275–1278](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1275-L1278) `EWaybillData.get_data`; [transaction_data.py L79–88](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L79-L88) `<module>`; [transaction_data.py L119–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L119-L139) `<module>`; [transaction_data.py L153–164](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L153-L164) `<module>`; [__init__.py L15–27](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L27) `<module>`; [transaction_data.py L523–526](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L523-L526) `<module>`; [e_invoice.py L828–834](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L828-L834) `EInvoiceData.get_data`; [e_waybill.py L1269–1281](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1269-L1281) `EWaybillData.get_data`

**Tests cited** `TestEInvoice.test_refund_transaction_invoice_total`, `TestEInvoice.test_credit_note_e_invoice_with_goods_item`

---

<a id="i-einv-ewb-223"></a>

### I-EINV-EWB-223 · Reconcile other charges

`calculation` · trigger `called-by:EInvoiceData.get_data, EWaybillData.get_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

After transaction-specific adjustments the builder compares the refund-adjusted grand total with the line total plus rounding and tax totals less discount, omitting taxes for reverse charge. A residual strictly between minus 0.1 and zero is added to rounding and rounded. A positive residual becomes rounded other charges. Otherwise including exactly minus 0.1 it adds the absolute residual to discount and rounds. Test the unrounded residual first and round only the selected output to two places under [I-EINV-EWB-219](/kb/rules/i-einv-ewb-2/#i-einv-ewb-219). Exactly zero therefore re-rounds the existing discount.

**Conditions**

- After transaction-specific adjustments the builder compares the refund-adjusted grand total with the line total plus rounding and tax totals less discount, omitting taxes for reverse charge.
- Otherwise including exactly minus 0.1 it adds the absolute residual to discount and rounds.
- The builder is preparing invoice or non-IRN waybill data. The IRN waybill path skips these calculations.

**Steps**

1. After transaction-specific adjustments the builder compares the refund-adjusted grand total with the line total plus rounding and tax totals less discount, omitting taxes for reverse charge.
2. A residual strictly between minus 0.1 and zero is added to rounding and rounded.
3. A positive residual becomes rounded other charges.
4. Otherwise including exactly minus 0.1 it adds the absolute residual to discount and rounds.

**Edge cases**

- A residual strictly between minus 0.1 and zero is added to rounding and rounded.
- Otherwise including exactly minus 0.1 it adds the absolute residual to discount and rounds.

**Formula**

Residual is grand total minus line total minus rounding minus included taxes plus discount.

**Evidence** [e_invoice.py L830–834](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L830-L834) `EInvoiceData.get_data`; [e_waybill.py L1275–1278](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1275-L1278) `EWaybillData.get_data`; [transaction_data.py L142–147](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L142-L147) `<module>`; [transaction_data.py L163–192](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L163-L192) `<module>`; [transaction_data.py L523–526](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L523-L526) `<module>`; [e_invoice.py L828–834](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L828-L834) `EInvoiceData.get_data`; [e_waybill.py L1269–1281](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1269-L1281) `EWaybillData.get_data`

**Tests cited** `TestEInvoice.test_refund_transaction_invoice_total`, `TestPurchaseInvoiceEInvoice.test_rcm_domestic_e_invoice_workflow`

---

<a id="i-einv-ewb-224"></a>

### I-EINV-EWB-224 · Group identical items

`calculation` · trigger `called-by:GSTTransactionData.get_all_item_details; validate_unique_hsn_and_uom also runs on Sales Invoice validate` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Only `group_same_items` triggers grouping. It checks unit with stock unit fallback then HSN per item code. In first occurrence order it copies the first row's other fields, numbers groups from one and accumulates signed quantities, individually rounded taxable values and unrounded component taxes by code. The consistency check explicitly scans the items table. Accumulation uses the builder’s row source and substitutes zero for missing tax keys. Grouping preserves the first treatment and rates even if later rows differ.

**Conditions**

- `group_same_items` is set.

**Steps**

1. Only `group_same_items` triggers grouping.
2. It checks unit with stock unit fallback then HSN per item code.
3. In first occurrence order it copies the first row's other fields, numbers groups from one and accumulates signed quantities, individually rounded taxable values and unrounded component taxes by code.

**Refused when**

- Different units or HSN for a repeated code prevent grouping with the row, value and item identified.

**Edge cases**

- Rows without an item code all fall into one group and are also compared with each other.
- Rates and treatment of the first row stand for the group.

**Formula**

Each grouped quantity is the sum of original quantities for that code.

**Evidence** [e_invoice.py L831–831](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L831-L831) `EInvoiceData.get_data`; [e_waybill.py L1276–1276](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1276-L1276) `EWaybillData.get_data`; [transaction_data.py L296–299](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L296-L299) `<module>`; [transaction_data.py L324–353](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L324-L353) `<module>`; [transaction_data.py L607–636](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L607-L636) `<module>`; [transaction_data.py L523–526](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L523-L526) `<module>`; [e_invoice.py L828–834](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L828-L834) `EInvoiceData.get_data`; [e_waybill.py L1269–1281](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1269-L1281) `EWaybillData.get_data`; [__init__.py L1528–1534](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1528-L1534) `<module>`; [transaction_data.py L69–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L69-L72) `<module>`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`; [sales_invoice.py L71–71](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/sales_invoice.py#L71-L71) `validate`; [transaction_data.py L614–636](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L614-L636) `validate_unique_hsn_and_uom`

**Tests cited** `TestEWaybill.test_get_all_item_details`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-einv-ewb-225"></a>

### I-EINV-EWB-225 · Line value and unit

`calculation` · trigger `called-by:EInvoiceData.get_data, EWaybillData.get_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

For invoices and non-IRN waybills reset the residual for each tax component to zero. With `group_same_items`, require equal effective units and HSN per item code and group in first-seen order, numbering from one and retaining first-row attributes. Sum signed quantities, individually two-place-rounded signed values and unrounded signed taxes before taking magnitudes. Round absolute quantity to three places and absolute line value to two under [I-EINV-EWB-219](/kb/rules/i-einv-ewb-2/#i-einv-ewb-219). Only Taxable and Zero-Rated allocate the entire amount to taxable, all others to non-taxable, with the opposite portion zero. Keep index, HSN and treatment, map description and unit, then compute taxes and apply document-specific adjustments.

**Conditions**

- The invoice or non-IRN waybill is preparing item rows. Grouping requires the document grouping flag.

**Steps**

1. Apply filter three from [I-EINV-EWB-231](/kb/rules/i-einv-ewb-2/#i-einv-ewb-231) to the item name. Require three characters before and after filtering or return null, then truncate to 300.
2. Use the row unit or fallback stock unit. Take the first exact settings match and trim the part of the mapped unit before the opening parenthesis. Otherwise uppercase the unit and try a code, then the first matching description, then OTH.
3. Apply progressive taxes in [I-EINV-EWB-227](/kb/rules/i-einv-ewb-2/#i-einv-ewb-227) before invoice adjustments in [I-EINV-EWB-236](/kb/rules/i-einv-ewb-2/#i-einv-ewb-236) or waybill adjustments in [I-EINV-EWB-320](/kb/rules/i-einv-ewb-3/#i-einv-ewb-320).

**Settings**

- GST Settings `gst_uom_map` takes precedence over standard units.

**Refused when**

- A conflicting unit or HSN blocks grouping and identifies the row, value and item.

**Edge cases**

- Without a matching setting a null effective unit can fail during uppercasing.

**Formula**

Line value is the magnitude of rounded `taxable_value`.

**Evidence** [e_invoice.py L831–831](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L831-L831) `EInvoiceData.get_data`; [e_waybill.py L1276–1276](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1276-L1276) `EWaybillData.get_data`; [transaction_data.py L290–322](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L290-L322) `<module>`; [__init__.py L91–91](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L91-L91) `<module>`; [__init__.py L1025–1037](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1025-L1037) `<module>`; [__init__.py L153–199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L153-L199) `<module>`; [transaction_data.py L523–526](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L523-L526) `<module>`; [e_invoice.py L828–834](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L828-L834) `EInvoiceData.get_data`; [e_waybill.py L1269–1281](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1269-L1281) `EWaybillData.get_data`; [transaction_data.py L324–353](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L324-L353) `<module>`; [transaction_data.py L607–636](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L607-L636) `<module>`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`; [transaction_data.py L29–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L29-L33) `<module>`; [transaction_data.py L529–539](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L529-L539) `<module>`; [transaction_data.py L581–604](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L581-L604) `<module>`

**Tests cited** `TestEInvoice.test_generate_e_invoice_with_nil_exempted_item`, `TestEInvoice.test_request_data_with_nil_exempted_item_as_other_charges`, `TestEInvoice.test_request_data_with_nil_exempted_item_as_line_item`, `TestEWaybill.test_e_waybill_for_non_taxable_items`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="i-einv-ewb-226"></a>

### I-EINV-EWB-226 · Progressive line taxes

`calculation` · trigger `called-by:EInvoiceData.get_data, EWaybillData.get_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Each tax component starts with zero rounding error. In output order the builder adds its saved error to the signed amount, rounds, saves the signed residual and emits the rounded magnitude. Line total is the absolute rounded sum of both value portions and all individually rounded emitted tax amounts. Both the residual calculation and the individual component and final total rounding use two places under [I-EINV-EWB-219](/kb/rules/i-einv-ewb-2/#i-einv-ewb-219). A missing ungrouped tax component is read without a zero fallback and can fail during addition.

**Conditions**

- Each tax component starts with zero rounding error.
- The builder is preparing invoice or non-IRN waybill data. The IRN waybill path skips these calculations.

**Steps**

1. Each tax component starts with zero rounding error.
2. In output order the builder adds its saved error to the signed amount, rounds, saves the signed residual and emits the rounded magnitude.
3. Line total is the absolute rounded sum of both value portions and all individually rounded emitted tax amounts.

**Edge cases**

- Each tax component starts with zero rounding error.

**Formula**

Next error is current signed tax plus previous error minus the signed rounded sum.

**Evidence** [e_invoice.py L831–831](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L831-L831) `EInvoiceData.get_data`; [e_waybill.py L1276–1276](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1276-L1276) `EWaybillData.get_data`; [transaction_data.py L293–295](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L293-L295) `<module>`; [transaction_data.py L362–401](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L362-L401) `<module>`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`; [transaction_data.py L523–526](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L523-L526) `<module>`; [e_invoice.py L828–834](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L828-L834) `EInvoiceData.get_data`; [e_waybill.py L1269–1281](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1269-L1281) `EWaybillData.get_data`

**Tests cited** `TestEInvoice.test_progressive_item_tax_amount`

---

<a id="i-einv-ewb-227"></a>

### I-EINV-EWB-227 · Permitted aggregate rates

`calculation` · trigger `called-by:EInvoiceData.get_data, EWaybillData.get_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

For each invoice or non-IRN waybill line, add each signed tax amount to its own previous residual, initially zero. Round the magnitude to two places under [I-EINV-EWB-219](/kb/rules/i-einv-ewb-2/#i-einv-ewb-219) and restore the sign. Carry the adjusted value minus that signed rounded result to the next row for the same tax. Store the rounded magnitude and copy the original rate for central, state, integrated and both cess components. Sum only central, state and integrated rates after individually rounding each to three places. Require exact membership in 0.000, 0.100, 0.250, 1.000, 1.500, 3.000, 5.000, 6.000, 7.500, 12.000, 18.000, 28.000 or 40.000 percent. The routine copies even a missing rate. A missing central, state or integrated rate can therefore reach numeric rounding as null despite the default used for an absent key.

**Conditions**

- The builder processes invoice or non-IRN waybill lines in output order. The aggregate check precedes document-specific tax changes.

**Steps**

1. For each invoice or non-IRN waybill line, add each signed tax amount to its own previous residual, initially zero.
2. Round the magnitude to two places under [I-EINV-EWB-219](/kb/rules/i-einv-ewb-2/#i-einv-ewb-219) and restore the sign.
3. Carry the adjusted value minus that signed rounded result to the next row for the same tax.
4. Store the rounded magnitude and copy the original rate for central, state, integrated and both cess components.
5. Sum only central, state and integrated rates after individually rounding each to three places.
6. Require exact membership in 0.000, 0.100, 0.250, 1.000, 1.500, 3.000, 5.000, 6.000, 7.500, 12.000, 18.000, 28.000 or 40.000 percent.

**Refused when**

- Any other sum stops upload with the row, item, rejected rate and master reference.
- A null component rate among the first three fails magnitude conversion before aggregate validation.

**Edge cases**

- There is no final tolerance or extra rounding of the rate sum. Missing copied rates may be null and fail numeric rounding.

**Formula**

GST rate is the sum of the three independently rounded component rates.

**Evidence** [e_invoice.py L831–831](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L831-L831) `EInvoiceData.get_data`; [e_waybill.py L1276–1276](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1276-L1276) `EWaybillData.get_data`; [transaction_data.py L362–379](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L362-L379) `<module>`; [transaction_data.py L639–653](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L639-L653) `<module>`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`; [__init__.py L1431–1445](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1431-L1445) `<module>`; [transaction_data.py L523–526](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L523-L526) `<module>`; [e_invoice.py L828–834](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L828-L834) `EInvoiceData.get_data`; [e_waybill.py L1269–1281](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1269-L1281) `EWaybillData.get_data`; [transaction_data.py L290–300](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L290-L300) `<module>`; [transaction_data.py L390–401](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L390-L401) `<module>`; [transaction_data.py L318–319](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L318-L319) `<module>`

**Tests cited** `TestEInvoice.test_progressive_item_tax_amount`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="i-einv-ewb-228"></a>

### I-EINV-EWB-228 · Address identity

`defaulting` · trigger `called-by:EInvoiceData.get_data, EWaybillData.get_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The builder maps document address names to transaction GSTIN values for customer, company, supplier, billing and explicit bill-from and bill-to fields in that order. Later identical names replace earlier entries. A truthy mapped GSTIN wins over the cached address registration, then `URP`. State 97 gets postal code 999999. Non-India addresses get state 96 and the same postal code.

**Conditions**

- The builder maps document address names to transaction GSTIN values for customer, company, supplier, billing and explicit bill-from and bill-to fields in that order.

**Steps**

1. The builder maps document address names to transaction GSTIN values for customer, company, supplier, billing and explicit bill-from and bill-to fields in that order.
2. Later identical names replace earlier entries.
3. A truthy mapped GSTIN wins over the cached address registration, then `URP`.
4. State 97 gets postal code 999999.
5. Non-India addresses get state 96 and the same postal code.

**Evidence** [e_invoice.py L999–1003](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L999-L1003) `EInvoiceData.set_party_address_details`; [e_waybill.py L1702–1716](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1702-L1716) `EWaybillData.set_party_address_details`; [transaction_data.py L403–441](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L403-L441) `<module>`; [transaction_data.py L498–501](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L498-L501) `<module>`; [e_waybill.py L51–58](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L51-L58) `<module>`

**Tests cited** `TestEInvoice.test_request_data_for_foreign_transactions`, `TestEWaybill.test_e_waybill_overseas_customer_with_domestic_shipping`

---

<a id="i-einv-ewb-229"></a>

### I-EINV-EWB-229 · Address prerequisites

`validation` · trigger `called-by:EInvoiceData.get_data, EWaybillData.get_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The builder sets PIN 999999 for state 97, then overrides state to 96 and PIN to 999999 outside India. Require title, first address line, city, PIN and GST state number in order, then the address GSTIN when requested. Invoices require it for the company and for a non-Overseas party except on self-invoices. Indian PINs must be six digits with nonzero start. The inclusive three-digit prefix ranges apply only to mapped state names, absent in this projection. Return the mapped GSTIN before the address GSTIN or URP, integer PIN, integer state for waybills, GST category and a validated uppercase two-character country code outside India.

**Conditions**

- The address must be loaded. The registration check defaults off and uses the address field before any transaction override.
- PIN format applies in India. Prefix enforcement needs the state name.
- Length errors require field, address type and name.

**Steps**

1. Apply filter two to the title and filter three to lines and city under [I-EINV-EWB-231](/kb/rules/i-einv-ewb-2/#i-einv-ewb-231). Require three characters for title and city and one for line one both before and after filtering.
2. Limit city to 50 and title and lines to 100. Return null for line two if shorter than three characters before or after filtering. India supplies no country code.

**Refused when**

- The first missing required field identifies the address and field.
- Invalid postal format identifies the address and six-digit requirement.
- An unmatched mapped prefix reports state and postal inconsistency.
- Short required text reports the address, field and minimum.
- Insufficient filtered required text reports non-ASCII input or the invalid characters.
- A missing code prompts completion of the country master.
- An incorrect length reports the country and expected length.

**Porting notes**

- The projected address includes the GST state number but omits the state name. A missing state key can therefore bypass the prefix check.

**Evidence** [e_invoice.py L1012–1019](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1012-L1019) `EInvoiceData.set_party_address_details`; [e_waybill.py L1765–1769](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1765-L1769) `EWaybillData.get_address_details`; [transaction_data.py L442–493](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L442-L493) `<module>`; [__init__.py L465–510](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L465-L510) `<module>`; [__init__.py L1479–1479](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1479-L1479) `<module>`; [__init__.py L202–239](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L202-L239) `<module>`; [transaction_data.py L403–441](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L403-L441) `<module>`; [e_invoice.py L999–1019](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L999-L1019) `EInvoiceData.set_party_address_details`; [e_waybill.py L1711–1712](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1711-L1712) `EWaybillData.set_party_address_details`; [transaction_data.py L529–604](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L529-L604) `<module>`; [transaction_data.py L29–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L29-L33) `<module>`; [__init__.py L1085–1116](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1085-L1116) `<module>`

**Tests cited** `TestUtils.test_validate_pincode`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="i-einv-ewb-230"></a>

### I-EINV-EWB-230 · Foreign country codes

`validation` · trigger `called-by:validate_fields_and_set_status_for_e_invoice, GSTTransactionData.get_address_details` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

India produces no country code. Other addresses require a Country master code, converted to uppercase before checking for exactly two characters.

**Conditions**

- Other addresses require a Country master code, converted to uppercase before checking for exactly two characters.
- A missing code prompts completion of the country master.

**Refused when**

- A missing code prompts completion of the country master.
- An incorrect length reports the country and expected length.

**Evidence** [e_invoice.py L663–665](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L663-L665) `validate_fields_and_set_status_for_e_invoice`; [e_waybill.py L1765–1769](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1765-L1769) `EWaybillData.get_address_details`; [transaction_data.py L463–465](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L463-L465) `<module>`; [__init__.py L1085–1116](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1085-L1116) `<module>`; [transaction_data.py L464–464](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L464-L464) `GSTTransactionData.get_address_details`

**Tests cited** `TestEInvoice.test_request_data_for_foreign_transactions`, `TestPurchaseInvoiceEInvoice.test_rcm_import_of_services`

---

<a id="i-einv-ewb-231"></a>

### I-EINV-EWB-231 · Text sanitation

`validation` · trigger `called-by:EInvoiceData.get_data, EWaybillData.get_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

Defaults are minimum three and maximum 100 characters with truncation. Filter one keeps `ASCII` alphanumerics, two also permits hyphen, slash, dot and space, and three additionally permits at sign, hash, comma, ampersand, parentheses and asterisk. Empty or short input and too-short filtered output disappear without full reference context. Overlong output is truncated or omitted when truncation is disabled.

**Conditions**

- Defaults are minimum three and maximum 100 characters with truncation.
- Empty or short input and too-short filtered output disappear without full reference context.
- Overlong output is truncated or omitted when truncation is disabled.

**Refused when**

- With field, reference type and name, short input reports minimum length. Too-short filtered text reports non-`ASCII` input or the removed invalid characters.

**Edge cases**

- Empty or short input and too-short filtered output disappear without full reference context.

**Evidence** [e_invoice.py L867–871](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L867-L871) `EInvoiceData.update_item_details`; [e_waybill.py L1321–1324](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1321-L1324) `EWaybillData.get_update_vehicle_data`; [transaction_data.py L29–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L29-L33) `<module>`; [transaction_data.py L529–604](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L529-L604) `<module>`

---

<a id="i-einv-ewb-232"></a>

### I-EINV-EWB-232 · Compact portal data

`automation` · trigger `called-by:EInvoiceData.get_data, EWaybillData.get_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · confidence high

For invoice generation and both direct and IRN waybill API generation the builder cleans dictionaries and lists recursively from the leaves. It drops empty child containers and other falsy children except those equal to zero, so false and numeric zero survive. The direct offline waybill path returns the renamed file payload without this pass, retaining empty fields.

**Conditions**

- API generation uses recursive cleanup. The waybill file flag bypasses it after renaming.

**Steps**

1. For invoice generation and both direct and IRN waybill API generation the builder cleans dictionaries and lists recursively from the leaves.
2. It drops empty child containers and other falsy children except those equal to zero, so false and numeric zero survive.
3. The direct offline waybill path returns the renamed file payload without this pass, retaining empty fields.

**Edge cases**

- False survives the equality-to-zero test. Empty nested containers disappear only in the online generation cleanup.

**Evidence** [e_invoice.py L834–834](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L834-L834) `EInvoiceData.get_data`; [e_waybill.py L1937–1939](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1937-L1939) `EWaybillData.get_transaction_data`; [transaction_data.py L503–520](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L503-L520) `<module>`; [e_waybill.py L1283–1293](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1283-L1293) `EWaybillData.get_data_with_irn`; [e_waybill.py L1924–1939](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1924-L1939) `EWaybillData.get_transaction_data`

**Tests cited** `TestEInvoice.test_generate_e_invoice_with_goods_item`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="i-einv-ewb-233"></a>

### I-EINV-EWB-233 · Transport completeness

`validation` · trigger `called-by:EInvoiceData.get_data, EWaybillData.get_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The strict mode check requires a mode, a vehicle for Road, both vehicle and receipt number for Ship and a receipt number for Rail or Air. Other populated modes pass. Waybill applicability invokes it when transporter GSTIN is absent. Non-strict use returns no approval on failure. On the IRN route this non-strict check is reached only when the combined transport gate of [I-EINV-EWB-243](/kb/rules/i-einv-ewb-2/#i-einv-ewb-243) passes.

**Conditions**

- The strict mode check requires a mode, a vehicle for Road, both vehicle and receipt number for Ship and a receipt number for Rail or Air.
- Waybill applicability invokes it when transporter GSTIN is absent.
- Non-strict use returns no approval on failure.
- Missing mode requires identification or transport mode.

**Refused when**

- Missing mode requires identification or transport mode.
- Road without a vehicle prompts for the vehicle number.
- Ship without both identifiers requests both.
- Rail or Air without a receipt requests its number.

**Edge cases**

- Waybill applicability invokes it when transporter GSTIN is absent.
- Non-strict use returns no approval on failure.

**Evidence** [e_invoice.py L979–997](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L979-L997) `EInvoiceData.set_transporter_details`; [e_waybill.py L1436–1437](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1436-L1437) `EWaybillData.validate_applicability`; [transaction_data.py L194–217](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L194-L217) `<module>`

**Tests cited** `TestEWaybill.test_validate_applicability`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="i-einv-ewb-234"></a>

### I-EINV-EWB-234 · Transport output

`defaulting` · trigger `called-by:EInvoiceData.get_data, EWaybillData.get_data` · applies to Sales Invoice, Purchase Invoice, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement, Subcontracting Receipt · India-specific · confidence high

The builder converts distance to whole kilometres, resetting values at least 4000 to zero. A passing mode check maps Road, Rail, Air, Ship or In Transit to one through five, vehicle type to O for oversize and R otherwise. It uses filter one for vehicle, two limited to 15 for receipt number and three limited to 100 for carrier name. Receipt date needs a number. If the check fails but transporter registration exists, Part A keeps ID and name, blanks vehicle and receipt details and uses blank mode and type except JSON export uses one and R. Integer conversion tries direct conversion then truncation through floating point and defaults to zero. Negative distances survive this step. An unknown populated mode passes validation but has no mapped code. Without valid mode details or transporter ID, only distance is assigned here. The Part A carrier name is unfiltered and defaults blank. Here the mode check returns a false result silently for a missing mode, Road without a vehicle, Ship missing either vehicle or receipt number, or Rail or Air without a receipt number.

**Conditions**

- A passing mode check maps Road, Rail, Air, Ship or In Transit to one through five, vehicle type to O for oversize and R otherwise.
- It uses filter one for vehicle, two limited to 15 for receipt number and three limited to 100 for carrier name.
- If the check fails but transporter registration exists, Part A keeps ID and name, blanks vehicle and receipt details and uses blank mode and type except JSON export uses one and R.

**Steps**

1. The builder converts distance to whole kilometres, resetting values at least 4000 to zero.
2. A passing mode check maps Road, Rail, Air, Ship or In Transit to one through five, vehicle type to O for oversize and R otherwise.
3. It uses filter one for vehicle, two limited to 15 for receipt number and three limited to 100 for carrier name.
4. Receipt date needs a number.
5. If the check fails but transporter registration exists, Part A keeps ID and name, blanks vehicle and receipt details and uses blank mode and type except JSON export uses one and R.

**Edge cases**

- The builder converts distance to whole kilometres, resetting values at least 4000 to zero.
- A passing mode check maps Road, Rail, Air, Ship or In Transit to one through five, vehicle type to O for oversize and R otherwise.
- The builder uses the non-throwing transport check.

**Evidence** [e_invoice.py L979–997](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L979-L997) `EInvoiceData.set_transporter_details`; [e_waybill.py L1269–1281](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1269-L1281) `EWaybillData.get_data`; [e_waybill.py L1283–1285](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1283-L1285) `EWaybillData.get_data_with_irn`; [transaction_data.py L219–255](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L219-L255) `<module>`; [e_waybill.py L114–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L114-L124) `<module>`; [data.py L1166–1192](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1166-L1192) `cint`; [transaction_data.py L194–217](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L194-L217) `<module>`; [transaction_data.py L29–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L29-L33) `<module>`; [transaction_data.py L529–539](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L529-L539) `<module>`; [transaction_data.py L581–604](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L581-L604) `<module>`

**Tests cited** `TestEWaybill.test_generate_e_waybill`

---

<a id="i-einv-ewb-235"></a>

### I-EINV-EWB-235 · Invoice assembly order

`validation` · trigger `called-by:EInvoiceData.get_data` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Initialization validates document type and records self-invoice eligibility. Generation runs common validation, invoice eligibility and the party address requirement before checking original row count. It then builds totals, lines, transport and party details in order and sanitizes the resulting invoice. The shared checks precede invoice applicability. The address validator returns false instead of raising if mandatory checks are suppressed and this caller continues to the row ceiling.

**Conditions**

- Generation runs common validation, invoice eligibility and the party address requirement before checking original row count.

**Refused when**

- Over 1000 original rows block generation with the item ceiling.
- An unsupported document is refused before assembly.
- A missing mandatory party address blocks generation unless the mandatory check is suppressed.

**Evidence** [e_invoice.py L807–807](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L807-L807) `<module>`; [e_invoice.py L808–811](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L808-L811) `EInvoiceData.__init__`; [e_invoice.py L828–834](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L828-L834) `EInvoiceData.get_data`; [e_invoice.py L836–849](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L836-L849) `EInvoiceData.validate_transaction`; [e_invoice.py L8–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_invoice.py#L8-L8) `<module>`; [transaction.py L205–226](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L205-L226) `<module>`; [e_invoice.py L533–540](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L533-L540) `validate_e_invoice_doctype`; [e_invoice.py L544–550](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L544-L550) `is_rcm_self_invoice`; [e_invoice.py L10–10](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_invoice.py#L10-L10) `<module>`

**Tests cited** `TestEInvoice.test_validate_transaction`

---

<a id="i-einv-ewb-236"></a>

### I-EINV-EWB-236 · Invoice price

`calculation` · trigger `called-by:EInvoiceData.update_item_details` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Generate with Taxable Values moves non-taxable value into taxable amount and zeros the former. The builder sets line discount to zero and serial number blank, marking HSN prefix 99 as service. It uses raw quantity for division and skips division when zero. Reverse charge overrides `total_value` with absolute `taxable_value` rounded to two decimals. Service and other lines receive Y and N respectively. The price uses the post-election taxable portion divided by the original signed quantity if truthy, otherwise that portion alone. Round the magnitude to three places under [I-EINV-EWB-219](/kb/rules/i-einv-ewb-2/#i-einv-ewb-219).

**Conditions**

- Generate with Taxable Values moves non-taxable value into taxable amount and zeros the former.
- It uses raw quantity for division and skips division when zero.
- Reverse charge overrides `total_value` with absolute `taxable_value` rounded to two decimals.

**Steps**

1. Generate with Taxable Values moves non-taxable value into taxable amount and zeros the former.
2. The builder sets line discount to zero and serial number blank, marking HSN prefix 99 as service.
3. It uses raw quantity for division and skips division when zero.
4. Reverse charge overrides `total_value` with absolute `taxable_value` rounded to two decimals.

**Edge cases**

- The builder sets line discount to zero and serial number blank, marking HSN prefix 99 as service.
- It uses raw quantity for division and skips division when zero.

**Formula**

Unit price is the absolute result rounded to three decimals of taxable amount divided by quantity, or of taxable amount alone for zero quantity.

**Evidence** [e_invoice.py L852–869](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L852-L869) `EInvoiceData.update_item_details`; [e_invoice.py L881–882](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L881-L882) `EInvoiceData.update_item_details`; [e_invoice.py L1246–1247](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1246-L1247) `EInvoiceData.generate_nil_exempt_as_taxable`; [__init__.py L1530–1530](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1530-L1530) `<module>`; [transaction_data.py L523–526](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L523-L526) `<module>`

**Tests cited** `TestEInvoice.test_generate_e_invoice_with_service_item`, `TestEInvoice.test_request_data_for_nil_only_invoice_with_other_charges`, `TestEInvoice.test_request_data_for_nil_only_invoice_with_taxable_values`, `TestEInvoice.test_request_data_with_nil_exempted_item_as_line_item`, `TestPurchaseInvoiceEInvoice.test_rcm_domestic_e_invoice_workflow`

---

<a id="i-einv-ewb-237"></a>

### I-EINV-EWB-237 · Batch and barcode

`defaulting` · trigger `called-by:EInvoiceData.update_item_details, EInvoiceData.batch_expiry_dates` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

During invoice item update accept barcodes of length three through 30 and batches of length three through 20, dropping other lengths without truncation. Only an accepted batch triggers expiry retrieval by its original number. The lazy instance cache requests names and expiry dates for all distinct nonempty batch numbers across source rows, with an empty mapping for no numbers. Format expiry as day/month/year and leave it blank if missing. The batch lookup bypasses list permissions, has no page limit and maps results by unique name, so return order does not select the expiry.

**Conditions**

- Barcodes and batch identifiers must pass the minimum and their own maximum. Only an accepted batch accesses the cached expiry mapping.

**Steps**

1. During invoice item update accept barcodes of length three through 30 and batches of length three through 20, dropping other lengths without truncation.
2. Only an accepted batch triggers expiry retrieval by its original number.
3. The lazy instance cache requests names and expiry dates for all distinct nonempty batch numbers across source rows, with an empty mapping for no numbers.
4. Format expiry as day/month/year and leave it blank if missing.
5. The batch lookup bypasses list permissions, has no page limit and maps results by unique name, so return order does not select the expiry.

**Evidence** [e_invoice.py L813–826](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L813-L826) `EInvoiceData.batch_expiry_dates`; [e_invoice.py L867–879](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L867-L879) `EInvoiceData.update_item_details`; [transaction_data.py L37–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L37-L37) `<module>`; [transaction_data.py L529–534](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L529-L534) `<module>`; [transaction_data.py L581–585](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L581-L585) `<module>`; [transaction_data.py L601–604](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L601-L604) `<module>`; [data.py L711–739](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L711-L739) `<module>`; [transaction_data.py L69–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L69-L72) `<module>`; [__init__.py L1402–1429](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/__init__.py#L1402-L1429) `<module>`; [qb_query.py L26–47](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L26-L47) `<module>`; [qb_query.py L156–181](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L156-L181) `<module>`; [qb_query.py L194–213](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/qb_query.py#L194-L213) `<module>`; [query.py L342–345](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L342-L345) `<module>`; [query.py L358–371](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/database/query.py#L358-L371) `<module>`

**Tests cited** `TestEInvoice.test_batch_details_in_item_list`

**Audit** round 1 (before the re-read): inaccurate, then corrected

---

<a id="i-einv-ewb-238"></a>

### I-EINV-EWB-238 · Document classification

`defaulting` · trigger `called-by:EInvoiceData.update_transaction_details` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

The invoice defaults to `INV`. Debit note takes priority as `DBN` and otherwise a return is `CRN`. Only the credit-note branch with a populated `return_against` adds the original identifier and posting date in day/month/year form. It sets GST scheme, supply type, reverse-charge Y or N and optional commerce registration before payment details. The lookup uses the current invoice type and the linked name. An absent original posting date formats as blank.

**Conditions**

- Debit note takes priority as `DBN` and otherwise a return is `CRN`.
- Only the credit-note branch with a populated `return_against` adds the original identifier and posting date in day/month/year form.
- It sets GST scheme, supply type, reverse-charge Y or N and optional commerce registration before payment details.
- Original posting date retrieval requires a return without the debit-note flag and a populated original reference.

**Steps**

1. The invoice defaults to `INV`.
2. Debit note takes priority as `DBN` and otherwise a return is `CRN`.
3. Only the credit-note branch with a populated `return_against` adds the original identifier and posting date in day/month/year form.
4. It sets GST scheme, supply type, reverse-charge Y or N and optional commerce registration before payment details.

**Edge cases**

- Debit note takes priority as `DBN` and otherwise a return is `CRN`.

**Evidence** [e_invoice.py L884–902](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L884-L902) `EInvoiceData.update_transaction_details`; [e_invoice.py L911–921](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L911-L921) `EInvoiceData.update_transaction_details`; [transaction_data.py L37–37](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L37-L37) `<module>`; [data.py L711–739](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L711-L739) `<module>`

**Tests cited** `TestEInvoice.test_credit_note_e_invoice_with_goods_item`, `TestEInvoice.test_debit_note_e_invoice_with_goods_item`, `TestPurchaseInvoiceEInvoice.test_rcm_domestic_credit_note`

---

<a id="i-einv-ewb-239"></a>

### I-EINV-EWB-239 · Taxable header election

`calculation` · trigger `called-by:EInvoiceData.update_transaction_details` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Only Generate with Taxable Values in `nil_exempt_e_invoice_treatment` transfers the non-taxable header value to the taxable total and clears the former. Other choices preserve the split.

**Conditions**

- Only Generate with Taxable Values in `nil_exempt_e_invoice_treatment` transfers the non-taxable header value to the taxable total and clears the former.

**Settings**

- GST Settings — Only Generate with Taxable Values in `nil_exempt_e_invoice_treatment` transfers the non-taxable header value to the taxable total and clears the former.

**Formula**

New taxable total is the two-place rounded sum of both original totals.

**Evidence** [e_invoice.py L904–909](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L904-L909) `EInvoiceData.update_transaction_details`; [e_invoice.py L1246–1247](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1246-L1247) `EInvoiceData.generate_nil_exempt_as_taxable`; [transaction_data.py L523–526](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L523-L526) `<module>`

**Tests cited** `TestEInvoice.test_request_data_for_nil_only_invoice_with_other_charges`, `TestEInvoice.test_request_data_for_nil_only_invoice_with_taxable_values`, `TestEInvoice.test_request_data_for_mixed_invoice_with_do_not_generate`, `TestEInvoice.test_request_data_with_nil_exempted_item_as_other_charges`, `TestEInvoice.test_request_data_with_nil_exempted_item_as_line_item`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-einv-ewb-240"></a>

### I-EINV-EWB-240 · Credit and settlement

`calculation` · trigger `called-by:EInvoiceData.update_payment_details` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Credit days and paid amount start at zero. Only a due date after posting contributes elapsed calendar days. For POS, paid or advance-bearing invoices with a truthy base payment, round its magnitude to two places. Only a nonzero result includes the sanitized supplier party on self-invoices or company otherwise. Always derive payment mode and sanitize terms. Multiply outstanding by the conversion rate only when party account and invoice currencies match, then round the magnitude to two places whether converted or unchanged under [I-EINV-EWB-219](/kb/rules/i-einv-ewb-2/#i-einv-ewb-219).

**Conditions**

- A positive date interval is required for credit days. A nonzero rounded payment is required for payee output.
- Currency equality selects conversion. Payment mode and terms are independent of the amount.

**Steps**

1. Deduplicate payment row modes and add a populated header mode only when paid. Join with comma and space in set order, returning null for no modes.
2. Require three characters for populated payee, modes and terms. Limit modes to 18 characters and payee and terms to 100.

**Formula**

Outstanding is the absolute two-place rounded product of `outstanding_amount` and `conversion_rate` when currencies match, otherwise the absolute rounded original.

**Evidence** [e_invoice.py L923–954](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L923-L954) `EInvoiceData.update_payment_details`; [transaction_data.py L523–526](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L523-L526) `<module>`; [e_invoice.py L956–967](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L956-L967) `EInvoiceData.get_mode_of_payment`; [transaction_data.py L29–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L29-L33) `<module>`; [transaction_data.py L529–539](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L529-L539) `<module>`; [transaction_data.py L581–604](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L581-L604) `<module>`

**Tests cited** `TestPurchaseInvoiceEInvoice.test_rcm_domestic_e_invoice_workflow`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="i-einv-ewb-241"></a>

### I-EINV-EWB-241 · Payment mode output

`defaulting` · trigger `called-by:EInvoiceData.get_mode_of_payment` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

The builder deduplicates payment row modes and includes the invoice mode only for a paid invoice with a populated mode. No modes produce no value. Otherwise it joins the set with comma and space and sanitizes to at most 18 characters. Modes shorter than three characters after joining yield no value. No filter removes null row modes before joining, so a null member can fail.

**Conditions**

- The builder deduplicates payment row modes and includes the invoice mode only for a paid invoice with a populated mode.
- Otherwise it joins the set with comma and space and sanitizes to at most 18 characters.

**Steps**

1. The builder deduplicates payment row modes and includes the invoice mode only for a paid invoice with a populated mode.
2. No modes produce no value.
3. Otherwise it joins the set with comma and space and sanitizes to at most 18 characters.

**Edge cases**

- Otherwise it joins the set with comma and space and sanitizes to at most 18 characters.

**Porting notes**

- Set traversal gives no stable ordering.

**Evidence** [e_invoice.py L956–967](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L956-L967) `EInvoiceData.get_mode_of_payment`; [transaction_data.py L29–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L29-L33) `<module>`; [transaction_data.py L529–539](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L529-L539) `<module>`; [transaction_data.py L581–604](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L581-L604) `<module>`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-einv-ewb-242"></a>

### I-EINV-EWB-242 · Supply code

`defaulting` · trigger `called-by:EInvoiceData.get_supply_type` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Self-invoices map Unregistered to `RCMDOM` and Overseas to `RCMIMP`. Otherwise regular and composition registrations, UIN holders, deductors, collectors and distributors map to `B2B`, Unregistered to `B2C`, SEZ to SEZ, Overseas to EXP and Deemed Export to `DEXP`. For SEZ or for sales with both Overseas category and 96-Other Countries the builder appends WP with export tax or `WOP` without. Both category mappings use direct lookup and have no default for unknown categories. Overseas with domestic sales supply retains the base code.

**Conditions**

- Otherwise regular and composition registrations, UIN holders, deductors, collectors and distributors map to `B2B`, Unregistered to `B2C`, SEZ to SEZ, Overseas to EXP and Deemed Export to `DEXP`.
- For SEZ or for sales with both Overseas category and 96-Other Countries the builder appends WP with export tax or `WOP` without.

**Steps**

1. Self-invoices map Unregistered to `RCMDOM` and Overseas to `RCMIMP`.
2. Otherwise regular and composition registrations, UIN holders, deductors, collectors and distributors map to `B2B`, Unregistered to `B2C`, SEZ to SEZ, Overseas to EXP and Deemed Export to `DEXP`.
3. For SEZ or for sales with both Overseas category and 96-Other Countries the builder appends WP with export tax or `WOP` without.

**Edge cases**

- Otherwise regular and composition registrations, UIN holders, deductors, collectors and distributors map to `B2B`, Unregistered to `B2C`, SEZ to SEZ, Overseas to EXP and Deemed Export to `DEXP`.

**Evidence** [e_invoice.py L969–977](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L969-L977) `EInvoiceData.get_supply_type`; [e_invoice.py L13–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_invoice.py#L13-L16) `<module>`; [__init__.py L56–67](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L56-L67) `<module>`; [__init__.py L86–89](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L86-L89) `<module>`; [__init__.py L580–591](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L580-L591) `<module>`; [__init__.py L604–609](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L604-L609) `<module>`

**Tests cited** `TestEInvoice.test_request_data_for_foreign_transactions`, `TestPurchaseInvoiceEInvoice.test_rcm_domestic_e_invoice_workflow`, `TestPurchaseInvoiceEInvoice.test_rcm_import_of_services`

---

<a id="i-einv-ewb-243"></a>

### I-EINV-EWB-243 · Combined transport gate

`validation` · trigger `called-by:EInvoiceData.set_transporter_details` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

The invoice attempts transport composition only for a non-self-invoice with a defined threshold, grand total at least that threshold, `generate_e_waybill_with_e_invoice` enabled and no existing waybill. Otherwise the builder skips transport composition. The threshold is resolved before the self-invoice exit under [I-EINV-EWB-338](/kb/rules/i-einv-ewb-3/#i-einv-ewb-338) and [I-EINV-EWB-339](/kb/rules/i-einv-ewb-3/#i-einv-ewb-339). This compares the adjusted base grand total, without a separate goods or standalone waybill enablement test.

**Conditions**

- The invoice attempts transport composition only for a non-self-invoice with a defined threshold, grand total at least that threshold, `generate_e_waybill_with_e_invoice` enabled and no existing waybill.
- Otherwise the builder skips transport composition.

**Settings**

- GST Settings — The invoice attempts transport composition only for a non-self-invoice with a defined threshold, grand total at least that threshold, `generate_e_waybill_with_e_invoice` enabled and no existing waybill.

**Edge cases**

- Otherwise the builder skips transport composition.

**Evidence** [e_invoice.py L979–997](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L979-L997) `EInvoiceData.set_transporter_details`; [e_waybill.py L2036–2043](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L2036-L2043) `_get_e_waybill_threshold`; [e_waybill.py L2046–2061](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L2046-L2061) `get_intrastate_threshold`; [e_waybill.py L2064–2078](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L2064-L2078) `get_state_code_wise_config`; [transaction_data.py L153–164](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L153-L164) `<module>`

**Tests cited** `TestEInvoice.test_generate_e_invoice_with_goods_item`, `TestPurchaseInvoiceEInvoice.test_rcm_domestic_e_invoice_workflow`

---

<a id="i-einv-ewb-244"></a>

### I-EINV-EWB-244 · Seller and buyer roles

`defaulting` · trigger `called-by:EInvoiceData.set_party_address_details` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

The company always requires an address registration. The party requires one except on self-invoices or Overseas invoices. For self-invoices the party sells and the company buys and the builder stops after billing addresses. Otherwise the company sells and the party buys. Both receive their transaction legal names.

**Steps**

1. Map the transaction GSTIN values.
2. Decide which side sells and which checks a registration.
3. Load the billing destination as buyer and the billing source as seller.
4. Stop for a self-invoice.

**Edge cases**

- The e-invoice keeps seller and buyer as on the original for returns and credit notes; the addresses are not swapped as they are for an e-Waybill.

**Evidence** [e_invoice.py L999–1026](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L999-L1026) `EInvoiceData.set_party_address_details`; [e_waybill.py L1210–1216](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1210-L1216) `get_address_map`; [e_waybill.py L1247–1249](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_waybill.py#L1247-L1249) `get_billing_shipping_address_map`

**Tests cited** `TestPurchaseInvoiceEInvoice.test_rcm_domestic_e_invoice_workflow`, `TestPurchaseInvoiceEInvoice.test_rcm_import_of_services`

---

<a id="i-einv-ewb-245"></a>

### I-EINV-EWB-245 · Additional invoice addresses

`defaulting` · trigger `called-by:EInvoiceData.set_party_address_details` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Initialize shipping and dispatch as absent and leave both absent on self-invoices. Otherwise prefer a populated port only for Overseas with place of supply 96-Other Countries, falling back to the shipping address. Load a nonempty destination only if different from the customer address. In sandbox or from 2099-12-31 inclusive in Indian time, suppress equal buyer and shipping GSTINs unless shipping is URP. Independently load any dispatch address differing from the company address.

**Conditions**

- Only non-self-invoices evaluate additional addresses.
- The port requires foreign supply. Both additional addresses require a populated distinct link.
- Shipping suppression requires a matching non-URP registration and active rollout.

**Steps**

1. Initialize shipping and dispatch as absent and leave both absent on self-invoices.
2. Otherwise prefer a populated port only for Overseas with place of supply 96-Other Countries, falling back to the shipping address.
3. Load a nonempty destination only if different from the customer address.
4. In sandbox or from 2099-12-31 inclusive in Indian time, suppress equal buyer and shipping GSTINs unless shipping is URP.
5. Independently load any dispatch address differing from the company address.

**Settings**

- GST Settings sandbox mode activates the shipping registration comparison before the rollout date.

**Evidence** [e_invoice.py L1028–1046](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1028-L1046) `EInvoiceData.set_party_address_details`; [__init__.py L594–609](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L594-L609) `<module>`; [__init__.py L11–11](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L11-L11) `<module>`; [e_invoice.py L1021–1026](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1021-L1026) `EInvoiceData.set_party_address_details`; [e_invoice.py L808–811](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L808-L811) `EInvoiceData.__init__`; [e_invoice.py L544–550](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L544-L550) `is_rcm_self_invoice`; [__init__.py L943–953](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L943-L953) `<module>`; [__init__.py L6–11](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L6-L11) `<module>`

**Tests cited** `TestEInvoice.test_request_data_for_different_shipping_dispatch_address`, `TestEInvoice.test_e_invoice_ship_to_gstin_outside_sandbox`, `TestEInvoice.test_e_invoice_for_same_buyer_and_ship_to_gstin`, `TestEInvoice.test_e_invoice_ship_to_gstin_in_sandbox`, `TestUtils.test_is_ship_to_gstin_applicable_rolls_over_in_ist`

**Audit** round 1 (before the re-read): incomplete, then corrected

---

<a id="i-einv-ewb-246"></a>

### I-EINV-EWB-246 · Invoice header envelope

`integration` · trigger `called-by:EInvoiceData.get_invoice_data` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Sandbox replaces the number with a random six-character string stripped of leading zeros or `test_invoice_no` in tests, then applies the matching identity routine. Version 1.1 groups scheme, supply, reverse charge and commerce registration under `TranDtls` and type, number and date under `DocDtls`. `SellerDtls` and `BuyerDtls` repeat legal name as trade name and carry registration, both lines, city, postal and state codes. Buyer also receives place of supply. Outside tests the sandbox draws each character independently from upper and lower case ASCII letters and digits. Removing leading zeros can shorten the transmitted number.

**Conditions**

- Sandbox replaces the number with a random six-character string stripped of leading zeros or `test_invoice_no` in tests, then applies the matching identity routine.

**Steps**

1. Sandbox replaces the number with a random six-character string stripped of leading zeros or `test_invoice_no` in tests, then applies the matching identity routine.
2. Version 1.1 groups scheme, supply, reverse charge and commerce registration under `TranDtls` and type, number and date under `DocDtls`.
3. `SellerDtls` and `BuyerDtls` repeat legal name as trade name and carry registration, both lines, city, postal and state codes.
4. Buyer also receives place of supply.

**Settings**

- GST Settings sandbox mode enables test identities and number substitution.

**Edge cases**

- Sandbox replaces the number with a random six-character string stripped of leading zeros or `test_invoice_no` in tests, then applies the matching identity routine.
- Outside tests the transmitted sandbox number is random on every build, so it does not match the invoice name stored in the system.

**Evidence** [e_invoice.py L1048–1093](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1048-L1093) `EInvoiceData.get_invoice_data`; [__init__.py L377–383](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/__init__.py#L377-L383) `<module>`; [transaction_data.py L39–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L39-L49) `<module>`

**Tests cited** `TestEInvoice.test_generate_e_invoice_with_goods_item`, `TestPurchaseInvoiceEInvoice.test_rcm_domestic_e_invoice_workflow`

---

<a id="i-einv-ewb-247"></a>

### I-EINV-EWB-247 · Invoice value blocks

`calculation` · trigger `called-by:EInvoiceData.get_invoice_data` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

`ValDtls` contains assessable, central, state and integrated amounts, combined cess, discount, rounding, other charges and base and foreign totals. `PayDtls` carries payee, mode, terms, paid, due and days. `RefDtls` holds preceding number and date. `EwbDtls` contains transporter ID and name, mode as text, distance, receipt number and date and vehicle number and type. A null transport mode converts to blank and is removed by generation cleanup. Numeric modes become text. The combined cess amount is rounded to two places after adding both rounded components under [I-EINV-EWB-219](/kb/rules/i-einv-ewb-2/#i-einv-ewb-219).

**Steps**

1. `ValDtls` contains assessable, central, state and integrated amounts, combined cess, discount, rounding, other charges and base and foreign totals.
2. `PayDtls` carries payee, mode, terms, paid, due and days.
3. `RefDtls` holds preceding number and date.
4. `EwbDtls` contains transporter ID and name, mode as text, distance, receipt number and date and vehicle number and type.

**Edge cases**

- Before transmission, `sanitize_data` removes every value that is empty (null, blank text, empty object or list) while keeping numeric zero. A preceding-document block, transport block or payment field with no values is therefore omitted entirely, and `TotInvValFc` is omitted when it is blank.

**Formula**

`CesVal` is the two-place rounded sum of cess and non-ad-valorem cess.

**Evidence** [e_invoice.py L1094–1135](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1094-L1135) `EInvoiceData.get_invoice_data`; [transaction_data.py L523–526](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L523-L526) `<module>`; [data.py L1213–1215](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L1213-L1215) `<module>`; [data.py L2956–2965](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/utils/data.py#L2956-L2965) `<module>`; [transaction_data.py L503–526](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L503-L526) `<module>`; [transaction_data.py L142–145](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L142-L145) `<module>`; [transaction_data.py L503–520](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L503-L520) `GSTTransactionData.sanitize_data`; [e_invoice.py L828–834](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L828-L834) `EInvoiceData.get_data`

**Tests cited** `TestEInvoice.test_generate_e_invoice_with_goods_item`, `TestEInvoice.test_refund_transaction_invoice_total`

**Audit** round 1 (before the re-read): faithful, then none-needed

---

<a id="i-einv-ewb-248"></a>

### I-EINV-EWB-248 · Optional invoice blocks

`integration` · trigger `called-by:EInvoiceData.get_invoice_data` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

Dispatch adds `DispDtls` with address title and postal details. Shipping adds `ShipDtls` with GSTIN, title as both names and postal details. Only foreign non-self-invoices add `ExpDtls`. `RCMIMP` puts the seller country code in `OrgCntry` on every line.

**Conditions**

- Dispatch adds `DispDtls` with address title and postal details.
- Shipping adds `ShipDtls` with GSTIN, title as both names and postal details.
- Only foreign non-self-invoices add `ExpDtls`.
- `RCMIMP` puts the seller country code in `OrgCntry` on every line.

**Steps**

1. Dispatch adds `DispDtls` with address title and postal details.
2. Shipping adds `ShipDtls` with GSTIN, title as both names and postal details.
3. Only foreign non-self-invoices add `ExpDtls`.
4. `RCMIMP` puts the seller country code in `OrgCntry` on every line.

**Evidence** [e_invoice.py L1137–1166](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1137-L1166) `EInvoiceData.get_invoice_data`; [e_invoice.py L13–16](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_invoice.py#L13-L16) `<module>`; [__init__.py L604–609](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L604-L609) `<module>`

**Tests cited** `TestEInvoice.test_request_data_for_different_shipping_dispatch_address`, `TestEInvoice.test_request_data_for_foreign_transactions`, `TestPurchaseInvoiceEInvoice.test_rcm_import_of_services`

---

<a id="i-einv-ewb-249"></a>

### I-EINV-EWB-249 · Sandbox sales identities

`defaulting` · trigger `called-by:EInvoiceData.set_sandbox_details` · applies to Sales Invoice, Purchase Invoice · India-specific · confidence high

For a non-self-invoice the sandbox overwrites seller and any dispatch with 02AMBPG7773M002, state 02 and postal code 171001. Overseas invoices with supply place 96-Other Countries stop there. Otherwise the buyer becomes 36AMBPG7773M002 in state 36 with postal code 500055. A non-`URP` shipping address uses the seller identity with postal code 173212. Positive integrated tax selects buyer state for supply, otherwise seller state.

**Conditions**

- For a non-self-invoice the sandbox overwrites seller and any dispatch with 02AMBPG7773M002, state 02 and postal code 171001.
- Otherwise the buyer becomes 36AMBPG7773M002 in state 36 with postal code 500055.
- A non-`URP` shipping address uses the seller identity with postal code 173212.
- Positive integrated tax selects buyer state for supply, otherwise seller state.
- This branch requires sandbox mode and a non-self-invoice. The foreign branch skips buyer and shipping substitutions.

**Steps**

1. For a non-self-invoice the sandbox overwrites seller and any dispatch with 02AMBPG7773M002, state 02 and postal code 171001.
2. Overseas invoices with supply place 96-Other Countries stop there.
3. Otherwise the buyer becomes 36AMBPG7773M002 in state 36 with postal code 500055.
4. A non-`URP` shipping address uses the seller identity with postal code 173212.
5. Positive integrated tax selects buyer state for supply, otherwise seller state.

**Settings**

- GST Settings sandbox mode enables test identities and number substitution.

**Edge cases**

- For a non-self-invoice the sandbox overwrites seller and any dispatch with 02AMBPG7773M002, state 02 and postal code 171001.
- Otherwise the buyer becomes 36AMBPG7773M002 in state 36 with postal code 500055.
- Positive integrated tax selects buyer state for supply, otherwise seller state.

**Evidence** [e_invoice.py L1168–1184](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1168-L1184) `EInvoiceData.set_sandbox_details`; [e_waybill.py L4–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/e_waybill.py#L4-L18) `<module>`; [e_invoice.py L1048–1057](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/e_invoice.py#L1048-L1057) `EInvoiceData.get_invoice_data`; [__init__.py L604–609](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L604-L609) `<module>`; [transaction_data.py L39–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/transaction_data.py#L39-L49) `<module>`

**Tests cited** `TestEInvoice.test_e_invoice_ship_to_gstin_in_sandbox`

---
