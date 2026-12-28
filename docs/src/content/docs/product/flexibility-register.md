---
title: "Flexibility register"
description: "Every older refusal found on the sector, workflow, compliance and platform pages, with what the system does now under the flexibility principle."
sidebar:
  order: 7
---

This page lists every statement on the sector, workflow, compliance, platform and product pages where the system used to refuse, block or hold something, and what it does now. The revisions were made on 27 December 2026 under the [flexibility principle](/product/flexibility-principle/). Each row's tag also appears on the page it came from, at the place that changed.

The register has 391 entries from 52 pages. The decisions taken on the core and module pages are on their own pages: [module decisions](/modules/open-decisions/) and [finance core decisions](/domain-specs/open-decisions/).

| Kind | Entries | What it means |
|---|---|---|
| Statutory check | 170 | The system used to refuse because the law would not accept the document. It now warns and shows the consequence; the user decides. Checks that protect a patient, money held for a client or subscriber, a lender or a donor ask for a reason. |
| Business rule | 95 | A limit, ceiling, sequence or match. Now a check at level warn that the entity may raise. |
| Missing set-up | 47 | Something was not configured. The event now goes on to a named holding place and an exception asks someone to clear it. |
| Approval | 20 | The product required a second person. The default is now ask for a reason; approval is an option the entity may set. |
| Close or filing gate | 15 | A step had to be complete before a close or a filing. Now a check at level ask for a reason. |
| Closed date | 4 | A date in a closed or locked period. Never refused: it posts on the date for someone with the right, otherwise in the first open period. |
| Second way offered | 7 | Only one way was offered where two are legitimate. Both are offered now, with a default. |
| Kept | 33 | The refusal stays, because going on would break one of the five things that stay firm. The reason is in the row. |

Facts about what the law, a government portal or a bank does were not changed and are not listed. Limits on what an AI agent may do on its own, security controls and input validation were left as they are.

## Changes dated 28 December 2026

The rows below this section keep the wording of 27 December. Where this table names a row, the table states the current behaviour.

