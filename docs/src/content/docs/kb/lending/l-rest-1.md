---
title: "Loan security, collateral, origination, integrations and reports (part 1)"
description: "What the frappe/lending code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 4
pagefind: true
---

:::note[Where this comes from]
Digested from `frappe/lending` at commit `f81a4491e1cb` (7,363 lines of logic in 101 files). **413 rules**, each citing the code it describes.

Mechanical check: **pass**. Independent audit after corrections: **not yet run** sampled rules judged fully faithful. Line-by-line re-read after those audits: **single pass**. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


## Purpose and scope

This package covers the collateral side of lending and several supporting services:

- the masters and documents for loan securities (types, securities, prices, price updates);
- pledging, releasing and selling securities, and watching the collateral for a shortfall;
- mutual fund units as collateral: folio holdings, liens, redemption and daily NAV;
- the adapter framework used to call outside providers (credit bureau, verification, eSign, mutual fund registry and NAV);
- a few loan APIs (schedule preview, due details, manual charges, bulk price update);
- installation data (custom fields, roles, workflows), hooks and scheduled jobs, usage telemetry;
- record definitions for collections, logs and several child tables.

Rule ids are written in full so they can be searched.

## Entities

"Submittable" means the record has draft, submitted and cancelled states.

| Entity | What it represents | Key data and relations | Lifecycle | Rules |
|---|---|---|---|---|
| Bulk Repayment Log | Outcome of a bulk repayment for a loan | loan, disbursement, status, traceback, failed repayment | Submittable | [L-REST-1-001](/kb/rules/l-rest-1-1/#l-rest-1-001) to [L-REST-1-004](/kb/rules/l-rest-1-1/#l-rest-1-004) |
| Co-Lender Schedule | Child: co-lender schedule line | date, days, principal, interest, balance | Child | [L-REST-1-005](/kb/rules/l-rest-1-1/#l-rest-1-005) to [L-REST-1-006](/kb/rules/l-rest-1-1/#l-rest-1-006) |
| Collection Activity | Child: one contact or action on a case | activity type, channel, agent, outcome | Child | [L-REST-1-007](/kb/rules/l-rest-1-1/#l-rest-1-007) to [L-REST-1-008](/kb/rules/l-rest-1-1/#l-rest-1-008) |
| Collection Case | Follow-up of an overdue loan | loan, bucket, classification, days past due, status, promises, activities, restructure link | Not submittable | [L-REST-1-009](/kb/rules/l-rest-1-1/#l-rest-1-009) to [L-REST-1-013](/kb/rules/l-rest-1-1/#l-rest-1-013) |
| Collection Case Log | Read-only history of case events | case, from and to bucket, event | Not submittable | [L-REST-1-014](/kb/rules/l-rest-1-1/#l-rest-1-014) to [L-REST-1-016](/kb/rules/l-rest-1-1/#l-rest-1-016) |
| Dunning Rule | Which days-past-due range gets reminders | company, product, day range, cadence | Not submittable | [L-REST-1-017](/kb/rules/l-rest-1-1/#l-rest-1-017) to [L-REST-1-019](/kb/rules/l-rest-1-1/#l-rest-1-019) |
| Lending Telemetry Milestone | Marker that a once-only event was claimed | unique event name | Not submittable | [L-REST-1-020](/kb/rules/l-rest-1-1/#l-rest-1-020) to [L-REST-1-022](/kb/rules/l-rest-1-1/#l-rest-1-022) |
| Loan Charge Reference | Child: charge invoice allocation | sales invoice, pending and allocated amount, item | Child | [L-REST-1-023](/kb/rules/l-rest-1-1/#l-rest-1-023) to [L-REST-1-024](/kb/rules/l-rest-1-1/#l-rest-1-024) |
| Loan Freeze Log | Freeze period of a loan | freeze date, unfreeze date, reason | Not submittable | [L-REST-1-025](/kb/rules/l-rest-1-1/#l-rest-1-025) to [L-REST-1-027](/kb/rules/l-rest-1-1/#l-rest-1-027) |
| Loan IRAC Provisioning Configuration | Child: provision rate per classification and security type | rate, classification code, security type | Child | [L-REST-1-028](/kb/rules/l-rest-1-1/#l-rest-1-028) to [L-REST-1-029](/kb/rules/l-rest-1-1/#l-rest-1-029) |
| Loan Import Details | Child: opening balances of an imported loan | opening outstandings, disbursement and repayment terms | Child | [L-REST-1-030](/kb/rules/l-rest-1-1/#l-rest-1-030) to [L-REST-1-032](/kb/rules/l-rest-1-1/#l-rest-1-032) |
| Loan Limit Change Log | History of limit changes | loan, event, value type, change | Not submittable | [L-REST-1-033](/kb/rules/l-rest-1-1/#l-rest-1-033) to [L-REST-1-035](/kb/rules/l-rest-1-1/#l-rest-1-035) |
| Loan Security | One pledgeable security | type, code, haircut, loan to value, sell LTV, original, utilised and available value, mutual fund scheme and lock-in | Not submittable | [L-REST-1-036](/kb/rules/l-rest-1-1/#l-rest-1-036) to [L-REST-1-040](/kb/rules/l-rest-1-1/#l-rest-1-040) |
| Loan Security Assignment | A pledge of securities by an applicant | applicant, pledge rows, totals, loan, application, lien status | Submittable | [L-REST-1-041](/kb/rules/l-rest-1-1/#l-rest-1-041) to [L-REST-1-045](/kb/rules/l-rest-1-1/#l-rest-1-045) |
| Loan Security Deposit | Cash deposit held for a loan | deposit, allocated, refund and available amounts | Submittable | [L-REST-1-046](/kb/rules/l-rest-1-1/#l-rest-1-046) to [L-REST-1-049](/kb/rules/l-rest-1-1/#l-rest-1-049) |
| Loan Security Price | Price of a security for a validity window | price, valid from, valid upto, source update | Not submittable | [L-REST-1-050](/kb/rules/l-rest-1-1/#l-rest-1-050) to [L-REST-1-052](/kb/rules/l-rest-1-1/#l-rest-1-052) |
| Loan Security Price Update | Batch price entry for one security type and date | price date, holiday list, item rows, missing count | Submittable | [L-REST-1-053](/kb/rules/l-rest-1-1/#l-rest-1-053) to [L-REST-1-055](/kb/rules/l-rest-1-1/#l-rest-1-055) |
| Loan Security Price Update Item | Child: one new price | security, price, previous price and its end | Child | [L-REST-1-056](/kb/rules/l-rest-1-1/#l-rest-1-056) to [L-REST-1-057](/kb/rules/l-rest-1-1/#l-rest-1-057) |
| Loan Security Release | Request to release pledged units | applicant, loan, status Requested or Approved, unpledge rows | Submittable | [L-REST-1-058](/kb/rules/l-rest-1-1/#l-rest-1-058) to [L-REST-1-061](/kb/rules/l-rest-1-1/#l-rest-1-061) |
| Loan Security Sale | Sale or redemption of pledged securities | loan, shortfall, reason, amounts, items, repayments, surplus | Submittable | [L-REST-1-062](/kb/rules/l-rest-1-1/#l-rest-1-062) to [L-REST-1-068](/kb/rules/l-rest-1-1/#l-rest-1-068) |
| Loan Security Sale Item | Child: one security sold | quantity, sold quantity, price, proceeds, holding | Child | [L-REST-1-069](/kb/rules/l-rest-1-1/#l-rest-1-069) to [L-REST-1-071](/kb/rules/l-rest-1-1/#l-rest-1-071) |
| Loan Security Sale Repayment | Child: repayment made from proceeds | repayment, disbursement, type, amount | Child | [L-REST-1-072](/kb/rules/l-rest-1-1/#l-rest-1-072) to [L-REST-1-073](/kb/rules/l-rest-1-1/#l-rest-1-073) |
| Loan Security Shortfall | Collateral deficit of a loan or applicant | amounts, percentage, status, notice and cure data | Not submittable | [L-REST-1-074](/kb/rules/l-rest-1-1/#l-rest-1-074) to [L-REST-1-078](/kb/rules/l-rest-1-1/#l-rest-1-078) |
| Loan Security Type | Category of security with default ratios and limits | haircut, loan to value, sell LTV, price validity days, concentration and exposure caps, mutual fund flag | Not submittable | [L-REST-1-079](/kb/rules/l-rest-1-1/#l-rest-1-079) to [L-REST-1-082](/kb/rules/l-rest-1-1/#l-rest-1-082) |
| Loan Skipped Installment | Child: an installment that was skipped | date and amounts | Child | [L-REST-1-083](/kb/rules/l-rest-1-1/#l-rest-1-083) to [L-REST-1-084](/kb/rules/l-rest-1-1/#l-rest-1-084) |
| Mutual Fund Holding | Units of one scheme in one folio of an applicant | units held, lots, holding mode and type; pledged units and status are computed | Not submittable | [L-REST-1-085](/kb/rules/l-rest-1-1/#l-rest-1-085) to [L-REST-1-089](/kb/rules/l-rest-1-1/#l-rest-1-089), [L-REST-1-170](/kb/rules/l-rest-1-2/#l-rest-1-170) to [L-REST-1-177](/kb/rules/l-rest-1-2/#l-rest-1-177) |
| Mutual Fund Holding Lot | Child: purchase lot | purchase date, units | Child | [L-REST-1-090](/kb/rules/l-rest-1-1/#l-rest-1-090) to [L-REST-1-091](/kb/rules/l-rest-1-1/#l-rest-1-091) |
| Pledge | Child: one pledged line | security, quantity, price, haircut, values, holding, lien reference | Child | [L-REST-1-092](/kb/rules/l-rest-1-1/#l-rest-1-092) to [L-REST-1-095](/kb/rules/l-rest-1-1/#l-rest-1-095) |
| Portal Secured Loan | Child: collateral kind offered on the portal and its product | collateral, loan product | Child | [L-REST-1-096](/kb/rules/l-rest-1-1/#l-rest-1-096) to [L-REST-1-097](/kb/rules/l-rest-1-1/#l-rest-1-097) |
| Prepayment Charges | Child: charge and amount | item, amount | Child | [L-REST-1-098](/kb/rules/l-rest-1-1/#l-rest-1-098) to [L-REST-1-099](/kb/rules/l-rest-1-1/#l-rest-1-099) |
| Promise to Pay | Child: borrower promise on a case | date, amount, status | Child | [L-REST-1-100](/kb/rules/l-rest-1-1/#l-rest-1-100) to [L-REST-1-101](/kb/rules/l-rest-1-1/#l-rest-1-101) |
| Proposed Pledge | Child: security proposed on an application | price, quantity, haircut, values, holding, purchase date | Child | [L-REST-1-102](/kb/rules/l-rest-1-1/#l-rest-1-102) to [L-REST-1-104](/kb/rules/l-rest-1-1/#l-rest-1-104) |
| Sanctioned Loan Amount | Borrowing limit of an applicant in a company | applicant, company, limit | Not submittable | [L-REST-1-105](/kb/rules/l-rest-1-1/#l-rest-1-105) to [L-REST-1-107](/kb/rules/l-rest-1-1/#l-rest-1-107), [L-REST-1-396](/kb/rules/l-rest-1-4/#l-rest-1-396) |
| Unpledge | Child: one released line | security, quantity, holding, release reference | Child | [L-REST-1-108](/kb/rules/l-rest-1-1/#l-rest-1-108) to [L-REST-1-110](/kb/rules/l-rest-1-1/#l-rest-1-110) |

Integration Request (a framework record) is used as the call log for providers [L-REST-1-265](/kb/rules/l-rest-1-3/#l-rest-1-265) to [L-REST-1-268](/kb/rules/l-rest-1-3/#l-rest-1-268). Credit Bureau Report stores bureau pulls [L-REST-1-253](/kb/rules/l-rest-1-3/#l-rest-1-253).

### Fields added to other records

Installation adds fields to Sales Invoice [L-REST-1-145](/kb/rules/l-rest-1-2/#l-rest-1-145), Company [L-REST-1-146](/kb/rules/l-rest-1-2/#l-rest-1-146) to [L-REST-1-147](/kb/rules/l-rest-1-2/#l-rest-1-147), Customer and Item Default [L-REST-1-148](/kb/rules/l-rest-1-2/#l-rest-1-148), Journal Entry and GL Entry [L-REST-1-149](/kb/rules/l-rest-1-2/#l-rest-1-149).

## Lifecycle and states

**Loan Security Assignment** (default status Pledge Requested):
- Submitted without a loan application it becomes Pledged with the current time. With an application it stays requested [L-REST-1-294](/kb/rules/l-rest-1-3/#l-rest-1-294).
- Release Requested can be turned into Released by the release action, which does not check the current status [L-REST-1-117](/kb/rules/l-rest-1-1/#l-rest-1-117), [L-REST-1-309](/kb/rules/l-rest-1-3/#l-rest-1-309).
- A sale moves it between Pledged and Repossessed. It is Repossessed only when nothing of any of its securities stays pledged on the loan [L-REST-1-367](/kb/rules/l-rest-1-4/#l-rest-1-367).
- Cancellation sets Cancelled and clears the pledge time [L-REST-1-296](/kb/rules/l-rest-1-3/#l-rest-1-296), and is refused after an approved release [L-REST-1-297](/kb/rules/l-rest-1-3/#l-rest-1-297).
- Lien status goes blank, OTP Sent, Marked [L-REST-1-218](/kb/rules/l-rest-1-2/#l-rest-1-218), [L-REST-1-221](/kb/rules/l-rest-1-2/#l-rest-1-221).

**Loan Security Release**: Requested, then Approved. The status field is writable only by Loan Manager [L-REST-1-061](/kb/rules/l-rest-1-1/#l-rest-1-061). Approval happens once, on update after submit, while the unpledge time is empty [L-REST-1-338](/kb/rules/l-rest-1-3/#l-rest-1-338) to [L-REST-1-339](/kb/rules/l-rest-1-3/#l-rest-1-339). Cancelling returns it to Requested [L-REST-1-333](/kb/rules/l-rest-1-3/#l-rest-1-333). If nothing remains pledged, the loan is closed; cancelling moves a Closed loan back to Loan Closure Requested [L-REST-1-340](/kb/rules/l-rest-1-3/#l-rest-1-340).

**Loan Security Sale**: Draft, Sold (on submit) [L-REST-1-349](/kb/rules/l-rest-1-3/#l-rest-1-349), Proceeds Applied [L-REST-1-356](/kb/rules/l-rest-1-3/#l-rest-1-356), Cancelled [L-REST-1-350](/kb/rules/l-rest-1-3/#l-rest-1-350).

**Loan Security Shortfall**: Pending, Notified, Escalated and Sale Triggered are open; Completed is closed [L-REST-1-162](/kb/rules/l-rest-1-2/#l-rest-1-162). Transitions: Sale Triggered from detection [L-REST-1-381](/kb/rules/l-rest-1-4/#l-rest-1-381) or from a submitted sale [L-REST-1-365](/kb/rules/l-rest-1-4/#l-rest-1-365); Completed by repayment [L-REST-1-378](/kb/rules/l-rest-1-4/#l-rest-1-378), recheck [L-REST-1-388](/kb/rules/l-rest-1-4/#l-rest-1-388) to [L-REST-1-389](/kb/rules/l-rest-1-4/#l-rest-1-389) or a run finding no cover needed [L-REST-1-384](/kb/rules/l-rest-1-4/#l-rest-1-384); back to Sale Triggered when a sale that cured it is cancelled [L-REST-1-351](/kb/rules/l-rest-1-3/#l-rest-1-351).

**Mutual Fund Holding** status (computed): Free, Partly Pledged, Pledged [L-REST-1-170](/kb/rules/l-rest-1-2/#l-rest-1-170).

**Collection Case**: a saved case moves to Broken PTP or Promise to Pay according to its promises, unless Resolved, Closed or Hardship Requested [L-REST-1-283](/kb/rules/l-rest-1-3/#l-rest-1-283).

**Integration Request**: Completed (output reused), Failed (may be repeated), Authorized (answered but not stored; blocks a repeat) [L-REST-1-245](/kb/rules/l-rest-1-3/#l-rest-1-245) to [L-REST-1-246](/kb/rules/l-rest-1-3/#l-rest-1-246), [L-REST-1-267](/kb/rules/l-rest-1-3/#l-rest-1-267) to [L-REST-1-268](/kb/rules/l-rest-1-3/#l-rest-1-268).

**Workflows**: Loan Application [L-REST-1-153](/kb/rules/l-rest-1-2/#l-rest-1-153) and Loan Lead [L-REST-1-154](/kb/rules/l-rest-1-2/#l-rest-1-154). No shipped transition leads into KYC Complete.

## Main flows

### Pledging securities
1. The user enters applicant and pledge rows; choosing a security fills price or quantity [L-REST-1-119](/kb/rules/l-rest-1-1/#l-rest-1-119), [L-REST-1-289](/kb/rules/l-rest-1-3/#l-rest-1-289), and the browser shows row values [L-REST-1-118](/kb/rules/l-rest-1-1/#l-rest-1-118).
2. Saving checks the list [L-REST-1-298](/kb/rules/l-rest-1-3/#l-rest-1-298), mutual fund rows [L-REST-1-193](/kb/rules/l-rest-1-2/#l-rest-1-193), [L-REST-1-197](/kb/rules/l-rest-1-2/#l-rest-1-197) to [L-REST-1-203](/kb/rules/l-rest-1-2/#l-rest-1-203), then values [L-REST-1-304](/kb/rules/l-rest-1-3/#l-rest-1-304), then concentration and exposure limits [L-REST-1-299](/kb/rules/l-rest-1-3/#l-rest-1-299) to [L-REST-1-303](/kb/rules/l-rest-1-3/#l-rest-1-303); order in [L-REST-1-292](/kb/rules/l-rest-1-3/#l-rest-1-292).
3. Before submit a direct pledge (no application) needs complete mutual fund details and a marked lien [L-REST-1-194](/kb/rules/l-rest-1-2/#l-rest-1-194), [L-REST-1-222](/kb/rules/l-rest-1-2/#l-rest-1-222). With an application, the check happens when the loan uses the pledge [L-REST-1-195](/kb/rules/l-rest-1-2/#l-rest-1-195).
4. On submit, the linked loan's maximum amount rises and it becomes secured [L-REST-1-294](/kb/rules/l-rest-1-3/#l-rest-1-294), [L-REST-1-307](/kb/rules/l-rest-1-3/#l-rest-1-307); the applicant's sanctioned amount is created or recalculated; a loan shortfall is rechecked with cure method Additional Pledge.
5. Updating a submitted assignment revalidates [L-REST-1-293](/kb/rules/l-rest-1-3/#l-rest-1-293) and, for a Sanctioned loan, checks that the securities can book it [L-REST-1-295](/kb/rules/l-rest-1-3/#l-rest-1-295), [L-REST-1-305](/kb/rules/l-rest-1-3/#l-rest-1-305).

### Mutual fund pledge through the registry
1. Fetch Holdings: consent OTP, then fetch [L-REST-1-121](/kb/rules/l-rest-1-2/#l-rest-1-121), [L-REST-1-210](/kb/rules/l-rest-1-2/#l-rest-1-210) to [L-REST-1-211](/kb/rules/l-rest-1-2/#l-rest-1-211). Registry holdings are matched to securities by scheme code [L-REST-1-212](/kb/rules/l-rest-1-2/#l-rest-1-212).
2. The user picks lots; lock-in and missing approval block a lot [L-REST-1-122](/kb/rules/l-rest-1-2/#l-rest-1-122) to [L-REST-1-123](/kb/rules/l-rest-1-2/#l-rest-1-123).
3. Rows are added or filled [L-REST-1-213](/kb/rules/l-rest-1-2/#l-rest-1-213) to [L-REST-1-216](/kb/rules/l-rest-1-2/#l-rest-1-216); holdings are saved [L-REST-1-214](/kb/rules/l-rest-1-2/#l-rest-1-214).
4. Request Lien [L-REST-1-217](/kb/rules/l-rest-1-2/#l-rest-1-217) to [L-REST-1-219](/kb/rules/l-rest-1-2/#l-rest-1-219), then Confirm Lien with the OTP [L-REST-1-220](/kb/rules/l-rest-1-2/#l-rest-1-220) to [L-REST-1-221](/kb/rules/l-rest-1-2/#l-rest-1-221).

### Releasing securities
1. A release is saved under a loan lock [L-REST-1-328](/kb/rules/l-rest-1-3/#l-rest-1-328). Mutual fund rows without a holding are split over folios, oldest pledge first [L-REST-1-181](/kb/rules/l-rest-1-2/#l-rest-1-181) to [L-REST-1-183](/kb/rules/l-rest-1-2/#l-rest-1-183).
2. Checks: unique rows [L-REST-1-334](/kb/rules/l-rest-1-3/#l-rest-1-334), quantity not above pledged [L-REST-1-335](/kb/rules/l-rest-1-3/#l-rest-1-335), loan to value of what remains [L-REST-1-336](/kb/rules/l-rest-1-3/#l-rest-1-336) to [L-REST-1-337](/kb/rules/l-rest-1-3/#l-rest-1-337), folio units [L-REST-1-184](/kb/rules/l-rest-1-2/#l-rest-1-184), [L-REST-1-329](/kb/rules/l-rest-1-3/#l-rest-1-329) to [L-REST-1-330](/kb/rules/l-rest-1-3/#l-rest-1-330).
3. After submit, optionally revoke the lien [L-REST-1-130](/kb/rules/l-rest-1-2/#l-rest-1-130), [L-REST-1-223](/kb/rules/l-rest-1-2/#l-rest-1-223). Approval needs release references when a registry is configured [L-REST-1-224](/kb/rules/l-rest-1-2/#l-rest-1-224), [L-REST-1-331](/kb/rules/l-rest-1-3/#l-rest-1-331) to [L-REST-1-332](/kb/rules/l-rest-1-3/#l-rest-1-332).
4. Approval updates the loan status, stamps the unpledge time and recalculates the sanctioned amount [L-REST-1-339](/kb/rules/l-rest-1-3/#l-rest-1-339) to [L-REST-1-341](/kb/rules/l-rest-1-3/#l-rest-1-341).

### Selling securities
1. A draft sale sets the amount to recover [L-REST-1-357](/kb/rules/l-rest-1-3/#l-rest-1-357) and can propose items [L-REST-1-353](/kb/rules/l-rest-1-3/#l-rest-1-353) to [L-REST-1-354](/kb/rules/l-rest-1-3/#l-rest-1-354), [L-REST-1-358](/kb/rules/l-rest-1-3/#l-rest-1-358).
2. Validation checks the shortfall belongs to the loan [L-REST-1-363](/kb/rules/l-rest-1-4/#l-rest-1-363), items [L-REST-1-361](/kb/rules/l-rest-1-4/#l-rest-1-361) and totals [L-REST-1-362](/kb/rules/l-rest-1-4/#l-rest-1-362).
3. With a registry, Statement of Account units must first be redeemed [L-REST-1-227](/kb/rules/l-rest-1-2/#l-rest-1-227) to [L-REST-1-228](/kb/rules/l-rest-1-2/#l-rest-1-228).
4. Submit needs sold items and prices [L-REST-1-366](/kb/rules/l-rest-1-4/#l-rest-1-366), non-negative net proceeds, an open shortfall and a charge item when charges exist [L-REST-1-348](/kb/rules/l-rest-1-3/#l-rest-1-348), [L-REST-1-364](/kb/rules/l-rest-1-4/#l-rest-1-364). It marks the sale Sold, updates assignments, limit and shortfall [L-REST-1-349](/kb/rules/l-rest-1-3/#l-rest-1-349), [L-REST-1-365](/kb/rules/l-rest-1-4/#l-rest-1-365), [L-REST-1-367](/kb/rules/l-rest-1-4/#l-rest-1-367). No money is posted yet.
5. Apply Proceeds [L-REST-1-355](/kb/rules/l-rest-1-3/#l-rest-1-355) books charges and repayments and records the surplus [L-REST-1-356](/kb/rules/l-rest-1-3/#l-rest-1-356), [L-REST-1-368](/kb/rules/l-rest-1-4/#l-rest-1-368) to [L-REST-1-373](/kb/rules/l-rest-1-4/#l-rest-1-373).

### Price maintenance
1. A price update lists active securities of a type [L-REST-1-318](/kb/rules/l-rest-1-3/#l-rest-1-318) and is validated [L-REST-1-319](/kb/rules/l-rest-1-3/#l-rest-1-319) to [L-REST-1-320](/kb/rules/l-rest-1-3/#l-rest-1-320).
2. Before submit the running prices are locked and remembered [L-REST-1-324](/kb/rules/l-rest-1-3/#l-rest-1-324); on submit they are ended and new prices created [L-REST-1-321](/kb/rules/l-rest-1-3/#l-rest-1-321), [L-REST-1-325](/kb/rules/l-rest-1-3/#l-rest-1-325).
3. A shortfall job is queued after commit [L-REST-1-327](/kb/rules/l-rest-1-3/#l-rest-1-327).
4. Cancel deletes the created prices and restores the old ones [L-REST-1-316](/kb/rules/l-rest-1-3/#l-rest-1-316) to [L-REST-1-317](/kb/rules/l-rest-1-3/#l-rest-1-317), [L-REST-1-322](/kb/rules/l-rest-1-3/#l-rest-1-322) to [L-REST-1-323](/kb/rules/l-rest-1-3/#l-rest-1-323).

### Shortfall run
1. Choose loans and applicants [L-REST-1-380](/kb/rules/l-rest-1-4/#l-rest-1-380).
2. Loan level detection [L-REST-1-381](/kb/rules/l-rest-1-4/#l-rest-1-381), applicant level detection [L-REST-1-382](/kb/rules/l-rest-1-4/#l-rest-1-382) to [L-REST-1-383](/kb/rules/l-rest-1-4/#l-rest-1-383), record creation [L-REST-1-385](/kb/rules/l-rest-1-4/#l-rest-1-385).
3. Completion records how it was cured [L-REST-1-389](/kb/rules/l-rest-1-4/#l-rest-1-389) to [L-REST-1-391](/kb/rules/l-rest-1-4/#l-rest-1-391).

### Provider call
1. Look up the adapter [L-REST-1-242](/kb/rules/l-rest-1-3/#l-rest-1-242) to [L-REST-1-243](/kb/rules/l-rest-1-3/#l-rest-1-243) and its settings, environment and credentials [L-REST-1-248](/kb/rules/l-rest-1-3/#l-rest-1-248) to [L-REST-1-252](/kb/rules/l-rest-1-3/#l-rest-1-252).
2. Reuse a completed request or refuse one in flight [L-REST-1-245](/kb/rules/l-rest-1-3/#l-rest-1-245); log it [L-REST-1-265](/kb/rules/l-rest-1-3/#l-rest-1-265).
3. Call, parse, persist; record the outcome [L-REST-1-246](/kb/rules/l-rest-1-3/#l-rest-1-246), [L-REST-1-267](/kb/rules/l-rest-1-3/#l-rest-1-267) to [L-REST-1-268](/kb/rules/l-rest-1-3/#l-rest-1-268).

## Calculations

| Calculation | Method | Rules |
|---|---|---|
| Pledge row value, server | amount = quantity x price; post haircut = amount less haircut percent, truncated to a whole number; totals summed | [L-REST-1-304](/kb/rules/l-rest-1-3/#l-rest-1-304), [L-REST-1-290](/kb/rules/l-rest-1-3/#l-rest-1-290) |
| Pledge row value, browser | same arithmetic in the form | [L-REST-1-118](/kb/rules/l-rest-1-1/#l-rest-1-118) |
| Available security value | original less utilised | [L-REST-1-287](/kb/rules/l-rest-1-3/#l-rest-1-287) |
| Utilise or free security value | spread over pledged securities, capped at the original value | [L-REST-1-308](/kb/rules/l-rest-1-3/#l-rest-1-308) |
| Collateral share | value of each security over total x 100; checked rounded to 2 decimals | [L-REST-1-300](/kb/rules/l-rest-1-3/#l-rest-1-300), [L-REST-1-302](/kb/rules/l-rest-1-3/#l-rest-1-302) to [L-REST-1-303](/kb/rules/l-rest-1-3/#l-rest-1-303) |
| Exposure per security | (pledged by everyone + this document) x price within the cap | [L-REST-1-301](/kb/rules/l-rest-1-3/#l-rest-1-301) |
| Pledged quantity | pledged less released (approved) and sold, floored at zero per group | [L-REST-1-345](/kb/rules/l-rest-1-3/#l-rest-1-345) to [L-REST-1-346](/kb/rules/l-rest-1-3/#l-rest-1-346) |
| Folio pledged units | bucketed by loan or applicant, each floored at zero | [L-REST-1-178](/kb/rules/l-rest-1-2/#l-rest-1-178) to [L-REST-1-179](/kb/rules/l-rest-1-2/#l-rest-1-179), [L-REST-1-181](/kb/rules/l-rest-1-2/#l-rest-1-181) to [L-REST-1-182](/kb/rules/l-rest-1-2/#l-rest-1-182) |
| Folio check | compared at 9 decimals | [L-REST-1-184](/kb/rules/l-rest-1-2/#l-rest-1-184) |
| Lock-in | purchase date + lock-in days must not be after the pledge date | [L-REST-1-202](/kb/rules/l-rest-1-2/#l-rest-1-202) |
| Loan outstanding for collateral | formula depends on loan status and type | [L-REST-1-376](/kb/rules/l-rest-1-4/#l-rest-1-376) |
| Collateral valuation | value = price x quantity; allowed = value x loan to value; sell amount = value x sell LTV (100 if none) | [L-REST-1-374](/kb/rules/l-rest-1-4/#l-rest-1-374) to [L-REST-1-375](/kb/rules/l-rest-1-4/#l-rest-1-375), [L-REST-1-386](/kb/rules/l-rest-1-4/#l-rest-1-386) to [L-REST-1-387](/kb/rules/l-rest-1-4/#l-rest-1-387) |
| Current loan to value | loan amount / security value x 100, zero if no value | [L-REST-1-377](/kb/rules/l-rest-1-4/#l-rest-1-377) |
| Shortfall | outstanding less allowed, above zero at 6 decimals | [L-REST-1-381](/kb/rules/l-rest-1-4/#l-rest-1-381) |
| Release test | pending principal not above remaining value x loan to value (2 decimals) | [L-REST-1-336](/kb/rules/l-rest-1-3/#l-rest-1-336) |
| Sanctioned limit | sum of pledged quantity x price x loan to value | [L-REST-1-341](/kb/rules/l-rest-1-3/#l-rest-1-341), [L-REST-1-383](/kb/rules/l-rest-1-4/#l-rest-1-383) |
| Applicant pending principal | total payment less interest payable less principal paid | [L-REST-1-392](/kb/rules/l-rest-1-4/#l-rest-1-392) |
| Price validity | working days of the holiday list, ending 23:59:59 | [L-REST-1-321](/kb/rules/l-rest-1-3/#l-rest-1-321), [L-REST-1-325](/kb/rules/l-rest-1-3/#l-rest-1-325) |
| Amount to recover | shortfall + overdue dues + deductions + charges, or closure amount without a shortfall | [L-REST-1-357](/kb/rules/l-rest-1-3/#l-rest-1-357) |
| Cover per unit | price, or price less the part already counted by loan to value | [L-REST-1-358](/kb/rules/l-rest-1-3/#l-rest-1-358) |
| Sale proceeds | sold quantity x price; net = gross - deductions - charges | [L-REST-1-135](/kb/rules/l-rest-1-2/#l-rest-1-135), [L-REST-1-362](/kb/rules/l-rest-1-4/#l-rest-1-362) |
| Repayment type for proceeds | Normal, Pre Payment or Loan Closure | [L-REST-1-371](/kb/rules/l-rest-1-4/#l-rest-1-371) to [L-REST-1-372](/kb/rules/l-rest-1-4/#l-rest-1-372) |
| Manual charge | percent of pending principal, percent of closure payable, or flat | [L-REST-1-168](/kb/rules/l-rest-1-2/#l-rest-1-168) |
| Schedule preview | unsaved repayment schedule; money rounded to 2 decimals | [L-REST-1-165](/kb/rules/l-rest-1-2/#l-rest-1-165) |
| NAV date and price choice | latest positive NAV per pledged scheme; exact date match when filling | [L-REST-1-189](/kb/rules/l-rest-1-2/#l-rest-1-189), [L-REST-1-191](/kb/rules/l-rest-1-2/#l-rest-1-191) to [L-REST-1-192](/kb/rules/l-rest-1-2/#l-rest-1-192) |
| Dunning overdue amount | payable principal plus interest as of today | [L-REST-1-284](/kb/rules/l-rest-1-3/#l-rest-1-284) |
| Inclusive date range | both ends included | [L-REST-1-413](/kb/rules/l-rest-1-4/#l-rest-1-413) |

## Ledger postings

This package writes no ledger rows directly. It triggers documents and balance updates that other packages post.

| Event | Effect | Reversal | Rules |
|---|---|---|---|
| Manual charge | Sales invoice when loan accounting is on, else a Charges loan demand | Through that document | [L-REST-1-169](/kb/rules/l-rest-1-2/#l-rest-1-169) |
| Sale charge | Sales invoice (with accounting) or Charges demand, recorded on the sale | Cancelled with the sale | [L-REST-1-373](/kb/rules/l-rest-1-4/#l-rest-1-373), [L-REST-1-352](/kb/rules/l-rest-1-3/#l-rest-1-352) |
| Apply proceeds | Loan Repayments per disbursement, surplus returned | Cancelled newest first | [L-REST-1-368](/kb/rules/l-rest-1-4/#l-rest-1-368) to [L-REST-1-370](/kb/rules/l-rest-1-4/#l-rest-1-370), [L-REST-1-350](/kb/rules/l-rest-1-3/#l-rest-1-350) |
| Assignment submit or cancel | Loan maximum amount raised or lowered by direct update | Cancel lowers it | [L-REST-1-307](/kb/rules/l-rest-1-3/#l-rest-1-307) |
| Disbursement and repayment | Utilised and available security values move | The opposite movement on cancel | [L-REST-1-308](/kb/rules/l-rest-1-3/#l-rest-1-308) |
| Loan GL gate | No GL entries when accounting is off; imported documents of four types are skipped | Not applicable | [L-REST-1-279](/kb/rules/l-rest-1-3/#l-rest-1-279) |

## Validations by document

| Document | Refusals and checks | Rules |
|---|---|---|
| Loan Security, Loan Security Type | sell LTV not below loan to value | [L-REST-1-288](/kb/rules/l-rest-1-3/#l-rest-1-288), [L-REST-1-393](/kb/rules/l-rest-1-4/#l-rest-1-393) to [L-REST-1-394](/kb/rules/l-rest-1-4/#l-rest-1-394) |
| Loan Security Price | window order and overlap | [L-REST-1-310](/kb/rules/l-rest-1-3/#l-rest-1-310) to [L-REST-1-311](/kb/rules/l-rest-1-3/#l-rest-1-311) |
| Loan Security Price Update | unique, right type, positive price; no later price exists; NAV fetch preconditions | [L-REST-1-319](/kb/rules/l-rest-1-3/#l-rest-1-319), [L-REST-1-324](/kb/rules/l-rest-1-3/#l-rest-1-324), [L-REST-1-189](/kb/rules/l-rest-1-2/#l-rest-1-189) to [L-REST-1-190](/kb/rules/l-rest-1-2/#l-rest-1-190) |
| Loan Security Assignment | non-empty, unique, not disabled; quantity and price; concentration and exposure; booking capability; no cancel after release | [L-REST-1-297](/kb/rules/l-rest-1-3/#l-rest-1-297) to [L-REST-1-301](/kb/rules/l-rest-1-3/#l-rest-1-301), [L-REST-1-304](/kb/rules/l-rest-1-3/#l-rest-1-304) to [L-REST-1-305](/kb/rules/l-rest-1-3/#l-rest-1-305) |
| Pledge (mutual fund rows) | holding and purchase date, matching applicant and security, units within folio, lock-in, lien marked | [L-REST-1-197](/kb/rules/l-rest-1-2/#l-rest-1-197) to [L-REST-1-200](/kb/rules/l-rest-1-2/#l-rest-1-200), [L-REST-1-202](/kb/rules/l-rest-1-2/#l-rest-1-202), [L-REST-1-222](/kb/rules/l-rest-1-2/#l-rest-1-222) |
| Mutual Fund Holding | fixed identity while pledged, mutual fund scheme, minor or joint rules, unique folio, units not below pledged | [L-REST-1-171](/kb/rules/l-rest-1-2/#l-rest-1-171) to [L-REST-1-176](/kb/rules/l-rest-1-2/#l-rest-1-176) |
| Loan Security Release | unique rows, quantity, loan to value, folio units, still pledged, lien revoked | [L-REST-1-184](/kb/rules/l-rest-1-2/#l-rest-1-184), [L-REST-1-224](/kb/rules/l-rest-1-2/#l-rest-1-224), [L-REST-1-332](/kb/rules/l-rest-1-3/#l-rest-1-332), [L-REST-1-334](/kb/rules/l-rest-1-3/#l-rest-1-334) to [L-REST-1-336](/kb/rules/l-rest-1-3/#l-rest-1-336) |
| Loan Security Sale | sold items, proceeds, shortfall link and state, quantities, redemption, proceeds date | [L-REST-1-228](/kb/rules/l-rest-1-2/#l-rest-1-228), [L-REST-1-348](/kb/rules/l-rest-1-3/#l-rest-1-348), [L-REST-1-355](/kb/rules/l-rest-1-3/#l-rest-1-355), [L-REST-1-361](/kb/rules/l-rest-1-4/#l-rest-1-361), [L-REST-1-363](/kb/rules/l-rest-1-4/#l-rest-1-363) to [L-REST-1-364](/kb/rules/l-rest-1-4/#l-rest-1-364), [L-REST-1-366](/kb/rules/l-rest-1-4/#l-rest-1-366) |
| Proceeds | no open disbursement for charges; moratorium short payment; charge invoice without demand | [L-REST-1-368](/kb/rules/l-rest-1-4/#l-rest-1-368), [L-REST-1-371](/kb/rules/l-rest-1-4/#l-rest-1-371), [L-REST-1-373](/kb/rules/l-rest-1-4/#l-rest-1-373) |
| Sanctioned Loan Amount | one per applicant and company (applicant type is not compared) | [L-REST-1-396](/kb/rules/l-rest-1-4/#l-rest-1-396) |
| Dunning Rule | minimum days not above maximum | [L-REST-1-285](/kb/rules/l-rest-1-3/#l-rest-1-285) |
| Adapters and bureau | unknown or unset adapter, environment, address, credentials, public https link, consent | [L-REST-1-205](/kb/rules/l-rest-1-2/#l-rest-1-205), [L-REST-1-243](/kb/rules/l-rest-1-3/#l-rest-1-243), [L-REST-1-248](/kb/rules/l-rest-1-3/#l-rest-1-248) to [L-REST-1-251](/kb/rules/l-rest-1-3/#l-rest-1-251), [L-REST-1-258](/kb/rules/l-rest-1-3/#l-rest-1-258) to [L-REST-1-259](/kb/rules/l-rest-1-3/#l-rest-1-259), [L-REST-1-262](/kb/rules/l-rest-1-3/#l-rest-1-262), [L-REST-1-276](/kb/rules/l-rest-1-3/#l-rest-1-276) |
| Sample verification | input formats and OTP (test stand-ins) | [L-REST-1-270](/kb/rules/l-rest-1-3/#l-rest-1-270) to [L-REST-1-274](/kb/rules/l-rest-1-3/#l-rest-1-274) |

## Configuration switches

| Setting | Effect | Rules |
|---|---|---|
| Company enable_loan_accounting | invoice versus demand for charges; GL posting on or off | [L-REST-1-169](/kb/rules/l-rest-1-2/#l-rest-1-169), [L-REST-1-279](/kb/rules/l-rest-1-3/#l-rest-1-279), [L-REST-1-373](/kb/rules/l-rest-1-4/#l-rest-1-373) |
| Company accrual frequency, day count, restructure, consolidation, asynchronous reversal and collection fields | fields only defined here; behaviour in other packages | [L-REST-1-146](/kb/rules/l-rest-1-2/#l-rest-1-146) to [L-REST-1-147](/kb/rules/l-rest-1-2/#l-rest-1-147) |
| Lending Settings mutual_fund_registry_adapter | turns on registry actions, lien and redemption requirements | [L-REST-1-156](/kb/rules/l-rest-1-2/#l-rest-1-156), [L-REST-1-205](/kb/rules/l-rest-1-2/#l-rest-1-205) to [L-REST-1-207](/kb/rules/l-rest-1-2/#l-rest-1-207), [L-REST-1-222](/kb/rules/l-rest-1-2/#l-rest-1-222), [L-REST-1-224](/kb/rules/l-rest-1-2/#l-rest-1-224), [L-REST-1-228](/kb/rules/l-rest-1-2/#l-rest-1-228) |
| Lending Settings mutual_fund_nav_adapter | enables NAV fetch and daily NAV job | [L-REST-1-128](/kb/rules/l-rest-1-2/#l-rest-1-128), [L-REST-1-185](/kb/rules/l-rest-1-2/#l-rest-1-185) to [L-REST-1-186](/kb/rules/l-rest-1-2/#l-rest-1-186) |
| Lending Settings sale_charge | charge item, required when a sale has charges | [L-REST-1-348](/kb/rules/l-rest-1-3/#l-rest-1-348), [L-REST-1-373](/kb/rules/l-rest-1-4/#l-rest-1-373) |
| Loan Origination Settings credit_bureau_adapter | bureau provider | [L-REST-1-159](/kb/rules/l-rest-1-2/#l-rest-1-159), [L-REST-1-259](/kb/rules/l-rest-1-3/#l-rest-1-259) |
| Loan Origination Settings tax_id_verification_adapter, kyc_adapter, bank_verification_adapter, esign_adapter | verification providers and portal wording | [L-REST-1-160](/kb/rules/l-rest-1-2/#l-rest-1-160), [L-REST-1-276](/kb/rules/l-rest-1-3/#l-rest-1-276) to [L-REST-1-277](/kb/rules/l-rest-1-3/#l-rest-1-277) |
| Adapter settings enable_production, enable_sandbox, production_url, sandbox_url, timeout, extra_config | environment and HTTP behaviour | [L-REST-1-249](/kb/rules/l-rest-1-3/#l-rest-1-249) to [L-REST-1-252](/kb/rules/l-rest-1-3/#l-rest-1-252) |
| Loan Security Type price_validity_days; Loan Security Price Update holiday_list | price validity | [L-REST-1-314](/kb/rules/l-rest-1-3/#l-rest-1-314), [L-REST-1-325](/kb/rules/l-rest-1-3/#l-rest-1-325) |
| Loan Security Type max_single_security_pct, max_exposure_per_security | pledge limits | [L-REST-1-299](/kb/rules/l-rest-1-3/#l-rest-1-299) to [L-REST-1-301](/kb/rules/l-rest-1-3/#l-rest-1-301) |
| Loan Security Type is_mutual_fund, lock-in days on securities | mutual fund checks | [L-REST-1-196](/kb/rules/l-rest-1-2/#l-rest-1-196), [L-REST-1-203](/kb/rules/l-rest-1-2/#l-rest-1-203) |
| Loan Product write_off_amount | tolerance for closure from proceeds | [L-REST-1-371](/kb/rules/l-rest-1-4/#l-rest-1-371) |
| Hook lending_integration_adapters; developer mode | which adapters are registered | [L-REST-1-242](/kb/rules/l-rest-1-3/#l-rest-1-242) |

## Scheduled and background work

- Daily and long daily jobs, a monthly and hourly jobs are wired in hooks: telemetry capture, NAV update, accrual, demand, shortfall, classification, dunning, line of credit auto close, GL consolidation, statements, restructure limits, pending credit notes and cancelled GL entries [L-REST-1-138](/kb/rules/l-rest-1-2/#l-rest-1-138).
- Daily NAV update: one price update per security type and NAV date; failures are logged per date [L-REST-1-185](/kb/rules/l-rest-1-2/#l-rest-1-185), [L-REST-1-187](/kb/rules/l-rest-1-2/#l-rest-1-187), [L-REST-1-191](/kb/rules/l-rest-1-2/#l-rest-1-191) to [L-REST-1-192](/kb/rules/l-rest-1-2/#l-rest-1-192).
- Daily portfolio summary for telemetry [L-REST-1-411](/kb/rules/l-rest-1-4/#l-rest-1-411).
- Shortfall check queued on the long queue after price changes [L-REST-1-327](/kb/rules/l-rest-1-3/#l-rest-1-327); a repayment also updates the open shortfall [L-REST-1-378](/kb/rules/l-rest-1-4/#l-rest-1-378).

## Event wiring, installation and telemetry

- Sales Invoice, Company, Journal Entry, Custom Field and Days Past Due Log events [L-REST-1-139](/kb/rules/l-rest-1-2/#l-rest-1-139); accounting dimensions, repost and reconciliation lists [L-REST-1-141](/kb/rules/l-rest-1-2/#l-rest-1-141); ignored links and log retention [L-REST-1-142](/kb/rules/l-rest-1-2/#l-rest-1-142); portal menu and site hooks [L-REST-1-143](/kb/rules/l-rest-1-2/#l-rest-1-143); workflow task methods [L-REST-1-144](/kb/rules/l-rest-1-2/#l-rest-1-144).
- Install creates fields, reference types, rule scripts, reason codes, roles and workflows, adding only what is missing [L-REST-1-235](/kb/rules/l-rest-1-2/#l-rest-1-235) to [L-REST-1-236](/kb/rules/l-rest-1-2/#l-rest-1-236), [L-REST-1-238](/kb/rules/l-rest-1-2/#l-rest-1-238) to [L-REST-1-240](/kb/rules/l-rest-1-2/#l-rest-1-240); uninstall deletes the custom fields [L-REST-1-237](/kb/rules/l-rest-1-2/#l-rest-1-237), [L-REST-1-241](/kb/rules/l-rest-1-3/#l-rest-1-241).
- Shipped rule scripts, reason codes and roles [L-REST-1-150](/kb/rules/l-rest-1-2/#l-rest-1-150) to [L-REST-1-152](/kb/rules/l-rest-1-2/#l-rest-1-152). App tile permission [L-REST-1-412](/kb/rules/l-rest-1-4/#l-rest-1-412).
- Telemetry: skipped in install, migrate, test or when disabled [L-REST-1-397](/kb/rules/l-rest-1-4/#l-rest-1-397); only booleans, numbers and fixed vocabulary text are sent [L-REST-1-163](/kb/rules/l-rest-1-2/#l-rest-1-163), [L-REST-1-398](/kb/rules/l-rest-1-4/#l-rest-1-398); errors are swallowed [L-REST-1-399](/kb/rules/l-rest-1-4/#l-rest-1-399); milestones are claimed once [L-REST-1-401](/kb/rules/l-rest-1-4/#l-rest-1-401); first-time events only within 30 days of install and conversion after 14 days [L-REST-1-400](/kb/rules/l-rest-1-4/#l-rest-1-400), [L-REST-1-402](/kb/rules/l-rest-1-4/#l-rest-1-402) to [L-REST-1-403](/kb/rules/l-rest-1-4/#l-rest-1-403); events per document [L-REST-1-140](/kb/rules/l-rest-1-2/#l-rest-1-140), [L-REST-1-164](/kb/rules/l-rest-1-2/#l-rest-1-164), [L-REST-1-404](/kb/rules/l-rest-1-4/#l-rest-1-404) to [L-REST-1-410](/kb/rules/l-rest-1-4/#l-rest-1-410).

## Callable methods

| Method | Purpose | Rules |
|---|---|---|
| get_repayment_schedule | schedule preview, no permission check | [L-REST-1-165](/kb/rules/l-rest-1-2/#l-rest-1-165) |
| update_loan_security_price | bulk overwrite of prices | [L-REST-1-166](/kb/rules/l-rest-1-2/#l-rest-1-166) |
| get_due_details | dues of a loan as of a date | [L-REST-1-167](/kb/rules/l-rest-1-2/#l-rest-1-167) |
| apply_charge | manual charge | [L-REST-1-168](/kb/rules/l-rest-1-2/#l-rest-1-168) to [L-REST-1-169](/kb/rules/l-rest-1-2/#l-rest-1-169) |
| release_loan_security_assignment | mark an assignment Released | [L-REST-1-309](/kb/rules/l-rest-1-3/#l-rest-1-309) |
| get_securities (price update) | list securities | [L-REST-1-318](/kb/rules/l-rest-1-3/#l-rest-1-318) |
| fetch_latest_nav | NAV into a draft update | [L-REST-1-188](/kb/rules/l-rest-1-2/#l-rest-1-188) |
| get_pledged_security_qty | pledged quantity of a loan or applicant | [L-REST-1-342](/kb/rules/l-rest-1-3/#l-rest-1-342) |
| prefill_items, apply_proceeds (sale) | propose items; apply money | [L-REST-1-353](/kb/rules/l-rest-1-3/#l-rest-1-353) to [L-REST-1-356](/kb/rules/l-rest-1-3/#l-rest-1-356) |
| add_security (shortfall) | unsaved additional pledge | [L-REST-1-379](/kb/rules/l-rest-1-4/#l-rest-1-379) |
| adapter_choices (mutual fund), adapter_keys | adapter lists and setup flags | [L-REST-1-207](/kb/rules/l-rest-1-2/#l-rest-1-207), [L-REST-1-244](/kb/rules/l-rest-1-3/#l-rest-1-244) |
| send_holdings_otp, fetch_holdings, add_holdings | holdings import | [L-REST-1-210](/kb/rules/l-rest-1-2/#l-rest-1-210) to [L-REST-1-213](/kb/rules/l-rest-1-2/#l-rest-1-213) |
| request_lien, confirm_lien, revoke_lien, request_redemption | lien and redemption | [L-REST-1-217](/kb/rules/l-rest-1-2/#l-rest-1-217) to [L-REST-1-221](/kb/rules/l-rest-1-2/#l-rest-1-221), [L-REST-1-223](/kb/rules/l-rest-1-2/#l-rest-1-223), [L-REST-1-227](/kb/rules/l-rest-1-2/#l-rest-1-227) |
| Top pledged securities chart source | chart data | [L-REST-1-280](/kb/rules/l-rest-1-3/#l-rest-1-280) to [L-REST-1-281](/kb/rules/l-rest-1-3/#l-rest-1-281) |
| Workflow task Pull Credit Bureau Report | bureau pull | [L-REST-1-260](/kb/rules/l-rest-1-3/#l-rest-1-260) to [L-REST-1-264](/kb/rules/l-rest-1-3/#l-rest-1-264) |

Registry actions require write permission on the document by default [L-REST-1-208](/kb/rules/l-rest-1-2/#l-rest-1-208).

## Integrations

- Adapter base: registry per site, settings, sandbox or production, basic authentication, no retries, 30 second default timeout, rate limit error [L-REST-1-242](/kb/rules/l-rest-1-3/#l-rest-1-242) to [L-REST-1-243](/kb/rules/l-rest-1-3/#l-rest-1-243), [L-REST-1-247](/kb/rules/l-rest-1-3/#l-rest-1-247) to [L-REST-1-252](/kb/rules/l-rest-1-3/#l-rest-1-252).
- Call log with redaction of secrets and personal data [L-REST-1-158](/kb/rules/l-rest-1-2/#l-rest-1-158), [L-REST-1-265](/kb/rules/l-rest-1-3/#l-rest-1-265) to [L-REST-1-269](/kb/rules/l-rest-1-3/#l-rest-1-269).
- Credit bureau: consent from the originating lead, idempotent pull, report record and PDF [L-REST-1-253](/kb/rules/l-rest-1-3/#l-rest-1-253) to [L-REST-1-264](/kb/rules/l-rest-1-3/#l-rest-1-264). The download accepts only public https addresses, pins the vetted IP, follows at most 3 redirects and caps size [L-REST-1-255](/kb/rules/l-rest-1-3/#l-rest-1-255) to [L-REST-1-258](/kb/rules/l-rest-1-3/#l-rest-1-258).
- Verification contract and logged calls [L-REST-1-275](/kb/rules/l-rest-1-3/#l-rest-1-275) to [L-REST-1-278](/kb/rules/l-rest-1-3/#l-rest-1-278).
- Mutual fund registry and NAV contract [L-REST-1-204](/kb/rules/l-rest-1-2/#l-rest-1-204) to [L-REST-1-206](/kb/rules/l-rest-1-2/#l-rest-1-206), [L-REST-1-209](/kb/rules/l-rest-1-2/#l-rest-1-209).
- Sample adapters are test stand-ins, not behaviour to port [L-REST-1-157](/kb/rules/l-rest-1-2/#l-rest-1-157), [L-REST-1-161](/kb/rules/l-rest-1-2/#l-rest-1-161), [L-REST-1-229](/kb/rules/l-rest-1-2/#l-rest-1-229) to [L-REST-1-234](/kb/rules/l-rest-1-2/#l-rest-1-234), [L-REST-1-270](/kb/rules/l-rest-1-3/#l-rest-1-270) to [L-REST-1-274](/kb/rules/l-rest-1-3/#l-rest-1-274).

## India-specific behaviour

- Bureau pull and report carry the PAN [L-REST-1-253](/kb/rules/l-rest-1-3/#l-rest-1-253), [L-REST-1-263](/kb/rules/l-rest-1-3/#l-rest-1-263).
- Log redaction covers Aadhaar, PAN and similar keys [L-REST-1-158](/kb/rules/l-rest-1-2/#l-rest-1-158).
- Collateral features assume mutual fund folios with Statement of Account or demat holding, NAV and registry liens [L-REST-1-204](/kb/rules/l-rest-1-2/#l-rest-1-204), [L-REST-1-218](/kb/rules/l-rest-1-2/#l-rest-1-218).
- Provisioning configuration and IRAC wording are defined here as data only [L-REST-1-029](/kb/rules/l-rest-1-1/#l-rest-1-029), [L-REST-1-147](/kb/rules/l-rest-1-2/#l-rest-1-147).

## Reports and lists

This package's report behaviour is dashboards, charts and list colouring; no script report is described by these rules.

| Item | What it answers | Filters, columns and figures | Rules |
|---|---|---|---|
| Top 10 Pledged Loan Securities chart | most pledged securities | company filter; current pledged quantity sorted descending, first 10; bar = quantity x latest price | [L-REST-1-112](/kb/rules/l-rest-1-1/#l-rest-1-112), [L-REST-1-280](/kb/rules/l-rest-1-3/#l-rest-1-280) to [L-REST-1-281](/kb/rules/l-rest-1-3/#l-rest-1-281) |
| Daily portfolio summary | portfolio counts for telemetry | active, NPA, overdue loans; yesterday's disbursements, repayments, demands | [L-REST-1-411](/kb/rules/l-rest-1-4/#l-rest-1-411) |
| Dashboards | linked records of Bulk Repayment Log, Loan Security, Loan Security Type | link fields | [L-REST-1-282](/kb/rules/l-rest-1-3/#l-rest-1-282), [L-REST-1-291](/kb/rules/l-rest-1-3/#l-rest-1-291), [L-REST-1-395](/kb/rules/l-rest-1-4/#l-rest-1-395) |
| List colours and indicators | status at a glance | cases, assignments, releases, shortfalls | [L-REST-1-115](/kb/rules/l-rest-1-1/#l-rest-1-115), [L-REST-1-125](/kb/rules/l-rest-1-2/#l-rest-1-125), [L-REST-1-131](/kb/rules/l-rest-1-2/#l-rest-1-131), [L-REST-1-137](/kb/rules/l-rest-1-2/#l-rest-1-137) |
| Due details | dues as on a date | returned amounts | [L-REST-1-167](/kb/rules/l-rest-1-2/#l-rest-1-167) |

## Client-only behaviour

Form filters and buttons for holdings, cases, assignments, price updates, releases, sales and shortfalls [L-REST-1-111](/kb/rules/l-rest-1-1/#l-rest-1-111), [L-REST-1-113](/kb/rules/l-rest-1-1/#l-rest-1-113) to [L-REST-1-114](/kb/rules/l-rest-1-1/#l-rest-1-114), [L-REST-1-116](/kb/rules/l-rest-1-1/#l-rest-1-116), [L-REST-1-120](/kb/rules/l-rest-1-1/#l-rest-1-120) to [L-REST-1-124](/kb/rules/l-rest-1-2/#l-rest-1-124), [L-REST-1-126](/kb/rules/l-rest-1-2/#l-rest-1-126) to [L-REST-1-137](/kb/rules/l-rest-1-2/#l-rest-1-137). Pledge value and sale proceeds arithmetic also run in the browser [L-REST-1-118](/kb/rules/l-rest-1-1/#l-rest-1-118), [L-REST-1-135](/kb/rules/l-rest-1-2/#l-rest-1-135).

## Porting notes

**Framework assumptions**
- Document status drives everything; many status fields are written after submit or by direct database write, bypassing validation and hooks [L-REST-1-166](/kb/rules/l-rest-1-2/#l-rest-1-166), [L-REST-1-196](/kb/rules/l-rest-1-2/#l-rest-1-196), [L-REST-1-221](/kb/rules/l-rest-1-2/#l-rest-1-221), [L-REST-1-307](/kb/rules/l-rest-1-3/#l-rest-1-307), [L-REST-1-309](/kb/rules/l-rest-1-3/#l-rest-1-309), [L-REST-1-341](/kb/rules/l-rest-1-3/#l-rest-1-341).
- Computed (not stored) fields on Mutual Fund Holding [L-REST-1-170](/kb/rules/l-rest-1-2/#l-rest-1-170).
- Savepoints give per-call rollback for provider calls, file attachment and telemetry claims [L-REST-1-246](/kb/rules/l-rest-1-3/#l-rest-1-246), [L-REST-1-254](/kb/rules/l-rest-1-3/#l-rest-1-254), [L-REST-1-401](/kb/rules/l-rest-1-4/#l-rest-1-401).

**Concurrency**
- Loan rows and securities are locked, securities in name order [L-REST-1-306](/kb/rules/l-rest-1-3/#l-rest-1-306).
- The applicant record is used as a mutex [L-REST-1-343](/kb/rules/l-rest-1-3/#l-rest-1-343).
- Release save locks the loan [L-REST-1-328](/kb/rules/l-rest-1-3/#l-rest-1-328); holdings are locked during checks [L-REST-1-171](/kb/rules/l-rest-1-2/#l-rest-1-171), [L-REST-1-200](/kb/rules/l-rest-1-2/#l-rest-1-200).
- Price update locks securities and prices [L-REST-1-324](/kb/rules/l-rest-1-3/#l-rest-1-324); sale status is read with a lock before applying proceeds [L-REST-1-355](/kb/rules/l-rest-1-3/#l-rest-1-355).

**Performance**
- Pledged quantity is derived by aggregating documents on every check [L-REST-1-345](/kb/rules/l-rest-1-3/#l-rest-1-345) to [L-REST-1-346](/kb/rules/l-rest-1-3/#l-rest-1-346).
- Price changes recalculate limits of every holder unless skipped [L-REST-1-310](/kb/rules/l-rest-1-3/#l-rest-1-310), and queue a full shortfall run [L-REST-1-327](/kb/rules/l-rest-1-3/#l-rest-1-327).

**Fragile areas to decide on before re-implementing**
- Updating a submitted assignment on a Sanctioned loan adds the whole available value to the loan maximum again each time [L-REST-1-305](/kb/rules/l-rest-1-3/#l-rest-1-305).
- The price overlap check looks only at whether another window starts or ends inside the new one, so an existing window that contains the new one passes [L-REST-1-311](/kb/rules/l-rest-1-3/#l-rest-1-311).
- The release action for an assignment checks neither status nor loan [L-REST-1-309](/kb/rules/l-rest-1-3/#l-rest-1-309).
- The bulk price API skips validation and the sanctioned limit refresh [L-REST-1-166](/kb/rules/l-rest-1-2/#l-rest-1-166).
- The schedule preview makes no permission check [L-REST-1-165](/kb/rules/l-rest-1-2/#l-rest-1-165).
- Shortfall records are saved with applicant type Customer whatever the loan's applicant type; loan level ones carry no applicant [L-REST-1-385](/kb/rules/l-rest-1-4/#l-rest-1-385).
- A repayment reduces a shortfall by principal paid, not by the change in allowed collateral [L-REST-1-378](/kb/rules/l-rest-1-4/#l-rest-1-378).
- The applicant level check counts pending principal of Disbursed and Partially Disbursed loans only, so Active loans are left out [L-REST-1-382](/kb/rules/l-rest-1-4/#l-rest-1-382), [L-REST-1-392](/kb/rules/l-rest-1-4/#l-rest-1-392).
- Netting per applicant can let releases of one loan offset pledges of another [L-REST-1-346](/kb/rules/l-rest-1-3/#l-rest-1-346).
- The browser truncates post haircut amounts; keep client and server rounding aligned [L-REST-1-118](/kb/rules/l-rest-1-1/#l-rest-1-118), [L-REST-1-304](/kb/rules/l-rest-1-3/#l-rest-1-304).
- Loan Import Details amount fields carry a currency reference string as default [L-REST-1-031](/kb/rules/l-rest-1-1/#l-rest-1-031).

## Open questions

- Is the repeated increase of the loan maximum amount on update after submit intended [L-REST-1-305](/kb/rules/l-rest-1-3/#l-rest-1-305)?
- No shipped workflow transition reaches KYC Complete [L-REST-1-153](/kb/rules/l-rest-1-2/#l-rest-1-153).
- Are the items under "Fragile areas" intended behaviour or defects? The code alone does not say.
- Behaviour of the accrual, demand, classification, dunning, consolidation and statement jobs belongs to other packages [L-REST-1-138](/kb/rules/l-rest-1-2/#l-rest-1-138).
- The approval step is described by two rules, [L-REST-1-338](/kb/rules/l-rest-1-3/#l-rest-1-338) for its trigger and [L-REST-1-339](/kb/rules/l-rest-1-3/#l-rest-1-339) for its effect.

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/l-rest-1-1/) | L-REST-1-001 to L-REST-1-120 |
| [Part 2](/kb/rules/l-rest-1-2/) | L-REST-1-121 to L-REST-1-240 |
| [Part 3](/kb/rules/l-rest-1-3/) | L-REST-1-241 to L-REST-1-360 |
| [Part 4](/kb/rules/l-rest-1-4/) | L-REST-1-361 to L-REST-1-413 |
