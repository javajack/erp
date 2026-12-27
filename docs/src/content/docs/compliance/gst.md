---
title: "GST pack"
description: "How the GST pack models registrations, tax determination, statutory documents, input credit, returns, reconciliations and the special cases that break simpler designs."
sidebar:
  order: 2
---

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
| E-invoice applicability | Derived from the turnover fact | A covered B2B invoice with no reference number posts, stays at e-invoice status pending with an exception, and warns that it is not yet a valid e-invoice [decision SWEEP-CMP-3] |
| Classification-code digits | Derived from turnover | Validation on invoices and summaries |
| Annual return and reconciliation statement | Derived from turnover | Year-end obligations |
| Dated history | Every element | Old periods replay correctly |

One entity may hold several registrations in one state. Registrations of the same PAN are **distinct persons**: a movement of goods or services between them can be a taxable supply with its own invoice, valuation rule and credit on the other side, even though it disappears from the entity's profit and loss. See [inter-branch transactions](/multi-entity/inter-branch-and-inter-company/).

## Outward side

| Topic | Model |
|---|---|
| Documents | Tax invoice, bill of supply, invoice-cum-bill of supply for taxable and exempt supplies by a registered supplier to an unregistered recipient (`11-002`), receipt voucher, refund voucher, credit note, debit note, delivery challan, self-invoice and payment voucher for reverse charge |
| Invoice registration | Sub-states: not required, pending, registered (reference number, signed payload, code, acknowledgement stored together), failed with reason, cancelled within the allowed window. Posting to the ledger and registration are independent; a failure never blocks the books. Sending an unregistered invoice to the customer when registration is mandatory is a check at level warn that shows the consequence; the entity may raise it. The reference number only ever comes from the portal. [decision SWEEP-CMP-3] |
| Reporting-age limit | Documents of entities at or above the higher threshold must be registered within the allowed days of the document date; the platform warns as the limit approaches. Creating a back-dated document that could no longer be registered is a check at level warn: the user is told before sending that the portal will not register it, and the document still stands in the books [decision SWEEP-CMP-4] |
| Payment code on consumer invoices | A separate rule from invoice registration, with its own threshold |
| Movement documents | Part A from the invoice, challan or bill of entry; Part B with transport details; validity, extension, cancellation and consolidation as timed actions; state-specific value limits as state content, with unverified states never auto-decided |
| Advances | Tax on advances where the rule requires it, with adjustment on the final invoice through lineage |
| Discounts | In-invoice discount reduces value. A later discount is either a **tax credit note** (reverse attributable credit actually taken before reducing tax. The old proof procedure was withdrawn. The platform can retain evidence (`01-071`, `01-289`, `01-340`)) or a **commercial credit note** (no tax effect). They are different document sub-types with different posting rules |
| Exports and SEZ | Zero-rating for exports and authorised SEZ operations. Use a bond or undertaking. Allow paid IGST refunds only where notified. Check exclusions and track shipping and realisation evidence (`01-293`, `01-390`, `01-391`) |
| Marketplace sales | Settlement feed splits gross sales, returns, fees, tax collected at source by the operator, and supplies where the operator itself is liable |

## Inward side: the credit lifecycle

Input credit is not one account. It moves through states, and each state has a ledger account per registration and tax head.

~~~mermaid
stateDiagram-v2
  [*] --> Booked: bill posted
  Booked --> Ineligible: blocked by rule (cost or expense)
  Booked --> AwaitingSupplier: not yet in the supplier-filing statement
  AwaitingSupplier --> Matched: appears and matches
  Booked --> Matched
  Matched --> Accepted: accept action (or deemed)
  Matched --> Disputed: reject or keep pending
  Accepted --> Claimed: taken in the summary return
  Claimed --> Reversed: rule-based reversal (non-payment in time, exempt use, credit note)
  Reversed --> Reclaimed: condition cured
  Claimed --> Utilised: set off against liability
~~~

