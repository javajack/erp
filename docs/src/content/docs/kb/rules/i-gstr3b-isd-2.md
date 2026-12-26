---
title: "I-GSTR3B-ISD: rules 121 to 240"
description: "Rule catalogue for GSTR-3B, input service distribution, ITC-04, bill of entry and return export, part 2 of 4."
sidebar:
  hidden: true
tableOfContents: false
pagefind: true
---


Part 2 of 4 for [GSTR-3B, input service distribution, ITC-04, bill of entry and return export](/kb/india-gst/i-gstr3b-isd/). Source: `resilient-tech/india-compliance` at `e5fa88154747`.

<a id="i-gstr3b-isd-121"></a>

### I-GSTR3B-ISD-121 · Require meaningful bulk turnover

`validation` · trigger `api:india_compliance.gst_india.utils.isd.bulk_create_isd_distribution_invoices` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item · India-specific · confidence high

Drop rows with a false numeric turnover before checking the separately supplied numeric total. Negative row values survive this filter. The remaining operation validates the source purchase.

**Conditions**

- The bulk table has been decoded.

**Refused when**

- An empty surviving table prompts for branches with turnover.
- A total at or below zero prompts for positive total turnover.

**Evidence** [isd.py L502–510](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L502-L510) `bulk_create_isd_distribution_invoices`

**Tests cited** `IntegrationTestISDBulkDistribution.test_pos_restricted_invoice_is_refused`, `IntegrationTestISDBulkDistribution.test_rows_without_turnover_are_dropped`, `IntegrationTestISDBulkDistribution.test_total_turnover_must_be_positive`

---

<a id="i-gstr3b-isd-122"></a>

### I-GSTR3B-ISD-122 · Construct branch drafts by eligibility

`defaulting` · trigger `api:india_compliance.gst_india.utils.isd.bulk_create_isd_distribution_invoices` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item · India-specific · confidence high

Fetch nonempty source groups for eligible then ineligible items. For every branch and group create a separate distribution with purchase company and billing address, requested date, branch address and turnover, supplied total and matching source rows. A purchase return sets credit-note mode. Only a populated non-Company type with a party activates party mode, otherwise clear both party fields.

**Conditions**

- The purchase is valid and the branch row survived filtering.

**Steps**

1. Collect nonempty eligible and ineligible purchase groups in that order.
2. For each retained branch, prepare an invoice per group with the supplied turnover and branch address.
3. Carry the purchase return indicator into credit-note mode and apply party fields only for an identified noncompany party.

**Edge cases**

- A purchase invoice with no item rows in either eligibility group creates no draft.
- Each draft goes through the normal insert checks. A return purchase invoice gives a credit note with no original distribution linked.
- The percentage set here is only initial, and no tax rows are supplied by this endpoint.

**Formula**

Initial percentage = branch turnover ÷ total turnover × 100, or zero without a denominator.

**Evidence** [isd.py L510–545](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L510-L545) `bulk_create_isd_distribution_invoices`

**Tests cited** `IntegrationTestISDBulkDistribution.test_one_draft_per_row_carrying_its_own_source_items`, `IntegrationTestISDBulkDistribution.test_against_party_rows_are_raised_against_the_party`

---

<a id="i-gstr3b-isd-123"></a>

### I-GSTR3B-ISD-123 · Isolate failed draft inserts

`state` · trigger `api:india_compliance.gst_india.utils.isd.bulk_create_isd_distribution_invoices` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item · India-specific · confidence high

Set a savepoint per attempt. A successful insert contributes its name. An exception rolls back to that savepoint, logs the address, records it once in the failed list and continues. Return both lists.

**Conditions**

- Each generated draft is ready to insert.

**Steps**

1. Create a savepoint before each draft insert and retain the names of successful inserts.
2. On failure restore that savepoint, log the failure, record the address once and continue.
3. Return the created names and failed addresses separately.

**Refused when**

- An unsavable draft is omitted and its address is reported as failed without losing earlier successes.

**Evidence** [isd.py L547–562](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L547-L562) `bulk_create_isd_distribution_invoices`; [isd.py L570–570](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L570-L570) `bulk_create_isd_distribution_invoices`

**Tests cited** `IntegrationTestISDBulkDistribution.test_an_unsavable_row_does_not_take_the_others_down`

---

<a id="i-gstr3b-isd-124"></a>

### I-GSTR3B-ISD-124 · Queue turnover independently of draft success

`automation` · trigger `api:india_compliance.gst_india.utils.isd.bulk_create_isd_distribution_invoices` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item · India-specific · confidence high

Collect company, GSTIN, state, numeric branch turnover and purchase posting date once before iterating eligibility groups. Queue the resulting list after commit, including addresses where insertion failed.

**Conditions**

- The bulk loop reaches a retained branch.

**Edge cases**

- The queued turnover is filed under the year before the purchase invoice posting date, while the dialog looked turnover up using the distribution posting date. The two can name different years.
- A row with negative turnover passes the initial filter and is queued as well.

**Evidence** [isd.py L517–526](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L517-L526) `bulk_create_isd_distribution_invoices`; [isd.py L564–568](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L564-L568) `bulk_create_isd_distribution_invoices`; [isd.js L97–106](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L97-L106) `<module>`; [isd.py L502–502](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L502-L502) `bulk_create_isd_distribution_invoices`

**Tests cited** `IntegrationTestISDBulkDistribution.test_turnover_is_enqueued_for_every_row_including_one_that_failed`

---

<a id="i-gstr3b-isd-125"></a>

### I-GSTR3B-ISD-125 · Persist branch turnover

`automation` · trigger `called-by:bulk_create_isd_distribution_invoices and ISDDistributionInvoice.on_submit, as a background job queued after commit` · applies to ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item · India-specific · confidence high

For every tuple use the previous fiscal year of its date or today. A supplied GSTIN overrides the state using its first two characters. Round amount at Turnover Record precision. For the same company and state with overlapping inclusive dates, replace only the amount. Otherwise insert the full period and identifiers. Saves and inserts bypass permission checks and log caught write failures. Each insert or save also runs the Turnover Record's own validation, which checks the GSTIN, refuses a GSTIN whose state differs from `gst_state`, refuses another record of the same company and state with an overlapping interval, and sets the `period_state` label. These refusals are caught with the other write errors, so the turnover is then not stored.

**Conditions**

- The background job receives turnover tuples.

**Steps**

1. Resolve the previous fiscal year and determine the state from registration when supplied.
2. Round the turnover and search the same company and state for an overlapping interval.
3. Replace only the amount on a match, otherwise create a record for the full interval. Log caught write errors.

**Refused when**

- The record validation refuses a GSTIN whose state differs from the chosen GST state; on this path the state is derived from a supplied GSTIN first, and any refusal is only logged.
- The record validation refuses a second record for the same company and state with an overlapping interval, naming the existing record; on this path the refusal is only logged.

**Edge cases**

- Only the insert or save is inside the error guard. A failure while resolving the fiscal year or the state stops the remaining tuples.

**Porting notes**

- The lookup and subsequent write are separate operations. A later tuple for the same state may overwrite the first.

