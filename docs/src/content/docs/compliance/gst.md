---
title: "GST pack"
description: "How the GST pack models registrations, tax determination, statutory documents, input credit, returns, reconciliations and the special cases that break simpler designs."
sidebar:
  order: 2
---

[core] Statutory content and evidence. [pack] Sector profiles supply field mappings, labels and report templates.

This page is the design. For the dated rules it implements (rates, thresholds, time limits, forms), see [GST rules in force](/evidence/gst-rules/); for how they have changed, see [regulatory change history](/evidence/regulatory-change-history/).

## Decision chain for one line

~~~mermaid
flowchart TD
  A[Document line] --> B[1. Who is the supplier?<br/>which registration]
  B --> C[2. Is it a supply?<br/>sale, transfer between own registrations,<br/>related-party, free supply]
  C --> D[3. Classification<br/>HSN or SAC, exemption, composite or mixed]
  D --> E[4. Place of supply<br/>goods or service rules, bill-to ship-to,<br/>immovable property, exports, SEZ]
  E --> F[5. Who pays?<br/>forward charge, reverse charge,<br/>operator-paid]
  F --> G[6. When?<br/>time of supply, advances, rate change]
  G --> H[7. On what value?<br/>discounts, related-party valuation,<br/>price-inclusive]
  H --> I[8. At what rate?<br/>dated rate row, cess where it applies]
  I --> J[Stored tax lines + trace]
~~~

Each step is a decision table in the pack. Each stores the clause it selected. The generic engine is described in [tax engine](/core/tax-engine/).

## Registrations and profiles

| Profile element | Values | Effect |
|---|---|---|
| Kind | Regular, composition, input service distributor, SEZ unit or developer, deductor, casual, non-resident | Which documents, returns and credit rules apply |
| Filing frequency | Monthly, quarterly with monthly payment | Calendar; invoice-furnishing facility in the first two months |
| E-invoice applicability | Test issuer exclusions, document kind and supply direction. For covered B2B and exports use PAN turnover exceeding ₹5 crore in any preceding FY from 2017–18 (`R-CMP-033`, `R-CMP-034`, `R-CMP-035`, `01-077`, `01-081`). Missing evidence means unresolved | Post without an IRN as pending when required. Warn about validity and raise an exception [decision SWEEP-CMP-3] [review S4-42] |
| Classification-code digits | Derived from turnover | Validation on invoices and summaries |
| Annual return and reconciliation statement | Test coverage and exclusions per return. From FY 2024–25 annual turnover up to ₹2 crore is exempt from annual return. For covered filers GSTR-9C applies above ₹5 crore (`R-CMP-040`, `R-CMP-041`) | Use that FY's PAN total, then generate obligations per applicable registration [review S4-42] |
| Dated history | Every element | Old periods replay correctly |

One entity may hold several registrations in one state. Registrations of the same PAN are **distinct persons**: a movement of goods or services between them can be a taxable supply with its own invoice, valuation rule and credit on the other side, even though it disappears from the entity's profit and loss. See [inter-branch transactions](/multi-entity/inter-branch-and-inter-company/).

### Dated rate tests