| Rule family | Model |
|---|---|
| Entitlement | Check registration and business use, prescribed document, receipt, applicable supplier reporting, unrestricted communicated credit, tax paid to government subject to §41, claimant’s §39 return, time limit and blocks (`01-209`, `01-211`) |
| Matching | Exact and suggested matches against the portal statement by supplier registration, document number, date, value and tax; tolerances by setting |
| Invoice management actions | Accept or reject, keep pending only for eligible records within their window (`01-159`, `01-259`, `01-260`, `01-349`), with who and why; deemed acceptance if no action; recomputation after changes |
| Temporary reversals | Supplier unpaid beyond the allowed days; reclaim on payment. Tracked per bill so a reclaim never exceeds its reversal. This stays because the same credit is never counted twice [decision SWEEP-CMP-6] |
| Common credit | Apportionment between taxable and exempt use, with annual true-up |
| Capital goods | Credit tied to the asset. Credit is not available on a tax component claimed in depreciation; One tax amount is counted once: it sits in the depreciation base or in credit, never both. Claiming credit on tax already in the depreciation base, or depreciation on tax already taken as credit, is a check at level warn that shows the consequence; if the user goes on, a new entry moves that tax from the one to the other [decision SWEEP-CMP-5]. On covered supply after credit, pay the higher of prescribed reduced credit and transaction-value tax (`01-212`, `11-011`, `11-012`) |
| Reverse charge | Liability paid in cash; the credit is a separate, later eligibility test. Self-invoice for applicable unregistered supplies and service imports. From January 2027 covered recipients register these with their own type codes. Registered suppliers report their own covered invoices (`01-058`, `01-309`, `01-327`) |
| Input service distributor | Mandatory from April 2025 for offices receiving third-party service invoices for one or more distinct persons. Apply revised Rule 39 documentation from November 2026 (`01-175`, `01-179`, `05-071`). Split eligible and ineligible credit, distribute monthly to relevant recipients by turnover and file the ISD return. Assess internal services separately for cross charge |
| Job work | Goods sent on challan are tracked against return deadlines; overdue items raise a deemed-supply review |

## Tax ledgers

Per registration and tax head the books mirror the portal: **cash ledger**, **credit ledger**, **liability ledger**, plus reverse-charge liability and reclaim balances. The monthly set-off follows the statutory order of utilisation as a pack rule, proposes the entry, and reconciles book balances to portal balances before the return is approved.

## Returns workflow

~~~mermaid
flowchart LR
  A[Books for the period] --> B[Outward return<br/>from tax lines]
  B --> C[Amend through the<br/>amendment facility<br/>before the summary return]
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
| Where the portal locks auto-populated liability, the user is told | Corrections go through the amendment facility first. The close checklist shows the order, and going on out of order is at level ask for a reason; the entity may raise it [decision SWEEP-CMP-7] |
| Period lock at tax level | After filing, a change to that period's tax data is never refused. An actor with the right to post there posts on the date; for anyone else it posts in the first open period, linked to the intended date, with a note. The filed return is not altered; the change goes to amendment documents in a later period [decision SWEEP-CMP-8] |
| Filing bar | Returns older than the statutory limit cannot be filed; the calendar escalates before that |
| Annual return and reconciliation statement | Built from the same lines with a books-to-returns bridge |

Every override of a check is recorded and shown on the exception list.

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
| Traders in notified scrap | Reverse charge and tax deduction on purchases | Supplier status drives the buyer's liability |
| Franchise networks | Royalty classification by contract (`01-203`, `12-031`), advertising funds tracked separately, transfers between own registrations (`05-118`) | Check related-party valuation |

## What the agents do

| Agent | GST work |
|---|---|
| Intake | Reads supplier invoices; prefers registered e-invoice data when available; proposes classification and credit eligibility |
| Supplier compliance | Matches purchases to supplier filings; proposes accept, reject or pending; chases suppliers who have not filed; quantifies credit at risk |
| Tax preparer | Builds returns, the three-way diff, the set-off proposal and the challan; never files |
| Controller | Flags invoices near the reporting-age limit, movement documents near expiry, credit near its time limit |
| Regulatory watcher | Drafts pack changes from notifications and portal advisories |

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
| GST-06 | Credit lifecycle states with per-state accounts | P0 |
| GST-07 | Supplier-filing matching and invoice management actions | P0 |
| GST-08 | Temporary reversal and reclaim tracked per bill | P0 |
| GST-09 | Reverse charge with self-invoice, cash liability and later credit | P0 |
| GST-10 | Tax ledgers per registration and head; set-off by statutory order; portal reconciliation | P0 |
| GST-11 | Outward and summary returns from stored lines; three-way diff; amendment-first order shown in the close checklist [decision SWEEP-CMP-7] | P0 |
| GST-12 | Tax-level period lock after filing; a later change is never refused and goes to amendment documents [decision SWEEP-CMP-8] | P0 |
| GST-13 | Tax versus commercial credit notes as distinct sub-types | P0 |
| GST-14 | Input service distributor pool and distribution | P1 |
| GST-15 | Common-credit apportionment and capital-goods rules | P1 |
| GST-16 | Annual return and reconciliation statement bridges | P1 |
| GST-17 | Export, SEZ and refund tracking | P1 |
| GST-18 | Composition scheme documents and statements | P1 |
| GST-19 | Sector rule sets: hotels, restaurants, pharmacy, transport, jewellery, works contract | P1 |
| GST-20 | Tax deduction and collection under GST (deductor and operator returns) | P2 |
