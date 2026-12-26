---
title: "GSTR-3B, input service distribution, ITC-04, bill of entry and return export"
description: "What the resilient-tech/india-compliance code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 5
pagefind: true
---

:::note[Where this comes from]
Digested from `resilient-tech/india-compliance` at commit `e5fa88154747` (7,260 lines of logic in 28 files). **394 rules**, each citing the code it describes.

Mechanical check: **pass**. Line-by-line re-read: **done**. Independent audit after the re-read: **25 of 30** sampled rules judged fully faithful, 0 high-severity findings; the findings were then corrected. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


## Purpose and scope

This chapter describes India Compliance at `e5fa881547471e1e668e6c1298310ec408e62948` as reviewed on 26 December 2026. It follows an import purchase through customs and a service purchase through allocation of input tax credit (ITC) to another registration. Both can reach the saved GSTR-3B. Separately, ITC-04 describes movements to and from job workers, while the return export workspace downloads and summarizes GSTR-2A and GSTR-2B portal data.

Keep three dates distinct. The posting date controls liability and journal movements. The credit claim month can move inward amounts to another period. A portal log records the availability and filing of government data independently of local voucher submission and report generation ([I-GSTR3B-ISD-057](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-057)–[I-GSTR3B-ISD-059](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-059), [I-GSTR3B-ISD-199](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-199), [I-GSTR3B-ISD-222](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-222), [I-GSTR3B-ISD-236](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-236), [I-GSTR3B-ISD-297](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-297)).

## Entities

| Entity | What it represents | Key data | Relations | Lifecycle flags |
|---|---|---|---|---|
| Bill of Entry | Customs assessment across purchases | Registration, bill number and date, posting date, duty, charges, payable and claim | Purchase lines, customs accounts, reconciliation and payment journals | Submittable, tracked, renameable, amendable, annual BOE series ([I-GSTR3B-ISD-188](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-188)–[I-GSTR3B-ISD-191](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-191)) |
| Bill of Entry Item | One quantity and valuation on the bill | Assessable value, duty, taxable value, rates, GST amounts and eligibility | Purchase Invoice Item by `pi_detail`, Item and tax template | Hash-named child, HSN editable after submission ([I-GSTR3B-ISD-192](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-192)) |
| ISD Distribution Invoice | Credit allocated by an Input Service Distributor (ISD) | Distributor, receiving address, turnovers, eligibility, credit note and provisional account | Purchase, original distribution, source and tax rows | Submittable, tracked, amendable, annual ISDD series ([I-GSTR3B-ISD-190](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-190), [I-GSTR3B-ISD-193](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-193)) |
| ISD Recipient Invoice | Credit accepted by a branch | Reversed address roles, signed amounts, external number or distribution link, claim and matching | Original receipt, source and tax rows, optional distribution | Submittable, tracked, amendable, annual ISDR series ([I-GSTR3B-ISD-190](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-190), [I-GSTR3B-ISD-194](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-194)) |
| ISD Source Item | Origin and branch share of an amount | Original and allocated expense and five tax heads, expense head and dimensions | Both ISD headers, purchase line on distribution | Editable child, bulk entry enabled ([I-GSTR3B-ISD-195](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-195)) |
| ISD Tax Item | Amount to post by account | Account, derived type and amount, dimensions and description | Both ISD headers and Account | Child, required account, read-only tax results ([I-GSTR3B-ISD-196](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-196)) |
| GSTR 3B Report | A saved local return calculation | Company, GSTIN, calendar label and year, purchase filter, JSON and generation status | Reads voucher data and filing log | Named by period and GSTIN, virtual filing state, no submission ([I-GSTR3B-ISD-198](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-198)–[I-GSTR3B-ISD-201](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-201)) |
| GST Return Export | User controls for retrieving supplier and credit statements | Company, GSTIN, return type, month range and summary | GST Return Log, private File and portal adapter | Singleton, no submission or change tracking, defaults to GSTR-2B ([I-GSTR3B-ISD-197](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-197), [I-GSTR3B-ISD-267](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-267)) |

The field reference at the end gives storage types, link targets, defaults and form constraints. Fields with no metadata requirement can still be needed for server validation. For example, a distributor needs a purchase and a report needs a GSTIN ([I-GSTR3B-ISD-106](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-106), [I-GSTR3B-ISD-200](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-200)). The form connections link a bill to its payment journals and inward supply records, and link each ISD invoice to its receipts, credit notes and inward supply records ([I-GSTR3B-ISD-376](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-376)). Copy, read-only and optional-field behaviour of the ISD headers and the saved report is stated by [I-GSTR3B-ISD-377](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-377) and [I-GSTR3B-ISD-378](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-378).

## Lifecycle and states

**Vouchers.** Draft, submitted and cancelled correspond to document statuses 0, 1 and 2. Each voucher has an annual naming series and its own amendment link. The link and series do not carry forward as ordinary copied data. Submission builds entries. Cancellation reverses by type and name. The controllers do not calculate a new allocation for the reversal. Deletion has separate behavior under the ledger deletion setting ([I-GSTR3B-ISD-035](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-035), [I-GSTR3B-ISD-040](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-040)–[I-GSTR3B-ISD-041](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-041), [I-GSTR3B-ISD-087](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-087)–[I-GSTR3B-ISD-089](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-089), [I-GSTR3B-ISD-130](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-130), [I-GSTR3B-ISD-162](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-162), [I-GSTR3B-ISD-190](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-190), [I-GSTR3B-ISD-367](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-367)).

**Access.** On the three vouchers Purchase User has read, report, print and email rights. Auditor can also export. Accounts User adds create, write, submit, cancel, amend and share. Accounts Manager can also delete. Child permissions follow their parents. The saved report grants create, read and write to Accounts User, Accounts Manager and System Manager. The export singleton grants those roles the same rights plus email, export, print and share. Endpoint checks still apply ([I-GSTR3B-ISD-188](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-188), [I-GSTR3B-ISD-197](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-197)–[I-GSTR3B-ISD-198](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-198), [I-GSTR3B-ISD-212](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-212), [I-GSTR3B-ISD-266](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-266)).

**Credit and reconciliation.** Bill validation resets matching to Unreconciled. A receipt does this only as a draft. The claim defaults to the posting month unless outside scope, in which case it clears. A deliberate Deferred claim stays deferred. The browser moves a draft claim with a changed date, offers filed months with a badge and displays the bare period in the input. The server warns on a filed period. On a submitted edit it validates only a changed claim with a prior snapshot. Cancellation clears the inward supply match and its two document links and restores No Action. The receipt also exposes filing information on load ([I-GSTR3B-ISD-008](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-008), [I-GSTR3B-ISD-040](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-040), [I-GSTR3B-ISD-057](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-057)–[I-GSTR3B-ISD-059](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-059), [I-GSTR3B-ISD-160](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-160)–[I-GSTR3B-ISD-162](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-162), [I-GSTR3B-ISD-353](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-353)–[I-GSTR3B-ISD-355](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-355)).

**Report state.** Saving clears previous output and starts In Process. Synchronous construction produces Generated output within the save. Deferred construction finishes as Generated or Failed. Filing is separately read for the closing month and defaults to Not Filed. The browser regenerates on request and listens for completion. A download needs read rights and populated output ([I-GSTR3B-ISD-199](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-199)–[I-GSTR3B-ISD-215](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-215), [I-GSTR3B-ISD-245](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-245)–[I-GSTR3B-ISD-247](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-247)). Stored output is not frozen: every later save clears it and rebuilds it, or queues a rebuild, from the transactions as they then are ([I-GSTR3B-ISD-202](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-202)).

**Portal state.** A month is synchronized when its log contains raw data. A section summary, private workbook and notification are separate derivatives with different lifetimes. An empty section set can coexist with a synchronized month. Exporting and regenerating a local report do not set the filing flag ([I-GSTR3B-ISD-292](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-292)–[I-GSTR3B-ISD-297](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-297), [I-GSTR3B-ISD-199](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-199)).

## Main flows

### Import purchase to customs settlement

