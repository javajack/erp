---
title: "Purchases and payables: scenario catalogue"
description: "Follow a purchase from receipt through credit review, payment and close with dated Indian tax evidence and journal entries."
sidebar:
  order: 13
---

[core] Bill examples. [module: trade] Orders and landed costs. [module: inventory] Physical returns. [module: manufacturing] Job work. Use [one source](/modules/module-contract/).

Use this catalogue to trace a purchase from receipt through credit review, payment and close. Tax positions are tied to evidence as at **26 December 2026**. Platform controls are proposed design. All rupee examples and assumed rates are illustrative.

[review S3-66] The two scenario catalogues follow the workflow pages in the sidebar.

## How to read a scenario

Start with the situation and document. Letters distinguish cases that need different treatment. Read the tax, reporting and deadline rows together. Follow the [posting-rule catalogue](/core/posting-rule-catalogue/) for debit and credit directions.

- **Law and portal practice.** Each cited proposition links a claim to its source. The evidence row lists the claims for that case. A portal instruction describes filing behaviour within its stated scope.
- **Accounting.** Journal identifiers describe the book event. Use the applicable recognition policy and post only the legs supported by the facts.
- **Design.** Field capture, routing, review holds, suggested reconciliations and checks are product choices. “None” describes the assumed transaction. Resolve flagged gaps before automating the affected decision.
- **Check levels.** [review S3-68] Apply the [workflow contract](/workflows/finance-routines/#workflow-contract) to every case. Default to warn unless stated, ask for a reason for outside interests and let the entity raise or lower the level. Preview each scenario as linked events with stable source and line IDs, journal totals, tax trace, filing period and evidence. Alternative legs are exclusive for the same amount. Stock entries assume perpetual books. In periodic books use purchases and the period-end adjustment without a second movement journal. An override is recorded (who, when, what the check said, the reason) and shown on the exception list.

GST means goods and services tax. CGST, SGST and IGST denote central, state and integrated tax respectively. GSTIN means GST identification number, ITC means input tax credit and IMS means Invoice Management System. GSTR denotes a GST return or statement. TDS and TCS mean tax deducted and collected at source respectively. PAN means permanent account number and HUF means Hindu undivided family. MSME means micro, small and medium enterprises. ISD means input service distributor. PMT and DRC identify payment and demand or recovery forms.

For income tax use the 2025 Act for tax years beginning on or after 1 April 2026 (`02-001`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/Guide%20to%20IT%20Act%202025%20forms.pdf)). Parentheses after a current provision identify the legacy section when supported. Apply an earlier credit or payment trigger to its own period (`02-003`, [Tax department](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/tds-compliance)). Ordinary GSTR-1 is due by the 11th after the month or the 13th after the quarter (`01-140`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR_1.htm)) and GSTR-3B by the 20th after the month or the 22nd or 24th after the quarter according to state (`01-144`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). Check extensions before setting reminders.

## Which scenario applies

Start with the bill or the action on an existing balance. For a new bill, check reverse charge and withholding separately.

```mermaid
flowchart TD
  A{What needs attention}
  A -- correction --> B[Matching P13, returns P14<br/>Withholding P20, schemes P34]
  A -- settlement --> C[Advances P15, small suppliers P18<br/>Cards P29, currency P33<br/>Payment and close P37 to P40]
  A -- purchase --> D{Domestic or import}
  D -- import --> E[Goods P06, services P07]
  D -- domestic --> F{Supplier registered}
  F -- no --> G[Unregistered P03]
  F -- yes --> H[Regular P01 and P02<br/>Composition P04]
  G --> I
  H --> I
  E --> I
  I{What was bought}
  I -- goods --> J[Receipt P16, direct delivery P17<br/>Branches P28, schemes P34]
  I -- service --> K[Expenses P21 to P25<br/>Job work P26, distribution P27<br/>Works P30]
  I -- asset --> L[Capital goods P08<br/>Installation P35]
  J --> M
  K --> M
  L --> M
  M{Reverse charge}
  M -- yes --> N[Recipient P05, import P07, rent P21]
  N --> O
  M -- no --> O{Withholding}
  O -- yes --> P[Service P02, overseas P07<br/>Goods P19, mechanics P20, rent P21]
  P --> Q
  O -- no --> Q[Credit P09 to P13, use P36<br/>Supplier and fraud checks P31 and P32]
  Q --> C
```

## Scenario index

Each identifier (ID) links to its scenario. Frequency is a design estimate for an ordinary small or medium enterprise.