[review S4-43] Resolve tariff description, conditions, exclusions, valuation basis and time of supply before selecting a rate. Test the seven original goods schedules at 22 September 2025, including IGST of 5%, 18%, 40%, 3%, 0.25%, 1.5% and 28% respectively. At 1 February 2026 close the 28% schedule and retest specified biris at 18% and specified tobacco at 40% (`R-CMP-016`, `R-CMP-017`). Version cess and retail-price valuation independently. The [rate playbook](/adaptability/change-playbooks/#playbook-1-a-rate-change-on-a-date) selects the date.

From 1 November 2026 test the qualifying 5% accommodation entry with same-line input of ₹10,000 and IGST of ₹1,800. Debit service cost ₹11,300 and potential input credit ₹500, credit supplier ₹11,800. Apply remaining entitlement checks. Test the separate restaurant exception for same-line restaurant services procured outside specified premises (`R-CMP-018`, `01-279`).

## Outward side

| Topic | Model |
|---|---|
| Documents | Tax invoice, bill of supply, invoice-cum-bill of supply for taxable and exempt supplies by a registered supplier to an unregistered recipient (`11-002`), receipt voucher, refund voucher, credit note, debit note, delivery challan, self-invoice and payment voucher for reverse charge |
| Invoice registration | Sub-states: not required, pending, registered (reference number, signed payload, code, acknowledgement stored together), failed with reason, cancelled within the allowed window. Posting to the ledger and registration are independent; a failure never blocks the books. Sending an unregistered invoice to the customer when registration is mandatory is a check at level warn that shows the consequence; the entity may raise it. The reference number only ever comes from the portal. [decision SWEEP-CMP-3] |
| Reporting-age limit | Separately at AATO of ₹10 crore or more, check IRP reporting for covered invoices and debit and credit notes within 30 days including the document day (`R-CMP-030`, `01-103`). Warn near expiry and before sending an overdue document. Explain rejection risk and keep the book entry [decision SWEEP-CMP-4] [review S4-42] |
| Payment code on consumer invoices | A separate rule from invoice registration, with its own threshold |
| Movement documents | Build Part A from invoice, challan or bill of entry. Test consignment value above ₹50,000, tax and exempt components, interstate job work regardless of value, exemptions and dated state variations (`R-CMP-032`, `01-111`, `01-112`). Flag unknown state rules. Record Part B history, responsible transporter, mode, distance, portal validity, cancellation, consolidation and extension evidence. Check 180-day source age and 360-day extension cap separately from trip validity. Do not infer production support from the longer sandbox numbers or activate held closure and ship-to checks without a later release (`R-CMP-031`) [review S4-44] |
| Advances | Tax on advances where the rule requires it, with adjustment on the final invoice through lineage |
| Discounts | Apply recorded invoice discounts in valuation. For later discounts select the governing version. From 1 November 2026 test the supplier credit note and attributable credit reversal under the revised route (`R-CMP-036`, `R-CMP-037`, `01-289`). Preserve earlier agreement and link tests for historical replay. Check incidence, time limit and credit actually taken before reducing output tax. Retain optional evidence (`01-071`, `01-340`). A commercial note alone changes settlement without reducing GST (`01-341`). Match supplier scheme and expiry claims to notes and clear any accrual once [review S4-45] |
| Exports and SEZ | Zero-rating for exports and authorised SEZ operations. Use a bond or undertaking. Allow paid IGST refunds only where notified. Check exclusions and track shipping and realisation evidence (`01-293`, `01-390`, `01-391`) |
| Marketplace sales | Settlement feed splits gross sales, returns, fees, tax collected at source by the operator, and supplies where the operator itself is liable |

## Inward side: the credit lifecycle

Track amounts by source line, registration and head. The diagram shows possible events on one slice. Matching, IMS action, entitlement, claim, reversal and use are separate histories. Only a value movement changes a ledger balance. A utilised credit can still need reversal. Reclaimed credit can be used again within its restored balance. [review S4-46]

~~~mermaid
stateDiagram-v2
  [*] --> Booked: bill posted
  Booked --> Ineligible: blocked by rule (cost or expense)
  Booked --> AwaitingSupplier: not yet in the supplier-filing statement
  AwaitingSupplier --> Matched: appears and matches
  Booked --> Matched
  Matched --> Accepted: accept action (or deemed)
  Matched --> Disputed: reject
  Matched --> Pending: defer where eligible
  Pending --> Matched: review
  Accepted --> Claimed: eligible and taken in return
  Claimed --> Reversed: rule-based reversal (non-payment in time, exempt use, credit note)
  Reversed --> Reclaimed: condition cured
  Claimed --> Utilised: set off against liability
~~~

| Rule family | Model |
|---|---|
| Entitlement | Check registration and business use, prescribed document, receipt, applicable supplier reporting, unrestricted communicated credit, tax paid to government subject to §41, claimant’s §39 return, time limit and blocks (`01-209`, `01-211`). Ordinarily use the earlier of 30 November after the invoice or debit note FY and filing the relevant annual return. Check relief separately (`R-CMP-026`, `01-213`). Flag an early annual filing that would shorten the window [review S4-47] |
| Matching | Exact and suggested matches against the portal statement by supplier registration, document number, date, value and tax; tolerances by setting |
| Invoice management actions | Accept or reject, keep pending only for eligible records within their window (`01-159`, `01-259`, `01-260`, `01-349`), store actor, reason, period, portal revision and response. Separate routes for imports, ISD and registered RCM (`01-161`, `01-348`). Apply one-period pending only to specified records by cadence. Record inaction and deemed acceptance separately. Recompute 2B after changes before 3B and invalidate stale previews. Limit credit-note reduction to actual availment net of reversals (`R-CMP-038`) [review S4-47] |
| Temporary reversals | Run the two clocks below. Cure by cause. Tracked per bill so a reclaim never exceeds its reversal. This stays because the same credit is never counted twice [decision SWEEP-CMP-6] [review S4-48] |
| Common credit | Isolate exclusive taxable, exempt, non-business and blocked inputs before sharing the remainder. Record turnover numerator, denominator, exceptions, provisional share and annual difference. Keep capital goods on a separate per-asset monthly schedule with changes of use (`01-228`, `01-229`, `01-230`). Unknown or zero denominator opens a review, with no invented ratio [review S4-85] |
| Capital goods | Credit tied to the asset. Credit is not available on a tax component claimed in depreciation; One tax amount is counted once: it sits in the depreciation base or in credit, never both. Claiming credit on tax already in the depreciation base, or depreciation on tax already taken as credit, is a check at level warn that shows the consequence; if the user goes on, a new entry moves that tax from the one to the other [decision SWEEP-CMP-5]. On covered supply after credit, pay the higher of prescribed reduced credit and transaction-value tax (`01-212`, `11-011`, `11-012`) |
| Reverse charge | Liability paid in cash; the credit is a separate, later eligibility test. Self-invoice for applicable unregistered supplies and service imports. Match foreign card expenses to service imports, self-invoices and cash settlements. Age missing links daily. From 1 January 2027 test covered recipients under INV-01 version 1.2, RCMDOM for unregistered domestic RCM and RCMIMP for service imports. Preview earlier without assuming a portal response (`R-CMP-021`). Link the existing expense so reporting creates no second purchase. [review S4-49] Registered suppliers report their own covered invoices (`01-058`, `01-309`, `01-327`) |
| Input service distributor | Mandatory from April 2025 for offices receiving third-party service invoices for one or more distinct persons. Apply revised Rule 39 documentation from November 2026 (`01-175`, `01-179`, `05-071`). Trace same-state RCM transfer documents (`01-347`). Split eligible and ineligible pools by head each month. Allocate sole-beneficiary credit directly. Weight shared credit only across attributable operational recipients using prior FY turnover or the last available prior quarter for all if any lack prior FY turnover (`R-CMP-023`). A zero denominator leaves an unresolved pool. Allocate rounding by stable recipient ID, cap concurrent distributions at the available pool and unwind notes against original shares. Reconcile GSTR-6A and GSTR-6. From November 2026 omit GSTR-6 tables 7 and 11 (`R-CMP-022`, `01-180`). [review S4-50] Assess internal services separately for cross charge |
| Job work | Track each challan by principal, worker, lot and deadline. Reconcile dispatch, onward movement, part returns, direct sales, evidenced loss and balance with the worker. Issue a confirmation statement and age open quantities ahead of deemed-supply review. Preserve original dispatch dates across transfers [review S4-85] |

### Two reversal clocks

* [review S4-48] Rule 37 checks unpaid value plus tax 180 days from invoice. Exclude reverse charge and account for deemed payments. Propose the proportionate adjustment and applicable interest in the following GSTR-3B period. Restore the eligible share on payment (`R-CMP-027`, `01-225`, `01-342`).
* Rule 37A checks covered supplier reports against the corresponding supplier 3B through 30 September after the FY of availment. Reverse by 30 November, flag interest if late and retest on supplier filing (`R-CMP-028`, `01-227`).

Lock the affected slices, record every active reason and move each rupee only once. If ₹100 claimed is half unpaid, reverse ₹50. If non-filing then covers all, reverse only ₹50 more. Paying the bill alone releases nothing while non-filing persists. Once all causes clear, propose up to ₹100 once. Reconcile opening, new reversals, permanent reductions, reclaims and closing balances to the portal (`01-238`).

## Tax ledgers

Per registration and tax head the books mirror the portal: **cash ledger**, **credit ledger**, **liability ledger**, plus reverse-charge liability and reclaim balances. The monthly set-off follows the statutory order of utilisation as a pack rule, proposes the entry, and reconciles book balances to portal balances before the return is approved.

Exhaust IGST credit on IGST then central and State or UT liabilities in either permitted order. Default to the order minimising cash and show both. Then use domestic credits on their own heads and remaining IGST in statutory order. Warn on central against State or UT set-off, the reverse direction, use of credit for cash-only dues and breaches of applicable cash floors (`R-CMP-039`, `01-232`, `01-234`, `01-236`, `01-237`). Debit cash ledger and credit bank on deposit. Debit liability and credit the applied cash or credit balance only on discharge. Serialize uses per GSTIN and head against the reconciled version. Show any disputed treatment separately from confirmed portal balances. [review S4-51]

For illustrative reverse tax of ₹18 on a purchase already booked, debit pending input ₹18 and credit reverse-charge payable ₹18. On cash discharge debit that payable and credit the cash ledger ₹18. On eligible claim debit input credit and credit pending input. Transfer any ineligible share to cost instead. The supplier balance is unchanged. [review S4-86]

For each marketplace payout link gross invoices less returns, fees, GST collections, income-tax deductions and other adjustments to the bank receipt. Match operator returns and actual portal credits separately. Show unmatched differences by order and age. Deduplicate imported payouts against the settlement feed. Reconcile seller-reported turnover separately from operator-paid tax.

## Returns workflow

~~~mermaid
flowchart LR
  A[Books for the period] --> B[Outward return<br/>from tax lines]
  B --> C[Optional amendment<br/>where available<br/>before the summary return]
  A --> D[Supplier-filing statement<br/>import and actions]
  C & D --> E[Summary return<br/>auto-populated vs books diff]
  E --> F[Set-off and payment challan]
  F --> G[Signatory reviews frozen packet,<br/>signs on trusted page]
  G --> H[Acknowledgement archived;<br/>tax period locked]
~~~

| Design point | Reason |
|---|---|
| Returns are generated from stored tax lines | No re-derivation from masters; what was invoiced is what is reported |
| Three-way diff: books, outward return, summary return | Mismatches are the commonest notice trigger |
| Where the portal locks auto-populated liability, the user is told | Use optional GSTR-1A once after the later of GSTR-1 filing or due date and before that period's 3B. Propagate to supplier 3B and recipient next-period 2B (`R-CMP-029`). Route unsupported changes such as recipient GSTIN separately (`01-343`). [review S4-52] The close checklist shows the order, and going on out of order is at level ask for a reason; the entity may raise it [decision SWEEP-CMP-7] |
| Period lock at tax level | After filing, a change to that period's tax data is never refused. An actor with the right to post there posts on the date; for anyone else it posts in the first open period, linked to the intended date, with a note. The filed return is not altered; propose the available amendment or separate remedy. Keep unresolved deltas visible after cut-off [decision SWEEP-CMP-8] [review S4-52] |
| Filing bar | Track the three-year limit from the applicable due date per covered form, relief and portal enforcement separately (`R-CMP-026`, `01-165`, `01-168`). Warn and preserve books and drafts. For liability or credit discrepancy notices open linked pay or explain tasks with deadlines and likely downstream effects (`01-162`, `01-163`) [review S4-52] |
| Annual return and reconciliation statement | Built from the same lines with a books-to-returns bridge |

Every override of a check is recorded and shown on the exception list.

Freeze each return by GSTIN, form, period and revision with ledger watermark, statement versions, line IDs and totals by tax head. Reconcile IFF lines already furnished against the quarterly return. New data before dispatch reopens the preview. Later changes enter a separate difference list. Race two signatories and expect one dispatch intent. Keep a rejected upload, its row errors and the replacement packet linked. [review S4-89]

Issue distinct registration and cancellation intents. Reconcile timeouts, duplicate IRN responses and related movement documents against the original identifiers before retry. A book reversal leaves the last confirmed portal state visible until the issuer confirms cancellation. Surface separate reason and deadline tasks for outstanding actions.

## Sector cases the pack must carry

| Sector | Rule the pack implements | Why it breaks simple designs |
|---|---|---|
| Hotels | Rate depends on the value of the room per unit per day; restaurant rate depends on the status of the premises, tracked per property with history | Rate is a function of the transaction value and of a property-level election |
| Restaurants and cloud kitchens | Supplies through delivery platforms where the platform pays the tax | Sales exist in the books with no tax payable by the seller |
| Pharmacies | Rates by tariff line (`01-024`). Supplier credit notes for expiry returns (`12-018`), separate breakage workflow (`08-221`) | Classification precision; returns long after the sale |
| Jewellers | Old gold purchases (`08-105`), making charges, job work | Check supplier status. The jewellery FAQ includes separately shown making charges in total value (`12-030`) |
| Works contracts and real estate | Advances, stage billing and retention as project inputs | Confirm any special scheme, timing and valuation before use |
| Transporters | Check qualifying GTA freight and recipient for reverse charge (`11-104`, `11-117`). For the forward-charge exception check registration, option, invoice tax and Annexure III declaration (`01-055`, `01-384`) | Recipient-side liability and elections |
| Exporters of services | Place of supply and realisation evidence | Zero-rating conditions |
| Notified waste and scrap | From 1 November 2026 test used cooking oil 1518, plastic 3915, tyres 4004 and electronic scrap 8549 for central RCM from unregistered to registered and GST deduction from registered to registered. Include metal scrap chapters 72 to 81 in the deduction list (`R-CMP-019`, `R-CMP-020`). Retain existing metal RCM tests | Check contract, location and exceptions before deduction. Link each deduction to its invoice, GSTR-7 and supplier cash ledger evidence separately from income tax (`01-346`, `01-187`) [review S4-53] |
| Franchise networks | Royalty classification by contract (`01-203`, `12-031`), advertising funds tracked separately, transfers between own registrations (`05-118`) | Check related-party valuation |

## Rules settled by the second legal review

These points were open questions. Each row is a default at level warn that the entity may change. Where the law is disputed the row says so.

| Point | Rule and default |
|---|---|
| Discount after supply, straddling 1 November 2026 | No transition rule was found (`S-LGS-001`, `S-LGS-002`, `S-LGS-003`). Default to section 34 as in force on the note date. Warn when the supply is older and no prior agreement is linked, and record the adviser's choice [review L1-001] |
| Recipient self-invoice IRN | The document date decides. Before 15 December 2026 it cannot be reported, from 15 to 31 December it may be (`S-LGS-059`), and from 1 January 2027 it must be (`S-LGS-005`) [review L1-004]. The self-invoice is due within thirty days of receipt (`S-LGS-060`) and its date fixes the year for the credit limit (`S-LGS-075`) [review L1-018] |
| Movement within 50 km | Exactly 50 km is inside the relief from vehicle details. It covers only the leg to or from the transporter, and Part A is still needed (`S-LGS-052`) [review L1-007] |
| Movement limits by State | Delhi: none up to ₹1 lakh within Delhi (`S-LGS-062`). Tamil Nadu: secondary copies give ₹1 lakh, so keep the limit unverified until the official text is loaded [review L1-011] |
| Longer movement numbers | Accept 12 to 14 digits for e-way bills and 10 to 11 for consolidated bills. Closure and compulsory ship-to GSTIN stay on hold (`S-LGS-061`) [review L1-006] |
| Move to a 5% rate without credit on 22 September 2025 | The rate is conditional on no credit for that service (`S-LGS-018`). List stock and capital goods held that day, reverse credit on stock later used for the 5% service and apply rule 43 to the remaining months of capital goods. No circular fixes the working, so an adviser approves it [review L1-020] |
| Same-line credit from 1 November 2026 | It covers hotel accommodation, restaurant service and outdoor catering bought from the same line (`S-LGS-021`) [review L1-023]. It does not cover salons and gyms [review L1-022]. Where a supplier charges 18%, cap central tax credit for hotel and catering inputs at 2.5% of value, worked at the recipient registration [review L1-024] |
| Input service distributor | There may be more than one distributor registration in a State (`S-LGS-092`). From 1 November 2026 a same-State registration may pass on credit attributable to one or more distinct persons (`S-LGS-051`) [review L1-025] |
| Exempt-only business receiving reverse charge supplies | Disputed. Section 23(1) frees it from registration (`S-LGS-025`) and section 24(iii) asks for registration (`S-LGS-026`). Default to no reverse charge posting, show the amount at stake and ask for an adviser's decision once [review L1-026] |
| Vouchers | The special time of supply for vouchers ended on 1 October 2025 (`S-LGS-064`). Tax the goods or services when they are supplied, under the ordinary rule [review L1-035] |
| Fifty per cent credit option | Only a person supplying deposit, loan or advance services may use section 17(4) (`S-LGS-094`) [review L1-075] |
| Development rights and landowner flats | Tax falls due on the completion certificate or first occupation (`S-LGS-023`). Value the landowner's flats at the price of similar flats sold nearest the transfer date, less land (`S-LGS-022`) [review L1-039] |
| Compensation cess | Ended on 22 September 2025 except for tobacco goods and pan masala. All entries are nil from 1 February 2026 (`S-LGS-066`) [review L1-076] |
| Commission from a foreign principal | The intermediary place rule ended on 30 March 2026 (`S-LGS-057`). The place is now the recipient's location [review L1-092] |
| Bills approved on 28 December 2026 | Integrated tax changes are proposed from 1 January 2027 and central tax changes from 1 April 2027 (`S-LGS-058`). Assent was not found. Keep them inactive until the gazette text is loaded [review L1-092] [review L1-093] |

## What the agents do

| Agent | GST work |
|---|---|
| Intake | Reads supplier invoices; prefers registered e-invoice data when available; proposes classification and credit eligibility |
| Supplier compliance | Matches purchases to supplier filings; proposes accept, reject or pending; chases suppliers who have not filed; quantifies credit at risk |
| Tax preparer | Builds returns, the three-way diff, the set-off proposal and the challan; never files |
| Controller | Flags invoices near the reporting-age limit, movement documents near expiry, credit near its time limit |
| Regulatory watcher | Drafts pack changes from notifications and portal advisories |

### Reconciliation operations

[review S4-54] Use the [shared command contract](/compliance/pack-architecture/#commands-and-jobs) for intake, IMS, IRN, movement, refund and return actions. Preserve file, portal and source row IDs. Match a photo, XML or signed invoice and statement to one purchase draft with line, batch and price differences. Similar numbers alone ask for a reason. Version-check bulk decisions against the imported snapshot. Replaying an import or a late cancellation response cannot book another purchase or erase a confirmed registration.

Match export invoices and GSTR-1 lines to shipping bills, remittances, bank certificates, fees and refund receipts, including split settlements. Surface number, port, value and tax differences before filing. Age unlinked records with owner and next action. Use the replacement RFD-01 from 1 December 2026. After ten days with neither RFD-02 nor RFD-03 track deemed acknowledgement separately from actual portal evidence (`R-CMP-022`, `R-CMP-042`). Never generate an acknowledgement number.

## Worked scenarios

| Rule family | Scenarios |
|---|---|
| Place and nature of supply | [S01](/workflows/sales-scenarios/#s01-intra-state-b2b-goods-sale), [S02](/workflows/sales-scenarios/#s02-inter-state-b2b-goods-sale), [S04](/workflows/sales-scenarios/#s04-services-and-place-of-supply), [S05](/workflows/sales-scenarios/#s05-bill-to-ship-to-sale), [S07](/workflows/sales-scenarios/#s07-composite-and-mixed-supplies-with-incidentals) |
| Valuation, discounts, advances and bills of supply | [S06](/workflows/sales-scenarios/#s06-exempt-nil-rated-and-non-gst-lines), [S08](/workflows/sales-scenarios/#s08-tax-inclusive-pricing-and-mrp), [S09](/workflows/sales-scenarios/#s09-invoice-post-sale-and-cash-discounts), [S10](/workflows/sales-scenarios/#s10-goods-and-service-advances), [S28](/workflows/sales-scenarios/#s28-composition-seller) |
| Invoice fields, registration, movement and payment codes | [S15](/workflows/sales-scenarios/#s15-e-invoice-registration-and-cancellation), [S16](/workflows/sales-scenarios/#s16-movement-approval-sales-and-job-work), [S32](/workflows/sales-scenarios/#s32-invoice-series-fields-rounding-and-signature), [S37](/workflows/sales-scenarios/#s37-consumer-dynamic-qr-code) |
| Exports, zones, branches and works contracts | [S13](/workflows/sales-scenarios/#s13-goods-and-service-exports), [S14](/workflows/sales-scenarios/#s14-special-economic-zones-and-deemed-exports), [S17](/workflows/sales-scenarios/#s17-transfers-between-own-registrations), [S35](/workflows/sales-scenarios/#s35-works-contracts-and-running-account-bills) |
| Reverse charge and imports | [S21](/workflows/sales-scenarios/#s21-outward-reverse-charge), [P03](/workflows/purchase-scenarios/#p03-unregistered-supplier), [P05](/workflows/purchase-scenarios/#p05-reverse-charge-purchases), [P06](/workflows/purchase-scenarios/#p06-imported-goods-and-landed-cost), [P07](/workflows/purchase-scenarios/#p07-imported-services-and-non-resident-remittances) |
| Credit eligibility, matching, reversal and reclaim | [P09](/workflows/purchase-scenarios/#p09-blocked-credits), [P10](/workflows/purchase-scenarios/#p10-shared-taxable-and-exempt-inputs), [P11](/workflows/purchase-scenarios/#p11-credit-conditions-payment-and-supplier-default), [P12](/workflows/purchase-scenarios/#p12-last-date-to-claim-credit), [P13](/workflows/purchase-scenarios/#p13-invoice-management-system-actions) |
| Capital goods, job work and service credit distribution | [S20](/workflows/sales-scenarios/#s20-disposal-of-used-capital-goods), [P08](/workflows/purchase-scenarios/#p08-capital-goods-and-changes-of-use), [P26](/workflows/purchase-scenarios/#p26-job-work-and-conversion-charges), [P27](/workflows/purchase-scenarios/#p27-input-service-distribution) |
| Deductions, marketplace collections and ledger offsets | [S23](/workflows/sales-scenarios/#s23-gst-deduction-by-government-and-notified-customers), [S25](/workflows/sales-scenarios/#s25-marketplace-sales-and-settlements), [P38](/workflows/purchase-scenarios/#p38-gst-ledgers-and-set-off) |
| Notes, return corrections and reconciliation | [S11](/workflows/sales-scenarios/#s11-returns-rate-differences-and-deficiencies), [S12](/workflows/sales-scenarios/#s12-debit-note-or-supplementary-invoice), [S29](/workflows/sales-scenarios/#s29-correcting-a-reported-invoice), [P14](/workflows/purchase-scenarios/#p14-purchase-returns-and-supplier-notes), [P39](/workflows/purchase-scenarios/#p39-accruals-cut-off-and-input-reconciliation) |

## Evidence

Key findings behind this design (claim ids refer to the research ledger for topic 01):

- Separate decisions for registration, composition and quarterly filing; turnover tested at PAN level: 01-002 to 01-017.
- Distinct registrations and taxable transfers: 01-008, 01-048 to 01-051.
- Rate structure after the 2025 restructuring, special rates and the end of compensation cess collection: 01-022, 01-023, 01-270 to 01-274.
- E-invoice applicability ("exceeds" ₹5 crore) versus the 30-day reporting limit (₹10 crore and above): 01-074 to 01-086, 01-103, 01-331.
- Movement-document time limits and the changes put on hold: 01-110 to 01-136.
- Amendment before the summary return, invoice management actions and recomputation: 01-150 to 01-160, 01-259 to 01-262.
- Reverse-charge cash liability separate from credit eligibility; temporary reversals and reclaims: 01-209 to 01-239.
- Post-supply discounts from November 2026: 01-071, 01-289, 01-290, 01-340, 01-341.
- January 2027 scope for recipient self-invoices: 01-107, 01-309, 01-311.

The top-ranked user pains this pack answers: visibility of supplier-filing status against claimable credit, suppliers not filing, confusion at the e-invoice threshold, and late discovery of registration or movement-document failures ([pain points](/evidence/pain-points/)).

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| GST-01 | Registration profiles with dated kind, frequency and derived applicabilities | P0 |
| GST-02 | Eight-step determination with stored clause per step | P0 |
| GST-03 | Full set of statutory document types with pack-defined mandatory fields, checked at level warn [decision SWEEP-CMP-9] | P0 |
| GST-04 | Invoice registration sub-states with atomic storage of reference, payload, code and acknowledgement | P0 |
| GST-05 | Movement documents with timed actions and state limits | P0 |
| GST-06 | Credit movements by account, registration and head with independent evidence and action states | P0 [review S4-46] |
| GST-07 | Supplier-filing matching and invoice management actions | P0 |
| GST-08 | Temporary reversal and reclaim tracked per bill | P0 |
| GST-09 | Reverse charge with self-invoice, cash liability and later credit | P0 |
| GST-10 | Tax ledgers per registration and head; set-off by statutory order; portal reconciliation | P0 |
| GST-11 | Outward and summary returns from stored lines; three-way diff; amendment-first order shown in the close checklist [decision SWEEP-CMP-7] | P0 |
| GST-12 | Tax-level period lock after filing; a later change is never refused, is recorded and is routed to an available remedy [decision SWEEP-CMP-8] | P0 [review S4-52] |
| GST-13 | Tax versus commercial credit notes as distinct sub-types | P0 |
| GST-14 | Input service distributor pool and distribution | P1 |
| GST-15 | Common-credit apportionment and capital-goods rules | P1 |
| GST-16 | Annual return and reconciliation statement bridges | P1 |
| GST-17 | Export, SEZ and refund tracking | P1 |
| GST-18 | Composition scheme documents and statements | P1 |
| GST-19 | Sector rule sets: hotels, restaurants, pharmacy, transport, jewellery, works contract | P1 |
| GST-20 | Tax deduction and collection under GST (deductor and operator returns) | P2 |

## Open questions from review

[review S4-55] State movement limits other than Delhi still need their own primary texts, Tamil Nadu first [review L1-011]. Three points need a live account: which production endpoints accept the longer e-way identifiers and Metro, which 3B cells remain editable by period, and what each IRP accepts for recipient self-invoices in January [review L1-006] [review L1-122]. The discount transition, cess mapping, distributor and self-invoice date questions are answered in [the section above](#rules-settled-by-the-second-legal-review).