1. Search submitted applicable Overseas or SEZ purchases with positive pending quantity. A user can map one submitted purchase or append lines to a draft. The independent fetch query tests applicability and pending quantity and relies on validation for submission. It keeps existing identified rows and copies the full taxable value even for partial quantities ([I-GSTR3B-ISD-025](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-025)–[I-GSTR3B-ISD-029](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-029), [I-GSTR3B-ISD-053](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-053)). Fetching lines only changes the draft held by the request. Nothing is saved and no pending quantity is consumed until the bill is saved and submitted ([I-GSTR3B-ISD-380](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-380)). The search applies the caller's filters, but its own status, category, applicability and pending-quantity conditions win ([I-GSTR3B-ISD-381](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-381)).
2. Assign missing row identifiers, take missing company accounts and seed a missing input IGST charge from a purchase template rate or zero. Validate item templates against the current taxable values before refreshing the base. Update rates, totals, classifications, eligibility, valuation and claim ([I-GSTR3B-ISD-003](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-003)–[I-GSTR3B-ISD-008](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-008), [I-GSTR3B-ISD-022](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-022)–[I-GSTR3B-ISD-024](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-024), [I-GSTR3B-ISD-034](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-034), [I-GSTR3B-ISD-344](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-344)–[I-GSTR3B-ISD-350](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-350)).
3. Before submission check each quantity against its linked pending amount. Post and recalculate pending quantities from all submitted bill rows. Cancellation reruns the aggregate after reversal. The submitted load response derives outstanding from submitted payment journals for this exact bill and payable account ([I-GSTR3B-ISD-001](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-001)–[I-GSTR3B-ISD-002](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-002), [I-GSTR3B-ISD-030](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-030)–[I-GSTR3B-ISD-031](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-031), [I-GSTR3B-ISD-035](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-035), [I-GSTR3B-ISD-040](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-040)). Two rows of one bill that point at the same purchase line are each compared with the full pending quantity, so together they can exceed it ([I-GSTR3B-ISD-030](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-030)).
4. Payment mapping prepares a Bank Entry dated today for the outstanding balance. The form offers it only for positive submitted balances. Landed cost mapping prepares a manual Landed Cost Voucher and adds stock references and duty. If the invoice updates stock use invoice rows. Otherwise the first selected row determines whether to use linked receipts at full duty or apportion to later receipts ([I-GSTR3B-ISD-042](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-042)–[I-GSTR3B-ISD-050](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-050)).
5. Warn on a duty mismatch and continue. Each matching movement receives the full nonzero valuation addition of its bill item. The proposed payment and landed cost documents still need their own saves and submissions ([I-GSTR3B-ISD-042](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-042), [I-GSTR3B-ISD-046](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-046)–[I-GSTR3B-ISD-048](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-048)). Landed cost loads every stock and fixed asset line of each referenced document. A loaded line with no duty on this bill makes preparation fail, and duty billed on items that are neither stock nor fixed assets is left out, which raises the warning ([I-GSTR3B-ISD-047](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-047)).

### Purchase to branch credit

1. Choose a submitted applicable purchase. Separate eligible and ineligible purchase items, retaining the original five components, base net expense, dimensions and purchase detail. The form resolves the company and party accounts, distributor and recipient addresses and previous fiscal year turnover ([I-GSTR3B-ISD-104](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-104)–[I-GSTR3B-ISD-118](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-118), [I-GSTR3B-ISD-172](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-172)–[I-GSTR3B-ISD-177](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-177), [I-GSTR3B-ISD-182](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-182)).
2. In bulk creation, drop zero turnovers, require a positive total and attempt a draft per branch per nonempty eligibility group, eligible first. Use one savepoint per insert. Return successful names and unique failed addresses. A retained branch can receive a turnover update even after draft failure ([I-GSTR3B-ISD-120](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-120)–[I-GSTR3B-ISD-125](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-125), [I-GSTR3B-ISD-183](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-183)–[I-GSTR3B-ISD-186](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-186)). Rows with negative turnover pass the server filter. A purchase return produces credit notes with no original linked. The bulk dialog is offered only on an eligible submitted purchase that is less than fully distributed ([I-GSTR3B-ISD-121](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-121)–[I-GSTR3B-ISD-122](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-122), [I-GSTR3B-ISD-373](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-373)). Its initial grid always holds the company's own branches, even in against-party mode, and a row's address can be picked individually ([I-GSTR3B-ISD-374](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-374), [I-GSTR3B-ISD-394](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-394)).
3. For each distribution, validate ownership and registrations, turnover, purchase, original credit note link and source values. Recompute signed allocation, validate accounts, build tax rows and enforce cumulative limits. Previously submitted distributions normally count within the same eligibility class ([I-GSTR3B-ISD-126](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-126)–[I-GSTR3B-ISD-127](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-127), [I-GSTR3B-ISD-132](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-132)–[I-GSTR3B-ISD-151](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-151)).
4. Submission posts, updates the purchase percentage across both eligibility groups and queues turnover. With automatic receipts enabled and party mode off it also inserts and submits the mapped receipt. Cancellation removes the distribution from the progress computation ([I-GSTR3B-ISD-128](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-128)–[I-GSTR3B-ISD-131](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-131)). Cancellation does not restore the turnover figure that submission stored ([I-GSTR3B-ISD-128](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-128), [I-GSTR3B-ISD-130](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-130)).
5. Receipt mapping swaps the addresses, carries the source date, clears tax rows and omits purchase detail links. In party mode switch to the represented company, resolve a reverse party and replace cost centers, expense defaults and projects. A linked credit note looks for the submitted receipt of its original distribution ([I-GSTR3B-ISD-152](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-152)–[I-GSTR3B-ISD-158](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-158)).
6. A manual receipt instead identifies the external document. Validate signs, identity and linked components before refreshing taxes and the claim. Submit the recipient's own ledger batch. An ordinary distribution can also be mapped to a new unsaved credit note referencing the original ([I-GSTR3B-ISD-159](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-159)–[I-GSTR3B-ISD-171](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-171), [I-GSTR3B-ISD-181](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-181), [I-GSTR3B-ISD-187](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-187)).

### Return preparation and delivery

1. Select a company registration and a month or quarter. Generate GSTR-3B from local transactions. Keep the purchase filter separate from the forced posting-date filter for outward liability. Download the saved output as JSON, spreadsheet or PDF ([I-GSTR3B-ISD-202](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-202)–[I-GSTR3B-ISD-215](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-215), [I-GSTR3B-ISD-222](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-222), [I-GSTR3B-ISD-236](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-236)).
2. For job work, pass movement filters to the ITC-04 export, which computes a filing period, groups dispatches and receipts and returns JSON plus an invalid-data indicator ([I-GSTR3B-ISD-248](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-248)–[I-GSTR3B-ISD-265](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-265)).
3. For portal statements, clip the range to available months, consult sync status, authenticate and fetch the selected months. Refresh summaries from stored data, select grouping and request an export. Missing months trigger a warning, and the browser can proceed if at least one month is synchronized ([I-GSTR3B-ISD-266](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-266)–[I-GSTR3B-ISD-281](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-281), [I-GSTR3B-ISD-328](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-328)–[I-GSTR3B-ISD-336](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-336)).
4. Reuse a fresh private file or wait for a build result. The download re-resolves the request and rechecks access and freshness. A stale result requires another export request ([I-GSTR3B-ISD-282](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-282)–[I-GSTR3B-ISD-288](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-288)).

## Calculations

### Customs

- Per row, taxable value equals assessable value plus customs duty. Quantity does not scale that sum. Charge rates come from account-specific template rows or the charge rate. Templates are checked against the date and the taxable value the row held before this recalculation; a template outside the candidate set is replaced by the highest ranked candidate ([I-GSTR3B-ISD-005](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-005), [I-GSTR3B-ISD-344](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-344)). An Actual row keeps its amount and manual item rates. Other amounts sum rate times quantity for a quantity charge or rate times taxable value divided by 100 for a percentage charge. Eligible calculated accounts round to whole units, ties to even ([I-GSTR3B-ISD-004](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-004)–[I-GSTR3B-ISD-007](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-007), [I-GSTR3B-ISD-344](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-344)–[I-GSTR3B-ISD-345](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-345)).
- Running totals include the taxable base plus charges so far. Payable includes only duty and charges. To allocate ordinary tax to items, compute the difference between successive rounded cumulative amounts by component. Apply final residuals to the last item with a nonzero allocation. The validator recomputes the individual amounts afterward ([I-GSTR3B-ISD-003](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-003), [I-GSTR3B-ISD-349](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-349)–[I-GSTR3B-ISD-350](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-350)).
- Pending quantity equals purchase quantity less submitted bill quantities. There is no floor. Outstanding is the greater of zero and the rounded difference between rounded payable and submitted net debits in account currency. Both roundings use payable precision. Credits reduce the paid amount ([I-GSTR3B-ISD-002](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-002), [I-GSTR3B-ISD-031](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-031)).
- For later receipts, multiply duty by receipt quantity divided by the purchase line quantity. For ineligible perpetual stock or assets, the valuation addition is the sum of absolute GST components, negated on returns. It is a whole amount for the line. A split receipt may therefore repeat the valuation addition ([I-GSTR3B-ISD-034](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-034), [I-GSTR3B-ISD-045](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-045), [I-GSTR3B-ISD-048](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-048)). Items count as stock here only under perpetual inventory ([I-GSTR3B-ISD-034](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-034), [I-GSTR3B-ISD-039](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-039)).
- The browser previews customs rows itself and applies no precision rounding apart from whole-number rounding on round-off accounts. A zero item rate falls back to the row rate, and editing only a quantity does not recompute the row ([I-GSTR3B-ISD-370](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-370)–[I-GSTR3B-ISD-371](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-371)). The server result on save is authoritative.

### Distribution and receipt

Use the tax child's amount precision for ledger values and the source child's distributed IGST precision for tax allocation. Expense allocation uses its own field precision. The displayed percentage rounds 100 times branch turnover divided by total turnover. The allocation factor is the unrounded quotient, negated for credit notes ([I-GSTR3B-ISD-060](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-060), [I-GSTR3B-ISD-072](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-072)).