| ID | Scenario | Frequency | Main tax hooks | Link |
|---|---|---|---|---|
| P01 | Registered goods bills | daily | Local and inter-state credit | [Open](#p01-registered-goods-bills) |
| P02 | Service bills and resident withholding | daily | Contractors fees rent commission and interest | [Open](#p02-service-bills-and-resident-withholding) |
| P03 | Unregistered supplier | weekly | Reverse charge screening | [Open](#p03-unregistered-supplier) |
| P04 | Composition supplier | weekly | Bill of supply | [Open](#p04-composition-supplier) |
| P05 | Reverse charge purchases | weekly | Recipient documents and cash tax | [Open](#p05-reverse-charge-purchases) |
| P06 | Imported goods and landed cost | weekly | Customs and import credit | [Open](#p06-imported-goods-and-landed-cost) |
| P07 | Imported services and non-resident remittances | monthly | Import reverse charge and withholding | [Open](#p07-imported-services-and-non-resident-remittances) |
| P08 | Capital goods and changes of use | occasional | Credit and depreciation | [Open](#p08-capital-goods-and-changes-of-use) |
| P09 | Blocked credits | daily | Eligibility exceptions | [Open](#p09-blocked-credits) |
| P10 | Shared taxable and exempt inputs | monthly | Common credit reversal | [Open](#p10-shared-taxable-and-exempt-inputs) |
| P11 | Credit conditions, payment and supplier default | daily | ITC reversal and reclaim | [Open](#p11-credit-conditions-payment-and-supplier-default) |
| P12 | Last date to claim credit | monthly | Invoice and debit note years | [Open](#p12-last-date-to-claim-credit) |
| P13 | Invoice Management System actions | daily | Accept reject or defer | [Open](#p13-invoice-management-system-actions) |
| P14 | Purchase returns and supplier notes | weekly | Reversing prior credit | [Open](#p14-purchase-returns-and-supplier-notes) |
| P15 | Supplier advances | weekly | Payment trigger | [Open](#p15-supplier-advances) |
| P16 | Unbilled receipts, transit and part deliveries | daily | Receipt gate | [Open](#p16-unbilled-receipts-transit-and-part-deliveries) |
| P17 | Bill-to ship-to purchases | weekly | Deemed receipt | [Open](#p17-bill-to-ship-to-purchases) |
| P18 | Micro and small enterprise bills | weekly | Payment interest and deduction | [Open](#p18-micro-and-small-enterprise-bills) |
| P19 | Goods withholding and seller collection | weekly | Purchase threshold and overlap | [Open](#p19-goods-withholding-and-seller-collection) |
| P20 | Withholding mechanics and corrections | daily | PAN certificates and remittance | [Open](#p20-withholding-mechanics-and-corrections) |
| P21 | Business and individual rent | monthly | Rent TDS and reverse charge | [Open](#p21-business-and-individual-rent) |
| P22 | Employee travel and expense claims | weekly | Location and credit | [Open](#p22-employee-travel-and-expense-claims) |
| P23 | Petty cash purchases | daily | Cash expense limits | [Open](#p23-petty-cash-purchases) |
| P24 | Prepaid subscriptions and insurance | monthly | Expense and credit dates | [Open](#p24-prepaid-subscriptions-and-insurance) |
| P25 | Bank charges, utilities and telecom | monthly | Alternative evidence | [Open](#p25-bank-charges-utilities-and-telecom) |
| P26 | Job work and conversion charges | weekly | Custody and processing | [Open](#p26-job-work-and-conversion-charges) |
| P27 | Input service distribution | monthly | ISD across registrations | [Open](#p27-input-service-distribution) |
| P28 | Inward branch transfers | weekly | Distinct registrations | [Open](#p28-inward-branch-transfers) |
| P29 | Corporate cards and marketplace bills | weekly | Seller identity and duplication | [Open](#p29-corporate-cards-and-marketplace-bills) |
| P30 | Works bills, retention and mobilisation | monthly | Construction and contractor tax | [Open](#p30-works-bills-retention-and-mobilisation) |
| P31 | Cancelled or non-filing supplier | weekly | Credit restrictions | [Open](#p31-cancelled-or-non-filing-supplier) |
| P32 | Duplicate bills and bank change fraud | daily | Duplicate credit prevention | [Open](#p32-duplicate-bills-and-bank-change-fraud) |
| P33 | Foreign currency supplier bills | monthly | Translation and settlement | [Open](#p33-foreign-currency-supplier-bills) |
| P34 | Free goods and supplier schemes | monthly | Promotions and rebates | [Open](#p34-free-goods-and-supplier-schemes) |
| P35 | Fixed asset installation and commissioning | occasional | Capitalisation and tax | [Open](#p35-fixed-asset-installation-and-commissioning) |
| P36 | Exempt and non-business use | weekly | Direct attribution | [Open](#p36-exempt-and-non-business-use) |
| P37 | Payment runs, netting and failure | weekly | Withholding and settlement | [Open](#p37-payment-runs-netting-and-failure) |
| P38 | GST ledgers and set-off | monthly | Cash and credit utilisation | [Open](#p38-gst-ledgers-and-set-off) |
| P39 | Accruals, cut-off and input reconciliation | monthly | Books to GSTR-2B and GSTR-3B | [Open](#p39-accruals-cut-off-and-input-reconciliation) |
| P40 | Supplier confirmations and payable ageing | monthly | Disputes and MSME disclosure | [Open](#p40-supplier-confirmations-and-payable-ageing) |
| P41 | Foreign subscription on a card | as needed | Import reverse charge and non-resident withholding | [Open](#p41-foreign-subscription-on-a-card) |
| P42 | Registered scrap and waste purchase | as needed | GST deduction and scrap collection at source | [Open](#p42-registered-scrap-and-waste-purchase) |
| P43 | Hire advance and delivery balance | as needed | Freight reverse charge and carrier withholding | [Open](#p43-hire-advance-and-delivery-balance) |
| P44 | Expired stock and replacement | as needed | Input reversal on returns | [Open](#p44-expired-stock-and-replacement) |
| P45 | Landed cost after sale | as needed | Late cost allocation | [Open](#p45-landed-cost-after-sale) |
| P46 | Returned advance and missing certificate | as needed | Withholding on a refunded advance | [Open](#p46-returned-advance-and-missing-certificate) |
| P47 | Partial bank failure and retry | as needed | Payment status and payment-linked credit | [Open](#p47-partial-bank-failure-and-retry) |
| P48 | Vendor refund after payment | as needed | Credit note after settlement | [Open](#p48-vendor-refund-after-payment) |
| P49 | Monthly accrual with prior withholding | as needed | Withholding at accrual, credit on invoice | [Open](#p49-monthly-accrual-with-prior-withholding) |
| P50 | Supplier credit after distribution | as needed | Distributed credit reversal | [Open](#p50-supplier-credit-after-distribution) |
| P51 | Wrong recipient or tax head | as needed | Corrected input | [Open](#p51-wrong-recipient-or-tax-head) |

## Supplier bills

### P01 Registered goods bills

| Field | Treatment |
|---|---|
| Situation | Illustrative. A registered trader receives ₹50,000 of resale goods with an invoice. No prior receipt accrual exists. |
| Document and key fields | Match supplier and buyer GSTINs, number and date (`01-062`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)), goods code, quantity, place and component amounts (`01-064`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)) to receipt and order. |
| GST treatment | Ordinary goods use delivery endpoint (`01-036`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)). Compare supplier and supply state (`01-035`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)). **A.** Same state uses CGST and SGST. **B.** Different states use IGST (`11-001`, [Tax board](https://cbic-gst.gov.in/aces/Documents/faq-on-gst.pdf)). Supplier normally pays (`11-040`, [Tax board](https://cbic-gst.gov.in/aces/Documents/faq-on-gst.pdf)). Credit is available only after business use, qualifying document, receipt, reporting, unrestricted credit, tax payment and filing checks (`01-209`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). Until they pass the platform keeps it pending by default; claiming it earlier is a check at level warn that shows the consequence. [decision SWEEP-WF-22] |
| Income-tax withholding or collection | For a resident seller, check section 393(1) item 8(ii) (194Q). Subject to exceptions, prior buyer business turnover above ₹10 crore brings 0.1% on the excess above ₹50 lakh, excluding other deductible or collectible cases (`02-043`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| Accounting entry | `J032` debit inventory and eligible input tax, credit supplier gross. If receipt was accrued use `J034` debit unbilled accrual and input, credit supplier. |
| Return and statement effect | For ordinary reported invoices match GSTR-2B (`01-224`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-40-central-tax-english-2021.pdf)) and IMS actions (`01-159`, [GST portal](https://tutorial.gst.gov.in/downloads/news/revised_advisory_on_ims.pdf)), then include eligible other credit in GSTR-3B 4(A)(5) (`01-152`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). |
| Deadlines and limits | Ordinary claim cutoff is the earlier of 30 November after the invoice or debit note financial year and filing the relevant annual return (`01-212`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). |
| What the platform checks | A likely duplicate supplier bill (same supplier, year, type and number) is a check at level ask for a reason. This check is about two different documents that look alike (same supplier and bill number). Posting the same document twice (same identity or idempotency key) stays impossible. [decision SWEEP-R4-1] Send direct deliveries to P17 and part receipts to P16. |
| Evidence | `01-035`, `01-036`, `01-062`, `01-064`, `01-152`, `01-159`, `01-209`, `01-212`, `01-224`, `02-043`, `11-001`, `11-040` |

### P02 Service bills and resident withholding

| Field | Treatment |
|---|---|
| Situation | Illustrative. A company books a ₹60,000 professional invoice. With an approved base of ₹60,000, an illustrative 10% deduction leaves ₹54,000 before any separate tax amounts. |
| Document and key fields | Record PAN, constitution, residency, contract scope, payment and credit dates, year totals by category and separate GST. Match invoice particulars (`01-062`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)) (`01-064`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| GST treatment | Domestic default place follows the registered recipient after special rules (`01-039`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)). Supplier normally pays (`11-040`, [Tax board](https://cbic-gst.gov.in/aces/Documents/faq-on-gst.pdf)). Test ordinary credit conditions (`01-209`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)) and portal communication (`01-224`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-40-central-tax-english-2021.pdf)). Route exceptions to P05 or P09. |
| Income-tax withholding or collection | Section 393(1) resident table (`02-020`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). Specified payers include companies and individuals or HUFs above prior business ₹1 crore or professional ₹50 lakh (`02-021`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf)). **A.** Designated payers including firms and companies (`02-022`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)), item 6(i) (194C), work or labour above ₹30,000 single or ₹1 lakh aggregate, 1% individual or HUF contractor and 2% others (`02-038`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). **B.** Specified payer item 6(iii) (194J), above ₹50,000, ordinary professionals 10%, technical outside professional 2%. Non-salary director remuneration has no floor (`02-040`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). **C.** Item 2(ii) (194I), above ₹50,000 per month or part, equipment 2%, buildings or furniture 10% (`02-027`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). **D.** Item 1(ii) (194H), ordinary commission above ₹20,000 at 2% (`02-025`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). **E.** Item 5(iii) (194A), other interest outside the deposit class above ₹10,000 (`02-037`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)) at ordinary 10% (`02-023`, [Gazette](https://egazette.gov.in/WriteReadData/2026/271439.pdf)). For bank-class deposits check ₹1 lakh senior or ₹50,000 others (`02-036`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| Accounting entry | `J035` debit expense and eligible input, credit supplier. `J053` debit supplier, credit TDS payable. `J054` debit supplier balance, credit bank. |
| Return and statement effect | Ordinary input to GSTR-3B 4(A)(5) (`01-152`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)) after GSTR-2B (`01-224`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-40-central-tax-english-2021.pdf)). Resident non-salary deduction to Form 140 (`02-090`, [Tax department](https://www.incometax.gov.in/iec/foportal/newformpage/forms/form140-um?mobile-app=1)). |
| Deadlines and limits | Generally earlier credit or payment, on full covered amount once the payment or aggregate exceeds the limit subject to table exceptions (`02-020`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). See P20 for remittance. |
| What the platform checks | Releasing a bill with no classification is a check at level warn. [decision SWEEP-WF-13] Separate technical deliverables from professional advice, apply personal and qualifying carrier exceptions (`02-049`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)) and screen residual individual or HUF payers under item 6(ii) (194M) for covered work, professional services or ordinary brokerage above ₹50 lakh at 2% (`02-039`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| Evidence | `01-039`, `01-062`, `01-064`, `01-152`, `01-209`, `01-224`, `02-020`, `02-021`, `02-022`, `02-023`, `02-025`, `02-027`, `02-036`, `02-037`, `02-038`, `02-039`, `02-040`, `02-049`, `02-090`, `11-040` |

### P03 Unregistered supplier

| Field | Treatment |
|---|---|
| Situation | A workshop buys tools from a local unregistered shop. |
| Document and key fields | Retain vendor bill, status evidence, receipt date, supply category and any recipient document (`01-058`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). |
| GST treatment | **A.** An unregistered vendor cannot collect GST (`11-084`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-04/annexure-3_cgst-act_2017.pdf)). **B.** Under CGST section 9(4), match a notified class of registered recipients and specified supplies from an unregistered supplier (`11-025`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). Independently check reverse charge under section 9(3) (`01-055`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-02/13-reverse_charge-cgst-01.04.2019-revised.pdf)). For a covered unregistered receipt issue a self-invoice (`01-058`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). |
| Income-tax withholding or collection | For a resident seller, check section 393(1) item 8(ii) (194Q). Subject to exceptions, prior buyer business turnover above ₹10 crore brings 0.1% on the excess above ₹50 lakh, excluding other deductible or collectible cases (`02-043`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| Accounting entry | `J032` debit inventory, credit supplier with no vendor input leg. For recoverable reverse charge `J041` debit pending reverse charge, credit reverse-charge due. |
| Return and statement effect | Maintain an unregistered purchase register. Covered reverse charge enters GSTR-3B 3.1(d) (`01-152`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). |
| Deadlines and limits | Where required self-invoice within 30 days of receipt (`01-059`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-10/ct-20-2024.pdf)). For goods compare receipt, payment and day after 30 days from supplier document (`01-056`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). |
| What the platform checks | Tax charged by an unregistered vendor is a check at level warn that shows the consequence. [decision SWEEP-WF-12] Record both reverse-charge checks; routing for payment without them is a check at level warn. [decision SWEEP-WF-13] |
| Evidence | `01-055`, `01-056`, `01-058`, `01-059`, `01-152`, `02-043`, `11-025`, `11-084` |

### P04 Composition supplier

| Field | Treatment |
|---|---|
| Situation | Illustrative. A small trader delivers office supplies with a bill of supply for ₹5,000. |
| Document and key fields | Verify scheme status, supplier, serial, date, classification, description, net value and signature (`01-066`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| GST treatment | A composition supplier issues a bill of supply (`01-065`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)) and cannot collect customer tax (`01-015`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). Composition tax is blocked for credit (`01-217`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). |
| Income-tax withholding or collection | For a resident seller, check section 393(1) item 8(ii) (194Q). Subject to exceptions, prior buyer business turnover above ₹10 crore brings 0.1% on the excess above ₹50 lakh, excluding other deductible or collectible cases (`02-043`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| Accounting entry | `J032` debit stock at full bill value, credit supplier. For consumed supplies `J035` debit expense, credit supplier. |
| Return and statement effect | Reconcile the composition purchase register to GSTR-3B Table 5 (`11-126`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/Create_and_Submit_GSTR3B.htm)). Separate intra-state and inter-state totals for these and exempt, nil and non-GST inward supplies (`11-127`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/Create_and_Submit_GSTR3B.htm)). |
| Deadlines and limits | Verify status on supply date. Apply the ordinary payment calendar agreed with the vendor and test P18 separately (`R-WF-012`, `02-214`). [review S3-69] |
| What the platform checks | A separate input amount is a check at level warn that shows the consequence. [decision SWEEP-WF-12] Conflicting tax invoice and composition evidence is a check at level warn: it raises an exception, and the bill can still post. [decision SWEEP-WF-13] |
| Evidence | `01-015`, `01-065`, `01-066`, `01-217`, `02-043`, `02-214`, `11-126`, `11-127` |

## Reverse charge and imports

### P05 Reverse charge purchases

| Field | Treatment |
|---|---|
| Situation | A company hires freight, counsel, a director, guards or a passenger vehicle. Start with the provider and contract for each line. |
| Document and key fields | For covered unregistered receipts issue a self-invoice and for reverse-charge payments issue payment voucher (`01-058`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)) with parties, serial, date, description, payment, rate, tax, applicable place and signature (`01-067`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| GST treatment | Recipient pays (`04-138`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). **A.** Check qualifying goods transport agency (GTA) (`01-055`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-02/13-reverse_charge-cgst-01.04.2019-revised.pdf)) and registered forward option with charged tax and Annexure III declaration (`01-384`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-05/05_2022-ctr-eng_1.pdf)). The freight entry includes registered recipients (`11-117`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-02/13-reverse_charge-cgst-01.04.2019-revised.pdf)). For road freight identify the taxable-territory person paying or liable to pay (`11-104`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-02/13-reverse_charge-cgst-01.04.2019-revised.pdf)). **B.** Test individual or firm advocate legal work for business (`11-052`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-02/13-reverse_charge-cgst-01.04.2019-revised.pdf)). Under entry 6 test taxable services supplied as a director to that company or body corporate in taxable territory (`11-049`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-02/13-reverse_charge-cgst-01.04.2019-revised.pdf)). Exclude employment duties and services supplied in a private capacity (`01-336`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-06/circular-no-13-2023.pdf)). Check the nil entry (`11-109`, [Tax board](https://cbic-gst.gov.in/hindi/gst-goods-services-rates.html)) for firms and non-senior advocates (`11-106`, [Tax board](https://cbic-gst.gov.in/hindi/gst-goods-services-rates.html)) serving business recipients within the prior-year registration exemption turnover (`11-107`, [Tax board](https://cbic-gst.gov.in/hindi/gst-goods-services-rates.html)), and the senior advocate test (`11-108`, [Tax board](https://cbic-gst.gov.in/hindi/gst-goods-services-rates.html)). **C.** Screen non-corporate security personnel providers to registered recipients subject to exclusions (`01-337`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-02/13-reverse_charge-cgst-01.04.2019-revised.pdf)) including section 10 recipients (`11-105`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-02/13-reverse_charge-cgst-01.04.2019-revised.pdf)). **D.** For qualifying fuel-inclusive passenger vehicle rentals (`11-045`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/download_2024-05-17t162836.534.pdf)) check for a non-corporate supplier and a body corporate recipient in taxable territory (`11-046`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/download_2024-05-17t162836.534.pdf)). From 1 November 2026 (`11-074`, [Gazette](https://egazette.gov.in/WriteReadData/2026/277456.pdf)) entry 15 applies when that supplier does not invoice at 9% central tax (`11-073`, [Gazette](https://egazette.gov.in/WriteReadData/2026/277456.pdf)). The historical figure was 6%. **E.** Check sponsorship scope (`01-055`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-02/13-reverse_charge-cgst-01.04.2019-revised.pdf)) and body corporate supplier exclusion (`01-269`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2025-02/january_2025_newsletter.pdf)). Pay in cash (`01-233`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-06/cir-172-04-2022-cgst.pdf)) before releasing otherwise eligible self-invoice credit (`01-338`, [Source](https://goaprintingpress.gov.in/downloads/2425/2425-17-SII-EOG-2.pdf)). See [open questions](#open-questions-from-review). [review S3-67] |
| Income-tax withholding or collection | Classify independently under section 393(1), including item 6(i) (194C) (`02-038`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)) or item 6(iii) (194J) (`02-040`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). Verify any carrier declaration, fleet and PAN conditions (`02-282`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| Accounting entry | `J040` debit expense, credit supplier. `J041` debit pending, credit tax due. `J042` debit tax due, credit GST cash. `J043` debit eligible input or `J044` debit cost, credit pending. |
| Return and statement effect | GSTR-3B 3.1(d) with eligible domestic input in 4(A)(3) (`01-152`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). Registered supplier reverse-charge invoices bypass IMS into GSTR-2B (`01-348`, [GST portal](https://tutorial.gst.gov.in/downloads/news/final_faqs_on_ims_22_09_2024.pdf)). |
| Deadlines and limits | Self-invoice within 30 days of receipt (`01-059`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-10/ct-20-2024.pdf)). Services compare payment with day after 60 days for supplier invoice or recipient issue for self-invoice, with books fallback (`01-057`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). Goods use earliest receipt, payment or day after 30 days from supplier document (`01-056`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). |
| What the platform checks | [review S3-103] For passenger rentals retain the invoice and the entry 15 comparison (`R-WF-021`). For covered unregistered reverse-charge receipts and service imports from 1 January 2027 apply the recipient e-invoice change (`R-WF-019`). Preview before cutover, link the issuer response to the same self-invoice and never create another payable. Missing supplier election evidence is a check at level warn. [decision SWEEP-WF-13] Paying reverse charge from the credit ledger is a check at level warn, and the user is told before sending that cash is required. [decision SWEEP-WF-12] Credit stays pending by default until cash proof, credit checks and duplicate search pass; claiming it earlier is a check at level warn. A credit already claimed on the same document is never claimed again. [decision SWEEP-WF-22] |
| Evidence | `01-055`, `01-056`, `01-057`, `01-058`, `01-059`, `01-067`, `01-152`, `01-233`, `01-269`, `01-336`, `01-337`, `01-338`, `01-348`, `01-384`, `02-038`, `02-040`, `02-282`, `04-138`, `11-045`, `11-046`, `11-049`, `11-052`, `11-073`, `11-074`, `11-104`, `11-105`, `11-106`, `11-107`, `11-108`, `11-109`, `11-117` |

### P06 Imported goods and landed cost

| Field | Treatment |
|---|---|
| Situation | Illustrative. A shipment costs ₹1 lakh plus ₹10,000 duty and ₹5,000 attributable freight. Illustrative landed cost before recoverable tax is ₹1,15,000. |
| Document and key fields | Match bill of entry, importer registration, customs assessment, duty challan, overseas invoice, freight file and goods receipt. Bill of entry supports integrated credit (`11-031`, [Tax board](https://cbic-gst.gov.in/pdf/01072020_CGST-Rules-2017-Part-A-Rules.pdf)). |
| GST treatment | Goods import place follows importer location (`01-038`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)). Ordinary import IGST follows Customs Tariff Act section 3 (`11-038`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)) at customs levy (`11-039`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)). Test eligibility under the business credit conditions (`01-209`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). Cost non-recoverable duty and approved freight in the landed-cost worksheet. See [open questions](#open-questions-from-review). [review S3-67] |
| Income-tax withholding or collection | Refer chargeability of any overseas payment to P07 (`02-068`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| Accounting entry | `J032` debit inventory, credit supplier for the goods. `J173` debit trading stock for non-recoverable duty and input IGST for eligible tax, credit customs clearing. On payment debit customs clearing, credit bank. [review S3-70] Dr stock 5,000, Cr freight payable 5,000 before separate tax and applicable P02 or P07 deductions. On late freight allocate only the difference over estimate to remaining stock and sold cost by lot. Link each advance and remittance to one or more entry lines and age missing bank proof separately from import credit. |
| Return and statement effect | Bill of entry enters import IMS (`01-161`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2025-11/october_issue_0.pdf)). Reconcile to GSTR-2A import data (`01-196`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/View_of_Inward_Supplies_Returns_1.htm)) and GSTR-3B 4(A)(1) (`01-152`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). |
| Deadlines and limits | Match assessment at customs levy (`11-039`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)). Escalate missing import records before filing. Ordinary GSTR-3B due on the 20th after the month or 22nd or 24th after the quarter by state (`01-144`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). |
| What the platform checks | Deduplicate port, number and date. Allocate ancillary cost once across received lots and keep duty distinct from IGST. |
| Evidence | `01-038`, `01-144`, `01-152`, `01-161`, `01-196`, `01-209`, `02-068`, `11-031`, `11-038`, `11-039` |

### P07 Imported services and non-resident remittances

| Field | Treatment |
|---|---|
| Situation | A company licenses software from an overseas vendor and remits in foreign currency. |
| Document and key fields | Capture agreement, supplier residence, recipient registration, place analysis, remittance purpose, invoice, tax status and accountant review. |
| GST treatment | Require foreign supplier, Indian recipient and Indian place (`11-026`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)). Test special cases before recipient default (`01-041`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)). For the notified non-taxable territory supplier and taxable-territory recipient pairing outside the online-recipient exclusion (`11-028`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-02/10-reverse_charge-igst-01.04.2019.pdf)) the recipient pays IGST (`11-027`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-02/10-reverse_charge-igst-01.04.2019.pdf)). Apply cash settlement (`01-233`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-06/cir-172-04-2022-cgst.pdf)) and ordinary credit gates (`01-209`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). |
| Income-tax withholding or collection | Section 393(2) table item 17 (195) covers residual interest and other chargeable non-salary sums at rates in force (`02-068`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). Seek a taxable-proportion determination where appropriate (`02-339`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)) using application 129 (`02-111`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)). Track payer-borne tax gross-up (`02-286`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). See [open questions](#open-questions-from-review). [review S3-67] |
| Accounting entry | `J040` debit expense, credit vendor. `J041` debit pending, credit tax due. `J042` debit due, credit GST cash. `J043` debit eligible input, credit pending. `J053` debit vendor, credit TDS payable. |
| Return and statement effect | GSTR-3B 3.1(d) (`01-152`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)) and eligible credit 4(A)(2) (`01-403`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/Create_and_Submit_GSTR3B.htm)). Check Form 144 (`02-092`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)) and remittance information even for non-chargeable cases (`02-334`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). Forms 145 and 146 replace 15CA and 15CB respectively (`02-335`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/Guide%20to%20IT%20Act%202025%20forms.pdf)). Use Part A through ₹5 lakh chargeable during the tax year (`11-119`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/form-145-faqs)). For chargeable payments to a non-resident non-company or foreign company above ₹5 lakh in aggregate in the tax year, obtain Form 146 (`11-115`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/form-146-faqs)) for Part C (`11-121`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/form-145-faqs)) unless using Part B with a section 395(1) certificate (`11-120`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/form-145-faqs)) or a section 395(2) order (`11-114`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/form-146-faqs)). Part D covers reportable non-chargeable remittances (`11-122`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/form-145-faqs)). |
| Deadlines and limits | File Form 145 before each qualifying remittance (`11-118`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/form-145-faqs)). Normally deduct on earlier credit or payment (`02-051`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). For foreign associated enterprise reverse charge use earlier books entry or payment (`01-057`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). Ordinary non-government deposit within seven days after month-end, March by 30 April, subject to approved exceptions (`02-096`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)). |
| What the platform checks | Bank release without a treaty and character review asks for a reason; review by a second person is an option the entity may set. [decision SWEEP-WF-16] Record remittance submission or approved exception and separate tax and accounting exchange rates. [review S3-71] For a payer-borne net 90 with an illustrative flat approved fraction 0.10, gross = 90 ÷ (1 − 0.10). Dr service cost 100, Cr vendor 90 and Cr withholding 10 instead of deducting from 90 (`R-WF-014`). Dr vendor 90, Cr bank 90. Compute reverse charge on its separately established value. |
| Evidence | `01-041`, `01-057`, `01-152`, `01-209`, `01-233`, `01-403`, `02-051`, `02-068`, `02-092`, `02-096`, `02-111`, `02-286`, `02-334`, `02-335`, `02-339`, `11-026`, `11-027`, `11-028`, `11-114`, `11-115`, `11-118`, `11-119`, `11-120`, `11-121`, `11-122` |

## Assets and credit eligibility

### P08 Capital goods and changes of use

| Field | Treatment |
|---|---|
| Situation | A machine enters taxable production and later moves to mixed use before disposal. |
| Document and key fields | Keep asset register, invoice, put-to-use date, original credit, depreciation base, dated use log and disposal worksheet. |
| GST treatment | Disallow credit where depreciation was claimed on the tax component (`01-212`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). For shared capital credit use the five-year schedule with monthly pool divided by 60 and exempt fraction applied to the attributable pool (`01-230`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). On supply after credit (`11-012`, [Tax board](https://cbic-gst.gov.in/pdf/CGST-Act-Updated-31082021.pdf)) compare reduced credit and transaction tax (`11-011`, [Tax board](https://cbic-gst.gov.in/pdf/CGST-Act-Updated-31082021.pdf)). Check quarterly reduction (`11-053`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)) against remaining-month method (`11-087`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-04/notfctn-10-central-tax-english.pdf)) (`11-086`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-04/notfctn-10-central-tax-english.pdf)). See [open questions](#open-questions-from-review). [review S3-67] |
| Income-tax withholding or collection | For a resident seller, check section 393(1) item 8(ii) (194Q). Subject to exceptions, prior buyer business turnover above ₹10 crore brings 0.1% on the excess above ₹50 lakh, excluding other deductible or collectible cases (`02-043`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| Accounting entry | `J083` debit ready asset and eligible input, credit supplier. `J089` debit depreciation expense, credit accumulated depreciation. `J049` on permanent denial debit asset or expense, credit input or payable. |
| Return and statement effect | Other eligible input in GSTR-3B 4(A)(5) (`01-152`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)), Rule 43 adjustments in 4(B)(1) (`01-154`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/14_2022_ct_eng_1.pdf)). For capital goods supplied under CGST section 18(6), if the Rule 44(6) credit amount exceeds tax on the transaction value, include that credit amount in output tax liability and report it in GSTR-1 (`11-088`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-04/notfctn-10-central-tax-english.pdf)). |
| Deadlines and limits | Ordinary claim cutoff is the earlier of 30 November after the invoice or debit note financial year and filing the relevant annual return (`01-212`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). Track five years from invoice for shared capital (`01-230`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| What the platform checks | One tax amount is counted once: it sits in the depreciation base or in credit, never both. Claiming credit on tax already in the depreciation base is a check at level warn that shows the consequence; if the user goes on, a new entry takes that tax out of the base. [decision SWEEP-WF-12] A cost centre change without reclassification evidence is a check at level warn. [decision SWEEP-WF-13] |
| Evidence | `01-152`, `01-154`, `01-212`, `01-230`, `02-043`, `11-011`, `11-012`, `11-053`, `11-086`, `11-087`, `11-088` |

### P09 Blocked credits

| Field | Treatment |
|---|---|
| Situation | A buyer submits a car bill, lunch receipt, club membership and office fit-out in one batch. |
| Document and key fields | Record item purpose, seats including driver, onward supply, employee obligation evidence, immovable work, capitalisation and corporate social responsibility (CSR) project. |
| GST treatment | **A.** Passenger vehicles through 13 seats including driver are restricted, with taxable onward supply, passenger transport and instruction exceptions. Test related services separately (`01-214`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). **B.** Screen food, catering, health, life cover, club, fitness and vacation travel. Test relevant same-category, taxable bundle and statutory employer obligations (`01-215`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). **C.** Immovable construction and works contracts face plant and machinery or onward works exceptions as applicable (`01-216`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). **D.** Screen personal, gift, sample, destroyed, lost, written-off and composition items (`01-217`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)) and statutory CSR acquisitions (`01-218`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). |
| Income-tax withholding or collection | No new deduction for credit classification. Retain any underlying contractor or professional withholding (`02-038`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)) (`02-040`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| Accounting entry | `J035` debit gross expense, credit supplier for denial at booking. `J049` after prior claim debit irrecoverable cost or asset, credit input or tax payable if consumed. |
| Return and statement effect | Section 17(5) items enter GSTR-3B 4(B)(1) (`01-154`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/14_2022_ct_eng_1.pdf)). Keep a reason and evidence register by line. |
| Deadlines and limits | Review before return approval. Ordinary claim cutoff is the earlier of 30 November after the invoice or debit note financial year and filing the relevant annual return (`01-212`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). |
| What the platform checks | Flagged uses are left unclaimed by default. Claiming one is a check at level warn that shows the consequence, and invites the exact exception and attachment; the user may go on without them. [decision SWEEP-WF-22] |
| Evidence | `01-154`, `01-212`, `01-214`, `01-215`, `01-216`, `01-217`, `01-218`, `02-038`, `02-040` |

### P10 Shared taxable and exempt inputs

| Field | Treatment |
|---|---|
| Situation | Illustrative. A mixed business has ₹10,000 common credit and an illustrative exempt share of one fifth. The exempt portion is ₹2,000 before any non-business adjustment. |
| Document and key fields | Capture registration turnover, exempt supplies, direct allocation, blocked amounts, shared services and capital-use dates. |
| GST treatment | For inputs and services remove exclusive non-business, exempt and blocked amounts, then exclusive taxable including zero-rated. Multiply common credit by exempt over total state turnover (`01-228`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). Shared non-business use adds 5% of common credit (`01-229`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). Separate the capital schedule (`01-230`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| Income-tax withholding or collection | None on allocation. Vendor withholding stays on the bill. |
| Accounting entry | `J049` debit irrecoverable GST for exempt use ₹2,000, credit input or GST net payable ₹2,000. Post any annual difference in the same direction or reverse the excess. |
| Return and statement effect | Rules 42 and 43 use GSTR-3B 4(B)(1) (`01-154`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/14_2022_ct_eng_1.pdf)). Archive turnover inputs with the calculation. |
| Deadlines and limits | Ordinary annual finalisation before the following September return due date, with separate construction rules (`01-229`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| What the platform checks | Reconcile exclusive and shared pools to input control, flag zero denominators and block duplicate blocked-cost reversals. |
| Evidence | `01-154`, `01-228`, `01-229`, `01-230` |

### P11 Credit conditions, payment and supplier default

| Field | Treatment |
|---|---|
| Situation | Illustrative. A supplier invoice carries ₹10,000 credit. Half the value and corresponding tax remain unpaid at the payment checkpoint. |
| Document and key fields | Preserve tax invoice or debit note (`04-139`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)), receipt, GSTR-2B version, payment allocation, supplier filing evidence and return acknowledgement. |
| GST treatment | **A.** Check registration, actual or intended business use, document, applicable supplier reporting and communication, receipt or deemed receipt, no restriction, tax paid subject to section 41 and section 39 filing (`01-209`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). Covered invoices need supplier reporting and GSTR-2B communication (`01-224`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-40-central-tax-english-2021.pdf)). **B.** Unpaid qualifying bills require proportionate adjustment (`01-226`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/ct26-2022.pdf)) with applicable interest and re-availment on payment (`01-225`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/19-2022-ct-eng_1.pdf)). **C.** Track supplier non-filing independently (`01-227`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/ct26-2022.pdf)). |
| Income-tax withholding or collection | None for credit movement. Preserve the source bill’s withholding event. |
| Accounting entry | `J045` debit expense and pending tax, credit supplier. `J046` debit eligible input, credit pending. `J047` debit reclaimable reversal ₹5,000 and interest expense, credit tax and interest payable. `J048` on qualifying payment debit input, credit reversal only for the released share. [review S3-72] If supplier default covers the same 10,000 after 5,000 was reversed, post 5,000 more. Retain both causes. Paying alone then releases zero. On clearance of both release 10,000 once. `J174` for supplier default debit reclaimable ITC reversal, credit GST net payable. On qualifying filing debit eligible input, credit reclaimable ITC reversal. |
| Return and statement effect | Temporary reversal in GSTR-3B 4(B)(2), reclaim in 4(A)(5) and disclose in 4(D)(1) (`01-238`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2026-01/monthly_newsletter_december_2025_1_0.pdf)). |
| Deadlines and limits | At 180 days from invoice test value plus tax, excluding reverse charge. Adjust in immediately following GSTR-3B period (`01-225`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/19-2022-ct-eng_1.pdf)) and recognise deemed-payment cases (`01-342`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/19-2022-ct-eng_1.pdf)). For supplier-reported bills with corresponding GSTR-3B unfiled through 30 September after credit year, reverse by 30 November. Late reversal attracts interest, reclaim on supplier filing (`01-227`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/ct26-2022.pdf)). |
| What the platform checks | Track distinct reasons against one credit balance. Combined reversals never take the same credit twice. A release without proof is a check at level warn. [decision SWEEP-WF-13] |
| Evidence | `01-209`, `01-224`, `01-225`, `01-226`, `01-227`, `01-238`, `01-342`, `04-139` |

### P12 Last date to claim credit

| Field | Treatment |
|---|---|
| Situation | A March bill arrives late and a subsequent debit note is dated in the next financial year. |
| Document and key fields | Store each document date, annual filing timestamp, receipt evidence and first credit period. |
| GST treatment | Use the invoice or debit note’s own financial year (`01-212`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). For covered unregistered reverse charge use recipient invoice year, retaining payment and eligibility tests (`01-338`, [Source](https://goaprintingpress.gov.in/downloads/2425/2425-17-SII-EOG-2.pdf)). Check specific revocation and historical relief separately (`01-213`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). |
| Income-tax withholding or collection | None for deadline review. Preserve the original deduction period (`02-003`, [Tax department](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/tds-compliance)). |
| Accounting entry | `J046` debit eligible input, credit pending when valid. `J175` on permanent expiry debit irrecoverable GST, credit invoice credit pending. |
| Return and statement effect | Disclose time-barred amounts in GSTR-3B 4(D)(2) (`01-198`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/14_2022_ct_eng_1.pdf)). Preserve evidence of excluded amounts. |
| Deadlines and limits | Ordinary claim cutoff is the earlier of 30 November after the invoice or debit note financial year and filing the relevant annual return (`01-212`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). |
| What the platform checks | Compare the proposed filing timestamp to both events. Escalate approaching expiry before filing the annual return. |
| Evidence | `01-198`, `01-212`, `01-213`, `01-338`, `02-003` |

## Matching and exceptions

### P13 Invoice Management System actions

| Field | Treatment |
|---|---|
| Situation | An invoice appears before delivery, a second matches and a third belongs to another buyer. |
| Document and key fields | Retain document version, supplier, action, reason, reviewer, recomputation and return timestamp. |
| GST treatment | **A.** Acceptance feeds available credit (`11-071`, [GST portal](https://tutorial.gst.gov.in/downloads/news/final_faqs_on_ims_22_09_2024.pdf)) and no action is deemed acceptance at generation (`01-158`, [GST portal](https://tutorial.gst.gov.in/downloads/news/final_faqs_on_ims_22_09_2024.pdf)). **B.** Rejection moves the record to rejected credit without automatic return credit (`11-072`, [GST portal](https://tutorial.gst.gov.in/downloads/news/final_faqs_on_ims_22_09_2024.pdf)). **C.** Pending defers inclusion for eligible records (`01-159`, [GST portal](https://tutorial.gst.gov.in/downloads/news/revised_advisory_on_ims.pdf)). Ordinary eligibility remains separate (`01-209`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). |
| Income-tax withholding or collection | None on portal action. Investigate the underlying vendor bill before reversing TDS. |
| Accounting entry | No debit or credit from a portal click. `J046` debit eligible input, credit pending after all gates pass. |
| Return and statement effect | Compare GSTR-2B with GSTR-3B after accepted records prefill (`11-071`, [GST portal](https://tutorial.gst.gov.in/downloads/news/final_faqs_on_ims_22_09_2024.pdf)). Recompute after action changes before filing (`01-159`, [GST portal](https://tutorial.gst.gov.in/downloads/news/revised_advisory_on_ims.pdf)). |
| Deadlines and limits | Ordinary GSTR-2B generation on the 14th after the period (`01-148`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/FAQ_gstr2b.htm)). For covered October 2025 onward documents (`01-259`, [Maharashtra GST](https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760528794_371%20Advisory%20New%20Changes%20in%20Invoice%20Management%20System%20%28IMS%29.pdf)) pending closes at the following period’s GSTR-3B due date, then inaction means acceptance (`01-349`, [GST portal](https://tutorial.gst.gov.in/downloads/news/creative_faq_on_gstr9_for_24_25_dt_15_oct_25_v6_final.pdf)). |
| What the platform checks | A rejection with no reason is a check at level warn. [decision SWEEP-WF-13] Snapshot before and after recomputation. [review S3-73] Determine the pending window by recipient frequency and applicable statement period (`R-WF-013`). Bind bulk decisions to GSTIN, portal document version, action and evidence. Compare each issuer result. A stale response cannot supersede a newer action. Reconcile ambiguous submissions before retry. Bulk acceptance of mismatched registrations is a check at level warn that shows the consequence. [decision SWEEP-WF-12] |
| Common mistakes | Treating visible acceptance as proof of inclusion can miss a period discrepancy reported by a filer (`07-001`, [Report](https://www.caclubindia.com/experts/discrepancy-between-ims-dashboard-and-gstr-2b-accepted-invoices-not-reflecting-in-2b-2955669.asp)). |
| Evidence | `01-148`, `01-158`, `01-159`, `01-209`, `01-259`, `01-349`, `07-001`, `11-071`, `11-072` |

### P14 Purchase returns and supplier notes

| Field | Treatment |
|---|---|
| Situation | The buyer returns damaged stock and sends a commercial debit request. The supplier issues a credit note. |
| Document and key fields | Link return dispatch, original invoice, request and supplier note with references, value and tax adjustment (`01-072`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| GST treatment | **A.** A supplier credit note can cover returns, excess billing or deficiency (`01-069`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). Reflect actual credit taken, including partial or prior reversal (`01-261`, [Maharashtra GST](https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760528794_371%20Advisory%20New%20Changes%20in%20Invoice%20Management%20System%20%28IMS%29.pdf)). **B.** A purely commercial discount leaving value and tax unchanged does not itself require reversal (`01-341`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2025-10/september_newsletter.pdf)). |
| Income-tax withholding or collection | For section 393(1) item 8(ii) (194Q) (`02-043`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)) apply consistent legacy guidance (`11-085`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf)). If the seller refunds the purchase, adjust tax already deducted against the next purchase from that seller (`11-110`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/circular_13_2021-pdf)). No TDS adjustment is required when the seller replaces the returned goods (`11-111`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/circular_13_2021-pdf)). |
| Accounting entry | `J036` debit supplier, credit stock or expense and prior input reversed. If J191 already removed billed stock, credit supplier return clearing instead of stock. `J037` for a qualifying discount on held stock debits supplier, credits stock and reversed input. |
| Return and statement effect | Match supplier GSTR-1 9B (`11-043`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm)) to IMS. Check eligible pending actions (`01-259`, [Maharashtra GST](https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760528794_371%20Advisory%20New%20Changes%20in%20Invoice%20Management%20System%20%28IMS%29.pdf)) and recompute GSTR-2B before GSTR-3B (`01-159`, [GST portal](https://tutorial.gst.gov.in/downloads/news/revised_advisory_on_ims.pdf)). |
| Deadlines and limits | Supplier declaration by earlier of 30 November following supply year or relevant annual filing (`01-070`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). Check applicable pending limit (`01-349`, [GST portal](https://tutorial.gst.gov.in/downloads/news/creative_faq_on_gstr9_for_24_25_dt_15_oct_25_v6_final.pdf)). |
| What the platform checks | Post one adjustment per tax component. A supplier credit is matched to the buyer request by default, and one claim that is matched never reduces the payable twice. Where the user says the two are separate claims, both may reduce it, as a check at level warn. [decision SWEEP-WF-14] |
| Evidence | `01-069`, `01-070`, `01-072`, `01-159`, `01-259`, `01-261`, `01-341`, `01-349`, `02-043`, `11-043`, `11-085`, `11-110`, `11-111` |

### P15 Supplier advances

| Field | Treatment |
|---|---|
| Situation | Illustrative. A contractor requests ₹40,000 before starting work. |
| Document and key fields | Capture approved order, advance request, bank proof, PAN and eventual bill. Retain supplier receipt voucher (`01-065`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). |
| GST treatment | Advance alone lacks the invoice and receipt evidence for ordinary credit (`01-209`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). Supplier service timing may already follow payment (`01-044`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)) while covered ordinary goods use invoice timing (`01-043`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-05/notfctn-66-central-tax-english.pdf)). |
| Income-tax withholding or collection | A designated payer (`02-022`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)) checks section 393(1) item 6(i) (194C) single and aggregate thresholds (`02-038`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)) at earlier credit or payment (`02-020`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| Accounting entry | `J038` debit supplier advance, credit bank on gross payment without deduction. `J038` with withholding debit gross service advance, credit bank net and vendor TDS payable. `J039` debit supplier, credit advance on application. |
| Return and statement effect | Track in advances until ordinary GSTR-2B communication (`01-224`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-40-central-tax-english-2021.pdf)) and receipt (`01-209`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). Send covered resident non-salary withholding to Form 140 (`02-090`, [Tax department](https://www.incometax.gov.in/iec/foportal/newformpage/forms/form140-um?mobile-app=1)). |
| Deadlines and limits | Check deduction on disbursement if earlier (`02-020`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). Ordinary non-government deposit within seven days after month-end, March by 30 April, subject to approved exceptions (`02-096`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)). |
| What the platform checks | Reserve the deducted base against the order. Stop duplicate deduction when the full invoice arrives. |
| Evidence | `01-043`, `01-044`, `01-065`, `01-209`, `01-224`, `02-020`, `02-022`, `02-038`, `02-090`, `02-096` |

### P16 Unbilled receipts, transit and part deliveries

| Field | Treatment |
|---|---|
| Situation | A warehouse receives 60 units today and 40 next month under one invoice. Another dispatch has arrived without a bill. |
| Document and key fields | Link order, dated goods receipt, inspection, transit terms, lots, quantity accepted and supplier document. |
| GST treatment | **A.** Ordinary credit needs qualifying documentation. **B.** Invoice-first transit needs receipt or valid deemed receipt. **C.** Multiple lots on one invoice qualify on the last (`01-209`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). Until then the platform keeps the credit pending by default; claiming it earlier is a check at level warn that shows the consequence. [decision SWEEP-WF-22] |
| Income-tax withholding or collection | Check whether a named supplier has been credited. Suspense or renamed-account credit can count (`02-286`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). Apply P19 for covered goods (`02-043`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| Accounting entry | `J033` debit inventory, credit unbilled trade accrual. `J034` debit accrual and eligible input, credit supplier. `J032` for recognised transit debit goods in transit owned and invoice credit pending, credit supplier. On receipt debit trading stock, credit goods in transit. Release eligible input through `J046`. |
| Return and statement effect | Reconcile receipt exceptions to GSTR-2B (`01-224`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-40-central-tax-english-2021.pdf)). Defer eligible IMS records pending delivery (`01-159`, [GST portal](https://tutorial.gst.gov.in/downloads/news/revised_advisory_on_ims.pdf)). |
| Deadlines and limits | Last lot controls ordinary instalment credit (`01-209`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). Ordinary claim cutoff is the earlier of 30 November after the invoice or debit note financial year and filing the relevant annual return (`01-212`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). |
| What the platform checks | Match physical quantities cumulatively. An invoice for accrued stock is matched to the accrual by default, and one receipt is never capitalised twice. Where the user says the invoice is for a different receipt, it may be capitalised on its own, as a check at level warn. [decision SWEEP-WF-14] |
| Evidence | `01-159`, `01-209`, `01-212`, `01-224`, `02-043`, `02-286` |

### P17 Bill-to ship-to purchases

| Field | Treatment |
|---|---|
| Situation | A Bengaluru buyer instructs its supplier to deliver directly to a Chennai customer. |
| Document and key fields | Preserve dated direction, buyer GSTIN, invoice, consignee address and signed delivery proof. Check differing delivery field (`01-064`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| GST treatment | Direction before or during movement can deem receipt by the registered buyer (`11-032`, [Tax board](https://cbic-gst.gov.in/pdf/CGST-Act-Updated-31082021.pdf)). On this leg use directing person’s principal place (`01-036`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)). Compare it with supplier location (`01-035`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)) and retain remaining credit tests (`01-209`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). |
| Income-tax withholding or collection | For a resident seller, check section 393(1) item 8(ii) (194Q). Subject to exceptions, prior buyer business turnover above ₹10 crore brings 0.1% on the excess above ₹50 lakh, excluding other deductible or collectible cases (`02-043`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| Accounting entry | `J032` debit controlled inventory and eligible input, credit supplier. `J150` debit cost of goods sold, credit inventory once the onward sale occurs. |
| Return and statement effect | For ordinary reported invoices match GSTR-2B (`01-224`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-40-central-tax-english-2021.pdf)) and IMS actions (`01-159`, [GST portal](https://tutorial.gst.gov.in/downloads/news/revised_advisory_on_ims.pdf)), then include eligible other credit in GSTR-3B 4(A)(5) (`01-152`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). |
| Deadlines and limits | Prove direction before or during movement (`11-032`, [Tax board](https://cbic-gst.gov.in/pdf/CGST-Act-Updated-31082021.pdf)). Ordinary claim cutoff is the earlier of 30 November after the invoice or debit note financial year and filing the relevant annual return (`01-212`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). |
| What the platform checks | Accept external delivery proof without fabricating warehouse receipt. Keep the onward customer invoice distinct. |
| Evidence | `01-035`, `01-036`, `01-064`, `01-152`, `01-159`, `01-209`, `01-212`, `01-224`, `02-043`, `11-032` |

## Supplier protection and withholding

### P18 Micro and small enterprise bills

| Field | Treatment |
|---|---|
| Situation | Illustrative. A small manufacturer delivers ₹1 lakh of parts on written terms. Accounts records a quality objection. |
| Document and key fields | Keep Udyam verification (`02-212`, [Source](https://udyamregistration.gov.in/Udyam_Verify.aspx?trk=public_profile_certification-title)), combined PAN-level registration data and export exclusions (`02-208`, [MSME ministry](https://www.msme.gov.in/static/uploads/2025/06/b9b7d7adb50c3c02da56f95bd0936098.pdf)), supplier coverage (`02-298`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/0a6e666f-ea51-4b64-b92c-74fae64c80b7/content)), investment and turnover evidence, delivery, dated objection, remedy, terms and payment proof. |
| GST treatment | Apply the ordinary credit gates (`01-209`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)) and separate payment test (`01-225`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/19-2022-ct-eng_1.pdf)). Keep the supplier-protection due date independent. |
| Income-tax withholding or collection | Test goods withholding (`02-043`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). For otherwise deductible principal outside section 15 timing, section 37(2)(g) (43B(h) (`02-218`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2024-09/Webinar%20PPT%20for%203CA-3CD_3CB-3CD_13.09.2024.pdf))) defers deduction to actual payment year without return-date relief (`02-219`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). Delayed-payment interest is disallowed (`02-217`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/0a6e666f-ea51-4b64-b92c-74fae64c80b7/content)). |
| Accounting entry | `J032` debit stock and eligible input, credit supplier. `J079` debit supplier delay interest, credit interest payable. `J054` debit supplier, credit bank on settlement. |
| Return and statement effect | Specified companies with covered micro or small payments pending over 45 days file MSME Form I (`02-221`, [Gazette](https://egazette.gov.in/WriteReadData/2024/255437.pdf)) with split payments, outstanding amounts and reasons (`02-222`, [Gazette](https://egazette.gov.in/WriteReadData/2024/255437.pdf)). Separate interest and deferred principal in tax reporting (`02-220`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)) and audited disclosures (`02-216`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/0a6e666f-ea51-4b64-b92c-74fae64c80b7/content)). |
| Deadlines and limits | Acceptance normally starts on delivery or service, shifting to resolution for written objection within 15 days. Appointed day follows expiry of 15 days (`02-213`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/0a6e666f-ea51-4b64-b92c-74fae64c80b7/content)). Pay before it without agreement or by written due date capped at 45 days (`02-214`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/0a6e666f-ea51-4b64-b92c-74fae64c80b7/content)). Compound monthly at three times the bank rate notified by the Reserve Bank of India from appointed day or day after agreed date (`02-215`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/0a6e666f-ea51-4b64-b92c-74fae64c80b7/content)). April–September report by 31 October, October–March by 30 April (`02-223`, [Secondary](https://www.icaiahmedabad.com/newsletter/Newsletter-July-2024.pdf)). |
| What the platform checks | Longer vendor terms do not move this statutory date; entering them is a check at level warn that shows the statutory date. [decision SWEEP-WF-12] Snapshot principal, disputed amounts, rate history and actual payment tax year. [review S3-74] Derive dates by accepted slice, preserving the original date on a late objection. Show contractual due, statutory due, Form I exposure and P11 review separately. Recompute on partial payment or return using dated principal and monthly rests. Post only incremental interest. Dr interest payable, Cr bank net and Cr any independently applicable deduction on settlement. Track year-end add-back and later release by principal slice without reversing the trade payable. |
| Evidence | `01-209`, `01-225`, `02-043`, `02-208`, `02-212`, `02-213`, `02-214`, `02-215`, `02-216`, `02-217`, `02-218`, `02-219`, `02-220`, `02-221`, `02-222`, `02-223`, `02-298` |

### P19 Goods withholding and seller collection

| Field | Treatment |
|---|---|
| Situation | Illustrative. A qualifying purchaser has already bought ₹48 lakh from a resident seller. Another ₹5 lakh makes ₹3 lakh excess and ₹300 withholding on the stated base. |
| Document and key fields | Capture seller PAN, prior purchaser turnover, year purchases, exemption evidence and seller collection line. |
| GST treatment | Check input independently (`01-209`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). For ordinary credit-first withholding inspect separately agreed GST (`11-081`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/circular_13_2021-pdf)). See P20 for advance treatment (`11-082`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/circular_13_2021-pdf)). |
| Income-tax withholding or collection | **A.** Section 393(1) item 8(ii) (194Q) tests prior business turnover above ₹10 crore subject to notifications. Deduct 0.1% only on excess over ₹50 lakh, excluding other deductible or collectible cases (`02-043`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). **B.** General section 206C(1H) collection ceased 1 April 2025 (`02-263`, [Gazette](https://egazette.gov.in/WriteReadData/2025/262125.pdf)) and the corresponding purchase exception changed (`02-260`, [Gazette](https://egazette.gov.in/WriteReadData/2025/262125.pdf)). Specific section 394(1) collection survives, including qualifying scrap at 2% (`02-080`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf)) (`02-268`, [Gazette](https://egazette.gov.in/WriteReadData/2026/271439.pdf)). |
| Accounting entry | `J053` debit supplier, credit TDS payable. For evidenced seller collection `J058` debit income-tax TCS suffered, credit supplier. |
| Return and statement effect | Reconcile Form 140 deductions (`02-090`, [Tax department](https://www.incometax.gov.in/iec/foportal/newformpage/forms/form140-um?mobile-app=1)) and seller Form 143 (`02-093`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)) to certificate 133 (`02-103`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)). |
| Deadlines and limits | Use earlier credit or payment (`02-020`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). Ordinary non-government deposit within seven days after month-end, March by 30 April, subject to approved exceptions (`02-096`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)). |
| What the platform checks | Aggregate by PAN across branches. [review S3-75] Serialize per payer, seller PAN, provision and tax year including advances and certificate utilisation across branches. At 48 lakh, two concurrent 2.5 lakh purchases must together withhold 300 on the stated assumptions (`R-WF-016`). Compute incremental excess after prior taxed amounts and treat generic legacy collection on a current sale as a check at level warn that shows the consequence. [decision SWEEP-WF-12] |
| Evidence | `01-209`, `02-020`, `02-043`, `02-080`, `02-090`, `02-093`, `02-096`, `02-103`, `02-260`, `02-263`, `02-268`, `11-081`, `11-082` |

### P20 Withholding mechanics and corrections

| Field | Treatment |
|---|---|
| Situation | A payer crosses a contractor limit after several bills, receives a certificate and later corrects a filed statement. |
| Document and key fields | Store PAN validation, payer and payee class, base, earlier date, certificate scope, challan, statement receipt and correction chain. |
| GST treatment | For payments to a resident, exclude GST on services from the TDS base under Circular 23/2017 when the agreement or contract identifies that component separately (`11-064`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/tds-tcs-recent-reforms-provisions-pdf)). For goods credited first under legacy 194Q guidance (`11-080`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/circular_13_2021-pdf)) exclude separately contracted GST (`11-081`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/circular_13_2021-pdf)), but use the whole earlier payment (`11-082`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/circular_13_2021-pdf)). Carry legacy circulars only to the extent consistent with corresponding provisions (`11-085`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf)). |
| Income-tax withholding or collection | Section 393(1) ordinarily uses earlier credit or payment and full qualifying base on crossing (`02-020`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). Compare item 6(i) single and aggregate (`02-038`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)) with item 8(ii) excess only (`02-043`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). Under section 397(2) (206AA (`11-096`, [Tax department](https://www.incometaxindia.gov.in/documents/20117/43138/new-income-tax-bill-2025-navigator.pdf)) for deduction), missing valid PAN means greatest of statutory rate, rate in force and 20%, substituting 5% for goods and operator items. TCS uses higher of twice statutory or 5%, capped at 20% (`02-113`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). Inoperative PAN triggers higher rates (`02-114`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)). Check relief and invalid certificate restrictions (`02-115`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). Apply for lower or nil deduction via Form 128 (`02-109`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)) and check validity and cancellation (`02-112`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf)) plus payer and amount limits (`02-289`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)). Applying a certificate outside them is a check at level warn that shows the consequence. [decision SWEEP-WF-12] |
| Accounting entry | `J053` debit supplier, credit TDS payable. `J056` debit TDS payable, credit bank. `J176` debit withholding delay interest and filing fees, credit interest payable and filing fees payable separately. |
| Return and statement effect | Reconcile resident non-salary Form 140 (`02-090`, [Tax department](https://www.incometax.gov.in/iec/foportal/newformpage/forms/form140-um?mobile-app=1)), covered non-resident Form 144 (`02-092`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)) and collection Form 143 (`02-093`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)). For June, September, December and March quarters file by 31 July, 31 October, 31 January and the following 31 May respectively (`02-095`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)). Ordinary certificate 131 within 15 days of statement deadline (`02-102`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)). Certificate 132 follows Form 141 deadline by 15 days and 133 follows collection statement deadline by 15 days (`02-103`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)). |
| Deadlines and limits | Ordinary non-government deposit within seven days after month-end, March by 30 April, subject to approved exceptions (`02-096`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)). Government without challan same day, with challan seven days after month, subject to exceptions (`02-291`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)). Interest per month or part 1% until deduction, then 1.5% to payment, before statement (`02-117`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf)). Statement delay ₹200 per day capped at tax, before filing (`02-120`, [Gazette](https://egazette.gov.in/WriteReadData/2026/271439.pdf)). Correction within two years from end of tax year of original due date for TDS (`02-293`, [Tax department](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/tds-compliance)) and TCS (`02-122`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/taxcollectedatsource-tcs-revised-pdf)). |
| What the platform checks | [review S3-75] Order by effective trigger, then stable event ID. Keep credit and payment linked. Recompute affected later bases on backdating, PAN merger, return or certificate change. Show prior versus revised liability and challan allocation. Post linked deltas, preserving filed statements and acknowledgements. Warn on missing PAN and use a provisional party bucket with later reconciliation. |
| Common mistakes | A reported challan date error produced an apparent short payment (`07-017`, [Report](https://www.caclubindia.com/forum/tds-short-payment-for-challan-mismatch-590410.asp)). |
| Evidence | `02-020`, `02-038`, `02-043`, `02-090`, `02-092`, `02-093`, `02-095`, `02-096`, `02-102`, `02-103`, `02-109`, `02-112`, `02-113`, `02-114`, `02-115`, `02-117`, `02-120`, `02-122`, `02-289`, `02-291`, `02-293`, `07-017`, `11-064`, `11-080`, `11-081`, `11-082`, `11-085`, `11-096` |

## Recurring and employee expenses

### P21 Business and individual rent

| Field | Treatment |
|---|---|
| Situation | Illustrative. A company rents an office for ₹70,000 a month. Compare a tenant outside the specified payer class. |
| Document and key fields | Keep lease, property use, owner registration, tenant constitution, PAN, monthly rent, invoice and termination date. |
| GST treatment | **A.** Screen ordinary taxable commercial rent for supplier payment (`11-040`, [Tax board](https://cbic-gst.gov.in/aces/Documents/faq-on-gst.pdf)). If classified under residual heading 9972(iii), the schedule shows 9% plus 9% locally or 18% integrated (`11-101`, [Tax board](https://cbic-gst.gov.in/hindi/gst-goods-services-rates.html)). **B.** Non-residential rental by an unregistered supplier to a registered tenant enters reverse charge (`01-073`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-10/ctr-09-2024.pdf)), excluding composition recipients (`01-269`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2025-02/january_2025_newsletter.pdf)). **C.** Residential dwelling to registered person enters reverse charge (`01-382`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-05/05_2022-ctr-eng_1.pdf)) subject to personal own-residence proprietor relief (`01-383`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-05/15_2022-ctr-eng.pdf)). Test credit separately (`01-209`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). See [open questions](#open-questions-from-review). [review S3-67] |
| Income-tax withholding or collection | Section 393(1) item 2(ii) (194I) specified payer (`02-021`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf)) above ₹50,000 per month or part uses 10% for land, building, furniture or fittings and 2% for plant, equipment or machinery (`02-027`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). Item 2(i) (194IB) outside that class uses 2% over ₹50,000 per month or part at earlier credit or payment of last month of year or tenancy (`02-026`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| Accounting entry | `J140` debit rent expense, credit rent payable for straight-line operating rent. `J053` debit payable, credit TDS due. On recipient tax `J041` debit pending, credit reverse-charge due. |
| Return and statement effect | Ordinary resident statement Form 140 (`02-090`, [Tax department](https://www.incometax.gov.in/iec/foportal/newformpage/forms/form140-um?mobile-app=1)). Special rent uses Form 141 (`02-098`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/Guide%20to%20IT%20Act%202025%20forms.pdf)) schedule A (`02-294`, [Tax department](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/form-141-faqs)). Reconcile domestic reverse-charge liability and eligible credit (`01-152`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). |
| Deadlines and limits | Ordinary earlier credit or payment (`02-020`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). Form 141 payment and filing within 30 days of deduction month-end (`02-099`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)), certificate 132 within 15 days of filing deadline (`02-103`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)). |
| What the platform checks | Check both registrations at each due date and distinguish refundable security from rent (`11-016`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-04/annexure-3_cgst-act_2017.pdf)). |
| Evidence | `01-073`, `01-152`, `01-209`, `01-269`, `01-382`, `01-383`, `02-020`, `02-021`, `02-026`, `02-027`, `02-090`, `02-098`, `02-099`, `02-103`, `02-294`, `11-016`, `11-040`, `11-101` |

### P22 Employee travel and expense claims

| Field | Treatment |
|---|---|
| Situation | An employee submits an airline ticket, hotel in another state and meal receipts after a client visit. |
| Document and key fields | Keep itinerary, business approval and employer billing details. Passenger tickets can serve as invoices without serial or address if other Rule 46 information is present (`11-089`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-04/notfctn-10-central-tax-english.pdf)). |
| GST treatment | **A.** Passenger travel uses registered customer location or unregistered embarkation with special prepaid fallback (`01-369`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)). **B.** Domestic hotel follows property (`01-040`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)). Local tax billed outside the claiming registration needs place review (`01-198`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/14_2022_ct_eng_1.pdf)). Its credit stays pending by default; claiming it is a check at level warn that shows the consequence. [decision SWEEP-WF-22] **C.** Meals face restrictions with limited exceptions (`01-215`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). Test business use, receipt and reporting (`01-209`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). |
| Income-tax withholding or collection | None assumed for exact reimbursement of approved business outlays. Route direct vendor contracts through P02 and allowances to payroll review. See [open questions](#open-questions-from-review). [review S3-67] |
| Accounting entry | `J109` debit travel and eligible input, credit staff advance applied and employee payable. `J110` debit employee payable, credit bank. |
| Return and statement effect | Compare reported supplier invoices to GSTR-2B (`01-224`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-40-central-tax-english-2021.pdf)). Identify place-restricted amounts in GSTR-3B 4(D)(2) (`01-198`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/14_2022_ct_eng_1.pdf)) and blocked items in 4(B)(1) (`01-154`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/14_2022_ct_eng_1.pdf)). |
| Deadlines and limits | Ordinary claim cutoff is the earlier of 30 November after the invoice or debit note financial year and filing the relevant annual return (`01-212`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). |
| What the platform checks | Split the claim by supplier and supply state. Match employee and corporate card lines; reimbursing an unmatched line is a check at level warn. [decision SWEEP-WF-13] |
| Evidence | `01-040`, `01-154`, `01-198`, `01-209`, `01-212`, `01-215`, `01-224`, `01-369`, `11-089` |

### P23 Petty cash purchases

| Field | Treatment |
|---|---|
| Situation | Illustrative. A cashier pays the same supplier ₹6,000 and ₹5,000 on one day. Test the ₹11,000 total. |
| Document and key fields | Capture payee identity, date, voucher, purpose, mode, invoice and exception evidence. |
| GST treatment | Apply the same business and evidence tests (`01-209`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). Unregistered suppliers cannot collect GST (`11-084`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-04/annexure-3_cgst-act_2017.pdf)). |
| Income-tax withholding or collection | Section 36(4) to (6) (legacy 40A (`11-097`, [Tax department](https://www.incometaxindia.gov.in/documents/20117/43138/new-income-tax-bill-2025-navigator.pdf))) disallows non-qualifying payments above ₹10,000 per payee per day, or treats later settlement of a prior deduction as income. Use ₹35,000 for plying, hiring or leasing goods carriages (`02-139`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). Check banking and prescribed exceptions (`02-140`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)). Run underlying withholding separately (`02-020`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). See [open questions](#open-questions-from-review). [review S3-67] |
| Accounting entry | `J068` debit supplies and eligible input, credit petty cash. Keep any tax disallowance off the vendor account. |
| Return and statement effect | Reconcile cash book to tax-audit disallowance and deemed-income fields (`02-134`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)). Ordinary eligible input to GSTR-3B 4(A)(5) (`01-152`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). |
| Deadlines and limits | Aggregate before each payment for that day (`02-139`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). Balance the float at shift close by policy. |
| What the platform checks | Combine vouchers by payee across locations. Cash over the limit with no approved exception is a check at level warn that shows the disallowance and offers a documented banking mode. [decision SWEEP-WF-12] |
| Evidence | `01-152`, `01-209`, `02-020`, `02-134`, `02-139`, `02-140`, `11-084`, `11-097` |

### P24 Prepaid subscriptions and insurance

| Field | Treatment |
|---|---|
| Situation | Illustrative. An annual premium of ₹1,20,000 covers twelve equal months. Release ₹10,000 a month before any separate tax. |
| Document and key fields | Record coverage dates, beneficiary, invoice, renewal, cancellation and payment. Keep a separate evidence date for receipt of service. |
| GST treatment | Insurance follows registered recipient location or recipient record (`01-371`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)). Check life and health restrictions (`01-215`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)) and service receipt and credit conditions (`01-209`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)) independently of monthly expense release. See [open questions](#open-questions-from-review). [review S3-67] |
| Income-tax withholding or collection | Classify the subscription before payment. Check professional or technical character (`02-040`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)) and overseas chargeability (`02-068`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)) where relevant. |
| Accounting entry | `J097` debit prepayment and eligible input, credit bank. `J098` debit insurance expense, credit prepayment monthly. For subscription use equivalent deferred cost and subscription expense roles. |
| Return and statement effect | Reconcile eligible invoice to GSTR-2B (`01-224`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-40-central-tax-english-2021.pdf)) and GSTR-3B 4(A)(5) (`01-152`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). Track unused months in the prepaid register. |
| Deadlines and limits | Ordinary claim cutoff is the earlier of 30 November after the invoice or debit note financial year and filing the relevant annual return (`01-212`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). Check payment-first TDS timing (`02-020`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| What the platform checks | A gap or overlap in periods is a check at level warn. [decision SWEEP-WF-18] Credit stays pending by default until service evidence is assessed separately from cash payment; claiming it earlier is a check at level warn. [decision SWEEP-WF-22] |
| Evidence | `01-152`, `01-209`, `01-212`, `01-215`, `01-224`, `01-371`, `02-020`, `02-040`, `02-068` |

### P25 Bank charges, utilities and telecom

| Field | Treatment |
|---|---|
| Situation | A bank debits charges automatically. The office also receives a power bill and postpaid phone invoice. |
| Document and key fields | An insurer, bank or financial institution including an NBFC may issue monthly consolidated or substitute documents (`11-029`, [Tax board](https://cbic-gst.gov.in/pdf/01072020_CGST-Rules-2017-Part-A-Rules.pdf)). Under Rule 54(2) these suppliers may omit the serial number and recipient address on a qualifying invoice or substitute but must include the other Rule 46 information (`11-030`, [Tax board](https://cbic-gst.gov.in/pdf/01072020_CGST-Rules-2017-Part-A-Rules.pdf)). Seek ordinary invoice particulars for other vendors (`01-062`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)) (`01-064`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| GST treatment | Banking follows recipient record or supplier fallback (`01-371`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)). Fixed telecom follows installation, postpaid mobile billing address (`01-370`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)). Separate taxable, exempt and unresolved utility lines. Test documentation and receipt before credit (`01-209`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). See [open questions](#open-questions-from-review). [review S3-67] |
| Income-tax withholding or collection | Separate loan interest from fees and test applicable interest category (`02-037`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)) and exclusions (`02-284`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). No blanket deduction from statement narration. |
| Accounting entry | `J070` debit bank fees and eligible input, credit bank. `J035` debit consumed utility expense and eligible input, credit supplier. |
| Return and statement effect | For ordinary reported invoices match GSTR-2B (`01-224`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-40-central-tax-english-2021.pdf)) and IMS actions (`01-159`, [GST portal](https://tutorial.gst.gov.in/downloads/news/revised_advisory_on_ims.pdf)), then include eligible other credit in GSTR-3B 4(A)(5) (`01-152`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). |
| Deadlines and limits | Specified banks and financial institutions have 45-day service invoicing treatment (`01-061`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). Ordinary claim cutoff is the earlier of 30 November after the invoice or debit note financial year and filing the relevant annual return (`01-212`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). |
| What the platform checks | Match fee debit to monthly statement and tax document. An imported invoice is matched to the booked fee by default, and one fee is never expensed twice. Where the user says it is a different fee, it may be booked on its own, as a check at level warn. [decision SWEEP-WF-14] |
| Evidence | `01-061`, `01-062`, `01-064`, `01-152`, `01-159`, `01-209`, `01-212`, `01-224`, `01-370`, `01-371`, `02-037`, `02-284`, `11-029`, `11-030` |

## Production and distributed buying

### P26 Job work and conversion charges

| Field | Treatment |
|---|---|
| Situation | Illustrative. The factory sends ₹80,000 of parts for plating and receives them back with a ₹10,000 service charge. |
| Document and key fields | Track principal, job worker, lot, serial challan with required particulars (`01-068`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)), receipt, scrap and processing invoice. |
| GST treatment | Use job challan (`01-068`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). Inter-state movement requires an e-way bill regardless of value (`01-112`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). Test processing service credit independently (`01-209`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). Failure to return or supply qualifying goods within the period can deem an original dispatch supply (`01-195`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). |
| Income-tax withholding or collection | Check designated payer (`02-022`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)) and section 393(1) item 6(i) (194C) at 1% for individual or HUF contractor, 2% others above ₹30,000 single or ₹1 lakh aggregate (`02-038`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| Accounting entry | `J154` debit stock at worker, credit materials. `J155` debit processed inventory and eligible input, credit stock at worker and supplier for the conversion bill. |
| Return and statement effect | ITC-04 is half-yearly from April and October when prior turnover exceeds ₹5 crore, otherwise annual (`01-193`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-35-central-tax-english-2021.pdf)). Reconcile conversion credit to GSTR-3B 4(A)(5) (`01-152`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). |
| Deadlines and limits | File by 25th after applicable period subject to extension (`01-194`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). Normally one year for inputs and three for capital, with mould, die, jig, fixture and tool exclusions and possible extensions (`01-195`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). |
| What the platform checks | Balance dispatched quantity to returns, authorised supply and waste. Maintain separate custody and charge records. [review S3-76] Generate a worker statement by challan and lot with opening, sent, onward transfers, returns, scraps, approved loss and remaining quantity in both units and value. Retain signed differences, deadline, responsible party and actual processing cost against quote. |
| Evidence | `01-068`, `01-112`, `01-152`, `01-193`, `01-194`, `01-195`, `01-209`, `02-022`, `02-038` |

### P27 Input service distribution

| Field | Treatment |
|---|---|
| Situation | Head office receives an audit bill for three branches. One part belongs solely to Chennai. |
| Document and key fields | Store input service distributor (ISD) registration, originating invoice, beneficiary list, turnover period and allocation evidence. |
| GST treatment | Office receiving input-service invoices for distinct persons must register and distribute, including specified reverse-charge services paid by same-state distinct person (`01-175`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). Direct sole-beneficiary amounts to it. Divide shared credit by relevant beneficiary turnover including exempt and unregistered recipients (`01-176`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf)). Separate eligibility and convert out-of-state share to IGST (`01-200`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf)). |
| Income-tax withholding or collection | Apply the professional test (`02-040`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)) once on the vendor transaction. No new vendor payment in the allocation. |
| Accounting entry | `J177` at the distributor debit due from branch, credit distributable input tax. At the recipient debit eligible input or irrecoverable GST, credit due to branch. |
| Return and statement effect | Reconcile GSTR-6A (`01-180`, [Source](https://ifsca.gov.in/CommonDirect/ViewFile?fileName=central_tax_05_gst_27102026_20261104_1153.pdf&id=850da50e42b9c192894a42a7d2ca5719)) to GSTR-6 (`01-176`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf)) and branch GSTR-3B 4(A)(4) (`01-152`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). Track same-state reverse-charge transfer documentation (`01-347`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf)). |
| Deadlines and limits | Distribute within availability month (`01-176`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf)). Monthly return within 13 days after month-end (`01-178`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). |
| What the platform checks | [review S3-76] Apply the revised transfer documentation from 1 November 2026 even for one beneficiary (`R-WF-009`). Record distribution IDs by invoice and tax head. On a note reverse the affected shares once, preserving rounding and original recipients. Check beneficiary turnover period and fallback (`01-200`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf)). Allocating more than the available pool is a check at level warn that shows the consequence; the allocation is capped at the pool and the excess is not distributed, so no credit is counted twice. The same credit is never both distributed and claimed directly, because it is counted once. [decision SWEEP-WF-18] |
| Evidence | `01-152`, `01-175`, `01-176`, `01-178`, `01-180`, `01-200`, `01-347`, `02-040` |

### P28 Inward branch transfers

| Field | Treatment |
|---|---|
| Situation | A branch accepts stock from its own business in a different state. |
| Document and key fields | Match origin invoice, both registrations, dispatch note, transport evidence, internal cost and tax valuation. |
| GST treatment | Registrations are distinct (`01-008`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). Business transfers can count without payment (`01-048`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). Delivery location (`01-036`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)) and different states (`01-035`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)) indicate IGST (`11-001`, [Tax board](https://cbic-gst.gov.in/aces/Documents/faq-on-gst.pdf)). Check invoice-value deeming with full credit (`01-050`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)) or valuation sequence (`01-049`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). Schedule I supplies are deemed paid for the payment test (`01-342`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/19-2022-ct-eng_1.pdf)). |
| Income-tax withholding or collection | None assumed for internal movement in one entity. Send separate corporate vendors to P02 or P19. |
| Accounting entry | `J115` at dispatch debit goods in transit, credit due to branch at cost. `J116` at receipt debit goods, credit goods in transit. `J118` debit eligible or pending input, credit due to branch for tax. |
| Return and statement effect | For ordinary reported invoices match GSTR-2B (`01-224`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-40-central-tax-english-2021.pdf)) and IMS actions (`01-159`, [GST portal](https://tutorial.gst.gov.in/downloads/news/revised_advisory_on_ims.pdf)), then include eligible other credit in GSTR-3B 4(A)(5) (`01-152`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). |
| Deadlines and limits | Ordinary claim cutoff is the earlier of 30 November after the invoice or debit note financial year and filing the relevant annual return (`01-212`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). Match the dispatch and receipt periods at close. |
| What the platform checks | Compare cost and tax value separately. A missing counterpart entry is a check at level warn. [decision SWEEP-WF-13] A transfer and an external purchase matched to the same goods are counted once. An external purchase that only looks like the transfer may be booked, as a check at level warn. [decision SWEEP-WF-14] |
| Evidence | `01-008`, `01-035`, `01-036`, `01-048`, `01-049`, `01-050`, `01-152`, `01-159`, `01-212`, `01-224`, `01-342`, `11-001` |

## Special purchases and controls

### P29 Corporate cards and marketplace bills

| Field | Treatment |
|---|---|
| Situation | An employee buys three items with a corporate card. The marketplace sends one order summary and two seller invoices. |
| Document and key fields | Store order, seller GSTIN, invoice number, refund, fee invoice, card authorisation and settlement reference. |
| GST treatment | Assess each seller document for receipt, business purpose and reporting (`01-209`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). Test personal use (`01-217`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)) and map registered bills to GSTR-2B (`01-224`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-40-central-tax-english-2021.pdf)). |
| Income-tax withholding or collection | Check operator-covered transactions before applying buyer withholding. Section 393(1) item 8(v) (194O) (`02-046`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)) can displace other deductions, with separate unrelated service tests (`02-048`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| Accounting entry | `J035` debit expense and eligible input, credit vendor. `J178` debit supplier, credit card payable. On repayment debit card payable, credit bank. |
| Return and statement effect | Reconcile each eligible seller to GSTR-3B 4(A)(5) (`01-152`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). Link supplier notes to IMS (`01-259`, [Maharashtra GST](https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760528794_371%20Advisory%20New%20Changes%20in%20Invoice%20Management%20System%20%28IMS%29.pdf)) and maintain a separate card statement register. |
| Deadlines and limits | Ordinary claim cutoff is the earlier of 30 November after the invoice or debit note financial year and filing the relevant annual return (`01-212`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). Investigate unmatched authorisations before the card due date. |
| What the platform checks | Order summaries without seller evidence get no automatic credit; claiming on one is a check at level warn that shows the consequence. [decision SWEEP-WF-22] Match the same invoice across expense claims, cards and vendor imports. |
| Evidence | `01-152`, `01-209`, `01-212`, `01-217`, `01-224`, `01-259`, `02-046`, `02-048` |

### P30 Works bills, retention and mobilisation

| Field | Treatment |
|---|---|
| Situation | Illustrative. A builder pays ₹50,000 mobilisation money to a subcontractor. [review S3-77] A progress certificate later deducts retention and part of the advance. |
| Document and key fields | Retain work order, site, cumulative measurements, certified increment, retention release terms and advance recovery. |
| GST treatment | Immovable work with transfer of goods (`11-017`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-04/annexure-3_cgst-act_2017.pdf)) can be a works service (`11-018`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-04/annexure-3_cgst-act_2017.pdf)). Indian site controls domestic works place (`11-090`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-04/workscontractservices_pra.pdf#page=7)). Screen immovable construction restrictions and onward works or plant and machinery exceptions (`01-216`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). Advance alone fails ordinary receipt and document checks (`01-209`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). |
| Income-tax withholding or collection | For a designated payer (`02-022`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)) apply section 393(1) item 6(i) (194C) thresholds and contractor rates (`02-038`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)) at earlier credit or payment (`02-020`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). Maintain separate advance and retention bases. [review S3-67] Moving retention to its own account is still a credit to the payee (`S-LIT-012`), so deduct on the full bill without separately shown GST (`S-LIT-004`) at credit and nothing on release. If the contract makes the retained part neither credited nor due, a person may defer it with a reason, and the platform warns [review L2-016] |
| Accounting entry | `J038` debit supplier advance, credit bank if paid gross. `J084` debit construction in progress and eligible input, credit supplier. `J039` debit payable, credit advance. `J179` debit capital creditors, credit subcontract retention payable. On an operating bill [J179.1](/core/posting-rule-catalogue/#rights-and-finance-variants) debits AP instead. On payment debit retention payable, credit bank net of any new withholding credited separately. [review S3-77] For example, on certified cost 100,000 before separate GST, Dr supplier 20,000, Cr advance 20,000 and Dr supplier 10,000, Cr retention payable 10,000. Remaining trade balance is 70,000 before tax and deductions. The other 30,000 advance remains available. |
| Return and statement effect | Route blocked credit to GSTR-3B 4(B)(1) (`01-154`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/14_2022_ct_eng_1.pdf)) and resident deductions to Form 140 (`02-090`, [Tax department](https://www.incometax.gov.in/iec/foportal/newformpage/forms/form140-um?mobile-app=1)). |
| Deadlines and limits | Test unpaid retained value against 180 days from invoice (`01-225`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/19-2022-ct-eng_1.pdf)) (`01-226`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/ct26-2022.pdf)). Ordinary non-government deposit within seven days after month-end, March by 30 April, subject to approved exceptions (`02-096`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)). |
| What the platform checks | Deduct previously certified work and tax bases once. Link retention release to defect clearance and payment evidence. |
| Evidence | `01-154`, `01-209`, `01-216`, `01-225`, `01-226`, `02-020`, `02-022`, `02-038`, `02-090`, `02-096`, `11-017`, `11-018`, `11-090` |

### P31 Cancelled or non-filing supplier

| Field | Treatment |
|---|---|
| Situation | A vendor’s registration appears cancelled after goods arrive. Another vendor reports the invoice and misses the corresponding return. |
| Document and key fields | Snapshot status and effective date, supplier filing history, receipt proof, bank payment and credit period. |
| GST treatment | **A.** Recheck documentation, communication, restrictions, receipt, supplier tax payment and filing (`01-209`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). Non-existent suppliers or lack of business at declared premises are risk grounds (`11-100`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-06/guidelines_on_rule_86a.pdf)). An authorised officer with reasonable belief of fraud or ineligibility may restrict equivalent credit debit (`11-099`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-06/guidelines_on_rule_86a.pdf)). **B.** Track reported invoices with missing supplier GSTR-3B separately (`01-227`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/ct26-2022.pdf)). See [open questions](#open-questions-from-review). [review S3-67] |
| Income-tax withholding or collection | Continue the underlying deduction assessment (`02-020`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). Do not use registration status as a PAN proxy. |
| Accounting entry | `J045` debit expense and pending credit, credit supplier. `J046` debit input, credit pending after resolution. `J049` debit irrecoverable cost, credit input or payable only on final denial of previously taken credit. |
| Return and statement effect | Temporary reversals go to GSTR-3B 4(B)(2) and later reclaim to 4(A)(5) with 4(D)(1) (`01-238`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2026-01/monthly_newsletter_december_2025_1_0.pdf)). |
| Deadlines and limits | Where reported but corresponding supplier GSTR-3B absent through 30 September after availment year, reverse by 30 November and reclaim after supplier filing (`01-227`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/ct26-2022.pdf)). |
| What the platform checks | Suspend the automatic claim, request evidence and escalate effective-date conflicts; claiming meanwhile is a check at level warn that shows the consequence. [decision SWEEP-WF-22] Distinguish portal restriction from final expense recognition. |
| Evidence | `01-209`, `01-227`, `01-238`, `02-020`, `11-099`, `11-100` |

### P32 Duplicate bills and bank change fraud

| Field | Treatment |
|---|---|
| Situation | Illustrative. Two copies of a ₹75,000 bill arrive. A later email requests a new bank account. |
| Document and key fields | Retain original invoice, normalised number, supplier identifier, beneficiary history, independent callback record and approvers. |
| GST treatment | Check supplier details and invoice series (`01-062`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)) against one underlying receipt and the credit evidence (`01-209`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). Design links duplicate uploads to the same tax record. |
| Income-tax withholding or collection | None on a duplicate submission or bank edit. Preserve one original deduction record and its challan. |
| Accounting entry | No debit or credit for rejected duplicates or master edits. `J077` matches an existing voucher without a second journal. |
| Return and statement effect | Compare one bill to GSTR-2B (`01-224`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-40-central-tax-english-2021.pdf)), payment register and existing resident statement line (`02-090`, [Tax department](https://www.incometax.gov.in/iec/foportal/newformpage/forms/form140-um?mobile-app=1)). |
| Deadlines and limits | Block changes until independent review. Monitor the underlying credit cutoff (`01-212`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)) while investigating. |
| What the platform checks | Compare supplier, date, value, bank account and image fingerprint. Confirm changes via a previously verified contact. Require separate vendor editor and payment approver. A likely duplicate bill is a check at level ask for a reason. [decision SWEEP-R4-1] |
| Evidence | `01-062`, `01-209`, `01-212`, `01-224`, `02-090` |

### P33 Foreign currency supplier bills

| Field | Treatment |
|---|---|
| Situation | Illustrative. An overseas service bill translates to ₹80,000 initially, ₹82,000 at close and settles for ₹81,000. |
| Document and key fields | Store foreign amount, transaction, tax and closing rate evidence, valuation delta and bank advice. |
| GST treatment | Use the notified customs rate at time of supply for taxable goods (`11-006`, [Tax board](https://cbic-gst.gov.in/pdf/cgst-rules-30122017.pdf)) and generally accepted accounting principles at time of supply for taxable services (`11-007`, [Tax board](https://cbic-gst.gov.in/pdf/cgst-rules-30122017.pdf)). Screen import place (`11-026`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)) and recipient liability (`11-027`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-02/10-reverse_charge-igst-01.04.2019.pdf)) (`11-028`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-02/10-reverse_charge-igst-01.04.2019.pdf)) separately. |
| Income-tax withholding or collection | For chargeable overseas sums screen section 393(2) item 17 (195) (`02-068`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)) and remittance reporting (`02-335`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/Guide%20to%20IT%20Act%202025%20forms.pdf)). |
| Accounting entry | `J035` debit service expense, credit vendor ₹80,000. `J113` debit exchange loss, credit payable ₹2,000. `J114` at settlement debit payable ₹82,000, credit bank ₹81,000 and FX gain ₹1,000 if revaluation remains. [review S3-78] If reversed first, Dr payable 80,000 and Dr FX loss 1,000, Cr bank 81,000. Either way cumulative loss is 1,000. |
| Return and statement effect | Use transaction-date translation (`04-065`, [Institute](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=112)) and generally closing rate for monetary balances (`04-066`, [Institute](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=112)) in the books. For eligible service imports reconcile GSTR-3B 4(A)(2) (`01-403`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/Create_and_Submit_GSTR3B.htm)) and check Form 144 (`02-092`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)). |
| Deadlines and limits | Ordinary non-resident withholding at earlier credit or payment (`02-051`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). Revalue open units at close (`04-066`, [Institute](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=112)). |
| What the platform checks | A rate with no source is a check at level warn. [decision SWEEP-WF-13] Record the direction of each rate. Warn on a proposed unit change and offer a separate correction. Revaluation itself changes only functional value. [review S3-78] It never posts the invoice tax again, because that tax is already counted. [decision SWEEP-WF-18] |
| Evidence | `01-403`, `02-051`, `02-068`, `02-092`, `02-335`, `04-065`, `04-066`, `11-006`, `11-007`, `11-026`, `11-027`, `11-028` |

### P34 Free goods and supplier schemes

| Field | Treatment |
|---|---|
| Situation | A dealer gets eleven units for the price of ten, then claims a volume rebate. |
| Document and key fields | Capture scheme terms, quantities, effective unit cost, original invoice and supplier note with tax delta (`01-072`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| GST treatment | **A.** Single-price multi-item offers can represent several supplies (`11-033`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-06/circular-cgst-92.pdf)). Test composite or mixed treatment (`01-376`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). **B.** For genuine free samples test Schedule I (`11-008`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-06/circular-cgst-92.pdf)) and distributor credit on gifts separately (`11-009`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-06/circular-cgst-92.pdf)). **C.** For later discounts check supplier credit note and attributable reversal (`01-289`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). A purely commercial note leaving value and tax unchanged needs no reversal solely for that discount (`01-341`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2025-10/september_newsletter.pdf)). See [open questions](#open-questions-from-review). [review S3-67] |
| Income-tax withholding or collection | Screen promotional benefits against section 393(1) item 8(iv) (194R) (`02-016`, [Source](https://www.indiabudget.gov.in/budget2023-24/doc/memo.pdf)) including provider responsibility and aggregate threshold (`02-045`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). Obtain supplier classification before recording any deduction asset. |
| Accounting entry | `J032` debit stock and eligible input, credit supplier at the agreed total. `J037` debit supplier, credit held stock, sold cost and applicable input reversal for the qualifying discount. [review S3-79] Credit the [claim receivable](/workflows/purchases-and-payables/#principal-claims) instead of reducing cost a second time for any accrued share. |
| Return and statement effect | Reconcile registered note to supplier GSTR-1 9B (`11-043`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm)). Declare actual credit reduction where available (`01-261`, [Maharashtra GST](https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760528794_371%20Advisory%20New%20Changes%20in%20Invoice%20Management%20System%20%28IMS%29.pdf)). |
| Deadlines and limits | Apply amended discount rule from 1 November 2026 (`01-288`, [Source](https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTN0331126.pdf)). Check the supplier note deadline (`01-070`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)). |
| What the platform checks | Allocate total cost across all received units. Distinguish free distribution, bundled price, trade rebate and a separate marketing service. |
| Evidence | `01-070`, `01-072`, `01-261`, `01-288`, `01-289`, `01-341`, `01-376`, `02-016`, `02-045`, `11-008`, `11-009`, `11-033`, `11-043` |

### P35 Fixed asset installation and commissioning

| Field | Treatment |
|---|---|
| Situation | Illustrative. Equipment costs ₹2 lakh and direct installation ₹20,000. Approved capital cost before recoverable taxes is ₹2.2 lakh. |
| Document and key fields | Link both suppliers, equipment identifier, delivery, installation certificate, trial run and readiness date. |
| GST treatment | Check installation site for assembled goods (`01-038`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)), ordinary input gates (`01-209`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)), immovable works block (`01-216`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)) and prohibition on claiming credit with depreciation on the same tax (`01-212`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). |
| Income-tax withholding or collection | Evaluate the goods leg (`02-043`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)) and any distinct contractor work (`02-038`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)) independently using the contract, payer and earlier payment evidence (`02-020`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| Accounting entry | `J084` debit construction in progress and eligible input, credit equipment supplier. `J085` debit construction in progress and eligible input, credit installer. `J088` debit commissioned asset components, credit construction in progress. |
| Return and statement effect | Capitalise directly attributable preparation (`04-061`, [Institute](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=111)). Reconcile eligible other input to GSTR-3B 4(A)(5) (`01-152`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). |
| Deadlines and limits | Under Accounting Standard 10 depreciation starts on availability for use (`04-063`, [Institute](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=111)). Ordinary claim cutoff is the earlier of 30 November after the invoice or debit note financial year and filing the relevant annual return (`01-212`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). |
| What the platform checks | Capitalising without readiness sign-off asks for a reason; sign-off by a second person is an option the entity may set. [decision SWEEP-WF-16] A duplicate serial number is a check at level ask for a reason. [decision SWEEP-WF-23] Flag post-readiness costs for separate expense review. |
| Evidence | `01-038`, `01-152`, `01-209`, `01-212`, `01-216`, `02-020`, `02-038`, `02-043`, `04-061`, `04-063` |

### P36 Exempt and non-business use

| Field | Treatment |
|---|---|
| Situation | A business buys supplies exclusively for exempt activity and pays a proprietor’s personal bill from its account. |
| Document and key fields | Keep usage declaration, cost centre, invoice and approval of any owner charge. |
| GST treatment | Remove directly non-business and directly exempt inputs before computing shared credit (`01-228`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). Personal consumption is blocked (`01-217`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). Review actual mixed use separately (`01-229`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| Income-tax withholding or collection | No deduction generated by reclassification. Retest the original payer and any personal-purpose contract exception (`02-049`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). |
| Accounting entry | `J035` debit gross expense, credit supplier for consumed exempt-use items. `J123` for a personal bill paid directly debit proprietor drawings, credit bank. |
| Return and statement effect | Reconcile Rule 42 and blocked reversals to GSTR-3B 4(B)(1) (`01-154`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/14_2022_ct_eng_1.pdf)). Keep personal drawings outside the business expense schedule. |
| Deadlines and limits | Classify at booking. Review common allocation before the following September return due date under the ordinary rule (`01-229`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). |
| What the platform checks | An allocation with no reason is a check at level warn. [decision SWEEP-WF-13] The same credit never enters both direct denial and shared reversal. |
| Evidence | `01-154`, `01-217`, `01-228`, `01-229`, `02-049` |

## Settlement and close

### P37 Payment runs, netting and failure

| Field | Treatment |
|---|---|
| Situation | Illustrative. A ₹1 lakh bill has a ₹10,000 credit note, ₹20,000 advance and approved ₹2,000 deduction. Net release is ₹68,000. |
| Document and key fields | Build remittance advice showing gross document, approved note, applied advance, deduction section, net amount, beneficiary and bank reference. |
| GST treatment | Apply confirmed note effects to actual credit (`01-261`, [Maharashtra GST](https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760528794_371%20Advisory%20New%20Changes%20in%20Invoice%20Management%20System%20%28IMS%29.pdf)). Keep the unpaid portion on the proportional payment review (`01-226`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/ct26-2022.pdf)) until settlement evidence arrives. |
| Income-tax withholding or collection | Check earlier credit or payment (`02-020`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)), prior advance deductions and any valid reduced certificate (`02-112`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf)). Do not compute a fresh base from the cash remainder. |
| Accounting entry | `J036` debit payable, credit returned stock or the J191 return clearing share and applicable reversed input once. `J039` debit payable, credit advance. `J053` debit payable, credit TDS due. `J054` debit payable ₹68,000, credit bank. Reverse `J054` on confirmed return of the failed transfer, debit bank ₹68,000 and credit the original supplier ₹68,000. |
| Return and statement effect | Match remittance to bank and Form 140 (`02-090`, [Tax department](https://www.incometax.gov.in/iec/foportal/newformpage/forms/form140-um?mobile-app=1)). Reassess any payment-based reclaim (`01-225`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/19-2022-ct-eng_1.pdf)). |
| Deadlines and limits | Ordinary non-government deposit within seven days after month-end, March by 30 April, subject to approved exceptions (`02-096`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)). [review S3-69] Recheck supplier acceptance deadlines under P18 (`02-214`, `R-WF-012`) and unpaid invoice exposure (`01-225`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/19-2022-ct-eng_1.pdf)) after failure. |
| What the platform checks | Lock selected open amounts. Issue advice only on confirmed release, reopen only failed lines and prevent resubmission with a live bank reference. |
| Evidence | `01-225`, `01-226`, `01-261`, `02-020`, `02-090`, `02-096`, `02-112`, `02-214` |

