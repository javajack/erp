---
title: "Sales and receivables: scenario catalogue"
description: "Follow a sale from quotation approval through billing, collection and close with dated Indian tax evidence and journal entries."
sidebar:
  order: 12
---

[core] Sales examples. [module: trade] Fulfilment and schemes. [module: inventory] Stock events. [module: point of sale] Counter shifts. Use [one source](/modules/module-contract/).

Use this catalogue to trace a sale from quotation approval through billing, collection and close. Tax positions are tied to evidence as at **26 December 2026**. Platform controls are proposed design. All rupee examples and assumed rates are illustrative.

[review S3-53] The two scenario catalogues follow the workflow pages in the sidebar.

## How to read a scenario

Start with the situation and document. Letters distinguish cases that need different treatment. Read the tax, reporting and deadline rows together. Follow the [posting-rule catalogue](/core/posting-rule-catalogue/) for debit and credit directions.

- **Law and portal practice.** Each cited proposition links a claim to its source. The evidence row lists the claims for that case. A portal instruction describes filing behaviour within its stated scope.
- **Accounting.** Journal identifiers describe the book event. Use the applicable recognition policy and post only the legs supported by the facts.
- **Design.** Field capture, routing, review holds, suggested reconciliations and checks are product choices. “None” describes the assumed transaction. Resolve flagged gaps before automating the affected decision.
- **Check levels.** [review S3-55] Apply the [workflow contract](/workflows/finance-routines/#workflow-contract) to every case. Default to warn unless stated, ask for a reason for outside interests and let the entity raise or lower the level. Preview each scenario as linked events with stable source and line IDs, journal totals, tax trace, filing period and evidence. Alternative legs are exclusive for the same amount. Stock and cost of sales entries assume perpetual books. In periodic books post no cost of sales movement journal. The period-end stock entry carries it. An override is recorded (who, when, what the check said, the reason) and shown on the exception list.

GST means goods and services tax. CGST, SGST and IGST denote central, state and integrated tax respectively. GSTIN means GST identification number, ITC means input tax credit and IMS means Invoice Management System. GSTR denotes a GST return or statement. TDS and TCS mean tax deducted and collected at source respectively. PAN means permanent account number and HUF means Hindu undivided family. Business-to-business (B2B) and business-to-consumer (B2C) identify sales channels. HSN means Harmonised System of Nomenclature and SAC means services accounting code. SEZ means special economic zone, MRP means maximum retail price, IRN means invoice reference number and QR means quick response. EWB, CMP and RFD denote e-way bill, composition and refund forms.

For income tax use the 2025 Act for tax years beginning on or after 1 April 2026 (`02-001`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/Guide%20to%20IT%20Act%202025%20forms.pdf)). Parentheses after a current provision identify the legacy section when supported. Apply an earlier credit or payment trigger to its own period (`02-003`, [Tax department](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/tds-compliance)). Ordinary GSTR-1 is due by the 11th after the month or the 13th after the quarter (`01-140`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm)) and GSTR-3B by the 20th after the month or the 22nd or 24th after the quarter according to state (`01-144`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). Check extensions before setting reminders.

## Which scenario applies

Start with the reason for the document. Follow each applicable branch, then use the index to open the cases.

```mermaid
flowchart TD
  A{Correcting a sale}
  A -- yes --> B[Discount S09, return S11<br/>Increase S12, cancellation S15<br/>Reporting change S29]
  A -- no --> C{Did money come first}
  C -- yes --> D[Advance S10, voucher S27<br/>Security S34]
  D --> E
  C -- no --> E{Who is the buyer}
  E -- consumer --> F[Consumer S03, QR S37]
  E -- business --> G[Related S18, notified S23<br/>Marketplace S25, agent S36]
  E -- branch --> H[Own registrations S17]
  F --> I
  G --> I
  H --> I
  I{Where does supply go}
  I -- export --> J[Exports S13]
  I -- special --> T[SEZ or deemed export S14]
  T --> L
  I -- domestic --> K[Local goods S01, interstate goods S02<br/>Directed delivery S05, services S04]
  J --> L
  K --> L
  L{What is supplied}
  L -- goods --> M[Movement S16, gift S19<br/>Asset S20, second-hand S38]
  L -- services --> N[Place S04, recurring S26<br/>Works S35, pure agent S38]
  L -- bundle --> O[Composite or mixed S07]
  M --> P
  N --> P
  O --> P
  P[Exempt S06, pricing S08<br/>Composition S28, invoice S15 and S32]
  P --> Q[Reverse charge S21<br/>Deductions and collection S22 to S25]
  Q --> R[Receipts S33, debt S30, fees S31<br/>Cut-off S39, ageing S40]
```

## Scenario index

Each identifier (ID) links to its scenario. Frequency is a design estimate for an ordinary small or medium enterprise.

