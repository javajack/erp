---
title: "E-invoice, e-way bill, GSTIN and PAN checks and the government API clients"
description: "What the resilient-tech/india-compliance code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 2
pagefind: true
---

:::note[Where this comes from]
Digested from `resilient-tech/india-compliance` at commit `e5fa88154747` (8,112 lines of logic in 33 files). **469 rules**, each citing the code it describes.

Mechanical check: **pass**. Independent audit after corrections: **not yet run** sampled rules judged fully faithful (first audit, before corrections: 34 of 70). Line-by-line re-read after those audits: **done**. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


## Purpose and scope

This chapter describes the India Compliance version-16 snapshot at `e5fa881547471e1e668e6c1298310ec408e62948`, reviewed on 26 December 2026. It documents application behavior at that revision. A configuration date or a portal diagnostic here describes what this application does. It does not establish the current law or the live service contract.

An invoice registration number (IRN) identifies the electronic invoice. A waybill identifies a movement of goods. One submission can produce both identifiers, or the movement can be registered separately. Keep three records distinct throughout the implementation — the accounting or movement document, the durable portal log keyed by the issued identifier, and the integration request recording an individual service call. Cancelling a registration clears the live link while retaining its log ([I-EINV-EWB-188](/kb/rules/i-einv-ewb-2/#i-einv-ewb-188), [I-EINV-EWB-192](/kb/rules/i-einv-ewb-2/#i-einv-ewb-192), [I-EINV-EWB-269](/kb/rules/i-einv-ewb-3/#i-einv-ewb-269), [I-EINV-EWB-273](/kb/rules/i-einv-ewb-3/#i-einv-ewb-273)).

## Entities

All nine definitions omit submission. Submit and cancel permissions in the operational rules belong to the underlying transaction. The rules in the final column enumerate field types, conditional controls, uniqueness, naming and role grants.

| Entity | What it represents | Key data | Relations | Lifecycle flags and rules |
|---|---|---|---|---|
| GST Settings | Site configuration | Feature switches, dates, account mappings, thresholds, credentials, public keys | Owns child tables including GST Credential | A tracked singleton with quick entry. Accounts Manager, Accounts User and System Manager each have create, read and write access. [I-EINV-EWB-349](/kb/rules/i-einv-ewb-3/#i-einv-ewb-349) through [I-EINV-EWB-369](/kb/rules/i-einv-ewb-3/#i-einv-ewb-369) |
| GST Credential | Login and session for a registration and service | Company, GSTIN, service, username, password, application and session keys, token, expiry, IP | Child of GST Settings | Random name and no independent grants. [I-EINV-EWB-341](/kb/rules/i-einv-ewb-3/#i-einv-ewb-341) through [I-EINV-EWB-345](/kb/rules/i-einv-ewb-3/#i-einv-ewb-345) |
| GST HSN Code | Classification master for goods and services | Unique code, description and tax rows | Supplies Item Tax replacements for matching Items | Named by code and tracks changes. [I-EINV-EWB-346](/kb/rules/i-einv-ewb-3/#i-einv-ewb-346) through [I-EINV-EWB-348](/kb/rules/i-einv-ewb-3/#i-einv-ewb-348) |
| GSTIN | Registration status and filing history | Registration and cancellation dates, status, block flag, transporter state, last check, filing cutoff | Party and company lookups use the registration | Unique registration name, read-oriented permissions. [I-EINV-EWB-370](/kb/rules/i-einv-ewb-3/#i-einv-ewb-370) through [I-EINV-EWB-374](/kb/rules/i-einv-ewb-4/#i-einv-ewb-374) |
| GSTR Action | History of return service requests | Request type and ID, token, status and timestamp | Child of the invoking document with an Integration Request link | Renamable child. [I-EINV-EWB-130](/kb/rules/i-einv-ewb-2/#i-einv-ewb-130) and [I-EINV-EWB-375](/kb/rules/i-einv-ewb-4/#i-einv-ewb-375) through [I-EINV-EWB-378](/kb/rules/i-einv-ewb-4/#i-einv-ewb-378) |
| PAN | Cached taxpayer identity result | Unique PAN, status and update time | Queried independently by PAN | Uppercase name, live refresh disabled. [I-EINV-EWB-131](/kb/rules/i-einv-ewb-2/#i-einv-ewb-131) through [I-EINV-EWB-135](/kb/rules/i-einv-ewb-2/#i-einv-ewb-135) and [I-EINV-EWB-379](/kb/rules/i-einv-ewb-4/#i-einv-ewb-379) through [I-EINV-EWB-381](/kb/rules/i-einv-ewb-4/#i-einv-ewb-381) |
| Turnover Record | Company turnover for a state and date interval | Required period, company, state and nonnegative amount, optional GSTIN | Used for the preceding financial year | Renamable, tracked, series `TRN-.YY.-`. [I-EINV-EWB-382](/kb/rules/i-einv-ewb-4/#i-einv-ewb-382) through [I-EINV-EWB-385](/kb/rules/i-einv-ewb-4/#i-einv-ewb-385) |
| e-Invoice Log | Evidence of an issued IRN | Acknowledgement, signed invoice and QR, decoded data, sandbox and cancellation fields | Dynamic source-document link | Unique IRN name. [I-EINV-EWB-386](/kb/rules/i-einv-ewb-4/#i-einv-ewb-386) through [I-EINV-EWB-391](/kb/rules/i-einv-ewb-4/#i-einv-ewb-391) |
| e-Waybill Log | Movement and print evidence | Number, creation, expiry, portal response, freshness, cancellation, extension plan | Dynamic source-document link | Unique number, renamable and tracked. Stock roles have owner-limited grants. [I-EINV-EWB-392](/kb/rules/i-einv-ewb-4/#i-einv-ewb-392) through [I-EINV-EWB-398](/kb/rules/i-einv-ewb-4/#i-einv-ewb-398) |

## Lifecycle and states

| Event | State change and guards | Rules |
|---|---|---|
| Invoice validation | An ineligible transaction becomes **Not Applicable**. Eligible submitted documents without an IRN become **Pending** after mandatory checks. Eligible drafts do not receive Pending here. | [I-EINV-EWB-196](/kb/rules/i-einv-ewb-2/#i-einv-ewb-196) through [I-EINV-EWB-202](/kb/rules/i-einv-ewb-2/#i-einv-ewb-202) |
| Sales waybill validation | A submitted Sales Invoice with no prior waybill status becomes **Manually Generated** for an existing number, **Pending** if goods and threshold checks pass, otherwise **Not Applicable**. | [I-EINV-EWB-340](/kb/rules/i-einv-ewb-3/#i-einv-ewb-340) |
| Successful registration | Write the identifier and **Generated**, request versioning, then upsert the corresponding log. Manual entry uses **Manually Generated**. Only Sales Invoice receives the waybill status in the success handler. | [I-EINV-EWB-188](/kb/rules/i-einv-ewb-2/#i-einv-ewb-188), [I-EINV-EWB-193](/kb/rules/i-einv-ewb-2/#i-einv-ewb-193), [I-EINV-EWB-269](/kb/rules/i-einv-ewb-3/#i-einv-ewb-269), [I-EINV-EWB-288](/kb/rules/i-einv-ewb-3/#i-einv-ewb-288), [I-EINV-EWB-444](/kb/rules/i-einv-ewb-4/#i-einv-ewb-444) |
| Failed generation | Duplicate attempts retain status. Inapplicability selects **Not Applicable**. Validation and unexpected failures select **Failed**. Provider errors use **Auto-Retry** only if the retry worker covers the document and the setting and environment permit it. | [I-EINV-EWB-182](/kb/rules/i-einv-ewb-2/#i-einv-ewb-182) through [I-EINV-EWB-184](/kb/rules/i-einv-ewb-2/#i-einv-ewb-184), [I-EINV-EWB-266](/kb/rules/i-einv-ewb-3/#i-einv-ewb-266) through [I-EINV-EWB-268](/kb/rules/i-einv-ewb-3/#i-einv-ewb-268) |
| Change after submission | Sales Invoice and Purchase Invoice run `set_e_invoice_status_after_submit` on `on_update_after_submit`. Eligibility is reconsidered for party address or supply-place edits. Existing IRNs and cancelled registrations are protected. Eligible failed or retrying invoices retain their previous state. | [I-EINV-EWB-203](/kb/rules/i-einv-ewb-2/#i-einv-ewb-203) |
| Source cancellation | A cancelled invoice still bearing an IRN becomes **Pending Cancellation** during status evaluation. Portal cancellation and manual recording use **Cancelled** and **Manually Cancelled** respectively. The cancellation log retains the former identifier. | [I-EINV-EWB-192](/kb/rules/i-einv-ewb-2/#i-einv-ewb-192), [I-EINV-EWB-194](/kb/rules/i-einv-ewb-2/#i-einv-ewb-194), [I-EINV-EWB-201](/kb/rules/i-einv-ewb-2/#i-einv-ewb-201), [I-EINV-EWB-273](/kb/rules/i-einv-ewb-3/#i-einv-ewb-273), [I-EINV-EWB-289](/kb/rules/i-einv-ewb-3/#i-einv-ewb-289) |
| Amendment | Before insertion each supported transaction clears inherited waybill, IRN and corresponding status fields that exist on the new document. | [I-EINV-EWB-253](/kb/rules/i-einv-ewb-3/#i-einv-ewb-253) |

The log role grants permit deletion in specific cases. No package trash handler cancels an identifier on the portal or restores the transaction link when a log is deleted. An absent waybill log can therefore prevent ordinary fetch or print selection ([I-EINV-EWB-283](/kb/rules/i-einv-ewb-3/#i-einv-ewb-283), [I-EINV-EWB-292](/kb/rules/i-einv-ewb-3/#i-einv-ewb-292), [I-EINV-EWB-387](/kb/rules/i-einv-ewb-4/#i-einv-ewb-387), [I-EINV-EWB-393](/kb/rules/i-einv-ewb-4/#i-einv-ewb-393)).

On a submitted invoice subject to GST checks, the before-update hook copies a changed customer or supplier address registration and category to the corresponding fields, using blank and Unregistered for absent values. Where a scope flag exists it compares GST scope even without an address edit. An address or supply-place change is blocked by either portal link. Sales edits also face the filed-period lock when enabled, with exemptions for Administrator and the configured role. Allowed changes proceed through return-data freshness handling on sales, supply-place and overseas checks, the sales OIDAR restriction, configured registration checks, category and tax-account validation ([I-EINV-EWB-117](/kb/rules/i-einv-ewb-1/#i-einv-ewb-117), [I-EINV-EWB-421](/kb/rules/i-einv-ewb-4/#i-einv-ewb-421), [I-EINV-EWB-426](/kb/rules/i-einv-ewb-4/#i-einv-ewb-426), [I-EINV-EWB-439](/kb/rules/i-einv-ewb-4/#i-einv-ewb-439) through [I-EINV-EWB-443](/kb/rules/i-einv-ewb-4/#i-einv-ewb-443)).

After the update, skipped GST checks, an existing IRN, either cancelled invoice status or no relevant change prevent reassessment. A new Pending result preserves an existing Failed or Auto-Retry status. Separately, changing sales line grouping with either portal link produces a warning. Later shipping details remain subject to filing restrictions. Ordinary transport edits with a linked waybill are blocked. Without one, a populated transporter ID is trimmed, uppercased and checked for 15 characters without a checksum ([I-EINV-EWB-203](/kb/rules/i-einv-ewb-2/#i-einv-ewb-203), [I-EINV-EWB-425](/kb/rules/i-einv-ewb-4/#i-einv-ewb-425) through [I-EINV-EWB-428](/kb/rules/i-einv-ewb-4/#i-einv-ewb-428)).

## Main flows

### Issue an invoice

1. Resolve company scope and dates. A purchase self-invoice requires reverse charge, no supplier GSTIN and GST scope. Its supplier is the seller. An overseas supplier's country appears on each import line. Normal sales use the company as seller ([I-EINV-EWB-114](/kb/rules/i-einv-ewb-1/#i-einv-ewb-114), [I-EINV-EWB-196](/kb/rules/i-einv-ewb-2/#i-einv-ewb-196), [I-EINV-EWB-242](/kb/rules/i-einv-ewb-2/#i-einv-ewb-242), [I-EINV-EWB-244](/kb/rules/i-einv-ewb-2/#i-einv-ewb-244), [I-EINV-EWB-248](/kb/rules/i-einv-ewb-2/#i-einv-ewb-248)).
2. Both automatic paths require API access and their respective automatic generation switches. A Pending invoice takes priority when automatic invoicing runs. Standalone generation requires a Pending sales waybill and excludes returns and debit notes. Dispatch waits for commit. A purchase waybill uses the direct service even if the self-invoice has an IRN ([I-EINV-EWB-207](/kb/rules/i-einv-ewb-2/#i-einv-ewb-207), [I-EINV-EWB-208](/kb/rules/i-einv-ewb-2/#i-einv-ewb-208), [I-EINV-EWB-261](/kb/rules/i-einv-ewb-3/#i-einv-ewb-261)).
3. Load with submit permission. Check existing IRN and reporting age, then validate and assemble the data. A marked outage enters failure or retry handling except in non-test sandbox. If the portal is available and a web response is still pending, either the shared slow flag or a site call aged at least five but under sixty seconds defers generation by type and name, with strict errors off. Queued AJAX callers receive a delay notice ([I-EINV-EWB-177](/kb/rules/i-einv-ewb-2/#i-einv-ewb-177) through [I-EINV-EWB-179](/kb/rules/i-einv-ewb-2/#i-einv-ewb-179), [I-EINV-EWB-182](/kb/rules/i-einv-ewb-2/#i-einv-ewb-182), [I-EINV-EWB-262](/kb/rules/i-einv-ewb-3/#i-einv-ewb-262)).
4. Generate through the selected invoice client. Synchronize a rejected registration once where eligible. For a duplicate, retrieve the earlier document, compare buyer and total if signed data exists and decline inconsistent links. A portal age restriction can return instructions for a second taxpayer call that may require OTP ([I-EINV-EWB-180](/kb/rules/i-einv-ewb-2/#i-einv-ewb-180) through [I-EINV-EWB-187](/kb/rules/i-einv-ewb-2/#i-einv-ewb-187)).
5. Write the IRN and status and request versioning before decoding signed data. Missing signed content leaves a null decoded field. Acknowledgements use strict parsing without day-first preference. The sandbox flag is a caller argument defaulting to false, including for manual links. A returned waybill triggers a fresh prior-image load and movement processing before the invoice success alert ([I-EINV-EWB-188](/kb/rules/i-einv-ewb-2/#i-einv-ewb-188), [I-EINV-EWB-189](/kb/rules/i-einv-ewb-2/#i-einv-ewb-189), [I-EINV-EWB-193](/kb/rules/i-einv-ewb-2/#i-einv-ewb-193), [I-EINV-EWB-269](/kb/rules/i-einv-ewb-3/#i-einv-ewb-269) through [I-EINV-EWB-271](/kb/rules/i-einv-ewb-3/#i-einv-ewb-271)).

### Issue, recover and maintain a waybill

1. Choose the source number and direction. A populated supplier bill number wins only on a non-return Purchase Invoice. Reverse both address pairs on a return. Select the port address before reversal where applicable ([I-EINV-EWB-286](/kb/rules/i-einv-ewb-3/#i-einv-ewb-286), [I-EINV-EWB-300](/kb/rules/i-einv-ewb-3/#i-einv-ewb-300) through [I-EINV-EWB-302](/kb/rules/i-einv-ewb-3/#i-einv-ewb-302)).
2. Only Sales Invoice with an IRN and exclusively Taxable or Zero-Rated lines uses the IRN channel. Exclude returns, debit notes and Overseas supply to 96-Other Countries. Other transactions send the full movement. Online generation recursively drops empty values except zero and false. Offline waybill export retains empty entries. Supplying truthy transport values to online generation commits the changes before the strict attempt outside tests ([I-EINV-EWB-232](/kb/rules/i-einv-ewb-2/#i-einv-ewb-232), [I-EINV-EWB-254](/kb/rules/i-einv-ewb-3/#i-einv-ewb-254), [I-EINV-EWB-260](/kb/rules/i-einv-ewb-3/#i-einv-ewb-260) through [I-EINV-EWB-262](/kb/rules/i-einv-ewb-3/#i-einv-ewb-262), [I-EINV-EWB-304](/kb/rules/i-einv-ewb-3/#i-einv-ewb-304), [I-EINV-EWB-332](/kb/rules/i-einv-ewb-3/#i-einv-ewb-332)).
3. On error `4002` from the IRN-based request, fetch the existing movement by IRN. If the original or fetched result carries `2148`, switch to direct generation. Duplicate code `604` initiates a date search in posting date, transaction date, today order, skipping repeats. Link only the first active result whose document number matches the choice in step 1. String error code 418 gives an empty date result. A failed search leaves a deferred diagnostic ([I-EINV-EWB-263](/kb/rules/i-einv-ewb-3/#i-einv-ewb-263) through [I-EINV-EWB-265](/kb/rules/i-einv-ewb-3/#i-einv-ewb-265), [I-EINV-EWB-287](/kb/rules/i-einv-ewb-3/#i-einv-ewb-287)).
4. Save the number and any truthy distance returned. Missing validity gives a Part A success notice on standalone generation. Vehicle updates write and request versioning before the portal call. Carrier updates call the portal first. Both mark the log stale. The vehicle comment compares seven labelled fields, normalizing receipt dates and using dashes for the prior place and state. Only changed fields appear. Carrier updates always supply a comment ([I-EINV-EWB-269](/kb/rules/i-einv-ewb-3/#i-einv-ewb-269) through [I-EINV-EWB-277](/kb/rules/i-einv-ewb-3/#i-einv-ewb-277), [I-EINV-EWB-306](/kb/rules/i-einv-ewb-3/#i-einv-ewb-306)).
5. Retrieve a stale log or force a refresh to store formatted JSON, current status and day-first validity. Attachment requires write permission. Render without letterhead, remove all PDFs on that document matching the numbered filename prefix and save a private replacement. Refresh document information and signal replacement outside a pending web response ([I-EINV-EWB-283](/kb/rules/i-einv-ewb-3/#i-einv-ewb-283), [I-EINV-EWB-290](/kb/rules/i-einv-ewb-3/#i-einv-ewb-290) through [I-EINV-EWB-294](/kb/rules/i-einv-ewb-3/#i-einv-ewb-294)).
6. Scheduling writes transport fields and stores validated input now. Execution checks the inclusive eight-hour interval on either side of expiry and the assigned transporter. A null expiry becomes now. On success, write integer remaining distance and update the log by the current waybill number, clearing freshness and scheduling. Scheduled execution forces retrieval. Immediate execution follows the refresh choice ([I-EINV-EWB-278](/kb/rules/i-einv-ewb-3/#i-einv-ewb-278) through [I-EINV-EWB-281](/kb/rules/i-einv-ewb-3/#i-einv-ewb-281), [I-EINV-EWB-295](/kb/rules/i-einv-ewb-3/#i-einv-ewb-295), [I-EINV-EWB-296](/kb/rules/i-einv-ewb-3/#i-einv-ewb-296), [I-EINV-EWB-449](/kb/rules/i-einv-ewb-4/#i-einv-ewb-449) through [I-EINV-EWB-455](/kb/rules/i-einv-ewb-4/#i-einv-ewb-455)).

### Cancel safely

1. Sales Invoice loads portal details and applies the finality check. Purchase Invoice enters this sequence only with an identifier. With enabled API access and a secret, one eligible automatic cancellation suffices to register a combined action. Each candidate needs its link, feature and automatic switches and a timestamp within one day. Rollback dispatches nothing. After commit, responsive AJAX runs after the response and other calls use the GST or short queue. Asset Movement, Delivery Note, Purchase Receipt, Stock Entry and Subcontracting Receipt have a separate waybill hook ([I-EINV-EWB-204](/kb/rules/i-einv-ewb-2/#i-einv-ewb-204) through [I-EINV-EWB-206](/kb/rules/i-einv-ewb-2/#i-einv-ewb-206), [I-EINV-EWB-334](/kb/rules/i-einv-ewb-3/#i-einv-ewb-334)).
2. The deferred worker reloads with cancel permission. Prefer invoice cancellation, otherwise attempt eligible waybill cancellation. A linked waybill is cancelled and, outside tests, committed before sending IRN cancellation. If that final call fails, the next attempt has only the IRN to cancel ([I-EINV-EWB-191](/kb/rules/i-einv-ewb-2/#i-einv-ewb-191), [I-EINV-EWB-213](/kb/rules/i-einv-ewb-2/#i-einv-ewb-213), [I-EINV-EWB-214](/kb/rules/i-einv-ewb-2/#i-einv-ewb-214), [I-EINV-EWB-335](/kb/rules/i-einv-ewb-3/#i-einv-ewb-335), [I-EINV-EWB-336](/kb/rules/i-einv-ewb-3/#i-einv-ewb-336)).
3. Check the clock independently for each identifier. The 24-hour boundary is inclusive. The invoice clock starts at acknowledgement and the waybill clock at creation. The direct waybill cancellation check converts an absent creation time to now. Automatic selection needs an actual timestamp. Both services use code 1 for a duplicate and 4 for other reasons. Order cancellation is 3 for invoice and 2 for waybill. Data entry error is 2 for invoice and 3 for waybill ([I-EINV-EWB-191](/kb/rules/i-einv-ewb-2/#i-einv-ewb-191), [I-EINV-EWB-209](/kb/rules/i-einv-ewb-2/#i-einv-ewb-209), [I-EINV-EWB-305](/kb/rules/i-einv-ewb-3/#i-einv-ewb-305), [I-EINV-EWB-318](/kb/rules/i-einv-ewb-3/#i-einv-ewb-318)).
4. Preserve the log and remove the local identifier. Waybill cancellation refreshes the loaded log details and schedules removal of matching PDFs after commit even when fetching is off. The worker reports deletion outside a pending web response. A local manual invoice cancellation requires source status 2. The manual waybill endpoint has no equivalent state guard ([I-EINV-EWB-194](/kb/rules/i-einv-ewb-2/#i-einv-ewb-194), [I-EINV-EWB-273](/kb/rules/i-einv-ewb-3/#i-einv-ewb-273), [I-EINV-EWB-289](/kb/rules/i-einv-ewb-3/#i-einv-ewb-289), [I-EINV-EWB-294](/kb/rules/i-einv-ewb-3/#i-einv-ewb-294)).

### Check identities and filing information

1. Desk autofill normalizes and validates the registration, consults recent integration history, then calls the public search service if necessary. It formats party names, category and addresses and queues status persistence for live results ([I-EINV-EWB-155](/kb/rules/i-einv-ewb-2/#i-einv-ewb-155) through [I-EINV-EWB-162](/kb/rules/i-einv-ewb-2/#i-einv-ewb-162)).
2. Backend checks use transaction date before posting date and apply refresh policy with draft status even for submitted input. They validate cached information strictly or pass the registration and original document to a short after-commit job for validation by logging. The interactive endpoint uses the supplied document status and supports forced refresh. Strict lookups use public search. Non-strict lookups can use the invoice master with invoicing enabled and a registration on the first combined credential. Validation precedes service error handling ([I-EINV-EWB-121](/kb/rules/i-einv-ewb-1/#i-einv-ewb-121), [I-EINV-EWB-122](/kb/rules/i-einv-ewb-1/#i-einv-ewb-122), [I-EINV-EWB-124](/kb/rules/i-einv-ewb-1/#i-einv-ewb-124) through [I-EINV-EWB-126](/kb/rules/i-einv-ewb-1/#i-einv-ewb-126), [I-EINV-EWB-475](/kb/rules/i-einv-ewb-4/#i-einv-ewb-475), [I-EINV-EWB-163](/kb/rules/i-einv-ewb-2/#i-einv-ewb-163), [I-EINV-EWB-164](/kb/rules/i-einv-ewb-2/#i-einv-ewb-164), [I-EINV-EWB-122](/kb/rules/i-einv-ewb-1/#i-einv-ewb-122)).
3. Transporter verification can use the waybill service even for an identifier that fails the GSTIN checksum. Either active status suffices. PAN reads can return a cached pair. A forced PAN lookup currently yields empty values because the network routine exits immediately ([I-EINV-EWB-127](/kb/rules/i-einv-ewb-1/#i-einv-ewb-127) through [I-EINV-EWB-136](/kb/rules/i-einv-ewb-2/#i-einv-ewb-136), [I-EINV-EWB-165](/kb/rules/i-einv-ewb-2/#i-einv-ewb-165)).
4. Return tracking and filing preference use different access paths. Public tracking queues history after commit. Outward filings update existing logs only on a changed acknowledgement, but all Filed periods can advance the cutoff. Filed summary returns save even with an unchanged acknowledgement. Preference lookup checks company and log permissions, handles OTP and synchronizes monthly records for both return types. Filing cutoffs only advance ([I-EINV-EWB-120](/kb/rules/i-einv-ewb-1/#i-einv-ewb-120), [I-EINV-EWB-166](/kb/rules/i-einv-ewb-2/#i-einv-ewb-166) through [I-EINV-EWB-173](/kb/rules/i-einv-ewb-2/#i-einv-ewb-173), [I-EINV-EWB-421](/kb/rules/i-einv-ewb-4/#i-einv-ewb-421), [I-EINV-EWB-432](/kb/rules/i-einv-ewb-4/#i-einv-ewb-432), [I-EINV-EWB-433](/kb/rules/i-einv-ewb-4/#i-einv-ewb-433)).

### Connect to the services

1. Resolve service, feature gate, scheduler and credentials before constructing the route. Either sandbox or the fallback switch selects enriched NIC service by default. Use the first matching registration and service credential. Persist a missing application key before password retrieval. Standard login writes returned credentials even on repeated values. Standard invoice and waybill authentication have different key casing and invalid-token codes ([I-EINV-EWB-001](/kb/rules/i-einv-ewb-1/#i-einv-ewb-001) through [I-EINV-EWB-004](/kb/rules/i-einv-ewb-1/#i-einv-ewb-004), [I-EINV-EWB-018](/kb/rules/i-einv-ewb-1/#i-einv-ewb-018) through [I-EINV-EWB-041](/kb/rules/i-einv-ewb-1/#i-einv-ewb-041), [I-EINV-EWB-022](/kb/rules/i-einv-ewb-1/#i-einv-ewb-022)).
2. Preserve envelope order, key encoding, session expiry and integrity checks. Returns login binds a public IP and has separate challenge, renewal and session-reset paths. A missing OTP in a background job schedules reset after the job. Failed renewal authorization resets directly. Both clear token and IP only for the matching Returns login and token, protecting newer sessions ([I-EINV-EWB-044](/kb/rules/i-einv-ewb-1/#i-einv-ewb-044), [I-EINV-EWB-046](/kb/rules/i-einv-ewb-1/#i-einv-ewb-046) through [I-EINV-EWB-055](/kb/rules/i-einv-ewb-1/#i-einv-ewb-055), [I-EINV-EWB-057](/kb/rules/i-einv-ewb-1/#i-einv-ewb-057) through [I-EINV-EWB-063](/kb/rules/i-einv-ewb-1/#i-einv-ewb-063), [I-EINV-EWB-462](/kb/rules/i-einv-ewb-4/#i-einv-ewb-462), [I-EINV-EWB-463](/kb/rules/i-einv-ewb-4/#i-einv-ewb-463), [I-EINV-EWB-467](/kb/rules/i-einv-ewb-4/#i-einv-ewb-467), [I-EINV-EWB-077](/kb/rules/i-einv-ewb-1/#i-einv-ewb-077) through [I-EINV-EWB-079](/kb/rules/i-einv-ewb-1/#i-einv-ewb-079), [I-EINV-EWB-399](/kb/rules/i-einv-ewb-4/#i-einv-ewb-399)).
3. Classify HTTP failures before domain errors. Record separate integration requests with section-specific masking. Taxpayer downloads send an OTP to authentication separately. File metadata requests pass through queued and no-document outcomes. Downloads check each archive digest before decrypting and merging. Request and action codes for invoice downloads, outward returns, summaries, inward statements and IMS are in [I-EINV-EWB-005](/kb/rules/i-einv-ewb-1/#i-einv-ewb-005) through [I-EINV-EWB-011](/kb/rules/i-einv-ewb-1/#i-einv-ewb-011), [I-EINV-EWB-013](/kb/rules/i-einv-ewb-1/#i-einv-ewb-013) through [I-EINV-EWB-017](/kb/rules/i-einv-ewb-1/#i-einv-ewb-017), [I-EINV-EWB-466](/kb/rules/i-einv-ewb-4/#i-einv-ewb-466), [I-EINV-EWB-047](/kb/rules/i-einv-ewb-1/#i-einv-ewb-047), [I-EINV-EWB-048](/kb/rules/i-einv-ewb-1/#i-einv-ewb-048) and [I-EINV-EWB-065](/kb/rules/i-einv-ewb-1/#i-einv-ewb-065) through [I-EINV-EWB-069](/kb/rules/i-einv-ewb-1/#i-einv-ewb-069), [I-EINV-EWB-071](/kb/rules/i-einv-ewb-1/#i-einv-ewb-071) through [I-EINV-EWB-076](/kb/rules/i-einv-ewb-1/#i-einv-ewb-076), [I-EINV-EWB-470](/kb/rules/i-einv-ewb-4/#i-einv-ewb-470).

### Further request checks

Invoice actions accept only Sales Invoice and Purchase Invoice, checked before loading ([I-EINV-EWB-176](/kb/rules/i-einv-ewb-2/#i-einv-ewb-176)). Carrier reassignment needs a linked waybill that is not past a known expiry and sends only the number and new transporter ID ([I-EINV-EWB-307](/kb/rules/i-einv-ewb-3/#i-einv-ewb-307)). Extension comments drop empty and zero details and insert the rest into HTML unescaped ([I-EINV-EWB-447](/kb/rules/i-einv-ewb-4/#i-einv-ewb-447)). Non-taxable value is reported as taxable only under the exact Generate with Taxable Values choice ([I-EINV-EWB-480](/kb/rules/i-einv-ewb-4/#i-einv-ewb-480)).

### What the browser adds

These behaviours exist only in the forms and lists. A replacement needs them in its user interface, and none of them should be taken as a server guard.

| Area | Behaviour | Rules |
|---|---|---|
| Settings form | Load-time prompts and account offer, account and company selectors limited to Indian companies and non-group tax accounts, dependent switches and explanations, category repair button | [I-EINV-EWB-087](/kb/rules/i-einv-ewb-1/#i-einv-ewb-087), [I-EINV-EWB-146](/kb/rules/i-einv-ewb-2/#i-einv-ewb-146) through [I-EINV-EWB-150](/kb/rules/i-einv-ewb-2/#i-einv-ewb-150) |
| Masters and logs | Item tax overwrite asks for confirmation. Log lists open the source document and a button refetches one waybill log. The GSTIN and PAN forms are read-only. A new turnover record defaults company and fiscal-year dates and its selectors filter states and registrations. | [I-EINV-EWB-143](/kb/rules/i-einv-ewb-2/#i-einv-ewb-143) through [I-EINV-EWB-145](/kb/rules/i-einv-ewb-2/#i-einv-ewb-145), [I-EINV-EWB-151](/kb/rules/i-einv-ewb-2/#i-einv-ewb-151) through [I-EINV-EWB-154](/kb/rules/i-einv-ewb-2/#i-einv-ewb-154) |
| e-Invoice actions | A purchase shows them only for a self-invoice or an existing IRN. Generate and Mark as Generated need a submitted, eligible invoice and submit permission. A sandbox IRN is labelled. The bulk list action sends only submitted rows. | [I-EINV-EWB-476](/kb/rules/i-einv-ewb-4/#i-einv-ewb-476), [I-EINV-EWB-477](/kb/rules/i-einv-ewb-4/#i-einv-ewb-477) |
| Cancelling a document | With an IRN the user is asked to cancel the IRN first, cancel only the document or back out, unless automatic cancellation is on or the window has passed. A waybill without IRN has its own dialog, which also covers cancelling workflow actions. | [I-EINV-EWB-478](/kb/rules/i-einv-ewb-4/#i-einv-ewb-478), [I-EINV-EWB-486](/kb/rules/i-einv-ewb-4/#i-einv-ewb-486) |
| Waybill actions and dialogs | Actions depend on document state, permissions, API usability and validity age. The generate dialog warns when only Part A will be produced. Manual and fetch dialogs collect number, dates and reason. The list offers bulk JSON, transporter update, generation and printing. | [I-EINV-EWB-482](/kb/rules/i-einv-ewb-4/#i-einv-ewb-482), [I-EINV-EWB-483](/kb/rules/i-einv-ewb-4/#i-einv-ewb-483), [I-EINV-EWB-487](/kb/rules/i-einv-ewb-4/#i-einv-ewb-487), [I-EINV-EWB-488](/kb/rules/i-einv-ewb-4/#i-einv-ewb-488) |
| Editing a submitted document | Changed transport fields divert the save into the portal update dialog. The vehicle update is sent before the transporter update because the portal refuses vehicle details once a transporter is assigned. | [I-EINV-EWB-484](/kb/rules/i-einv-ewb-4/#i-einv-ewb-484) |
| Extension | Extend is enabled strictly inside eight hours either side of expiry (the server includes the end points). Otherwise Schedule is offered, showing one hour after expiry although the nightly job keeps its own timetable. | [I-EINV-EWB-485](/kb/rules/i-einv-ewb-4/#i-einv-ewb-485) |
| Missing address | After save, warn when a document at or above the threshold lacks the party address. The warning does not block. | [I-EINV-EWB-490](/kb/rules/i-einv-ewb-4/#i-einv-ewb-490) |

## Calculations

The upload builder computes values in a fixed order. In particular, a line's stored taxable value can represent its entire non-taxable value. A line excluded from assessable value can still contribute to the invoice total.

| Quantity | Computation | Rules |
|---|---|---|
| Decimal rounding | Round the magnitude, then restore sign. Default precision is two. Legacy banker rounding is the default. It rounds the scaled magnitude to eight places before integer rounding, with upward half ties at nonzero precision and even ties at zero precision. Ordinary banker and commercial modes have distinct floating-point tie handling. | [I-EINV-EWB-219](/kb/rules/i-einv-ewb-2/#i-einv-ewb-219), [I-EINV-EWB-220](/kb/rules/i-einv-ewb-2/#i-einv-ewb-220) |
| Header basis | Before grouping, sum signed line values rounded individually to two places. Compute taxable using Taxable and Zero-Rated rows, and non-taxable by signed difference. Report rounded magnitudes. For each tax sum absolute row amounts then round, excluding reverse-charge taxes for waybills. | [I-EINV-EWB-221](/kb/rules/i-einv-ewb-2/#i-einv-ewb-221) |
| Invoice total | Use the magnitude of the rounded base grand total if rounded totals are disabled or the switch is absent. Otherwise use the rounded base total on the same basis. Subtract signed base refund taxes without intermediate rounding and round again to two places. Keep the separate non-INR grand total. Returns negate the rounded base rounding adjustment. | [I-EINV-EWB-222](/kb/rules/i-einv-ewb-2/#i-einv-ewb-222) |
| Reconciliation | Subtract line total, rounding and eligible taxes from adjusted total and add the discount. Test the unrounded difference. Omit reverse-charge taxes. Fold small negatives strictly above −0.1 into rounding, positive values into other charges and remaining magnitudes into discount. | [I-EINV-EWB-223](/kb/rules/i-einv-ewb-2/#i-einv-ewb-223) |
| Grouping | When enabled, require consistent HSN and effective unit per item code. Keep first-row attributes in first-seen order and sum signed quantities, individually rounded signed values and unrounded taxes before taking magnitudes. Round quantity to three places and line amount to two. | [I-EINV-EWB-224](/kb/rules/i-einv-ewb-2/#i-einv-ewb-224), [I-EINV-EWB-225](/kb/rules/i-einv-ewb-2/#i-einv-ewb-225) |
| Line tax | Start five residuals at zero. Add each component’s residual to its signed amount, round the magnitude to two places and restore sign. Carry the adjusted amount less this signed result and emit its magnitude. Check the exact sum of individually three-place-rounded central, state and integrated rates against the permitted list. | [I-EINV-EWB-226](/kb/rules/i-einv-ewb-2/#i-einv-ewb-226), [I-EINV-EWB-227](/kb/rules/i-einv-ewb-2/#i-einv-ewb-227) |
| Unit price | Divide assessable value by original quantity, or use the value for zero quantity. Round to three places and take magnitude. Non-taxable treatment can move the value into assessment first. | [I-EINV-EWB-236](/kb/rules/i-einv-ewb-2/#i-einv-ewb-236), [I-EINV-EWB-239](/kb/rules/i-einv-ewb-2/#i-einv-ewb-239) |
| Settlement | Only positive due-date intervals create credit days. POS, paid or advance-bearing invoices with a base payment report its two-place rounded magnitude. Only a nonzero result supplies the payee. Modes and terms are independent. Multiply outstanding by the conversion rate only for matching party-account and invoice currencies. Round either result to two places and report magnitude. | [I-EINV-EWB-240](/kb/rules/i-einv-ewb-2/#i-einv-ewb-240), [I-EINV-EWB-241](/kb/rules/i-einv-ewb-2/#i-einv-ewb-241) |
| Waybill value | Combine taxable and non-taxable portions by line. Other value equals rounding plus other charges less discount. Above 250 source rows aggregate prepared magnitudes by HSN, mapped unit and aggregate rate without rerounding. Reject more than 250 resulting groups. Reverse-charge waybills zero the component amounts and rates after validation but retain the aggregate grouping rate. | [I-EINV-EWB-319](/kb/rules/i-einv-ewb-3/#i-einv-ewb-319), [I-EINV-EWB-320](/kb/rules/i-einv-ewb-3/#i-einv-ewb-320), [I-EINV-EWB-331](/kb/rules/i-einv-ewb-3/#i-einv-ewb-331), [I-EINV-EWB-333](/kb/rules/i-einv-ewb-3/#i-einv-ewb-333) |
| Turnover | Shift the first active fiscal year containing the date back one year, considering later starts first. Read the most recently created overlapping record for the company and state without proration. Backfill sums signed taxable values of submitted in-scope sales including returns. Round the signed amount at currency-field precision on write. The new form uses the current boot year only if it contains today. | [I-EINV-EWB-140](/kb/rules/i-einv-ewb-2/#i-einv-ewb-140) through [I-EINV-EWB-142](/kb/rules/i-einv-ewb-2/#i-einv-ewb-142), [I-EINV-EWB-153](/kb/rules/i-einv-ewb-2/#i-einv-ewb-153), [I-EINV-EWB-431](/kb/rules/i-einv-ewb-4/#i-einv-ewb-431) |
| Registration and periods | Use the alternating-factor registration checksum with minus one for an unknown body character, April-based quarters and period-specific financial year. The dormant PAN path has a separate Verhoeff calculation. | [I-EINV-EWB-129](/kb/rules/i-einv-ewb-1/#i-einv-ewb-129), [I-EINV-EWB-136](/kb/rules/i-einv-ewb-2/#i-einv-ewb-136), [I-EINV-EWB-171](/kb/rules/i-einv-ewb-2/#i-einv-ewb-171) through [I-EINV-EWB-173](/kb/rules/i-einv-ewb-2/#i-einv-ewb-173) |
| Waybill distance | Convert to whole kilometres and reset values of 4,000 or more to zero. With equal dispatch and delivery postal codes, zero becomes 1 and more than 100 is refused. Differing postal codes leave the value alone. | [I-EINV-EWB-234](/kb/rules/i-einv-ewb-2/#i-einv-ewb-234), [I-EINV-EWB-327](/kb/rules/i-einv-ewb-3/#i-einv-ewb-327) |
| Portal distance | A distance chosen by the portal is read back from the e-invoice information list (code `EWBPPD`) or from the direct waybill alert text. Only a found number replaces the value. | [I-EINV-EWB-032](/kb/rules/i-einv-ewb-1/#i-einv-ewb-032), [I-EINV-EWB-039](/kb/rules/i-einv-ewb-1/#i-einv-ewb-039), [I-EINV-EWB-269](/kb/rules/i-einv-ewb-3/#i-einv-ewb-269) |

## Ledger postings

| Operation | Debit and credit | Cancellation |
|---|---|---|
| Portal generation, filing, cancellation, registration and turnover updates | No direct ledger entries occur in this package. Amounts are payload or master values. | Portal state, log and attachment changes have no package ledger reversal. |
| Classification tax replacement | Replaces Item Tax configuration and records history without a voucher posting. | No reversal routine accompanies the bulk replacement ([I-EINV-EWB-084](/kb/rules/i-einv-ewb-1/#i-einv-ewb-084) through [I-EINV-EWB-086](/kb/rules/i-einv-ewb-1/#i-einv-ewb-086)). |

## Validations by document

- **Sales Invoice and Purchase Invoice.** The applicability check considers an existing IRN before scope, party, feature, item policy and dates. The status setter short-circuits when invoicing is off. Eligible invoice validation strips spaces in child HSN codes and replaces missing codes with blank. Drafts get notices and submission rejects missing or invalid lengths. The configured age deadline is inclusive. A sandbox self-invoice still needs an effective date but bypasses both chronological limits. A maximum of 1,000 original items applies. See [I-EINV-EWB-178](/kb/rules/i-einv-ewb-2/#i-einv-ewb-178), [I-EINV-EWB-197](/kb/rules/i-einv-ewb-2/#i-einv-ewb-197) through [I-EINV-EWB-202](/kb/rules/i-einv-ewb-2/#i-einv-ewb-202) and [I-EINV-EWB-235](/kb/rules/i-einv-ewb-2/#i-einv-ewb-235) and [I-EINV-EWB-438](/kb/rules/i-einv-ewb-4/#i-einv-ewb-438).
- **All movement types.** Validate document number, dates, classifications and addresses before sending. Require a goods line and either transporter identification or sufficient mode-specific data. Direct generation does not enforce the automatic sales threshold. The server accepts a goods HSN even at zero quantity. The browser requires a populated HSN outside prefix 99 and rejects numeric zero, while text zero and missing quantities can pass. Equal GSTINs are allowed on Delivery Note, Asset Movement and non-return Material Transfer or Material Issue Stock Entry. See [I-EINV-EWB-216](/kb/rules/i-einv-ewb-2/#i-einv-ewb-216) through [I-EINV-EWB-218](/kb/rules/i-einv-ewb-2/#i-einv-ewb-218), [I-EINV-EWB-228](/kb/rules/i-einv-ewb-2/#i-einv-ewb-228) through [I-EINV-EWB-234](/kb/rules/i-einv-ewb-2/#i-einv-ewb-234), [I-EINV-EWB-309](/kb/rules/i-einv-ewb-3/#i-einv-ewb-309) through [I-EINV-EWB-313](/kb/rules/i-einv-ewb-3/#i-einv-ewb-313) and [I-EINV-EWB-340](/kb/rules/i-einv-ewb-3/#i-einv-ewb-340).
- **Stock Entry, Asset Movement and delivery.** Stock Entry checks direction, permitted purpose and opening status. Asset Movement treats Receipt as inward. Both replace the base browser scope check. Overseas supply to 96-Other Countries overrides the movement subtype to 3 and uses BIL for exports without GST. The UI can withhold an action even if the server builder accepts the type. See [I-EINV-EWB-312](/kb/rules/i-einv-ewb-3/#i-einv-ewb-312), [I-EINV-EWB-322](/kb/rules/i-einv-ewb-3/#i-einv-ewb-322), [I-EINV-EWB-400](/kb/rules/i-einv-ewb-4/#i-einv-ewb-400) and [I-EINV-EWB-402](/kb/rules/i-einv-ewb-4/#i-einv-ewb-402) through [I-EINV-EWB-405](/kb/rules/i-einv-ewb-4/#i-einv-ewb-405).
- **Waybill maintenance.** Manual numbers contain 12 or 14 digits after spaces are removed. Ordinary modification accepts an absent expiry or equality with now. Extension is limited to eight hours either side of expiry. A truthy assigned third-party transporter excludes the company. See [I-EINV-EWB-299](/kb/rules/i-einv-ewb-3/#i-einv-ewb-299) and [I-EINV-EWB-314](/kb/rules/i-einv-ewb-3/#i-einv-ewb-314) through [I-EINV-EWB-318](/kb/rules/i-einv-ewb-3/#i-einv-ewb-318).
- **GST Settings and GST Credential.** Reject duplicate state rows, repeated accounts, cross-company accounts, duplicate company account types, missing dates, duplicate applicable companies and missing required passwords. Schema optionality is separate from validation. With API enabled, changes to credentials or relevant switches require a password for each non-Returns row. A missing or wrong-length Returns application key is regenerated. Enabled invoicing with API and selected-company mode requires company rows with valid dates. See [I-EINV-EWB-088](/kb/rules/i-einv-ewb-1/#i-einv-ewb-088) through [I-EINV-EWB-109](/kb/rules/i-einv-ewb-1/#i-einv-ewb-109).
- **GSTIN, PAN and GST HSN Code.** Status validation skips missing records or dates. Otherwise registration must exist by the transaction date. Cancelled registrations qualify only before cancellation. On save a missing cancellation date defaults to the registration date. All other registrations must be Active. The disabled PAN fetch leaves stored status unchanged. Master classification length settings are independent of upload checks ([I-EINV-EWB-082](/kb/rules/i-einv-ewb-1/#i-einv-ewb-082), [I-EINV-EWB-118](/kb/rules/i-einv-ewb-1/#i-einv-ewb-118), [I-EINV-EWB-124](/kb/rules/i-einv-ewb-1/#i-einv-ewb-124) through [I-EINV-EWB-136](/kb/rules/i-einv-ewb-2/#i-einv-ewb-136), [I-EINV-EWB-218](/kb/rules/i-einv-ewb-2/#i-einv-ewb-218)).
- **Turnover Record.** Validate registration, fill or check state, detect overlapping periods within company and state, then derive the period title. The schema rejects negative amounts. See [I-EINV-EWB-137](/kb/rules/i-einv-ewb-2/#i-einv-ewb-137) through [I-EINV-EWB-139](/kb/rules/i-einv-ewb-2/#i-einv-ewb-139) and [I-EINV-EWB-384](/kb/rules/i-einv-ewb-4/#i-einv-ewb-384).
- **Submitted-document edits.** An invoice address or supply-place change is refused while an IRN or waybill is linked. When allowed, scope is recomputed and supply type, registration pattern, party status, account side and intrastate or interstate account choice are checked again ([I-EINV-EWB-426](/kb/rules/i-einv-ewb-4/#i-einv-ewb-426), [I-EINV-EWB-439](/kb/rules/i-einv-ewb-4/#i-einv-ewb-439) through [I-EINV-EWB-443](/kb/rules/i-einv-ewb-4/#i-einv-ewb-443)). Ordinary transport edits are refused while a waybill is linked ([I-EINV-EWB-427](/kb/rules/i-einv-ewb-4/#i-einv-ewb-427)). Port and shipping-bill edits follow only the filed-period lock ([I-EINV-EWB-428](/kb/rules/i-einv-ewb-4/#i-einv-ewb-428)).
- **Portal actions on drafts.** The server refuses only a document status above one, so drafts are not refused by the generation endpoint. The form and bulk list offer only submitted documents ([I-EINV-EWB-216](/kb/rules/i-einv-ewb-2/#i-einv-ewb-216), [I-EINV-EWB-479](/kb/rules/i-einv-ewb-4/#i-einv-ewb-479)).

## Configuration switches

These settings belong to GST Settings unless a different source is named. The schema rules also give field-level display, mandatory and read-only conditions. Settings whose consumers live in other packages are identified by their form purpose here.

| Setting | Effect | Rule IDs |
|---|---|---|
| `enable_api`, `api_secret`, site `ic_api_secret` | API starts disabled. Use the settings secret before site fallback. Changing to a populated secret clears the account session. | [I-EINV-EWB-001](/kb/rules/i-einv-ewb-1/#i-einv-ewb-001), [I-EINV-EWB-092](/kb/rules/i-einv-ewb-1/#i-einv-ewb-092), [I-EINV-EWB-105](/kb/rules/i-einv-ewb-1/#i-einv-ewb-105) |
| `sandbox_mode`, `use_fallback_for_nic` | Sandbox starts off and fallback on. Either routes NIC through enriched access. Public and taxpayer clients restrict sandbox. | [I-EINV-EWB-024](/kb/rules/i-einv-ewb-1/#i-einv-ewb-024), [I-EINV-EWB-033](/kb/rules/i-einv-ewb-1/#i-einv-ewb-033), [I-EINV-EWB-042](/kb/rules/i-einv-ewb-1/#i-einv-ewb-042), [I-EINV-EWB-463](/kb/rules/i-einv-ewb-4/#i-einv-ewb-463), [I-EINV-EWB-368](/kb/rules/i-einv-ewb-3/#i-einv-ewb-368) |
| `credentials`, `gstn_public_certificate`, `nic_public_key` | Supply service login and separate public materials. | [I-EINV-EWB-002](/kb/rules/i-einv-ewb-1/#i-einv-ewb-002), [I-EINV-EWB-021](/kb/rules/i-einv-ewb-1/#i-einv-ewb-021), [I-EINV-EWB-462](/kb/rules/i-einv-ewb-4/#i-einv-ewb-462), [I-EINV-EWB-046](/kb/rules/i-einv-ewb-1/#i-einv-ewb-046), [I-EINV-EWB-103](/kb/rules/i-einv-ewb-1/#i-einv-ewb-103) |
| `enable_e_invoice`, `e_invoice_applicable_from` | Invoice enablement starts off. With API and invoicing enabled a supplied global start cannot precede 1 January 2021. | [I-EINV-EWB-101](/kb/rules/i-einv-ewb-1/#i-einv-ewb-101), [I-EINV-EWB-355](/kb/rules/i-einv-ewb-3/#i-einv-ewb-355) |
| `apply_e_invoice_only_for_selected_companies`, `e_invoice_applicable_companies`, `e_invoice_from_pi_applicable_from` | Select company dates and take the later purchase date. A missing purchase date defaults no earlier than 15 December 2026. | [I-EINV-EWB-094](/kb/rules/i-einv-ewb-1/#i-einv-ewb-094), [I-EINV-EWB-102](/kb/rules/i-einv-ewb-1/#i-einv-ewb-102), [I-EINV-EWB-114](/kb/rules/i-einv-ewb-1/#i-einv-ewb-114) |
| `e_invoice_reporting_time_limit_days`, `fetch_e_invoice_details_from_gst_portal` | Default age is 30 days. Zero disables this check. Taxpayer fallback for duplicate error 2283 starts enabled. | [I-EINV-EWB-178](/kb/rules/i-einv-ewb-2/#i-einv-ewb-178), [I-EINV-EWB-186](/kb/rules/i-einv-ewb-2/#i-einv-ewb-186), [I-EINV-EWB-366](/kb/rules/i-einv-ewb-3/#i-einv-ewb-366), [I-EINV-EWB-368](/kb/rules/i-einv-ewb-3/#i-einv-ewb-368) |
| `nil_exempt_e_invoice_treatment` | Default excludes wholly non-taxable invoices. Mixed invoices retain other charges on lines. The other choices allow wholly non-taxable invoices as other charges or as taxable values. | [I-EINV-EWB-089](/kb/rules/i-einv-ewb-1/#i-einv-ewb-089), [I-EINV-EWB-199](/kb/rules/i-einv-ewb-2/#i-einv-ewb-199), [I-EINV-EWB-236](/kb/rules/i-einv-ewb-2/#i-einv-ewb-236), [I-EINV-EWB-239](/kb/rules/i-einv-ewb-2/#i-einv-ewb-239), [I-EINV-EWB-369](/kb/rules/i-einv-ewb-3/#i-einv-ewb-369) |
| `auto_generate_e_invoice`, `generate_e_waybill_with_e_invoice`, `auto_generate_e_waybill` | All default on. While invoicing is enabled, the form sets automatic waybill generation to the conjunction of the other two choices. | [I-EINV-EWB-150](/kb/rules/i-einv-ewb-2/#i-einv-ewb-150), [I-EINV-EWB-207](/kb/rules/i-einv-ewb-2/#i-einv-ewb-207), [I-EINV-EWB-243](/kb/rules/i-einv-ewb-2/#i-einv-ewb-243), [I-EINV-EWB-354](/kb/rules/i-einv-ewb-3/#i-einv-ewb-354) through [I-EINV-EWB-358](/kb/rules/i-einv-ewb-3/#i-einv-ewb-358) |
| `enable_e_waybill`, `e_waybill_threshold`, `e_waybill_threshold_for_intrastate` | Enabled initially with threshold 50,000. An applicable intrastate row can supply zero. A disabled row removes eligibility. Absent matches use the general threshold. | [I-EINV-EWB-091](/kb/rules/i-einv-ewb-1/#i-einv-ewb-091), [I-EINV-EWB-337](/kb/rules/i-einv-ewb-3/#i-einv-ewb-337) through [I-EINV-EWB-340](/kb/rules/i-einv-ewb-3/#i-einv-ewb-340), [I-EINV-EWB-353](/kb/rules/i-einv-ewb-3/#i-einv-ewb-353), [I-EINV-EWB-354](/kb/rules/i-einv-ewb-3/#i-einv-ewb-354) |
| `enable_e_waybill_from_dn`, `enable_e_waybill_from_pi`, `enable_e_waybill_from_pr`, `enable_e_waybill_for_sc`, `enable_e_waybill_from_asset_movement` | Optional movement sources default off. The last switch can shorten the naming series. | [I-EINV-EWB-356](/kb/rules/i-einv-ewb-3/#i-einv-ewb-356), [I-EINV-EWB-357](/kb/rules/i-einv-ewb-3/#i-einv-ewb-357), [I-EINV-EWB-361](/kb/rules/i-einv-ewb-3/#i-einv-ewb-361), [I-EINV-EWB-365](/kb/rules/i-einv-ewb-3/#i-einv-ewb-365), [I-EINV-EWB-400](/kb/rules/i-einv-ewb-4/#i-einv-ewb-400), [I-EINV-EWB-403](/kb/rules/i-einv-ewb-4/#i-einv-ewb-403) through [I-EINV-EWB-405](/kb/rules/i-einv-ewb-4/#i-einv-ewb-405) |
| `attach_e_waybill_print`, `fetch_e_waybill_data` | Both default on. Attachment forces retrieval. Manual generation skips the automatic fetch. | [I-EINV-EWB-093](/kb/rules/i-einv-ewb-1/#i-einv-ewb-093), [I-EINV-EWB-270](/kb/rules/i-einv-ewb-3/#i-einv-ewb-270), [I-EINV-EWB-294](/kb/rules/i-einv-ewb-3/#i-einv-ewb-294) |
| `auto_cancel_e_invoice`, `auto_cancel_e_waybill`, `reason_for_e_invoice_cancellation`, `reason_for_e_waybill_cancellation`, `restrict_cancel_if_e_invoice_final` | Automatic cancellation and the finality restriction default off. Both reasons default to data entry error. Invoice cancellation choices on GST Settings drive the corresponding waybill choices. | [I-EINV-EWB-150](/kb/rules/i-einv-ewb-2/#i-einv-ewb-150), [I-EINV-EWB-205](/kb/rules/i-einv-ewb-2/#i-einv-ewb-205), [I-EINV-EWB-214](/kb/rules/i-einv-ewb-2/#i-einv-ewb-214), [I-EINV-EWB-336](/kb/rules/i-einv-ewb-3/#i-einv-ewb-336), [I-EINV-EWB-366](/kb/rules/i-einv-ewb-3/#i-einv-ewb-366), [I-EINV-EWB-367](/kb/rules/i-einv-ewb-3/#i-einv-ewb-367) |
| `enable_retry_einv_ewb_generation`, `is_retry_einv_ewb_generation_pending` | Retry is opt-in. The hidden marker makes the next run probe the portals. | [I-EINV-EWB-096](/kb/rules/i-einv-ewb-1/#i-einv-ewb-096), [I-EINV-EWB-210](/kb/rules/i-einv-ewb-2/#i-einv-ewb-210), [I-EINV-EWB-364](/kb/rules/i-einv-ewb-3/#i-einv-ewb-364) |
| `autofill_party_info`, `archive_party_info_days`, `validate_gstin_status`, `gstin_status_refresh_interval` | Autofill and status checking start on. Default history reuse is seven days. Refresh defaults to 30 days with a conditional minimum of 15. | [I-EINV-EWB-106](/kb/rules/i-einv-ewb-1/#i-einv-ewb-106), [I-EINV-EWB-126](/kb/rules/i-einv-ewb-1/#i-einv-ewb-126), [I-EINV-EWB-149](/kb/rules/i-einv-ewb-2/#i-einv-ewb-149), [I-EINV-EWB-160](/kb/rules/i-einv-ewb-2/#i-einv-ewb-160), [I-EINV-EWB-356](/kb/rules/i-einv-ewb-3/#i-einv-ewb-356) through [I-EINV-EWB-360](/kb/rules/i-einv-ewb-3/#i-einv-ewb-360) |
| `validate_hsn_code`, `min_hsn_digits`, `gst_uom_map` | Classification checking starts on with six digits minimum. Explicit unit mappings win. | [I-EINV-EWB-082](/kb/rules/i-einv-ewb-1/#i-einv-ewb-082), [I-EINV-EWB-225](/kb/rules/i-einv-ewb-2/#i-einv-ewb-225), [I-EINV-EWB-352](/kb/rules/i-einv-ewb-3/#i-einv-ewb-352) |
| `enable_gstr_1_api`, `compare_unfiled_data`, `restrict_changes_after_gstr_1`, `role_allowed_to_modify` | Filing API and filed-period lock default off. Comparison defaults on. Administrator and the selected role bypass the lock. | [I-EINV-EWB-109](/kb/rules/i-einv-ewb-1/#i-einv-ewb-109), [I-EINV-EWB-117](/kb/rules/i-einv-ewb-1/#i-einv-ewb-117), [I-EINV-EWB-365](/kb/rules/i-einv-ewb-3/#i-einv-ewb-365), [I-EINV-EWB-367](/kb/rules/i-einv-ewb-3/#i-einv-ewb-367) |
| `enable_auto_reconciliation`, `keep_gst_login_till_api_access_ends`, `inward_supply_period`, weekday flags | Both switches default off. Automatic reconciliation forces continued login. Defaults select two months, Tuesday and Friday. | [I-EINV-EWB-093](/kb/rules/i-einv-ewb-1/#i-einv-ewb-093), [I-EINV-EWB-361](/kb/rules/i-einv-ewb-3/#i-einv-ewb-361) through [I-EINV-EWB-364](/kb/rules/i-einv-ewb-3/#i-einv-ewb-364), [I-EINV-EWB-399](/kb/rules/i-einv-ewb-4/#i-einv-ewb-399) |
| `gst_accounts`, `enable_reverse_charge_in_sales`, `enable_rcm_for_unregistered_supplier`, `rcm_threshold`, `require_supplier_invoice_no` | Configure tax accounts and reverse charge, with an unregistered threshold of 5,000 and vendor reference enabled by default. Direct waybill bill-number checks have their own guard. | [I-EINV-EWB-095](/kb/rules/i-einv-ewb-1/#i-einv-ewb-095) through [I-EINV-EWB-100](/kb/rules/i-einv-ewb-1/#i-einv-ewb-100), [I-EINV-EWB-313](/kb/rules/i-einv-ewb-3/#i-einv-ewb-313), [I-EINV-EWB-359](/kb/rules/i-einv-ewb-3/#i-einv-ewb-359), [I-EINV-EWB-360](/kb/rules/i-einv-ewb-3/#i-einv-ewb-360) |
| `round_off_gst_values`, `hsn_wise_tax_breakup`, `enable_overseas_transactions`, `enable_sales_through_ecommerce_operators` | Form defaults turn component rounding off, HSN breakdown on and overseas and e-commerce options off. | [I-EINV-EWB-351](/kb/rules/i-einv-ewb-3/#i-einv-ewb-351), [I-EINV-EWB-356](/kb/rules/i-einv-ewb-3/#i-einv-ewb-356), [I-EINV-EWB-364](/kb/rules/i-einv-ewb-3/#i-einv-ewb-364) |
| `distribute_expense_with_isd_credit`, `auto_create_isd_recipient_invoice` | Expense distribution with credit and recipient invoice creation are both initially selected. | [I-EINV-EWB-359](/kb/rules/i-einv-ewb-3/#i-einv-ewb-359) |

Two limits of these switches matter when porting. The per-document switches for delivery, purchase, receipt and subcontracting waybills are tested by the browser, while the server builder tests only `enable_e_waybill` and the document type ([I-EINV-EWB-303](/kb/rules/i-einv-ewb-3/#i-einv-ewb-303), [I-EINV-EWB-403](/kb/rules/i-einv-ewb-4/#i-einv-ewb-403)). Offline JSON export does not require API access but does require waybills to be enabled ([I-EINV-EWB-481](/kb/rules/i-einv-ewb-4/#i-einv-ewb-481)).

## Scheduled and background work

| Trigger | Work and transaction boundary | Rules |
|---|---|---|
| Every five minutes | With retry and its pending marker enabled, outside sandbox except in tests, `retry_e_invoice_e_waybill_generation` clears the pending marker and both outage markers. It tries submitted Auto-Retry sales then purchase invoices and finally sales waybills, newest creation first within each scan, without a batch cap. | [I-EINV-EWB-210](/kb/rules/i-einv-ewb-2/#i-einv-ewb-210), [I-EINV-EWB-211](/kb/rules/i-einv-ewb-2/#i-einv-ewb-211), [I-EINV-EWB-282](/kb/rules/i-einv-ewb-3/#i-einv-ewb-282) |
| Daily at 01:00 | `extend_scheduled_e_waybills` selects uncancelled scheduled logs expiring from one day ago through now inclusive. The requested time appears in history. The worker clears the flag before protected decoding and execution, logs failures and continues without restoring the flag. A selected log can already exceed the eight-hour execution window. | [I-EINV-EWB-279](/kb/rules/i-einv-ewb-3/#i-einv-ewb-279) through [I-EINV-EWB-281](/kb/rules/i-einv-ewb-3/#i-einv-ewb-281), [I-EINV-EWB-449](/kb/rules/i-einv-ewb-4/#i-einv-ewb-449) |
| Every ten minutes | Production API access permits renewal from 08:00 inclusive to 20:00 exclusive or all day with retained login. Select distinct Returns registrations with token expiry from now inclusive to one hour ahead exclusive. Actual renewal requires a future expiry. Commit per registration outside tests. | [I-EINV-EWB-052](/kb/rules/i-einv-ewb-1/#i-einv-ewb-052), [I-EINV-EWB-055](/kb/rules/i-einv-ewb-1/#i-einv-ewb-055), [I-EINV-EWB-399](/kb/rules/i-einv-ewb-4/#i-einv-ewb-399) |
| Settings validation | Changes to dates, company selection or invoice enablement can enqueue reclassification after commit. Only an isolated purchase date edit narrows it to purchases. | [I-EINV-EWB-090](/kb/rules/i-einv-ewb-1/#i-einv-ewb-090), [I-EINV-EWB-113](/kb/rules/i-einv-ewb-1/#i-einv-ewb-113) through [I-EINV-EWB-116](/kb/rules/i-einv-ewb-1/#i-einv-ewb-116) |
| User maintenance | Category repair and HSN tax replacement run on the long queue. Replacement deletes existing tax rows even if no replacement rows are supplied. | [I-EINV-EWB-084](/kb/rules/i-einv-ewb-1/#i-einv-ewb-084) through [I-EINV-EWB-086](/kb/rules/i-einv-ewb-1/#i-einv-ewb-086), [I-EINV-EWB-472](/kb/rules/i-einv-ewb-4/#i-einv-ewb-472), [I-EINV-EWB-474](/kb/rules/i-einv-ewb-4/#i-einv-ewb-474), [I-EINV-EWB-112](/kb/rules/i-einv-ewb-1/#i-einv-ewb-112) |
| Status and history | Backend verification uses a short, after-commit job. Live autofill queues a long update. Public filing history schedules log processing after commit. | [I-EINV-EWB-122](/kb/rules/i-einv-ewb-1/#i-einv-ewb-122), [I-EINV-EWB-156](/kb/rules/i-einv-ewb-2/#i-einv-ewb-156), [I-EINV-EWB-167](/kb/rules/i-einv-ewb-2/#i-einv-ewb-167) |
| Portal and print work | Deferred actions run after commit, after the response for responsive AJAX or on the GST or short queue otherwise. Bulk workers log unhandled failures and commit each attempt outside tests. Bulk mode suppresses individual alerts and direct form pushes but still permits document update notifications. | [I-EINV-EWB-175](/kb/rules/i-einv-ewb-2/#i-einv-ewb-175), [I-EINV-EWB-208](/kb/rules/i-einv-ewb-2/#i-einv-ewb-208), [I-EINV-EWB-259](/kb/rules/i-einv-ewb-3/#i-einv-ewb-259), [I-EINV-EWB-293](/kb/rules/i-einv-ewb-3/#i-einv-ewb-293), [I-EINV-EWB-294](/kb/rules/i-einv-ewb-3/#i-einv-ewb-294), [I-EINV-EWB-401](/kb/rules/i-einv-ewb-4/#i-einv-ewb-401) |

## Callable methods

The table covers each whitelisted method and the shared classification search used with the master. Document methods operate on the open record. The rule triggers give the module paths. The internal clients and their protocol operations are described in [I-EINV-EWB-001](/kb/rules/i-einv-ewb-1/#i-einv-ewb-001) through [I-EINV-EWB-011](/kb/rules/i-einv-ewb-1/#i-einv-ewb-011), [I-EINV-EWB-013](/kb/rules/i-einv-ewb-1/#i-einv-ewb-013) through [I-EINV-EWB-044](/kb/rules/i-einv-ewb-1/#i-einv-ewb-044), [I-EINV-EWB-046](/kb/rules/i-einv-ewb-1/#i-einv-ewb-046) through [I-EINV-EWB-055](/kb/rules/i-einv-ewb-1/#i-einv-ewb-055), [I-EINV-EWB-057](/kb/rules/i-einv-ewb-1/#i-einv-ewb-057) through [I-EINV-EWB-063](/kb/rules/i-einv-ewb-1/#i-einv-ewb-063), [I-EINV-EWB-065](/kb/rules/i-einv-ewb-1/#i-einv-ewb-065) through [I-EINV-EWB-069](/kb/rules/i-einv-ewb-1/#i-einv-ewb-069), [I-EINV-EWB-071](/kb/rules/i-einv-ewb-1/#i-einv-ewb-071) through [I-EINV-EWB-079](/kb/rules/i-einv-ewb-1/#i-einv-ewb-079), [I-EINV-EWB-466](/kb/rules/i-einv-ewb-4/#i-einv-ewb-466), [I-EINV-EWB-462](/kb/rules/i-einv-ewb-4/#i-einv-ewb-462), [I-EINV-EWB-463](/kb/rules/i-einv-ewb-4/#i-einv-ewb-463), [I-EINV-EWB-467](/kb/rules/i-einv-ewb-4/#i-einv-ewb-467), [I-EINV-EWB-470](/kb/rules/i-einv-ewb-4/#i-einv-ewb-470).

| Method | Purpose and caller requirements | Rule IDs |
|---|---|---|
| `get_hsn_code_list` | Search public classification names and descriptions with the configured length filter. | [I-EINV-EWB-424](/kb/rules/i-einv-ewb-4/#i-einv-ewb-424) |
| `fetch_latest_data` | POST with log read and source print access to refresh a waybill. | [I-EINV-EWB-081](/kb/rules/i-einv-ewb-1/#i-einv-ewb-081) |
| `update_taxes_in_item_master` | Queue replacement for an HSN with Item write permission. | [I-EINV-EWB-472](/kb/rules/i-einv-ewb-4/#i-einv-ewb-472), [I-EINV-EWB-084](/kb/rules/i-einv-ewb-1/#i-einv-ewb-084) |
| `disable_api_promo` | Dismiss the account offer for settings writers. | [I-EINV-EWB-473](/kb/rules/i-einv-ewb-4/#i-einv-ewb-473) |
| `enqueue_update_gst_category` | Start missing-category repair with settings write access. | [I-EINV-EWB-474](/kb/rules/i-einv-ewb-4/#i-einv-ewb-474) |
| `GSTIN.update_gstin_status` | Strict registration refresh. | [I-EINV-EWB-119](/kb/rules/i-einv-ewb-1/#i-einv-ewb-119), [I-EINV-EWB-163](/kb/rules/i-einv-ewb-2/#i-einv-ewb-163) |
| `GSTIN.update_transporter_id_status` | Refresh the document as a transporter. | [I-EINV-EWB-419](/kb/rules/i-einv-ewb-4/#i-einv-ewb-419), [I-EINV-EWB-165](/kb/rules/i-einv-ewb-2/#i-einv-ewb-165) |
| `get_gstin_status` | Read or refresh synchronously based on date, status and force. | [I-EINV-EWB-475](/kb/rules/i-einv-ewb-4/#i-einv-ewb-475) |
| `validate_gst_transporter_id` | Advise on transporter identity without enforcing the warning. | [I-EINV-EWB-127](/kb/rules/i-einv-ewb-1/#i-einv-ewb-127), [I-EINV-EWB-128](/kb/rules/i-einv-ewb-1/#i-einv-ewb-128) |
| `PAN.update_pan_status` | Invoke the disabled refresh and display completion. | [I-EINV-EWB-131](/kb/rules/i-einv-ewb-2/#i-einv-ewb-131) |
| `get_pan_status` | Read cached status and timestamp or return an empty pair. | [I-EINV-EWB-133](/kb/rules/i-einv-ewb-2/#i-einv-ewb-133) |
| `get_gstin_info` | Desk-only party and address autofill. | [I-EINV-EWB-155](/kb/rules/i-einv-ewb-2/#i-einv-ewb-155) through [I-EINV-EWB-162](/kb/rules/i-einv-ewb-2/#i-einv-ewb-162) |
| `get_and_update_filing_preference` | Check registration scope and return-log access, then synchronize filing frequency. | [I-EINV-EWB-169](/kb/rules/i-einv-ewb-2/#i-einv-ewb-169) through [I-EINV-EWB-173](/kb/rules/i-einv-ewb-2/#i-einv-ewb-173) |
| `enqueue_bulk_e_invoice_generation` | Submit-authorized bulk sales invoice generation. | [I-EINV-EWB-174](/kb/rules/i-einv-ewb-2/#i-einv-ewb-174) |
| `generate_e_invoice` | Load with submit access and issue or recover an IRN. | [I-EINV-EWB-177](/kb/rules/i-einv-ewb-2/#i-einv-ewb-177) through [I-EINV-EWB-184](/kb/rules/i-einv-ewb-2/#i-einv-ewb-184) |
| `handle_duplicate_irn_error` | Obtain prior evidence with optional taxpayer access and OTP. | [I-EINV-EWB-185](/kb/rules/i-einv-ewb-2/#i-einv-ewb-185) through [I-EINV-EWB-187](/kb/rules/i-einv-ewb-2/#i-einv-ewb-187) |
| `cancel_e_invoice` | Cancel with cancel permission and process any attached movement first. | [I-EINV-EWB-190](/kb/rules/i-einv-ewb-2/#i-einv-ewb-190) through [I-EINV-EWB-192](/kb/rules/i-einv-ewb-2/#i-einv-ewb-192) |
| `mark_e_invoice_as_generated` | Record a previously issued IRN with submit permission. | [I-EINV-EWB-193](/kb/rules/i-einv-ewb-2/#i-einv-ewb-193) |
| `mark_e_invoice_as_cancelled` | Record external cancellation with cancel permission. | [I-EINV-EWB-194](/kb/rules/i-einv-ewb-2/#i-einv-ewb-194) |
| `generate_e_waybill_json` | Export selected records with submit access. | [I-EINV-EWB-254](/kb/rules/i-einv-ewb-3/#i-einv-ewb-254) |
| `bulk_update_transporter_in_docs` | Update unlinked, uncancelled records with type submit permission. | [I-EINV-EWB-255](/kb/rules/i-einv-ewb-3/#i-einv-ewb-255) through [I-EINV-EWB-257](/kb/rules/i-einv-ewb-3/#i-einv-ewb-257) |
| `enqueue_bulk_e_waybill_generation` | Schedule a batch after type submit and feature checks. | [I-EINV-EWB-489](/kb/rules/i-einv-ewb-4/#i-einv-ewb-489) |
| `generate_e_waybill` | Submit-authorized direct or IRN generation. Supplying truthy values selects strict handling. | [I-EINV-EWB-260](/kb/rules/i-einv-ewb-3/#i-einv-ewb-260) through [I-EINV-EWB-270](/kb/rules/i-einv-ewb-3/#i-einv-ewb-270) |
| `cancel_e_waybill` | Send cancellation with cancel permission. | [I-EINV-EWB-272](/kb/rules/i-einv-ewb-3/#i-einv-ewb-272), [I-EINV-EWB-273](/kb/rules/i-einv-ewb-3/#i-einv-ewb-273) |
| `update_vehicle_info` | Change transport details with submit permission. | [I-EINV-EWB-274](/kb/rules/i-einv-ewb-3/#i-einv-ewb-274), [I-EINV-EWB-275](/kb/rules/i-einv-ewb-3/#i-einv-ewb-275) |
| `update_transporter` | Reassign the carrier with submit permission. | [I-EINV-EWB-276](/kb/rules/i-einv-ewb-3/#i-einv-ewb-276), [I-EINV-EWB-277](/kb/rules/i-einv-ewb-3/#i-einv-ewb-277) |
| `extend_validity` | Execute an immediate or scheduled extension with submit access. | [I-EINV-EWB-278](/kb/rules/i-einv-ewb-3/#i-einv-ewb-278), [I-EINV-EWB-308](/kb/rules/i-einv-ewb-3/#i-einv-ewb-308), [I-EINV-EWB-449](/kb/rules/i-einv-ewb-4/#i-einv-ewb-449) through [I-EINV-EWB-461](/kb/rules/i-einv-ewb-4/#i-einv-ewb-461) |
| `schedule_ewaybill_for_extension` | Save an extension plan with submit access. | [I-EINV-EWB-281](/kb/rules/i-einv-ewb-3/#i-einv-ewb-281), [I-EINV-EWB-295](/kb/rules/i-einv-ewb-3/#i-einv-ewb-295), [I-EINV-EWB-296](/kb/rules/i-einv-ewb-3/#i-einv-ewb-296) |
| `fetch_e_waybill_data` | Print access for retrieval, write for attachment. | [I-EINV-EWB-283](/kb/rules/i-einv-ewb-3/#i-einv-ewb-283), [I-EINV-EWB-294](/kb/rules/i-einv-ewb-3/#i-einv-ewb-294) |
| `find_matching_e_waybill` | Search one day and link with submit permission. | [I-EINV-EWB-285](/kb/rules/i-einv-ewb-3/#i-einv-ewb-285), [I-EINV-EWB-287](/kb/rules/i-einv-ewb-3/#i-einv-ewb-287) |
| `mark_e_waybill_as_generated` | Record a validated external number with submit access. | [I-EINV-EWB-288](/kb/rules/i-einv-ewb-3/#i-einv-ewb-288) |
| `mark_e_waybill_as_cancelled` | Record cancellation locally with cancel access. | [I-EINV-EWB-289](/kb/rules/i-einv-ewb-3/#i-einv-ewb-289) |
| `get_valid_and_invalid_e_waybill_log` | Classify a print batch with log print access. | [I-EINV-EWB-292](/kb/rules/i-einv-ewb-3/#i-einv-ewb-292) |
| `get_source_destination_address` | Return the selected physical or fallback billing address after a read-authorized load. | [I-EINV-EWB-301](/kb/rules/i-einv-ewb-3/#i-einv-ewb-301) |
| `get_e_waybill_threshold` | Resolve the threshold for a readable transaction. | [I-EINV-EWB-337](/kb/rules/i-einv-ewb-3/#i-einv-ewb-337) through [I-EINV-EWB-339](/kb/rules/i-einv-ewb-3/#i-einv-ewb-339) |
| `authenticate_otp` (outside this package's files) | Submit the login OTP. Requested or invalid OTP comes back as a reply, not an error. | [I-EINV-EWB-044](/kb/rules/i-einv-ewb-1/#i-einv-ewb-044), [I-EINV-EWB-051](/kb/rules/i-einv-ewb-1/#i-einv-ewb-051) |
| Request of the filing (EVC) code | Needs GSTIN permission on GST Return Log and write permission on GSTR-1. | [I-EINV-EWB-465](/kb/rules/i-einv-ewb-4/#i-einv-ewb-465) |

The endpoint behaviour has these side effects: bulk launches check only type-level permission and share one time limit per queued job ([I-EINV-EWB-174](/kb/rules/i-einv-ewb-2/#i-einv-ewb-174), [I-EINV-EWB-476](/kb/rules/i-einv-ewb-4/#i-einv-ewb-476), [I-EINV-EWB-489](/kb/rules/i-einv-ewb-4/#i-einv-ewb-489)), offline export writes supplied transport values to every selected document and fails as a whole ([I-EINV-EWB-481](/kb/rules/i-einv-ewb-4/#i-einv-ewb-481)), and the explicit log refresh rewrites the log even when it is marked current ([I-EINV-EWB-471](/kb/rules/i-einv-ewb-4/#i-einv-ewb-471)). Item tax overwrite, promo dismissal and category repair answer to the permissions in [I-EINV-EWB-472](/kb/rules/i-einv-ewb-4/#i-einv-ewb-472) through [I-EINV-EWB-474](/kb/rules/i-einv-ewb-4/#i-einv-ewb-474). The form status lookup checks no permission ([I-EINV-EWB-475](/kb/rules/i-einv-ewb-4/#i-einv-ewb-475)).

## India-specific behaviour

- A self-invoice can carry `RCMDOM` or `RCMIMP`. An IRN from a self-invoice does not carry the shipping and dispatch blocks. Its movement therefore goes through the direct waybill service ([I-EINV-EWB-242](/kb/rules/i-einv-ewb-2/#i-einv-ewb-242) through [I-EINV-EWB-248](/kb/rules/i-einv-ewb-2/#i-einv-ewb-248), [I-EINV-EWB-261](/kb/rules/i-einv-ewb-3/#i-einv-ewb-261)).
- A zero-rated row counts as taxable for eligibility. With the default treatment, an entirely non-taxable invoice is excluded. In a mixed invoice an exempt line retains its total as line-level other charges. Header reconciliation must not add that same amount a second time ([I-EINV-EWB-199](/kb/rules/i-einv-ewb-2/#i-einv-ewb-199), [I-EINV-EWB-221](/kb/rules/i-einv-ewb-2/#i-einv-ewb-221), [I-EINV-EWB-223](/kb/rules/i-einv-ewb-2/#i-einv-ewb-223), [I-EINV-EWB-236](/kb/rules/i-einv-ewb-2/#i-einv-ewb-236)).
- SEZ billing state becomes 96 while actual movement states remain physical. The ship-to rule is active in sandbox and from 31 December 2099 by Indian date in production at this revision. While active, equal registered ship-to and buyer GSTINs suppress the separate shipping identity except for URP. The waybill can still carry the actual destination address ([I-EINV-EWB-245](/kb/rules/i-einv-ewb-2/#i-einv-ewb-245), [I-EINV-EWB-324](/kb/rules/i-einv-ewb-3/#i-einv-ewb-324) through [I-EINV-EWB-330](/kb/rules/i-einv-ewb-3/#i-einv-ewb-330)).
- For equal dispatch and delivery postal codes the waybill builder substitutes one kilometre for zero and accepts exactly 100 kilometres. A distance reaching 4,000 kilometres was already reset to zero earlier in transport preparation ([I-EINV-EWB-234](/kb/rules/i-einv-ewb-2/#i-einv-ewb-234), [I-EINV-EWB-327](/kb/rules/i-einv-ewb-3/#i-einv-ewb-327)).
- Sandbox mode rewrites registrations, states, postal codes and document numbers with fixed test identities. Sales and self-invoices follow different substitutions ([I-EINV-EWB-246](/kb/rules/i-einv-ewb-2/#i-einv-ewb-246), [I-EINV-EWB-249](/kb/rules/i-einv-ewb-2/#i-einv-ewb-249), [I-EINV-EWB-250](/kb/rules/i-einv-ewb-3/#i-einv-ewb-250), [I-EINV-EWB-328](/kb/rules/i-einv-ewb-3/#i-einv-ewb-328), [I-EINV-EWB-329](/kb/rules/i-einv-ewb-3/#i-einv-ewb-329)).
- The shared builder picks the party name field and the item or asset rows per document type before any payload work ([I-EINV-EWB-215](/kb/rules/i-einv-ewb-2/#i-einv-ewb-215)).

### Portal session and client details

- A Returns client is refused in sandbox mode, sends registration, state code, username, a request identifier and the saved session IP, and uses its own Returns credential. The taxpayer e-invoice and GSTR-1 clients take the registration from the document when one is given ([I-EINV-EWB-463](/kb/rules/i-einv-ewb-4/#i-einv-ewb-463), [I-EINV-EWB-469](/kb/rules/i-einv-ewb-4/#i-einv-ewb-469), [I-EINV-EWB-470](/kb/rules/i-einv-ewb-4/#i-einv-ewb-470)).
- A missing or expired public certificate is downloaded. The download is refused when the server still returns the stored text, so an unreplaced expired certificate stops the call ([I-EINV-EWB-462](/kb/rules/i-einv-ewb-4/#i-einv-ewb-462)).
- After an invalid-public-key reply and a new certificate, the request is repeated with the already encrypted body. The application key is rebuilt, but a submitted OTP and data are encrypted a second time ([I-EINV-EWB-464](/kb/rules/i-einv-ewb-4/#i-einv-ewb-464)).
- Provider outage patterns (`GSPGSTDOWN`, `GSPERR300`, connection reset, no route) and the usage limit code `GEN5005` are raised before any ignorable-error check ([I-EINV-EWB-466](/kb/rules/i-einv-ewb-4/#i-einv-ewb-466)). Replies slower than 5 seconds mark the portals slow for 600 seconds, and outages mark an API down for 60 seconds ([I-EINV-EWB-007](/kb/rules/i-einv-ewb-1/#i-einv-ewb-007), [I-EINV-EWB-009](/kb/rules/i-einv-ewb-1/#i-einv-ewb-009), [I-EINV-EWB-013](/kb/rules/i-einv-ewb-1/#i-einv-ewb-013)).
- The login probe and filing lookups label the financial year from today, April to March ([I-EINV-EWB-467](/kb/rules/i-einv-ewb-4/#i-einv-ewb-467)).

### Selecting the movement and its addresses

1. For standalone sales classification, compare the absolute base grand total with the threshold inclusively. Require a nonzero goods row, GST scope and enabled waybills. For combined invoice transport use the adjusted base total and require combined generation, no previous waybill and a non-self-invoice. This comparison has no extra goods or standalone enablement test. Both paths skip a missing threshold ([I-EINV-EWB-243](/kb/rules/i-einv-ewb-2/#i-einv-ewb-243), [I-EINV-EWB-337](/kb/rules/i-einv-ewb-3/#i-einv-ewb-337) through [I-EINV-EWB-340](/kb/rules/i-einv-ewb-3/#i-einv-ewb-340)).
2. Check the required address fields in order after replacing the PIN with 999999 for state 97 and using state 96 with the same PIN outside India. In India require six digits starting above zero. This lookup omits the state name needed for the prefix check. For invoices require company address GSTIN and, outside Overseas and self-invoices, party address GSTIN. A mapped transaction GSTIN takes precedence in the output ([I-EINV-EWB-228](/kb/rules/i-einv-ewb-2/#i-einv-ewb-228) through [I-EINV-EWB-231](/kb/rules/i-einv-ewb-2/#i-einv-ewb-231)).
3. For ordinary invoices prefer a populated port address only on Overseas supply to 96-Other Countries. Otherwise use shipping. Load a distinct destination and a distinct dispatch address independently. Self-invoices omit both. Barcodes must have 3–30 characters and batches 3–20. Only accepted batches cause an expiry lookup, cached for all supplied batch numbers ([I-EINV-EWB-237](/kb/rules/i-einv-ewb-2/#i-einv-ewb-237), [I-EINV-EWB-244](/kb/rules/i-einv-ewb-2/#i-einv-ewb-244), [I-EINV-EWB-245](/kb/rules/i-einv-ewb-2/#i-einv-ewb-245)).

### Extending a waybill

1. Scheduling and execution both require a linked number and a mode even with a carrier. Road needs a vehicle, Ship needs a vehicle and receipt, and Rail or Air needs a receipt. Scheduling skips the time and carrier checks. In Movement clears the input transit type. In Transit requires one. Reject an empty or numeric zero remaining distance before conversion. A truthy original distance sets an inclusive upper bound ([I-EINV-EWB-281](/kb/rules/i-einv-ewb-3/#i-einv-ewb-281), [I-EINV-EWB-308](/kb/rules/i-einv-ewb-3/#i-einv-ewb-308), [I-EINV-EWB-449](/kb/rules/i-einv-ewb-4/#i-einv-ewb-449) through [I-EINV-EWB-455](/kb/rules/i-einv-ewb-4/#i-einv-ewb-455)).
2. Send the bill number and PIN as integers and the state code as text. Distance conversion can truncate through a floating-point value and falls back to zero. In Transit adds three address lines and overrides the mode. Filter the current place to 50 characters and the remark or reason and transit lines to 100. Fewer than three characters before or after filtering produces null. Preserve null and blank fields on this request ([I-EINV-EWB-456](/kb/rules/i-einv-ewb-4/#i-einv-ewb-456) through [I-EINV-EWB-461](/kb/rules/i-einv-ewb-4/#i-einv-ewb-461)).
3. Scheduling stores the original reason and remark with the input after validation. Completion uses stored receipt details, new validity and the supplied vehicle type in its comment. Both branches include only truthy details and insert the values into HTML directly. Vehicle-change comments escape values separately ([I-EINV-EWB-275](/kb/rules/i-einv-ewb-3/#i-einv-ewb-275), [I-EINV-EWB-295](/kb/rules/i-einv-ewb-3/#i-einv-ewb-295), [I-EINV-EWB-296](/kb/rules/i-einv-ewb-3/#i-einv-ewb-296)).

### Payload field reference

The tables below give wire names in the order of the meanings in each row. Read them with the calculation rules before pruning empty values ([I-EINV-EWB-232](/kb/rules/i-einv-ewb-2/#i-einv-ewb-232)). A missing value and numeric zero have different output behavior.

#### Invoice generation

| Block | Meaning | Keys in the same order | Rules |
|---|---|---|---|
| `TranDtls` | Scheme, supply, reverse charge, platform registration | `TaxSch`, `SupTyp`, `RegRev`, `EcmGstin` | [I-EINV-EWB-238](/kb/rules/i-einv-ewb-2/#i-einv-ewb-238), [I-EINV-EWB-242](/kb/rules/i-einv-ewb-2/#i-einv-ewb-242), [I-EINV-EWB-246](/kb/rules/i-einv-ewb-2/#i-einv-ewb-246) |
| `DocDtls` | Document type, number, date | `Typ`, `No`, `Dt` | [I-EINV-EWB-246](/kb/rules/i-einv-ewb-2/#i-einv-ewb-246) |
| `BuyerDtls` and `SellerDtls` | Registration, legal and trade names, locality, postal code, state, two address lines | `Gstin`, `LglNm`, `TrdNm`, `Loc`, `Pin`, `Stcd`, `Addr1`, `Addr2`. Buyer alone adds `Pos`. | [I-EINV-EWB-244](/kb/rules/i-einv-ewb-2/#i-einv-ewb-244), [I-EINV-EWB-246](/kb/rules/i-einv-ewb-2/#i-einv-ewb-246) |
| `DispDtls` and `ShipDtls` | Address fields as above. Dispatch uses only the title for identity. Shipping uses the title for both names. | `Nm` for dispatch, `Gstin`, `LglNm`, `TrdNm` for shipping | [I-EINV-EWB-245](/kb/rules/i-einv-ewb-2/#i-einv-ewb-245), [I-EINV-EWB-248](/kb/rules/i-einv-ewb-2/#i-einv-ewb-248) |
| `ValDtls` | Assessable amount, central, state, integrated and combined cess, discount, rounding, other charges, base and foreign totals | `AssVal`, `CgstVal`, `SgstVal`, `IgstVal`, `CesVal`, `Discount`, `RndOffAmt`, `OthChrg`, `TotInvVal`, `TotInvValFc` | [I-EINV-EWB-247](/kb/rules/i-einv-ewb-2/#i-einv-ewb-247) |
| `PayDtls` | Payee, payment mode, terms, paid amount, outstanding and credit days | `Nm`, `Mode`, `PayTerm`, `PaidAmt`, `PaymtDue`, `CrDay` | [I-EINV-EWB-240](/kb/rules/i-einv-ewb-2/#i-einv-ewb-240), [I-EINV-EWB-241](/kb/rules/i-einv-ewb-2/#i-einv-ewb-241), [I-EINV-EWB-247](/kb/rules/i-einv-ewb-2/#i-einv-ewb-247) |
| `RefDtls` | Array of prior invoice numbers and dates | `PrecDocDtls` containing `InvNo`, `InvDt` | [I-EINV-EWB-238](/kb/rules/i-einv-ewb-2/#i-einv-ewb-238), [I-EINV-EWB-247](/kb/rules/i-einv-ewb-2/#i-einv-ewb-247) |
| `EwbDtls` | Transporter registration and name, mode, distance, transport number and date, vehicle and type | `TransId`, `TransName`, `TransMode`, `Distance`, `TransDocNo`, `TransDocDt`, `VehNo`, `VehType` | [I-EINV-EWB-247](/kb/rules/i-einv-ewb-2/#i-einv-ewb-247), [I-EINV-EWB-304](/kb/rules/i-einv-ewb-3/#i-einv-ewb-304) |
| `ExpDtls` | Country, currency, shipping bill number and date, port | `CntCode`, `ForCur`, `ShipBNo`, `ShipBDt`, `Port` | [I-EINV-EWB-252](/kb/rules/i-einv-ewb-3/#i-einv-ewb-252) |
| `ItemList` identity | Index as text, description, service indicator, code, barcode, unit, quantity, serial | `SlNo`, `PrdDesc`, `IsServc`, `HsnCd`, `Barcde`, `Unit`, `Qty`, `PrdSlNo` | [I-EINV-EWB-236](/kb/rules/i-einv-ewb-2/#i-einv-ewb-236), [I-EINV-EWB-251](/kb/rules/i-einv-ewb-3/#i-einv-ewb-251) |
| `ItemList` amounts | Rate per unit, gross amount, discount, assessment, GST rate, integrated, central, state, cess rate and amount, fixed cess, other charges, total | `UnitPrice`, `TotAmt`, `Discount`, `AssAmt`, `GstRt`, `IgstAmt`, `CgstAmt`, `SgstAmt`, `CesRt`, `CesAmt`, `CesNonAdvlAmt`, `OthChrg`, `TotItemVal` | [I-EINV-EWB-226](/kb/rules/i-einv-ewb-2/#i-einv-ewb-226), [I-EINV-EWB-236](/kb/rules/i-einv-ewb-2/#i-einv-ewb-236), [I-EINV-EWB-251](/kb/rules/i-einv-ewb-3/#i-einv-ewb-251) |
| `ItemList` extras | Batch number and expiry, optional origin | `BchDtls` containing `Nm`, `ExpDt`. Origin is `OrgCntry` on the line itself. | [I-EINV-EWB-237](/kb/rules/i-einv-ewb-2/#i-einv-ewb-237), [I-EINV-EWB-248](/kb/rules/i-einv-ewb-2/#i-einv-ewb-248) |

#### Direct waybill generation

| Group | Meaning | Keys in the same order | Rules |
|---|---|---|---|
| Identification | User registration, direction, subtype, explanation, document type, number, date, transaction type | `userGstin`, `supplyType`, `subSupplyType`, `subSupplyDesc`, `docType`, `docNo`, `docDate`, `transactionType` | [I-EINV-EWB-321](/kb/rules/i-einv-ewb-3/#i-einv-ewb-321) through [I-EINV-EWB-325](/kb/rules/i-einv-ewb-3/#i-einv-ewb-325), [I-EINV-EWB-330](/kb/rules/i-einv-ewb-3/#i-einv-ewb-330) |
| Origin | Name, GSTIN, address lines, city, postal code, billing and physical states | `fromTrdName`, `fromGstin`, `fromAddr1`, `fromAddr2`, `fromPlace`, `fromPincode`, `fromStateCode`, `actFromStateCode` | [I-EINV-EWB-324](/kb/rules/i-einv-ewb-3/#i-einv-ewb-324) through [I-EINV-EWB-326](/kb/rules/i-einv-ewb-3/#i-einv-ewb-326), [I-EINV-EWB-330](/kb/rules/i-einv-ewb-3/#i-einv-ewb-330) |
| Destination | Same order, plus consignee registration and name where required | `toTrdName`, `toGstin`, `toAddr1`, `toAddr2`, `toPlace`, `toPincode`, `toStateCode`, `actToStateCode`, `shipToGSTIN`, `shipToTradeName` | [I-EINV-EWB-330](/kb/rules/i-einv-ewb-3/#i-einv-ewb-330) |
| Values | Lines, central, state, integrated, cess, fixed cess, residual, invoice total | `totalValue`, `cgstValue`, `sgstValue`, `igstValue`, `cessValue`, `cessNonAdvolValue`, `otherValue`, `totInvValue` | [I-EINV-EWB-331](/kb/rules/i-einv-ewb-3/#i-einv-ewb-331) |
| Transport | Mode, distance, name, ID, document number and date, vehicle and type | `transMode`, `transDistance`, `transporterName`, `transporterId`, `transDocNo`, `transDocDate`, `vehicleNo`, `vehicleType` | [I-EINV-EWB-234](/kb/rules/i-einv-ewb-2/#i-einv-ewb-234), [I-EINV-EWB-330](/kb/rules/i-einv-ewb-3/#i-einv-ewb-330) |
| Goods | First goods HSN and the item array | `mainHsnCode`, `itemList` | [I-EINV-EWB-321](/kb/rules/i-einv-ewb-3/#i-einv-ewb-321), [I-EINV-EWB-330](/kb/rules/i-einv-ewb-3/#i-einv-ewb-330) |
| Each item | Number, empty name, description, HSN, unit, quantity, combined line value, state, central, integrated and two cess rates | `itemNo`, `productName`, `productDesc`, `hsnCode`, `qtyUnit`, `quantity`, `taxableAmount`, `sgstRate`, `cgstRate`, `igstRate`, `cessRate`, `cessNonAdvol` | [I-EINV-EWB-333](/kb/rules/i-einv-ewb-3/#i-einv-ewb-333) |

For supplied movement subtypes the numeric choices in order from 1 through 12 mean supply, import, export, job work, own use, job work return, sales return, other, SKD/CKD, line sales, unknown recipient and exhibition or fair ([I-EINV-EWB-297](/kb/rules/i-einv-ewb-3/#i-einv-ewb-297), [I-EINV-EWB-423](/kb/rules/i-einv-ewb-4/#i-einv-ewb-423)). For an IRN-based request send the invoice-style transport keys at the top level together with `Irn` ([I-EINV-EWB-304](/kb/rules/i-einv-ewb-3/#i-einv-ewb-304)). Offline export uses the field substitutions in [I-EINV-EWB-332](/kb/rules/i-einv-ewb-3/#i-einv-ewb-332).


### Lookup tables for implementers

The diagnostic translations used by the standard waybill client are indexed by code in [I-EINV-EWB-406](/kb/rules/i-einv-ewb-4/#i-einv-ewb-406) through [I-EINV-EWB-418](/kb/rules/i-einv-ewb-4/#i-einv-ewb-418). They explain service responses. Do not impose additional local refusals from those messages. The following tables give the membership data used by [I-EINV-EWB-225](/kb/rules/i-einv-ewb-2/#i-einv-ewb-225), [I-EINV-EWB-229](/kb/rules/i-einv-ewb-2/#i-einv-ewb-229), [I-EINV-EWB-252](/kb/rules/i-einv-ewb-3/#i-einv-ewb-252) and [I-EINV-EWB-339](/kb/rules/i-einv-ewb-3/#i-einv-ewb-339).

&lt;details&gt;
&lt;summary&gt;State keys and postal prefixes&lt;/summary&gt;

A dash in a numeric interval includes both endpoints. A blank prefix list leaves the state-specific test inactive. The postal validator tests a state name only when the address projection supplies it.

| Code | State or territory | Accepted first three digits |
|---|---|---|
| 01 | Jammu and Kashmir | 180–194 |
| 02 | Himachal Pradesh | 171–177 |
| 03 | Punjab | 140–160 |
| 04 | Chandigarh | 140, 160 |
| 05 | Uttarakhand | 244–263 |
| 06 | Haryana | 121–136 |
| 07 | Delhi | 110 |
| 08 | Rajasthan | 301–345 |
| 09 | Uttar Pradesh | 201–285 |
| 10 | Bihar | 800–855 |
| 11 | Sikkim | 737 |
| 12 | Arunachal Pradesh | 790–792 |
| 13 | Nagaland | 797–798 |
| 14 | Manipur | 795 |
| 15 | Mizoram | 796 |
| 16 | Tripura | 799 |
| 17 | Meghalaya | 793–794 |
| 18 | Assam | 781–788 |
| 19 | West Bengal | 700–743 |
| 20 | Jharkhand | 813–835 |
| 21 | Odisha | 751–770 |
| 22 | Chhattisgarh | 490–497 |
| 23 | Madhya Pradesh | 450–488 |
| 24 | Gujarat | 360–396 |
| 26 | Dadra and Nagar Haveli and Daman and Diu | 362, 396 |
| 27 | Maharashtra | 400–445 |
| 29 | Karnataka | 560–591 |
| 30 | Goa | 403 |
| 31 | Lakshadweep Islands | 682 |
| 32 | Kerala | 670–695 |
| 33 | Tamil Nadu | 600–643 |
| 34 | Puducherry | 533, 605, 607, 609, 673 |
| 35 | Andaman and Nicobar Islands | 744 |
| 36 | Telangana | 500–509, 518, 533 |
| 37 | Andhra Pradesh | 500–535 |
| 38 | Ladakh | 180, 181, 184, 190–191, 194 |
| 96 | Other Countries |  |
| 97 | Other Territory |  |

&lt;/details&gt;

&lt;details&gt;
&lt;summary&gt;Unit aliases after custom mappings&lt;/summary&gt;

The left column is also accepted directly. The right column gives the uppercase comparison value, including the spelling used by this revision.

| Code | Uppercase alias |
|---|---|
| BAG | BAGS |
| BAL | BALE |
| BDL | BUNDLES |
| BKL | BUCKLES |
| BOU | BILLION OF UNITS |
| BOX | BOX |
| BTL | BOTTLES |
| BUN | BUNCHES |
| CAN | CANS |
| CBM | CUBIC METERS |
| CCM | CUBIC CENTIMETERS |
| CMS | CENTIMETERS |
| CTN | CARTONS |
| DOZ | DOZENS |
| DRM | DRUMS |
| GGK | GREAT GROSS |
| GMS | GRAMMES |
| GRS | GROSS |
| GYD | GROSS YARDS |
| KGS | KILOGRAMS |
| KLR | KILOLITRE |
| KME | KILOMETRE |
| LTR | LITRES |
| MLT | MILILITRE |
| MTR | METERS |
| MTS | METRIC TON |
| NOS | NUMBERS |
| OTH | OTHERS |
| PAC | PACKS |
| PCS | PIECES |
| PRS | PAIRS |
| QTL | QUINTAL |
| ROL | ROLLS |
| SET | SETS |
| SQF | SQUARE FEET |
| SQM | SQUARE METERS |
| SQY | SQUARE YARDS |
| TBS | TABLETS |
| TGM | TEN GROSS |
| THD | THOUSANDS |
| TON | TONNES |
| TUB | TUBES |
| UGS | US GALLONS |
| UNT | UNITS |
| YDS | YARDS |

&lt;/details&gt;

&lt;details&gt;
&lt;summary&gt;Export currency membership&lt;/summary&gt;

Uppercase the transaction currency before membership testing. INR remains excluded from the foreign-currency field even though it is in this master.

`AED`  `AFN`  `ALL`  `AMD`  `ANG`  `AOA`  `ARS`  `AUD`  `AWG`  `AZN`  `BAM`  `BBD`  `BDT`  `BGN`  `BHD`

`BIF`  `BMD`  `BND`  `BOB`  `BOV`  `BRL`  `BSD`  `BTN`  `BWP`  `BYN`  `BZD`  `CAD`  `CDF`  `CHE`  `CHF`

`CHW`  `CLF`  `CLP`  `CNY`  `COP`  `COU`  `CRC`  `CUC`  `CUP`  `CVE`  `CZK`  `DJF`  `DKK`  `DOP`  `DZD`

`EGP`  `ERN`  `ETB`  `EUR`  `FJD`  `FKP`  `GBP`  `GEL`  `GHS`  `GIP`  `GMD`  `GNF`  `GTQ`  `GYD`  `HKD`

`HNL`  `HRK`  `HTG`  `HUF`  `IDR`  `ILS`  `INR`  `IQD`  `IRR`  `ISK`  `JMD`  `JOD`  `JPY`  `KES`  `KGS`

`KHR`  `KMF`  `KPW`  `KRW`  `KWD`  `KYD`  `KZT`  `LAK`  `LBP`  `LKR`  `LRD`  `LSL`  `LYD`  `MAD`  `MDL`

`MGA`  `MKD`  `MMK`  `MNT`  `MOP`  `MRU`  `MUR`  `MVR`  `MWK`  `MXN`  `MXV`  `MYR`  `MZN`  `NAD`  `NGN`

`NIO`  `NOK`  `NPR`  `NZD`  `OMR`  `PAB`  `PEN`  `PGK`  `PHP`  `PKR`  `PLN`  `PYG`  `QAR`  `RON`  `RSD`

`RUB`  `RWF`  `SAR`  `SBD`  `SCR`  `SDG`  `SEK`  `SGD`  `SHP`  `SLL`  `SOS`  `SRD`  `SSP`  `STN`  `SVC`

`SYP`  `SZL`  `THB`  `TJS`  `TMT`  `TND`  `TOP`  `TRY`  `TTD`  `TWD`  `TZS`  `UAH`  `UGX`  `USD`  `USN`

`UYI`  `UYU`  `UYW`  `UZS`  `VES`  `VND`  `VUV`  `WST`  `XAF`  `XAG`  `XAU`  `XBA`  `XBB`  `XBC`  `XBD`

`XCD`  `XDR`  `XOF`  `XPD`  `XPF`  `XPT`  `XSU`  `XTS`  `XUA`  `XXX`  `YER`  `ZAR`  `ZMW`  `ZWL`

&lt;/details&gt;

&lt;details&gt;
&lt;summary&gt;Export port membership&lt;/summary&gt;

Use an exact match on the full key. No prefix rule or normalization applies.

`INABG1`  `INACH1`  `INADA6`  `INADI1`  `INAGI1`  `INAGR4`  `INAGR5`  `INAGR6`  `INAGTB`  `INAGX4`  `INAHD6`  `INAIG6`

`INAII6`  `INAIK6`  `INAIR6`  `INAJE6`  `INAJJ6`  `INAJL4`  `INAJM6`  `INAKB6`  `INAKD4`  `INAKP6`  `INAKR6`  `INAKV6`

`INALA1`  `INALF1`  `INAMD4`  `INAMD5`  `INAMD6`  `INAMG6`  `INAMI1`  `INAMK6`  `INANG1`  `INANL1`  `INAPI6`  `INAPL6`

`INAPT6`  `INARR6`  `INASR2`  `INASR6`  `INATQ4`  `INATQ6`  `INATRB`  `INATT2`  `INAWM6`  `INAWS6`  `INAWW6`  `INAZK1`

`INBAG6`  `INBAI6`  `INBAM6`  `INBAP6`  `INBAT6`  `INBAU6`  `INBAW6`  `INBBI4`  `INBBM6`  `INBBP1`  `INBBS6`  `INBCH6`

`INBCO6`  `INBCP6`  `INBDB6`  `INBDG1`  `INBDH6`  `INBDI6`  `INBDM6`  `INBDQ1`  `INBDR1`  `INBED1`  `INBEK4`  `INBEP4`

`INBET1`  `INBEY1`  `INBFR6`  `INBGK6`  `INBGMB`  `INBGQ6`  `INBGUB`  `INBGW1`  `INBHC6`  `INBHD6`  `INBHJ4`  `INBHL6`

`INBHM1`  `INBHO4`  `INBHS6`  `INBHU1`  `INBHU4`  `INBKB4`  `INBKR1`  `INBKT1`  `INBLC6`  `INBLE6`  `INBLJ6`  `INBLK1`

`INBLM1`  `INBLP1`  `INBLR4`  `INBLR5`  `INBLR6`  `INBLTB`  `INBLV6`  `INBMA6`  `INBMR2`  `INBNC6`  `INBND1`  `INBNG6`

`INBNK6`  `INBNP1`  `INBNRB`  `INBNT6`  `INBNW6`  `INBNX6`  `INBNYB`  `INBOK6`  `INBOLB`  `INBOM1`  `INBOM4`  `INBOM5`

`INBOM6`  `INBPL5`  `INBPS5`  `INBRAB`  `INBRC6`  `INBRH1`  `INBRI6`  `INBRL6`  `INBRM1`  `INBRS6`  `INBRY1`  `INBSAB`

`INBSB6`  `INBSL6`  `INBSN1`  `INBSR1`  `INBSW6`  `INBTK1`  `INBTMB`  `INBTR1`  `INBUD1`  `INBUL6`  `INBUP4`  `INBUP6`

`INBVC6`  `INBWD6`  `INBWN1`  `INBXR6`  `INBYT1`  `INCAG6`  `INCAM1`  `INCAP1`  `INCAR1`  `INCAS6`  `INCBC6`  `INCBD4`

`INCBDB`  `INCBE6`  `INCBL1`  `INCBS6`  `INCCH6`  `INCCI6`  `INCCJ1`  `INCCJ4`  `INCCP6`  `INCCQ6`  `INCCT6`  `INCCU1`

`INCCU4`  `INCCU5`  `INCCW6`  `INCDC6`  `INCDD6`  `INCDL1`  `INCDP1`  `INCDP4`  `INCDP6`  `INCDQ6`  `INCDR6`  `INCEC6`

`INCGA6`  `INCGE6`  `INCGI6`  `INCGL6`  `INCHE6`  `INCHJ6`  `INCHL1`  `INCHMB`  `INCHN6`  `INCHPB`  `INCHR1`  `INCJA6`

`INCJB4`  `INCJB6`  `INCJC6`  `INCJD6`  `INCJE6`  `INCJF6`  `INCJH6`  `INCJI6`  `INCJJ6`  `INCJN6`  `INCJO6`  `INCJS6`

`INCLK6`  `INCLU6`  `INCLX6`  `INCMB1`  `INCML6`  `INCNB1`  `INCNC6`  `INCNN1`  `INCOA6`  `INCOH4`  `INCOK1`  `INCOK4`

`INCOK6`  `INCOL1`  `INCOO1`  `INCOP6`  `INCPC6`  `INCPL6`  `INCPR6`  `INCRL6`  `INCRN1`  `INCRW6`  `INCRXB`  `INCSP6`

`INCSV6`  `INCTI1`  `INCUM1`  `INDAE4`  `INDAH1`  `INDAI4`  `INDAM1`  `INDAM4`  `INDAR6`  `INDBD4`  `INDBS6`  `INDDL6`

`INDEA6`  `INDED4`  `INDEF6`  `INDEG1`  `INDEH6`  `INDEI6`  `INDEJ6`  `INDEL4`  `INDEL5`  `INDEM6`  `INDEN6`  `INDEP4`

`INDER6`  `INDES6`  `INDET6`  `INDEU6`  `INDEW6`  `INDGI6`  `INDGT6`  `INDHA6`  `INDHBB`  `INDHLB`  `INDHM4`  `INDHN1`

`INDHP1`  `INDHR1`  `INDHU1`  `INDIB4`  `INDID6`  `INDIG1`  `INDIG6`  `INDIT6`  `INDIU1`  `INDIU4`  `INDIV1`  `INDLAB`

`INDLH6`  `INDLI2`  `INDLOB`  `INDLUB`  `INDMA1`  `INDMRB`  `INDMT1`  `INDMU4`  `INDPC4`  `INDPR6`  `INDRC6`  `INDRGB`

`INDRK1`  `INDRL1`  `INDRU6`  `INDSK1`  `INDSM6`  `INDTW1`  `INDUR6`  `INDWA1`  `INDWKB`  `INDWN6`  `INDWR6`  `INENR1`

`INERP6`  `INERV6`  `INESH1`  `INFBD6`  `INFBE6`  `INFBM6`  `INFBP6`  `INFBRB`  `INFBS6`  `INFCH5`  `INFLT6`  `INFMA6`

`INFMH6`  `INFMJ6`  `INFMS6`  `INGAIB`  `INGALB`  `INGAO6`  `INGAS6`  `INGAU1`  `INGAU2`  `INGAU4`  `INGAU5`  `INGAW2`

`INGAY4`  `INGDL6`  `INGDM6`  `INGDP6`  `INGED2`  `INGGA1`  `INGGB6`  `INGGC6`  `INGGD6`  `INGGE6`  `INGGF6`  `INGGG6`

`INGGI6`  `INGGL6`  `INGGM6`  `INGGN2`  `INGGO6`  `INGGP6`  `INGGS6`  `INGGU6`  `INGGV1`  `INGHA1`  `INGHC6`  `INGHPB`

`INGHR6`  `INGHWB`  `INGID6`  `INGIN6`  `INGJIB`  `INGJXB`  `INGKJ2`  `INGKJB`  `INGLY6`  `INGMI6`  `INGNA6`  `INGNC6`

`INGNG6`  `INGNL6`  `INGNP6`  `INGNR6`  `INGNT6`  `INGOI4`  `INGOP4`  `INGPB6`  `INGPR1`  `INGRD6`  `INGRL6`  `INGRN6`

`INGRR6`  `INGRS6`  `INGRW6`  `INGTGB`  `INGTI6`  `INGTR2`  `INGTS6`  `INGTZB`  `INGUX4`  `INGWL4`  `INGWL6`  `INGWM4`

`INHAL1`  `INHAN6`  `INHAO6`  `INHAS6`  `INHBB6`  `INHBX4`  `INHDD6`  `INHEB6`  `INHEI6`  `INHEM6`  `INHGLB`  `INHGT1`

`INHIR6`  `INHJR4`  `INHLD2`  `INHLE6`  `INHLIB`  `INHND1`  `INHON1`  `INHPI6`  `INHRN1`  `INHSF6`  `INHSP6`  `INHSS4`

`INHST6`  `INHSU6`  `INHTSB`  `INHUR6`  `INHWR1`  `INHYB6`  `INHYD4`  `INHYD5`  `INHYD6`  `INHZA1`  `INHZA6`  `INIDR4`

`INIDR6`  `INIGU6`  `INILP6`  `INIMF4`  `ININB6`  `ININD6`  `ININI6`  `ININN6`  `ININT6`  `INISK4`  `INISK6`  `INIXA4`

`INIXB4`  `INIXC4`  `INIXD4`  `INIXE1`  `INIXE4`  `INIXG4`  `INIXH4`  `INIXI4`  `INIXJ4`  `INIXK4`  `INIXL4`  `INIXL5`

`INIXM4`  `INIXM6`  `INIXN4`  `INIXP4`  `INIXQ4`  `INIXR4`  `INIXS4`  `INIXT4`  `INIXU4`  `INIXW4`  `INIXW6`  `INIXY1`

`INIXY4`  `INIXY6`  `INIXZ1`  `INIXZ4`  `INJAI4`  `INJAI5`  `INJAI6`  `INJAK1`  `INJAL6`  `INJAYB`  `INJBD1`  `INJBL6`

`INJBNB`  `INJDA1`  `INJDH4`  `INJDH6`  `INJGA4`  `INJGB4`  `INJGD1`  `INJGI6`  `INJHA6`  `INJHOB`  `INJHV6`  `INJIGB`

`INJJK6`  `INJKA6`  `INJLR4`  `INJNJ6`  `INJNR4`  `INJNR6`  `INJPGB`  `INJPI6`  `INJPV6`  `INJPW6`  `INJRH4`  `INJSA4`

`INJSG6`  `INJSM6`  `INJSZ6`  `INJTP1`  `INJUC6`  `INJUX6`  `INJWAB`  `INKAK1`  `INKAK6`  `INKAL1`  `INKAP6`  `INKAR6`

`INKAT1`  `INKBC6`  `INKBT1`  `INKCG6`  `INKDD6`  `INKDI1`  `INKDL6`  `INKDN1`  `INKDP1`  `INKELB`  `INKGG6`  `INKGJ1`

`INKHD6`  `INKIW1`  `INKJA6`  `INKJB6`  `INKJD6`  `INKJG6`  `INKJH6`  `INKJIB`  `INKJM6`  `INKJR6`  `INKKR1`  `INKKU6`

`INKLB6`  `INKLC6`  `INKLG6`  `INKLH4`  `INKLI6`  `INKLK6`  `INKLM6`  `INKLN6`  `INKLS6`  `INKLY1`  `INKMAB`  `INKMB1`

`INKMI6`  `INKML6`  `INKND1`  `INKNK6`  `INKNLB`  `INKNU4`  `INKNU5`  `INKNU6`  `INKOC5`  `INKOD1`  `INKOI1`  `INKOK1`

`INKON1`  `INKPK6`  `INKRI1`  `INKRK1`  `INKRM6`  `INKRN1`  `INKRP1`  `INKRW1`  `INKSG1`  `INKSH1`  `INKSP1`  `INKTD1`

`INKTGB`  `INKTI1`  `INKTRB`  `INKTT6`  `INKTU4`  `INKTU6`  `INKTW1`  `INKTY6`  `INKUK1`  `INKUK6`  `INKUR6`  `INKUU4`

`INKVI1`  `INKVL1`  `INKVR6`  `INKVT1`  `INKWAB`  `INKWGB`  `INKWHB`  `INKXJ2`  `INKYM6`  `INKZE6`  `INKZP6`  `INKZT6`

`INLCH6`  `INLDA4`  `INLDH6`  `INLGLB`  `INLKO4`  `INLKQB`  `INLON6`  `INLPB6`  `INLPC6`  `INLPD6`  `INLPG6`  `INLPI6`

`INLPJ6`  `INLPM6`  `INLPR1`  `INLPS6`  `INLPW6`  `INLTBB`  `INLUD6`  `INLUH4`  `INLUH5`  `INLUH6`  `INLWG6`  `INMAA1`

`INMAA4`  `INMAA5`  `INMAA6`  `INMAB6`  `INMAE6`  `INMAH1`  `INMAI6`  `INMAL1`  `INMAP1`  `INMAQ6`  `INMAS6`  `INMBC6`

`INMBD6`  `INMBS6`  `INMCI1`  `INMDA1`  `INMDD6`  `INMDE6`  `INMDG6`  `INMDK1`  `INMDP1`  `INMDU6`  `INMDV1`  `INMDW1`

`INMEA6`  `INMEC6`  `INMGHB`  `INMGR1`  `INMHA1`  `INMHDB`  `INMHE1`  `INMHGB`  `INMHN2`  `INMKCB`  `INMKD6`  `INMLI1`

`INMLP1`  `INMLW1`  `INMNB2`  `INMNR1`  `INMNUB`  `INMNW1`  `INMOH4`  `INMOR2`  `INMPC1`  `INMPR6`  `INMQK6`  `INMRA1`

`INMRD1`  `INMREB`  `INMRG4`  `INMRJ6`  `INMRM1`  `INMSR6`  `INMTW1`  `INMUC6`  `INMUL6`  `INMUN1`  `INMUR1`  `INMUZ6`

`INMWA6`  `INMYB1`  `INMYL6`  `INMYO6`  `INMYQ4`  `INMZA4`  `INMZU4`  `INNAG4`  `INNAG6`  `INNAN1`  `INNAV1`  `INNDA6`

`INNDC4`  `INNDG1`  `INNDP1`  `INNEE1`  `INNEL1`  `INNGB6`  `INNGKB`  `INNGO6`  `INNGP6`  `INNGRB`  `INNGSB`  `INNKI6`

`INNKNB`  `INNML1`  `INNMTB`  `INNNN6`  `INNPGB`  `INNPT1`  `INNRP6`  `INNSA1`  `INNSK6`  `INNTLB`  `INNTVB`  `INNUR6`

`INNVB1`  `INNVP1`  `INNVT1`  `INNVY4`  `INNWP1`  `INNYP6`  `INOKH1`  `INOMN4`  `INOMU1`  `INONJ1`  `INPAB4`  `INPAK6`

`INPAN1`  `INPAO6`  `INPAP2`  `INPAT4`  `INPAV1`  `INPAV2`  `INPBD1`  `INPBD4`  `INPBLB`  `INPDD1`  `INPEK6`  `INPGH4`

`INPHBB`  `INPID1`  `INPIN1`  `INPIT6`  `INPKD6`  `INPKR6`  `INPMB1`  `INPMP6`  `INPMT6`  `INPNB6`  `INPNE6`  `INPNF5`

`INPNI6`  `INPNJ1`  `INPNK6`  `INPNL6`  `INPNM1`  `INPNN1`  `INPNP6`  `INPNQ2`  `INPNQ4`  `INPNQ6`  `INPNTB`  `INPNU6`

`INPNV6`  `INPNY1`  `INPNY4`  `INPNY6`  `INPPG6`  `INPPJ1`  `INPRD6`  `INPRG1`  `INPRK6`  `INPRT1`  `INPSH1`  `INPSI6`

`INPSN6`  `INPSP6`  `INPTL6`  `INPTN1`  `INPTPB`  `INPUA6`  `INPUE6`  `INPUI6`  `INPUL1`  `INPUM6`  `INPUN6`  `INPUR1`

`INPUT4`  `INPVL6`  `INPVS6`  `INPWL6`  `INPYB4`  `INPYS6`  `INQRH6`  `INQRP6`  `INQUI1`  `INRAI6`  `INRAJ4`  `INRAJ6`

`INRAM1`  `INRDP2`  `INREA6`  `INRED1`  `INREW4`  `INRGBB`  `INRGH4`  `INRGJ2`  `INRGT1`  `INRGUB`  `INRJA4`  `INRJI4`

`INRJN6`  `INRJP1`  `INRJR1`  `INRKG1`  `INRMD4`  `INRML6`  `INRNC5`  `INRNG2`  `INRNR1`  `INRPL6`  `INRPR4`  `INRPR6`

`INRPU5`  `INRRI1`  `INRRK4`  `INRTC1`  `INRTC4`  `INRTM6`  `INRUP4`  `INRVD1`  `INRWR1`  `INRXLB`  `INSABB`  `INSAC6`

`INSAJ6`  `INSAL1`  `INSAS6`  `INSAU6`  `INSBC6`  `INSBH1`  `INSBI6`  `INSBK6`  `INSBL6`  `INSBW6`  `INSBZ1`  `INSCH6`

`INSGF6`  `INSHI1`  `INSHL4`  `INSHP1`  `INSIK1`  `INSJR6`  `INSKD6`  `INSKPB`  `INSLL6`  `INSLR2`  `INSLRB`  `INSLT6`

`INSLV4`  `INSMK6`  `INSMPB`  `INSMR1`  `INSNA6`  `INSNBB`  `INSNF6`  `INSNG2`  `INSNI6`  `INSNLB`  `INSNN6`  `INSNR6`

`INSNS6`  `INSPC6`  `INSPE6`  `INSRE6`  `INSRK6`  `INSRV1`  `INSSE4`  `INSTFB`  `INSTIB`  `INSTM6`  `INSTP1`  `INSTRB`

`INSTT6`  `INSTU6`  `INSTV1`  `INSTV4`  `INSTV6`  `INSWD1`  `INSXE6`  `INSXR4`  `INSXR5`  `INSXV4`  `INSXV6`  `INTAD1`

`INTAS6`  `INTBC6`  `INTBM6`  `INTBP6`  `INTBS6`  `INTBT6`  `INTCR6`  `INTDE6`  `INTEI4`  `INTEL1`  `INTEN6`  `INTEZ4`

`INTGN6`  `INTHA6`  `INTHL1`  `INTHO6`  `INTIR4`  `INTIV1`  `INTJA1`  `INTJPB`  `INTJV4`  `INTKD2`  `INTKD6`  `INTKNB`

`INTLG6`  `INTLT6`  `INTMI6`  `INTMP1`  `INTMX6`  `INTNA1`  `INTNC6`  `INTND1`  `INTNGB`  `INTNI6`  `INTNK1`  `INTNS6`

`INTPH1`  `INTPJ6`  `INTPN1`  `INTRA1`  `INTRL6`  `INTRP1`  `INTRV4`  `INTRZ4`  `INTSI6`  `INTTP6`  `INTTS1`  `INTUI6`

`INTUN1`  `INTUP6`  `INTUT1`  `INTUT6`  `INTVC6`  `INTVT6`  `INTYR1`  `INUDI6`  `INUDN6`  `INUDR4`  `INUDR6`  `INUDZ6`

`INUKL6`  `INULPB`  `INULW1`  `INUMB1`  `INUMR1`  `INURF6`  `INURG6`  `INURI6`  `INURT6`  `INUTN1`  `INVAD1`  `INVAL6`

`INVAP1`  `INVEN1`  `INVEP1`  `INVGA4`  `INVGA5`  `INVGR6`  `INVKH6`  `INVKM1`  `INVLD6`  `INVLN6`  `INVLR6`  `INVNG1`

`INVNS4`  `INVNS5`  `INVNS6`  `INVPI6`  `INVRD1`  `INVRU1`  `INVSA6`  `INVSI1`  `INVSK6`  `INVSP6`  `INVSV1`  `INVTC6`

`INVTZ1`  `INVTZ4`  `INVTZ6`  `INVVA1`  `INVYD1`  `INVZJ1`  `INVZM6`  `INVZR6`  `INWAL6`  `INWFD6`  `INWFI6`  `INWFT6`

`INWGC4`  `INWRR6`  `INYMA6`  `INYNA6`  `INYNK6`  `INYNL6`  `INYNM6`  `INYNT6`  `INZIP6`

&lt;/details&gt;

## Porting notes

**Behaviour to decide on, not copy blindly.** Saving a GSTIN record recomputes the block flag from the stored value, so a save without a fresh portal code unblocks it ([I-EINV-EWB-468](/kb/rules/i-einv-ewb-4/#i-einv-ewb-468)). The retry after a certificate change double-encrypts OTP and data ([I-EINV-EWB-464](/kb/rules/i-einv-ewb-4/#i-einv-ewb-464)). A queued bulk waybill job gives all documents one combined time allowance ([I-EINV-EWB-489](/kb/rules/i-einv-ewb-4/#i-einv-ewb-489)). Printing or opening a stale waybill log calls the portal and writes the log ([I-EINV-EWB-080](/kb/rules/i-einv-ewb-1/#i-einv-ewb-080), [I-EINV-EWB-284](/kb/rules/i-einv-ewb-3/#i-einv-ewb-284), [I-EINV-EWB-471](/kb/rules/i-einv-ewb-4/#i-einv-ewb-471)).

**Transaction boundaries.** Preserve after-commit scheduling, the intermediate cancellation commit and separate failure-status persistence. An explicit rollback drops work in the current transaction. Do not share that transaction with unrelated changes. Test mode bypasses several commits and rollbacks. A replica should exercise production transaction boundaries separately ([I-EINV-EWB-183](/kb/rules/i-einv-ewb-2/#i-einv-ewb-183), [I-EINV-EWB-184](/kb/rules/i-einv-ewb-2/#i-einv-ewb-184), [I-EINV-EWB-191](/kb/rules/i-einv-ewb-2/#i-einv-ewb-191), [I-EINV-EWB-208](/kb/rules/i-einv-ewb-2/#i-einv-ewb-208), [I-EINV-EWB-260](/kb/rules/i-einv-ewb-3/#i-einv-ewb-260)).

**Concurrency and cost.** The filing cutoff uses a row lock. The turnover upsert and identifier-log upserts perform separate reads and writes. A parallel create can race a uniqueness check. The extension selector does not atomically claim the row. The five-minute probe clears its marker before scanning, so monitor failed runs. Retain batching for address categories, tax replacement, batch expiries and print selection ([I-EINV-EWB-084](/kb/rules/i-einv-ewb-1/#i-einv-ewb-084), [I-EINV-EWB-112](/kb/rules/i-einv-ewb-1/#i-einv-ewb-112), [I-EINV-EWB-120](/kb/rules/i-einv-ewb-1/#i-einv-ewb-120), [I-EINV-EWB-141](/kb/rules/i-einv-ewb-2/#i-einv-ewb-141), [I-EINV-EWB-195](/kb/rules/i-einv-ewb-2/#i-einv-ewb-195), [I-EINV-EWB-210](/kb/rules/i-einv-ewb-2/#i-einv-ewb-210), [I-EINV-EWB-237](/kb/rules/i-einv-ewb-2/#i-einv-ewb-237), [I-EINV-EWB-280](/kb/rules/i-einv-ewb-3/#i-einv-ewb-280), [I-EINV-EWB-292](/kb/rules/i-einv-ewb-3/#i-einv-ewb-292), [I-EINV-EWB-293](/kb/rules/i-einv-ewb-3/#i-einv-ewb-293)).

**Framework contracts.** Loaded documents run hooks that populate timestamps and transient movement fields. Bare database reads can omit these values. Dictionary-style objects can expose missing members as null. A version request is conditional on tracking, framework flags and useful change information. On amendment the original can supply the comparison image. Direct writes, session flags and field read filtering have separate effects. Returning an updated document during a request differs from delivering it after commit ([I-EINV-EWB-081](/kb/rules/i-einv-ewb-1/#i-einv-ewb-081), [I-EINV-EWB-212](/kb/rules/i-einv-ewb-2/#i-einv-ewb-212), [I-EINV-EWB-297](/kb/rules/i-einv-ewb-3/#i-einv-ewb-297), [I-EINV-EWB-298](/kb/rules/i-einv-ewb-3/#i-einv-ewb-298), [I-EINV-EWB-401](/kb/rules/i-einv-ewb-4/#i-einv-ewb-401), [I-EINV-EWB-444](/kb/rules/i-einv-ewb-4/#i-einv-ewb-444)).

**External evidence.** The invoice decoder reads embedded JWT data without verifying the signature. Treat this as a compatibility observation. Separate the decoded comparison from any decision to trust signed data. The integration logger masks a fixed set of keys by location. It does not describe a general recursive secret filter. Keep the dormant PAN network branch disabled and avoid using its completion notice as evidence of verification ([I-EINV-EWB-017](/kb/rules/i-einv-ewb-1/#i-einv-ewb-017), [I-EINV-EWB-420](/kb/rules/i-einv-ewb-4/#i-einv-ewb-420), [I-EINV-EWB-131](/kb/rules/i-einv-ewb-2/#i-einv-ewb-131) through [I-EINV-EWB-136](/kb/rules/i-einv-ewb-2/#i-einv-ewb-136), [I-EINV-EWB-187](/kb/rules/i-einv-ewb-2/#i-einv-ewb-187), [I-EINV-EWB-188](/kb/rules/i-einv-ewb-2/#i-einv-ewb-188)).

## Open questions

1. When a taxpayer call supplies an OTP directly, the header still uses the token read before the challenge. Does the calling workflow always make another authenticated call after login ([I-EINV-EWB-057](/kb/rules/i-einv-ewb-1/#i-einv-ewb-057))?
2. How should a site recover an extension when the nightly attempt clears its scheduling marker but fails the narrower eight-hour window or the portal call ([I-EINV-EWB-280](/kb/rules/i-einv-ewb-3/#i-einv-ewb-280), [I-EINV-EWB-315](/kb/rules/i-einv-ewb-3/#i-einv-ewb-315))?
3. The extension writer supplies `updated_on`, absent from the pinned waybill log schema. Does a site-specific field retain it ([I-EINV-EWB-296](/kb/rules/i-einv-ewb-3/#i-einv-ewb-296), [I-EINV-EWB-394](/kb/rules/i-einv-ewb-4/#i-einv-ewb-394) through [I-EINV-EWB-398](/kb/rules/i-einv-ewb-4/#i-einv-ewb-398))?
4. Which port and currency master revision should be adopted when the pinned allowlists change ([I-EINV-EWB-252](/kb/rules/i-einv-ewb-3/#i-einv-ewb-252))?
5. The client starts with an empty support address and nothing in this application was found to set it ([I-EINV-EWB-014](/kb/rules/i-einv-ewb-1/#i-einv-ewb-014)).
6. For the standard invoice client, does the portal put the distance information in the outer reply, where it is read ([I-EINV-EWB-032](/kb/rules/i-einv-ewb-1/#i-einv-ewb-032))?
7. Is the certificate expiry comparison across certificate and site clocks intended ([I-EINV-EWB-079](/kb/rules/i-einv-ewb-1/#i-einv-ewb-079))? Can printing an Asset Movement log that needs a refresh fail for lack of a company registration ([I-EINV-EWB-080](/kb/rules/i-einv-ewb-1/#i-einv-ewb-080))?
8. What happens when portal cancellation succeeds and the e-Invoice log is missing? The path was traced, not run ([I-EINV-EWB-195](/kb/rules/i-einv-ewb-2/#i-einv-ewb-195)).
9. Should self-invoice e-invoicing be limited to documents from the effective date ([I-EINV-EWB-196](/kb/rules/i-einv-ewb-2/#i-einv-ewb-196)), and should the generation endpoint accept drafts ([I-EINV-EWB-479](/kb/rules/i-einv-ewb-4/#i-einv-ewb-479))?
10. Can the portal return another error classification to a file-detail call ([I-EINV-EWB-062](/kb/rules/i-einv-ewb-1/#i-einv-ewb-062))? The effect of the `in_create` flag is framework behaviour that was not traced ([I-EINV-EWB-370](/kb/rules/i-einv-ewb-3/#i-einv-ewb-370)).

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/i-einv-ewb-1/) | I-EINV-EWB-001 to I-EINV-EWB-129 |
| [Part 2](/kb/rules/i-einv-ewb-2/) | I-EINV-EWB-130 to I-EINV-EWB-249 |
| [Part 3](/kb/rules/i-einv-ewb-3/) | I-EINV-EWB-250 to I-EINV-EWB-371 |
| [Part 4](/kb/rules/i-einv-ewb-4/) | I-EINV-EWB-372 to I-EINV-EWB-490 |