### P38 GST ledgers and set-off

| Field | Treatment |
|---|---|
| Situation | The tax team has integrated credit, local output and recipient-paid liability at close. |
| Document and key fields | Reconcile PMT-01 liability, PMT-02 credit, PMT-05 cash and PMT-06 deposit challan (`01-231`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)) by registration and head. |
| GST treatment | Exhaust IGST credit first against IGST, then central and state in either order (`01-235`, [Tax board](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)). Use central and local credits against own heads then IGST with central precedence, never across central and local. Prior self-assessed dues precede current then other demands (`01-234`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). Cash covers interest and fees (`01-232`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)) and reverse charge (`01-233`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2024-06/cir-172-04-2022-cgst.pdf)). |
| Income-tax withholding or collection | None on GST settlement. Keep direct-tax challans in a separate bank batch. |
| Accounting entry | `J050` debit output, credit permitted input. `J051` debit GST cash, credit bank. `J052` debit GST payable, credit GST cash. `J042` debit reverse-charge due, credit GST cash for that component. |
| Return and statement effect | Reconcile GSTR-3B Table 6 payments and 5.1 charges (`01-197`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/Create_and_Submit_GSTR3B.htm)). Compare reverse-charge 3.1(d) with 4(A)(2) and (3) (`01-239`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2026-01/monthly_newsletter_december_2025_1_0.pdf)). |
| Deadlines and limits | Ordinary GSTR-3B due on the 20th after the month or 22nd or 24th after the quarter by state (`01-144`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). Monthly taxable supply excluding exempt and zero-rated above ₹50 lakh can cap credit use at 99% of output liability (`01-236`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-94-central-tax-english-2020.pdf)). Check income tax, refund, cumulative cash, public body, specified supply and officer relief exceptions (`01-237`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-94-central-tax-english-2020.pdf)). |
| What the platform checks | Simulate offsets by head and reserve cash for restricted liabilities. A set-off that would take a ledger below zero is a check at level warn, and the user is told before sending where the portal would refuse it. [decision SWEEP-WF-12] Match challan once before utilisation. [review S3-80] An unsupported amount remains a visible shortfall. Keep proposed offsets separate from confirmed portal balances. A cash deposit does not discharge a liability until applied. Never reuse a credit. |
| Evidence | `01-144`, `01-197`, `01-231`, `01-232`, `01-233`, `01-234`, `01-235`, `01-236`, `01-237`, `01-239` |