1. Multiply each absolute original component separately by the signed factor, then round. Overseas and SEZ recipients always use interstate treatment. Otherwise the server compares full places of supply. Interstate credit combines rounded IGST, CGST and SGST into IGST and clears both local components. Each cess retains its identity. Local allocations keep all original heads. Expense sharing uses the same signed factor on absolute original expense or sets the share to zero ([I-GSTR3B-ISD-101](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-101)–[I-GSTR3B-ISD-103](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-103)).
2. Distributor tax accounts follow the original components multiplied by the share. Recipient accounts follow the received components. Header tax sums transferred components. Expense is separately rounded. The virtual total adds both headers and the provisional amount rounds their sum at tax precision. A recipient without a registration or with an Unregistered address clears the tax table but still computes the headers ([I-GSTR3B-ISD-078](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-078)–[I-GSTR3B-ISD-086](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-086)).
3. For an ordinary limit check, add previous submitted usage in the eligibility group to this distribution. For a linked reversal use only this note against the original header limits. For credit and enabled expense separately, round the positive part of the difference of absolute usage and absolute limit, and reverse its sign for a note. Above 0.5 in absolute value refuse the distribution. For smaller nonzero differences including exactly 0.5, reduce the allocations and recalculate ([I-GSTR3B-ISD-145](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-145)–[I-GSTR3B-ISD-148](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-148)).
4. Each cess gives up its rounded proportional share. Remaining tax excess goes to the converted integrated head or both local heads, and independently to original local heads when original central tax exists or to original integrated tax otherwise. Round equal head cuts. Within a field weight each contributing row by its absolute amount divided by the absolute signed sum. Give the last contributing row the remainder. A zero signed sum prevents a cut ([I-GSTR3B-ISD-149](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-149)–[I-GSTR3B-ISD-151](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-151)). A linked credit note is limited only by the original's header totals, while an unlinked note is netted with earlier allocations ([I-GSTR3B-ISD-146](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-146)). After a cut the tax rows are rebuilt, and a head cut to zero while its row still holds an amount is refused ([I-GSTR3B-ISD-084](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-084), [I-GSTR3B-ISD-148](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-148)). Duplicate tax rows of one type each receive the full head amount ([I-GSTR3B-ISD-388](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-388)).
5. Purchase progress uses submitted net distributed credit across eligibility groups over total purchase tax. The zero-denominator fallback is 100%. A displayed 100% with unequal raw totals loses one unit of the last displayed place. The browser's available-credit panel instead shows zero percent on a zero base ([I-GSTR3B-ISD-119](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-119), [I-GSTR3B-ISD-131](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-131), [I-GSTR3B-ISD-186](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-186)). Stored turnover belongs to the year before a date, and that date is the distribution posting date on autofill and submission but the purchase posting date in bulk creation ([I-GSTR3B-ISD-390](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-390)).

Browser previews can differ. For ordinary interstate determination the browser needs both locations. It rounds the combined interstate base after multiplying, and takes its provisional preview from tax rows plus expense. Save uses the server order above ([I-GSTR3B-ISD-178](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-178)–[I-GSTR3B-ISD-180](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-180)).

### Number conversion

Where a rule uses framework numeric conversion, strip commas from strings and treat missing or unparseable numbers as zero. Without precision keep the floating value. At a specified precision choose the requested method, the system setting or legacy banker's rounding. The legacy method breaks fractional-precision ties toward positive infinity, while at whole units it uses even ties. The current banker's and commercial algorithms have distinct binary correction thresholds. Preserve the pre-rounds, signs and exact-decimal fallback in [I-GSTR3B-ISD-360](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-360)–[I-GSTR3B-ISD-363](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-363). Native whole-unit rounding of configured customs charges is separate ([I-GSTR3B-ISD-345](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-345)).

## Ledger postings

Each row describes the normal positive movement. The provisional account is the clearing account selected for the invoice. In party mode its ledger rows also identify the party. All monetary voucher fields use company currency where indicated in the field reference. Bill accounts must be INR. ISD uses the tax precision, skips rounded zero entries and supplies equal account and company amounts ([I-GSTR3B-ISD-032](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-032), [I-GSTR3B-ISD-086](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-086), [I-GSTR3B-ISD-090](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-090), [I-GSTR3B-ISD-364](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-364)).

| Event | Debit | Credit | Amount and later treatment | Rules |
|---|---|---|---|---|
| Customs submission | Customs expense per item and each charge account | Customs payable | Duty per row plus signed charges, with a single payable total | [I-GSTR3B-ISD-035](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-035)–[I-GSTR3B-ISD-038](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-038) |
| Ineligible import GST | GST expense | Input GST by head | Absolute ineligible tax. For a nonstock nonasset item with expense account, also debit that expense and credit GST expense. Returns swap sides | [I-GSTR3B-ISD-034](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-034), [I-GSTR3B-ISD-039](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-039) |
| Proposed payment | Customs payable referencing the bill | Company bank or fallback cash | Remaining balance in account currency. Mapping alone makes no ledger entry | [I-GSTR3B-ISD-042](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-042) |
| Distributor credit | Provisional | Input tax accounts | One offset for the sum of rounded tax rows. Account heads reflect the source | [I-GSTR3B-ISD-089](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-089)–[I-GSTR3B-ISD-093](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-093) |
| Registered receipt | Input tax accounts | Provisional | Received components with one combined offset | [I-GSTR3B-ISD-078](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-078), [I-GSTR3B-ISD-093](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-093) |
| Unregistered receipt | Company GST expense | Provisional | Entire header tax even when expense sharing is off | [I-GSTR3B-ISD-080](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-080), [I-GSTR3B-ISD-091](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-091)–[I-GSTR3B-ISD-092](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-092) |
| Shared expense | Provisional on distribution, row expense on receipt | Row expense on distribution, provisional on receipt | Separate pair per source, with header dimensions on the provisional side | [I-GSTR3B-ISD-094](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-094) |
| Ineligible credit without shared expense | Tax accounts on distribution, provisional on receipt | Provisional on distribution, tax accounts on receipt | Per-row reversal. For interstate distribution of local tax, restore central as rounded half and state as the rounded remainder | [I-GSTR3B-ISD-095](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-095)–[I-GSTR3B-ISD-096](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-096) |
| Ineligible credit with shared expense | Tax accounts on distribution, expense head on receipt | Expense head on distribution, tax accounts on receipt | Route through equal opposite GST expense movements on each row | [I-GSTR3B-ISD-095](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-095)–[I-GSTR3B-ISD-097](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-097) |
| Cancellation | Originally credited accounts | Originally debited accounts | Reverse both ledgers through voucher identity. Immutable history uses active reversals today, otherwise both sides are marked cancelled on the original date | [I-GSTR3B-ISD-040](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-040), [I-GSTR3B-ISD-087](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-087), [I-GSTR3B-ISD-367](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-367) |

The ledger allocates cost centers and merges similar customs entries, dropping rows that round to zero on both sides. ISD prevents merging. Negative signed movements change sides independently in company, account and transaction currencies. One surviving general ledger row is an error. The framework invokes payment ledger processing before saving the general ledger batch ([I-GSTR3B-ISD-365](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-365)–[I-GSTR3B-ISD-366](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-366)). Saving first balances the batch, possibly with a round-off row, and applies the freeze and closing checks ([I-GSTR3B-ISD-395](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-395)). Deletion of linked rows is separately gated. The bill deletes matching general ledger entries only. ISD first removes repost and unreconcile references and, when enabled, deletes both general and payment entries ([I-GSTR3B-ISD-041](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-041), [I-GSTR3B-ISD-088](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-088)).

## Validations by document