| Earlier row | Current behaviour |
|---|---|
| SWEEP-SEC1-28, SWEEP-SEC1-57, SWEEP-SEC2-8, SWEEP-SEC2-41, SWEEP-SEC2-44, SWEEP-SEC4-45 | Level warn, and an entry on the [owner's daily exception list](/workflows/reporting/#daily-and-month-end-views), in place of ask for a reason. These checks protect only the business itself. The entity may raise them [decision OPUS-12]. |
| SWEEP-SEC1-8, for a fuel dip variation only | The same change. Its other cases stay at ask for a reason [decision OPUS-12]. |
| SWEEP-SEC3-11, for a new driver advance over an unsettled trip and a lost driver advance only | The same change. Its other cases stay at ask for a reason [decision OPUS-12]. |
| SWEEP-SEC4-1, for cash and count differences only | The same change. Refunds without a bill, waivers and claims on others stay at ask for a reason [decision OPUS-12]. |
| SWEEP-SEC4-18, for shift and trip close only | The same change. Other close checks stay at ask for a reason [decision OPUS-12]. |
| SWEEP-SEC5-32, for a missing tag, and SWEEP-SEC5-35, for a price concession | The same change. Metal held by a karigar and scheme refunds stay at ask for a reason [decision OPUS-12]. |
| SWEEP-SEC1-3, SWEEP-SEC2-47 | Confirmed. A feed message that misses its own control totals is kept as evidence and is not posted until it is corrected, by the source or by a person. A settlement statement entered by a person may still carry its difference on an explicit unassigned line, with a reason [decision OPUS-15]. |

## Sector packs

### [sectors/agri-and-commodity-trade](/sectors/agri-and-commodity-trade/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-SEC4-1 | Approval the product required, or a flat bar, on waivers, refunds, returns, counts, write-offs, shares and cash differences | Default is ask for a reason; the entity may set ask for approval, or for returns a voucher limit. | Approval |
| SWEEP-SEC4-2 | Sale without fertiliser authorisation, or food bill printing without an FSSAI number, was blocked | Check at level warn with the consequence; the sale or bill goes through, with an exception where the number is missing. | Statutory check |
| SWEEP-SEC4-3 | Agency supply routed with registration required | The invoice posts; the user is told registration is required, at level warn. | Statutory check |
| SWEEP-SEC4-4 | Market-yard sale with no market fee rate on file was refused | Billed with the latest earlier rate marked provisional, else no fee line marked undetermined; exception; fee may be entered by hand. | Missing set-up |
| SWEEP-SEC4-5 | Cash receipts, loans, payments and deposits over statutory limits were refused or blocked | Check at level warn showing the bar or disallowance; a user who goes on posts the entry, which shows on the exception list. | Statutory check |
| SWEEP-SEC4-6 | Departing from the pack tax treatment (rate, exemption, export mark, rent GST, blocked refund) was refused | Pack treatment is the default; departing from it is a check at level warn with the consequence shown. | Statutory check |
| SWEEP-SEC4-7 | Releasing, selling or loading more than the recorded stock, or an unknown serial, was refused | Check at level warn; the negative balance, or serial marked not yet received, shows as an exception. A serial already sold and not returned is not recorded as sold twice: the line goes through with the serial to be confirmed. | Business rule |
| SWEEP-SEC4-8 | Pledged quantity could not be released without the lender release | Check at level ask for a reason by default; the release and reason show on the exception list; a lender release is never invented. The entity may raise it to ask for approval or stop. | Statutory check |
| SWEEP-SEC4-9 | Purchase or bill held from final posting or printing until an invoice reference number existed | It warns and posts at e-invoice status pending with an exception; the number comes only from the portal. | Statutory check |
| SWEEP-SEC4-10 | Fertiliser invoice held when the PoS sale failed | The invoice stands with an exception and is not treated as subsidised until the PoS confirms. | Statutory check |

### [sectors/automobile-dealers-and-workshops](/sectors/automobile-dealers-and-workshops/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-SEC3-1 | Marking a vehicle delivered without temporary or permanent registration recorded. | Delivery is a check at level warn showing the statutory consequence; the user may go on. | Statutory check |
| SWEEP-SEC3-2 | Saving a second unit in open stock with the same chassis or engine number. | Kept: the second unit is not saved. | Kept |
| SWEEP-SEC3-3 | Billing a vehicle not in stock, including a unit marked stolen. | Check at level warn; the unit is marked not yet received, as with negative stock. A unit already billed is not billed again unless that sale is reversed; a stolen unit is first taken back into stock. | Business rule |
| SWEEP-SEC3-4 | Computed tax or credit treatment fixed by the pack, with credit or exemption blocked. | Pack treatment is the default; a person may override with a reason, recorded, as the tax engine already allows. | Statutory check |
| SWEEP-SEC3-5 | Recording cash at or above a statutory cash limit. | Check at level warn with the consequence; cash that moved is recorded and flagged. | Statutory check |
| SWEEP-SEC3-6 | Billing the customer on job card lines other than paid or insurer. | Default stays; billing another line type is a check at level warn. | Business rule |
| SWEEP-SEC3-7 | Posting a manufacturer scheme payout before it is classified. | Unclassified payout posts to unassigned postings with an exception asking for the class. | Missing set-up |
| SWEEP-SEC3-8 | Taking both tax credit and depreciation on the same tax amount. | One tax amount is counted once, in the depreciation base or in credit; claiming the other is a check at level warn and moves it by a new entry. | Statutory check |
| SWEEP-SEC3-9 | Receiving a vehicle whose chassis differs from the manufacturer invoice. | Warn; default holds in transit, but the user may receive the actual chassis, listed as an exception. | Business rule |

### [sectors/chit-funds-and-nidhi-companies](/sectors/chit-funds-and-nidhi-companies/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-SEC5-1 | Draw refused until sanction, registration, security and commencement certificate were recorded. | Check at level ask for a reason by default (F10) showing what the law requires; no number is made up. | Statutory check |
| SWEEP-SEC5-2 | Group terms, aggregate chit amount or bids above the legal or agreed ceilings. | Check at level warn showing the limit. | Statutory check |
| SWEEP-SEC5-3 | Draw without two subscribers could not close; tie without a recorded lot. | Check at level warn; the failure or missing lot is recorded. | Statutory check |
| SWEEP-SEC5-4 | Payment to a prized subscriber held until security or deduction. | Check at level ask for a reason by default, showing what the law expects; reason, user and time on the exception list; the entity may raise it to ask for approval or stop. | Statutory check |
| SWEEP-SEC5-5 | Releasing or transferring chit money for a use not permitted. | Check at level ask for a reason by default, showing that it is subscribers' money and what the law forbids; reason, user and time on the exception list; the entity may raise it to ask for approval or stop. | Statutory check |
| SWEEP-SEC5-6 | Held contribution payable only to the removed subscriber. | Owed to the removed subscriber, and the page says the law has it paid only to that subscriber; paying anyone else is a check at level ask for a reason by default, showing whose money it is; the entity may raise it to ask for approval or stop. | Statutory check |
| SWEEP-SEC5-7 | Consolidated claim on a defaulter without a written demand. | Check at level warn. | Statutory check |
| SWEEP-SEC5-8 | Dividend blocked until reserve transfer posted; reserve use needed approval. | Each is a check at level warn. | Statutory check |
| SWEEP-SEC5-9 | Deletion of chit, identity or transaction records within the retention period. | Kept: deletion within retention stays blocked. | Kept |
| SWEEP-SEC5-10 | Deposits, loans, admissions or transfers for ineligible or incompletely documented members. | Check at level warn showing the rule; a missing identity proof stays on the exception list. | Statutory check |
| SWEEP-SEC5-11 | Creating a current account or unregulated deposit product was impossible. | Not offered by default; creating one is a check at level warn. | Statutory check |
| SWEEP-SEC5-12 | Deposits or loans beyond the NOF multiple, NDH-4 bar, term or rate limits. | Check at level ask for a reason by default (F10) showing the bar in law. | Statutory check |
| SWEEP-SEC5-13 | Brokerage or incentive payment for deposits or loans. | Check at level warn. | Statutory check |
| SWEEP-SEC5-14 | Loans over slab, without security, or beyond tenor, value or rate limits. | Check at level ask for a reason, because it protects depositors (rule F10); a liquid deposit shortfall is shown before lending. | Statutory check |
| SWEEP-SEC5-15 | Dividend above ceiling; branches outside the permitted conditions. | Check at level warn. | Statutory check |
| SWEEP-SEC5-16 | Cash receipts, payments, loans or repayments at or above statutory limits. | Check at level warn showing the consequence; the entry saves; related receipts are still counted together. | Statutory check |
| SWEEP-SEC5-17 | Breaking unencumbered deposits required a recorded approval. | Approval is still expected; breaking without one is a check at level ask for a reason by default (F10) and is flagged. | Statutory check |

### [sectors/clinics-hospitals-and-diagnostics](/sectors/clinics-hospitals-and-diagnostics/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-SEC2-1 | Cash receipt at or above the statutory limit | Check at level warn with the legal consequence; the receipt saves; related receipts are still counted together. | Statutory check |
| SWEEP-SEC2-2 | Receipt or collection without PAN or Form 97 | Check at level warn; it goes through and stays on the exception list until captured. | Statutory check |
| SWEEP-SEC2-3 | Billing clerk changing an item GST treatment | Rule pack gives the default; a permitted user may change it, at level warn showing the tax effect. | Statutory check |
| SWEEP-SEC2-4 | Exempting cosmetic surgery without a restorative ground | Taxable by default; marking exempt without a ground is a check at level warn. | Statutory check |
| SWEEP-SEC2-5 | Taking input credit the law or rate condition denies | Not taken by default; claiming it is a check at level warn. | Statutory check |
| SWEEP-SEC2-6 | Cash deposit or refund held until the accountant classifies it | Warns and posts as a deposit or refund; an exception asks for classification. | Statutory check |
| SWEEP-SEC2-7 | Refund without second-user approval or before the supplier refund | Check at level ask for a reason; approval is an option the entity may set. | Approval |
| SWEEP-SEC2-8 | Closing the day before counter and shift reconciliation | Check at level ask for a reason. | Close or filing gate |
| SWEEP-SEC2-9 | Claim states skipped or taken out of order | Check at level warn. | Business rule |
| SWEEP-SEC2-10 | Closing a settlement with an unexplained amount | Ask for a reason; the amount posts to the unassigned postings account with an exception. | Close or filing gate |
| SWEEP-SEC2-11 | Creating a referral commission payout | Check at level ask for a reason by default, showing what the conduct regulation forbids; the entity may raise it to ask for approval or stop. | Statutory check |
| SWEEP-SEC2-12 | Selling, dispatching or restocking expired or recalled stock | Check at level ask for a reason by default, showing what the law forbids; the entity may raise it to ask for approval or stop. Returning such stock to the supplier or writing it off is not checked. | Statutory check |
| SWEEP-SEC2-13 | Billing above ceiling price, MRP or pro-rata price | Check at level ask for a reason by default (F10) showing the excess. | Statutory check |
| SWEEP-SEC2-14 | Booking a purchase line without a credit-use tag | Line is taken as common use and an exception asks for the tag. | Missing set-up |
| SWEEP-SEC2-15 | Entry without a fund or department | Entity default, else blank, with an exception; the entry is never stopped. | Missing set-up |
| SWEEP-SEC2-16 | Package bill without a room component value | Warns, raises an exception for the value and lets the bill go through. | Missing set-up |
| SWEEP-SEC2-17 | Write-off only with approval | Ask for a reason by default; approval is an option the entity may set. | Approval |
| SWEEP-SEC2-27 | Stock, issue or purchase line missing batch, licence or serial details | Accepted, marked "not recorded" and raised as an exception until completed. | Missing set-up |
| SWEEP-SEC2-51 | Sale, cost or charge line without a file or episode | Accepted and raised as an exception until linked. | Missing set-up |
| SWEEP-SEC2-61 | Moving a deposit to income other than through a bill | Check at level ask for a reason by default; the entity may raise it to ask for approval or stop. | Business rule |

### [sectors/construction-and-real-estate](/sectors/construction-and-real-estate/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-SEC3-10 | Electing composition for a works contractor. | Not on by default; choosing it is a check at level warn saying eligibility was not checked. | Statutory check |
| SWEEP-SEC3-11 | Actions needing approved measurements, an approval or an accountant sign-off. | Default level ask for a reason; approval by a named person is an option the entity may set. | Approval |
| SWEEP-SEC3-12 | Billing cumulative quantity above the approved BOQ without a variation. | Check at level warn. | Business rule |
| SWEEP-SEC3-13 | Releasing retention without a recorded certificate or event. | Check at level warn. | Business rule |
| SWEEP-SEC3-14 | Classifying government earthwork without a recorded earthwork share. | Bill goes through at the general works rate, marked for review, with an exception. | Missing set-up |
| SWEEP-SEC3-15 | Using GST TDS credit not yet matched to the deductor statement. | Check at level warn showing the consequence. | Statutory check |
| SWEEP-SEC3-16 | Billing before the client-material value setting is chosen. | Bill goes through with the material left out, marked provisional, with an exception. | Missing set-up |
| SWEEP-SEC3-17 | Posting a project line without project and cost code. | Posts with the default cost centre if any; an exception asks for project and code. | Missing set-up |
| SWEEP-SEC3-18 | Recognising developer revenue before approvals and the three guidance-note tests pass. | Excluded from the run by default; including it is a check at level warn showing the statement effect. | Statutory check |
| SWEEP-SEC3-19 | Correcting one contract without reversing the whole revenue run. | Whole-run reversal is the default; a single contract may be corrected by a new linked adjustment with a reason, counted by later runs and reversals. | Second way offered |
| SWEEP-SEC3-20 | Booking a unit in a project that needs RERA registration and has none. | Check at level ask for a reason by default (F10); the statutory consequence is shown. | Statutory check |
| SWEEP-SEC3-21 | Using a different land value without an advice reference. | Check at level warn. | Statutory check |
| SWEEP-SEC3-22 | Taking a buyer advance above the RERA limit without a registered agreement. | Check at level ask for a reason by default (F10); the statutory consequence is shown. | Statutory check |
| SWEEP-SEC3-23 | Project account withdrawal without certificates or above the certified percentage. | Check at level ask for a reason, shown before any payment instruction is sent. | Statutory check |
| SWEEP-SEC3-24 | Paying site cess again after the client deducted it. | Paying above the remaining liability is a check at level warn. | Business rule |
| SWEEP-SEC3-25 | An agent posting or filing without a person approving. | Kept: how far an agent may act on its own is an access matter. | Kept |
| SWEEP-SEC3-26 | Reducing tax by credit note after the time limit. | Default is no tax reversal or a financial credit note; a tax credit note is a check at level warn. | Statutory check |

### [sectors/ecommerce-and-d2c-sellers](/sectors/ecommerce-and-d2c-sellers/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-SEC1-1 | Output-tax reversal without a valid credit note | None proposed; a manual one by a permitted user is a warning | Statutory check |
| SWEEP-SEC1-2 | Posting an order line with an unmapped listing code | Order kept as draft with exception; user may post without stock movement; never a default item | Missing set-up |
| SWEEP-SEC1-3 | Posting a settlement whose lines do not add to net | Kept unposted; user may post difference to unassigned postings with reason; feed control totals still refused | Business rule |
| SWEEP-SEC1-4 | Line with an unknown deduction code | Posts to unassigned postings, tax undetermined, exception | Missing set-up |
| SWEEP-SEC1-5 | Supplies barred to enrolled unregistered or composition profiles | Check at level warn with the consequence; user may go on | Statutory check |
| SWEEP-SEC1-6 | Rule 14B registration conditions enforced | Home-state, operator-sale and one-per-state conditions are warnings | Statutory check |
| SWEEP-SEC1-7 | Tax adjustment on a credit note after the time limit | Proposed without tax; adding it is warned; note stands in the books | Statutory check |
| SWEEP-SEC1-8 | Approval required before deduction notes post, and other second-person requirements | Level ask for a reason; approval is an option the entity may set | Approval |
| SWEEP-SEC1-9 | UPI receipt treated as sales without a matched order | Unallocated advance with exception; sale without order allowed after a warning | Business rule |
| SWEEP-SEC1-10 | Dispatch or check-out without an e-invoice, e-way bill or recipient GSTIN | Check at level warn with the consequence; numbers only from the portal | Statutory check |
| SWEEP-SEC1-11 | Cash receipt at or above the statutory limit | Check at level warn showing the law; receipt may be recorded | Statutory check |
| SWEEP-SEC1-12 | Settlement file held until all orders are imported | File taken in; lines without orders stay unmatched with exception | Missing set-up |
| SWEEP-SEC1-13 | Second settlement of one order rejected as duplicate | Same line counted once; a differing second line is a warning | Business rule |

### [sectors/education-and-trusts](/sectors/education-and-trusts/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-SEC2-18 | Concession without an approver | Ask for a reason; approval by a named approver is an option. | Approval |
| SWEEP-SEC2-19 | Raising a locked coaching fee or billing material separately | Not done by default; doing it is a check at level warn. | Statutory check |
| SWEEP-SEC2-20 | Advance fee beyond the current semester or year | Check at level warn. | Statutory check |
| SWEEP-SEC2-21 | Reducing caution money by refund slabs | Slabs are not applied; reducing by hand is a check at level ask for a reason by default; the entity may raise it to ask for approval or stop. | Statutory check |
| SWEEP-SEC2-22 | Tax adjustment on a credit note after the time limit | No tax adjustment by default; choosing one is a check at level warn. | Statutory check |
| SWEEP-SEC2-23 | Restricted fund payment outside purpose or balance without approver | Ask for a reason; approval is an option the entity may set. | Approval |
| SWEEP-SEC2-24 | Receipts, payments or transfers against foreign contribution rules | Check at level ask for a reason by default, showing the legal consequence; receipts are recorded, with an FCRA exception. The entity may raise it to ask for approval or stop. | Statutory check |
| SWEEP-SEC2-25 | Changing a fund type or purpose only with approval | Ask for a reason and keep history; approval is an option. | Approval |
| SWEEP-SEC2-26 | Holding an undirected donation only per approval | User holds it as restricted or general with a reason; treating it as corpus early warns. | Approval |
| SWEEP-SEC2-62 | Recording a corpus donation before direction or investment is held | Recorded at once; an exception asks for what is missing. | Missing set-up |

### [sectors/exporters-of-goods](/sectors/exporters-of-goods/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-SEC1-14 | Incentive accrual with no valid scheme parameter | Nothing accrues by itself; exception; hand entry with a reason allowed | Missing set-up |
| SWEEP-SEC1-15 | Export invoice or document without a valid IEC | Check at level warn with the consequence | Statutory check |
| SWEEP-SEC1-16 | LUT-route invoice without a current LUT | Check at level warn; IGST route offered | Statutory check |
| SWEEP-SEC1-17 | Ineligible goods on a refund route | Check at level warn; duty goods left out by default; user told before sending | Statutory check |
| SWEEP-SEC1-18 | Shipping bill quantities above invoiced quantities | Check at level warn | Business rule |
| SWEEP-SEC1-19 | Closing a realisation entry without a bank reference | Check at level warn; listed as not confirmed by the bank | Business rule |
| SWEEP-SEC1-20 | New export order while an entry is over one year past due | Check at level warn showing the restriction | Statutory check |
| SWEEP-SEC1-21 | Zero-rating an SEZ supply without authorised-operation evidence | Check at level warn with exception; pack proposes tax for unauthorised use | Statutory check |
| SWEEP-SEC1-22 | Posting an unmatched imported line | Kept with exception until matched or posted by a user to unassigned postings | Missing set-up |
| SWEEP-SEC1-23 | Allocating a third-party receipt before AD permission | Receipt posts; allocation is a check at level warn | Statutory check |

### [sectors/hotels-and-lodging](/sectors/hotels-and-lodging/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-SEC1-24 | Offering the higher rate with credit at or below the slab | Lower rate applied; a person may override with a reason after a warning | Statutory check |
| SWEEP-SEC1-25 | Meal plan treatment without a recorded tax opinion | Other setting allowed; check at level warn | Statutory check |
| SWEEP-SEC1-26 | Integrated tax on lodging for an out-of-State company | Not switched by itself; setting it by hand is warned | Statutory check |
| SWEEP-SEC1-27 | Opt-in outside the window or status change mid-year | Checks at level warn; statutory dates are the default | Statutory check |
| SWEEP-SEC1-28 | Night audit close with open arrivals, check-outs or outlet postings | Check at level ask for a reason | Close or filing gate |
| SWEEP-SEC1-29 | Entry into a locked day, period or adopted year | Right holder posts on the date; others in first open period, linked, with note | Closed date |
| SWEEP-SEC1-30 | PMS file rejected for a missing account mapping | Line posts to unassigned postings with exception; total and repeat-date refusals stay | Missing set-up |
| SWEEP-SEC1-31 | Paying a commission invoice before it is matched | Check at level warn | Business rule |
| SWEEP-SEC1-32 | City ledger transfer above the credit limit needs approval | Check at level warn; entity may raise to approval | Business rule |
| SWEEP-SEC1-33 | City ledger transfer without an active account | Posts to walk-in customer account with exception | Missing set-up |
| SWEEP-SEC1-34 | Settling a bill without PAN or declaration | Check at level warn; bill settles with exception | Statutory check |
| SWEEP-SEC1-35 | Posting another seller's sale or price as hotel revenue | Not done by itself; a user who does so is warned | Business rule |
| SWEEP-SEC1-36 | Claiming input credit treated as blocked or above the cap | Blocked or capped by default; a person may override with reason after warning | Statutory check |
| SWEEP-SEC1-37 | Check-in without identity and nationality | Check at level warn with exception; access controls unchanged | Statutory check |
| SWEEP-SEC1-38 | Unregistered homestay past the limit until GSTIN is given | Bookings recorded with warning and exception; section 9(5) no longer applied by default | Statutory check |
| SWEEP-SEC1-39 | Day-use room without a recorded method setting | Charge as billed is tested; exception asks for the setting | Missing set-up |
| SWEEP-SEC1-40 | Cashier changing tax on a damage recovery | Tax rule by default; change by hand is warned and needs a reason | Business rule |

### [sectors/housing-societies-and-clubs](/sectors/housing-societies-and-clubs/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-SEC1-41 | Fund use, waiver or rate without a resolution reference | Check at level ask for a reason by default (F10); the consequence is shown. | Business rule |
| SWEEP-SEC1-42 | Tax position or counting default changed without adviser approval | Dated record with reason; level ask for a reason; approval optional | Approval |
| SWEEP-SEC1-43 | Arrears interest above the legal cap | Cap is the default; higher rate or other basis is a warning | Statutory check |
| SWEEP-SEC1-44 | Bill run blocked by one unit with missing data | Other units billed; that bill kept as draft with exception | Missing set-up |
| SWEEP-SEC1-45 | Sinking or repair contribution below the minimum | Check at level warn | Statutory check |
| SWEEP-SEC1-46 | Receipt allocation fixed to the stated order | Stated order by default; other allocation after a warning | Second way offered |
| SWEEP-SEC1-47 | Fund use above the fund balance | Check at level ask for a reason by default (F10); the consequence is shown; levy or another fund offered. | Business rule |
| SWEEP-SEC1-48 | Transfer premium above limit, donation, or premium on exempt transfers | Check at level warn; zero premium stays the default | Statutory check |
| SWEEP-SEC1-49 | Tax report blocked by an untagged income account | Report produced at level ask for a reason; untagged shown separately with exception | Close or filing gate |
| SWEEP-SEC1-50 | Payment without the authorised signatories | KEPT. An access right the entity sets | Kept |

### [sectors/insurance-and-financial-product-agents](/sectors/insurance-and-financial-product-agents/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-SEC5-18 | Second broker for an authorised person on the same exchange. | Check at level warn saying the exchange would not approve it. | Statutory check |
| SWEEP-SEC5-19 | Records without ARN, EUIN, POSP identity or salesperson tagging. | Record saves, marked incomplete, with an exception until completed. | Missing set-up |
| SWEEP-SEC5-20 | Netting recoveries or tax into commission income was refused. | Posted separately by default; booking net is a check at level warn. | Business rule |
| SWEEP-SEC5-21 | Upfront commission type and presumptive computation could not be set up or offered. | Not offered by default; choosing either is a check at level warn. | Statutory check |
| SWEEP-SEC5-22 | Recovery had to link to an original payout. | An untraceable recovery saves unlinked with an exception. | Missing set-up |
| SWEEP-SEC5-23 | Sub-agent recovery only where the terms allow. | Proposed only where terms allow; entering one otherwise is a check at level warn. | Business rule |
| SWEEP-SEC5-24 | Tax-reducing credit note after the time limit. | No tax reduction by default, and the page says the law allows the reduction only within the time limit; a tax credit note is a check at level warn. | Statutory check |
| SWEEP-SEC5-25 | Tax treatment, rate or document type fixed by the rule pack with no hand change. | Rule pack gives the default; changing it by hand is a check at level warn. | Statutory check |
| SWEEP-SEC5-26 | POSP treatment had no default and no behaviour while unset. | Document saves marked tax undetermined, with an exception. | Missing set-up |
| SWEEP-SEC5-27 | Payout released only after the principal paid. | Default stays; releasing earlier is a check at level warn. | Business rule |
| SWEEP-SEC5-28 | Paying a sub-distributor without a valid ARN. | Check at level warn. | Statutory check |
| SWEEP-SEC5-29 | Client receipts towards investments, premiums, loans or trades refused. | Check at level ask for a reason by default, showing whose money it is; if taken, it posts as money owed to the principal; the entity may raise it to ask for approval or stop. | Statutory check |
| SWEEP-SEC5-30 | Client broking charges and commission rebates refused. | Check at level warn showing what the rule forbids. | Statutory check |
| SWEEP-SEC5-31 | Broker remuneration where agency commission is payable. | Check at level warn. | Statutory check |
| SWEEP-SEC5-32 | Write-offs and losses needed approval. | Ask for a reason; approval is an option the entity may set. | Approval |
| SWEEP-SEC5-33 | Posting trail to a closed entity after the date of death. | Not posted by default; doing it by hand is a check at level warn. | Business rule |

### [sectors/jewellery](/sectors/jewellery/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-SEC5-34 | Last-in-first-out not offered. | Offered with a warning; statutory statements are marked. | Second way offered |
| SWEEP-SEC5-35 | Unapproved rates, branch overrides, concessions and scheme refunds needed approval. | Ask for a reason; approval is an option the entity may set. | Approval |
| SWEEP-SEC5-36 | Metal item without fineness refused. | Kept as draft with an exception; movements record fine weight as not determined. | Missing set-up |
| SWEEP-SEC5-37 | Tag whose net weight differs from gross less stone weight refused. | Kept: input whose three figures disagree is returned for correction. | Kept |
| SWEEP-SEC5-38 | Bill refused without an approved rate for the date. | Latest earlier rate, marked provisional; with none ever, user enters one or bill is kept as draft. | Missing set-up |
| SWEEP-SEC5-39 | Unmarked gold article blocked from sale in a hallmarking district. | Check at level warn showing what the law forbids. | Statutory check |
| SWEEP-SEC5-40 | Second sale of the same tag. | Kept: one piece is sold once unless a return or reversal brings it back. | Kept |
| SWEEP-SEC5-41 | Old gold from a business seller held before posting. | Posts with no automatic reverse charge; an exception asks for tax review. | Business rule |
| SWEEP-SEC5-42 | Margin scheme allowed only for eligible unmelted second-hand pieces. | Offered by default only for those; other use is a check at level warn. | Statutory check |
| SWEEP-SEC5-43 | Booked rate limited to the booked weight. | Default stays; using it on excess weight is a check at level warn. | Business rule |
| SWEEP-SEC5-44 | Long scheme tenure, cash payout with return and forfeiture refused. | Check at level ask for a reason by default (F10) showing the law. | Statutory check |
| SWEEP-SEC5-45 | Bill above the PAN limit refused without PAN or Form 97. | Check at level warn; it posts and stays on the exception list until captured. | Statutory check |
| SWEEP-SEC5-46 | Walk-in identity capture required. | Check at level warn; stays on the exception list until captured. | Statutory check |
| SWEEP-SEC5-47 | Karigar receipt that does not add up refused. | Ask for a reason; difference held as unaccounted metal, value on unassigned postings, with an exception. | Business rule |
| SWEEP-SEC5-48 | No e-way bill could be raised for excluded jewellery. | None raised; a user asking is told before sending; movement goes ahead. | Statutory check |
| SWEEP-SEC5-49 | Gold metal loan tenor beyond the limit refused. | Check at level warn. | Statutory check |

### [sectors/manufacturing-and-job-work](/sectors/manufacturing-and-job-work/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-SEC3-27 | Posting a job-work movement with a challan missing mandatory fields. | Check at level warn; movement posts, challan kept for completion with an exception. | Statutory check |
| SWEEP-SEC3-28 | Recording a job-work extension beyond the maximum. | Check at level warn showing the statutory consequence. | Statutory check |
| SWEEP-SEC3-29 | Posting a deemed supply without a person with rights accepting it. | Kept: the system proposes the tax event and a person accepts it, as with overhead allocation. | Kept |
| SWEEP-SEC3-30 | Supplying from or selling scrap at job worker premises outside the statutory conditions. | Check at level warn showing the condition; the user may go on. | Statutory check |
| SWEEP-SEC3-31 | Keeping loss above the planned norm out of abnormal loss. | Abnormal loss is the default; the user may reclassify any loss with a reason. | Business rule |
| SWEEP-SEC3-32 | Writing down materials when the finished product sells at or above cost. | No write-down proposed by default; a manual one is a check at level warn. | Statutory check |
| SWEEP-SEC3-33 | Posting a backdated cost difference into a closed period. | Actor with the right posts on the date; others post in the first open period, linked, with a note. | Closed date |
| SWEEP-SEC3-34 | Changing a customer-funded tool treatment after first posting. | Check at level warn; a new entry is posted and history is unchanged. | Business rule |
| SWEEP-SEC3-35 | Export without tax with no undertaking recorded for the year. | Check at level warn showing the statutory consequence. | Statutory check |
| SWEEP-SEC3-36 | Accruing RoDTEP after its notified end. | Not accrued by default; a manual accrual is a check at level warn. | Statutory check |
| SWEEP-SEC3-37 | Spreading fixed overhead over actual units when output is low. | Check at level warn; statutory statements are marked. | Statutory check |
| SWEEP-SEC3-38 | Inter-State sale by a composition dealer. | Warn with the restriction; the user may go on. | Statutory check |

### [sectors/petrol-pumps-and-fuel-stations](/sectors/petrol-pumps-and-fuel-stations/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-SEC1-51 | Valuation method fixed once per entity | Change allowed and posts a revaluation | Second way offered |
| SWEEP-SEC1-52 | Outlet-to-outlet transfer and purchase from another supplier | Check at level warn showing the guideline | Business rule |
| SWEEP-SEC1-53 | Sales from a nozzle with lapsed verification, bad seal or failed test | Check at level ask for a reason, because it protects the motorist (rule F10); sales counted from totaliser; exception until cleared | Statutory check |
| SWEEP-SEC1-54 | Sale refused with no tax regime, or tax model unanswered | Recorded with tax undetermined and exception | Missing set-up |
| SWEEP-SEC1-55 | Shift cannot close without readings at a price change | Closes; litres priced provisionally at shift-start price; later correction | Missing set-up |
| SWEEP-SEC1-56 | Totaliser mismatch or break without an approved event | Warning or exception; only an incomputable nozzle is kept as draft | Business rule |
| SWEEP-SEC1-57 | Shift close with tenders or cash count missing | Check at level ask for a reason; difference never posts to sales | Close or filing gate |
| SWEEP-SEC1-58 | Sale taking book stock negative is queued | Posts with warning, provisional value and exception | Business rule |
| SWEEP-SEC1-59 | Load held for density difference | Posts marked not cleared; warning and exception | Business rule |
| SWEEP-SEC1-60 | Short-load claim without both signatures | Check at level warn | Business rule |
| SWEEP-SEC1-61 | Sales during decanting without meter readings | Check at level warn; received quantity provisional | Business rule |
| SWEEP-SEC1-62 | Credit sale failing limit, overdue or vehicle check needs named approver | Check at level warn; entity may raise to approval | Business rule |
| SWEEP-SEC1-63 | Duplicate credit slip number | KEPT. Two documents cannot share one identity | Kept |
| SWEEP-SEC1-64 | Clearing tender accounts other than by settlement line | Manual clearing is a check at level warn | Business rule |
| SWEEP-SEC1-65 | Credit working held when excise is not known | Marked provisional; using it in a return asks for a reason | Close or filing gate |
| SWEEP-SEC1-66 | Slip above a temporary supply cap refused | Check at level warn when the parameter is on | Statutory check |
| SWEEP-SEC1-67 | Posting a tank gain only after checks | Posting before the check is warned | Business rule |

### [sectors/pharmacy-and-pharma-distribution](/sectors/pharmacy-and-pharma-distribution/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-SEC2-28 | Selling a drug class without a live branch licence | Check at level warn showing what the law requires. | Statutory check |
| SWEEP-SEC2-29 | Wholesale sale to a buyer with no licence number | Check at level warn. | Statutory check |
| SWEEP-SEC2-30 | Prescription billing with no supervising pharmacist | Check at level ask for a reason by default; non-prescription items sell without one. The entity may raise it to ask for approval or stop. | Statutory check |
| SWEEP-SEC2-31 | Scheduled drug line without prescriber, patient or prescription | Check at level ask for a reason by default; the register entry is marked incomplete until filled. The entity may raise it to ask for approval or stop. | Statutory check |
| SWEEP-SEC2-32 | Billing a one-time prescription again or beyond its repeats | Check at level ask for a reason by default; the entity may raise it to ask for approval or stop. | Statutory check |
| SWEEP-SEC2-33 | Substituting on a scheduled prescription line | Check at level ask for a reason by default; the screen says why. The entity may raise it to ask for approval or stop. | Statutory check |
| SWEEP-SEC2-34 | Scheduled drug supply without a signed order reference | Check at level warn. | Statutory check |
| SWEEP-SEC2-35 | Stocking or billing free samples at a licensed counter | Kept out by default; moving or billing them is a check at level warn. | Statutory check |
| SWEEP-SEC2-36 | Return with an unmatched batch without a named approver | Ask for a reason; a named approver is an option. | Approval |
| SWEEP-SEC2-37 | Composition or unregistered returner using other documents | Circular documents offered; another document is a check at level warn. | Statutory check |
| SWEEP-SEC2-38 | Despatch or sale over credit limit or overdue days | Check at level warn. | Business rule |
| SWEEP-SEC2-39 | Tax or input credit under composition | None by default; charging or claiming is a check at level warn. | Statutory check |
| SWEEP-SEC2-40 | Taking unbilled scheme units into stock | Held as excess receipt by default; user may take them in at nil cost with a warning. | Business rule |

### [sectors/printing-and-packaging](/sectors/printing-and-packaging/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-SEC5-50 | Classification override needed a named reviewer. | Ask for a reason; reviewer is an option the entity may set. | Approval |
| SWEEP-SEC5-51 | Billing outside quantity tolerance needed approval. | Ask for a reason; approval is an option the entity may set. | Approval |
| SWEEP-SEC5-52 | Every production order had to have a job card. | Cost without a card is accepted against the order, with an exception. | Missing set-up |
| SWEEP-SEC5-53 | Excess wastage had to post to abnormal loss. | Default stays with a reason asked; user may reclassify with a reason. | Business rule |
| SWEEP-SEC5-54 | Every purchase had to carry a credit-use tag. | Untagged is taken as common use, with an exception. | Missing set-up |
| SWEEP-SEC5-55 | Election job not released without declaration; imprint check. | Check at level warn; stays on the exception list until filed. | Statutory check |
| SWEEP-SEC5-56 | Block on dealing with a party without portal registration. | Check at level warn; the entity may raise it. | Statutory check |
| SWEEP-SEC5-57 | Small supplier due date capped at the payment days. | Default stays; a later date is a check at level warn with exposure shown. | Statutory check |

### [sectors/real-estate-brokers](/sectors/real-estate-brokers/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-SEC4-11 | Client money: own use, overdrawing a principal, fee without authority, deposit move without signed statement | Each is a check at level ask for a reason by default; a negative principal balance shows on the exception list. The entity may raise it to ask for approval or stop. | Business rule |
| SWEEP-SEC4-12 | Invoicing or booking without valid RERA agent or project registration was refused or blocked | Check at level warn with the consequence shown; the invoice still posts. | Statutory check |
| SWEEP-SEC4-13 | Multi-State property fee could not be invoiced until areas were recorded | Kept as a draft with an exception, or the user enters the split by hand with a reason. | Missing set-up |
| SWEEP-SEC4-14 | Composition supplier was refused an inter-State sale | Bill of supply with no tax by default; charging tax or selling inter-State is a check at level warn. | Statutory check |
| SWEEP-SEC4-15 | Tax-reducing credit note after the cut-off was refused or not offered | Credit without tax reduction by default; a tax-reducing note is a check at level warn, consequence shown before sending. | Statutory check |
| SWEEP-SEC4-16 | Staff incentives could not go through sub-brokerage | Payroll by default; sub-brokerage is a check at level warn. | Business rule |
| SWEEP-SEC4-17 | Worksheet stopped for a non-resident seller or landlord | Warns, leaves tax blank, marks for the accountant and raises an exception; amount may be entered by hand. | Business rule |
| SWEEP-SEC4-18 | Deal, shift, trip or period close was stopped, or mandatory, until checks were complete | Close checks at level ask for a reason. | Close or filing gate |
| SWEEP-SEC4-19 | Deletion of transaction and identity records within the retention period stays blocked | Kept: deletion within retention stays blocked. | Kept |
| SWEEP-SEC4-20 | Disputed broker shares were frozen until the owner recorded the split rule | Shares marked disputed; paying one first is a check at level warn. | Business rule |
| SWEEP-SEC4-21 | Prorating a part-month rent limit required the accountant | Not prorated by default; prorating is a check at level warn that states the month or part of a month test, marked for the accountant. | Statutory check |

### [sectors/restaurants-and-food-service](/sectors/restaurants-and-food-service/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-SEC2-41 | Void or complimentary item without an approver | Ask for a reason; approval is an option; stock is still consumed. | Approval |
| SWEEP-SEC2-42 | Declaring a stand-alone restaurant as specified premises | Check at level warn showing that the law does not allow it. | Statutory check |
| SWEEP-SEC2-43 | Applying a GST rate to alcoholic liquor | Check at level warn. | Statutory check |
| SWEEP-SEC2-44 | Closing a shift with unbilled KOT lines without approval | Ask for a reason; approval is an option. | Close or filing gate |
| SWEEP-SEC2-45 | Number series blocked for a missing FSSAI number | Document prints without it, with a warning and an exception. | Missing set-up |
| SWEEP-SEC2-46 | Configuring an automatic service charge | None by default; configuring one is a check at level warn. | Statutory check |
| SWEEP-SEC2-47 | Payout statement whose lines do not add to net | Kept unposted with the difference shown; a user may post the difference to unassigned postings with a reason. Feed control totals still refuse. | Business rule |
| SWEEP-SEC2-48 | Transfer valued at cost to a GSTIN without full credit | Valuation-rule value by default; cost is a check at level warn. | Statutory check |
| SWEEP-SEC2-49 | Dispatch above the threshold without an e-way bill | Check at level warn, told before dispatch; no number is invented. | Statutory check |
| SWEEP-SEC2-50 | Electing composition with liquor items active | Check at level warn showing that the law does not allow it. | Statutory check |
| SWEEP-SEC2-63 | Billing a line that has no order | Check at level warn. | Business rule |

### [sectors/retail-counter-and-chains](/sectors/retail-counter-and-chains/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-SEC4-22 | Billing above MRP or a reduced price was refused, with no override | Check at level ask for a reason showing the breach, because it protects the consumer (rule F10); the entity may raise it. | Statutory check |
| SWEEP-SEC4-23 | Store was mandatory on every income, stock and tender line | A missing store takes the entity default, else stays blank, with an exception. | Missing set-up |
| SWEEP-SEC4-24 | Tax invoice required buyer details above the threshold | Missing detail is a check at level warn; the bill goes through with an exception. | Statutory check |
| SWEEP-SEC4-25 | Invoice numbers over the maximum length were not allowed | A longer series is a check at level warn that shows the sixteen-character legal limit; numbers stay unique. | Statutory check |
| SWEEP-SEC4-26 | Bill refused when tenders did not equal the total | Shortfall posts to the customer or walk-in account with exception; excess is change or advance. | Missing set-up |
| SWEEP-SEC4-27 | Only one open shift per counter | One open shift per counter is the default; opening a second is a check at level warn, with no cash counted twice. | Business rule |
| SWEEP-SEC4-28 | UPI or card receipt had to carry a provider reference | Missing reference is a check at level warn. | Business rule |
| SWEEP-SEC4-29 | Output tax could not be reduced until the buyer reversal was evidenced | Provisional by default; taking the reduction earlier is a check at level warn. | Statutory check |
| SWEEP-SEC4-30 | Credit limit, overdue and bill-count breaches blocked or held orders | Check at level warn; the entity may raise it to stop. | Business rule |
| SWEEP-SEC4-31 | Voucher or gift card could not be redeemed beyond its balance | Check at level warn; negative balance shows on the exception list; the same redemption is never counted twice. | Business rule |
| SWEEP-SEC4-32 | Lapsed voucher value moved to income only on a dated policy | Moving it without a dated policy is a check at level warn. | Business rule |
| SWEEP-SEC4-33 | Claim closed only against credit note, replacement or write-off | Closing without one is a check at level warn. | Business rule |
| SWEEP-SEC4-34 | Scale barcode refused when the item is not weighed | Counter warns and asks the cashier to confirm item and quantity. | Business rule |
| SWEEP-SEC4-35 | Earlier write-off reversed only with evidence | Reversing without evidence is a check at level warn; default stays stock gain. | Business rule |

### [sectors/salons-gyms-and-membership-businesses](/sectors/salons-gyms-and-membership-businesses/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-SEC4-36 | Brand or card redemption by another legal seller needed legal approval first | Check at level warn when no legal view or approval is recorded. | Statutory check |
| SWEEP-SEC4-37 | Plan with no type or no term was refused | Sale goes through; money held unreleased in deferred revenue with an exception until set. | Missing set-up |
| SWEEP-SEC4-38 | Redemption refused for expired, frozen, cancelled or used plan without authorised override | Check at level warn; the person or caller may go on. | Business rule |
| SWEEP-SEC4-39 | Plan freeze limits enforced, and booked sessions had to be cancelled first | Check at level warn; the system offers to cancel the bookings. | Business rule |
| SWEEP-SEC4-40 | Debit above mandate maximum or past validity is not sent | Kept: the mandate is the customer permission to debit; nothing beyond it is drawn. | Kept |
| SWEEP-SEC4-41 | Debit date had to allow the pre-debit notice period | Earlier date is a check at level warn; the user is told before sending. | Statutory check |

### [sectors/services-and-professional-firms](/sectors/services-and-professional-firms/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-SEC5-58 | No time booking until the engagement fields are set. | Time is accepted with an exception until the engagement is completed. | Missing set-up |
| SWEEP-SEC5-59 | Billing an approved time entry twice. | Kept: one entry is billed once unless the invoice is cancelled. | Kept |
| SWEEP-SEC5-60 | Milestone invoice held without acceptance evidence unless an authorised user overrode. | Ask for a reason; approval is an option the entity may set. | Approval |
| SWEEP-SEC5-61 | Billing above an engagement cap refused. | Bills to cap by default; billing above is a check at level warn. | Business rule |
| SWEEP-SEC5-62 | No revenue before completion under completed service contract. | Schedule posts none; posting by hand is a check at level warn. | Business rule |
| SWEEP-SEC5-63 | Expenses had to be classified before invoicing. | Unclassified is treated as part of value, with an exception. | Missing set-up |
| SWEEP-SEC5-64 | Pure-agent tag refused without authorisation or above cost. | Check at level warn; part of value is the default. | Statutory check |
| SWEEP-SEC5-65 | Property location had to be entered. | Recipient location used provisionally, with an exception. | Missing set-up |
| SWEEP-SEC5-66 | Export marking refused when the export tests fail. | Taxed by default; marking export anyway is a check at level warn. | Statutory check |
| SWEEP-SEC5-67 | Zero-rated invoice refused without an LUT. | Check at level warn with the tax consequence; no reference is made up. | Statutory check |
| SWEEP-SEC5-68 | Client money payment below a zero balance refused. | Check at level ask for a reason by default, showing the consequence; negative balance shows on the exception list; the entity may raise it to ask for approval or stop. | Statutory check |
| SWEEP-SEC5-69 | Client money transfer without tag or consent, or into loan accounts, refused. | Check at level ask for a reason by default, showing the rule; reason, user and time on the exception list; the entity may raise it to ask for approval or stop. | Statutory check |
| SWEEP-SEC5-70 | Staffing invoice could only be built from approved attendance and payroll. | Default stays; raising it before they are ready is a check at level warn. | Business rule |

### [sectors/textile-and-garment-trade](/sectors/textile-and-garment-trade/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-SEC3-39 | Billing a stitched or multi-piece set before its classification is reviewed. | Bills at the HSN rate, marked not reviewed, with an exception. | Missing set-up |
| SWEEP-SEC3-40 | Bale invoice quantity differing from the sum of piece lengths. | Check at level warn. | Business rule |
| SWEEP-SEC3-41 | Valuing an unmatched return before review. | Received at the current item value as provisional, with an exception until reviewed. | Missing set-up |
| SWEEP-SEC3-42 | Posting a receipt before discount and interest are approved or waived. | Receipt posts without discount or interest and is listed for a choice. | Business rule |
| SWEEP-SEC3-43 | Tax credit note without evidence the buyer reversed credit. | Check at level warn showing the statutory consequence. | Statutory check |
| SWEEP-SEC3-44 | Raising a challan or invoice past credit limit or overdue without a named override. | Check at level warn; override recorded. | Business rule |
| SWEEP-SEC3-45 | Extending or passing the six-month invoicing date for goods on approval. | The statutory date does not move; a later invoice date is a check at level warn. | Statutory check |
| SWEEP-SEC3-46 | Billing or posting a line whose tax treatment awaits review. | Goes through at a provisional or marked treatment with an exception. | Missing set-up |
| SWEEP-SEC3-47 | E-way bill requests outside what the portal accepts, including duplicates and late extensions. | User is told before sending; the document stands; no number is invented. | Statutory check |
| SWEEP-SEC3-48 | Setting up an agent supplying for others without a GSTIN. | Check at level warn; record saved and listed. | Statutory check |
| SWEEP-SEC3-49 | Booking both a seller credit note and a buyer return invoice for one return. | Kept: one return is counted once. | Kept |
| SWEEP-SEC3-50 | Returned stock rejoining saleable stock before grading. | Moving or selling ungraded stock is a check at level warn. | Business rule |
| SWEEP-SEC3-51 | Keeping MSME payment terms longer than the statutory cap in the master. | Terms are kept as typed; the statutory due date is capped and the difference flagged. | Statutory check |
| SWEEP-SEC3-52 | Preparing an inverted duty refund where inputs do not carry the higher rate. | Check at level warn showing the statutory consequence. | Statutory check |
| SWEEP-SEC3-53 | Dispatching without the required e-invoice reference or e-way bill. | Check at level warn showing the consequence; no reference number is made up. | Statutory check |

### [sectors/transport-and-logistics](/sectors/transport-and-logistics/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-SEC3-54 | Issuing a freight document without common carrier registration. | Check at level warn showing the statutory consequence. | Statutory check |
| SWEEP-SEC3-55 | Billing freight without proof of delivery. | Check at level warn. | Business rule |
| SWEEP-SEC3-56 | Applying a transporter deduction benefit when the statutory conditions are not met. | Not applied by default; applying it is a check at level warn showing the consequence. | Statutory check |
| SWEEP-SEC3-57 | Issuing a lorry receipt before the goods forwarding note is captured. | Check at level warn; note stays open for completion and listed. | Statutory check |
| SWEEP-SEC3-58 | Changing freight term after issue without authorisation or losing the old value. | Kept: the right to amend is a permission and the old value is history. | Kept |
| SWEEP-SEC3-59 | Recording a forward charge option filed outside its window. | Check at level warn showing the statutory consequence. | Statutory check |
| SWEEP-SEC3-60 | Settling a carrier claim above the liability cap. | Capped by default with excess disputed; settling above is a check at level warn. | Statutory check |
| SWEEP-SEC3-61 | Recipient posting reverse charge against a forward charge invoice. | Check at level warn; going on replaces the invoice's forward charge tax with reverse charge by a new entry, so the tax is counted once. | Statutory check |

### [sectors/travel-agents-and-tour-operators](/sectors/travel-agents-and-tour-operators/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-SEC2-52 | Invoicing before the file facts are recorded | Check at level warn with an exception; no exemption assumed. | Business rule |
| SWEEP-SEC2-53 | Posting a service item with no agent or principal status | Posts to the unassigned postings account with an exception. | Missing set-up |
| SWEEP-SEC2-54 | A second sale record for the same ticket number | Kept: one ticket is one identity; reissue, refund and exchange are linked events. | Kept |
| SWEEP-SEC2-55 | Closing a file with unmatched items without approval | Ask for a reason; approval is an option. | Close or filing gate |
| SWEEP-SEC2-56 | Mixing valuation methods in a year without approval | Ask for a reason; accountant approval is an option. | Approval |
| SWEEP-SEC2-57 | Issuing a package invoice without the inclusive-gross wording | Check at level warn showing the effect on the rate. | Statutory check |
| SWEEP-SEC2-58 | Pure agent line without authorisation or supplier proof | Check at level warn. | Statutory check |
| SWEEP-SEC2-59 | Applying inbound exemption without the conditions | Not applied by default; applying it is a check at level warn. | Statutory check |
| SWEEP-SEC2-60 | Money changing without licence, or changing the locked valuation option | Each is a check at level warn; the option is kept for the year by default. | Statutory check |

### [sectors/wholesale-and-distribution](/sectors/wholesale-and-distribution/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-SEC4-42 | Post-dated cheque posted only on or after its date | Default unchanged; posting earlier is a check at level warn. | Business rule |
| SWEEP-SEC4-43 | Fraction of a piece refused | Check at level warn. | Business rule |
| SWEEP-SEC4-44 | E-way bill generation on an over-age document was refused | User is told before sending that the portal will not accept it; the document stays in the books. | Statutory check |
| SWEEP-SEC4-45 | Salesman cash limit, and reconciliation mandatory before the next trip | Over limit is warn; starting a trip unreconciled is ask for a reason. | Close or filing gate |
| SWEEP-SEC4-46 | Dealer benefit could not be released before tax deduction | Releasing without deduction is a check at level warn. | Statutory check |

## Workflows, scenarios and reports

### [reports/financial-statements](/reports/financial-statements/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-WF-20 | Sharing or issuing a report or statement that fails a check was blocked | Shown with the fault or difference; sharing or issuing it is a check at level ask for a reason. | Close or filing gate |
| SWEEP-WF-21 | The first period could not close with an opening difference | Check at level ask for a reason by default. | Close or filing gate |

### [workflows/budgets-and-forecasts](/workflows/budgets-and-forecasts/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-WF-1 | Budget control defaulted to Block on the annual limit and refused until the budget was revised | Levels are off to stop; default warn on both limits. Stop or approval applies only where the entity sets it. | Business rule |
| SWEEP-WF-2 | Saving a budget line with an amount of zero or less was refused | Zero or less is a check at level warn. Accounts and dimensions outside the entity are still refused. | Business rule |
| SWEEP-WF-3 | A second overlapping budget for the same key was refused | Check at level warn; the budget leaving more remaining applies. One controlling version per budget. | Business rule |
| SWEEP-WF-4 | Activating a budget below the amount already used was refused by default | Check at level warn; the shortfall is recorded. | Business rule |
| SWEEP-WF-5 | Period shares not totalling the annual amount blocked save and approval | Check at level warn; the annual test uses the annual amount, the monthly test the entered shares. | Business rule |
| SWEEP-WF-6 | A multi-year budget with one total was refused | Kept as a draft controlling nothing until yearly amounts are entered, with an exception. | Missing set-up |
| SWEEP-WF-7 | A policy controlling commitments but not actual postings was refused | Check at level warn. | Business rule |

### [workflows/expenses-and-reimbursements](/workflows/expenses-and-reimbursements/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-WF-8 | Missing receipts and restricted items read as mandatory or rejected | Every expense policy rule is a check at level warn; the entity may raise it. | Business rule |
| SWEEP-WF-9 | Claims had to be approved by a manager before posting | Default is ask for approval by someone other than the claimant, as a separation of duties; the entity may lower it to ask for a reason. | Kept |

### [workflows/finance-routines](/workflows/finance-routines/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-WF-10 | Unexplained debits had to wait for a bill before booking | Parked with a task by default; booking earlier is a check at level warn. | Business rule |
| SWEEP-WF-11 | Open items could read as blocking filing or close | By default open items do not stop a filing: filing, closing or unlocking with items or differences open is a check at level ask for a reason; the entity may raise it. | Close or filing gate |
| SWEEP-WF-27 | Kept: payment release, filing and sending outside the business need a person or standing rule | Unchanged; this limits what agents do and who may act. | Kept |

### [workflows/purchase-scenarios](/workflows/purchase-scenarios/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-WF-22 | Input credit was blocked, held or released only after conditions | Pending by default; claiming earlier or against a restriction is a check at level warn. A credit already claimed on the same document is never claimed again. | Statutory check |
| SWEEP-WF-23 | A duplicate asset serial number was rejected | Check at level ask for a reason. | Business rule |
| SWEEP-WF-24 | Kept: posting one event, redemption, payment, import or reversal twice | Still impossible, because it counts the same event twice. | Kept |
| SWEEP-WF-26 | Kept: bank changes wait for review; vendor editor and payment approver differ | Unchanged; a fraud and access control. | Kept |

### [workflows/reporting](/workflows/reporting/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-WF-28 | Kept: malformed report definitions, unregistered functions and out-of-scope figures are refused | Unchanged; invalid input, security and access controls. | Kept |

### [workflows/sales-scenarios](/workflows/sales-scenarios/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-WF-12 | Tax treatments and documents the law would not accept were stopped, blocked or rejected | Check at level warn with the consequence shown; the user may go on. One tax amount still sits in the depreciation base or in credit, never both (P08). | Statutory check |
| SWEEP-WF-13 | A reason, field, evidence or supporting check was required before going on | Missing reason, evidence or input is a check at level warn. | Business rule |
| SWEEP-WF-14 | Adding or booking again an amount already counted through another record was prevented or rejected | Matched by default, and a matched event is never counted twice. Where the user says a look-alike is a different event, it posts as a check at level warn. Tax added twice to an inclusive ticket, and collections booked as own revenue, are checks at level warn. | Business rule |
| SWEEP-WF-15 | Over-applying an advance or over-reversing a sale was blocked or capped | Over-applying an advance is level warn and capped at the unapplied balance; over-reversing a sale is level ask for a reason with the tax reversed capped at the original less earlier notes. The same application is never posted twice. | Business rule |
| SWEEP-WF-16 | Approval, a reviewer or sign-off was required before going on | Default is ask for a reason; approval or a second person is an option the entity may set. | Approval |
| SWEEP-WF-17 | Issue or dispatch was held when registration or a transport record was missing | Document stands, marked unregistered; release is a warning with the portal consequence. No number is invented. | Statutory check |
| SWEEP-WF-18 | Period gaps, overlaps, negative voucher balances, over-allocation and odd revaluations were rejected | Check at level warn. Input service distribution is capped at the pool; a valuation journal never posts the invoice tax again; the same input credit is never both distributed and claimed directly. | Business rule |
| SWEEP-WF-19 | Cancelling a reminder notice with collected charges was refused | Ask for a reason; the collected charge documents are cancelled or credited and the collected amount becomes an unallocated customer credit, counted once. | Business rule |
| SWEEP-WF-25 | Kept: the filed version and issued numbers are frozen | Changes are made by new entries, never by editing the filed or issued record. | Kept |

## Compliance, adaptability and multi-entity

### [adaptability/change-playbooks](/adaptability/change-playbooks/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-CMP-25 | Deferred validation that stops blocking | Check set to off, or inform | Statutory check |

### [adaptability/extensibility](/adaptability/extensibility/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-CMP-26 | Statutory validations and locked settings that cannot be changed | Customisation cannot remove the check or record; check is at warn and the user may go on | Statutory check |
| SWEEP-CMP-27 | Sandboxed function runs only after review | KEPT. Security control on running code | Kept |
| SWEEP-CMP-28 | Field tightening not allowed until a migration check passes | Show affected records; warn; posted values never cut or rounded | Business rule |

### [adaptability/rule-packs](/adaptability/rule-packs/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-CMP-29 | Staying on an expired statutory version | Check at level warn with the effect on statutory reports | Statutory check |

### [compliance/calendar](/compliance/calendar/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-CMP-1 | Out-of-order filing steps blocked where the portal would block them | Warn with the consequence; where the portal would reject, the user is told before sending | Statutory check |

### [compliance/company-law-and-entities](/compliance/company-law-and-entities/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-CMP-2 | Accounting method limited by the entity type | The profile shows the method the law expects; another choice is a check at warn | Statutory check |

### [compliance/gst](/compliance/gst/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-CMP-3 | Unregistered covered invoice not final and not sent to the customer | Posts, stays pending with an exception; sending it is a warning; the number comes only from the portal | Statutory check |
| SWEEP-CMP-4 | Creating back-dated documents too old to register | Warn; user told before sending that the portal will not register it; document stands in the books | Statutory check |
| SWEEP-CMP-5 | Credit denied on a tax component claimed in depreciation | Law stated as fact; one tax amount is counted once, in the depreciation base or in credit; claiming the second is a check at warn, and going on moves the tax by a new entry | Statutory check |
| SWEEP-CMP-6 | Reclaiming more credit than was reversed | KEPT. The same credit is never counted twice | Kept |
| SWEEP-CMP-7 | Close and filing order, readiness and consolidation matrix gates | Check at level ask for a reason; the entity may raise it | Close or filing gate |
| SWEEP-CMP-8 | Changes to a filed, locked or disabled period | Never refused: posts on the date with the right, else first open period, linked, with a note | Closed date |

### [compliance/pack-architecture](/compliance/pack-architecture/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-CMP-9 | Pack mandatory fields enforced | Warn; document posts marked incomplete with an exception; user told before sending to government | Statutory check |
| SWEEP-CMP-10 | Number series rules enforced at allocation | Length and characters warn; two documents never share a number | Statutory check |

### [compliance/payroll-statutory](/compliance/payroll-statutory/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-CMP-11 | Deduction under an unverified state rule blocked until confirmed | No automatic deduction; pay run goes on with an exception; a person confirms or enters the amount | Missing set-up |
| SWEEP-CMP-12 | Cross-charge or date override needs approval | Default ask for a reason; approval is an option the entity may set; approvals that separate duties are access rights and are not lowered | Approval |
| SWEEP-CMP-13 | Unverified proofs dropped from the projection | Dropped by default; a user may keep one with a warning | Business rule |

### [compliance/withholding-tax](/compliance/withholding-tax/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-CMP-14 | Treaty rate without residency evidence | Domestic rate by default; treaty rate is a check at warn with the consequence | Statutory check |
| SWEEP-CMP-15 | Undecidable rule or category holds the document | Document posts, undecided item marked with exception; a person may set it with a reason | Missing set-up |
| SWEEP-CMP-16 | Statement export after official utility validation fails | Warn; user told before the file is sent | Statutory check |
| SWEEP-CMP-17 | Statutory cash receipt and payment limits and loan limits | Check at level warn with the consequence shown; the entity may raise it | Statutory check |
| SWEEP-CMP-18 | Switching withholding off only with a reason | Check at level ask for a reason showing the consequence; the reason is recorded. | Statutory check |
| SWEEP-CMP-19 | Adjusting more than is open | Warn; only the open amount is matched, the rest stays unmatched | Business rule |
| SWEEP-CMP-20 | Certificate dates crossing a tax year | Check at level warn | Statutory check |
| SWEEP-CMP-21 | Rate outside 0 to under 100, or limit not above zero | KEPT. Not valid input | Kept |
| SWEEP-CMP-22 | Overlapping certificates for one deductor, payee and category | Warn; a person picks one; unattended posting treats the result as unresolved | Statutory check |
| SWEEP-CMP-23 | Editing or deleting a used certificate | KEPT. Posted deductions rest on it; record a new certificate | Kept |
| SWEEP-CMP-24 | Two documents using the same certificate capacity | KEPT. Capacity is counted once | Kept |

### [core/organisation-model](/core/organisation-model/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-CMP-30 | Second GSTIN for one branch at the same time | KEPT. A tax line needs one registration to be worked out | Kept |
| SWEEP-CMP-31 | User cannot pick a GSTIN on a document | Coverage by default; another of the entity registrations may be chosen with a warning | Second way offered |
| SWEEP-CMP-32 | New documents in a closed branch or old read-only entity | Check at level ask for a reason; corrections always post | Business rule |
| SWEEP-CMP-33 | Overlapping fiscal years | KEPT. A date in two years would be counted twice | Kept |
| SWEEP-CMP-34 | Gap between years or a regular year of odd length | Check at level warn | Business rule |
| SWEEP-CMP-35 | Posting dated in no fiscal year | Draft awaiting the year with an exception; posts by itself when the year exists | Missing set-up |
| SWEEP-CMP-36 | Year ending before it starts | KEPT. Not valid input | Kept |
| SWEEP-CMP-37 | Reversing an organisational change documents depend on | KEPT. Changed by a new dated change | Kept |

### [multi-entity/inter-branch-and-inter-company](/multi-entity/inter-branch-and-inter-company/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-CMP-38 | Inter-company entry without a supporting document | Posts; an exception asks for the document | Missing set-up |
| SWEEP-CMP-39 | Wrong party on a mirrored document | Warn; pair shows as unmatched | Business rule |
| SWEEP-CMP-40 | Inter-company bill or receipt without counterpart links | Posts, shows unmatched, exception names the line | Missing set-up |
| SWEEP-CMP-41 | Different currencies on the two sides | Warn; difference shows in the matrix | Business rule |

## Platform, AI and product pages

### [ai/agent-model](/ai/agent-model/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-PLT-9 | Agent may not post when checks fail or the period is closed; it proposes | Kept unchanged: this limits what an agent does on its own, not what a user may do. | Kept |

### [ai/api-design](/ai/api-design/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-PLT-3 | Second supplier bill with same number and year refused forever | Check at level ask for a reason; source system plus source key stays unique forever. | Business rule |

### [ai/built-in-agents](/ai/built-in-agents/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-PLT-12 | Controller agent holds suspicious items | Kept unchanged: a fraud-watch control within agent autonomy limits. | Kept |

### [platform/integrations](/platform/integrations/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-PLT-1 | Statement import quarantined when opening balance plus movements differs from closing balance | Check at level warn showing the difference; lines import; the entity may raise it. | Business rule |
| SWEEP-PLT-8 | Payout cannot go without maker-checker and a person releasing it | Kept unchanged, also in security page segregation of duties: a security control and agent limit. | Kept |

### [platform/multi-tenancy-and-scale](/platform/multi-tenancy-and-scale/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-PLT-2 | Offline documents rejected at sync by period and rule checks; locked period error | Never refused for date: posts on it or in first open period with a note. Business checks raise exceptions. | Closed date |

### [product/module-parity-people](/product/module-parity-people/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-PLT-4 | Refusal of payroll run on provident fund mismatch, listed as a gap | Check at level ask for a reason before the run posts; the entity may raise it. | Close or filing gate |
| SWEEP-PLT-11 | Second salary slip for one employee and period blocked | One live regular slip per employee and period stays, so pay is not counted twice; a typed off-cycle or supplementary slip for the period is allowed alongside it [SWEEP-PAY-1]. | Kept |

### [product/module-parity-trade](/product/module-parity-trade/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-PLT-5 | Expired stock blocked from sale | Check at level warn with the consequence shown, ask for a reason for a pharmacy (SEC-PHA-R-014); the entity may raise it. | Statutory check |
| SWEEP-PLT-6 | Negative stock stated as off by default | Offered at level warn by default; an entity may set stop. | Business rule |
| SWEEP-PLT-7 | Module entity limited to perpetual inventory accounting | Entity chooses perpetual (default) or periodic accounting. | Second way offered |
| SWEEP-PLT-10 | Duplicate item barcode refused | A barcode already on another item is a check at level ask for a reason; a scan matching several items asks which. Revises the refusal in INV-R-011. | Business rule |

## Core and module pages

### [core/open-items](/core/open-items/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-OI-1 | Posting a reminder notice was refused unless every row passed its tests | A failing row is left off and listed in a warning; the notice posts with the rows that pass. | Business rule |
| SWEEP-OI-2 | Over-allocation was refused at three levels | Check at level warn; the allocation is capped at the limit and the excess stays as an unallocated advance. | Business rule |

### [modules/payroll-and-hr](/modules/payroll-and-hr/)

| Tag | What was refused | Now | Kind |
|---|---|---|---|
| SWEEP-PAY-1 | One live slip per employee and period blocked any off-cycle or supplementary run | One regular slip per period stays; a typed off-cycle or supplementary slip for the same period is allowed. | Second way offered |