### P39 Accruals, cut-off and input reconciliation

| Field | Treatment |
|---|---|
| Situation | A December service is billed in January. A second bill is in the books but missing from the supplier feed. |
| Document and key fields | Freeze receipt, service completion, accrual, supplier upload, IMS action, GSTR-2B version and filed GSTR-3B detail. |
| GST treatment | Accrual alone lacks ordinary credit evidence (`01-209`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). Match covered supplier reporting and GSTR-2B (`01-224`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-40-central-tax-english-2021.pdf)), then separate permanent blocks (`01-154`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/14_2022_ct_eng_1.pdf)), temporary reversal and reclaim (`01-238`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2026-01/monthly_newsletter_december_2025_1_0.pdf)). |
| Income-tax withholding or collection | Check identifiable payee or suspense credit (`02-286`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)) at earlier credit or payment (`02-020`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)). Carry any prior deduction into invoice matching. |
| Accounting entry | `J099` debit expense, credit accrual. `J100` debit accrual, credit expense before full invoice. `J035` debit expense and eligible input, credit supplier. `J033` debit inventory, credit unbilled accrual for goods. |
| Return and statement effect | [review S3-80] Reconcile opening pending plus new pending less first releases and permanent denials to closing pending. Reconcile opening temporarily reversed plus new temporary reversals less reclaims and final denials to closing reclaimable. Bridge first releases, direct claims, reclaims, gross disclosures and return reversals to net credit by head. Then deduct actual utilisation and other ledger movements to reconcile closing portal credit. Separate imports, reverse charge, distribution and other GSTR-3B 4(A) buckets (`01-152`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)) (`01-403`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/Create_and_Submit_GSTR3B.htm)). Retain unmatched items by supplier. |
| Deadlines and limits | GSTR-2B normally generated on 14th (`01-148`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/FAQ_gstr2b.htm)). Ordinary GSTR-3B due on the 20th after the month or 22nd or 24th after the quarter by state (`01-144`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)). For prescribed excess credit differences pay with applicable interest or explain DRC-01C within seven days (`01-163`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/gst-ct-38-2023.pdf)). Unresolved cases can block subsequent outward filing (`01-351`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/gst-ct-38-2023.pdf)). |
| What the platform checks | Match both ways by registration, type, number, date and amount. Assign one owner to each missing, excess or duplicate item. |
| Evidence | `01-144`, `01-148`, `01-152`, `01-154`, `01-163`, `01-209`, `01-224`, `01-238`, `01-351`, `01-403`, `02-020`, `02-286` |