| Document | Checks and result |
|---|---|
| Bill of Entry | Returned purchases must be submitted, applicable, same company and GSTIN. A row needs a detail in the pooled set of named purchases. It need not be matched again to its own header in this check. At submission each row may equal but cannot exceed its pending quantity ([I-GSTR3B-ISD-009](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-009)–[I-GSTR3B-ISD-014](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-014), [I-GSTR3B-ISD-030](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-030)). |
| Bill of Entry charges | Company leaf accounts always apply. Require configured input IGST and an IGST row, even at zero. Nonzero GST must use input IGST or either cess. Quantity basis belongs to specific cess, which accepts quantity or Actual. Manual GST needs item rates. Both the manual total check and final item component check tolerate absolute differences up to 1 ([I-GSTR3B-ISD-015](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-015)–[I-GSTR3B-ISD-021](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-021), [I-GSTR3B-ISD-350](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-350)). |
| ISD headers | Check enabled owner-linked addresses. The distributor must be classified as an ISD and the receiving side must not be. Populated GSTINs must differ and have identical characters at positions 3 through 12. Check status when enabled. Use company leaf accounts, require balance sheet receivable for a customer and payable for a supplier, and require source expense heads when sharing expense ([I-GSTR3B-ISD-061](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-061)–[I-GSTR3B-ISD-069](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-069), [I-GSTR3B-ISD-073](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-073)–[I-GSTR3B-ISD-077](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-077), [I-GSTR3B-ISD-351](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-351)–[I-GSTR3B-ISD-352](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-352)). |
| ISD tax rows | Existing accounts must belong to the input set even before clearing unregistered taxes. Require configured accounts for nonzero heads on the regular path. Reject an entered nonzero amount for a calculated zero, replace amounts and drop zeros. Interstate receipts cannot retain local components ([I-GSTR3B-ISD-079](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-079)–[I-GSTR3B-ISD-085](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-085)). |
| ISD Distribution Invoice | Require positive total and branch turnover with branch no higher than total. Use the same rounded denominator as a prior submitted allocation with a populated total. The purchase must be submitted, applicable, unrestricted by place, same company and distributor GSTIN and no later than distribution. Returns require a credit note. A different month and invalid GST numbering warn without blocking ([I-GSTR3B-ISD-070](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-070)–[I-GSTR3B-ISD-071](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-071), [I-GSTR3B-ISD-106](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-106)–[I-GSTR3B-ISD-109](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-109), [I-GSTR3B-ISD-127](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-127), [I-GSTR3B-ISD-132](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-132)–[I-GSTR3B-ISD-137](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-137)). Deletion is refused while cancelled repost entries refer to either ISD voucher ([I-GSTR3B-ISD-391](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-391)). |
| ISD Source Item | Within the purchase, eligibility and supplied item codes, check detail membership, duplicates, missing loaded rows and original tax and expense accuracy in that order. Omission of an entire code can escape that query. Component discrepancies are reported together ([I-GSTR3B-ISD-099](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-099)–[I-GSTR3B-ISD-100](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-100), [I-GSTR3B-ISD-142](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-142)–[I-GSTR3B-ISD-144](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-144)). |
| Credit notes | A link requires a credit note and a different submitted ordinary original of the same type with matching registration pair. Distribution also requires the same purchase. A different draft or submitted note already referencing the original blocks another ([I-GSTR3B-ISD-098](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-098), [I-GSTR3B-ISD-138](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-138)–[I-GSTR3B-ISD-141](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-141)). |
| ISD Recipient Invoice | Check every transferred tax and expense for the correct sign. Manual identity combines distributor GSTIN, external number, credit flag and eligibility among noncancelled documents. Linked receipts require a submitted distribution with inverted registrations and matching credit flag. A rounded tax head is rejected when its floating-point difference compares above 0.01, so many one-paisa differences fail. Expense is outside this comparison. Mapping rejects even a draft duplicate, while linked validation rejects a competing submitted receipt ([I-GSTR3B-ISD-157](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-157), [I-GSTR3B-ISD-164](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-164)–[I-GSTR3B-ISD-171](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-171)). |
| GSTR 3B Report | Require company GSTIN. New reports must have a unique registration, period label and year independent of company, filter and prior result. Unpopulated output blocks downloads ([I-GSTR3B-ISD-200](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-200)–[I-GSTR3B-ISD-201](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-201), [I-GSTR3B-ISD-212](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-212)). |
| GST Return Export | Enforce export permission, registration ownership and company access as applicable. Reject an unsupported type or an empty clipped range. Export without any renderable data fails. A missing fresh private file cannot be downloaded ([I-GSTR3B-ISD-266](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-266)–[I-GSTR3B-ISD-269](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-269), [I-GSTR3B-ISD-283](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-283), [I-GSTR3B-ISD-287](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-287)). |
| ITC-04 export | Require export permission for GST Job Work Stock Movement and a supported period. A missing original challan removes the incoming row and sets an invalid-data flag for the result ([I-GSTR3B-ISD-255](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-255)–[I-GSTR3B-ISD-259](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-259)). An original challan number with no date aborts the whole export ([I-GSTR3B-ISD-389](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-389)). The export applies none of the report screen's category, date presence or date order checks and checks no company access ([I-GSTR3B-ISD-248](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-248), [I-GSTR3B-ISD-255](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-255)). |

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| GST Settings `gst_accounts` | Resolve first company and type row for account lookup. Reverse classification across all companies lets the last account assignment win | [I-GSTR3B-ISD-015](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-015), [I-GSTR3B-ISD-081](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-081), [I-GSTR3B-ISD-346](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-346)–[I-GSTR3B-ISD-347](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-347) |
| GST Settings `round_off_gst_values` | Expand whole-unit rounding to company GST accounts for Indian transactions without a nonunit nonzero conversion rate | [I-GSTR3B-ISD-345](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-345) |
| GST Settings `distribute_expense_with_isd_credit` | Enable expense heads, allocation, limits, visibility and the expense route for reversals | [I-GSTR3B-ISD-077](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-077), [I-GSTR3B-ISD-083](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-083), [I-GSTR3B-ISD-094](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-094)–[I-GSTR3B-ISD-097](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-097), [I-GSTR3B-ISD-103](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-103), [I-GSTR3B-ISD-146](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-146), [I-GSTR3B-ISD-154](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-154), [I-GSTR3B-ISD-172](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-172) |
| GST Settings `auto_create_isd_recipient_invoice` | Insert and submit a receipt for a submitted distribution outside party mode | [I-GSTR3B-ISD-129](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-129) |
| GST Settings `validate_gstin_status`, `gstin_status_refresh_interval` and `sandbox_mode` | Enable date and status checks, set maximum cache age and suppress remote refresh in sandbox | [I-GSTR3B-ISD-066](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-066), [I-GSTR3B-ISD-351](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-351)–[I-GSTR3B-ISD-352](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-352) |
| GST Settings `enable_api` and `api_secret` or site `ic_api_secret` | Control API availability. Browser checks the corresponding boot flag for a site secret | [I-GSTR3B-ISD-351](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-351), [I-GSTR3B-ISD-331](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-331) |
| GST Settings `gst_uom_map` | Prefer mapped units before standard codes and descriptions in inward reporting | [I-GSTR3B-ISD-234](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-234) |
| Company `default_customs_expense_account` and `default_customs_payable_account` | Fill missing bill accounts. The form refreshes them on company change | [I-GSTR3B-ISD-023](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-023), [I-GSTR3B-ISD-052](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-052) |
| Company `default_bank_account` and `default_cash_account` | Select payment credit account, bank first | [I-GSTR3B-ISD-042](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-042) |
| Company `cost_center`, `default_expense_account` and `default_isd_provisional_account` | Supply dimensions, shared expense account and internal clearing fallback | [I-GSTR3B-ISD-037](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-037), [I-GSTR3B-ISD-073](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-073), [I-GSTR3B-ISD-086](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-086), [I-GSTR3B-ISD-154](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-154), [I-GSTR3B-ISD-173](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-173) |
| Company `enable_perpetual_inventory` and `default_gst_expense_account` | Determine stock valuation and expense routing for blocked tax or an unregistered recipient | [I-GSTR3B-ISD-034](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-034), [I-GSTR3B-ISD-039](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-039), [I-GSTR3B-ISD-048](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-048), [I-GSTR3B-ISD-091](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-091)–[I-GSTR3B-ISD-092](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-092) |
| Accounts Settings `delete_linked_ledger_entries`, `enable_immutable_ledger` and `use_legacy_budget_controller` | Control physical deletion, reversal date and flags, and initial budget validation respectively | [I-GSTR3B-ISD-041](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-041), [I-GSTR3B-ISD-088](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-088), [I-GSTR3B-ISD-365](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-365), [I-GSTR3B-ISD-367](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-367) |
| System Settings `rounding_method` and default `float_precision` | Choose numeric tie behavior and fallback item tax precision | [I-GSTR3B-ISD-349](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-349), [I-GSTR3B-ISD-360](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-360)–[I-GSTR3B-ISD-363](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-363) |
| GSTR 3B Report `filter_by` and `enqueue_report` | Select credit month versus posting date for supported inward sources and immediate versus queued generation | [I-GSTR3B-ISD-202](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-202)–[I-GSTR3B-ISD-203](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-203), [I-GSTR3B-ISD-222](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-222), [I-GSTR3B-ISD-236](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-236) |

## Scheduled and background work

The package's daily cron entry at 03:00 permanently sweeps tagged GST Return Log attachments older than one day. Sync also invokes deletion with a nonempty log list regardless of age. An empty list selects the age sweep. The cleanup bypasses permissions and does not limit itself to private files ([I-GSTR3B-ISD-288](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-288)). The other hook registrations expose the voucher headers and children for dimensions and the headers for audit tracking. Voucher lifecycle methods execute through their document controllers ([I-GSTR3B-ISD-189](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-189)).