| ID | Scenario | Frequency | Main tax hooks | Link |
|---|---|---|---|---|
| S01 | Intra-state B2B goods sale | daily | Place, value, CGST and SGST | [Open](#s01-intra-state-b2b-goods-sale) |
| S02 | Inter-state B2B goods sale | daily | Delivery and IGST | [Open](#s02-inter-state-b2b-goods-sale) |
| S03 | Consumer and unregistered sales | daily | B2C value boundary | [Open](#s03-consumer-and-unregistered-sales) |
| S04 | Services and place of supply | daily | Service place and tax point | [Open](#s04-services-and-place-of-supply) |
| S05 | Bill-to ship-to sale | weekly | Third-person direction | [Open](#s05-bill-to-ship-to-sale) |
| S06 | Exempt, nil-rated and non-GST lines | weekly | Bill of supply and mixed documents | [Open](#s06-exempt-nil-rated-and-non-gst-lines) |
| S07 | Composite and mixed supplies with incidentals | weekly | Principal supply and packing | [Open](#s07-composite-and-mixed-supplies-with-incidentals) |
| S08 | Tax-inclusive pricing and MRP | daily | Inclusive value | [Open](#s08-tax-inclusive-pricing-and-mrp) |
| S08A | Rate transition and retail valuation | as needed | GST change date | [Open](#s08a-rate-transition-and-retail-valuation) |
| S09 | Invoice, post-sale and cash discounts | weekly | Value and credit notes | [Open](#s09-invoice-post-sale-and-cash-discounts) |
| S10 | Goods and service advances | weekly | Receipt and refund vouchers | [Open](#s10-goods-and-service-advances) |
| S11 | Returns, rate differences and deficiencies | weekly | Credit notes | [Open](#s11-returns-rate-differences-and-deficiencies) |
| S12 | Debit note or supplementary invoice | weekly | Underbilling | [Open](#s12-debit-note-or-supplementary-invoice) |
| S13 | Goods and service exports | weekly | Zero rating and realisation | [Open](#s13-goods-and-service-exports) |
| S14 | Special economic zones and deemed exports | occasional | SEZ evidence | [Open](#s14-special-economic-zones-and-deemed-exports) |
| S15 | E-invoice registration and cancellation | daily | IRN and QR | [Open](#s15-e-invoice-registration-and-cancellation) |
| S16 | Movement, approval sales and job work | daily | E-way bill and challan | [Open](#s16-movement-approval-sales-and-job-work) |
| S17 | Transfers between own registrations | weekly | Distinct persons | [Open](#s17-transfers-between-own-registrations) |
| S18 | Related party sale | occasional | Open market value | [Open](#s18-related-party-sale) |
| S19 | Samples, gifts and free supplies | occasional | Schedule I and credit | [Open](#s19-samples-gifts-and-free-supplies) |
| S20 | Disposal of used capital goods | occasional | Prior credit and disposal value | [Open](#s20-disposal-of-used-capital-goods) |
| S21 | Outward reverse charge | occasional | Recipient liability | [Open](#s21-outward-reverse-charge) |
| S22 | Customer deducts income tax | weekly | TDS suffered | [Open](#s22-customer-deducts-income-tax) |
| S23 | GST deduction by government and notified customers | occasional | GST TDS | [Open](#s23-gst-deduction-by-government-and-notified-customers) |
| S24 | Seller collects income tax | occasional | Scrap and vehicles | [Open](#s24-seller-collects-income-tax) |
| S25 | Marketplace sales and settlements | weekly | Operator collections and fees | [Open](#s25-marketplace-sales-and-settlements) |
| S26 | Recurring and continuous services | monthly | Due dates and milestones | [Open](#s26-recurring-and-continuous-services) |
| S27 | Vouchers and gift cards | occasional | Redemption and breakage | [Open](#s27-vouchers-and-gift-cards) |
| S28 | Composition seller | occasional | Composition turnover | [Open](#s28-composition-seller) |
| S29 | Correcting a reported invoice | monthly | GSTR-1A and amendments | [Open](#s29-correcting-a-reported-invoice) |
| S30 | Bad debt and recovery | occasional | Write-off and tax review | [Open](#s30-bad-debt-and-recovery) |
| S31 | Interest and late fees | occasional | Delayed payment | [Open](#s31-interest-and-late-fees) |
| S32 | Invoice series, fields, rounding and signature | daily | HSN and SAC | [Open](#s32-invoice-series-fields-rounding-and-signature) |
| S33 | Cash, cheque, digital and unallocated receipts | daily | Receipt limits | [Open](#s33-cash-cheque-digital-and-unallocated-receipts) |
| S34 | Security deposits and retention | occasional | Consideration and holdbacks | [Open](#s34-security-deposits-and-retention) |
| S35 | Works contracts and running-account bills | monthly | Progress billing | [Open](#s35-works-contracts-and-running-account-bills) |
| S36 | Agents and consignment | occasional | Name on invoice | [Open](#s36-agents-and-consignment) |
| S37 | Consumer dynamic QR code | occasional | Payment identification | [Open](#s37-consumer-dynamic-qr-code) |
| S38 | Second-hand margin and pure agent costs | occasional | Special valuation | [Open](#s38-second-hand-margin-and-pure-agent-costs) |
| S39 | Turnover cut-off and unbilled revenue | monthly | Books to returns | [Open](#s39-turnover-cut-off-and-unbilled-revenue) |
| S40 | Customer confirmations and ageing | monthly | Receivable disclosures | [Open](#s40-customer-confirmations-and-ageing) |
| S41 | Combined government deductions | as needed | GST deduction, income-tax withholding and retention | [Open](#s41-combined-government-deductions) |
| S42 | Mixed tenders and cash returns | as needed | Tender split and output relief on return | [Open](#s42-mixed-tenders-and-cash-returns) |
| S43 | Delivery failure and cash on delivery | as needed | Revenue timing and operator deductions | [Open](#s43-delivery-failure-and-cash-on-delivery) |
| S44 | Customer and supplier setoff | as needed | Gross supplies and settlement by set-off | [Open](#s44-customer-and-supplier-setoff) |
| S45 | Foreign payout with deductions | as needed | Export proof, bank fees and foreign tax | [Open](#s45-foreign-payout-with-deductions) |
| S46 | Credit sale financed by a lender | as needed | Assignment and lender charges | [Open](#s46-credit-sale-financed-by-a-lender) |
| S47 | Replacement and warranty | as needed | Free replacement and recharge | [Open](#s47-replacement-and-warranty) |
| S48 | Progress invoice and late proof | as needed | Service tax point before billing | [Open](#s48-progress-invoice-and-late-proof) |
| S49 | Late chargeback and reversal | as needed | Dispute loss and fee input | [Open](#s49-late-chargeback-and-reversal) |
| S50 | Renewal cancelled after partial service | as needed | Credit note for unused service | [Open](#s50-renewal-cancelled-after-partial-service) |
| S51 | Wrong GST head | as needed | Tax paid under wrong heads | [Open](#s51-wrong-gst-head) |

## Everyday invoices

### S01 Intra-state B2B goods sale

| Field | Treatment |
|---|---|
| Situation | Illustrative. A Pune trader delivers goods locally on credit for ₹50,000. Both parties are registered. |
| Document and key fields | Tax invoice with both names, addresses, GSTINs, series, date (`01-062`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)), quantity, classification, base and component amounts (`01-064`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| GST treatment | For ordinary movement use delivery endpoint (`01-036`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)). Matching supplier and supply states (`01-035`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)) give CGST and SGST (`11-001`, [Tax board](https://cbic-gst.gov.in/aces/Documents/faq-on-gst.pdf)). Supplier normally pays (`11-040`, [Tax board](https://cbic-gst.gov.in/aces/Documents/faq-on-gst.pdf)) on the unrelated sole-consideration price (`01-046`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). For covered regular sellers use earlier of invoice and required issue date (`01-042`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)) (`01-043`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-05/notfctn-66-central-tax-english.pdf)). |
| Income-tax withholding or collection | For a resident seller, check section 393(1) item 8(ii) (194Q). Subject to exceptions, prior buyer business turnover above ₹10 crore brings 0.1% on the excess above ₹50 lakh, excluding other deductible or collectible cases (`02-043`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| Accounting entry | `J001` debit customer for gross, credit sales and both output heads. `J150` debit cost of goods sold, credit inventory. |
| Return and statement effect | Ordinary registered business invoice to GSTR-1 4A (`11-044`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm)) and GSTR-3B 3.1(a) (`01-388`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). |
| Deadlines and limits | Invoice moving goods by removal, otherwise by delivery or making available (`01-060`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). Ordinary GSTR-1 due on the 11th after the month or 13th after the quarter, subject to extensions (`01-140`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm)). |
| What the platform checks | Match dispatch quantity to order. A local split where the supply state differs is a check at level warn that shows the effect on the returns. [decision SWEEP-WF-12] |
| Evidence | `01-035`, `01-036`, `01-042`, `01-043`, `01-046`, `01-060`, `01-062`, `01-064`, `01-140`, `01-388`, `02-043`, `11-001`, `11-040`, `11-044` |

### S02 Inter-state B2B goods sale

| Field | Treatment |
|---|---|
| Situation | Illustrative. A Gujarat seller ships ₹80,000 of parts to a Rajasthan business. |
| Document and key fields | Tax invoice with both GSTINs (`01-062`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)), supply state, separate delivery address if different, quantity and tax (`01-064`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| GST treatment | Use the delivery endpoint for ordinary movement (`01-036`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)). Different supplier and supply states (`01-035`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)) mean IGST (`11-001`, [Tax board](https://cbic-gst.gov.in/aces/Documents/faq-on-gst.pdf)). Supplier normally pays (`11-040`, [Tax board](https://cbic-gst.gov.in/aces/Documents/faq-on-gst.pdf)) on the sole unrelated price (`01-046`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). Apply the covered goods invoice clock (`01-042`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)) (`01-043`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-05/notfctn-66-central-tax-english.pdf)). |
| Income-tax withholding or collection | For a resident seller, check section 393(1) item 8(ii) (194Q). Subject to exceptions, prior buyer business turnover above ₹10 crore brings 0.1% on the excess above ₹50 lakh, excluding other deductible or collectible cases (`02-043`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| Accounting entry | `J001` debit customer, credit sales and output IGST. `J150` debit cost of goods sold, credit inventory. |
| Return and statement effect | Ordinary registered business invoice to GSTR-1 4A (`11-044`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm)) and GSTR-3B 3.1(a) (`01-388`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). |
| Deadlines and limits | Invoice moving goods by removal, otherwise by delivery or making available (`01-060`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). Ordinary GSTR-1 due on the 11th after the month or 13th after the quarter, subject to extensions (`01-140`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm)). |
| What the platform checks | Compare transport destination with delivery terms. Send third-party directions to S05 and movement checks to S16. |
| Evidence | `01-035`, `01-036`, `01-042`, `01-043`, `01-046`, `01-060`, `01-062`, `01-064`, `01-140`, `01-388`, `02-043`, `11-001`, `11-040`, `11-044` |

### S03 Consumer and unregistered sales

| Field | Treatment |
|---|---|
| Situation | Illustrative. A shop sells to walk-ins and ships a ₹1,20,000 order to a consumer in another state. |
| Document and key fields | Capture invoice and delivery details including state and code at ₹50,000 or above for unregistered taxable sales, below that on request. Special online services have a separate state requirement (`01-063`, [Secondary](https://tgct.gov.in/tgportal/Docs/Notifications/TGST/GST%20Act%28s%29%20and%20Rule%28s%29-Bare%20Law%20%28November%2C%202025%29%20with%20cover%20page%20complete.pdf)). |
| GST treatment | For ordinary unregistered goods use the invoice address, even just the state, otherwise supplier location. Preserve the third-party direction exception (`01-037`, [Secondary](https://tgct.gov.in/tgportal/Docs/Notifications/TGST/GST%20Act%28s%29%20and%20Rule%28s%29-Bare%20Law%20%28November%2C%202025%29%20with%20cover%20page%20complete.pdf)). Compare states (`01-035`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)) and apply local components or IGST (`11-001`, [Tax board](https://cbic-gst.gov.in/aces/Documents/faq-on-gst.pdf)). |
| Income-tax withholding or collection | None assumed for this personal purchase. Screen special goods under S24. |
| Accounting entry | `J003` debit till, credit sales and output tax. For accepted digital tender `J004` debit settlement clearing instead, credit sales and output tax. |
| Return and statement effect | **A.** Inter-state invoice above ₹1 lakh goes individually to GSTR-1 5A or 5B (`11-042`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm)). **B.** Consolidate intra-state and remaining inter-state sales (`01-151`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf)) in Table 7, feeding GSTR-3B 3.1(a) (`01-388`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). Include inter-state unregistered detail in 3.2 (`01-197`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/Create_and_Submit_GSTR3B.htm)). |
| Deadlines and limits | Invoice moving goods by removal, otherwise by delivery or making available (`01-060`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). Ordinary GSTR-1 due on the 11th after the month or 13th after the quarter, subject to extensions (`01-140`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm)). |
| What the platform checks | Test exactly ₹1 lakh and one rupee above. Keep invoice value separate from taxable value and preserve the address as issued. |
| Evidence | `01-035`, `01-037`, `01-060`, `01-063`, `01-140`, `01-151`, `01-197`, `01-388`, `11-001`, `11-042` |

### S04 Services and place of supply

| Field | Treatment |
|---|---|
| Situation | Illustrative. A design studio finishes a ₹60,000 assignment for a registered customer. A separate order is for lodging. |
| Document and key fields | Service invoice with service code, description, taxable value, tax and inter-state place (`01-064`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). Keep completion and collection evidence. |
| GST treatment | **A.** For domestic default use registered recipient location, otherwise recorded recipient address then supplier location, after testing special categories (`01-039`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)). **B.** Indian lodging follows property, catering actual performance (`01-040`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)). Select components from the state comparison (`01-035`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)) (`11-001`, [Tax board](https://cbic-gst.gov.in/aces/Documents/faq-on-gst.pdf)). Supplier normally pays (`11-040`, [Tax board](https://cbic-gst.gov.in/aces/Documents/faq-on-gst.pdf)). |
| Income-tax withholding or collection | Test professional versus technical work under S22. Do not infer classification from the invoice title. |
| Accounting entry | `J002` debit customer, credit earned service revenue and output tax. |
| Return and statement effect | Ordinary registered business invoice to GSTR-1 4A (`11-044`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm)) and GSTR-3B 3.1(a) (`01-388`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). |
| Deadlines and limits | Ordinarily invoice within 30 days of supply, 45 for specified financial suppliers (`01-061`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). Use earlier payment or timely invoice, otherwise earlier payment or provision, with recipient-book fallback (`01-044`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). |
| What the platform checks | A missing service type, or a missing property or performance address where relevant, is a check at level warn. [decision SWEEP-WF-13] Flag a collection before completion. |
| Evidence | `01-035`, `01-039`, `01-040`, `01-044`, `01-061`, `01-064`, `01-388`, `11-001`, `11-040`, `11-044` |

### S05 Bill-to ship-to sale

| Field | Treatment |
|---|---|
| Situation | A Mumbai buyer directs a Delhi seller to send goods straight to Jaipur before dispatch. |
| Document and key fields | Link the order, dated direction and delivery proof. Print registered buyer details (`01-062`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)) and different delivery address and inter-state place (`01-064`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| GST treatment | On the directed leg use the directing person's principal place of business (`01-036`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)). Compare Delhi with Maharashtra (`01-035`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)) and charge IGST (`11-001`, [Tax board](https://cbic-gst.gov.in/aces/Documents/faq-on-gst.pdf)). Evaluate any onward sale independently. |
| Income-tax withholding or collection | For a resident seller, check section 393(1) item 8(ii) (194Q). Subject to exceptions, prior buyer business turnover above ₹10 crore brings 0.1% on the excess above ₹50 lakh, excluding other deductible or collectible cases (`02-043`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| Accounting entry | `J001` debit directing buyer, credit sales and output IGST. `J150` debit cost of goods sold, credit stock. |
| Return and statement effect | Ordinary registered business invoice to GSTR-1 4A (`11-044`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm)) and GSTR-3B 3.1(a) (`01-388`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). |
| Deadlines and limits | Invoice moving goods by removal, otherwise by delivery or making available (`01-060`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). Ordinary GSTR-1 due on the 11th after the month or 13th after the quarter, subject to extensions (`01-140`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm)). |
| What the platform checks | Keep buyer, consignee and directing party as separate records. A direction dated after delivery is a check at level warn that shows the effect on the place of supply. [decision SWEEP-WF-12] |
| Evidence | `01-035`, `01-036`, `01-060`, `01-062`, `01-064`, `01-140`, `01-388`, `02-043`, `11-001`, `11-044` |

## Classification and pricing

### S06 Exempt, nil-rated and non-GST lines

| Field | Treatment |
|---|---|
| Situation | A retailer sells a taxable item and an independently priced exempt item in one basket. |
| Document and key fields | For a bill of supply capture parties, serial, date, classification, description, net amount and signature (`01-066`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). Keep each exemption reference with the line. |
| GST treatment | **A.** Use a bill of supply for exempt sales (`01-065`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). **B.** A registered supplier may issue one invoice-cum-bill for taxable and exempt supplies to an unregistered buyer (`11-002`, [Tax board](https://cbic-gst.gov.in/pdf/cgst-rules-30122017.pdf)). Keep nil, exempt and non-GST codes separate in the product master. See [open questions](#open-questions-from-review). [review S3-54] |
| Income-tax withholding or collection | For a resident seller, check section 393(1) item 8(ii) (194Q). Subject to exceptions, prior buyer business turnover above ₹10 crore brings 0.1% on the excess above ₹50 lakh, excluding other deductible or collectible cases (`02-043`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| Accounting entry | `J001` debit customer, credit sales by class and output only on taxable lines. For immediate cash `J003` debit till instead. |
| Return and statement effect | Use GSTR-1 Table 8 for nil and exempt to GSTR-3B 3.1(c), non-GST to 3.1(e). Taxable domestic lines feed 3.1(a) (`01-388`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). |
| Deadlines and limits | Ordinary GSTR-3B due on the 20th after the month or 22nd or 24th after the quarter by state (`01-144`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). |
| What the platform checks | Zero tax without a dated classification is a check at level warn that shows the effect on the returns. [decision SWEEP-WF-12] Split independent prices before testing S07. |
| Evidence | `01-065`, `01-066`, `01-144`, `01-388`, `02-043`, `11-002` |

### S07 Composite and mixed supplies with incidentals

| Field | Treatment |
|---|---|
| Situation | A distributor delivers an insured machine with packing and freight. It also sells a single-price festive hamper. |
| Document and key fields | Store each component, independent selling terms, charge payer and delivery stage alongside the invoice. |
| GST treatment | **A.** Natural ordinary-course bundle with a principal item (`11-003`, [Tax board](https://cbic-gst.gov.in/pdf/e-version-gst-fliers/eflier-meaning-scopeofsupply14062017.pdf)) follows that item (`01-376`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). Packed insured transport with goods as principal is the statutory illustration (`11-047`, [Tax board](https://cbic-gst.gov.in/pdf/CGST-Act-2017-amended-01012022.pdf)). Include qualifying supplier incidentals through delivery (`11-004`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). **B.** A single-price group outside composite supply (`11-048`, [Tax board](https://cbic-gst.gov.in/pdf/CGST-Act-2017-amended-01012022.pdf)) takes the highest component rate (`01-376`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). |
| Income-tax withholding or collection | For a resident seller, check section 393(1) item 8(ii) (194Q). Subject to exceptions, prior buyer business turnover above ₹10 crore brings 0.1% on the excess above ₹50 lakh, excluding other deductible or collectible cases (`02-043`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| Accounting entry | `J001` debit customer, credit sales, charge recoveries and output tax. For separately deferred licence and support `J017` debit customer, credit both deferred balances and output tax. |
| Return and statement effect | Ordinary registered business invoice to GSTR-1 4A (`11-044`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm)) and GSTR-3B 3.1(a) (`01-388`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). |
| Deadlines and limits | Invoice moving goods by removal, otherwise by delivery or making available (`01-060`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). Ordinary GSTR-1 due on the 11th after the month or 13th after the quarter, subject to extensions (`01-140`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm)). |
| What the platform checks | Bundling with no stated reason is a check at level warn. [decision SWEEP-WF-13] Compare supplier freight with separately contracted freight and test pure agency under S38. |
| Evidence | `01-060`, `01-140`, `01-376`, `01-388`, `02-043`, `11-003`, `11-004`, `11-044`, `11-047`, `11-048` |

### S08 Tax-inclusive pricing and MRP

| Field | Treatment |
|---|---|
| Situation | Illustrative. A counter ticket totals ₹1,180 including an illustrative combined rate of 18%. Net sales are ₹1,000 and total tax ₹180. |
| Document and key fields | Store printed maximum retail price (MRP), actual selling price, inclusive flag, quantity and tax breakdown (`01-064`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| GST treatment | **A.** Each component equals inclusive consideration times that percentage divided by 100 plus the sum of percentages (`11-005`, [Tax board](https://cbic-gst.gov.in/pdf/cgst-rules-30122017.pdf)). **B.** Separately screen notified retail-price goods under Rule 31D (`01-105`, [GST portal](https://docs.ewaybillgst.gov.in/Documents/RSP.pdf)) and the special price and component rules (`01-385`, [GST portal](https://docs.ewaybillgst.gov.in/Documents/RSP.pdf)). |
| Income-tax withholding or collection | None assumed on an ordinary retail ticket. Check S24 separately. |
| Accounting entry | `J003` debit till ₹1,180, credit sales ₹1,000 and output tax ₹180. |
| Return and statement effect | For local consumer sales consolidate (`01-151`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf)) in GSTR-1 Table 7 to GSTR-3B 3.1(a) (`01-388`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). |
| Deadlines and limits | Invoice moving goods by removal, otherwise by delivery or making available (`01-060`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). Ordinary GSTR-1 due on the 11th after the month or 13th after the quarter, subject to extensions (`01-140`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm)). |
| What the platform checks | Recompose gross from net and each rounded component. Adding tax a second time to an inclusive ticket is a check at level warn. [decision SWEEP-WF-14] |
| Evidence | `01-060`, `01-064`, `01-105`, `01-140`, `01-151`, `01-385`, `01-388`, `11-005` |

### S08A Rate transition and retail valuation

[review S3-56] For a sale spanning the general 22 September 2025 transition, check the exact schedule entry, exclusions and effective date. Specified tobacco products were deferred (`R-WF-006`). Retain supply, invoice, receipt-book and bank-credit dates. Under the change-of-rate test, when invoice and payment both fall across the change from supply, use the earlier of them. When split, use the event on the supply side. Use earlier books or bank for payment unless bank credit is after four working days from the change, when bank date controls (`R-WF-007`).

From 1 February 2026 test both description and tariff under Rule 31D. For covered goods such as qualifying pan masala use declared retail price net of applicable tax (`R-WF-008`, `01-385`). Keep invoice consideration separate. Dr customer for billed gross, Cr output for computed GST and Cr sales for the remaining consideration. Run S01 or S24 independently. Warn on missing classifications, show both rate versions and bridge any difference to the outward return. Never reprice historical sales on catalogue update.

## Discounts, advances and adjustments

### S09 Invoice, post-sale and cash discounts

| Field | Treatment |
|---|---|
| Situation | Illustrative. A seller allows ₹1,000 at billing and later offers ₹500 for prompt payment. |
| Document and key fields | Record the line reduction on the invoice (`01-258`, [GST portal](https://tutorial.gst.gov.in/downloads/news/updated_advisory_hsn_table12_25042025.pdf)). Preserve note type, serial, date, party, invoice references, amount and tax delta (`01-072`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| GST treatment | **A.** Exclude the recorded supply-time discount (`01-047`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). **B.** From 1 November 2026 (`01-288`, [Source](https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTN0331126.pdf)) the later discount test uses supplier credit note and attributable recipient credit reversal (`01-289`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)) (`01-290`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). **C.** For cash discounts settled commercially with value and tax unchanged, the note alone does not require buyer credit reversal (`01-341`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2025-10/september_newsletter.pdf)). |
| Income-tax withholding or collection | Reconcile any earlier S22 deduction to the customer's certificate before changing a withholding balance. |
| Accounting entry | `J006` debit net invoice receivable, credit reduced sales and output tax. `J007` debit rebates, credit customer. If relief follows, `J008` debit output tax, credit customer or refund due. |
| Return and statement effect | Registered tax notes go to GSTR-1 9B (`11-043`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm)) with applicable outward adjustment in GSTR-3B (`01-388`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). Keep commercial-only amounts in the rebate register. |
| Deadlines and limits | Declare in issue month by the earlier of 30 November following the supply financial year and relevant annual return filing (`01-070`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). |
| What the platform checks | Version discount terms by supply and note date (`R-WF-015`). [review S3-57] For a 500 commercial allowance Dr rebate 500, Cr customer 500. No output entry. If later converted to a tax note, reconcile the agreed gross reduction first and post only the unbooked difference. Releasing tax relief without evidence of actual credit reversed is a check at level warn that shows the consequence. [decision SWEEP-WF-12] |
| Evidence | `01-047`, `01-070`, `01-072`, `01-258`, `01-288`, `01-289`, `01-290`, `01-341`, `01-388`, `11-043` |

### S10 Goods and service advances

| Field | Treatment |
|---|---|
| Situation | Illustrative. A customer prepays ₹20,000. The order may be delivered, performed later or abandoned. |
| Document and key fields | Issue a receipt voucher for an advance (`01-065`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)) with amount, tax, place and reverse charge indicator (`01-066`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). If neither invoice nor supply follows, a refund voucher may be used (`01-065`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)) referencing receipt date, number, value and tax (`01-067`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| GST treatment | **A.** Covered non-composition suppliers use the invoice limb for goods (`01-043`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-05/notfctn-66-central-tax-english.pdf)). **B.** Earlier payment can trigger GST on services before invoicing [review S3-58] (`01-044`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). |
| Income-tax withholding or collection | Match a customer's deduction at advance stage against the earlier-of test (`02-020`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). Carry it into final allocation once. |
| Accounting entry | `J012` debit bank, credit advances. `J013` debit advance liability for tax, credit output. `J014` debit residual advance and prior output, credit invoiced customer. `J014` for an untaxed advance debit customer advances and credit the invoiced customer, with zero prior output. `J015` for an untaxed refund Dr advance, Cr bank. [review S3-58] On a gross taxed refund of 118 including 18 tax Dr residual advance 100, Dr supported output reversal 18 or unrecovered tax expense 18, Cr bank 118. If relief comes later Dr output, Cr that expense once. Where the customer withheld tax, split the original gross receipt between bank and evidenced TDS and reconcile its correction separately. |
| Return and statement effect | GSTR-1 11A takes taxable advances without same-period invoice (`11-075`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm)) and 11B later adjustment (`11-077`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm)). Both reconcile to outward GSTR-3B 3.1(a) (`01-388`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). Match voucher, invoice and refund in the advance register. |
| Deadlines and limits | Apply the service payment date (`01-044`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)) or covered goods issue clock (`01-042`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)) (`01-043`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-05/notfctn-66-central-tax-english.pdf)). Ordinary GSTR-3B due on the 20th after the month or 22nd or 24th after the quarter by state (`01-144`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). |
| What the platform checks | The same application of an advance is never posted twice. Applying more than the unapplied balance is a check at level warn: the application is capped at the balance and the rest of the invoice stays open, so one receipt is never counted twice. [decision SWEEP-WF-15] Refunding a taxed advance with no tax adjustment is a check at level ask for a reason; approval of the adjustment is an option the entity may set. [decision SWEEP-WF-16] |
| Evidence | `01-042`, `01-043`, `01-044`, `01-065`, `01-066`, `01-067`, `01-144`, `01-388`, `02-020`, `11-075`, `11-077` |

### S11 Returns, rate differences and deficiencies

| Field | Treatment |
|---|---|
| Situation | Illustrative. A buyer sends back ₹5,000 of stock or agrees a reduction for deficient service. |
| Document and key fields | Link the inspection and acceptance to a note with type, unique series, date, party, originals and tax change (`01-072`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| GST treatment | **A.** Excess value or tax, returns and deficiencies support a credit note against one or more originals (`01-069`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). Relief fails if a registered buyer retains attributable credit it took, or otherwise if incidence has passed on (`01-071`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). **B.** Keep an unsupported commercial allowance outside the tax calculation (`01-341`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2025-10/september_newsletter.pdf)). |
| Income-tax withholding or collection | Reconcile prior TDS separately. Reducing an evidenced tax asset without buyer confirmation is a check at level warn. [decision SWEEP-WF-13] |
| Accounting entry | `J009` debit sales returns and reversed output, credit customer. `J010` debit goods, credit cost of goods sold for recovered stock. `J007` debit rebate, credit customer for commercial relief alone. |
| Return and statement effect | Registered note to GSTR-1 9B (`11-043`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm)) and applicable domestic adjustment to GSTR-3B 3.1(a) (`01-388`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). |
| Deadlines and limits | Declare in issue month by the earlier of 30 November following the supply financial year and relevant annual return filing (`01-070`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). |
| What the platform checks | Reversing more than the original tax less prior notes is a check at level ask for a reason. If the user goes on, the tax reversed stays [capped at the original tax less earlier notes](/workflows/sales-and-receivables/#returns-and-credit-notes), so no tax is reversed twice. [decision SWEEP-WF-15] Stock inspection is expected only for physical returns; a missing one is a check at level warn. [decision SWEEP-WF-13] |
| Evidence | `01-069`, `01-070`, `01-071`, `01-072`, `01-341`, `01-388`, `11-043` |

### S12 Debit note or supplementary invoice

| Field | Treatment |
|---|---|
| Situation | Illustrative. A buyer approves another ₹3,000 after the final weight is known. |
| Document and key fields | Identify the original invoice, note date and serial, incremental value, rate and adjustment (`01-072`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| GST treatment | Use a debit note for the undercharge (`01-069`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). This includes a supplementary invoice (`11-091`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-04/annexure-3_cgst-act_2017.pdf)). Revisit the original valuation inputs (`01-046`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)) and test any intervening rate change separately (`01-045`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). |
| Income-tax withholding or collection | Recheck the revised goods total against the buyer test (`02-043`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| Accounting entry | `J011` debit incremental customer balance, credit sales and additional output tax. |
| Return and statement effect | Registered note to GSTR-1 9B (`11-043`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm)), domestic change to GSTR-3B 3.1(a) (`01-388`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). |
| Deadlines and limits | Report in issue month (`01-069`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). Check the S15 reporting window for covered notes (`01-103`, [Invoice portal](https://einvoice6.gst.gov.in/content/release-notes/)). |
| What the platform checks | The delta asks for a reason by default; approval is an option the entity may set. [decision SWEEP-WF-16] Match quantity already issued so a price correction cannot dispatch stock again. |
| Evidence | `01-045`, `01-046`, `01-069`, `01-072`, `01-103`, `01-388`, `02-043`, `11-043`, `11-091` |

## Exports and special customers

### S13 Goods and service exports

| Field | Treatment |
|---|---|
| Situation | A business exports components and invoices consulting in foreign currency. It maintains a separate receipt schedule for each shipment or milestone. |
| Document and key fields | Store currency, rate date, shipping bill or service acceptance and bank proof. [review S3-101] For warehouse exports use sale date for the ordinary nine months or twelve months for rupee invoicing or settlement, subject to extension. Check project export terms separately (`R-WF-020`). Include the paid-IGST or bond or letter of undertaking (LUT) declaration (`01-294`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| GST treatment | **A.** Goods use a place outside India (`01-038`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)). **B.** Services require Indian supplier, foreign recipient and place, convertible currency or permitted rupees and more than distinct establishments (`01-292`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)). Check exceptions before the cross-border default (`01-041`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)). Zero-rated exports (`01-292`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)) may use bond or LUT for conditional unused credit refund, while paid IGST refund depends on notified coverage (`01-293`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)). For valuation use the notified customs rate on goods (`11-006`, [Tax board](https://cbic-gst.gov.in/pdf/cgst-rules-30122017.pdf)) or accounting principles for services (`11-007`, [Tax board](https://cbic-gst.gov.in/pdf/cgst-rules-30122017.pdf)) at time of supply. |
| Income-tax withholding or collection | None assumed for this foreign customer. Reconcile any foreign deduction separately against bank advice. |
| Accounting entry | `J112` debit translated customer, credit export revenue and any output tax. `J114` on gain debit bank, credit receivable and exchange gain. |
| Return and statement effect | GSTR-1 6A to GSTR-3B 3.1(b) (`01-388`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). Paid goods refund uses shipping bill subject to export report or manifest and valid GSTR-3B (`01-295`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| Deadlines and limits | File RFD-11 before unpaid-tax export. For goods monitor three months from invoice plus allowed extension, then 15 days for tax and interest (`01-296`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). For services use later of one year from invoice or foreign exchange period with extensions, then 15 days subject to further permission (`01-297`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf)). Ordinary realisation runs nine months from shipment outside warehouse cases or service invoice (`11-068`, [Reserve Bank](https://www.rbi.org.in/scriptS/NotificationUser.aspx?Id=13277&Mode=0)), twelve months for rupee invoicing or settlement (`11-069`, [Reserve Bank](https://www.rbi.org.in/scriptS/NotificationUser.aspx?Id=13277&Mode=0)), subject to dealer extension (`11-070`, [Reserve Bank](https://www.rbi.org.in/scriptS/NotificationUser.aspx?Id=13277&Mode=0)). |
| What the platform checks | [review S3-59] For Rule 89(4)(C) calculations from 1 November 2026 remove the 1.5 times domestic comparison cap (`R-WF-010`). Keep the earlier worksheet. Compare shipping bill, invoice and GSTR-1 by port, number, date, currency and value. Import remittance advice and certificates, allocate across invoices and show unmatched shipment balances. Track bank closure separately from receipt. Dr refund receivable, Cr the related tax asset when reclassified. Dr bank, Cr refund receivable on payment. A rejected claim restores the supported asset or records loss once. Escalate unrealised refunded goods for the possible repayment with interest within 30 days after exchange deadline (`01-293`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)). |
| Evidence | `01-038`, `01-041`, `01-292`, `01-293`, `01-294`, `01-295`, `01-296`, `01-297`, `01-388`, `11-006`, `11-007`, `11-068`, `11-069`, `11-070` |

### S14 Special economic zones and deemed exports

| Field | Treatment |
|---|---|
| Situation | A supplier delivers to a special economic zone (SEZ) unit and separately to an export oriented unit. |
| Document and key fields | Attach customer status, order and invoice endorsement. For SEZ refund retain endorsed full admission or service receipt for authorised operations (`01-294`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| GST treatment | **A.** SEZ supplies are inter-state even within one state (`01-035`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)). Zero rating covers authorised operations (`01-292`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)) subject to route limits (`01-293`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)). **B.** Registered goods supply to an export oriented unit is a notified deemed export example (`11-050`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-04/notfctn-48-cgst-english.pdf)). Deemed exports generally carry tax and cannot use the bond or LUT treatment (`11-041`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/e-version-gst-flyers/Deemed%20Exports%20in%20GST.pdf)). |
| Income-tax withholding or collection | For a resident seller, check section 393(1) item 8(ii) (194Q). Subject to exceptions, prior buyer business turnover above ₹10 crore brings 0.1% on the excess above ₹50 lakh, excluding other deductible or collectible cases (`02-043`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| Accounting entry | `J001` debit customer, credit goods sales and any applicable output. Use `J002` for earned services with the same debit and service revenue credit. |
| Return and statement effect | GSTR-1 6B for SEZ and 6C for deemed exports (`11-044`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm)) feed GSTR-3B 3.1(b) and 3.1(a) respectively (`01-388`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). |
| Deadlines and limits | Ordinary refund window is two years from relevant date, using the section 39 due date for SEZ (`01-300`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). |
| What the platform checks | Zero rating based only on a postal address is a check at level warn that shows the consequence. [decision SWEEP-WF-12] Track the endorsed amount independently of order value. |
| Evidence | `01-035`, `01-292`, `01-293`, `01-294`, `01-300`, `01-388`, `02-043`, `11-041`, `11-044`, `11-050` |

## Registration and movement

### S15 E-invoice registration and cancellation

| Field | Treatment |
|---|---|
| Situation | A covered seller must register a business invoice before releasing the final copy. |
| Document and key fields | Send seller and buyer identifiers, addresses and place (`01-333`, [Invoice portal](https://einvoice6.gst.gov.in/content/notified-e-invoice-schema/)) and required line and invoice totals (`01-334`, [Invoice portal](https://einvoice6.gst.gov.in/content/notified-e-invoice-schema/)). Retain the Invoice Registration Portal (IRP) signed result (`01-100`, [GST portal](https://tutorial.gst.gov.in/downloads/news/pamphlet_e_invoice_overview_updated_on_17_08_2023_approved_final.pdf)) with invoice reference number (IRN) in the quick response (QR) code (`01-325`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-72-central-tax-english-2020.pdf)). |
| GST treatment | Apply the registered-supplier B2B mandate (`01-074`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-13-central-tax-english-2020.pdf)) including exports and any preceding financial year from 2017–18 (`01-076`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-70-central-tax-english-2020.pdf)) with aggregate turnover **exceeding** ₹5 crore (`01-084`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/10ct_eng.pdf)). Combine nationally by PAN (`01-002`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). Screen SEZ unit suppliers (`01-075`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-61-central-tax-english-2020.pdf)), government departments and local authorities (`01-081`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-23-central-tax-english-2021.pdf)) and listed financial, transport and multiplex cases (`01-077`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). A nonconforming mandatory document loses invoice status (`01-397`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| Income-tax withholding or collection | None for registration itself. Retain the underlying customer test. |
| Accounting entry | `J001` debit customer, credit sales and output on the qualifying sale. Registration retries have no separate debit or credit. |
| Return and statement effect | Reconcile registered invoices and notes including exports and SEZ (`01-326`, [GST portal](https://tutorial.gst.gov.in/downloads/news/pamphlet_e_invoice_overview_updated_on_17_08_2023_approved_final.pdf)) to GSTR-1 (`01-388`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)) by number and IRN. |
| Deadlines and limits | Cancel within 24 hours of IRN generation (`01-206`, [Invoice portal](https://www.cgsthyderabadzone.gov.in/pages/news/1248einvoicefaq.pdf)). Active or verified movement records block cancellation, with no partial cancellation, portal amendment or number reuse (`01-328`, [Invoice portal](https://www.cgsthyderabadzone.gov.in/pages/news/1248einvoicefaq.pdf)). From 1 April 2025 turnover of at least ₹10 crore triggers a 30-day document window for invoices and both notes, then registration is blocked (`01-103`, [Invoice portal](https://einvoice6.gst.gov.in/content/release-notes/)). An April 1 document ends April 30 (`01-331`, [Maharashtra GST](https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760531580_293%20Advisory%20Time%20Limit%20for%20Reporting%20e%20Invoice%20on%20the%20IRP%20Portal%20%20Lowering%20of%20Threshold%20to%20AATO%2010%20Crores%20and%20Above.pdf)). |
| What the platform checks | If registration fails or the reporting window has passed, the invoice stands in the books, marked not registered, with an exception. Releasing it as a tax invoice is a check at level warn that shows it lacks invoice status, and the user is told where the portal will refuse it. The platform never makes up a reference number or QR code. [decision SWEEP-WF-17] Query status before retrying and quarantine duplicate responses, so one invoice is never registered twice. |
| Common mistakes | One filer reported an invalid postal code error on IRP submission (`07-014`, [Report](https://help.zoho.com/portal/en/community/topic/e-way-bill-and-e-invoice-query)). |
| Evidence | `01-002`, `01-074`, `01-075`, `01-076`, `01-077`, `01-081`, `01-084`, `01-100`, `01-103`, `01-206`, `01-325`, `01-326`, `01-328`, `01-331`, `01-333`, `01-334`, `01-388`, `01-397`, `07-014` |

### S16 Movement, approval sales and job work

| Field | Treatment |
|---|---|
| Situation | A business dispatches sold goods, sends a trial unit on approval or sends parts for machining. |
| Document and key fields | Use the sale invoice or permitted serial delivery challan for job work or non-supply movement with date, parties, classification, quantity, value, applicable tax, inter-state place and signature (`01-068`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). Record vehicle changes in Part B (`01-113`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| GST treatment | **A.** Ordinary registered mover test exceeds ₹50,000 (`01-110`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)) including tax and cess but excluding exempt lines on a combined invoice (`01-111`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). **B.** Inter-state job work requires principal or registered worker generation irrespective of value (`01-112`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). Screen local exceptions separately. See [open questions](#open-questions-from-review). [review S3-54] |
| Income-tax withholding or collection | None for custody movement. Evaluate processing charges separately under the contractor test (`02-038`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| Accounting entry | `J154` debit stock at worker, credit materials. On approved external sale `J001` debit customer, credit sales and output. `J164` for trial custody debit stock on approval, credit trading stock. Reverse on return or use `J150` on sale. |
| Return and statement effect | Complete EWB-01 Part A before covered movement (`01-110`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). ITC-04 is half-yearly above ₹5 crore preceding turnover, otherwise annual (`01-193`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-35-central-tax-english-2021.pdf)), due by the 25th following the period subject to extension (`01-194`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). Sold lines follow GSTR-1 (`01-388`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). |
| Deadlines and limits | Approval invoice by earlier of supply or six months from removal (`01-060`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). Job inputs normally return or qualify for onward supply within one year, capital goods three, subject to tools exclusions and extensions. Failure can deem dispatch-date supply (`01-195`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). |
| What the platform checks | Check the portal’s 180-day document age limit (`01-125`, [GST portal](https://docs.ewaybillgst.gov.in/Documents/Advisory_on_Updates_to_EWB-updated.pdf)) and model ordinary 200 kilometre validity bands (`01-116`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-94-central-tax-english-2020.pdf)) with partial bands rounded up (`01-117`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). Separate trial stock from revenue. Match each return to its original lot. Dispatch with a missing required vehicle record is a check at level warn that tells the user before sending what the portal and the law require. [decision SWEEP-WF-17] |
| Evidence | `01-060`, `01-068`, `01-110`, `01-111`, `01-112`, `01-113`, `01-116`, `01-117`, `01-125`, `01-193`, `01-194`, `01-195`, `01-388`, `02-038` |

## Transfers, gifts and disposals

### S17 Transfers between own registrations

| Field | Treatment |
|---|---|
| Situation | A head office sends stock to its branch in another state and separately provides internal support. |
| Document and key fields | Link both GSTINs, dispatch and receipt, service evidence, full-credit assessment and valuation worksheet. |
| GST treatment | Separate registrations are distinct persons (`01-008`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). Business supplies can count without consideration (`01-048`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). For ordinary inter-state goods use delivery (`01-036`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)) and IGST (`11-001`, [Tax board](https://cbic-gst.gov.in/aces/Documents/faq-on-gst.pdf)). Outside agency start with open market then like value, then cost or residual route (`01-049`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). Full credit permits invoice value (`01-050`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). Internally generated head-office services with full branch credit can have nil deemed value on missing invoice (`01-051`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-06/circular-cgst-199.pdf)). |
| Income-tax withholding or collection | None assumed for movement within this one legal entity. Recheck if the recipient is a separate company. |
| Accounting entry | `J115` debit due from branch, credit goods. `J117` Dr due from branch for tax, Cr output. [review S3-60] Pair once with P28 at destination, Dr transit at cost and Dr pending or eligible tax, Cr due to origin for both. On receipt Dr inventory, Cr transit. No external revenue. `J115` for internal services debit due from branch and credit allocated costs at origin. Debit those costs and credit due to branch at destination. |
| Return and statement effect | Reconcile taxable branch invoices to GSTR-1 4A (`11-044`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm)) and GSTR-3B 3.1(a) (`01-388`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)), separately from external turnover. |
| Deadlines and limits | Invoice goods by removal or applicable delivery (`01-060`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). Check distinct-person service exceptions to ordinary timing (`01-061`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| What the platform checks | Pair origin and destination. Distinguish internal work from purchased input services subject to distribution (`01-175`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). |
| Evidence | `01-008`, `01-036`, `01-048`, `01-049`, `01-050`, `01-051`, `01-060`, `01-061`, `01-175`, `01-388`, `11-001`, `11-044` |

### S18 Related party sale

| Field | Treatment |
|---|---|
| Situation | A subsidiary buys goods for resale without processing at a group price. |
| Document and key fields | Attach the relationship record, comparable quotes, onward price and buyer credit assessment. |
| GST treatment | Business supplies between related persons can count even without payment (`01-048`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). Outside agency use open market, like kind and quality, then 110% cost and residual methods, with service flexibility (`01-049`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). For resale as such the supplier may opt for 90% of the buyer’s unrelated like-goods price. Full credit supports the invoice-value deeming rule (`01-050`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| Income-tax withholding or collection | For a resident seller, check section 393(1) item 8(ii) (194Q). Subject to exceptions, prior buyer business turnover above ₹10 crore brings 0.1% on the excess above ₹50 lakh, excluding other deductible or collectible cases (`02-043`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| Accounting entry | `J001` debit group customer, credit sales and output for goods. `J119` debit group receivable, credit recharge income and output for earned services. |
| Return and statement effect | Ordinary registered business invoice to GSTR-1 4A (`11-044`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm)) and GSTR-3B 3.1(a) (`01-388`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). |
| Deadlines and limits | Invoice moving goods by removal, otherwise by delivery or making available (`01-060`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). Ordinary GSTR-1 due on the 11th after the month or 13th after the quarter, subject to extensions (`01-140`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm)). |
| What the platform checks | A missing comparable date is a check at level warn. [decision SWEEP-WF-13] A missing reviewer asks for a reason; review by a second person is an option the entity may set. [decision SWEEP-WF-16] Resale valuation for goods routed to production is a check at level warn that shows the consequence. [decision SWEEP-WF-12] |
| Evidence | `01-048`, `01-049`, `01-050`, `01-060`, `01-140`, `01-388`, `02-043`, `11-044` |

### S19 Samples, gifts and free supplies

| Field | Treatment |
|---|---|
| Situation | A maker hands out demo packs and separately supplies a related dealer at no charge. |
| Document and key fields | Record issue slip, recipient relationship, cost, promotional purpose and prior credit. Use the permitted challan for non-supply movement (`01-068`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| GST treatment | **A.** Genuine free samples fall outside supply except Schedule I (`11-008`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-06/circular-cgst-92.pdf)). Related inputs, services and capital credit are normally blocked (`11-009`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-06/circular-cgst-92.pdf)). **B.** Also screen permanent business asset disposal with prior credit (`11-092`, [Tax board](https://cbic-gst.gov.in/pdf/CGST-Act-Updated-31082021.pdf)) and related or distinct business recipients (`01-048`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). Schedule I distribution can qualify for credit (`11-010`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-06/circular-cgst-92.pdf)) subject to ordinary conditions (`01-209`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). Employer gifts through ₹50,000 per employee per financial year have a specific exception (`01-048`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). |
| Income-tax withholding or collection | Screen covered business benefits under section 393(1) item 8(iv) (194R) (`02-016`, [Source](https://www.indiabudget.gov.in/budget2023-24/doc/memo.pdf)). Specified providers ensure 10% withholding before provision above ₹20,000 aggregate (`02-045`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| Accounting entry | `J165` for free samples debit advertising, credit finished goods at cost. `J049` for prior blocked credit debits irrecoverable tax and credits input tax or payable. [review S3-61] For a taxable free issue where the supplier bears output, Dr promotional cost, Cr output GST separately. For tax funded by the beneficiary Dr bank, Cr TDS payable then Dr payable, Cr bank on deposit. |
| Return and statement effect | Maintain issue register and reconcile applicable blocked credit to GSTR-3B 4(B)(1) (`01-154`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/14_2022_ct_eng_1.pdf)). Route reportable taxable sales separately (`01-388`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). |
| Deadlines and limits | Test benefits before release (`02-045`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)) and covered movements before dispatch (`01-110`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| What the platform checks | Do not classify a paid multi-pack as a gift based on zero line price. Test the single-price offer (`11-033`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-06/circular-cgst-92.pdf)). |
| Evidence | `01-048`, `01-068`, `01-110`, `01-154`, `01-209`, `01-388`, `02-016`, `02-045`, `11-008`, `11-009`, `11-010`, `11-033`, `11-092` |

### S20 Disposal of used capital goods

| Field | Treatment |
|---|---|
| Situation | Illustrative. A machine costing ₹2 lakh with ₹1.4 lakh accumulated depreciation sells for ₹70,000 before tax. The book gain is ₹10,000. |
| Document and key fields | Attach disposal approval, asset number, purchase invoice, original credit and sale invoice. |
| GST treatment | For capital goods or plant and machinery with prior credit (`11-012`, [Tax board](https://cbic-gst.gov.in/pdf/CGST-Act-Updated-31082021.pdf)) compare prescribed reduced credit with tax on transaction value and pay the higher (`11-011`, [Tax board](https://cbic-gst.gov.in/pdf/CGST-Act-Updated-31082021.pdf)). Rule 40 uses five percentage points per quarter or part from invoice (`11-053`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). Also run the capital disposal cross-reference (`11-087`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-04/notfctn-10-central-tax-english.pdf)) using remaining months over five years (`11-086`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-04/notfctn-10-central-tax-english.pdf)). For capital goods supplied under CGST section 18(6), if the Rule 44(6) credit amount exceeds tax on the transaction value, include that credit amount in output tax liability and report it in GSTR-1 (`11-088`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-04/notfctn-10-central-tax-english.pdf)). See [open questions](#open-questions-from-review). [review S3-54] |
| Income-tax withholding or collection | Test purchase withholding (`02-043`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)) or special collection under S24. A disposal label alone does not select the collection category. |
| Accounting entry | `J090` debit customer and accumulated depreciation, credit gross asset, output and gain. `J091` instead debits any loss, with no gain credit. [review S3-61] Where the selected liability exceeds billed output, Dr disposal expense, Cr output liability for the seller-borne difference only. The illustrated gain precedes that expense. |
| Return and statement effect | Reconcile the taxable invoice to GSTR-1 and GSTR-3B (`01-388`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)) and retire the asset in the fixed asset register. |
| Deadlines and limits | Apply goods issue timing (`01-060`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)) and count partial quarters (`11-053`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| What the platform checks | Margin valuation on own equipment is not applied by default; choosing it is a check at level warn that shows the consequence. [decision SWEEP-WF-12] Where the reduced-credit amount exceeds invoice tax, ask for a reason; review by a second person is an option the entity may set. [decision SWEEP-WF-16] |
| Evidence | `01-060`, `01-388`, `02-043`, `11-011`, `11-012`, `11-053`, `11-086`, `11-087`, `11-088` |

## Who pays, deducts or collects

### S21 Outward reverse charge

| Field | Treatment |
|---|---|
| Situation | An eligible advocate bills a business client for legal work already delivered. |
| Document and key fields | Capture service, client identity, place and reverse charge indicator (`01-064`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). Retain the entry relied on. |
| GST treatment | Covered reverse charge places liability on the recipient (`04-138`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). Test individual or firm advocate legal services to a business in taxable territory (`11-052`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-02/13-reverse_charge-cgst-01.04.2019-revised.pdf)) (`01-055`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-02/13-reverse_charge-cgst-01.04.2019-revised.pdf)). Check the nil entry (`11-109`, [Tax board](https://cbic-gst.gov.in/hindi/gst-goods-services-rates.html)) for firms and non-senior advocates (`11-106`, [Tax board](https://cbic-gst.gov.in/hindi/gst-goods-services-rates.html)) serving business recipients within the prior-year registration exemption turnover (`11-107`, [Tax board](https://cbic-gst.gov.in/hindi/gst-goods-services-rates.html)), and the senior advocate test (`11-108`, [Tax board](https://cbic-gst.gov.in/hindi/gst-goods-services-rates.html)). Domestic default place follows registered client after exceptions (`01-039`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)). See [open questions](#open-questions-from-review). [review S3-54] |
| Income-tax withholding or collection | For covered professional fees section 393(1) item 6(iii) (194J) uses 10% above ₹50,000 (`02-040`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)) subject to payer class (`02-021`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf)). |
| Accounting entry | `J002` debit customer, credit service revenue for the fee. Set supplier output to zero for confirmed recipient liability. |
| Return and statement effect | GSTR-1 4B (`11-044`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm)). Covered issuers still register outward reverse-charge invoices (`01-327`, [Invoice portal](https://www.cgsthyderabadzone.gov.in/pages/news/1248einvoicefaq.pdf)). Registered supplier reverse-charge records bypass IMS and flow to GSTR-2B (`01-348`, [GST portal](https://tutorial.gst.gov.in/downloads/news/final_faqs_on_ims_22_09_2024.pdf)). |
| Deadlines and limits | Normal service invoice limit 30 days (`01-061`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). Preserve the recipient clock separately (`01-057`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). |
| What the platform checks | A missing client eligibility assessment is a check at level warn. [decision SWEEP-WF-13] Supplier output on a confirmed recipient-liability line is a check at level warn that shows the consequence. [decision SWEEP-WF-12] |
| Evidence | `01-039`, `01-055`, `01-057`, `01-061`, `01-064`, `01-327`, `01-348`, `02-021`, `02-040`, `04-138`, `11-044`, `11-052`, `11-106`, `11-107`, `11-108`, `11-109` |

### S22 Customer deducts income tax

| Field | Treatment |
|---|---|
| Situation | Illustrative. A customer settles an agreed ₹60,000 professional fee with ₹54,000 cash and a ₹6,000 deduction. Assume no other invoice amounts. |
| Document and key fields | Link payment advice to invoice, customer PAN, section, certificate and tax year. |
| GST treatment | Keep the gross invoice base under the ordinary sole-price test (`01-046`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). Maintain the service tax point independently (`01-044`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). |
| Income-tax withholding or collection | **A.** For a specified payer (`02-021`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf)) and ordinary resident professional, section 393(1) item 6(iii) (194J) uses 10% above ₹50,000 (`02-040`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)) at earlier credit or payment (`02-020`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). **B.** Goods use item 8(ii) (194Q) on qualifying excess (`02-043`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| Accounting entry | `J055` debit bank ₹54,000 and TDS suffered ₹6,000, credit customer ₹60,000. |
| Return and statement effect | Match resident non-salary Form 140 (`02-090`, [Tax department](https://www.incometax.gov.in/iec/foportal/newformpage/forms/form140-um?mobile-app=1)) to ordinary certificate 131 (`02-102`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)) and the customer ledger. |
| Deadlines and limits | Ordinary certificate within 15 days of statement due date (`02-102`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)). Quarter dates are 31 July, 31 October, 31 January and 31 May respectively (`02-095`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)). |
| What the platform checks | Keep unexplained short receipts open by default until evidence arrives; closing one without evidence is a check at level warn. [decision SWEEP-WF-13] Prevent a second tax asset when the certificate imports. |
| Evidence | `01-044`, `01-046`, `02-020`, `02-021`, `02-040`, `02-043`, `02-090`, `02-095`, `02-102` |

### S23 GST deduction by government and notified customers

| Field | Treatment |
|---|---|
| Situation | Illustrative. A notified public buyer pays part of a ₹4 lakh contract. |
| Document and key fields | Store contract value, supplier and buyer registrations, supply state, invoice, taxable payment and deduction heads (`01-346`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf)). |
| GST treatment | For covered section 51 deductors (`01-181`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-50-central-tax-english.pdf)) test contract above ₹2.5 lakh. Deduct on payment or credit excluding GST and cess. Skip where supplier and place share a state different from recipient registration (`01-182`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). Local split is 1% each CGST and SGST, inter-state 2% IGST (`01-268`, [Tax board](https://cbic-gst.gov.in/pdf/SOP-TDS-AS-ON-18-February-2019.pdf)). Also screen specified registered scrap and waste trades (`01-184`, [Source](https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTN0731126.pdf)). |
| Income-tax withholding or collection | Run S22 independently. Keep the two deduction balances separate. |
| Accounting entry | `J166` debit bank net and GST TDS receivable, credit customer gross. On confirmation debit GST cash balance, credit GST TDS receivable. |
| Return and statement effect | Reconcile invoice-level GSTR-7 (`01-345`, [Maharashtra GST](https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760514457_373%20Invoice-wise%20Reporting%20Functionality%20in%20Form%20GSTR-7%20on%20portal-reg.pdf)) to GSTR-2A (`01-196`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/View_of_Inward_Supplies_Returns_1.htm)) and claim the reflected deduction in the cash ledger (`01-187`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). |
| Deadlines and limits | Deductor remits within ten days after month-end (`01-182`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)) and files GSTR-7 by day ten (`01-199`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-10/ct-20-2024.pdf)). |
| What the platform checks | Accumulate by contract across instalments. A missing three-location check is a check at level warn. [decision SWEEP-WF-13] Match each deduction head. |
| Evidence | `01-181`, `01-182`, `01-184`, `01-187`, `01-196`, `01-199`, `01-268`, `01-345`, `01-346` |

### S24 Seller collects income tax

| Field | Treatment |
|---|---|
| Situation | Illustrative. A qualifying seller supplies manufacturing scrap or sells a car for ₹12 lakh. |
| Document and key fields | Attach buyer and seller classification, consideration, PAN, declaration and collection date. |
| GST treatment | Evaluate the underlying supply under the ordinary value test (`01-046`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). For listed registered scrap trades also check GST deduction (`01-184`, [Source](https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTN0731126.pdf)). |
| Income-tax withholding or collection | Under section 394(1) (legacy 206C (`02-086`, [Secondary](https://www.rsm.global/india/sites/default/files/media/publications/2025/RSM%20India%20Publication%20-%20Decoding%20the%20Income%20Tax%20Act%2C%202025%20-%20Key%20Changes%20at%20a%20Glance_1_0.pdf))) test seller scope (`02-078`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)) and buyer exclusions (`02-079`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). **A.** Item 4 covers qualifying unusable manufacturing or mechanical waste (`02-288`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)), at 2% (`02-268`, [Gazette](https://egazette.gov.in/WriteReadData/2026/271439.pdf)) subject to declaration relief (`02-085`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). **B.** Item 6 (206C(1F) (`02-244`, [Gazette](https://egazette.gov.in/WriteReadData/2024/256436.pdf?v=20261124003310))) charges 1% on covered vehicles above ₹10 lakh (`02-081`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf)), here ₹12,000. General goods collection ceased 1 April 2025 (`02-263`, [Gazette](https://egazette.gov.in/WriteReadData/2025/262125.pdf)). |
| Accounting entry | `J057` debit customer, credit TCS payable. `J059` debit TCS payable, credit bank. |
| Return and statement effect | Use Form 143 for collection (`02-093`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)) and certificate 133 within 15 days of the statement deadline (`02-103`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)). |
| Deadlines and limits | Earlier debit or receipt (`02-078`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). Ordinary non-government deposit within seven days after month-end, March by 30 April under Rule 218 (`02-096`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)). The leaflet omits that exception (`02-097`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/taxcollectedatsource-tcs-revised-pdf)). For June, September, December and March quarters file by 31 July, 31 October, 31 January and the following 31 May respectively (`02-095`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)). |
| What the platform checks | Confirm category and collection timing (`R-WF-011`). [review S3-62] Check scrap use and track any buyer declaration forwarding by the seventh next month (`02-085`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| Evidence | `01-046`, `01-184`, `02-078`, `02-079`, `02-081`, `02-085`, `02-086`, `02-093`, `02-095`, `02-096`, `02-097`, `02-103`, `02-244`, `02-263`, `02-268`, `02-288` |

### S25 Marketplace sales and settlements

| Field | Treatment |
|---|---|
| Situation | Illustrative. A marketplace pays ₹90,000 against ₹1 lakh gross. Reconcile commissions, refunds, deductions and reserves individually. |
| Document and key fields | Store order, platform registration, payout reference, fee invoice, return links and reserve release date. |
| GST treatment | **A.** Non-agent operator collecting consideration uses net taxable supplies (`01-189`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-05/notfctn-52-central-tax-english-new.pdf)) less returns excluding section 9(5) services (`01-191`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). For local sales combine central 0.25% (`01-190`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-15-2024-11072024.pdf)) and the applicable local component. Rajasthan’s section 52 notification (`11-123`, [Source](https://finance.rajasthan.gov.in/PDFDOCS/TAX/GST/13964.pdf)) gives 0.25% (`11-124`, [Source](https://finance.rajasthan.gov.in/PDFDOCS/TAX/GST/13964.pdf)), totalling 0.5%. Union territory component 0.25% (`11-079`, [Gazette](https://egazette.gov.in/WriteReadData/2024/255316.pdf)). For inter-state use IGST 0.5% (`11-078`, [Gazette](https://egazette.gov.in/WriteReadData/2024/255316.pdf)). **B.** For covered restaurant services the operator invoices and pays in cash, without this collection (`01-202`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-06/circular-167-2021-gst.pdf)). Test fee credit separately (`01-209`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). See [open questions](#open-questions-from-review). [review S3-54] |
| Income-tax withholding or collection | Section 393(1) item 8(v) (194O) uses 0.1% of gross including direct buyer payments. Resident individual or HUF with PAN or Aadhaar through ₹5 lakh annually has relief (`02-046`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). Segregate unrelated services and check overlap (`02-048`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| Accounting entry | `J026` debit settlement, credit sales and seller output only. [review S3-62] For operator-liable restaurant sales Dr settlement, Cr seller revenue without operator GST. Include covered direct payments in the income-tax test (`R-WF-017`) but on direct collection Dr bank, Cr settlement once. Reduce the expected operator remittance by that amount. [review S3-102] `J027` debit commission and eligible input, credit settlement. `J028` debit bank, GST collection receivable, TDS suffered and reserve, credit settlement. [review S3-62] For the illustrative ordinary payout assume advice shows fees 6,000, eligible input 1,080, GST collection 400, TDS 100 and reserve 2,420. With bank 90,000 these debits clear 1,00,000. On confirmed GST cash credit Dr GST cash, Cr GST collection receivable. |
| Return and statement effect | GSTR-8 flows to supplier GSTR-2A Part C (`01-192`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-82-central-tax-english-2020.pdf)). Operator-liable lines use GSTR-1 15 or supplier 14(b) to respective GSTR-3B 3.1.1 buckets (`01-389`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). Reconcile income deduction against Form 140 (`02-090`, [Tax department](https://www.incometax.gov.in/iec/foportal/newformpage/forms/form140-um?mobile-app=1)). |
| Deadlines and limits | Operator pays and reports GST collection within ten days after month-end (`01-191`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). Check earlier credit or payment for income deduction (`02-020`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| What the platform checks | Rebuild gross from net and every settlement line. Prevent duplicate sales from platform and storefront imports. |
| Evidence | `01-189`, `01-190`, `01-191`, `01-192`, `01-202`, `01-209`, `01-389`, `02-020`, `02-046`, `02-048`, `02-090`, `11-078`, `11-079`, `11-123`, `11-124` |

## Contracts and corrections

### S26 Recurring and continuous services

| Field | Treatment |
|---|---|
| Situation | Illustrative. A studio bills ₹1,20,000 in advance for twelve months of support. The illustrative monthly release is ₹10,000 before tax. |
| Document and key fields | Keep contract, billing schedule, acceptance events, service period and termination notice. |
| GST treatment | Use domestic service place after exceptions (`01-039`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)). For timely invoices take earlier invoice or payment, for late billing compare provision with payment (`01-044`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). Keep earning dates separate. |
| Income-tax withholding or collection | Check service type under S22. For covered business rent section 393(1) item 2(ii) (194I) uses the ₹50,000 monthly or part-month threshold (`02-027`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| Accounting entry | `J016` debit customer, credit deferred subscriptions and output due. `J018` debit deferred subscriptions, credit earned revenue each interval. |
| Return and statement effect | Ordinary registered business invoice to GSTR-1 4A (`11-044`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm)) and GSTR-3B 3.1(a) (`01-388`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). |
| Deadlines and limits | For qualifying continuous services invoice by ascertainable due date, otherwise on receipt or applicable event completion. On cessation bill performance to date (`01-324`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). |
| What the platform checks | A gap or overlap in service periods is a check at level warn. [decision SWEEP-WF-18] Stop releases on termination and recompute the outstanding balance. |
| Evidence | `01-039`, `01-044`, `01-324`, `01-388`, `02-027`, `11-044` |

### S27 Vouchers and gift cards

| Field | Treatment |
|---|---|
| Situation | Illustrative. A shop issues a ₹2,000 gift card. The holder redeems ₹1,500 and lets the rest expire. |
| Document and key fields | Keep card token, issuer, distributor terms, issue receipt, redemption invoice, expiry and remaining value. |
| GST treatment | **A.** Separate voucher dealing from underlying supplies that may be taxable (`11-056`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2025-01/circular-no-243-2024.pdf)). Pure trading is outside GST (`11-057`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2025-01/circular-no-243-2024.pdf)), agency commission is a service (`11-058`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2025-01/circular-no-243-2024.pdf)). **B.** Breakage without redemption has no underlying supply (`11-059`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2025-01/circular-no-243-2024.pdf)). |
| Income-tax withholding or collection | Test distributor commission under section 393(1) item 1(ii) (194H), 2% over ₹20,000 (`02-025`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)) for specified payers (`02-021`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf)). |
| Accounting entry | `J167` debit bank ₹2,000, credit voucher liability. At redemption debit liability ₹1,500, credit retail sales and applicable output totalling ₹1,500. On approved expiry debit liability ₹500, credit voucher breakage income. |
| Return and statement effect | Reconcile card movements separately. Route taxable domestic redemption sales to GSTR-1 and GSTR-3B 3.1(a) (`01-388`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). |
| Deadlines and limits | Use the underlying goods invoice clock (`01-060`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)) or service test (`01-044`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). Track contractual expiry separately. |
| What the platform checks | The same redemption is never posted twice. [review S3-63] An uncovered redemption is a check at level warn and shows on the exception list. An early release of unexpired value takes money held for the holder, so it asks for a reason. Fund excess as Dr promotion expense, Cr customer or tender clearing. Never consume expired or used liability again. [decision SWEEP-WF-18] |
| Evidence | `01-044`, `01-060`, `01-388`, `02-021`, `02-025`, `11-056`, `11-057`, `11-058`, `11-059` |

### S28 Composition seller

| Field | Treatment |
|---|---|
| Situation | A small trader with a current composition election issues a customer bill. |
| Document and key fields | Bill of supply (`01-065`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)) with parties, serial, date, classification, description, net value and signature (`01-066`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| GST treatment | Section 10(1) prior-year ceiling ₹1.5 crore, ₹75 lakh for the listed states subject to exclusions (`01-012`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-05/notfctn-14-central-tax-english-2019.pdf)). Check common PAN and inter-state restrictions. No customer tax collection or ITC (`01-015`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). For other qualifying traders the central component is 0.5% of taxable state turnover (`01-014`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| Income-tax withholding or collection | For a resident seller, check section 393(1) item 8(ii) (194Q). Subject to exceptions, prior buyer business turnover above ₹10 crore brings 0.1% on the excess above ₹50 lakh, excluding other deductible or collectible cases (`02-043`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| Accounting entry | `J001` debit customer, credit sales only. `J168` debit composition levy expense, credit composition levy payable. |
| Return and statement effect | Quarterly CMP-08 and annual GSTR-4 (`01-169`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). Split operator-liable services in the annual breakdown (`01-359`, [Source](https://ifsca.gov.in/CommonDirect/ViewFile?fileName=central_tax_05_gst_27102026_20261104_1153.pdf&id=850da50e42b9c192894a42a7d2ca5719)). |
| Deadlines and limits | CMP-08 by the 18th after quarter (`01-169`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). Annual GSTR-4 by 30 June from financial year 2024–25 (`01-170`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf)). |
| What the platform checks | Monitor national turnover and destination before issue. Separate tax collection is a check at level warn that shows the consequence. [decision SWEEP-WF-12] Request review on a threshold crossing. |
| Evidence | `01-012`, `01-014`, `01-015`, `01-065`, `01-066`, `01-169`, `01-170`, `01-359`, `02-043` |

### S29 Correcting a reported invoice

| Field | Treatment |
|---|---|
| Situation | A filed sale shows the wrong amount or an order is cancelled after reporting. |
| Document and key fields | Keep original submission, accepted number, corrected fields, cancellation evidence and a versioned difference. |
| GST treatment | **A.** Same-period GSTR-1A permits optional additions and amendments (`01-149`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf)) except recipient GSTIN changes (`01-343`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf)). **B.** Test a genuine return under credit-note grounds (`01-069`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). Separate IRP cancellation (`01-206`, [Invoice portal](https://www.cgsthyderabadzone.gov.in/pages/news/1248einvoicefaq.pdf)) from return correction. |
| Income-tax withholding or collection | Reconcile any customer certificate already issued. Keep the original tax year on corrections to earlier periods (`02-005`, [Tax department](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/tds-compliance)). |
| Accounting entry | No debit or credit for a reporting-only fix. `J011` debit customer, credit sales and output for a real increase. `J009` debit returns and reversed output, credit customer for an approved return. |
| Return and statement effect | GSTR-1A updates supplier GSTR-3B and next-period recipient GSTR-2B (`01-150`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm)). Earlier registered outward invoices have GSTR-1 9A (`11-076`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm)). |
| Deadlines and limits | Once after later of GSTR-1 filing and due date, before same-period GSTR-3B (`01-150`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm)). Rectification closes at earlier of 30 November after the relevant financial year or annual filing (`11-083`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). For a credit note apply S11 (`01-070`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). |
| What the platform checks | Freeze the filed version. Unlocking close before corrected portal liability is compared with ledger deltas is a check at level ask for a reason. [decision SWEEP-WF-11] |
| Evidence | `01-069`, `01-070`, `01-149`, `01-150`, `01-206`, `01-343`, `02-005`, `11-076`, `11-083` |

## Collections and invoice controls

### S30 Bad debt and recovery

| Field | Treatment |
|---|---|
| Situation | Illustrative. A ₹20,000 balance has an ₹8,000 allowance. The owner approves write-off after collection efforts fail. |
| Document and key fields | Keep recovery correspondence, approval, original invoice, previous allowance and prior taxable income trail. |
| GST treatment | The documented credit-note grounds include excess value or tax, returns and deficiency (`01-069`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)) and qualifying discounts (`01-290`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). GST already paid cannot be adjusted for ordinary collection failure alone (`11-116`, [Tax board](https://cbic-gst.gov.in/sectoral-faq.html)). |
| Income-tax withholding or collection | None on the internal journal. For income deduction section 31 (`11-060`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf)) (legacy section 36 (`11-098`, [Tax department](https://www.incometaxindia.gov.in/documents/20117/43138/new-income-tax-bill-2025-navigator.pdf)), specifically 36(1)(vii) (`11-125`, [Secondary](https://taxguru.in/wp-content/uploads/2020/04/Xalted-Information-Systems-Pvt.-Ltd.-Vs-ITO-ITAT-Banglore.pdf))) requires a qualifying irrecoverable book write-off (`11-061`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf)), with trade debt included in current or earlier income (`11-062`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf)). A provision alone fails (`11-063`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf)). |
| Accounting entry | `J063` debit allowance ₹8,000 and uncovered loss ₹12,000, credit customer ₹20,000. `J064` on recovery debit bank, credit recovery income. |
| Return and statement effect | Reconcile write-offs to the income computation (`11-061`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf)) and retain any independently justified tax note in the GSTR-1 bridge (`11-043`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm)). |
| Deadlines and limits | Test the tax year of actual write-off (`11-061`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf)). Review any separate credit note by its own deadline (`01-070`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). |
| What the platform checks | The write-off asks for a reason by default; independent approval is an option the entity may set. [decision SWEEP-WF-16] Keep a recovery key after clearing the open item. |
| Evidence | `01-069`, `01-070`, `01-290`, `11-043`, `11-060`, `11-061`, `11-062`, `11-063`, `11-098`, `11-116`, `11-125` |

### S31 Interest and late fees

| Field | Treatment |
|---|---|
| Situation | Illustrative. A customer pays ₹1,000 extra for settling a goods invoice late. |
| Document and key fields | Record original invoice, term, overdue days, fee calculation and actual receipt. Link any debit note to the original (`01-072`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| GST treatment | Include charges for delayed consideration in supply value (`01-046`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). The addition is timed on supplier receipt for goods (`11-051`, [Tax board](https://cbic-gst.gov.in/pdf/CGST-Act-2017-amended-01012022.pdf)) and services (`11-013`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). |
| Income-tax withholding or collection | Review whether the contract creates separately classifiable interest. For covered resident interest screen section 393(1) item 5(iii) (194A) (`02-037`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). See [open questions](#open-questions-from-review). [review S3-54] |
| Accounting entry | `J169` debit bank, credit fee income and output GST only for a newly recognised fee. [review S3-63] For a prior accrual Dr bank and any evidenced TDS, Cr customer. Dr GST pending receipt, Cr output for the collected portion. |
| Return and statement effect | Map taxable domestic additions to the outward reconciliation (`01-388`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)) and registered debit notes to GSTR-1 9B (`11-043`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm)). |
| Deadlines and limits | Use actual receipt for the tax trigger (`11-051`, [Tax board](https://cbic-gst.gov.in/pdf/CGST-Act-2017-amended-01012022.pdf)) (`11-013`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)) and track issue month for a debit note (`01-069`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). |
| What the platform checks | Split the incoming amount between principal and late charge. Stop duplicate accrual and receipt postings. On cancelling a reminder notice, cancel each uncollected charge document it raised, or credit it where its freeze level bars cancellation, with tax as the rule pack in force requires. Where any of its charges has been collected, cancelling is a check at level ask for a reason, and if the user goes on, each collected charge document is cancelled or credited in the same way, the receipt is released from it and the amount becomes an unallocated credit of the customer, so it counts once. [gap GP-C-014] [decision SWEEP-WF-19] |
| Evidence | `01-046`, `01-069`, `01-072`, `01-388`, `02-037`, `11-013`, `11-043`, `11-051` |

### S32 Invoice series, fields, rounding and signature

| Field | Treatment |
|---|---|
| Situation | A business opens a new year with two billing locations and several invoice series. |
| Document and key fields | Rule 46 requires consecutive numbers up to 16 characters unique in the financial year, with letters, digits, slash or hyphen, date and registered party particulars (`01-062`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). Include classification, description, quantity and units, gross and taxable totals, rate and component amounts, place where required, differing delivery address, reverse-charge flag and signature subject to exceptions (`01-064`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). The supplier or authorised representative need not sign qualifying electronic GST invoices, bills of supply, tickets or similar documents issued under the applicable GST rule in accordance with the Information Technology Act, 2000 (`11-102`, [GST Council](https://gstcouncil.gov.in/sites/default/files/e-version-gst-flyers/Tax_Invoice_and_other_new.pdf)). |
| GST treatment | Invoice code guidance covers goods and services (`11-103`, [GST portal](https://tutorial.gst.gov.in/downloads/news/advisoryonhsnandgstr1.pdf)). HSN uses four digits through ₹5 crore preceding turnover and six above. Through that limit unregistered invoices may omit HSN (`01-029`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-78-central-tax-english-2020.pdf)). Check consumer fields (`01-063`, [Secondary](https://tgct.gov.in/tgportal/Docs/Notifications/TGST/GST%20Act%28s%29%20and%20Rule%28s%29-Bare%20Law%20%28November%2C%202025%29%20with%20cover%20page%20complete.pdf)) and IRN-embedded QR (`01-325`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-72-central-tax-english-2020.pdf)) separately. Round statutory sums to nearest rupee (`11-014`, [Tax board](https://cbic-gst.gov.in/hindi/CGST-bill-e.html)) with half up (`11-015`, [Tax board](https://cbic-gst.gov.in/hindi/CGST-bill-e.html)). See [open questions](#open-questions-from-review). [review S3-54] |
| Income-tax withholding or collection | None for numbering or rounding. Preserve underlying deduction base for independent review. |
| Accounting entry | `J060` debit customer, credit rounding gain on upward difference. `J061` debit rounding loss, credit customer downward. |
| Return and statement effect | GSTR-1 Table 12 splits business and consumer codes using master selection (`01-031`, [GST portal](https://tutorial.gst.gov.in/downloads/news/updated_advisory_hsn_table12_25042025.pdf)). Document details in Table 13 are required when business or consumer supplies appear (`01-258`, [GST portal](https://tutorial.gst.gov.in/downloads/news/updated_advisory_hsn_table12_25042025.pdf)). |
| Deadlines and limits | Check series at issue, using goods removal or delivery (`01-060`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)) and ordinary service invoice timing (`01-061`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| What the platform checks | Lock issued numbers, log voids, validate signature route and keep invoice rounding separate from aggregate tax rounding. |
| Evidence | `01-029`, `01-031`, `01-060`, `01-061`, `01-062`, `01-063`, `01-064`, `01-258`, `01-325`, `11-014`, `11-015`, `11-102`, `11-103` |

### S33 Cash, cheque, digital and unallocated receipts

| Field | Treatment |
|---|---|
| Situation | A customer pays by Unified Payments Interface (UPI), another sends a cheque that bounces, and a bank credit is unidentified. |
| Document and key fields | Capture payer, value date, channel, instrument or network reference, bank return reason and invoice allocations. |
| GST treatment | Keep settlement separate from the original sale. A service prepayment can change the tax point (`01-044`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). Screen unallocated cash against S10 before clearing it. |
| Income-tax withholding or collection | Section 186 (269ST (`11-093`, [Tax department](https://www.incometaxindia.gov.in/documents/20117/43138/new-income-tax-bill-2025-navigator.pdf))) tests receipts at ₹2 lakh or more per person per day, single transaction or one event or occasion per person. Use account-payee cheque or draft or permitted electronic channels, subject to institutional, section 185 and notified exceptions (`02-137`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). UPI qualifies (`02-324`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)). Match actual deductions under S22. |
| Accounting entry | `J071` debit cheque in collection, credit customer. `J072` debit bank, credit collection on clearance. A bounce before clearance uses J073 to debit customer and credit collection. After clearance [J073.1](/core/posting-rule-catalogue/#settlement-and-custody-variants) debits customer and credits bank. `J170` for an unknown payer debit bank, credit unidentified receipts. On allocation debit unidentified receipts, credit customer. [review S3-64] For direct confirmed UPI Dr bank, Cr customer. Use clearing instead of bank until provider settlement. For a cheque returned after clearance Dr customer, Cr bank. Reopen only the affected allocations, Dr bank charges and eligible input, Cr bank for fees and test any customer recharge separately. |
| Return and statement effect | Keep a receipt and bounce register. Screen section 63 auditees for Form 165 row 12 cash goods or service receipts above ₹2 lakh outside prior rows (`02-144`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)). |
| Deadlines and limits | Test aggregation before receipt (`02-137`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). Form 165 by 31 May following the financial year (`02-144`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)). |
| What the platform checks | Search across tills and split invoices. Match UPI reference once and hold a bounced instrument open for follow-up. |
| Evidence | `01-044`, `02-137`, `02-144`, `02-324`, `11-093` |

## Special arrangements

### S34 Security deposits and retention

| Field | Treatment |
|---|---|
| Situation | Illustrative. A client pays a refundable ₹30,000 security deposit and retains ₹5,000 from a certified bill. |
| Document and key fields | Record refund conditions, appropriation authority, certification date and whether entitlement is conditional. |
| GST treatment | **A.** Deposit counts as payment only when applied as consideration (`11-016`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-04/annexure-3_cgst-act_2017.pdf)). **B.** Recheck the service clock (`01-044`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)) and agreed value (`01-046`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)) before reducing any billed amount for retention. |
| Income-tax withholding or collection | Under sections 185 and 188 (269SS (`11-094`, [Tax department](https://www.incometaxindia.gov.in/documents/20117/43138/new-income-tax-bill-2025-navigator.pdf)) and 269T (`11-095`, [Tax department](https://www.incometaxindia.gov.in/documents/20117/43138/new-income-tax-bill-2025-navigator.pdf))) test loan, deposit or property advance acceptance and repayment separately at ₹20,000 including outstanding aggregation with special cases (`02-138`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). Refer actual rent to the rent test (`02-027`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). [review S3-54] Expect the client to deduct on the full bill, retention included, when it credits the bill (`S-LIT-012`) [review L2-016] |
| Accounting entry | `J171` debit bank, credit refundable cash deposits. `J021` debit retention receivable, credit contract asset when the conditional right becomes unconditional. |
| Return and statement effect | Track deposits and retentions separately. Bridge taxable domestic bills to GSTR-3B 3.1(a) (`01-388`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). |
| Deadlines and limits | Diary contractual release and check continuous billing milestones (`01-324`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)) independently of collection. |
| What the platform checks | No revenue is posted by itself on a refundable deposit; booking it as revenue by hand is a check at level warn that shows the consequence. [decision SWEEP-WF-12] A release or appropriation that is not signed is a check at level warn. [decision SWEEP-WF-13] Maintain retention ageing. |
| Evidence | `01-044`, `01-046`, `01-324`, `01-388`, `02-027`, `02-138`, `11-016`, `11-094`, `11-095` |

### S35 Works contracts and running-account bills

| Field | Treatment |
|---|---|
| Situation | Illustrative. A builder earns ₹1 lakh of work and bills it with ₹10,000 unconditional retention before tax. |
| Document and key fields | Keep measurement book, engineer certificate, running bill, previous bill total, material transfer, site and retention terms. |
| GST treatment | Specified immovable-property work involving transfer of property in goods meets the works contract definition (`11-017`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-04/annexure-3_cgst-act_2017.pdf)). The composite works contract is services (`11-018`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-04/annexure-3_cgst-act_2017.pdf)). For both parties and site in India use site location (`11-090`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-04/workscontractservices_pra.pdf#page=7)). Check service timing (`01-044`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)) and construction credit restrictions (`01-216`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)) separately. See [open questions](#open-questions-from-review). [review S3-54] |
| Income-tax withholding or collection | Section 393(1) item 6(i) (194C) for designated payers (`02-022`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)) uses 1% for individual or HUF contractor, 2% others, above ₹30,000 single or ₹1 lakh aggregate (`02-038`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). The builder's own taxable contract revenue includes retention as the work progresses, not on release (`S-LIT-001`) [review L2-017] |
| Accounting entry | `J019` debit contract asset, credit progress revenue. `J020` debit collectible customer plus unconditional retention, credit contract asset and output due. |
| Return and statement effect | Reconcile registered domestic bills to GSTR-1 4A (`11-044`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm)) and GSTR-3B 3.1(a) (`01-388`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)), separately tracking certified and unbilled work. |
| Deadlines and limits | For continuous supplies use due date, receipt or linked completion as applicable (`01-324`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). Check earlier credit or payment for covered deduction (`02-020`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| What the platform checks | Subtract previously certified work and recover advances once. Do not treat cumulative measurements as a fresh bill. |
| Evidence | `01-044`, `01-216`, `01-324`, `01-388`, `02-020`, `02-022`, `02-038`, `11-017`, `11-018`, `11-044`, `11-090` |

### S36 Agents and consignment

| Field | Treatment |
|---|---|
| Situation | Illustrative. A principal sends stock to a selling agent who collects ₹50,000 and retains a fee. |
| Document and key fields | Record custody, authority to sell, name on the onward invoice, remittance advice and commission bill. |
| GST treatment | **A.** Principal-to-agent goods for sale on the principal’s behalf (`11-019`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-04/annexure-3_cgst-act_2017.pdf)) enter the agency test where the agent invoices in its own name (`11-054`, [Tax board](https://cbic-gst.gov.in/pdf/Circular_57-31_Principal_Agent.pdf)). **B.** Issuing in the principal’s name falls outside this Schedule I entry (`11-055`, [Tax board](https://cbic-gst.gov.in/pdf/Circular_57-31_Principal_Agent.pdf)). Use open market value for principal-agent goods (`11-112`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-04/notfctn-10-central-tax-english.pdf)) or, for onward supply, the supplier may choose 90% of the recipient’s unrelated like-goods selling price (`11-113`, [Tax board](https://cbic-gst.gov.in/valuation-rules.html)). Check fee place separately (`01-039`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)). |
| Income-tax withholding or collection | Screen covered brokerage under section 393(1) item 1(ii) (194H) at 2% above ₹20,000 (`02-025`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)) for specified payers (`02-021`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf)). |
| Accounting entry | Agent books `J023` debit bank, credit principal payable. `J024` debit principal payable, credit commission and output. `J025` debit principal payable, credit bank for the balance. |
| Return and statement effect | Keep custody separate from earned fees. Map each issuer’s taxable registered business invoices to GSTR-1 4A (`11-044`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm)). |
| Deadlines and limits | Test goods invoice by removal where supply involves movement (`01-060`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)) and fee invoice ordinarily within 30 days (`01-061`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| What the platform checks | A missing agency contract or sample customer invoice is a check at level warn. [decision SWEEP-WF-13] Warn when a collection made for the other party is booked as own revenue. [decision SWEEP-WF-14] |
| Evidence | `01-039`, `01-060`, `01-061`, `02-021`, `02-025`, `11-019`, `11-044`, `11-054`, `11-055`, `11-112`, `11-113` |

### S37 Consumer dynamic QR code

| Field | Treatment |
|---|---|
| Situation | A large retailer presents a counter code for a consumer to scan and pay. |
| Document and key fields | Capture supplier GSTIN, UPI identifier, account, Indian Financial System Code, invoice date and number, total and tax split (`01-090`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-06/circular_refund_146.pdf)). |
| GST treatment | Apply the B2C dynamic QR test above ₹500 crore, subject to specified Rule 54 and integrated tax section 14 exclusions. A displayed code with payment cross-reference can qualify (`01-086`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-14-central-tax-english-2020.pdf)). Exports are outside this requirement (`01-090`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-06/circular_refund_146.pdf)). |
| Income-tax withholding or collection | None on code generation. Test actual receipt separately under S33. |
| Accounting entry | `J004` debit settlement clearing, credit sales and output. `J005` debit bank, gateway charges and eligible input, credit clearing. |
| Return and statement effect | Preserve scan and payment references. Consolidate local consumer sales (`01-151`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf)) into GSTR-1 Table 7 (`01-388`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). |
| Deadlines and limits | Check any preceding financial year from 2017–18 (`01-087`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-71-central-tax-english-2020.pdf)) and validate the payment reference at issue. |
| What the platform checks | Verify the payee against the approved account. Keep the payment code separate from the IRN verification code (`01-325`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-72-central-tax-english-2020.pdf)). |
| Evidence | `01-086`, `01-087`, `01-090`, `01-151`, `01-325`, `01-388` |

### S38 Second-hand margin and pure agent costs

| Field | Treatment |
|---|---|
| Situation | Illustrative. A dealer resells a used desk bought for ₹8,000 for ₹10,000. A service firm separately recovers a filing fee. |
| Document and key fields | Keep purchase and sale links, processing history and credit trail. For agency keep appointment, authority, third-party receipt and a separate invoice line (`11-036`, [Tax board](https://cbic-gst.gov.in/pdf/01072020_CGST-Rules-2017-Part-A-Rules.pdf)). |
| GST treatment | **A.** For qualifying dealers with no purchase credit and no change in nature (`11-020`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)) use positive selling less purchase price (`11-021`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)), here ₹2,000. **B.** Pure-agent exclusion requires all conditions (`11-034`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)) including contract (`11-022`, [Tax board](https://cbic-gst.gov.in/valuation-rules.html)), no title (`11-023`, [Tax board](https://cbic-gst.gov.in/valuation-rules.html)), no own use and actual recovery (`11-024`, [Tax board](https://cbic-gst.gov.in/valuation-rules.html)), authorised payment (`11-035`, [Tax board](https://cbic-gst.gov.in/pdf/cgst-rules-30122017.pdf)) and procurement additional to own services (`11-037`, [Tax board](https://cbic-gst.gov.in/pdf/01072020_CGST-Rules-2017-Part-A-Rules.pdf)). |
| Income-tax withholding or collection | Run goods screening (`02-043`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)) or professional fee screening (`02-040`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)) separately. Flag reimbursement components for approval. See [open questions](#open-questions-from-review). [review S3-54] |
| Accounting entry | `J001` debit customer, credit sales and output on approved value. `J150` debit cost of goods sold, credit stock. `J172` for a pure agent outlay debit customer outlays recoverable, credit bank. Reverse on reimbursement. |
| Return and statement effect | Bridge invoice consideration to taxable domestic turnover in GSTR-3B 3.1(a) (`01-388`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)) with separate cost and pass-through columns. |
| Deadlines and limits | Use ordinary goods (`01-060`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)) or service issue timing (`01-061`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)) after choosing the document route. |
| What the platform checks | A negative margin is not set off against other items by default; setting it off is a check at level warn that shows the consequence. [decision SWEEP-WF-12] An underlying receipt that does not agree to the amount recovered is a check at level warn. [decision SWEEP-WF-13] |
| Evidence | `01-060`, `01-061`, `01-388`, `02-040`, `02-043`, `11-020`, `11-021`, `11-022`, `11-023`, `11-024`, `11-034`, `11-035`, `11-036`, `11-037` |

## Period end

### S39 Turnover cut-off and unbilled revenue

| Field | Treatment |
|---|---|
| Situation | Illustrative. At close ₹40,000 earned on a project remains unbilled. Another customer has prepaid next year. |
| Document and key fields | Link dispatches, proof of completion, progress schedules, invoices, notes and filed snapshots to one cut-off worksheet. |
| GST treatment | Test goods invoice limb (`01-043`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-05/notfctn-66-central-tax-english.pdf)), service timing (`01-044`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)) and credit-note cutoff (`01-070`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)) independently of revenue recognition. |
| Income-tax withholding or collection | Reconcile customer deductions to Form 140 (`02-090`, [Tax department](https://www.incometax.gov.in/iec/foportal/newformpage/forms/form140-um?mobile-app=1)) and carry pre-cutover triggers in the earlier regime (`02-003`, [Tax department](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/tds-compliance)). |
| Accounting entry | `J019` debit contract asset, credit progress revenue. `J018` debit deferred subscriptions, credit earned subscriptions for elapsed service. |
| Return and statement effect | [review S3-65] Start with net billings excluding GST. Add closing less opening earned unbilled balances and opening less closing billed deferrals. Show non-revenue movements separately. A 40,000 opening asset still unbilled at close adds zero. On billing previously earned work Dr customer, Cr contract asset and any incremental output. Compare with books sales. Reconcile advances, notes, exempt lines and exports through GSTR-1 to GSTR-3B (`01-388`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). Check GSTR-9C turnover adjustments (`01-358`, [Source](https://ifsca.gov.in/CommonDirect/ViewFile?fileName=central_tax_05_gst_27102026_20261104_1153.pdf&id=850da50e42b9c192894a42a7d2ca5719)). |
| Deadlines and limits | Covered annual filing by 31 December after year-end with GSTR-9C above ₹5 crore subject to exclusions (`01-172`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-30-central-tax-english-2021.pdf)). Check annual exemption through ₹2 crore from 2024–25 (`01-173`, [Source](https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTN1519092025.pdf)). |
| What the platform checks | Reconcile in both directions by registration. Ask for the reason, amount and expected clearing month of every difference; a difference without them is a check at level warn and stays on the exception list. [decision SWEEP-WF-13] |
| Evidence | `01-043`, `01-044`, `01-070`, `01-172`, `01-173`, `01-358`, `01-388`, `02-003`, `02-090` |

### S40 Customer confirmations and ageing

| Field | Treatment |
|---|---|
| Situation | Illustrative. A customer confirms ₹90,000 against ₹1 lakh outstanding. Investigate the difference before changing the ledger. |
| Document and key fields | Freeze customer, document, due date, allocation, dispute, collection evidence and unbilled schedule at the reporting date. |
| GST treatment | Revisit differences as genuine note candidates under the documented grounds (`01-069`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). Design never changes output from a confirmation alone. |
| Income-tax withholding or collection | None on confirmation. Match claimed deductions to ordinary certificate 131 (`02-102`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)). |
| Accounting entry | No debit or credit for confirmation. `J062` debit credit loss expense, credit loss allowance on approved remeasurement. |
| Return and statement effect | Schedule III receivable ageing (`04-029`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content)) separates disputed and credit-quality categories, unbilled amounts and bands below six months, six to twelve months, one to two, two to three and over three years (`02-165`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content)). |
| Deadlines and limits | Take a reporting-date snapshot and set an internal reply deadline. Test actual tax notes separately (`01-070`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). |
| What the platform checks | Tie band totals plus separate amounts to control. A difference without independent evidence is a check at level warn. [decision SWEEP-WF-13] Recheck collections after close. |
| Evidence | `01-069`, `01-070`, `02-102`, `02-165`, `04-029` |

## Further month-end cases

Use the linked scenarios for return fields and due dates. All numbers here are illustrative. Apply confirmed evidence and post each referenced leg once.

### S41 Combined government deductions

[review S3-81] A certified bill has 1,000 open and no earlier retention split. Confirm GST deduction by contract under S23, income withholding under S22 or S35, and release conditions under S34. Neither deduction changes output GST.

Dr bank 850, Dr income TDS 20, Dr GST TDS receivable 20, Dr unconditional retention 100, Cr customer 990. Leave 10 disputed. Match GST cash and income certificate separately. If bank was already booked debit unidentified receipts instead. Never split retention twice.

### S42 Mixed tenders and cash returns

[review S3-82] For an inclusive sale of 118 with approved GST 18, record cash 50 and confirmed digital 68 by till and network reference. Personal buyer, no assumed TDS or TCS. Test S33 cash aggregation and S11 before output relief.

Dr cash 50, Dr clearing 68, Cr sales 100, Cr output 18. On full eligible return Dr returns 100, Dr output 18, Cr refund due 118. Dr refund due 118, Cr cash 50 and Cr clearing 68 for a provider offset. For recovered stock Dr inventory, Cr cost of sales at recovered cost. Ask for a reason for tender changes.

### S43 Delivery failure and cash on delivery

[review S3-83] Match carrier delivery, refusal, collection and return by parcel. Where control stays with seller, dispatch alone earns no revenue. Test invoice and GST timing under S01 to S03 independently. Review S25 operator withholding and GST collection, including direct payments.

Dr goods in transit 60, Cr inventory 60. Reverse custody on failed delivery. If already billed Dr customer 118, Cr deferred sales 100, Cr output 18. On eligible cancellation Dr deferred sales 100, Dr output 18, Cr customer 118 under S11. On success instead release deferred to revenue and Dr cost of sales, Cr transit 60. Dr carrier receivable, Cr customer on collection. Clear on payout under S25.

### S44 Customer and supplier setoff

[review S3-84] Match reciprocal invoices within one entity, legal counterparty and currency. Capture authority and effective date. Keep both GST supplies gross. Test S22 and P20 before offset and document settlement for P11 and P18. Ask for a reason on disputed authority.

With receivable 118 and payable 70 after deductions, Dr supplier 70, Cr customer 70. Leave 48 collectible. No bank movement. Reverse by linked allocations on both sides if rescinded.

### S45 Foreign payout with deductions

[review S3-85] Match each remittance share to invoice, shipping or service proof and certificate. Keep S13 export tests and refund status separate from bank fees. Evaluate import GST and withholding on any foreign service charge under P07. A foreign deduction needs independent evidence.

For receivable carried at 1,000 and gross settlement 980, Dr bank 940, Dr fees 10, Dr evidenced foreign tax recoverable 30, Dr FX loss 20, Cr customer 1,000. Without evidence leave the affected share open and remeasure that share separately.

### S46 Credit sale financed by a lender

[review S3-86] Track financed slice, delivery order, disbursement, recourse and reserve. Invoice the full sale under S03. Test S22 or S24 for the sale and P02 for lender charges. Fees require separate input evidence. Ask for a reason on conflicting assignments.

If the lender assumes the buyer obligation unconditionally, Dr lender receivable 100, Cr customer 100. Dr bank 94.10, Dr fee 5, Dr eligible input 0.90, Cr lender receivable 100 on settlement. Otherwise keep customer exposure and use the [financing workflow](/workflows/loans-and-capital/#financing-an-invoice) for borrowings.

### S47 Replacement and warranty

[review S3-87] Link serials, inspection, warranty coverage and any third-party recharge. Test free-issue treatment separately under S19, a true return under S11 and recharge under S04. Screen any service withholding under S22. Assume no further tax or consideration in the covered replacement example.

Dr warranty provision 70 and Dr warranty expense 10, Cr replacement inventory 80. On supported recovery Dr salvage inventory 5, Cr warranty cost 5. A principal claim has its own approval and ageing. Avoid a second sale or credit for the same replacement.

### S48 Progress invoice and late proof

[review S3-88] Track service completion, proof due, acceptance, unconditional entitlement and billing separately by site or trip. Missing proof warns with the approaching service tax point under S04 or S26. Check contractor deduction under S35 including customer credits before cash.

Where earned but conditional, Dr contract asset 100, Cr revenue 100. If GST of 18 falls due earlier than billing and is recoverable from the client, Dr unbilled tax recoverable 18, Cr output 18. At approval Dr customer 118, Cr contract asset 100, Cr unbilled tax recoverable 18. Do not repeat output.

### S49 Late chargeback and reversal

[review S3-89] Match provider dispute ID, original payment, response deadline and representment result. S11 controls GST relief and S22 or S25 controls any deduction correction. Assume no sale correction on opening dispute.

Dr disputed receivable 100, Cr bank 100 when debited after settlement. If successful Dr bank 100, Cr dispute 100. On final loss instead Dr customer if enforceable or loss 100, Cr dispute 100. Book a separate fee and any eligible input against the actual fee debit.

### S50 Renewal cancelled after partial service

[review S3-90] Link the agreement revision, original service period, earned units and cancellation date. Test S09 and S11 for GST relief and match any S22 certificate change. Assume an accepted tax note for the unused period.

Of 120 deferred, 50 is earned. Cancel 40 of future service with supported GST reduction 7.20 at an assumed 18%. Dr deferred revenue 40, Dr output 7.20, Cr customer 47.20. Release only 30 more. For refund Dr customer 47.20, Cr bank 47.20. Supersede pending releases and keep the original posted 50.

### S51 Wrong GST head

[review S3-121] A seller discovers that a filed inter-state sale was treated as local and both local components were paid. Verify the place evidence and preserve the filed invoice. Under the covered correction route pay the correct tax and track the original payment for refund. For a current transaction measure the ordinary two-year window from correct payment. Avoid a second refund where tax was adjusted by credit note (`R-WF-025`).

For 9 plus 9 already paid and IGST due 18, Dr supported refund receivable 18 or expense if unrecoverable, Cr IGST due 18. Dr IGST due 18, Cr permitted tax ledger 18 on discharge. Dr bank, Cr receivable for the amount recovered. Reconcile outward amendments under S29, alert the buyer under P51 and retain the original S22 deduction unless independently corrected. No second sale.

## Rules that changed recently or will change

| Date | Effect |
|---|---|
| 1 August 2023 | E-invoice turnover boundary moved from above ₹10 crore to above ₹5 crore (`01-084`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/10ct_eng.pdf)). |
| 10 July 2024 | Central operator collection moved from 0.5% to 0.25% (`01-190`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-15-2024-11072024.pdf)). Rajasthan also substituted 0.25% with effect from that date (`11-124`, [Source](https://finance.rajasthan.gov.in/PDFDOCS/TAX/GST/13964.pdf)). |
| 1 August 2024 | Large inter-state consumer boundary fell from above ₹2.5 lakh to above ₹1 lakh (`01-151`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf)). |
| 1 October 2024 | Operator income withholding moved from 1% to 0.1% under 194O (`02-243`, [Gazette](https://egazette.gov.in/WriteReadData/2024/256436.pdf?v=20261124003310)). |
| 1 April 2025 | General goods collection under 206C(1H) ceased (`02-263`, [Gazette](https://egazette.gov.in/WriteReadData/2025/262125.pdf)). The IRP 30-day limit applies from ₹10 crore (`01-103`, [Invoice portal](https://einvoice6.gst.gov.in/content/release-notes/)). |
| July 2025 return | The portal advisory directs outward liability corrections through GSTR-1A (`01-157`, [Maharashtra GST](https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760596521_352%20Advisory%20regarding%20non-editable%20of%20auto-populated%20liability%20in%20GSTR-3B.pdf)). Inter-state GSTR-3B 3.2 details became non-editable from November 2025 (`01-262`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2025-12/newsletter_november_2025.pdf)). |
| 1 October 2025 | Supplier credit-note relief tests actual reversal by registered recipients or passing of incidence in other cases (`01-071`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). |
| 1 April 2026 | Income-tax Act 2025 applies to tax years starting from this date. Prior financial year returns stay under the 1961 Act (`02-001`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/Guide%20to%20IT%20Act%202025%20forms.pdf)). Scrap collection rose from 1% to 2% (`02-268`, [Gazette](https://egazette.gov.in/WriteReadData/2026/271439.pdf)). |
| 1 October 2026 | Export amendment took effect (`11-065`, [Reserve Bank](https://rbi.org.in/Scripts/NotificationUser.aspx?Id=13714&Mode=0)), replacing fifteen months with nine (`11-066`, [Reserve Bank](https://rbi.org.in/Scripts/NotificationUser.aspx?Id=13714&Mode=0)) and eighteen with twelve in the first proviso (`11-067`, [Reserve Bank](https://rbi.org.in/Scripts/NotificationUser.aspx?Id=13714&Mode=0)). See S13 for scope. |
| 1 November 2026 | Commencement (`01-288`, [Source](https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTN0331126.pdf)) replaced the earlier agreement and invoice-link test (`01-047`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)) with the note and attributable reversal test (`01-289`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)) and expressly added discounts as a note ground (`01-290`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). Check the expanded registered waste categories for GST deduction (`01-184`, [Source](https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTN0731126.pdf)). |
| 1 January 2027, announced | Covered e-invoicing expands to specified reverse-charge receipts and service imports (`01-309`, [Gazette](https://egazette.gov.in/WriteReadData/2026/277451.pdf)). The invoice schema moves from version 1.1 to 1.2 (`01-311`, [Gazette](https://egazette.gov.in/WriteReadData/2026/277451.pdf)). Revised GSTR-7A Table 7 adds document details (`01-312`, [Gazette](https://egazette.gov.in/WriteReadData/2026/277451.pdf)). |
| 2027, announced proposal | The proposed e-way bill number length moves from 12 to 14 and the consolidated number from 10 to 11 (`01-313`, [GST portal](https://docs.ewaybillgst.gov.in/Documents/ewb_no_14digits_advisory.pdf)). Require production confirmation before changing validation. |
| 1 April 2027, announced | Capital credit for specified refunds uses availment from this date with a 60-month allocation and conditions (`01-316`, [Source](https://ifsca.gov.in/CommonDirect/ViewFile?fileName=central_tax_05_gst_27102026_20261104_1153.pdf&id=850da50e42b9c192894a42a7d2ca5719)). |

## New claims added in this pass

The shared ledger `research/deep/claims/11-ar-ap-scenarios.jsonl` contains 127 new claims. The review adds a separate claims ledger.

## What this does not establish

A worked invoice cannot establish the classification of a particular product, customer exemption or refund entitlement. Confirm the contract, place evidence and effective notification before release. Use the [sales workflow](/workflows/sales-and-receivables/) for operational sequencing.

## Open questions from review

[review S3-54] Not verified: confirm from the notified text. These questions stay open for the indicated scenarios.

| Scenario | Open question |
|---|---|
| [S06](#s06-exempt-nil-rated-and-non-gst-lines) | A bill of supply covers exempt goods and services. Nil, exempt and non-GST values go in their own return lines, and a receipt that is not a supply is not reported. The form for a standalone non-GST sale, such as fuel or liquor, follows the State law [review L1-121] [review L1-116] |
| [S16](#s16-movement-approval-sales-and-job-work) | Delhi needs no e-way bill up to ₹1 lakh within Delhi (`S-LGS-062`) [review L1-011]. Load other State limits from their own notifications. Accept 12 to 14 digits. The official notes describe the longer numbers for the sandbox (`S-LGS-061`), and the production date needs a live check [review L1-006] |
| [S20](#s20-disposal-of-used-capital-goods) | The Act gives no priority between rule 40(2) (`S-LGS-083`) and rule 44(6) (`S-LGS-084`). Default to rule 40(2), compare it with tax on the price and pay the higher. Show the rule 44(6) figure and warn when it is larger [review L1-019] |
| [S21](#s21-outward-reverse-charge) | A supplier whose taxable supplies are all taxed in the recipient's hands is exempt from registration. From 1 November 2026 this does not cover used cooking oil, plastic, tyre, metal scrap or e-waste suppliers (`S-LGS-010`) [review L1-028] |
| [S25](#s25-marketplace-sales-and-settlements) | State counterpart notifications outside the illustrated jurisdiction |
| [S31](#s31-interest-and-late-fees) | Income-tax character of an unusual late fee. Default to other business income [review L2-104] |
| [S32](#s32-invoice-series-fields-rounding-and-signature) | Any service-specific SAC concession beyond the general coding guidance |
| [S34](#s34-security-deposits-and-retention) | Contract-specific GST base for retention. Income-tax timing is settled in S34 and S35 [review L2-016] [review L2-017] |
| [S38](#s38-second-hand-margin-and-pure-agent-costs) | Income-tax treatment of a reimbursement billed inside a fee. A separately billed actual cost with proof is left out by default [review L2-104] |

Recipient-generated IRNs use the same test as other e-invoices, turnover that exceeds ₹5 crore (`S-LGS-005`, `S-LGS-006`) [review L1-005]. The production schema needs a sandbox test [review L1-122]. Which State notifications govern the specific scrap trade and what extensions has the dealer actually granted? Confirm effective versions before relying on the inherited examples.