**Evidence** [isd.py L573–582](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L573-L582) `_upsert_turnover_records`; [turnover_record.py L56–62](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.py#L56-L62) `<module>`; [turnover_record.py L78–116](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.py#L78-L116) `<module>`; [isd_distribution_invoice.py L58–62](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L58-L62) `ISDDistributionInvoice.on_submit`; [turnover_record.py L17–21](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.py#L17-L21) `TurnoverRecord.validate`; [turnover_record.py L23–25](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.py#L23-L25) `TurnoverRecord.set_period_state`; [turnover_record.py L27–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.py#L27-L35) `TurnoverRecord.validate_and_set_gst_state`; [turnover_record.py L37–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/turnover_record/turnover_record.py#L37-L53) `TurnoverRecord.validate_duplicate_record`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_turnover_record_is_upserted_on_submit`, `IntegrationTestISDBulkDistribution.test_turnover_is_enqueued_for_every_row_including_one_that_failed`

---

<a id="i-gstr3b-isd-126"></a>

### I-GSTR3B-ISD-126 · Recompute the distribution on validation

`state` · trigger `validate` · applies to ISD Distribution Invoice · India-specific · confidence high

The virtual field `party_address_copy` returns the value of `party_address`. On every validation the distributor sets precision and party fields, runs the invoice number warning, then checks, in order, the addresses, the turnover ratio, the source purchase, the agreement of total turnover with earlier distributions, the reversal link and the source rows. Only after these checks does the server recompute the distributed amounts from the turnover, replacing whatever the browser had calculated, then check accounts, rebuild taxes and totals and finally enforce the remaining distribution limits. The first refusal stops the sequence.

**Conditions**

- The distributor validates an invoice or credit note.

**Steps**

1. Prepare party and precision and check addresses.
2. Validate the source and share before calculating amounts.
3. Check accounts, rebuild totals and enforce remaining limits.

**Evidence** [isd_distribution_invoice.py L33–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L33-L34) `ISDDistributionInvoice.party_address_copy`; [isd_distribution_invoice.py L36–49](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L36-L49) `ISDDistributionInvoice.validate`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_credit_note_keeps_the_original_proportions_after_turnover_changes`

---

<a id="i-gstr3b-isd-127"></a>

### I-GSTR3B-ISD-127 · Warn about GST numbering

`naming` · trigger `validate` · applies to ISD Distribution Invoice · India-specific · confidence high

Validation of a distribution checks its document name against the GST numbering rule in warning mode, so it never blocks saving. A name longer than 16 characters produces one warning. A name that does not match `GST_INVOICE_NUMBER_FORMAT` produces another: the first character must be a letter or digit (not an underscore), and every later character must be an ASCII letter, ASCII digit, hyphen or slash. Both warnings are shown together when both fail.

**Conditions**

- The distribution name fails GST number validation.

**Evidence** [isd_distribution_invoice.py L39–39](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L39-L39) `ISDDistributionInvoice.validate`; [__init__.py L1245–1272](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1245-L1272) `<module>`; [__init__.py L1277–1277](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1277-L1277) `<module>`; [__init__.py L1483–1483](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1483-L1483) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr3b-isd-128"></a>

### I-GSTR3B-ISD-128 · Post and schedule branch turnover

`automation` · trigger `on_submit` · applies to ISD Distribution Invoice · India-specific · confidence high

Post ledger entries and refresh the purchase’s distributed percentage. Read recipient GSTIN and state from the cached party address and queue a turnover upsert after commit using branch turnover and the distribution posting date.

**Conditions**

- A distribution submits.

**Steps**

1. Post the voucher and update the distributed percentage on the purchase.
2. Read registration and state from the recipient address and schedule the turnover write after commit.

**Edge cases**

- The turnover write carries the distribution's own `posting_date` and `branch_turnover`, so a later submission for the same recipient state and period replaces the stored figure.
- Cancelling the distribution does not restore or remove the turnover figure written at submission.

**Evidence** [isd_distribution_invoice.py L51–62](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L51-L62) `ISDDistributionInvoice.on_submit`; [isd_distribution_invoice.py L70–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L70-L72) `ISDDistributionInvoice.on_cancel`; [isd.py L573–582](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L573-L582) `_upsert_turnover_records`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_turnover_record_is_upserted_on_submit`, `IntegrationTestISDDistributionInvoice.test_eligible_distribution_gl_entries`

---

<a id="i-gstr3b-isd-129"></a>

### I-GSTR3B-ISD-129 · Create the companion receipt

`automation` · trigger `on_submit` · applies to ISD Distribution Invoice · India-specific · confidence high

On submission of a distribution that is not against a party, and only when `auto_create_isd_recipient_invoice` is enabled in GST Settings, the system maps a recipient invoice from the distribution, inserts it and submits it in the same request, then shows an alert with a link to it. The setting is on by default. Insert and submit run without any permission bypass, and any refusal from them, including the refusal that a recipient invoice already exists for this distribution, propagates out of the distribution's submit hook. For distributions against a party, or with the setting off, no receipt is created automatically and it is left to the separate creation action `create_isd_recipient_invoice` ([I-GSTR3B-ISD-156](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-156)).

**Conditions**

- Party mode is off and GST Settings enables `auto_create_isd_recipient_invoice`.

**Settings**

- GST Settings `auto_create_isd_recipient_invoice` (default 1) enables automatic receipts for distributions that are not against a party.

**Refused when**

- A recipient invoice that is not cancelled (document status below 2) already refers to this distribution: the mapping is refused with a message that names the distribution, and the refusal propagates out of the distribution's submit hook.

**Porting notes**

- The receipt is created inline within the distribution's submission, so both share one transaction under the framework's usual request handling.

**Evidence** [isd_distribution_invoice.py L64–67](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L64-L67) `ISDDistributionInvoice.on_submit`; [isd_distribution_invoice.py L608–620](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L608-L620) `_create_isd_recipient_invoice`; [gst_settings.json L398–404](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L398-L404) `<module>`; [isd_distribution_invoice.py L573–581](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L573-L581) `_map_isd_recipient_invoice`; [isd_distribution_invoice.py L565–570](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L565-L570) `create_isd_recipient_invoice`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_eligible_distribution_gl_entries`

---

<a id="i-gstr3b-isd-130"></a>

### I-GSTR3B-ISD-130 · Remove the distribution from purchase progress

`state` · trigger `on_cancel` · applies to ISD Distribution Invoice · India-specific · confidence high

The shared controller reverses the voucher. The distribution then updates purchase progress with the current invoice explicitly excluded.

**Conditions**

- Distribution cancellation runs.

**Edge cases**

- The cancellation code exempts only GL Entry and Payment Ledger Entry from linked-document checks. Whether a submitted recipient invoice or credit note linked to this distribution blocks cancellation is left to the framework's own link check.
- The Turnover Record written at submission is not reverted.

**Evidence** [isd_distribution_invoice.py L70–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L70-L72) `ISDDistributionInvoice.on_cancel`; [isd_controller.py L452–454](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L452-L454) `ISDController.on_cancel`; [isd_controller.py L452–454](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L452-L454) `ISDController.on_cancel`; [isd_distribution_invoice.py L51–62](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L51-L62) `ISDDistributionInvoice.on_submit`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_cancel_reverses_gl_entries`

---

<a id="i-gstr3b-isd-131"></a>

### I-GSTR3B-ISD-131 · Publish distribution progress across eligibility groups

`calculation` · trigger `called-by:sync_distribution_percentage` · applies to ISD Distribution Invoice · India-specific · confidence high

Sum all other submitted distributed credit regardless of eligibility and add current distributed credit only when requested, by default on submission. Divide by total original tax over every purchase item and round at purchase percentage precision, defaulting to 100 for a zero base. If this displays 100 while numerator and denominator differ, reduce it by one last-place unit. Write directly to the purchase.

**Conditions**

- A distribution submits or cancels.

**Steps**

1. Combine prior submitted credit across eligibility groups and include current credit only when requested.
2. Calculate and round progress against all original purchase tax, using the full percentage for a zero base.
3. Compare the unrounded totals before accepting displayed completion and persist the corrected percentage.

**Edge cases**

- The raw inequality check also applies after the zero-base fallback.
- A purchase whose items carry no tax at all is set to 100 both on submission and on cancellation of its distributions.
- The completeness test compares the unrounded floating sums for exact inequality, so floating-point residue can leave a fully distributed purchase one last-place unit below 100.
- Expense is not part of the percentage. The denominator covers every purchase line of both eligibility classes, even lines that no distribution listed.

**Formula**

Percentage = rounded(100 × net credit ÷ original credit). False completion = rounded(100 − 10 raised to negative field precision).

**Evidence** [isd_distribution_invoice.py L74–103](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L74-L103) `ISDDistributionInvoice.sync_distribution_percentage`; [isd_distribution_invoice.py L53–53](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L53-L53) `ISDDistributionInvoice.on_submit`; [isd_distribution_invoice.py L72–72](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L72-L72) `ISDDistributionInvoice.on_cancel`; [isd_distribution_invoice.py L415–448](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L415-L448) `ISDDistributionInvoice.get_distributed_for_purchase_invoice`; [isd.py L167–194](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L167-L194) `_get_source_items_from_purchase_invoice`; [isd.py L33–35](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L33-L35) `sum_row_tax_by_type`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_distribution_percentage_covers_every_eligibility_group`

---

<a id="i-gstr3b-isd-132"></a>

### I-GSTR3B-ISD-132 · Respect the purchase posting date

`validation` · trigger `validate` · applies to ISD Distribution Invoice · India-specific · confidence high

A distribution may be posted on or after its purchase posting date. Time of day is discarded for this comparison.

**Conditions**

- The purchase passes distributor eligibility checks.

**Refused when**

- An earlier date identifies the purchase that would be distributed before posting.

**Evidence** [isd_distribution_invoice.py L105–115](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L105-L115) `ISDDistributionInvoice.validate_purchase_invoice`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_purchase_invoice_validations`

---

<a id="i-gstr3b-isd-133"></a>

### I-GSTR3B-ISD-133 · Warn on a later distribution month

`validation` · trigger `validate` · applies to ISD Distribution Invoice · India-specific · confidence high

An orange notice identifies the purchase date and explains the usual same-month timing under Rule 54. Matching months give no notice and a later month can proceed.

**Conditions**

- The posting dates differ after resetting their day to 1.

**Evidence** [isd_distribution_invoice.py L117–125](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L117-L125) `ISDDistributionInvoice.validate_purchase_invoice`

---

<a id="i-gstr3b-isd-134"></a>

### I-GSTR3B-ISD-134 · Keep purchase and distribution in one company

`validation` · trigger `validate` · applies to ISD Distribution Invoice · India-specific · confidence high

The purchase company must equal the distributing company regardless of party mode.

**Conditions**

- The purchase has been loaded.

**Refused when**

- A mismatch identifies the purchase as belonging to another company.

**Evidence** [isd_distribution_invoice.py L127–129](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L127-L129) `ISDDistributionInvoice.validate_purchase_invoice`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_purchase_invoice_validations`

---

<a id="i-gstr3b-isd-135"></a>

### I-GSTR3B-ISD-135 · Match the billed registration

`validation` · trigger `validate` · applies to ISD Distribution Invoice · India-specific · confidence high

The purchase company GSTIN must equal the GSTIN read from the cached distribution company address.

**Conditions**

- A distribution references a purchase.

**Refused when**

- A mismatch reports that the purchase uses another distributor registration.

**Evidence** [isd_distribution_invoice.py L130–134](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L130-L134) `ISDDistributionInvoice.validate_purchase_invoice`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_purchase_invoice_validations`

---

<a id="i-gstr3b-isd-136"></a>

### I-GSTR3B-ISD-136 · Distribute purchase returns as reversals

`validation` · trigger `validate` · applies to ISD Distribution Invoice · India-specific · confidence high

A returned purchase requires a credit note. This guard does not prohibit credit notes against ordinary purchases.

**Conditions**

- The purchase return indicator converts to true.

**Refused when**

- A normal distribution for a return prompts for a credit note.

**Evidence** [isd_distribution_invoice.py L135–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L135-L140) `ISDDistributionInvoice.validate_purchase_invoice`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_return_purchase_invoice_is_distributed_as_a_credit_note`, `IntegrationTestISDDistributionInvoice.test_return_and_credit_note_must_agree`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr3b-isd-137"></a>

### I-GSTR3B-ISD-137 · Freeze total turnover across distributions

`validation` · trigger `validate` · applies to ISD Distribution Invoice · India-specific · confidence high

Compare earlier and proposed total turnover after rounding both to the current field precision. No earlier nonzero denominator or equal rounded values pass.

**Conditions**

- Another submitted distribution exists for the purchase and its retrieved total is truthy.

**Refused when**

- A changed denominator reports the earlier amount required for that purchase.

**Edge cases**

- The earlier value can come from any other submitted distribution of the purchase, including a credit note or one of the other eligibility class, so all of them share one total turnover. Drafts and cancelled documents are ignored.

**Porting notes**

- A single value is read without ordering or an explicit lock.

**Evidence** [isd_distribution_invoice.py L142–158](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L142-L158) `ISDDistributionInvoice.validate_total_turnover`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_turnover_and_ratio_validations`

---

<a id="i-gstr3b-isd-138"></a>

### I-GSTR3B-ISD-138 · Validate reversal link direction

`validation` · trigger `validate` · applies to ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

Only a credit note may link to an original and it cannot link to itself. If both conditions pass the controller checks for another credit note. An absent reference skips these checks.

**Conditions**

- Either invoice supplies `credit_note_against`.

**Refused when**

- An ordinary distribution with a reference is rejected because the link requires a credit note.
- A distribution referencing itself is rejected as its own reversal.
- A regular receipt with an original reference is rejected because the link requires a credit note.
- A receipt referencing itself is rejected as its own reversal.

**Evidence** [isd_distribution_invoice.py L160–170](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L160-L170) `ISDDistributionInvoice.validate_credit_note_against`; [isd_recipient_invoice.py L88–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L88-L98) `ISDRecipientInvoice.validate_credit_note_against`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_only_one_credit_note_per_distribution`, `IntegrationTestISDRecipientInvoice.test_credit_note_against_is_validated`, `IntegrationTestISDRecipientInvoice.test_only_one_credit_note_per_recipient_invoice`

---

<a id="i-gstr3b-isd-139"></a>

### I-GSTR3B-ISD-139 · Require a submitted original

`validation` · trigger `validate` · applies to ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

Each controller looks up an invoice of its own type. Only submitted originals which are not themselves credit notes qualify.

**Conditions**

- A reversal reference was supplied.

**Refused when**

- A missing or unsubmitted distribution is reported as unsubmitted.
- A distribution reversal cannot itself be reversed.
- A missing or unsubmitted receipt is reported as unsubmitted.
- A receipt reversal cannot itself be reversed.

**Evidence** [isd_distribution_invoice.py L172–185](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L172-L185) `ISDDistributionInvoice.validate_credit_note_against`; [isd_recipient_invoice.py L100–113](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L100-L113) `ISDRecipientInvoice.validate_credit_note_against`

**Tests cited** `IntegrationTestISDRecipientInvoice.test_credit_note_against_is_validated`

---

<a id="i-gstr3b-isd-140"></a>

### I-GSTR3B-ISD-140 · Keep the original purchase

`validation` · trigger `validate` · applies to ISD Distribution Invoice · India-specific · confidence high

The linked distribution must have drawn its credit from exactly the same purchase as the current note.

**Conditions**

- A distribution credit note points to an original.

**Refused when**

- A different purchase produces an error identifying the incompatible original.

**Edge cases**

- The check does not compare the eligibility class, posting dates, branch turnover or the distribution ratio between the credit note and the original.

**Evidence** [isd_distribution_invoice.py L186–191](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L186-L191) `ISDDistributionInvoice.validate_credit_note_against`; [isd_distribution_invoice.py L172–177](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L172-L177) `ISDDistributionInvoice.validate_credit_note_against`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_credit_note_over_reversal_is_rejected`

---

<a id="i-gstr3b-isd-141"></a>

### I-GSTR3B-ISD-141 · Preserve both original registrations

`validation` · trigger `validate` · applies to ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

The original company and party GSTIN pair must equal the current pair in the same order. The check compares both positions even if a value is absent.

**Conditions**

- A credit note references a distribution or receipt of its own type.

**Refused when**

- A distribution pair mismatch reports a different original registration pair.
- A receipt pair mismatch reports the incompatible original receipt.

**Evidence** [isd_distribution_invoice.py L193–196](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L193-L196) `ISDDistributionInvoice.validate_credit_note_against`; [isd_recipient_invoice.py L114–117](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L114-L117) `ISDRecipientInvoice.validate_credit_note_against`

**Tests cited** `IntegrationTestISDRecipientInvoice.test_credit_note_against_is_validated`

---

<a id="i-gstr3b-isd-142"></a>

### I-GSTR3B-ISD-142 · Scope purchase detail matching

`validation` · trigger `validate` · applies to ISD Distribution Invoice · India-specific · confidence high

Query purchase items for the selected purchase, matching integer eligibility and any item code present among the distribution rows. Index results by line name. For every missing reference collect row index and code or purchase detail. These errors take precedence over duplicates and totals.

**Conditions**

- The distribution has source rows to check.

**Refused when**

- Unresolved references are reported together as rows outside the purchase.

**Edge cases**

- Membership uses the pooled codes. The query cannot detect an omitted code absent from every submitted source row.
- Lines of the other eligibility class are not loaded, so a source row pointing at one is refused as not belonging to the purchase.
- Item codes are matched by membership in the list of submitted codes. A purchase line without an item code may therefore fail to match, depending on how the empty code is stored.
- When every line of one item code is left out, the omission passes. The distribution limit then uses only the totals of the listed rows ([I-GSTR3B-ISD-146](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-146)), while the purchase percentage still counts all lines ([I-GSTR3B-ISD-131](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-131)).

**Open questions**

- Can a purchase line with no item code ever be distributed? A database membership test against a null value matches nothing.

**Evidence** [isd_distribution_invoice.py L198–231](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L198-L231) `ISDDistributionInvoice.validate_source_items`; [isd_distribution_invoice.py L250–254](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L250-L254) `ISDDistributionInvoice.validate_source_items`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_source_item_validations`

---

<a id="i-gstr3b-isd-143"></a>

### I-GSTR3B-ISD-143 · Enforce one entry per selected purchase line

`validation` · trigger `validate` · applies to ISD Distribution Invoice · India-specific · confidence high

Track each valid purchase detail once. A repeated key skips amount checking. After invalid links, reject repeated keys before checking for loaded purchase rows missing from the seen set. Sort omissions by purchase index and key.

**Conditions**

- The purchase detail is in the loaded set.

**Refused when**

- Duplicates report repeated items with their indices.
- Unrepresented loaded purchase rows produce a sorted missing-item list.

**Evidence** [isd_distribution_invoice.py L226–236](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L226-L236) `ISDDistributionInvoice.validate_source_items`; [isd_distribution_invoice.py L256–272](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L256-L272) `ISDDistributionInvoice.validate_source_items`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_source_item_validations`

---

<a id="i-gstr3b-isd-144"></a>

### I-GSTR3B-ISD-144 · Match source amounts to the purchase

`validation` · trigger `validate` · applies to ISD Distribution Invoice · India-specific · confidence high

At source precision compare each original tax total against its purchase component and original expense against base net amount. Mismatches are collected even for expense and reported after membership checks.

**Conditions**

- A referenced row is valid and has not already appeared.

**Refused when**

- Any difference produces a table with row, component, purchase value and submitted value.

**Evidence** [isd_distribution_invoice.py L220–220](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L220-L220) `ISDDistributionInvoice.validate_source_items`; [isd_distribution_invoice.py L238–248](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L238-L248) `ISDDistributionInvoice.validate_source_items`; [isd_distribution_invoice.py L274–279](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L274-L279) `ISDDistributionInvoice.validate_source_items`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_source_item_validations`, `IntegrationTestISDDistributionInvoice.test_credit_note_totals_follow_the_source_document`

---

<a id="i-gstr3b-isd-145"></a>

### I-GSTR3B-ISD-145 · Sum earlier allocations

`calculation` · trigger `called-by:get_distribution_surplus` · applies to ISD Distribution Invoice · India-specific · confidence high

Join source rows by parent name and sum the five distributed taxes and expense separately with nulls contributing zero. By default limit results to matching integer eligibility. Suppressing that flag combines both pools.

**Conditions**

- The distribution belongs to the same purchase, is submitted and has another name.

**Porting notes**

- There is no explicit row lock or child parent-type filter in this aggregation.

**Formula**

Prior ITC = sum of component amounts across matching rows. Prior expense = sum of their distributed expenses.

**Evidence** [isd_distribution_invoice.py L415–448](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L415-L448) `ISDDistributionInvoice.get_distributed_for_purchase_invoice`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_over_distribution_is_rejected`, `IntegrationTestISDDistributionInvoice.test_distribution_percentage_covers_every_eligibility_group`

---

<a id="i-gstr3b-isd-146"></a>

### I-GSTR3B-ISD-146 · Measure signed excess credit and expense

`calculation` · trigger `called-by:clamp_to_distribution_limits` · applies to ISD Distribution Invoice · India-specific · confidence high

Sum current distributed taxes and expenses independently. A credit note linked to an original uses that invoice’s header totals as limits and zero prior usage. Otherwise take original totals on the current rows as limits and add previously distributed amounts. Measure the excess in absolute magnitude and round at source precision. Negate excesses for credit notes and suppress expense excess when sharing is off.

**Conditions**

- The distribution has source items.

**Steps**

1. Sum current tax and expense separately and choose original limits according to the reversal reference.
2. Include prior usage only when the note is not reversing a linked original.
3. Calculate nonnegative excess magnitudes, round, apply the note sign and suppress disabled expense adjustments.

**Settings**

- GST Settings `distribute_expense_with_isd_credit` enables the expense limit.

**Edge cases**

- For a credit note without `credit_note_against`, earlier signed amounts and the note's negative amounts are netted and the magnitude is compared with the purchase totals, so the net distributed figure may go below zero down to the negated total without being treated as excess.
- For a linked credit note only the original's `total_tax` and `total_expense` limit the reversal; other reductions of the same purchase are not counted.
- For other documents, earlier amounts are those of the same eligibility class only, and the purchase limit is the sum of the totals on the current rows.

**Formula**

Each surplus = sign × rounded(max(0, abs(prior + current) − abs(limit))).

**Evidence** [isd_distribution_invoice.py L316–348](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L316-L348) `ISDDistributionInvoice.get_distribution_surplus`; [isd.py L107–108](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L107-L108) `distribute_expense_with_isd_credit`; [isd_distribution_invoice.py L440–441](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L440-L441) `ISDDistributionInvoice.get_distributed_for_purchase_invoice`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_over_distribution_is_rejected`, `IntegrationTestISDDistributionInvoice.test_credit_note_over_reversal_is_rejected`, `IntegrationTestISDDistributionInvoice.test_unlinked_credit_notes_cannot_exceed_the_invoice`

---

<a id="i-gstr3b-isd-147"></a>

### I-GSTR3B-ISD-147 · Reject excess beyond rounding tolerance

`validation` · trigger `validate` · applies to ISD Distribution Invoice · India-specific · confidence high

The validator checks the absolute credit and expense excess separately. Either amount above 0.5 stops processing. Equality remains eligible for adjustment and zero excess needs no change.

**Conditions**

- Rows exist and either calculated surplus is nonzero.

**Refused when**

- An excess beyond tolerance identifies the purchase, both excess amounts at source precision and the need to review turnover.

**Evidence** [isd_distribution_invoice.py L282–306](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L282-L306) `ISDDistributionInvoice.clamp_to_distribution_limits`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_over_distribution_is_rejected`, `IntegrationTestISDDistributionInvoice.test_credit_note_over_reversal_is_rejected`, `IntegrationTestISDDistributionInvoice.test_unlinked_credit_notes_cannot_exceed_the_invoice`

---

<a id="i-gstr3b-isd-148"></a>

### I-GSTR3B-ISD-148 · Recompute after a small adjustment

`state` · trigger `validate` · applies to ISD Distribution Invoice · India-specific · confidence high

When a surplus stays within the tolerance, the distributor first reduces the credit by tax type if there is a credit surplus, then reduces the distributed expense if there is an expense surplus. It then rebuilds the tax rows and header totals and recomputes the provisional amount from the reduced figures. When neither surplus exists, or there are no source rows, nothing is recalculated.

**Conditions**

- A nonempty document has a tolerated surplus.

**Refused when**

- If the reduction brings a tax head that already has a nonzero row to zero at source precision, the rebuild of the taxes table refuses the save as an invalid tax entry for that head.

**Evidence** [isd_distribution_invoice.py L282–288](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L282-L288) `ISDDistributionInvoice.clamp_to_distribution_limits`; [isd_distribution_invoice.py L308–314](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L308-L314) `ISDDistributionInvoice.clamp_to_distribution_limits`; [isd_controller.py L397–416](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L397-L416) `ISDController.set_tax_totals`; [isd_controller.py L440–449](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L440-L449) `ISDController.set_provisional_values`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_clamp_reduces_the_source_heads_whichever_way_the_credit_converts`, `IntegrationTestISDDistributionInvoice.test_expense_clamp_spreads_across_rows`

---

<a id="i-gstr3b-isd-149"></a>

### I-GSTR3B-ISD-149 · Reserve each cess share of the excess

`calculation` · trigger `called-by:clamp_to_distribution_limits` · applies to ISD Distribution Invoice · India-specific · confidence high

Process ordinary cess then specific cess. For each nonzero absolute component sum, compute a proportional share of the original signed excess and round it at source precision. Subtract each from the remaining balance with rounding. Assign the remainder to GST. A zero overall sum yields no shares.

**Conditions**

- The absolute sum of distributed tax is nonzero.

**Steps**

1. Obtain the absolute aggregate tax and stop if it vanishes.
2. Calculate both cess cuts against the original surplus, reducing the rounded remainder after each cut.
3. Assign the remaining surplus to ordinary GST.

**Formula**

Cess share = rounded(surplus × abs(sum of that cess) ÷ abs(sum of distributed tax)).

**Evidence** [isd_distribution_invoice.py L350–368](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L350-L368) `ISDDistributionInvoice.get_surplus_by_tax_type`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_cess_gives_up_its_own_share_of_the_surplus`

---

<a id="i-gstr3b-isd-150"></a>

### I-GSTR3B-ISD-150 · Reduce converted and original components independently

`calculation` · trigger `called-by:clamp_itc_surplus` · applies to ISD Distribution Invoice · India-specific · confidence high

For ordinary GST, adjust distributed IGST interstate or both local components otherwise. Independently adjust both original local tax balances if original CGST is nonzero, or IGST otherwise. Cess adjusts only its own head. Divide equally across each selected set, using source precision for distributed shares and tax precision for tax shares and revised tax balances.

**Conditions**

- Credit surplus has been split by type.

**Edge cases**

- Each half of a CGST and SGST cut is rounded separately and no remainder is carried, so the pair stays equal and the total cut can differ from the surplus by a minor unit.
- The choice of source heads is made once: if the aggregate CGST being credited is nonzero the whole ordinary surplus goes to CGST and SGST, even if some source rows also carry IGST.
- On a credit note both the surplus and the amounts are negative, so subtraction moves them towards zero.
- Row amounts are reduced at source precision and tax-table amounts at tax precision, so the two can differ slightly after clamping.

**Formula**

Per-head cut = rounded(component excess ÷ selected head count). Revised tax balance = rounded(old balance − cut).

**Evidence** [isd_distribution_invoice.py L370–390](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L370-L390) `ISDDistributionInvoice.clamp_itc_surplus`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_clamp_reduces_the_source_heads_whichever_way_the_credit_converts`, `IntegrationTestISDDistributionInvoice.test_cess_gives_up_its_own_share_of_the_surplus`

---

<a id="i-gstr3b-isd-151"></a>

### I-GSTR3B-ISD-151 · Spread each cut over contributing rows

`calculation` · trigger `called-by:clamp_itc_surplus` · applies to ISD Distribution Invoice · India-specific · confidence high

For the chosen distributed field, visit nonzero rows in source order. Weight each except the last by its absolute amount over the absolute signed sum. The last takes the remaining cut. Round shares, updated values and running remainder at source precision. Skip a zero cut or cancelling total.

**Conditions**

- The signed reduction and the absolute sum of nonzero field values are both nonzero.
- The routine is used for tax fields during the credit clamp and for the distributed expense during the expense clamp.

**Steps**

1. Collect contributing rows for the field and check that both the signed sum and requested cut are nonzero.
2. Apply rounded proportional cuts in source order while tracking the remaining reduction.
3. Give the last contributing row the remaining cut.

**Formula**

Share = rounded(surplus × abs(row) ÷ abs(sum of rows)). New value = rounded(old value − share).

**Evidence** [isd_distribution_invoice.py L392–413](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L392-L413) `ISDDistributionInvoice.reduce_distributed_amount`; [isd_distribution_invoice.py L308–311](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L308-L311) `ISDDistributionInvoice.clamp_to_distribution_limits`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_expense_clamp_spreads_across_rows`

---

<a id="i-gstr3b-isd-152"></a>

### I-GSTR3B-ISD-152 · Select an intercompany address

`defaulting` · trigger `called-by:apply_against_party_overrides` · applies to ISD Distribution Invoice · India-specific · confidence high

Return the first permitted enabled address matching GSTIN and all extra filters. Prefer primary addresses then order by name. A blank registration or empty result yields null.

**Conditions**

- A GSTIN is available.

**Evidence** [isd_distribution_invoice.py L451–470](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L451-L470) `_guess_address`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_against_party_recipient_invoice_is_created`

---

<a id="i-gstr3b-isd-153"></a>

### I-GSTR3B-ISD-153 · Resolve the receiving company and reverse party

`defaulting` · trigger `called-by:apply_against_party_overrides` · applies to ISD Distribution Invoice · India-specific · confidence high

Resolve the represented company from the original party. Find the distributing registration on an ISD address linked outside Company and use a noncompany dynamic link there for the new party if found. Find the receiving registration on a non-ISD address linked to the represented company. Missing links can leave the new party empty.

**Conditions**

- The distribution uses party mode.

**Refused when**

- A party without a represented company stops intercompany receipt creation.

**Evidence** [isd_distribution_invoice.py L473–509](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L473-L509) `apply_against_party_overrides`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_against_party_recipient_invoice_is_created`

---

<a id="i-gstr3b-isd-154"></a>

### I-GSTR3B-ISD-154 · Replace foreign accounting defaults

`defaulting` · trigger `called-by:apply_against_party_overrides` · applies to ISD Distribution Invoice · India-specific · confidence high

Set company, party mode, resolved party and swapped addresses. Use the new company cost center on header and rows, clear projects and provisional account and set row expense heads to the new default expense account only when sharing expenses. Otherwise clear those heads.

**Conditions**

- The receipt is being mapped to the represented company.

**Settings**

- GST Settings `distribute_expense_with_isd_credit` enables the recipient expense default.

**Edge cases**

- Only cost center and project are reset; any other accounting dimension values carried over by the mapping are not touched by this routine.
- The cleared provisional account is filled later by the recipient's own validation ([I-GSTR3B-ISD-086](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-086)).

**Evidence** [isd_distribution_invoice.py L513–540](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L513-L540) `apply_against_party_overrides`; [isd.py L107–108](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L107-L108) `distribute_expense_with_isd_credit`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_against_party_recipient_invoice_is_created`

---

<a id="i-gstr3b-isd-155"></a>

### I-GSTR3B-ISD-155 · Invert roles on receipt mapping

`defaulting` · trigger `called-by:_map_isd_recipient_invoice` · applies to ISD Distribution Invoice · India-specific · confidence high

Set the distribution reference and source posting date, empty taxes and swap company and party addresses. For a linked credit note find the submitted ordinary recipient referencing its original distribution for the receipt reversal link. Apply intercompany overrides only in party mode.

**Conditions**

- The source distribution is mapped.

**Steps**

1. Carry the date and distribution reference, clear the taxes and exchange the address roles.
2. For a linked reversal look up the ordinary receipt of the original distribution.
3. Replace the receiving company defaults only in party mode.

**Edge cases**

- If no submitted ordinary receipt refers to the original distribution, the recipient credit note is left without `credit_note_against`. If several match, the lookup applies no explicit ordering.
- In party mode the swapped addresses are then replaced by the addresses found for the receiving company ([I-GSTR3B-ISD-153](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-153)).

**Evidence** [isd_distribution_invoice.py L543–562](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L543-L562) `set_missing_values`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_against_party_recipient_invoice_is_created`, `IntegrationTestISDRecipientInvoice.test_reference_reconciliation_passes`

---

<a id="i-gstr3b-isd-156"></a>

### I-GSTR3B-ISD-156 · Authorize receipt mapping

`permission` · trigger `api:india_compliance.gst_india.doctype.isd_distribution_invoice.isd_distribution_invoice.create_isd_recipient_invoice` · applies to ISD Distribution Invoice · India-specific · confidence high

Check read access to the named distributor invoice and creation rights on the recipient type before returning a mapped document.

**Conditions**

- The caller requests a recipient from a distribution.

**Refused when**

- A denied distribution read check blocks mapping.
- Missing recipient creation rights block mapping.

**Evidence** [isd_distribution_invoice.py L565–570](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L565-L570) `create_isd_recipient_invoice`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_against_party_recipient_invoice_is_created`

---

<a id="i-gstr3b-isd-157"></a>

### I-GSTR3B-ISD-157 · Reserve a single mapped receipt

`validation` · trigger `called-by:_map_isd_recipient_invoice` · applies to ISD Distribution Invoice · India-specific · confidence high

Search for any recipient with this distribution reference and status below 2. Even a draft blocks another mapping while a cancelled receipt does not.

**Conditions**

- A receipt mapping is requested.

**Refused when**

- An existing live receipt reports that the distribution already has a recipient.

**Evidence** [isd_distribution_invoice.py L573–581](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L573-L581) `_map_isd_recipient_invoice`

---

<a id="i-gstr3b-isd-158"></a>

### I-GSTR3B-ISD-158 · Map the submitted distributor voucher

`integration` · trigger `called-by:_map_isd_recipient_invoice` · applies to ISD Distribution Invoice · India-specific · confidence high

The mapping copies each same-named header and source-row field that has a value, except fields marked no-copy, child tables without an eligible mapping, system fields and the listed exclusions: `naming_series`, `amended_from`, `purchase_invoice` and `credit_note_against` on the header and `purchase_invoice_item` on rows. The receipt defaults then run and the mapped document is returned without being saved. The framework requires create permission on the new document and read permission on the source distribution. The automatic path on submission ([I-GSTR3B-ISD-129](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-129)) takes the same mapped document and then calls `recipient.insert` and `recipient.submit`, whereas the explicit action leaves saving to the user. After the automatic submission a brief on-screen alert links the new receipt.

**Conditions**

- The source is submitted and no duplicate blocked mapping.

**Refused when**

- The mapper refuses an unsubmitted source distribution.
- A user without create permission on the receipt, or without read permission on the source distribution, is refused by the framework mapper.

**Evidence** [isd_distribution_invoice.py L583–605](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L583-L605) `_map_isd_recipient_invoice`; [mapper.py L192–243](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L192-L243) `map_fields`; [mapper.py L92–101](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L92-L101) `get_mapped_doc`; [isd_distribution_invoice.py L608–620](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L608-L620) `_create_isd_recipient_invoice`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_against_party_recipient_invoice_is_created`

---

<a id="i-gstr3b-isd-159"></a>

### I-GSTR3B-ISD-159 · Prepare a distribution credit note

`integration` · trigger `api:india_compliance.gst_india.doctype.isd_distribution_invoice.isd_distribution_invoice.create_credit_note` · applies to ISD Distribution Invoice · India-specific · confidence high

Map a submitted ordinary distribution to the same type with its source items, excluding series and amendment link. Mark it as a credit note and point it to the source. The mapping returns a document without saving it.

**Conditions**

- The caller can read the original and create distributions.

**Refused when**

- Read denial prevents access to the original.
- Create denial blocks the new note.
- The mapper rejects an unsubmitted source or a source already marked as a credit note.

**Edge cases**

- Fields marked no-copy are not carried over, among them `posting_date`, which therefore takes its default of today.
- Source rows are copied with their purchase line keys and original positive amounts; validation recomputes them with the credit note's negative sign.
- An existing credit note against the source is not checked here; it is refused when the new note is validated ([I-GSTR3B-ISD-098](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-098)).

**Evidence** [isd_distribution_invoice.py L623–627](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L623-L627) `create_credit_note`; [isd_distribution_invoice.py L628–630](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L628-L630) `create_credit_note.set_missing_values`; [isd_distribution_invoice.py L632–646](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.py#L632-L646) `create_credit_note`; [mapper.py L192–243](https://github.com/frappe/frappe/blob/1e59ebb8121933131de8bea83d58e8e6c80ac43b/frappe/model/mapper.py#L192-L243) `map_fields`; [isd_distribution_invoice.json L139–148](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.json#L139-L148) `<module>`

**Tests cited** `IntegrationTestISDDistributionInvoice.test_credit_note_totals_follow_the_source_document`, `IntegrationTestISDDistributionInvoice.test_credit_note_keeps_the_original_proportions_after_turnover_changes`

---

<a id="i-gstr3b-isd-160"></a>

### I-GSTR3B-ISD-160 · Expose recipient filing status

`state` · trigger `onload` · applies to ISD Recipient Invoice · India-specific · confidence high

The virtual address copy mirrors company address. Load exposes whether the company registration and claim period have a Filed GSTR3B log. Deferred periods yield false. Without a period or submitted status the flag is omitted.

**Conditions**

- The recipient is submitted and has a claim period.

**Evidence** [isd_recipient_invoice.py L22–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L22-L23) `ISDRecipientInvoice.company_address_copy`; [isd_recipient_invoice.py L25–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L25-L33) `ISDRecipientInvoice.onload`; [itc_claim.py L34–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L34-L34) `<module>`; [itc_claim.py L232–238](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L232-L238) `<module>`

**Tests cited** `IntegrationTestISDRecipientInvoice.test_itc_claim_period_change_to_filed_period_warns`, `TestITCClaim.test_is_gstr3b_filed_deferred`

---

<a id="i-gstr3b-isd-161"></a>

### I-GSTR3B-ISD-161 · Validate receipt before refreshing reconciliation

`state` · trigger `validate` · applies to ISD Recipient Invoice · India-specific · confidence high

The recipient initializes precision and party fields and checks addresses. It checks amount signs, reversal, distribution reference and external identity before accounts and taxes. It sets or validates the claim and resets matching to Unreconciled only on drafts.

**Conditions**

- The recipient validates a receipt or credit note.

**Steps**

1. Prepare precision and party data and validate the address pair.
2. Check component directions, the original document, the distribution link and manual identity as applicable.
3. Validate accounts, calculate taxes, process the claim and reset draft matching.

**Refused when**

- A receipt that names an original in `credit_note_against` but is not flagged `is_credit_note` is refused ([I-GSTR3B-ISD-138](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-138)).
- A receipt whose `credit_note_against` is its own name is refused ([I-GSTR3B-ISD-138](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-138)).
- An original receipt that is missing or not submitted is refused ([I-GSTR3B-ISD-139](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-139)).
- An original receipt that is itself a credit note is refused ([I-GSTR3B-ISD-139](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-139)).
- An original receipt with a different `company_gstin` and `party_gstin` pair is refused ([I-GSTR3B-ISD-141](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-141)).

**Edge cases**

- This sequence omits the distribution turnover validator.
- A submitted receipt that is edited runs only the claim-period check through `validate_itc_claim_period_on_update_after_submit` ([I-GSTR3B-ISD-059](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-059)).

**Evidence** [isd_recipient_invoice.py L35–48](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L35-L48) `ISDRecipientInvoice.validate`; [isd_recipient_invoice.py L88–117](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L88-L117) `ISDRecipientInvoice.validate_credit_note_against`; [isd_recipient_invoice.py L50–51](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L50-L51) `ISDRecipientInvoice.before_update_after_submit`

**Tests cited** `IntegrationTestISDRecipientInvoice.test_itc_claim_period_auto_set_on_submit`, `IntegrationTestISDRecipientInvoice.test_itc_claim_period_deferred_is_retained`

---

<a id="i-gstr3b-isd-162"></a>

### I-GSTR3B-ISD-162 · Release recipient matches

`state` · trigger `on_cancel` · applies to ISD Recipient Invoice · India-specific · confidence high

After shared reversal the controller clears match status and both link fields on GST Inward Supply records matching this receipt type and name. It resets the action to No Action.

**Conditions**

- The receipt is cancelled.

**Evidence** [isd_recipient_invoice.py L53–54](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L53-L54) `ISDRecipientInvoice.on_submit`; [isd_recipient_invoice.py L57–70](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L57-L70) `ISDRecipientInvoice.on_cancel`; [isd_controller.py L452–454](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L452-L454) `ISDController.on_cancel`

**Tests cited** `IntegrationTestISDRecipientInvoice.test_recipient_cancel_reverses_gl_entries`

---

<a id="i-gstr3b-isd-163"></a>

### I-GSTR3B-ISD-163 · Post the recipient on submission

`posting` · trigger `on_submit` · applies to ISD Recipient Invoice · India-specific · confidence high

Submission sends the recipient rows to the ledger service without merging. An empty set produces no posting.

**Conditions**

- The recipient submits and the shared builder returns ledger rows.

**Ledger effects**

| Ledger | Debit | Credit | Amount | On reversal |
|---|---|---|---|---|
| general | Input GST accounts of the receipt, or the GST expense account for an unregistered recipient | ISD provisional account | Received tax amounts in company currency; distributed expense and ineligible credit adjustments follow the shared ledger rules | Cancellation reverses the voucher entries. |

**Evidence** [isd_recipient_invoice.py L53–54](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L53-L54) `ISDRecipientInvoice.on_submit`; [isd_controller.py L467–472](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L467-L472) `ISDController.make_gl_entries`; [isd_controller.py L554–581](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L554-L581) `ISDController.add_tax_gl_entries`

**Tests cited** `IntegrationTestISDRecipientInvoice.test_manual_recipient_gl_entries`, `IntegrationTestISDRecipientInvoice.test_recipient_cancel_reverses_gl_entries`

---

<a id="i-gstr3b-isd-164"></a>

### I-GSTR3B-ISD-164 · Check every received amount’s direction

`validation` · trigger `validate` · applies to ISD Recipient Invoice · India-specific · confidence high

The five distributed GST components and distributed expense must each be nonpositive on a credit note and nonnegative otherwise. Zero passes in either direction. A net total cannot mask an incorrect sign.

**Conditions**

- Each received source row is examined independently.

**Refused when**

- A positive reversal component identifies the row and field requiring a negative sign.
- A negative regular component identifies the row and field requiring a positive sign.

**Edge cases**

- Rows are examined in order, and for each row the five taxes and then expense; only the first offending value is reported.
- Expense is checked even when expense distribution is switched off, because this check runs before totals zero it.
- Amounts are compared without any rounding.

**Evidence** [isd_recipient_invoice.py L72–86](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L72-L86) `ISDRecipientInvoice.validate_credit_note_direction`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`

**Tests cited** `IntegrationTestISDRecipientInvoice.test_manual_credit_note_must_reverse_credit`, `IntegrationTestISDRecipientInvoice.test_credit_note_reverses_every_distributed_amount`, `IntegrationTestISDRecipientInvoice.test_credit_note_direction_is_checked_row_by_row`

---

<a id="i-gstr3b-isd-165"></a>

### I-GSTR3B-ISD-165 · Identify manual receipts

`validation` · trigger `validate` · applies to ISD Recipient Invoice · India-specific · confidence high

A manually entered receipt requires `external_isd_invoice_number` for matching. A local distribution reference bypasses the external number checks.

**Conditions**

- The document lacks a distribution reference.

**Refused when**

- A blank number prompts for the distributor’s invoice number.

**Evidence** [isd_recipient_invoice.py L119–128](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L119-L128) `ISDRecipientInvoice.validate_external_isd_invoice_number`

**Tests cited** `IntegrationTestISDRecipientInvoice.test_external_isd_invoice_number_identifies_a_manual_invoice`

---

<a id="i-gstr3b-isd-166"></a>

### I-GSTR3B-ISD-166 · Detect duplicate manual receipts

`validation` · trigger `validate` · applies to ISD Recipient Invoice · India-specific · confidence high

Look for a different noncancelled recipient with identical party GSTIN, external number, credit-note flag and integer ineligibility flag. The lookup includes drafts and does not restrict company GSTIN.

**Conditions**

- The invoice has no distribution reference.

**Refused when**

- A duplicate identifies the eligibility class, external number and matching receipt.

**Evidence** [isd_recipient_invoice.py L123–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L123-L124) `ISDRecipientInvoice.validate_external_isd_invoice_number`; [isd_recipient_invoice.py L129–147](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L129-L147) `ISDRecipientInvoice.validate_external_isd_invoice_number`

**Tests cited** `IntegrationTestISDRecipientInvoice.test_external_isd_invoice_number_identifies_a_manual_invoice`

---

<a id="i-gstr3b-isd-167"></a>

### I-GSTR3B-ISD-167 · Prevent duplicate submitted links

`validation` · trigger `validate` · applies to ISD Recipient Invoice · India-specific · confidence high

Reject another submitted receipt referencing that distribution, excluding this receipt. Draft duplicates alone do not trigger this validation.

**Conditions**

- The receipt specifies a distribution.

**Refused when**

- The distribution is identified as already assigned to a submitted receipt.

**Evidence** [isd_recipient_invoice.py L149–172](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L149-L172) `ISDRecipientInvoice.validate_reference_distribution_invoice`

---

<a id="i-gstr3b-isd-168"></a>

### I-GSTR3B-ISD-168 · Check referenced distribution status

`validation` · trigger `validate` · applies to ISD Recipient Invoice · India-specific · confidence high

Retrieve the source’s status, company and party registrations and credit-note flag. A submitted distribution is mandatory for a linked receipt.

**Conditions**

- A local distribution reference is present.

**Refused when**

- A missing distribution or status other than 1 reports an unsubmitted source.

**Evidence** [isd_recipient_invoice.py L174–183](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L174-L183) `ISDRecipientInvoice.validate_reference_distribution_invoice`

**Tests cited** `IntegrationTestISDRecipientInvoice.test_reference_mismatch_rejected`

---

<a id="i-gstr3b-isd-169"></a>

### I-GSTR3B-ISD-169 · Reconcile the inverted GSTINs

`validation` · trigger `validate` · applies to ISD Recipient Invoice · India-specific · confidence high

The source company GSTIN must equal the receipt party GSTIN and the source party GSTIN must equal the receipt company GSTIN. Both comparisons are required.

**Conditions**

- The receipt references a submitted distribution.

**Refused when**

- The first mismatch identifies the conflicting distributor GSTIN and distribution.
- The second identifies the conflicting recipient GSTIN and distribution.

**Evidence** [isd_recipient_invoice.py L184–199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L184-L199) `ISDRecipientInvoice.validate_reference_distribution_invoice`

**Tests cited** `IntegrationTestISDRecipientInvoice.test_reference_mismatch_rejected`, `IntegrationTestISDRecipientInvoice.test_reference_reconciliation_passes`

---

<a id="i-gstr3b-isd-170"></a>

### I-GSTR3B-ISD-170 · Match credit-note status

`validation` · trigger `validate` · applies to ISD Recipient Invoice · India-specific · confidence high

The receipt and distribution must have the same truth value for the credit-note flag. A match leads to component reconciliation.

**Conditions**

- The linked distribution has passed GSTIN comparisons.

**Refused when**

- A flag mismatch reports inconsistent credit-note status with the distribution.

**Edge cases**

- The link check does not compare the eligibility flag, posting dates or expense between receipt and distribution, nor whether the originals that two credit notes point at correspond to each other.

**Evidence** [isd_recipient_invoice.py L201–206](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L201-L206) `ISDRecipientInvoice.validate_reference_distribution_invoice`; [isd_recipient_invoice.py L174–179](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L174-L179) `ISDRecipientInvoice.validate_reference_distribution_invoice`

**Tests cited** `IntegrationTestISDRecipientInvoice.test_reference_mismatch_rejected`, `IntegrationTestISDRecipientInvoice.test_reference_reconciliation_passes`

---

<a id="i-gstr3b-isd-171"></a>

### I-GSTR3B-ISD-171 · Reconcile tax by received component

`validation` · trigger `validate` · applies to ISD Recipient Invoice · India-specific · confidence high

For each GST head the receipt sums the distributed amounts of the distribution's source items, selected by distribution name and parent type, and sums what its own source items receive. Both aggregates are rounded to source precision. A head mismatches when the absolute difference of the two rounded values, compared as an unrounded floating-point number, is strictly greater than the `tolerance` of 0.01. Binary floating-point error therefore decides the one-paisa boundary: many pairs that differ by exactly one paisa are rejected, while some are accepted. This comparison excludes expense.

**Conditions**

- The receipt links to a validated distribution.

**Refused when**

- When any GST head's difference compares as greater than the tolerance, validation stops with one table listing each such component and its precision-formatted expected and received values.

**Edge cases**

- One hundred rupees against one hundred rupees and one paisa is rejected, and so is one rupee against one rupee and one paisa, although both differ by one paisa. One paisa against two paise is accepted.

**Formula**

Mismatch when abs(rounded expected − rounded received) &gt; 0.01, evaluated in binary floating point without rounding the difference.

**Evidence** [isd_recipient_invoice.py L208–234](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L208-L234) `ISDRecipientInvoice.reconcile_distributed_amounts`; [isd_controller.py L300–307](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L300-L307) `ISDController.get_distributed_by_head`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`

**Tests cited** `IntegrationTestISDRecipientInvoice.test_reference_mismatch_rejected`, `IntegrationTestISDRecipientInvoice.test_reference_reconciliation_passes`

---

<a id="i-gstr3b-isd-172"></a>

### I-GSTR3B-ISD-172 · Initialize ISD forms

`defaulting` · trigger `client` · applies to ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

A new ISD invoice without a company takes the user's default company. On every load and refresh the form relabels `isd_provisional_account` and `isd_provisional_amount` as party fields when the invoice is against a party, and labels `total_tax` as ineligible or eligible according to `is_ineligible_for_itc`. The setting `distribute_expense_with_isd_credit` decides whether the header `total_expense` and the source-row columns `total_expense`, `distributed_expense` and `expense_head` are shown. For document status 1 or higher a ledger shortcut filters the General Ledger by voucher, company and the single posting day, grouped by voucher, including cancelled entries only at status 2. The distribution form also recomputes the displayed grand total on refresh.

**Conditions**

- The browser loads or refreshes either invoice.

**Settings**

- GST Settings `distribute_expense_with_isd_credit`, a checkbox with no default so off unless enabled, shows the expense fields.

**Evidence** [isd_distribution_invoice.js L4–18](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.js#L4-L18) `<module>`; [isd_recipient_invoice.js L4–27](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.js#L4-L27) `<module>`; [isd.js L373–387](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L373-L387) `<module>`; [isd.js L441–452](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L441-L452) `<module>`; [isd.js L755–773](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L755-L773) `<module>`; [gst_settings.json L392–397](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_settings/gst_settings.json#L392-L397) `<module>`; [isd.js L710–715](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L710-L715) `<module>`

---

<a id="i-gstr3b-isd-173"></a>

### I-GSTR3B-ISD-173 · Seed accounts on new invoices

`defaulting` · trigger `client` · applies to ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

For a chosen company fetch input accounts then company cost center and expense default. On new documents seed each configured head, reusing existing rows by type and initializing additions at zero. Fill only missing source expense heads when sharing is enabled.

**Conditions**

- The controller initializes or reloads company defaults.

**Edge cases**

- A tax row that already exists for a configured head has its `account_head` replaced by the currently configured Input account.
- The company `cost_center` is fetched and remembered as the default cost center, but the seeding steps cited here do not write it to the document or its rows.
- Seeding happens only for unsaved documents. For a saved document only the account list and company defaults are loaded.

**Evidence** [isd_distribution_invoice.js L5–10](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.js#L5-L10) `<module>`; [isd_recipient_invoice.js L9–14](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.js#L9-L14) `<module>`; [isd.js L390–433](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L390-L433) `<module>`; [isd.js L736–753](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L736-L753) `<module>`

---

<a id="i-gstr3b-isd-174"></a>

### I-GSTR3B-ISD-174 · Constrain ISD pickers

`permission` · trigger `client` · applies to ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

On both ISD forms `party_type` offers only Customer and Supplier, and `party` offers only records flagged as internal customer or internal supplier to match it. Tax-row accounts are limited to the company's populated Input GST accounts. The provisional account, header cost center, row expense head and row cost center offer non-group records of the company. On a distribution the purchase picker requires a submitted company purchase marked ISD applicable whose ineligibility reason is not the place-of-supply restriction, and the original-note picker requires a submitted non-credit-note distribution of the company. On a receipt the distribution reference picker requires a submitted distribution whose `company_gstin` equals the receipt's `party_gstin` and whose `party_gstin` equals the receipt's `company_gstin`, and the original-note picker requires a submitted non-credit-note invoice of the company.

**Conditions**

- The browser sets link queries.

**Evidence** [isd_distribution_invoice.js L5–10](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.js#L5-L10) `<module>`; [isd_recipient_invoice.js L9–14](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.js#L9-L14) `<module>`; [isd.js L455–506](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L455-L506) `<module>`

---

<a id="i-gstr3b-isd-175"></a>

### I-GSTR3B-ISD-175 · Filter address links

`permission` · trigger `client` · applies to ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

Require the ISD category for company on distributions or party on receipts and exclude it on the other side. Bind both to Company except the party address in party mode, which uses the selected party. Missing owner information gives a warning and empty owner filters.

**Conditions**

- An address picker opens.

**Refused when**

- Without company the user is prompted to choose it.
- Without the party type or party in party mode the party address query requests both.

**Evidence** [isd_distribution_invoice.js L5–10](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.js#L5-L10) `<module>`; [isd_recipient_invoice.js L9–14](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.js#L9-L14) `<module>`; [isd.js L508–533](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L508-L533) `<module>`; [isd.js L6–14](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L6-L14) `<module>`

---

<a id="i-gstr3b-isd-176"></a>

### I-GSTR3B-ISD-176 · Request dependent values

`defaulting` · trigger `client` · applies to ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

Reload company defaults before company autofill. Relabel on party mode changes. Type and party events require party mode and party events also require a value. Send company, mode, party details, party address, posting date and branch turnover. Apply nonempty replies under a recursion guard cleared even on failure.

**Conditions**

- Company, party mode, type or party changes outside an active update with a company present.

**Edge cases**

- Changing the posting date or the branch turnover does not by itself request autofill, so a turnover proposed for the previous relevant period stays until the company, party chain or party address changes.

**Evidence** [isd_distribution_invoice.js L47–66](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.js#L47-L66) `<module>`; [isd_recipient_invoice.js L29–51](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.js#L29-L51) `<module>`; [isd.js L536–565](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L536-L565) `<module>`

---

<a id="i-gstr3b-isd-177"></a>

### I-GSTR3B-ISD-177 · Synchronize address-dependent fields

`defaulting` · trigger `client` · applies to ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

Refresh the display and request its supply location, clearing location for missing input or response. Mirror the receiving address into the copy field. Distribution party address changes also request turnover outside autofill and always recalculate. Company address changes recalculate distribution only outside autofill.

**Conditions**

- A company or party address changes.

**Evidence** [isd_distribution_invoice.js L68–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.js#L68-L85) `<module>`; [isd_recipient_invoice.js L54–65](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.js#L54-L65) `<module>`; [isd.js L568–583](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L568-L583) `<module>`

---

<a id="i-gstr3b-isd-178"></a>

### I-GSTR3B-ISD-178 · Preview turnover and credit direction

`calculation` · trigger `client` · applies to ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

Turnover changes update the displayed ratio on both forms and recalculate only distributions. Turning off credit mode clears an existing original reference. Distributors recalculate with a negative fraction on notes. A false total gives zero in the preview.

**Conditions**

- The user changes a turnover or credit-note flag.

**Refused when**

- Either negative turnover reports that turnover cannot be negative.
- A computed percentage above 100 reports an excessive share.

**Formula**

Displayed percentage = branch ÷ total × 100 for nonzero total.

**Evidence** [isd_distribution_invoice.js L97–110](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.js#L97-L110) `<module>`; [isd_recipient_invoice.js L71–82](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.js#L71-L82) `<module>`; [isd.js L435–439](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L435-L439) `<module>`; [isd.js L603–623](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L603-L623) `<module>`

---

<a id="i-gstr3b-isd-179"></a>

### I-GSTR3B-ISD-179 · Preview converted credit

`calculation` · trigger `client` · applies to ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

Import-category recipients always use interstate mode. Otherwise both locations must exist and differ. Interstate preview adds the absolute integrated and local totals before multiplying by signed share and rounding once at row IGST precision. Local taxes and each cess round separately. Shared expense uses absolute expense times signed share at expense precision, otherwise zero.

**Conditions**

- The distribution has source rows.

**Formula**

Preview integrated amount interstate = rounded((abs(IGST) + abs(CGST) + abs(SGST)) × signed share).

**Evidence** [isd_distribution_invoice.js L97–110](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.js#L97-L110) `<module>`; [isd.js L586–600](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L586-L600) `<module>`; [isd.js L618–666](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L618-L666) `<module>`

---

<a id="i-gstr3b-isd-180"></a>

### I-GSTR3B-ISD-180 · Preview the clearing amount

`calculation` · trigger `client` · applies to ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

Sum distributed row taxes and expenses for header totals. For each tax head use rounded absolute source amounts times signed share on distributions and received values on receipts. Create missing tax rows only with both account and nonzero total. Round tax rows and header fields at their own precisions. The preview derives clearing from tax table amounts and expense, while grand total uses the two header totals.

**Conditions**

- Either form recalculates.

**Edge cases**

- On a distribution the tax table is built per head from the source amounts, while the row previews move everything to IGST for an inter-state recipient. In that case the preview tax table still shows separate CGST and SGST amounts while every source row shows only IGST, and the clearing amount (from the tax table) can differ from `total_tax` (from the rows) by rounding.
- `total_expense` sums `distributed_expense` over the rows whether or not the expense fields are shown.

**Formula**

Preview clearing = rounded(sum of tax rows + distributed expense). Grand total = `total_tax` + `total_expense`.

**Evidence** [isd_distribution_invoice.js L143–149](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.js#L143-L149) `<module>`; [isd_recipient_invoice.js L85–99](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.js#L85-L99) `<module>`; [isd.js L668–733](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L668-L733) `<module>`

---

<a id="i-gstr3b-isd-181"></a>

### I-GSTR3B-ISD-181 · Expose distribution mapping actions

`permission` · trigger `client` · applies to ISD Distribution Invoice · India-specific · confidence high

With recipient creation rights offer receipt mapping. With distribution creation rights also offer a credit note if this distribution is ordinary. Other states expose neither mapping here.

**Conditions**

- The distribution is submitted.

**Evidence** [isd_distribution_invoice.js L18–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.js#L18-L44) `<module>`

---

<a id="i-gstr3b-isd-182"></a>

### I-GSTR3B-ISD-182 · Reload purchase sources

`defaulting` · trigger `client` · applies to ISD Distribution Invoice · India-specific · confidence high

A new purchase first supplies its nonempty billing address if different. Purchase or eligibility changes clear source items, fetch the matching group if a purchase remains and discard results if the purchase changed. Refresh and reseed taxes before recalculation. Row removal invokes the same tax rebuild only on the distribution form.

**Conditions**

- Purchase, eligibility or source rows change.

**Steps**

1. Apply the purchase billing address when available and clear the existing source list.
2. Request the applicable eligibility group and ignore a response for an obsolete purchase.
3. Rebuild the tax rows before recalculating the distribution.

**Edge cases**

- The stale-reply check compares only the purchase. A reply for the previous eligibility choice on the same purchase is not detected.
- Editing an existing source row on the distribution form, or adding one by hand, triggers no recalculation here: the amount and row-add handlers act only on the recipient form.

**Porting notes**

- The response check compares purchase only, so rapid eligibility changes can race.

**Evidence** [isd_distribution_invoice.js L87–95](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.js#L87-L95) `<module>`; [isd_distribution_invoice.js L113–153](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.js#L113-L153) `<module>`; [isd_distribution_invoice.js L143–153](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.js#L143-L153) `<module>`; [isd_recipient_invoice.js L85–106](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.js#L85-L106) `<module>`

---

<a id="i-gstr3b-isd-183"></a>

### I-GSTR3B-ISD-183 · Prefill bulk branches

`defaulting` · trigger `client` · applies to ISD Distribution Invoice · India-specific · confidence high

Default posting to today and party mode off. Party mode shows type and party, defaulted to Company and the purchase company with internal filters for other types. Require a linked address. Fetch company branches for the selected date and replace the grid only on a new period with results, then refresh totals and shares.

**Conditions**

- The bulk purchase dialog opens or posting date changes.
- The Purchase Invoice form offers the dialog only when the invoice is submitted, `is_isd_applicable` is set, the ineligibility reason is not the place of supply restriction, `isd_credit_distributed_percent` is below 100 and the user may create an ISD Distribution Invoice.

**Evidence** [isd.py L391–396](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L391-L396) `get_distribution_addresses`; [isd.js L16–95](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L16-L95) `<module>`; [isd.js L314–341](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L314-L341) `<module>`; [isd.js L359–359](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L359-L359) `<module>`; [purchase_invoice.js L84–98](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/client_scripts/purchase_invoice.js#L84-L98) `<module>`

---

<a id="i-gstr3b-isd-184"></a>

### I-GSTR3B-ISD-184 · Maintain bulk percentages

`calculation` · trigger `client` · applies to ISD Distribution Invoice · India-specific · confidence high

Apply returned state, GSTIN, category and turnover only while the selected address still matches. Address results, row turnover edits, deletion and explicit recalculation sum numeric turnovers with zero fallback. Direct total edits recompute percentages without replacing that total.

**Conditions**

- A branch address, turnover, row set or total changes.

**Formula**

Branch percentage = 100 × numeric branch amount ÷ numeric total, or zero for zero total.

**Evidence** [isd.py L391–396](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L391-L396) `get_distribution_addresses`; [isd.js L94–122](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L94-L122) `<module>`; [isd.js L141–187](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L141-L187) `<module>`; [isd.js L289–303](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L289-L303) `<module>`; [isd.js L343–357](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L343-L357) `<module>`

---

<a id="i-gstr3b-isd-185"></a>

### I-GSTR3B-ISD-185 · Submit selected bulk branches

`validation` · trigger `client` · applies to ISD Distribution Invoice · India-specific · confidence high

Keep truthy turnover rows and send numeric turnover, address, GSTIN and state, sending party details only in party mode. Report draft count and failed addresses with a filtered list action for created invoices. Empty results give no message.

**Conditions**

- The dialog has valid required fields.

**Refused when**

- No retained rows prompts for at least one turnover.
- A negative parsed amount blocks the request with a turnover warning.

**Evidence** [isd.py L487–500](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L487-L500) `bulk_create_isd_distribution_invoices`; [isd.js L189–256](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L189-L256) `<module>`

---

<a id="i-gstr3b-isd-186"></a>

### I-GSTR3B-ISD-186 · Display bulk availability

`calculation` · trigger `client` · applies to ISD Distribution Invoice · India-specific · confidence high

Show supplier and total, available and distributed tax in company currency. Display the distributed percentage to two decimals, using zero if the tax base is false.

**Conditions**

- The purchase summary arrives.

**Formula**

Displayed percent = 100 × distributed tax ÷ total tax for a nonzero base.

**Evidence** [isd.py L477–484](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd.py#L477-L484) `get_purchase_invoice_distribution_summary`; [isd.js L259–282](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L259-L282) `<module>`; [isd.js L305–310](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/public/js/isd.js#L305-L310) `<module>`

---

<a id="i-gstr3b-isd-187"></a>

### I-GSTR3B-ISD-187 · Refresh recipient credit editing

`state` · trigger `client` · applies to ISD Recipient Invoice · India-specific · confidence high

Setup installs claim period search and posting date changes refresh the claim. Refresh uses the linked distribution for reconciliation or the external number otherwise. Eligibility changes relabel totals. Every boot-defined distributed component, expense, row removal or addition triggers receipt recalculation. Addition first applies default expense heads.

**Conditions**

- The recipient form handles matching or source edits.

**Evidence** [isd_recipient_invoice.js L5–7](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.js#L5-L7) `<module>`; [isd_recipient_invoice.js L16–22](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.js#L16-L22) `<module>`; [isd_recipient_invoice.js L34–36](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.js#L34-L36) `<module>`; [isd_recipient_invoice.js L67–69](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.js#L67-L69) `<module>`; [isd_recipient_invoice.js L85–106](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.js#L85-L106) `<module>`

---

<a id="i-gstr3b-isd-188"></a>

### I-GSTR3B-ISD-188 · Grant transaction rights by role

`permission` · trigger `called-by:has_permission` · applies to Bill of Entry, ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

Bill of Entry, ISD Distribution Invoice and ISD Recipient Invoice are all submittable and track changes. Purchase User gets read, report, print and email. Auditor gets the same plus export. Accounts User gets read, report, print, email, export, create, write, submit, cancel, amend and share, but not delete. Accounts Manager gets everything Accounts User has plus delete. No other role is granted anything by these three definitions.

**Conditions**

- The user operates on a customs or ISD header.

**Evidence** [bill_of_entry.py L37–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L37-L41) `<module>`; [bill_of_entry.json L308–380](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.json#L308-L380) `<module>`; [isd_distribution_invoice.json L450–520](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.json#L450-L520) `<module>`; [isd_recipient_invoice.json L459–529](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.json#L459-L529) `<module>`

---

<a id="i-gstr3b-isd-189"></a>

### I-GSTR3B-ISD-189 · Register account dimensions and audit coverage

`data-model` · trigger `called-by:get_hooks` · applies to Bill of Entry, Bill of Entry Item, ISD Distribution Invoice, ISD Recipient Invoice, ISD Source Item, ISD Tax Item · India-specific · confidence high

The hooks register Bill of Entry, both ISD invoices and all three of their item types for accounting dimensions. Audit trail registration covers the three voucher headers.

**Conditions**

- The application supplies accounting dimension and audit trail registrations.

**Evidence** [bill_of_entry.py L37–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L37-L41) `<module>`; [hooks.py L460–467](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L460-L467) `<module>`; [hooks.py L469–502](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/hooks.py#L469-L502) `<module>`

---

<a id="i-gstr3b-isd-190"></a>

### I-GSTR3B-ISD-190 · Assign annual voucher series

`naming` · trigger `before_insert` · applies to Bill of Entry, ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

The required `naming_series` is set once and excluded from copies. Use `BOE-.YYYY.-` for bills, `ISDD-.YYYY.-` for distributions and `ISDR-.YYYY.-` for receipts. Each has a read-only same-type amendment reference omitted on copying. The bill also permits renaming.

**Evidence** [bill_of_entry.py L37–41](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L37-L41) `<module>`; [bill_of_entry.json L1–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.json#L1-L8) `<module>`; [bill_of_entry.json L56–94](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.json#L56-L94) `<module>`; [isd_distribution_invoice.json L1–5](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.json#L1-L5) `<module>`; [isd_distribution_invoice.json L75–127](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.json#L75-L127) `<module>`; [isd_recipient_invoice.json L1–5](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.json#L1-L5) `<module>`; [isd_recipient_invoice.json L75–134](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.json#L75-L134) `<module>`

---

<a id="i-gstr3b-isd-191"></a>

### I-GSTR3B-ISD-191 · Define the customs header

`data-model` · trigger `validate` · applies to Bill of Entry · India-specific · confidence high

Require bill number and date, items, taxes, posting date defaulted to today and both customs accounts. Company, GSTIN, port, lading number, cost center and tax category lack mandatory flags. Read-only taxable, duty, tax and payable totals use company currency. Show item retrieval only in draft and read-only reconciliation only when submitted. Reconciliation accepts blank, Not Applicable, Reconciled, Unreconciled or Ignored. The claim period permits submitted edits and both matching fields are excluded from copies.

**Evidence** [bill_of_entry.py L73–80](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.py#L73-L80) `BillofEntry.validate`; [bill_of_entry.json L65–160](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.json#L65-L160) `<module>`; [bill_of_entry.json L167–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.json#L167-L269) `<module>`; [bill_of_entry.json L271–303](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry/bill_of_entry.json#L271-L303) `<module>`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr3b-isd-192"></a>

### I-GSTR3B-ISD-192 · Define a customs line

`data-model` · trigger `validate` · applies to Bill of Entry Item · India-specific · confidence high

This hash-named child row of a Bill of Entry requires an item code (`item_code`, read-only) and an assessable value (`assessable_value`). It holds an editable item name (`item_name`), the purchase invoice, a hidden read-only purchase line key (`pi_detail`), quantity, a read-only unit, expense dimensions, customs duty, a read-only taxable value and an item tax template. Money is in company currency. The five tax rates, the five tax amounts and the GST treatment (`gst_treatment`) are not copied to a new document; the rates, amounts and treatment are also read-only. An empty HSN code and ineligibility flag are fetched from the item, the HSN code stays editable after submission and ineligibility defaults to off. An empty treatment is fetched from the item tax template and offers Taxable, Zero-Rated, Nil-Rated, Exempted and Non-GST.

**Evidence** [bill_of_entry_item.py L5–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry_item/bill_of_entry_item.py#L5-L9) `<module>`; [bill_of_entry_item.json L1–8](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry_item/bill_of_entry_item.json#L1-L8) `<module>`; [bill_of_entry_item.json L43–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry_item/bill_of_entry_item.json#L43-L139) `<module>`; [bill_of_entry_item.json L144–280](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/bill_of_entry_item/bill_of_entry_item.json#L144-L280) `<module>`

**Audit** round 3 (after the re-read): incomplete, then corrected

---

<a id="i-gstr3b-isd-193"></a>

### I-GSTR3B-ISD-193 · Define the ISD header fields

`data-model` · trigger `validate` · applies to ISD Distribution Invoice, ISD Recipient Invoice · India-specific · confidence high

Both invoices require company, posting date defaulted to today, both addresses and source rows. Credit, party and ineligibility flags default off. Show original link for a credit note and show and require party type and dynamic party only in party mode. Registrations fetch from addresses. Both turnovers and the read-only ratio are nonnegative. Company currency applies to read-only tax, expense, virtual grand and provisional amounts.

**Refused when**

- Negative turnover or ratio violates the nonnegative field restriction.

**Evidence** [isd_controller.py L42–44](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L42-L44) `ISDController.grand_total`; [isd_controller.py L46–47](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L46-L47) `ISDController.is_distribution_side`; [isd_controller.py L49–60](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L49-L60) `ISDController.is_recipient_side_and_unregistered`; [isd_controller.py L62–64](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/isd_controller.py#L62-L64) `ISDController.setup_precision`; [isd_distribution_invoice.json L89–148](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.json#L89-L148) `<module>`; [isd_distribution_invoice.json L166–208](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.json#L166-L208) `<module>`; [isd_distribution_invoice.json L236–287](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.json#L236-L287) `<module>`; [isd_distribution_invoice.json L322–447](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_distribution_invoice/isd_distribution_invoice.json#L322-L447) `<module>`; [isd_recipient_invoice.json L87–175](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.json#L87-L175) `<module>`; [isd_recipient_invoice.json L203–344](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.json#L203-L344) `<module>`; [isd_recipient_invoice.json L362–456](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.json#L362-L456) `<module>`

**Tests cited** `IntegrationTestISDRecipientInvoice.test_turnover_cannot_be_negative`

---

<a id="i-gstr3b-isd-194"></a>

### I-GSTR3B-ISD-194 · Define receipt matching fields

`data-model` · trigger `validate` · applies to ISD Recipient Invoice · India-specific · confidence high

The receipt shows and requires the external number only without a distribution reference. The claim period allows submitted edits. Read-only reconciliation appears only at submitted status with blank, Not Applicable, Reconciled, Unreconciled and Ignored choices. Neither reconciliation nor claim period copies to a new receipt.

**Evidence** [isd_recipient_invoice.py L119–124](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.py#L119-L124) `ISDRecipientInvoice.validate_external_isd_invoice_number`; [isd_recipient_invoice.json L360–456](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_recipient_invoice/isd_recipient_invoice.json#L360-L456) `<module>`

---

<a id="i-gstr3b-isd-195"></a>

### I-GSTR3B-ISD-195 · Store the original and transferred amounts

`data-model` · trigger `validate` · applies to ISD Source Item · India-specific · confidence high

This editable child allows bulk editing and has no mandatory fields or independent permission rows. Both original and distributed sets of five company-currency tax fields default to zero. It also holds original and distributed expenses, expense account, project and cost center. Item supplies name and read-only HSN. Only the distribution parent shows the purchase line link.

**Evidence** [isd_source_item.py L5–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_source_item/isd_source_item.py#L5-L9) `<module>`; [isd_source_item.json L1–140](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_source_item/isd_source_item.json#L1-L140) `<module>`; [isd_source_item.json L139–242](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_source_item/isd_source_item.json#L139-L242) `<module>`

---

<a id="i-gstr3b-isd-196"></a>

### I-GSTR3B-ISD-196 · Store the ISD ledger component

`data-model` · trigger `validate` · applies to ISD Tax Item · India-specific · confidence high

Each tax child requires an account. Tax type and company-currency amount are read-only. Description, project and cost center are optional and the child defines no independent role grants.

**Evidence** [isd_tax_item.py L5–9](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_tax_item/isd_tax_item.py#L5-L9) `<module>`; [isd_tax_item.json L1–90](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/isd_tax_item/isd_tax_item.json#L1-L90) `<module>`

---

<a id="i-gstr3b-isd-197"></a>

### I-GSTR3B-ISD-197 · Define return export controls and rights

`data-model` · trigger `validate` · applies to GST Return Export · India-specific · confidence high

This singleton requires company, GSTIN and either GSTR-2A or GSTR-2B, defaulting to GSTR-2B. The optional date selectors show month and year without a today button. An HTML field holds the summary. System Manager, Accounts Manager and Accounts User receive create, read, write, email, export, print and share rights. Change tracking is off.

**Evidence** [gst_return_export.py L61–66](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.py#L61-L66) `GSTReturnExport.sync_return_data`; [gst_return_export.json L1–125](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gst_return_export/gst_return_export.json#L1-L125) `<module>`

---

<a id="i-gstr3b-isd-198"></a>

### I-GSTR3B-ISD-198 · Define the saved return report

`data-model` · trigger `validate` · applies to GSTR 3B Report · India-specific · confidence high

Join GSTR3B, period label, year and company GSTIN with hyphens for the report name. Company, GSTIN, year and calendar month or quarter are set once. The purchase filter defaults to ITC Claim Period with Posting Date as alternative. Background generation defaults off and controls visibility of read-only generation status. The filing status is a virtual read-only field with Filed and Not Filed choices, and the JSON output is read-only. Accounts Manager, Accounts User and System Manager receive create, read and write rights.

**Evidence** [gstr_3b_report.json L1–122](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.json#L1-L122) `<module>`; [gstr_3b_report.json L123–152](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.json#L123-L152) `<module>`; [gstr_3b_report.py L55–55](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L55-L55) `GSTR3BReport.filing_status`; [gstr_3b_report.py L57–57](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L57-L57) `GSTR3BReport.validate`

---

<a id="i-gstr3b-isd-199"></a>

### I-GSTR3B-ISD-199 · Read filing independently of generation

`state` · trigger `called-by:GSTR3BReport.filing_status` · applies to GSTR 3B Report · India-specific · confidence high

An incomplete registration, period label or year returns Not Filed. Otherwise look up the GST Return Log for GSTIN, ending month and year and return type GSTR3B. Return its filing status or Not Filed if empty.

**Conditions**

- The virtual status is requested.

**Evidence** [gstr_3b_report.py L42–55](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L42-L55) `GSTR3BReport.filing_status`; [__init__.py L1455–1464](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1455-L1464) `<module>`

---

<a id="i-gstr3b-isd-200"></a>

### I-GSTR3B-ISD-200 · Require the reporting GSTIN

`validation` · trigger `validate` · applies to GSTR 3B Report · India-specific · confidence high

The report requires a company GSTIN on every save. If it is present, validation continues.

**Conditions**

- The report is saved.

**Refused when**

- A missing registration prompts for the specified company’s GSTIN.

**Evidence** [gstr_3b_report.py L57–59](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L57-L59) `GSTR3BReport.validate`

---

<a id="i-gstr3b-isd-201"></a>

### I-GSTR3B-ISD-201 · Avoid duplicate period reports

`validation` · trigger `validate` · applies to GSTR 3B Report · India-specific · confidence high

Look up the same GSTIN, period label and year without testing company, purchase filter or generation status. Existing reports skip this check.

**Conditions**

- The report is new.

**Refused when**

- A duplicate stops creation and links to the existing period report.

**Edge cases**

- The period label is compared exactly, so a quarterly report and a monthly report covering one of its months can both exist.
- Any existing report blocks, whatever its generation status, company or purchase filter.

**Evidence** [gstr_3b_report.py L61–80](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L61-L80) `GSTR3BReport.validate`; [gstr_3b_report.json L110–117](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.json#L110-L117) `<module>`

**Tests cited** `TestGSTR3BReport.test_duplicate_report_is_not_allowed`

---

<a id="i-gstr3b-isd-202"></a>

### I-GSTR3B-ISD-202 · Reset output when saving

`state` · trigger `validate` · applies to GSTR 3B Report · India-specific · confidence high

Every save of the report, not only the first, clears `json_output` and sets `generation_status` to In Process. Unless `enqueue_report` is enabled, the data is then regenerated immediately from current transactions within validation, which sets the status to Generated; an error there aborts the save. With `enqueue_report` enabled generation waits for the update hook. The stored output is therefore never frozen against later saves.

**Conditions**

- Validation has passed.

**Settings**

- The report flag `enqueue_report` selects deferred processing.

**Evidence** [gstr_3b_report.py L82–86](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L82-L86) `GSTR3BReport.validate`; [gstr_3b_report.py L132–133](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L132-L133) `GSTR3BReport.get_data`

**Tests cited** `TestGSTR3BReport.test_gstr_3b_report`

---

<a id="i-gstr3b-isd-203"></a>

### I-GSTR3B-ISD-203 · Queue a named report build

`automation` · trigger `on_update` · applies to GSTR 3B Report · India-specific · confidence high

Alert the user and enqueue the document’s generation method on the long queue after commit. Deduplicate by a job identifier joining `gstr_3b_report` and the document name with a colon. Tests request immediate execution. Disabled reports enqueue nothing.

**Conditions**

- The saved report has `enqueue_report` enabled.

**Settings**

- The report flag `enqueue_report` activates this job.

**Evidence** [gstr_3b_report.py L88–102](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L88-L102) `GSTR3BReport.on_update`

---

<a id="i-gstr3b-isd-204"></a>

### I-GSTR3B-ISD-204 · Persist a successful background report

`state` · trigger `called-by:generate` · applies to GSTR 3B Report · India-specific · confidence high

Store the output and Generated status in one document update, committing outside tests. Publish `gstr3b_report_generation` for this type and document with after-commit delivery.

**Conditions**

- Background data construction succeeds.

**Evidence** [gstr_3b_report.py L104–112](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L104-L112) `GSTR3BReport.generate`; [gstr_3b_report.py L135–141](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L135-L141) `GSTR3BReport.notify_generation_complete`

---

<a id="i-gstr3b-isd-205"></a>

### I-GSTR3B-ISD-205 · Retain a visible generation failure

`state` · trigger `called-by:generate` · applies to GSTR 3B Report · India-specific · confidence high

Outside tests roll back and commit a Failed status separately. In tests still set status without explicit rollback or commit. Publish the document notification without waiting for commit and propagate the exception.

**Conditions**

- An exception escapes the background attempt.

**Steps**

1. Roll back the failed attempt outside tests.
2. Persist Failed separately, committing outside tests.
3. Notify immediately and propagate the original failure.

**Refused when**

- Generation failure records Failed and returns the underlying exception to the worker.

**Evidence** [gstr_3b_report.py L113–118](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L113-L118) `GSTR3BReport.generate`; [gstr_3b_report.py L135–141](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L135-L141) `GSTR3BReport.notify_generation_complete`

**Tests cited** `TestGSTR3BReport.test_generation_failure_is_persisted_and_published`

---

<a id="i-gstr3b-isd-206"></a>

### I-GSTR3B-ISD-206 · Initialize the reporting interval

`report` · trigger `report:GSTR-3B` · applies to GSTR 3B Report · India-specific · confidence high

Read and parse the adjacent `gstr_3b_report_template` JSON, fill GSTIN and use the two-digit last month followed by year as `ret_period`. Select first day of the first month through last day of the final month in that year. A single month supplies both endpoints.

**Conditions**

- The report specifies a month or a calendar quarter and year.

**Edge cases**

- The quarter labels are Jan - Mar, Apr - Jun, Jul - Sep and Oct - Dec. `year` is used as the calendar year of both endpoints, so Jan - Mar of a given year means those months of that calendar year, and a quarter's `ret_period` carries its last month.

**Evidence** [gstr_3b_report.py L120–126](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L120-L126) `GSTR3BReport.get_data`; [gstr_3b_report.py L261–264](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L261-L264) `get_json`; [__init__.py L1431–1464](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1431-L1464) `<module>`

**Tests cited** `TestGSTR3BReport.test_gstr_3b_report`, `TestGSTR3BReport.test_file_name_for_quarterly_report`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr3b-isd-207"></a>

### I-GSTR3B-ISD-207 · Assemble and round the stored output

`report` · trigger `report:GSTR-3B` · applies to GSTR 3B Report · India-specific · confidence high

Create fresh filters with company, GSTIN, interval and purchase filter for each side. Process grouped outward then grouped inward data. Recursively convert numeric dictionary and list members using two-decimal precision, serialize the result and mark Generated.

**Conditions**

- The report has initialized dates and template.

**Steps**

1. Read grouped outward invoices and then grouped inward invoices, using fresh filters each time.
2. Round nested numeric values before serializing the return.
3. Mark the generated output complete.

**Edge cases**

- A custom formatting precision only affects direct members because nested calls use the default.

**Evidence** [gstr_3b_report.py L128–133](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L128-L133) `GSTR3BReport.get_data`; [gstr_3b_report.py L143–152](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L143-L152) `GSTR3BReport._get_filters`; [gstr_3b_report.py L154–160](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L154-L160) `GSTR3BReport._process_outward_itc`; [gstr_3b_report.py L209–216](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L209-L216) `GSTR3BReport._process_inward_itc`; [gstr_3b_report.py L267–281](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L267-L281) `format_values`

**Tests cited** `TestGSTR3BReport.test_gstr_3b_report`, `TestGSTR3BReport.test_gst_rounding`

---

<a id="i-gstr3b-isd-208"></a>

### I-GSTR3B-ISD-208 · Accumulate supply section amounts

`calculation` · trigger `report:GSTR-3B` · applies to GSTR 3B Report · India-specific · confidence high

Add taxable value to the mapped row under `sup_details` or the operator section `eco_dtls`. Taxable and inward reverse charge add integrated, central, state and combined cess to `iamt`, `camt`, `samt` and `csamt`. Zero-rated adds only integrated and cess. Nil or exempt, non-GST and operator supplies add value only. Missing amounts contribute zero and incomplete classifications skip the row.

**Conditions**

- Both category fields are present.

**Edge cases**

- The cess added is `total_cess_amount`, which is ad valorem cess plus non-advol cess.
- A row whose category or sub-category is present but not in the two maps is not skipped; the lookup fails and generation stops with an error.

**Formula**

Each target amount increases by its corresponding invoice field or zero.

**Evidence** [gstr_3b_report.py L162–179](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L162-L179) `GSTR3BReport.update_outward_json`; [gstr3b_outward_data.py L17–29](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L17-L29) `<module>`; [gstr3b_outward_data.py L40–52](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L40-L52) `<module>`; [gstr_1_data.py L122–122](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L122-L122) `GSTR1Query.get_base_query`

**Tests cited** `TestGSTR3BReport.test_taxable_sales_invoice`, `TestGSTR3BReport.test_zero_rated_sales_invoice`, `TestGSTR3BReport.test_nil_rated_sales_invoice`, `TestGSTR3BReport.test_exempted_sales_invoice`, `TestGSTR3BReport.test_sales_ecommerce_9_5`

---

<a id="i-gstr3b-isd-209"></a>

### I-GSTR3B-ISD-209 · Group interstate disclosures

`calculation` · trigger `report:GSTR-3B` · applies to GSTR 3B Report · India-specific · confidence high

Group on GST category and full place of supply or empty string, storing only the part before the first hyphen as `pos`. Sum taxable value and IGST and append in group encounter order to `unreg_details`, `comp_details` or `uin_details` for unregistered, composition or UIN holders. Other categories receive no entry.

**Conditions**

- The invoice maps to `osup_det`, carries the interstate flag and has nonzero IGST.

**Edge cases**

- An interstate invoice with zero IGST contributes neither taxable value nor tax to these disclosures.
- A group whose amounts net to zero or below is still listed.

**Formula**

Group `txval` = sum of taxable values. Group `iamt` = sum of IGST.

**Evidence** [gstr_3b_report.py L180–186](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L180-L186) `GSTR3BReport.update_outward_json`; [gstr_3b_report.py L188–207](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L188-L207) `GSTR3BReport._accumulate_inter_state_supply`; [gstr3b_outward_data.py L31–38](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L31-L38) `<module>`

**Tests cited** `TestGSTR3BReport.test_eco_rc_to_composition_not_double_reported_in_section_3_2`, `TestGSTR3BReport.test_inter_state_advance_payment_entry`

---

<a id="i-gstr3b-isd-210"></a>

### I-GSTR3B-ISD-210 · Populate inward value disclosures

`calculation` · trigger `report:GSTR-3B` · applies to GSTR 3B Report · India-specific · confidence high

Index list rows by type. Resolve the subcategory to GST for the combined composition group or NONGST otherwise and add interstate and intrastate values separately. Skip missing mappings or template entries. All other categories enter the credit routine.

**Conditions**

- The category is composition, exempt or nil, or non-GST.

**Formula**

`inter` and `intra` each accumulate their corresponding amount or zero.

**Evidence** [gstr_3b_report.py L218–231](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L218-L231) `GSTR3BReport.update_inward_json`; [gstr_3b_report.py L248–258](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L248-L258) `GSTR3BReport._update_inward_nil_exempt_section`; [gstr3b_inward_data.py L35–38](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L35-L38) `<module>`

**Tests cited** `TestGSTR3BReport.test_gstr_3b_report`

---

<a id="i-gstr3b-isd-211"></a>

### I-GSTR3B-ISD-211 · Update gross, reversed and net credit

`calculation` · trigger `report:GSTR-3B` · applies to GSTR 3B Report · India-specific · confidence high

Goods imports, service imports, reverse charge, distributor and other credit enter `itc_avl` as IMPG, IMPS, ISRC, ISD and OTH. Statutory and other reversals enter `itc_rev` as RUL and OTH. Reclaims and place-of-supply restrictions enter `itc_inelg` as RUL and OTH. The invoice's integrated, central, state and cess amounts, with zero for missing values, are added to that row with the sign they arrive with. The same amounts are added to `itc_net` multiplied by 1 for available rows, -1 for reversal rows and 0 for disclosure-only rows. A sub-category without a mapping, or a mapped row absent from the template, changes nothing.

**Conditions**

- The subcategory maps to an existing typed row.

**Formula**

For each component, net = sum of available amounts − sum of reversal amounts.

**Evidence** [gstr_3b_report.py L218–224](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L218-L224) `GSTR3BReport.update_inward_json`; [gstr_3b_report.py L233–246](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L233-L246) `GSTR3BReport._update_eligible_itc_section`; [gstr3b_inward_data.py L16–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L16-L33) `<module>`; [gstr_3b_report.py L227–231](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L227-L231) `GSTR3BReport.update_inward_json`

**Tests cited** `TestGSTR3BReport.test_bill_of_entry_impg_itc_in_gstr3b`, `TestGSTR3BReport.test_itc_reversal_journal_entry_is_included_in_gstr_3b`, `TestGSTR3BReport.test_itc_reversal_journal_entry_with_others_is_included_in_gstr_3b`, `TestGSTR3BReport.test_isd_recipient_invoice_in_itc_available`, `TestGSTR3BReport.test_ineligible_isd_recipient_invoice_nets_to_zero`, `TestGSTR3BReport.test_credit_note_only_period_nets_negative`

---

<a id="i-gstr3b-isd-212"></a>

### I-GSTR3B-ISD-212 · Protect all saved-report downloads

`permission` · trigger `called-by:get_report` · applies to GSTR 3B Report · India-specific · confidence high

Load the document, check read permission and run its load hook. Require populated JSON regardless of generation status.

**Conditions**

- A download supplies a report name.

**Refused when**

- Denied document access prevents the download.
- An empty output produces a missing report data error.

**Evidence** [gstr_3b_report.py L284–290](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L284-L290) `get_report`; [__init__.py L79–85](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L79-L85) `<module>`

**Tests cited** `TestGSTR3BReport.test_download_is_rejected_without_document_access`, `TestGSTR3BReport.test_download_is_rejected_before_report_is_generated`

---

<a id="i-gstr3b-isd-213"></a>

### I-GSTR3B-ISD-213 · Return saved JSON

`integration` · trigger `api:india_compliance.gst_india.doctype.gstr_3b_report.gstr_3b_report.make_json` · applies to GSTR 3B Report · India-specific · confidence high

Stream stored JSON unchanged as a download. Build the basename from GSTR-3B, GSTIN, period label stripped of spaces and year joined by hyphens, then append the JSON extension.

**Conditions**

- The named report passes the shared download checks.

**Evidence** [gstr_3b_report.py L293–294](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L293-L294) `get_file_name`; [gstr_3b_report.py L298–303](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L298-L303) `make_json`

**Tests cited** `TestGSTR3BReport.test_download_is_rejected_without_document_access`, `TestGSTR3BReport.test_download_is_rejected_before_report_is_generated`, `TestGSTR3BReport.test_file_name_for_quarterly_report`

---

<a id="i-gstr3b-isd-214"></a>

### I-GSTR3B-ISD-214 · Download the populated workbook

`integration` · trigger `api:india_compliance.gst_india.doctype.gstr_3b_report.gstr_3b_report.download_gstr3b_as_excel` · applies to GSTR 3B Report · India-specific · confidence high

Parse stored JSON, construct the spreadsheet exporter and generate the file with the common GSTIN, compact period and year basename.

**Conditions**

- The report passes the shared access and output checks.

**Evidence** [gstr_3b_report.py L293–294](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L293-L294) `get_file_name`; [gstr_3b_report.py L306–312](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L306-L312) `download_gstr3b_as_excel`

**Tests cited** `TestGSTR3BReport.test_excel_download_uses_shared_file_name`

---

<a id="i-gstr3b-isd-215"></a>

### I-GSTR3B-ISD-215 · Download the print rendition

`integration` · trigger `api:india_compliance.gst_india.doctype.gstr_3b_report.gstr_3b_report.download_gstr3b_as_pdf` · applies to GSTR 3B Report · India-specific · confidence high

Render the named report as PDF using the GSTR-3B print format without letterhead. Return PDF content under the common period basename with PDF extension.

**Conditions**

- The report passes the shared download checks.

**Evidence** [gstr_3b_report.py L293–294](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L293-L294) `get_file_name`; [gstr_3b_report.py L315–324](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L315-L324) `download_gstr3b_as_pdf`

**Tests cited** `TestGSTR3BReport.test_print_format_renders_generated_report`

---

<a id="i-gstr3b-isd-216"></a>

### I-GSTR3B-ISD-216 · Open the return utility

`report` · trigger `called-by:generate_excel` · applies to GSTR 3B Report · India-specific · confidence high

Initialize GSTIN from the data and leave sheet, month and fiscal year unset. Load the version 5.7 utility and select GSTR-3B. Fill header, supplies, commerce, interstate disclosures, credits and inward values in order before exporting.

**Conditions**

- Spreadsheet generation receives parsed report data.

**Refused when**

- A missing template stops the export with a template availability error.

**Evidence** [gstr_3b_report.py L335–336](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L335-L336) `<module>`; [gstr_3b_report.py L432–437](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L432-L437) `GSTR3BExcelExporter.__init__`; [gstr_3b_report.py L439–447](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L439-L447) `GSTR3BExcelExporter.generate_excel`; [gstr_3b_report.py L449–457](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L449-L457) `GSTR3BExcelExporter._update_worksheet`

**Tests cited** `TestGSTR3BReport.test_excel_download_uses_shared_file_name`

---

<a id="i-gstr3b-isd-217"></a>

### I-GSTR3B-ISD-217 · Set utility header and tax year

`calculation` · trigger `called-by:generate_excel` · applies to GSTR 3B Report · India-specific · confidence high

Write GSTIN to C5, fiscal year to G5 and calendar month name to G6. The fiscal year starts in April. Format the full start year, a hyphen and last two digits of the next year. Missing, short or nonnumeric periods leave all header cells untouched.

**Conditions**

- The return period has at least six characters and its first two and next four parse as integers.

**Edge cases**

- The month-name lookup is outside numeric conversion handling.
- A month number past the last calendar month raises an error and month 0 writes a blank month name. The month shown is the one in `ret_period`, which for a quarterly report is the quarter's last month ([I-GSTR3B-ISD-206](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-206)).

**Formula**

Start year = calendar year for months at least 4, otherwise calendar year minus one.

**Evidence** [gstr_3b_report.py L341–345](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L341-L345) `<module>`; [gstr_3b_report.py L370–374](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L370-L374) `<module>`; [gstr_3b_report.py L459–476](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L459-L476) `GSTR3BExcelExporter._set_header_info`; [gstr_3b_report.py L478–486](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L478-L486) `GSTR3BExcelExporter._get_fiscal_year`

---

<a id="i-gstr3b-isd-218"></a>

### I-GSTR3B-ISD-218 · Write supply cells

`report` · trigger `called-by:generate_excel` · applies to GSTR 3B Report · India-specific · confidence high

Rows 11 through 15 represent taxable, zero-rated, nil or exempt, inward reverse charge and non-GST respectively. Row 23 receives operator registered supply. Column C takes taxable value throughout. D and G take IGST and cess on taxable, zero-rated and reverse charge. E takes CGST on taxable and reverse charge. Leave SGST to the template.

**Conditions**

- The workbook receives the supply sections.

**Evidence** [gstr_3b_report.py L346–352](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L346-L352) `<module>`; [gstr_3b_report.py L376–383](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L376-L383) `<module>`; [gstr_3b_report.py L422–430](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L422-L430) `<module>`; [gstr_3b_report.py L488–501](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L488-L501) `GSTR3BExcelExporter._set_outward_supplies`; [gstr_3b_report.py L503–505](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L503-L505) `GSTR3BExcelExporter._set_ecommerce_supplies`

---

<a id="i-gstr3b-isd-219"></a>

### I-GSTR3B-ISD-219 · Lay out interstate supplies

`report` · trigger `called-by:generate_excel` · applies to GSTR 3B Report · India-specific · confidence high

Pad state codes to two characters with zero, default missing codes to 00 and join to the mapped state or Other Territory with a hyphen. Sum each two-decimal taxable value and IGST by formatted place and category. Sort place labels and start at row 88. Put place in B and value/tax pairs in C/D for unregistered, E/F for composition and G/H for UIN, using zeros for missing categories.

**Conditions**

- At least one interstate disclosure exists.

**Evidence** [gstr_3b_report.py L353–354](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L353-L354) `<module>`; [gstr_3b_report.py L338–338](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L338-L338) `<module>`; [gstr_3b_report.py L507–516](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L507-L516) `GSTR3BExcelExporter._set_inter_state_supplies`; [gstr_3b_report.py L518–541](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L518-L541) `GSTR3BExcelExporter._group_by_place_of_supply`; [gstr_3b_report.py L543–555](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L543-L555) `GSTR3BExcelExporter._set_inter_state_row`; [gstr_3b_report.py L599–602](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L599-L602) `GSTR3BExcelExporter._format_place_of_supply`

---

<a id="i-gstr3b-isd-220"></a>

### I-GSTR3B-ISD-220 · Place credit disclosures

`report` · trigger `called-by:generate_excel` · applies to GSTR 3B Report · India-specific · confidence high

Write available IMPG, IMPS, ISRC, ISD and OTH to rows 31 to 35 in order. Reversed RUL and OTH use 37 and 38, ineligible RUL and OTH use 41 and 42. Write IGST in C and cess in F, adding CGST in D except for imports. Skip unknown types and leave net and state formulas untouched.

**Conditions**

- An entry type is recognized in its section.

**Evidence** [gstr_3b_report.py L355–364](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L355-L364) `<module>`; [gstr_3b_report.py L385–390](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L385-L390) `<module>`; [gstr_3b_report.py L398–430](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L398-L430) `<module>`; [gstr_3b_report.py L557–561](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L557-L561) `GSTR3BExcelExporter._set_itc_details`; [gstr_3b_report.py L563–571](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L563-L571) `GSTR3BExcelExporter._populate_itc_sections`

---

<a id="i-gstr3b-isd-221"></a>

### I-GSTR3B-ISD-221 · Write inward values and protect merged cells

`report` · trigger `called-by:generate_excel` · applies to GSTR 3B Report · India-specific · confidence high

For inward supplies write GST on row 48 and NONGST on 49 with interstate in D and intrastate in E. Ignore other types. Across section writes, default missing values to zero and round to two decimals. Skip merged placeholder cells.

**Conditions**

- A section value has a mapped column.

**Evidence** [gstr_3b_report.py L365–368](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L365-L368) `<module>`; [gstr_3b_report.py L392–396](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L392-L396) `<module>`; [gstr_3b_report.py L412–415](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L412-L415) `<module>`; [gstr_3b_report.py L573–581](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L573-L581) `GSTR3BExcelExporter._set_inward_supplies`; [gstr_3b_report.py L583–591](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L583-L591) `GSTR3BExcelExporter._set_section_data`; [gstr_3b_report.py L593–596](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L593-L596) `GSTR3BExcelExporter._set_cell`

---

<a id="i-gstr3b-isd-222"></a>

### I-GSTR3B-ISD-222 · Select the inward population

`report` · trigger `report:GSTR-3B, report:GSTR-3B Details, report:GST Purchase Register, report:HSN-wise Summary of Inward Supplies` · applies to GSTR 3B Report · India-specific · confidence high

Prepare purchase, customs, journal and ISD parent and child sources with cached GST Settings. The ITC Claim Period filter uses all months in the inclusive range for purchases, customs and ISD receipts, swapping reversed bounds. Null claim periods compare as empty. Journals and other modes use the posting date interval.

**Conditions**

- The document is submitted, belongs to the requested company and matches any supplied company GSTIN.

**Settings**

- The report `filter_by` selects claim period instead of posting date for supported types.

**Edge cases**

- Under the claim-period filter a purchase, bill of entry or distributor receipt whose period is empty or Deferred is left out whatever its posting date, and one posted outside the interval but claimed inside it is included.
- The reports GSTR-3B Details and GST Purchase Register and the inward HSN summary reach the same queries with their own filters.

**Evidence** [gstr3b_inward_data.py L225–234](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L225-L234) `GSTR3BInwardQuery.__init__`; [gstr3b_inward_data.py L236–243](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L236-L243) `GSTR3BInwardQuery.apply_itc_period_filter`; [gstr3b_inward_data.py L428–439](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L428-L439) `GSTR3BInwardQuery.get_query_with_common_filters`; [gstr3b_inward_data.py L443–445](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L443-L445) `GSTR3BInwardInvoices.__init__`; [itc_claim.py L32–33](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L32-L33) `<module>`; [itc_claim.py L179–187](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L179-L187) `<module>`; [__init__.py L1467–1479](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1467-L1479) `<module>`; [gstr_3b_details.py L57–62](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstr_3b_details/gstr_3b_details.py#L57-L62) `BaseGSTR3BDetails.get_filtered_inward_data`; [gst_purchase_register.py L256–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L256-L269) `get_data`; [hsn_wise_summary_of_inward_supplies.py L24–36](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_inward_supplies/hsn_wise_summary_of_inward_supplies.py#L24-L36) `get_data`; [itc_claim.py L34–34](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/itc_claim.py#L34-L34) `<module>`

**Tests cited** `TestITCClaim.test_apply_period_filter_uses_full_itc_period_range`, `TestITCClaim.test_get_periods_between_date`

---

<a id="i-gstr3b-isd-223"></a>

### I-GSTR3B-ISD-223 · Exclude customs-covered purchases

`calculation` · trigger `report:GSTR-3B` · applies to GSTR 3B Report · India-specific · confidence high

Join items to purchases by parent. Retain voucher, date, classification, parties, reverse charge, item eligibility, code, treatment, HSN, unit and quantity. Coalesce absent reason, place, category, supplier registration and treatment to empty. Add both cess amounts and retain signed item values.

**Conditions**

- The purchase matches common filters and both `is_boe_applicable` and `is_out_of_scope_of_gst` are zero.

**Formula**

Rate = central + state + integrated rates. Total tax = central + state + integrated amounts + combined cess. Total amount = taxable value + total tax.

**Evidence** [gstr3b_inward_data.py L245–293](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L245-L293) `GSTR3BInwardQuery.get_base_purchase_query`

**Tests cited** `TestGSTR3BReport.test_itc_from_pi_when_boe_not_applicable`, `TestGSTR3BReport.test_itc_from_boe_when_boe_applicable`

---

<a id="i-gstr3b-isd-224"></a>

### I-GSTR3B-ISD-224 · Read import credit from customs

`calculation` · trigger `report:GSTR-3B` · applies to GSTR 3B Report · India-specific · confidence high

Every joined item supplies import-of-goods classification, GSTIN, eligibility, code, HSN, unit, quantity and taxable value. Add ordinary and non-ad-valorem cess into the cess component. Use bill item amounts directly.

**Conditions**

- The bill meets common filters and has matching item rows.

**Formula**

Rate = sum of the three GST rates. Total tax = CGST + SGST + IGST + both cesses. Total amount = taxable value + total tax.

**Evidence** [gstr3b_inward_data.py L295–335](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L295-L335) `GSTR3BInwardQuery.get_base_boe_query`

**Tests cited** `TestGSTR3BReport.test_bill_of_entry_impg_itc_in_gstr3b`, `TestGSTR3BReport.test_gstr_3b_report_includes_boe_in_import_of_goods`, `TestGSTR3BReport.test_gstr_3b_report_includes_boe_cess_non_advol_in_csamt`, `TestGSTR3BReport.test_itc_from_boe_when_boe_applicable`

---

<a id="i-gstr3b-isd-225"></a>

### I-GSTR3B-ISD-225 · Read reversal and reclaim journals

`calculation` · trigger `report:GSTR-3B` · applies to GSTR 3B Report · India-specific · confidence high

Join account rows by parent and group by journal name. Select tax rows by matching GST type, combining both cesses. For reversals take account-currency credit minus debit. For reclaims take debit minus credit. Unmatched rows contribute zero and null reason becomes empty.

**Conditions**

- The journal meets common filters, opening is No and type is Reversal Of ITC or Reclaim of ITC Reversal.

**Edge cases**

- Every account row of the journal that carries one of the GST tax types counts, whichever account it is.
- Journal rows carry no taxable value.

**Formula**

Total tax and total amount both equal the sum of signed account-currency movements across the five tax types.

**Evidence** [gstr3b_inward_data.py L337–383](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L337-L383) `GSTR3BInwardQuery.get_base_je_query`; [__init__.py L15–23](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L15-L23) `<module>`

**Tests cited** `TestGSTR3BReport.test_itc_reversal_journal_entry_is_included_in_gstr_3b`, `TestGSTR3BReport.test_itc_reversal_journal_entry_with_others_is_included_in_gstr_3b`

---

<a id="i-gstr3b-isd-226"></a>

### I-GSTR3B-ISD-226 · Read received distributor credit

`calculation` · trigger `report:GSTR-3B` · applies to GSTR 3B Report · India-specific · confidence high

Carry receipt eligibility, GSTIN, item code and HSN. Use distributed expense as taxable value and distributed components as signed tax, combining both cesses. Preserve negative credit notes.

**Conditions**

- The receipt meets common filters and its source item matches both parent name and recipient parent type.

**Formula**

Total tax = sum of the five distributed taxes. Total amount = distributed expense + total tax.

**Evidence** [gstr3b_inward_data.py L385–426](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L385-L426) `GSTR3BInwardQuery.get_base_isd_query`

**Tests cited** `TestGSTR3BReport.test_isd_recipient_invoice_in_itc_available`, `TestGSTR3BReport.test_ineligible_isd_recipient_invoice_nets_to_zero`, `TestGSTR3BReport.test_credit_note_only_period_nets_negative`

---

<a id="i-gstr3b-isd-227"></a>

### I-GSTR3B-ISD-227 · Dispatch inward sources

`report` · trigger `report:GSTR-3B, report:HSN-wise Summary of Inward Supplies` · applies to GSTR 3B Report · India-specific · confidence high

Read Purchase Invoice, Bill of Entry, Journal Entry and ISD Recipient Invoice in that order for a full run. Execute the appropriate query, classify rows and optionally group after processing. Without the grouping flag return item data.

**Conditions**

- The caller selects a supported source or requests all.

**Refused when**

- An unsupported source type raises an error naming that type.

**Edge cases**

- The inward HSN summary calls the per-source reader for purchases and bills of entry only, drops the rows classified as ITC Reversed and applies its own HSN code filter.

**Evidence** [gstr3b_inward_data.py L14–14](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L14-L14) `<module>`; [gstr3b_inward_data.py L447–456](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L447-L456) `GSTR3BInwardInvoices.get_all_data`; [gstr3b_inward_data.py L478–496](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L478-L496) `GSTR3BInwardInvoices.get_data`; [hsn_wise_summary_of_inward_supplies.py L24–36](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/hsn_wise_summary_of_inward_supplies/hsn_wise_summary_of_inward_supplies.py#L24-L36) `get_data`

**Tests cited** `TestGSTR3BReport.test_gstr_3b_report`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr3b-isd-228"></a>

### I-GSTR3B-ISD-228 · Restrict inward drilldown

`report` · trigger `report:GSTR-3B Details, report:GST Purchase Register` · applies to GSTR 3B Report · India-specific · confidence high

Section 4 reads all supported sources for available, reversed and ineligible classes. Section 5 reads purchases only for composition, exempt, nil and non-GST. Unknown sections supply no sources. Optionally group before filtering by the supplied nonempty list or the flattened section defaults. An empty resolved list leaves rows unchanged.

**Conditions**

- The caller supplies a section and optional subcategories.
- GSTR-3B Details always groups by invoice; the GST Purchase Register groups unless its summary choice is Summary by Item.

**Edge cases**

- Membership is tested with a plain containment check, so a single subcategory passed as text rather than a list is matched as a substring, and a row with an empty subcategory would then pass.

**Evidence** [gstr3b_inward_data.py L40–69](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L40-L69) `<module>`; [gstr3b_inward_data.py L458–470](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L458-L470) `GSTR3BInwardInvoices.get_section_data`; [gstr3b_inward_data.py L473–476](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L473-L476) `GSTR3BInwardInvoices.get_section_sub_categories`; [gstr3b_inward_data.py L594–598](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L594-L598) `GSTR3BInwardInvoices.get_filtered_invoices`; [gstr_3b_details.py L57–62](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gstr_3b_details/gstr_3b_details.py#L57-L62) `BaseGSTR3BDetails.get_filtered_inward_data`; [gst_purchase_register.py L256–269](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/report/gst_purchase_register/gst_purchase_register.py#L256-L269) `get_data`

---

<a id="i-gstr3b-isd-229"></a>

### I-GSTR3B-ISD-229 · Classify first, then add disclosures

`state` · trigger `report:GSTR-3B` · applies to GSTR 3B Report · India-specific · confidence high

For a row lacking subcategory, choose the first passing category in definition order and apply its subcategory setter. Mark HSN grouping, calculate location values and normalize units before appending. Only available credit can produce additional copies. Test reversal then reclaim independently and append a recategorized copy for each matching configured predicate.

**Conditions**

- The query returned rows for a supported type.

**Steps**

1. For a row without a subcategory use the first matching classification.
2. Prepare the HSN, location and unit information and append the primary row.
3. For available credit, test reversal and reclaim independently in that order and add any matching disclosures.

**Evidence** [gstr3b_inward_data.py L498–527](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L498-L527) `GSTR3BInwardInvoices.get_processed_invoices`; [gstr3b_inward_data.py L565–569](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L565-L569) `GSTR3BInwardInvoices.set_invoice_category`; [gstr3b_inward_data.py L571–574](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L571-L574) `GSTR3BInwardInvoices.set_invoice_sub_category`

**Tests cited** `TestGSTR3BReport.test_mixed_item_section_17_5_pi_reverses_only_ineligible_item`, `TestGSTR3BReport.test_ineligible_isd_recipient_invoice_nets_to_zero`

**Audit** round 3 (after the re-read): faithful

---

<a id="i-gstr3b-isd-230"></a>

### I-GSTR3B-ISD-230 · Classify purchase credit in precedence order

`report` · trigger `report:GSTR-3B` · applies to GSTR 3B Report · India-specific · confidence high

Nil-rated, exempt or composition purchases take the combined group first, then non-GST treatment takes its own group. Otherwise the place restriction reason produces ineligible credit only. All other purchases use their ITC classification as available credit. An ineligible item outside the place restriction also qualifies for reversal when available.

**Conditions**

- The purchase item needs classification.

**Edge cases**

- A nil-rated, exempt, composition or non-GST purchase line never produces a reversal row, even when marked ineligible.
- A line with no ITC classification receives a blank sub-category and is then absent from the table 4 totals.

**Evidence** [gstr3b_inward_data.py L71–93](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L71-L93) `<module>`; [gstr3b_inward_data.py L153–158](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L153-L158) `GSTR3BCategoryConditions.is_composition_nil_rated_or_exempted`; [gstr3b_inward_data.py L160–161](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L160-L161) `GSTR3BCategoryConditions.is_non_gst`; [gstr3b_inward_data.py L163–164](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L163-L164) `GSTR3BCategoryConditions.is_itc_available`; [gstr3b_inward_data.py L166–167](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L166-L167) `GSTR3BCategoryConditions.is_ineligible_itc`; [gstr3b_inward_data.py L169–170](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L169-L170) `GSTR3BCategoryConditions.is_itc_reversed`; [gstr3b_inward_data.py L192–193](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L192-L193) `GSTR3BSubcategory.set_for_composition_nil_rated_or_exempted`; [gstr3b_inward_data.py L195–196](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L195-L196) `GSTR3BSubcategory.set_for_non_gst`; [gstr3b_inward_data.py L198–199](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L198-L199) `GSTR3BSubcategory.set_for_itc_available`; [gstr3b_inward_data.py L201–206](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L201-L206) `GSTR3BSubcategory.set_for_itc_reversed`; [gstr3b_inward_data.py L208–209](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L208-L209) `GSTR3BSubcategory.set_for_ineligible_itc`; [gstr3b_inward_data.py L515–525](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L515-L525) `GSTR3BInwardInvoices.get_processed_invoices`; [gstr_3b_report.py L234–236](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/doctype/gstr_3b_report/gstr_3b_report.py#L234-L236) `GSTR3BReport._update_eligible_itc_section`

**Tests cited** `TestGSTR3BReport.test_mixed_item_section_17_5_pi_reverses_only_ineligible_item`, `TestGSTR3BReport.test_pos_restricted_pi_with_ineligible_item_is_not_reversed_under_section_17_5`

---

<a id="i-gstr3b-isd-231"></a>

### I-GSTR3B-ISD-231 · Disclose imports and ISD credit gross

`report` · trigger `report:GSTR-3B` · applies to GSTR 3B Report · India-specific · confidence high

Always classify it as available, using goods imports for customs and Input Service Distributor for receipts. When its ineligibility flag is true also reverse it. Reversal uses Others only for that exact reason and the rules 42 and 43 and section 17(5) group otherwise.

**Conditions**

- The row is from a customs bill or distributor receipt.

**Edge cases**

- Neither the customs query nor the distributor query projects `ineligibility_reason`, so their reversals always fall in the rules 42 and 43 and section 17(5) group.

**Evidence** [gstr3b_inward_data.py L95–104](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L95-L104) `<module>`; [gstr3b_inward_data.py L121–130](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L121-L130) `<module>`; [gstr3b_inward_data.py L172–173](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L172-L173) `GSTR3BCategoryConditions.is_itc_available_for_boe`; [gstr3b_inward_data.py L175–176](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L175-L176) `GSTR3BCategoryConditions.is_itc_reversed_for_boe`; [gstr3b_inward_data.py L178–179](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L178-L179) `GSTR3BCategoryConditions.is_itc_available_for_isd`; [gstr3b_inward_data.py L181–182](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L181-L182) `GSTR3BCategoryConditions.is_itc_reversed_for_isd`; [gstr3b_inward_data.py L211–212](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L211-L212) `GSTR3BSubcategory.set_for_itc_available_boe`; [gstr3b_inward_data.py L214–215](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L214-L215) `GSTR3BSubcategory.set_for_itc_reclaimed`; [gstr3b_inward_data.py L217–218](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L217-L218) `GSTR3BSubcategory.set_for_itc_available_isd`; [gstr3b_inward_data.py L201–206](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L201-L206) `GSTR3BSubcategory.set_for_itc_reversed`; [gstr3b_inward_data.py L300–332](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L300-L332) `GSTR3BInwardQuery.get_base_boe_query`; [gstr3b_inward_data.py L393–424](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L393-L424) `GSTR3BInwardQuery.get_base_isd_query`

**Tests cited** `TestGSTR3BReport.test_bill_of_entry_impg_itc_in_gstr3b`, `TestGSTR3BReport.test_isd_recipient_invoice_in_itc_available`, `TestGSTR3BReport.test_ineligible_isd_recipient_invoice_nets_to_zero`

---

<a id="i-gstr3b-isd-232"></a>

### I-GSTR3B-ISD-232 · Classify journal disclosures

`report` · trigger `report:GSTR-3B` · applies to GSTR 3B Report · India-specific · confidence high

A reversal goes to Others only for that reason and otherwise to the statutory group. A reclaim first enters All Other ITC and also generates a reclaim disclosure, so the same credit is not added twice to net.

**Conditions**

- A reversal or reclaim journal enters the report.

**Evidence** [gstr3b_inward_data.py L106–119](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L106-L119) `<module>`; [gstr3b_inward_data.py L184–185](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L184-L185) `GSTR3BCategoryConditions.is_itc_reversed_for_je`; [gstr3b_inward_data.py L187–188](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L187-L188) `GSTR3BCategoryConditions.is_itc_reclaimed`; [gstr3b_inward_data.py L201–206](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L201-L206) `GSTR3BSubcategory.set_for_itc_reversed`; [gstr3b_inward_data.py L214–215](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L214-L215) `GSTR3BSubcategory.set_for_itc_reclaimed`; [gstr3b_inward_data.py L217–218](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L217-L218) `GSTR3BSubcategory.set_for_itc_available_isd`; [gstr3b_inward_data.py L220–221](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L220-L221) `GSTR3BSubcategory.set_for_itc_available_je`

**Tests cited** `TestGSTR3BReport.test_itc_reversal_journal_entry_is_included_in_gstr_3b`, `TestGSTR3BReport.test_itc_reversal_journal_entry_with_others_is_included_in_gstr_3b`

---

<a id="i-gstr3b-isd-233"></a>

### I-GSTR3B-ISD-233 · Split inward value by location

`calculation` · trigger `report:GSTR-3B` · applies to GSTR 3B Report · India-specific · confidence high

For these projected purchase rows SEZ is interstate. Otherwise missing place is local. Compare its first two characters with 96 for Overseas or the supplier GSTIN prefix falling back to company GSTIN. The projection supplies no supplier address. Put the taxable value in the matching location bucket and label the invoice accordingly. Other categories retain two zeros and a blank type.

**Conditions**

- The combined composition group or non-GST category is selected.

**Formula**

Selected location value = taxable value. Opposite location value = zero.

**Evidence** [gstr3b_inward_data.py L529–550](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L529-L550) `GSTR3BInwardInvoices.update_tax_values`; [gstr3b_inward_data.py L245–265](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L245-L265) `GSTR3BInwardQuery.get_base_purchase_query`; [transaction.py L628–676](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/overrides/transaction.py#L628-L676) `<module>`

---

<a id="i-gstr3b-isd-234"></a>

### I-GSTR3B-ISD-234 · Normalize inward units

`defaulting` · trigger `report:GSTR-3B` · applies to GSTR 3B Report · India-specific · confidence high

HSN beginning with 99 forces OTH-OTHERS. Otherwise reuse a per-run unit cache. Prefer the first exact GST Settings unit match, taking the trimmed code before a parenthesis. Else uppercase the unit and match a standard code, then a description, defaulting to OTH. Join code and standard description with a hyphen.

**Conditions**

- An inward row is processed.

**Steps**

1. Give the service prefix priority over unit lookups.
2. For other items reuse a cached result or check the configured unit map.
3. If unmapped, try the uppercase standard code, then the description and then the fallback unit.

**Settings**

- GST Settings `gst_uom_map` overrides standard unit lookup.

**Edge cases**

- A unit mapped in GST Settings to a code that is not a standard GST unit keeps that code with no standard description behind it.

**Evidence** [gstr3b_inward_data.py L552–563](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L552-L563) `GSTR3BInwardInvoices.process_uom`; [__init__.py L1530–1530](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/constants/__init__.py#L1530-L1530) `<module>`; [__init__.py L1020–1037](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/__init__.py#L1020-L1037) `<module>`

---

<a id="i-gstr3b-isd-235"></a>

### I-GSTR3B-ISD-235 · Combine inward lines without merging disclosure classes

`calculation` · trigger `report:GSTR-3B` · applies to GSTR 3B Report · India-specific · confidence high

Use voucher type, voucher number, category and subcategory together. Keep the first row’s other details and add taxable value, integrated, central, state and cess, total tax, total amount and both location amounts for subsequent matches.

**Conditions**

- The caller groups by invoice.

**Edge cases**

- Grouping adds into the first row itself, so fields that are not summed, such as quantity, rate, unit, HSN code and invoice type, keep the first row's value.

**Formula**

Each grouped amount = sum of the same field on matching rows.

**Evidence** [gstr3b_inward_data.py L139–149](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L139-L149) `<module>`; [gstr3b_inward_data.py L576–592](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L576-L592) `GSTR3BInwardInvoices.get_invoice_wise_data`; [gstr3b_inward_data.py L264–267](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_inward_data.py#L264-L267) `GSTR3BInwardQuery.get_base_purchase_query`

**Tests cited** `TestGSTR3BReport.test_multi_item_itc_purchase_invoice_does_not_crash_gstr_3b`

---

<a id="i-gstr3b-isd-236"></a>

### I-GSTR3B-ISD-236 · Collect outward liability by posting date

`report` · trigger `report:GSTR-3B` · applies to GSTR 3B Report · India-specific · confidence high

Force the provided filter object to Posting Date before constructing purchase and sales queries. Concatenate processed sales, reverse-charge purchases and payment movements, grouping only when requested. Purchases reuse the inward base restricted to reverse charge equal to 1, alias invoice name and combine both cesses.

**Conditions**

- The report builds its outward dataset.

**Evidence** [gstr3b_outward_data.py L125–129](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L125-L129) `GSTR3BOutwardInvoices.__init__`; [gstr3b_outward_data.py L131–139](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L131-L139) `GSTR3BOutwardInvoices.get_data`; [gstr3b_outward_data.py L141–143](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L141-L143) `GSTR3BOutwardInvoices.get_outward_invoices`; [gstr3b_outward_data.py L145–158](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L145-L158) `GSTR3BOutwardInvoices.get_inward_invoices`

**Tests cited** `TestGSTR3BReport.test_inward_reverse_charge_purchase_invoice_updates_isup_rev`, `TestGSTR3BReport.test_taxable_sales_invoice`, `TestGSTR3BReport.test_payment_entry_advance`

---

<a id="i-gstr3b-isd-237"></a>

### I-GSTR3B-ISD-237 · Read sales for liability

`report` · trigger `report:GSTR-3B` · applies to GSTR 3B Report · India-specific · confidence high

Join items and apply any supplied company, GSTIN and inclusive posting-day bounds. Order descending by posting date, invoice name and item code. Preserve return data, taxable value and GST amounts. Sum local and integrated rates and combine both cess amounts. A missing treatment becomes Not Defined.

**Conditions**

- Sales invoices are submitted and within GST scope.

**Edge cases**

- The sales query has no other exclusions: returns, debit notes, opening invoices and invoices between the company's own registrations are all read.

**Evidence** [gstr3b_outward_data.py L141–143](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L141-L143) `GSTR3BOutwardInvoices.get_outward_invoices`; [gstr_1_data.py L81–177](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr_1/gstr_1_data.py#L81-L177) `<module>`

**Tests cited** `TestGSTR3BReport.test_taxable_sales_invoice`, `TestGSTR3BReport.test_zero_rated_sales_invoice`

---

<a id="i-gstr3b-isd-238"></a>

### I-GSTR3B-ISD-238 · Assign outward treatment in order

`report` · trigger `report:GSTR-3B` · applies to GSTR 3B Report · India-specific · confidence high

Choose the first matching sales class in order of nil or exempt, non-GST, operator GSTIN together with reverse charge, zero-rated and residual taxable. Purchases require reverse charge and go to inward reverse charge. Start with interstate flag clear, drop unclassified rows and apply tax adjustments before setting that flag.

**Conditions**

- The row comes from the sales or reverse-charge purchase query.

**Edge cases**

- Taxable is the residual class, so any treatment other than the listed ones, including a missing one, is reported as taxable unless the operator test applies.

**Evidence** [gstr3b_outward_data.py L62–95](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L62-L95) `<module>`; [gstr3b_outward_data.py L99–100](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L99-L100) `GSTR3BCategoryConditions.is_nil_rated_exempted`; [gstr3b_outward_data.py L102–103](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L102-L103) `GSTR3BCategoryConditions.is_non_gst`; [gstr3b_outward_data.py L105–107](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L105-L107) `GSTR3BCategoryConditions.is_ecom_9_5`; [gstr3b_outward_data.py L109–110](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L109-L110) `GSTR3BCategoryConditions.is_zero_rated`; [gstr3b_outward_data.py L112–118](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L112-L118) `GSTR3BCategoryConditions.is_taxable`; [gstr3b_outward_data.py L120–121](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L120-L121) `GSTR3BCategoryConditions.is_inward_reverse_charge`; [gstr3b_outward_data.py L231–245](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L231-L245) `GSTR3BOutwardInvoices.get_processed_invoices`; [gstr3b_outward_data.py L269–274](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L269-L274) `GSTR3BOutwardInvoices.set_invoice_category`

**Tests cited** `TestGSTR3BReport.test_taxable_sales_invoice`, `TestGSTR3BReport.test_zero_rated_sales_invoice`, `TestGSTR3BReport.test_nil_rated_sales_invoice`, `TestGSTR3BReport.test_exempted_sales_invoice`, `TestGSTR3BReport.test_sales_ecommerce_9_5`

---

<a id="i-gstr3b-isd-239"></a>

### I-GSTR3B-ISD-239 · Remove supplier tax on reverse-charge sales

`calculation` · trigger `report:GSTR-3B` · applies to GSTR 3B Report · India-specific · confidence high

Clear integrated, central, state and total cess amounts without changing taxable value. Leave other sales and every purchase unchanged.

**Conditions**

- A Sales Invoice carries reverse charge.

**Edge cases**

- The E-Commerce 9(5) class consists of reverse-charge sales, so it always reports taxable value with zero taxes.

**Formula**

For matching sales, all four reported tax amounts equal zero.

**Evidence** [gstr3b_outward_data.py L250–258](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L250-L258) `GSTR3BOutwardInvoices.set_tax_amounts`; [gstr3b_outward_data.py L105–107](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L105-L107) `GSTR3BCategoryConditions.is_ecom_9_5`

**Tests cited** `TestGSTR3BReport.test_reverse_charge_sales_invoice`, `TestGSTR3BReport.test_rcm_outward_liability`

---

<a id="i-gstr3b-isd-240"></a>

### I-GSTR3B-ISD-240 · Qualify interstate sales for separate disclosure

`report` · trigger `report:GSTR-3B` · applies to GSTR 3B Report · India-specific · confidence high

Set the integer flag only for Unregistered, Registered Composition or UIN Holders with both positive IGST and positive GST rate. Missing amounts count as zero. Other categories and negative returns fail this test.

**Conditions**

- The source is a taxable Sales Invoice.

**Evidence** [gstr3b_outward_data.py L14–14](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L14-L14) `<module>`; [gstr3b_outward_data.py L247–248](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L247-L248) `GSTR3BOutwardInvoices.set_inter_state_supply_flag`; [gstr3b_outward_data.py L260–267](https://github.com/resilient-tech/india-compliance/blob/e5fa881547471e1e668e6c1298310ec408e62948/india_compliance/gst_india/utils/gstr3b/gstr3b_outward_data.py#L260-L267) `GSTR3BOutwardInvoices.is_part_of_inter_state_supplies`

**Tests cited** `TestGSTR3BReport.test_eco_rc_to_composition_not_double_reported_in_section_3_2`, `TestGSTR3BReport.test_inter_state_advance_payment_entry`

---