| Trigger | Execution and result | Rules |
|---|---|---|
| ISD registration validation | If a remote refresh is eligible and due, enqueue after commit on the short queue by registration, date and hour. Otherwise check cached status synchronously | [I-GSTR3B-ISD-351](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-351)–[I-GSTR3B-ISD-352](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-352) |
| Distribution submission or bulk creation | After commit upsert prior fiscal year turnover by company, state and inclusive date overlap. Submission uses the distribution date. Bulk uses the purchase date. A supplied GSTIN sets the state from its prefix. Write failures are logged | [I-GSTR3B-ISD-124](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-124)–[I-GSTR3B-ISD-125](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-125), [I-GSTR3B-ISD-128](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-128) |
| Saved report update with queue enabled | Deduplicate by report name on the long queue after commit. Commit output and Generated together, then notify. On error roll back, commit Failed separately, notify and propagate. Tests run immediately without explicit transaction boundaries | [I-GSTR3B-ISD-203](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-203)–[I-GSTR3B-ISD-205](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-205) |
| Portal sync | Authenticate before queueing. Cache authentication for 900 seconds. Use the long queue after commit with an 1800 second timeout. Update progress, queue token records and month logs. Clear exports and rebuild month summaries. Notify on failure and propagate | [I-GSTR3B-ISD-270](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-270)–[I-GSTR3B-ISD-277](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-277) |
| Workbook build | Long queue with a 1500 second timeout, deduplicated by request filename. Recheck freshness in the worker. Publish the result for the requesting user after commit, with an additional notification link if elapsed time exceeds 60 seconds | [I-GSTR3B-ISD-278](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-278)–[I-GSTR3B-ISD-282](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-282) |

## Callable methods

The names below are qualified within their controller or utility. The rule trigger records the full dotted path. Mapping returns a proposed document unless a flow explicitly saves it.

| Method | Purpose and access | Rules |
|---|---|---|
| `BillofEntry.get_items_from_purchase_invoice` | Append pending rows to a draft with bill write and purchase read rights | [I-GSTR3B-ISD-025](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-025)–[I-GSTR3B-ISD-027](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-027) |
| `fetch_pending_boe_invoices` | Search permitted pending imports with filters and pagination | [I-GSTR3B-ISD-028](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-028) |
| `make_bill_of_entry` | Map a submitted Overseas or SEZ purchase with positive pending lines | [I-GSTR3B-ISD-029](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-029) |
| `make_journal_entry_for_payment` | Map a submitted bill to a payment journal | [I-GSTR3B-ISD-042](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-042) |
| `make_landed_cost_voucher` | Map a bill and its stock movements to manual landed cost | [I-GSTR3B-ISD-043](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-043)–[I-GSTR3B-ISD-048](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-048) |
| `get_source_items_from_purchase_invoice` | Read purchase items with an optional eligibility filter | [I-GSTR3B-ISD-104](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-104)–[I-GSTR3B-ISD-105](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-105) |
| `get_isd_place_of_supply` | Return the state code and name with address read permission | [I-GSTR3B-ISD-110](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-110) |
| `get_input_gst_accounts` | Read company input accounts after company permission check | [I-GSTR3B-ISD-111](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-111), [I-GSTR3B-ISD-346](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-346) |
| `get_isd_autofill_values` | Check supported invoice type and access, then resolve downstream party, address, account and turnover defaults | [I-GSTR3B-ISD-112](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-112)–[I-GSTR3B-ISD-116](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-116) |
| `get_distribution_addresses` | Read party branches and previous year turnovers with party, address and turnover read checks; the company whose turnover is joined is not itself checked | [I-GSTR3B-ISD-117](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-117)–[I-GSTR3B-ISD-118](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-118) |
| `get_purchase_invoice_distribution_summary` | Read original, distributed and remaining purchase credit | [I-GSTR3B-ISD-119](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-119) |
| `bulk_create_isd_distribution_invoices` | Create branch drafts with purchase read, distribution create and turnover create rights | [I-GSTR3B-ISD-120](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-120)–[I-GSTR3B-ISD-125](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-125) |
| `create_isd_recipient_invoice` | Map a readable submitted distribution with recipient creation rights and duplicate protection | [I-GSTR3B-ISD-152](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-152)–[I-GSTR3B-ISD-158](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-158) |
| `create_credit_note` | Map a readable ordinary submitted distribution with distribution creation rights | [I-GSTR3B-ISD-159](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-159) |
| `make_json` | Deliver stored GSTR-3B data after checking read access and output | [I-GSTR3B-ISD-212](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-212)–[I-GSTR3B-ISD-213](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-213) |
| `download_gstr3b_as_excel` | Render readable saved output in the utility template | [I-GSTR3B-ISD-212](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-212), [I-GSTR3B-ISD-214](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-214), [I-GSTR3B-ISD-216](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-216)–[I-GSTR3B-ISD-221](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-221) |
| `download_gstr3b_as_pdf` | Print the readable report without letterhead | [I-GSTR3B-ISD-212](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-212), [I-GSTR3B-ISD-215](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-215) |
| `download_itc_04_json` | Convert filtered job-work data with movement report export rights | [I-GSTR3B-ISD-255](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-255)–[I-GSTR3B-ISD-265](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-265), [I-GSTR3B-ISD-392](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-392) |
| `GSTReturnExport.get_period_bounds` | Return first and latest available month starts with export rights and no registration check | [I-GSTR3B-ISD-268](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-268), [I-GSTR3B-ISD-382](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-382) |
| `GSTReturnExport.sync_return_data` | Check registration and export rights, filter months and start authenticated portal retrieval | [I-GSTR3B-ISD-266](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-266)–[I-GSTR3B-ISD-271](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-271) |
| `GSTReturnExport.get_summary` | Aggregate permitted month summaries and credit cards; may build and write a missing month summary | [I-GSTR3B-ISD-272](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-272), [I-GSTR3B-ISD-289](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-289)–[I-GSTR3B-ISD-300](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-300), [I-GSTR3B-ISD-383](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-383) |
| `GSTReturnExport.get_sync_status` | Read month storage and modification times; no portal call and no write | [I-GSTR3B-ISD-273](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-273), [I-GSTR3B-ISD-297](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-297), [I-GSTR3B-ISD-384](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-384) |
| `export_file` | Authorize a build request, reuse a fresh result or enqueue generation | [I-GSTR3B-ISD-278](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-278)–[I-GSTR3B-ISD-286](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-286) |
| `download_export_file` | Reauthorize and locate the fresh file by request, log access and stream it; not restricted to POST, and the period range is clipped again when opened | [I-GSTR3B-ISD-266](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-266), [I-GSTR3B-ISD-287](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-287), [I-GSTR3B-ISD-385](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-385) |

## India-specific behaviour

A registration identifies the tax location within a company. ISD uses the PAN portion to establish common identity across distinct GSTINs. Address ownership and distributor category still matter when the companies are represented by internal customers or suppliers. The browser excludes ISD registrations from the customs and local return pickers but includes them on portal export. A populated company default absent from the eligible address results is prepended when allowed ([I-GSTR3B-ISD-062](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-062)–[I-GSTR3B-ISD-069](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-069), [I-GSTR3B-ISD-113](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-113)–[I-GSTR3B-ISD-115](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-115), [I-GSTR3B-ISD-356](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-356)).

An enabled cached status check requires a known registration date, permits transactions on that date and forbids use from the cancellation date inclusive. A missing cached record or document date bypasses this test. A cancelled record without a cancellation date is compared with today ([I-GSTR3B-ISD-352](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-352)). An eligible remote refresh takes place after commit. The browser claim list spans from the earlier of April fiscal start and three months before posting through the earlier of current month end and November of the fiscal ending year. Filed choices remain visible. This picker window differs from server format validation ([I-GSTR3B-ISD-058](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-058), [I-GSTR3B-ISD-351](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-351)–[I-GSTR3B-ISD-354](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-354)).

## Reports

### GSTR-3B liability, available credit and inward values

The report answers how much value, tax, net credit and additional disclosure belong to one company GSTIN and one calendar month or quarter. Start with the first day of the first month, end on the last day of the final month and encode the closing month followed by year. A fresh template receives grouped outward data then grouped inward data. Round numeric members recursively to two decimals before storing JSON ([I-GSTR3B-ISD-206](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-206)–[I-GSTR3B-ISD-211](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-211), [I-GSTR3B-ISD-368](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-368)–[I-GSTR3B-ISD-369](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-369)).

| Output | Population and computation | Rules |
|---|---|---|
| Supply value, IGST, CGST, SGST and cess | Use submitted in-scope sales by posting date. Classify nil or exempt first, then non-GST, operator with reverse charge, zero-rated and remaining taxable. Clear tax on reverse-charge sales. Add reverse-charge purchases and signed payment movements. Taxable and inward reverse charge carry all tax columns, zero-rated carries IGST and cess, remaining groups carry value only | [I-GSTR3B-ISD-208](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-208), [I-GSTR3B-ISD-236](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-236)–[I-GSTR3B-ISD-239](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-239) |
| Advance and adjustment liability | Use noncancelled output-account movements. Positive credits give advances, positive debits adjustments. Separate configured cess. Subtract included tax from base paid on advances. Negate allocated amount times source rate for Receive or target rate otherwise on adjustments. Split signed tax into two independently rounded local halves for matching place and company prefixes, otherwise use IGST. Rate is tax as a percentage of the original base or zero | [I-GSTR3B-ISD-241](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-241)–[I-GSTR3B-ISD-243](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-243) |
| Interstate disclosure | Only taxable sales for unregistered, composition or UIN customers with positive integrated tax and rate set the flag. Grouping by voucher and classification keeps the first flag. Accumulate value and nonzero IGST by category and full place, then output the state prefix | [I-GSTR3B-ISD-209](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-209), [I-GSTR3B-ISD-240](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-240), [I-GSTR3B-ISD-244](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-244) |
| Available, reversed and net credit | Use submitted purchase, customs and receipt rows by claim month unless posting date chosen. Journals always use posting date. Combine both cess heads. Per tax column add goods imports, service imports, reverse charge, ISD and other available credit, then subtract statutory and other reversals. Reclaim and restricted disclosures have zero net multiplier | [I-GSTR3B-ISD-211](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-211), [I-GSTR3B-ISD-222](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-222)–[I-GSTR3B-ISD-227](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-227) |
| Inward interstate and local values | Combine nil, exempt and composition purchases, then classify non-GST separately. SEZ is interstate. Otherwise compare place prefix to supplier or fallback company prefix, using 96 for Overseas and local for missing place. Add taxable value to the applicable column | [I-GSTR3B-ISD-210](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-210), [I-GSTR3B-ISD-230](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-230), [I-GSTR3B-ISD-233](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-233) |