### P40 Supplier confirmations and payable ageing

| Field | Treatment |
|---|---|
| Situation | Illustrative. A supplier confirms ₹1.1 lakh against ₹1 lakh in the ledger. Compare an outstanding credit note and an unpresented cheque. |
| Document and key fields | Freeze supplier, due or transaction date, disputes, classification history, principal, interest, advances, unbilled accruals and reply evidence. |
| GST treatment | Recheck unpaid balances for the value-plus-tax test (`01-225`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2024-05/19-2022-ct-eng_1.pdf)) and actual supplier credits (`01-261`, [Maharashtra GST](https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760528794_371%20Advisory%20New%20Changes%20in%20Invoice%20Management%20System%20%28IMS%29.pdf)). A reply by itself generates no tax entry in this design. |
| Income-tax withholding or collection | None on confirmation. Bridge delayed interest disallowance (`02-217`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/0a6e666f-ea51-4b64-b92c-74fae64c80b7/content)) and section 37(2)(g) (43B(h) (`02-218`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2024-09/Webinar%20PPT%20for%203CA-3CD_3CB-3CD_13.09.2024.pdf))) payment-year deductions (`02-219`, [Gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)) to the tax computation. |
| Accounting entry | No debit or credit for a reply. `J099` debit expense, credit accrual only for supported omitted service. `J077` matches existing payments without journal. |
| Return and statement effect | Schedule III payable ageing (`04-030`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content)) uses due date or transaction date if absent, below one year, one to two, two to three and over three years by MSME, other and disputes, unbilled separately (`02-164`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content)). Audited buyers distinguish unpaid principal and interest, interest paid, delayed payments, late interest due, accrued unpaid and continuing interest (`02-216`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/0a6e666f-ea51-4b64-b92c-74fae64c80b7/content)). |
| Deadlines and limits | Reconcile at reporting date. Check specified-company Form I scope (`02-221`, [Gazette](https://egazette.gov.in/WriteReadData/2024/255437.pdf)) and 31 October and 30 April half-year deadlines (`02-223`, [Secondary](https://www.icaiahmedabad.com/newsletter/Newsletter-July-2024.pdf)). |
| What the platform checks | Tie all bands plus unbilled to control. Preserve unresolved differences without netting supplier advances or erasing historic classification. |
| Evidence | `01-225`, `01-261`, `02-164`, `02-216`, `02-217`, `02-218`, `02-219`, `02-221`, `02-223`, `04-030` |

## Further month-end cases

Use the linked scenarios for return fields and due dates. All numbers here are illustrative. Apply confirmed evidence and post each referenced leg once.

### P41 Foreign subscription on a card

[review S3-91] Match recurring merchant charge, vendor invoice, GST registration and employee owner. Screen P07 import, self-invoice and cash reverse charge under P05. Review non-resident withholding and gross-up independently even after a full card charge.

For a confirmed 100 service Dr subscription 100, Cr card payable 100. At assumed recipient GST 18 Dr pending 18, Cr reverse-charge due 18. Pay and release only the eligible share per P05. For a supported missed deduction recoverable from vendor Dr vendor recovery, Cr withholding payable. Show a payer-borne alternative under P07.

### P42 Registered scrap and waste purchase

[review S3-92] Check both registrations, contract, supply location and S23 limits. Test metal scrap and listed used cooking oil 1518, plastic scrap 3915, tyre scrap 4004 and electrical or electronic waste 8549 (`01-184`, `R-WF-018`). Assess income-tax scrap collection separately under P19 and S24. GST classification alone does not select TCS.

Dr purchases or stock 100 and Dr eligible input 18, Cr supplier 118. For illustrative separately supported TCS 2 Dr TCS suffered 2, Cr supplier 2. For GST deduction 2 Dr supplier 2, Cr GST TDS payable 2. Pay supplier 118 and remit deduction 2, debiting each payable against bank. Reconcile GSTR-7 and certificate separately.

### P43 Hire advance and delivery balance

[review S3-93] Track truck, carrier, broker, trip, advance, freight payer, proof of delivery and fee separately. Screen P05 GTA status and election and P02 carrier declaration, aggregate and commission tests. Hold any eligible GST pending P11 evidence.

For gross hire 100, advance 80 and assumed advance withholding of 2% (1.60), Dr carrier advance 80, Cr bank 78.40 and Cr TDS 1.60. On service Dr freight 100, Cr carrier 100. Dr carrier 80, Cr advance 80. Settle remaining 20 net of incremental withholding. Dr brokerage, Cr broker net and Cr any separate TDS for a distinct fee.

### P44 Expired stock and replacement

[review S3-94] Record lot, expiry, return quantity and election between replacement, commercial settlement and supplier tax note. Test input reversal under P09 or P14 and purchase withholding adjustment under P14. Do not infer destruction from a return slip.

On dispatch of cost 60 Dr return clearing 60, Cr inventory 60. On replacement Dr inventory 60, Cr clearing 60. Alternatively for an accepted tax note at an assumed 18% Dr supplier 70.80, Cr clearing 60 and Cr input 10.80 if previously claimed. If prior reversal exists clear its matching balance instead. Age unresolved consignments.

### P45 Landed cost after sale

[review S3-95] A late freight bill of 120 replaces an estimate of 100 already allocated. Check P05 forward or reverse charge, P02 withholding and P06 customs references separately. Assume no further GST or deduction for this cost illustration.

If 60% of the lot sold, Dr accrued freight 100, Dr cost of sales 12, Dr inventory 8, Cr supplier 120. Retain original and revised margin by shipment. Show locked-period adjustments at their actual posting date.

### P46 Returned advance and missing certificate

[review S3-96] A contractor refunds a cancelled gross advance of 100 paid as 98 plus 2 deducted. Check supplier refund evidence and any independent reverse-charge adjustment. Advance alone earned no ordinary input. Match P20 challan and correction status before changing withholding.

For 98 received Dr bank 98, Cr advance 98. Keep 2 identified for resolution. If supplier makes good the balance Dr bank 2, Cr advance 2. Alternatively on supported cancellation of an undeposited deduction Dr TDS payable 2, Cr advance 2. For deposited tax track the actual recovery right separately.

### P47 Partial bank failure and retry

[review S3-97] Instructions for 60, 30 and 10 have separate IDs under one signed batch. Preserve original P20 deductions. Recheck P11 settlement-based reclaims and P18 due dates for returned amounts. Never infer payment from file acceptance.

On confirmed aggregate debit Dr supplier balances 60, 30 and 10, Cr bank 100. On return of 30 Dr bank 30, Cr that supplier 30. Reopen only that slice and issue a new linked attempt after fresh human release. If rejected before debit, release its reservation without a bank journal. Unknown outcomes stay under reconciliation.

### P48 Vendor refund after payment

[review S3-98] A fully settled bill gets a tax credit note. Apply P14 to the credit actually availed, P20 to earlier withholding and P13 to the portal response. Compare refund, replacement and agreed offset as distinct alternatives.

Dr supplier 118, Cr cost 100, Cr claimed input 18. On cash refund Dr bank 118, Cr supplier 118. For offset against a new bill allocate the credit without another cost or cash journal. Age residual supplier debits separately.

### P49 Monthly accrual with prior withholding

[review S3-99] An identified service accrual triggers the P20 withholding test including suspense credits (`R-WF-014`). Assume tax 10 on 100. No input until P11 evidence. On the later invoice assume GST 18 qualifies.

Dr expense 100, Cr accrual 90 and Cr withholding payable 10. If still live Dr accrual 90 and Dr eligible input 18, Cr supplier 108. If already auto-reversed to expense for 90, debit expense 90 instead. Keep the earlier tax payable until remitted. Match supplier gross 118 to net 108 plus prior 10.

### P50 Supplier credit after distribution

[review S3-100] Match service note, distributor document and recipient versions. Under P27 split the reduction across original beneficiaries, distinguishing held and claimed credit. P20 withholding belongs to the original vendor transaction only.

For supplier reduction 100 and input 18 previously distributed 10.80 and 7.20, Dr supplier 118, Cr expense 100 and Cr distributable tax 18. Dr distributable tax 18, Cr branch receivables 10.80 and 7.20. Recipients Dr due to office 10.80 and 7.20 respectively, Cr the matching input or pending balances. Preserve linked corrections and reconcile GSTR-6 to both branches.

### P51 Wrong recipient or tax head

[review S3-122] Match the receiving GSTIN, place evidence, invoice, corrected supplier filing and both statement versions under P11 and P13. Default to pending where the supplier billed local tax instead of IGST. Warn on a contrary claim. A document belonging to another entity stays in a scoped review queue. Never expose the other entity's books.

For an unchanged gross payable and 18 wrongly booked as available, Dr pending input 18, Cr original input heads 9 each, or Cr GST payable for the consumed portion instead. On corrected eligibility Dr IGST input 18, Cr pending 18. For final denial Dr cost, Cr pending. A correction to heads alone adds no supplier expense, payment or P20 deduction. Reconcile return deltas separately from the seller's S51 refund.

## Rules that changed recently or will change

| Date | Effect |
|---|---|
| 1 October 2024 | Legacy individual rent withholding 194IB fell from 5% to 2% (`02-241`, [Gazette](https://egazette.gov.in/WriteReadData/2024/256436.pdf?v=20261124003310)) and 194H commission from 5% to 2% (`02-239`, [Gazette](https://egazette.gov.in/WriteReadData/2024/256436.pdf?v=20261124003310)). |
| 16 January 2025 | Composition tenants excluded from non-residential entry 5AB, with prior 10 October 2024 to 15 January 2025 period regularised as-is (`01-269`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2025-02/january_2025_newsletter.pdf)). |
| 1 April 2025 | Distribution mandate for covered input-service offices (`01-175`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). Revised micro limits are investment up to ₹2.5 crore and turnover up to ₹10 crore (`02-209`, [MSME ministry](https://www.msme.gov.in/static/uploads/2025/06/b9b7d7adb50c3c02da56f95bd0936098.pdf)), small ₹25 crore and ₹100 crore respectively (`02-210`, [MSME ministry](https://www.msme.gov.in/static/uploads/2025/06/b9b7d7adb50c3c02da56f95bd0936098.pdf)). |
| 1 April 2025 | 194H threshold ₹15,000 to ₹20,000 (`02-254`, [Gazette](https://egazette.gov.in/WriteReadData/2025/262125.pdf)), 194J ₹30,000 to ₹50,000 (`02-256`, [Gazette](https://egazette.gov.in/WriteReadData/2025/262125.pdf)), 194I ₹50,000 per month or part (`02-255`, [Gazette](https://egazette.gov.in/WriteReadData/2025/262125.pdf)), ordinary other 194A interest ₹5,000 to ₹10,000 (`02-249`, [Gazette](https://egazette.gov.in/WriteReadData/2025/262125.pdf)). General 206C(1H) collection stopped (`02-263`, [Gazette](https://egazette.gov.in/WriteReadData/2025/262125.pdf)). |
| October 2025 period | Import bills enter IMS (`01-161`, [GST Council](https://www.gstcouncil.gov.in/sites/default/files/2025-11/october_issue_0.pdf)) and specified credit notes have a limited pending route (`01-259`, [Maharashtra GST](https://www.mahagst.gov.in/public/uploads/gstnadvisory/1760528794_371%20Advisory%20New%20Changes%20in%20Invoice%20Management%20System%20%28IMS%29.pdf)) (`01-349`, [GST portal](https://tutorial.gst.gov.in/downloads/news/creative_faq_on_gstr9_for_24_25_dt_15_oct_25_v6_final.pdf)). |
| 1 April 2026 | Income-tax Act 2025 applies to tax years beginning from this date (`02-001`, [Tax department](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/Guide%20to%20IT%20Act%202025%20forms.pdf)). A March credit under an earlier-of rule stays under the earlier regime despite April payment (`02-003`, [Tax department](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/tds-compliance)). Use earlier forms on reopening (`02-005`, [Tax department](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/tds-compliance)). |
| 1 November 2026 | Discount amendment commenced (`01-288`, [Source](https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTN0331126.pdf)). Prior agreement and specific linkage wording (`01-047`, [Maharashtra GST](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)) gave way to note and reversal conditions (`01-289`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)). Passenger vehicle rental entry 15 now tests whether the supplier does not invoice at 9% central tax, historically 6% (`11-074`, [Gazette](https://egazette.gov.in/WriteReadData/2026/277456.pdf)). |
| 1 January 2027, announced | Covered e-invoicing extends to unregistered reverse-charge receipts and import of services (`01-309`, [Gazette](https://egazette.gov.in/WriteReadData/2026/277451.pdf)). Keep the parent comparator under review given differing advisory language (`01-310`, [Source](https://cgstcustvmzone.gov.in/introduction-of-e-invoicing-facility-for-recipient-generated-self-invoices-under-reverse-charge-mechanism-for-domestic-supplies-from-unregistered-persons-rcmdom-and-import-of-services-rcmimp/)). |
| 1 April 2027, announced | Credit restriction orders use DRC-26, objections DRC-27 and decisions DRC-28 (`01-315`, [Source](https://ifsca.gov.in/CommonDirect/ViewFile?fileName=central_tax_05_gst_27102026_20261104_1153.pdf&id=850da50e42b9c192894a42a7d2ca5719)). Revised suspension procedures include a seven-working-day response window (`01-314`, [Source](https://ifsca.gov.in/CommonDirect/ViewFile?fileName=central_tax_05_gst_27102026_20261104_1153.pdf&id=850da50e42b9c192894a42a7d2ca5719)). Specified refunds include attributable capital credit on the announced schedule (`01-316`, [Source](https://ifsca.gov.in/CommonDirect/ViewFile?fileName=central_tax_05_gst_27102026_20261104_1153.pdf&id=850da50e42b9c192894a42a7d2ca5719)). Alternate correction and credit controls are Council recommendations with an April return target (`01-317`, [GST Council](https://gstcouncil.gov.in/sites/default/files/2026-10/press_release_0.pdf)). |

## New claims added in this pass

The shared ledger `research/deep/claims/11-ar-ap-scenarios.jsonl` contains 127 new claims. The review adds a separate claims ledger.

## What this does not establish

Neither a portal match nor a proposed journal establishes credit eligibility for a particular bill. Verify the supplier, underlying use, applicable exceptions and filing evidence. See the [purchases workflow](/workflows/purchases-and-payables/) for the operational sequence.

## Open questions from review

[review S3-67] Not verified: confirm from the notified text. These questions stay open for the indicated scenarios.

| Scenario | Open question |
|---|---|
| [P05](#p05-reverse-charge-purchases) | Security: an unregistered recipient, a composition taxpayer and a body registered only to deduct tax are outside the entry (`S-LGS-012`) [review L1-058]. An LLP agency is disputed, because the notification also treats an LLP as a firm (`S-LGS-013`). Default to forward charge on its invoice with a warning [review L1-057] |
| [P06](#p06-imported-goods-and-landed-cost) | Duty is dated tariff data taken from the assessed bill of entry [review L1-090]. Interest on late duty is 15% a year (`S-LGS-043`, `S-LGS-044`) [review L1-085]. The credit time limit does not name a bill of entry (`S-LGS-073`) and rulings applied it (`S-LGS-074`). Default to the ordinary cut-off with a warning [review L1-017] |
| [P07](#p07-imported-services-and-non-resident-remittances) | Treaty-specific rate and service-specific place exceptions. The exemption list is the 33 purpose codes in rule 220(3), among them import advances and import invoice settlement. Software, royalty and consultancy are not listed (`S-LIT-026`) [review L2-023]. Treaty relief needs a residence certificate and Form No. 41 (`S-LIT-025`) [review L2-019] |
| [P08](#p08-capital-goods-and-changes-of-use) | The Act gives no priority. Default to rule 40(2) (`S-LGS-083`), show the rule 44(6) figure (`S-LGS-084`) and warn when it is larger [review L1-019] |
| [P21](#p21-business-and-individual-rent) | Settled by date. A dwelling let to a registered person is under reverse charge from 18 July 2022 (`S-LGS-123`), except a proprietor renting a home in a personal capacity (`S-LGS-124`). Ask use, tenant registration and owner registration [review L1-143] |
| [P22](#p22-employee-travel-and-expense-claims) | No credit where the invoice names only the employee, because the invoice must carry the recipient's name and GSTIN (`S-LGS-109`) [review L1-099]. A claim against bills is expense; an unspent travel allowance needs a person to decide [review L2-105] |
| [P23](#p23-petty-cash-purchases) | Transaction-specific payment mode. The exceptions are in rule 26 of the 2026 Rules: banks and Government, growers and producers of farm, dairy and fish produce, cottage producers, places with no bank and staff terminal dues [review L2-055] |
| [P24](#p24-prepaid-subscriptions-and-insurance) | Point of service receipt for the specific annual contract |
| [P25](#p25-bank-charges-utilities-and-telecom) | A bank or insurer may issue one document for a month, with or without a serial number (`S-LGS-108`). Telecom follows the ordinary invoice rule. Rates are dated data [review L1-098] |
| [P30](#p30-works-bills-retention-and-mobilisation) | Contract-specific credit exceptions. GST on an adjustable mobilisation advance falls due on receipt (`S-LGS-104`) [review L1-100]. The withholding date is settled in the scenario [review L2-016] |
| [P31](#p31-cancelled-or-non-filing-supplier) | The Act has no express protection and court relief turned on facts. Default: keep the credit, mark it at risk, attach proof of receipt, payment and the registration status on the invoice date, and warn before filing [review L1-016] |
| [P34](#p34-free-goods-and-supplier-schemes) | Classification of an unusual incentive. For GST, pay tax only where the scheme names a defined service, such as display; a plain price discount by commercial note needs no credit reversal (`S-LGS-091`) [review L1-070]. Sales discounts, cash discounts and rebates carry no deduction (`S-LIT-060`); gifts and trips do [review L2-035] |

Recipient-generated IRNs use the same turnover test as other e-invoices, which is turnover that exceeds ₹5 crore in any year from 2017-18 (`S-LGS-005`, `S-LGS-006`) [review L1-005]. Test the provider schema in the sandbox [review L1-122]. The State counterpart for a particular scrap trade is still to be loaded per State.

No transition rule was found for a rebate note that straddles the discount amendment of 1 November 2026 (`S-LGS-001`, `S-LGS-002`). Default to section 34 as in force on the note date. Warn when the supply is older and has no prior linked agreement, and record the adviser's choice [review L1-001].