Purchases marked customs-applicable or outside GST are excluded from the purchase query. Customs items enter goods imports and receipt items enter ISD, using distributed expense for receipt taxable value. A place-restricted purchase becomes disclosure only. Other ineligible available amounts generate an additional reversal. Nil-rated, exempt, composition and non-GST purchase lines never do ([I-GSTR3B-ISD-230](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-230)). Under the claim period filter a purchase, bill or receipt with an empty or Deferred period is left out ([I-GSTR3B-ISD-222](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-222)). A nonopening reversal journal uses account-currency credit less debit. A reclaim uses debit less credit, enters other available credit and also supplies the reclaim disclosure. Group by voucher type, number, category and subcategory to retain distinct disclosures. Section 4 drilldown uses all four sources. Section 5 uses purchases. HSN beginning with 99 forces the other-services unit ([I-GSTR3B-ISD-223](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-223)–[I-GSTR3B-ISD-235](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-235)).

The version 5.7 workbook carries registration, April-based fiscal year and month in C5, G5 and G6. Supply rows are 11–15 and 23, available credit 31–35, reversals 37–38, other disclosures 41–42 and inward values 48–49. Interstate rows begin at 88 sorted by formatted place, with separate taxable and IGST pairs for each category. Preserve the template's state and net calculations and skip merged placeholders ([I-GSTR3B-ISD-216](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-216)–[I-GSTR3B-ISD-221](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-221)). The form also exposes a separate portal regeneration request for GSTR-2B ([I-GSTR3B-ISD-245](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-245)–[I-GSTR3B-ISD-247](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-247)).

### ITC-04 job-work movement

Filter submitted movements by optional company, company GSTIN and inclusive posting days. The year in the period code is the calendar year of the start date, so January to March carries that calendar year ([I-GSTR3B-ISD-256](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-256)). Select the first enclosing period from April–June, July–September, October–December, January–March, April–September, October–March and April–March, using codes 13 through 19 respectively followed by the start year. Add 12 months per subsequent year to the end month. The test permits partial ranges without a separate ordering check ([I-GSTR3B-ISD-248](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-248), [I-GSTR3B-ISD-256](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-256)).

| Section | Documents and grouping | Columns and computation |
|---|---|---|
| RM Sent, `m2jw` | Send to Subcontractor stock movements and returned subcontract receipts across different registrations, stock first. Group by movement number | Original challan and date, place, description, GST unit, absolute quantity, taxable value, goods type, three rates and both cesses combined. Fixed assets use 7b and other items 8b. The dispatch builder leaves worker GSTIN unset ([I-GSTR3B-ISD-249](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-249)–[I-GSTR3B-ISD-251](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-251), [I-GSTR3B-ISD-258](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-258)). |
| FG Received, `table5A` | Returned Material Transfer movements and ordinary subcontract receipts across different registrations. Group by original and worker challans | Original date from the linked document, worker date from posting, worker registration, location, description, signed quantity, unit and fixed nature of work. Worker challan is the stock name or supplier delivery note. Skip missing originals and signal invalid data ([I-GSTR3B-ISD-252](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-252)–[I-GSTR3B-ISD-254](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-254), [I-GSTR3B-ISD-257](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-257), [I-GSTR3B-ISD-259](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-259)). |

The mapper translates units and states in both directions, repeats both receipt numbers on each item, preserves zero, omits other empty values and rounds mapped outgoing quantity, taxable value and tax fields to two decimals. Toward the internal form only quantity is rounded, and a received-goods entry with no items fails ([I-GSTR3B-ISD-261](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-261)–[I-GSTR3B-ISD-262](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-262)). The report asks for confirmation before downloading a result that skipped receipts ([I-GSTR3B-ISD-392](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-392)). On reading dispatch data the header totals include sums of rates without quantity weighting. Incoming duplicate group keys replace earlier records ([I-GSTR3B-ISD-260](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-260)–[I-GSTR3B-ISD-265](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-265)).

### GSTR-2A supplier statement and GSTR-2B credit statement

Choose company, registration, type and month range. GSTR-2A runs from July 2017 through the current month. GSTR-2B begins in July 2020 and reaches the previous month from day 14 onward, otherwise two months back. The browser initially uses the latest month's fiscal year start through the latest month, then clamps to availability ([I-GSTR3B-ISD-268](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-268)–[I-GSTR3B-ISD-269](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-269), [I-GSTR3B-ISD-328](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-328)–[I-GSTR3B-ISD-330](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-330), [I-GSTR3B-ISD-358](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-358)).

**On-screen summary.** Each section expands into months with document count, taxable value, IGST, CGST, SGST and cess. Count mapped documents once and replace their monetary fields with line sums when populated. A GSTR-2A invoice or note without rate lines is therefore counted with zero amounts. Credit notes are not netted against invoices ([I-GSTR3B-ISD-294](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-294)–[I-GSTR3B-ISD-295](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-295)). Distributor data contributes taxes, imports contribute value, IGST and cess, deductions use deducted value and collections use net value. Add month figures without another precision step. Portal note keys are aliased for GSTR-2A. GSTR-2B also aggregates supported reversal groups together ([I-GSTR3B-ISD-289](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-289)–[I-GSTR3B-ISD-299](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-299), [I-GSTR3B-ISD-336](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-336)).

**Credit cards.** For each GSTR-2B part sum the four tax amounts. Available equals nonreverse, ISD, reverse and imports from the available block less other supply in both the available and unavailable blocks. Unavailable includes the first three parts of its own block. Reversal uses only the nonreverse reversal part. Round each monthly card to two decimals before adding months. Cards appear, as zeros, even when the stored statement has no ITC summary ([I-GSTR3B-ISD-300](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-300)). These cards are independent of the line totals ([I-GSTR3B-ISD-291](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-291), [I-GSTR3B-ISD-300](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-300)).

**Stored payloads.** A download is accepted only for the requested registration, and for GSTR-2A the requested period. It replaces the stored month and clears its summary. GSTR-2A keeps the earlier blocks of categories still queued and drops any other category the new download does not return ([I-GSTR3B-ISD-386](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-386)).

**GSTR-2A workbook.** Invoice, amended invoice, note and operator sections have one row per item, document totals and blank separators. Include supplier identity, filing status and dates, source and amendment period, original and revised document data, supply and reverse-charge classification, rate, taxable value and taxes. Use raw supplier names before local names and inward supply history. Distributor rows distinguish invoice and credit note. Imports add port and customs details. Deduction and collection rows identify the operator or deductor and period. Returned collections equal gross less net rounded to two decimals. ISDA and TDSA stay untouched ([I-GSTR3B-ISD-320](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-320)–[I-GSTR3B-ISD-327](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-327)).

**GSTR-2B workbook.** Each document produces one flattened row with supplier, period, dates, original and current identifiers, type, value, place, reverse charge, tax amounts, eligibility, reason and declared reductions. Sum rate lines first. Route amended imports by amendment flag, reversals by nested reversal section and rejections by the rejected block. The available, unavailable, reversed and rejected summary sheets use template headings to select total and detail buckets and put the four taxes in D through G. Missing amounts become zero ([I-GSTR3B-ISD-312](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-312)–[I-GSTR3B-ISD-319](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-319)).

**File construction.** Sort periods chronologically and group by April fiscal month, quarter, half year, year or the entire range. One group yields a workbook. Multiple groups yield an archive even if only one workbook has data. Walk template headers from row 5, resolve original and revised columns and preserve zero. Treat formula-like text as text. Split oversized sheets at the spreadsheet row limit and keep empty tabs. Shared worksheet utilities can also place values at offsets, merge headings, sum numeric columns and mark unequal nonblank comparisons ([I-GSTR3B-ISD-283](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-283)–[I-GSTR3B-ISD-285](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-285), [I-GSTR3B-ISD-301](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-301)–[I-GSTR3B-ISD-311](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-311), [I-GSTR3B-ISD-337](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-337)–[I-GSTR3B-ISD-343](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-343)).

## Browser-side behaviour

These behaviours have no server counterpart and must be reproduced in the user interface.

| Area | Behaviour | Rules |
|---|---|---|
| Bill of Entry | Recompute totals and tax rows while editing, restrict account, template and HSN pickers, and switch charge basis | [I-GSTR3B-ISD-049](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-049)–[I-GSTR3B-ISD-056](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-056), [I-GSTR3B-ISD-370](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-370)–[I-GSTR3B-ISD-372](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-372) |
| Claim period and reconciliation | Move the draft claim with the posting date and show a status badge | [I-GSTR3B-ISD-353](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-353)–[I-GSTR3B-ISD-355](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-355) |
| ISD forms | Defaults, filtered pickers, dependent autofill and previews of the allocation | [I-GSTR3B-ISD-172](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-172)–[I-GSTR3B-ISD-182](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-182), [I-GSTR3B-ISD-187](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-187), [I-GSTR3B-ISD-393](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-393) |
| Bulk distribution | Offer the action, prefill branches, show shares and submit selected rows | [I-GSTR3B-ISD-183](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-183)–[I-GSTR3B-ISD-186](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-186), [I-GSTR3B-ISD-373](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-373)–[I-GSTR3B-ISD-374](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-374), [I-GSTR3B-ISD-394](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-394) |
| Registration and period pickers | Company registrations, report years and export months | [I-GSTR3B-ISD-356](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-356)–[I-GSTR3B-ISD-358](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-358) |
| Spreadsheet appearance | Shared default styles and per-cell styling of formatted report sheets | [I-GSTR3B-ISD-375](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-375), [I-GSTR3B-ISD-387](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-387) |

## Porting notes

- Reproduce the draft, submitted and cancelled views of child data at each event. The pending quantity aggregate and purchase percentages depend on the status visible during submission and cancellation. Per-row pending checks, duplicate lookups and distribution limits read existing state. Concurrent requests can pass the same check before either writes. The ledger reversal explicitly locks active entries ([I-GSTR3B-ISD-030](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-030)–[I-GSTR3B-ISD-031](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-031), [I-GSTR3B-ISD-098](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-098), [I-GSTR3B-ISD-131](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-131), [I-GSTR3B-ISD-145](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-145)–[I-GSTR3B-ISD-147](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-147), [I-GSTR3B-ISD-157](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-157), [I-GSTR3B-ISD-367](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-367)).
- Preserve savepoint isolation for bulk drafts. Keep automatic receipt insertion inside the submit flow and after-commit turnover work separate. Cache invalidation matters for account configuration, addresses and GSTIN records ([I-GSTR3B-ISD-123](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-123)–[I-GSTR3B-ISD-129](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-129), [I-GSTR3B-ISD-346](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-346)–[I-GSTR3B-ISD-352](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-352)).
- Browser controls have independent effects. Removing a customs row directly refreshes the taxable sum. Changing account basis can erase prior rates. A cancelled bill with an ineligible item can expose the landed cost action. A boolean comparison in the status helper allows a badge outside submitted state. Preserve these distinctions in parity tests ([I-GSTR3B-ISD-049](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-049)–[I-GSTR3B-ISD-056](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-056), [I-GSTR3B-ISD-355](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-355)).
- Raw log reads and writes use a per-log file lock. Replacing raw data invalidates the summary. Storing a rebuilt summary preserves modification time. A private export must be newer than both the latest qualifying sync and the 24-hour cutoff. Only the newest candidate is tested, with a private path prefix check and no creator filter. Recheck on delivery because another sync can invalidate a prior build ([I-GSTR3B-ISD-280](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-280)–[I-GSTR3B-ISD-288](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-288), [I-GSTR3B-ISD-292](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-292)–[I-GSTR3B-ISD-293](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-293)).
- Budget memory for the merged raw object, individual periods, template copies and the in-memory archive. Large dynamic link joins can multiply job-work rows. Preserve first-row metadata, source order and null handling during aggregation ([I-GSTR3B-ISD-235](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-235), [I-GSTR3B-ISD-244](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-244), [I-GSTR3B-ISD-252](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-252), [I-GSTR3B-ISD-283](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-283), [I-GSTR3B-ISD-303](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-303), [I-GSTR3B-ISD-309](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-309)).
- External services and queue timing were inspected statically. The evidence describes requests and handling of returned states. It gives no guarantee about portal delivery time. The test references are evidence of intended behavior and were not executed.

- Ledger rows of a bill are built by the shared accounting builder, which takes fiscal year and dimensions from the framework ([I-GSTR3B-ISD-379](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-379)).
- Default spreadsheet styles are shared mutable objects, so one caller's override can carry into later sheets in the same server process ([I-GSTR3B-ISD-375](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-375)).
- The export job key omits the user, so only the first requester is told when a shared build finishes ([I-GSTR3B-ISD-279](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-279)).
- Duplicate tax rows can move more credit through the ledger than the header total ([I-GSTR3B-ISD-388](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-388)). Decide deliberately whether to keep this.

## Open questions

1. When a bill covers only some purchase rows, what upstream guarantee, if any, ensures all later receipt details have a bill mapping? The helper selects by invoice and assumes matching details. Mixed receipt origins also depend on the first row ([I-GSTR3B-ISD-044](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-044)–[I-GSTR3B-ISD-045](/kb/rules/i-gstr3b-isd-1/#i-gstr3b-isd-045)).
2. Should the business carry a residual from independently rounded local ISD cuts into another distribution? The observed calculation rounds the halves separately and assigns remainders only within individual fields ([I-GSTR3B-ISD-150](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-150)–[I-GSTR3B-ISD-151](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-151)).
3. Is the fixed Job Work description meant to cover every incoming challan? The ITC-04 builder uses the same description for all of them ([I-GSTR3B-ISD-259](/kb/rules/i-gstr3b-isd-3/#i-gstr3b-isd-259)).

4. Does the framework's link check block cancellation of a distribution that has a submitted receipt or credit note ([I-GSTR3B-ISD-130](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-130))?
5. Can a purchase line without an item code pass the distribution's membership check ([I-GSTR3B-ISD-142](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-142))?
6. In which order do the two browser handlers for a customs tax account change run ([I-GSTR3B-ISD-371](/kb/rules/i-gstr3b-isd-4/#i-gstr3b-isd-371))?

## Field reference

The following tables follow form order and omit layout breaks. A dash indicates no additional constraint in that column. Required here means mandatory in the document definition. Server checks and browser filtering are described above. Company currency means the company's default currency. A virtual value is supplied at runtime.

### Bill of Entry ([I-GSTR3B-ISD-191](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-191))

| Field | Type | Target, units or choices | Constraints and defaults |
|---|---|---|---|
| `naming_series` | Select | `BOE-.YYYY.-` | Required · Set once · Omit on copy |
| `amended_from` | Link | Bill of Entry | Read only · Omit on copy |
| `company` | Link | Company | — |
| `company_gstin` | Autocomplete | — | — |
| `bill_of_entry_no` | Data | — | Required |
| `bill_of_entry_date` | Date | — | Required |
| `bill_of_lading_no` | Data | — | — |
| `port_code` | Data | — | — |
| `posting_date` | Date | — | Required · Default Today |
| `customs_payable_account` | Link | Account | Required |
| `customs_expense_account` | Link | Account | Required |
| `reconciliation_status` | Select | blank, Not Applicable, Reconciled, Unreconciled, Ignored | Read only · Omit on copy · Show when submitted |
| `itc_claim_period` | Autocomplete | — | Editable after submission · Omit on copy |
| `cost_center` | Link | Cost Center | — |
| `get_items_from_purchase_invoice` | Button | — | Show on drafts |
| `items` | Table | Bill of Entry Item | Required |
| `total_taxable_value` | Currency | Company currency | Read only |
| `tax_category` | Link | Tax Category | — |
| `taxes` | Table | India Compliance Taxes and Charges | Required |
| `total_customs_duty` | Currency | Company currency | Read only |
| `total_taxes` | Currency | Company currency | Read only |
| `total_amount_payable` | Currency | Company currency | Read only |

### Bill of Entry Item ([I-GSTR3B-ISD-192](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-192))

| Field | Type | Target, units or choices | Constraints and defaults |
|---|---|---|---|
| `item_code` | Link | Item | Required · Read only |
| `purchase_invoice` | Link | Purchase Invoice | — |
| `item_name` | Data | — | — |
| `qty` | Float | — | — |
| `assessable_value` | Currency | Company currency | Required |
| `customs_duty` | Currency | Company currency | — |
| `pi_detail` | Data | — | Read only · Hidden |
| `gst_hsn_code` | Autocomplete | — | Editable after submission · Fetch when empty from `item_code.gst_hsn_code` |
| `uom` | Link | UOM | Read only |
| `taxable_value` | Currency | Company currency | Read only |
| `item_tax_template` | Link | Item Tax Template | — |
| `gst_treatment` | Autocomplete | Taxable, Zero-Rated, Nil-Rated, Exempted, Non-GST | Read only · Omit on copy · Fetch when empty from `item_tax_template.gst_treatment` |
| `is_ineligible_for_itc` | Check | — | Default 0 · Fetch when empty from `item_code.is_ineligible_for_itc` |
| `cost_center` | Link | Cost Center | — |
| `project` | Link | Project | — |
| `igst_rate` | Float | — | Read only · Omit on copy |
| `cgst_rate` | Float | — | Read only · Omit on copy |
| `sgst_rate` | Float | — | Read only · Omit on copy |
| `cess_rate` | Float | — | Read only · Omit on copy |
| `cess_non_advol_rate` | Float | — | Read only · Omit on copy |
| `igst_amount` | Currency | Company currency | Read only · Omit on copy |
| `cgst_amount` | Currency | Company currency | Read only · Omit on copy |
| `sgst_amount` | Currency | Company currency | Read only · Omit on copy |
| `cess_amount` | Currency | Company currency | Read only · Omit on copy |
| `cess_non_advol_amount` | Currency | Company currency | Read only · Omit on copy |

### GST Return Export ([I-GSTR3B-ISD-197](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-197))

| Field | Type | Target, units or choices | Constraints and defaults |
|---|---|---|---|
| `company` | Link | Company | Required |
| `company_gstin` | Autocomplete | — | Required |
| `gst_return` | Select | GSTR-2A, GSTR-2B | Required · Default GSTR-2B |
| `from_date` | Date | Month and year, no today button | — |
| `to_date` | Date | Month and year, no today button | — |
| `summary_html` | HTML | — | — |

### GSTR 3B Report ([I-GSTR3B-ISD-198](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-198))

| Field | Type | Target, units or choices | Constraints and defaults |
|---|---|---|---|
| `company` | Link | Company | Set once |
| `filter_by` | Select | ITC Claim Period, Posting Date | Default ITC Claim Period |
| `company_gstin` | Autocomplete | — | Set once |
| `filing_status` | Select | Not Filed, Filed | Read only · Virtual |
| `year` | Select | — | Set once |
| `enqueue_report` | Check | — | Default 0 |
| `month_or_quarter` | Select | Apr - Jun, Jul - Sep, Oct - Dec, Jan - Mar, January, February, March, April, May, June, July, August, September, October, November, December | Set once |
| `generation_status` | Data | — | Read only · Show for queued generation |
| `gstr3b_form` | HTML | — | — |
| `json_output` | Code | — | Read only |

### ISD Distribution Invoice ([I-GSTR3B-ISD-193](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-193))

| Field | Type | Target, units or choices | Constraints and defaults |
|---|---|---|---|
| `naming_series` | Select | `ISDD-.YYYY.-` | Required · Set once · Omit on copy |
| `company` | Link | Company | Required |
| `posting_date` | Date | — | Required · Omit on copy · Default Today |
| `is_credit_note` | Check | — | Default 0 |
| `credit_note_against` | Link | ISD Distribution Invoice | Show for credit notes |
| `amended_from` | Link | ISD Distribution Invoice | Read only · Omit on copy |
| `is_against_party` | Check | — | Default 0 |
| `party_address` | Link | Address | Required |
| `party_type` | Link | DocType | Show and require in party mode |
| `party` | Dynamic Link | `party_type` | Show and require in party mode |
| `cost_center` | Link | Cost Center | — |
| `project` | Link | Project | — |
| `purchase_invoice` | Link | Purchase Invoice | — |
| `is_ineligible_for_itc` | Check | — | Default 0 |
| `branch_turnover` | Currency | — | Nonnegative |
| `total_turnover` | Currency | — | Nonnegative |
| `distribution_ratio` | Float | — | Read only · Nonnegative |
| `source_items` | Table | ISD Source Item | Required |
| `taxes` | Table | ISD Tax Item | Omit on copy |
| `isd_provisional_account` | Link | Account | — |
| `isd_provisional_amount` | Currency | Company currency | Read only |
| `total_tax` | Currency | Company currency | Read only · Omit on copy |
| `total_expense` | Currency | Company currency | Read only |
| `grand_total` | Currency | Company currency | Read only · Virtual |
| `company_address` | Link | Address | Required |
| `company_gstin` | Data | — | Read only · Fetch from `company_address.gstin` |
| `company_pos` | Data | — | Read only |
| `company_address_display` | Text Editor | — | Read only |
| `party_address_copy` | Data | — | Read only · Virtual |
| `party_gstin` | Data | — | Read only · Fetch from `party_address.gstin` |
| `party_pos` | Data | — | Read only |
| `party_address_display` | Text Editor | — | Read only |
| `remarks` | Small Text | — | Omit on copy |

### ISD Recipient Invoice ([I-GSTR3B-ISD-193](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-193)–[I-GSTR3B-ISD-194](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-194))

| Field | Type | Target, units or choices | Constraints and defaults |
|---|---|---|---|
| `naming_series` | Select | `ISDR-.YYYY.-` | Required · Set once · Omit on copy |
| `company` | Link | Company | Required |
| `posting_date` | Date | — | Required · Omit on copy · Default Today |
| `is_credit_note` | Check | — | Default 0 |
| `credit_note_against` | Link | ISD Recipient Invoice | Show for credit notes |
| `amended_from` | Link | ISD Recipient Invoice | Read only · Omit on copy |
| `isd_distribution_invoice_reference` | Link | ISD Distribution Invoice | — |
| `external_isd_invoice_number` | Data | — | Show and require without a linked distribution |
| `is_against_party` | Check | — | Default 0 |
| `company_address` | Link | Address | Required |
| `party_type` | Link | DocType | Show and require in party mode |
| `party` | Dynamic Link | `party_type` | Show and require in party mode |
| `cost_center` | Link | Cost Center | — |
| `project` | Link | Project | — |
| `is_ineligible_for_itc` | Check | — | Default 0 |
| `branch_turnover` | Currency | — | Nonnegative |
| `total_turnover` | Currency | — | Nonnegative |
| `distribution_ratio` | Float | — | Read only · Nonnegative |
| `source_items` | Table | ISD Source Item | Required |
| `taxes` | Table | ISD Tax Item | — |
| `isd_provisional_account` | Link | Account | — |
| `isd_provisional_amount` | Currency | Company currency | Read only |
| `reconciliation_status` | Select | blank, Not Applicable, Reconciled, Unreconciled, Ignored | Read only · Omit on copy · Show when submitted |
| `itc_claim_period` | Autocomplete | — | Editable after submission · Omit on copy |
| `total_tax` | Currency | Company currency | Read only · Omit on copy |
| `total_expense` | Currency | Company currency | Read only |
| `grand_total` | Currency | Company currency | Read only · Virtual |
| `party_address` | Link | Address | Required |
| `party_gstin` | Data | — | Read only · Fetch from `party_address.gstin` |
| `party_pos` | Data | — | Read only |
| `party_address_display` | Text Editor | — | Read only |
| `company_address_copy` | Data | — | Read only · Virtual |
| `company_gstin` | Data | — | Read only · Fetch from `company_address.gstin` |
| `company_pos` | Data | — | Read only |
| `company_address_display` | Text Editor | — | Read only |
| `remarks` | Small Text | — | Omit on copy |

### ISD Source Item ([I-GSTR3B-ISD-195](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-195))

| Field | Type | Target, units or choices | Constraints and defaults |
|---|---|---|---|
| `item_code` | Link | Item | — |
| `item_name` | Data | — | Fetch from `item_code.item_name` |
| `purchase_invoice_item` | Link | Purchase Invoice Item | Show on distribution only |
| `gst_hsn_code` | Data | — | Read only · Fetch from `item_code.gst_hsn_code` |
| `cost_center` | Link | Cost Center | — |
| `project` | Link | Project | — |
| `total_expense` | Currency | Company currency | — |
| `distributed_expense` | Currency | Company currency | — |
| `total_igst` | Currency | Company currency | Default 0 |
| `total_cgst` | Currency | Company currency | Default 0 |
| `total_sgst` | Currency | Company currency | Default 0 |
| `total_cess` | Currency | Company currency | Default 0 |
| `total_cess_non_advol` | Currency | Company currency | Default 0 |
| `distributed_igst` | Currency | Company currency | Default 0 |
| `distributed_sgst` | Currency | Company currency | Default 0 |
| `distributed_cgst` | Currency | Company currency | Default 0 |
| `distributed_cess` | Currency | Company currency | Default 0 |
| `distributed_cess_non_advol` | Currency | Company currency | Default 0 |
| `expense_head` | Link | Account | — |

### ISD Tax Item ([I-GSTR3B-ISD-196](/kb/rules/i-gstr3b-isd-2/#i-gstr3b-isd-196))

| Field | Type | Target, units or choices | Constraints and defaults |
|---|---|---|---|
| `account_head` | Link | Account | Required |
| `gst_tax_type` | Data | — | Read only |
| `tax_amount` | Currency | Company currency | Read only |
| `description` | Small Text | — | — |
| `cost_center` | Link | Cost Center | — |
| `project` | Link | Project | — |

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/i-gstr3b-isd-1/) | I-GSTR3B-ISD-001 to I-GSTR3B-ISD-120 |
| [Part 2](/kb/rules/i-gstr3b-isd-2/) | I-GSTR3B-ISD-121 to I-GSTR3B-ISD-240 |
| [Part 3](/kb/rules/i-gstr3b-isd-3/) | I-GSTR3B-ISD-241 to I-GSTR3B-ISD-361 |
| [Part 4](/kb/rules/i-gstr3b-isd-4/) | I-GSTR3B-ISD-362 to I-GSTR3B-ISD-395 |
