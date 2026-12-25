---
title: "Business types and finance use cases"
description: "Compare 30 business scenarios across 102 accounting workflows and see which controls belong in the shared core or depend on a sector, contract or event."
sidebar:
  order: 3
---

Which finance tasks should a business see when it opens its books?
This page maps the proposed defaults to finance processes, product examples and legal triggers.
It uses the supplied machine checks and independent audit.
The sources support the individual controls. The matrix records design choices, with equal weight for each business type. (`08-031`, `08-236`, `08-241`, `08-197`, `08-195`, [APQC](https://www.apqc.org/What-Is-Financial-Management))

## Key findings

- **38 of 102 workflows** reach the shared threshold of 24 out of 30 types (80%). The other 64 depend on the business, transaction or event. These are design counts. (`08-236`, `08-241`, `08-235`, `08-239`, `08-240`, [Finance groups](https://www.apqc.org/what-we-do/benchmarking/open-standards-benchmarking/measures/total-finance-function-cost-finance-0))
- U048, input tax reconciliation, hits exactly 24. U015, receivable ageing, reaches 23. Keep both available on the same bill records. (`08-249`, `08-073`, `08-083`, [Credit guide](https://tutorial.gst.gov.in/userguide/returns/FAQ_gstr2b.htm))
- Separate the legal book, tax registration and outlet. Enterprise classification can group units while tax reporting distinguishes registrations. (`08-196`, `08-195`, `08-197`, [Udyam booklet](https://udyamregistration.gov.in/docs/Udyam%20Registration%20Booklet.pdf#page=5))
- An order, a captured payment, a payout and earned revenue can occur separately. Keep the links even when the processor supplies no bank reference. (`08-092`, `08-093`, `08-096`, `08-169`, `08-187`, [Shopify](https://help.shopify.com/en/manual/fulfillment/managing-orders/exporting-orders))
- For covered supplier bills, record acceptance and objections. Written payment terms have a 45-day ceiling and the no-agreement path uses the appointed day. (`08-259`, `08-260`, `08-261`, `08-262`, `08-263`, [Statute](https://indiacode.gov.in/server/api/core/bitstreams/0a6e666f-ea51-4b64-b92c-74fae64c80b7/content#page=13))
- For covered promoters, the Real Estate (Regulation and Development) Act (RERA) requires a deposit of 70% of amounts realised from allottees in a separate scheduled-bank account for that project's construction and land costs. (`08-184`, [Project account guidance](https://www.mohua.gov.in/static/uploads/2025/12/542144159b61c980253a694f478d3a5d.pdf))
- Food turnover bands changed on 1 April 2026. Test the boundaries at ₹1.5 crore and ₹50 crore. (`08-204`, `08-205`, `08-206`, `08-207`, [Turnover order](https://www.fssai.gov.in/docs/whatsnew/advisories-orders/69b4054bb6cd6Order%20dated%2013thMarch2026_Revised%20Turnover%20threshold.pdf#page=1))
- For service exports, first determine whether the transaction was already under way on 1 October 2026. Then check the remittance, service and timing rules. (`08-113`, `08-114`, `08-115`, `08-117`, `08-118`, `08-119`, [Trade guidance](https://www.rbi.org.in/CommonPerson/english/Scripts/FAQs.aspx?Id=3961))
- For eligible startups, the amended §140 turnover ceiling is ₹300 crore for the relevant year. Review the other eligibility conditions independently. (`08-210`, `08-211`, `08-209`, [Amended §140](https://wm.incometaxindia.gov.in/w/section-140-91))
- Keep operations upstream. Import approved costs, payroll and financial references while leaving production, clinical and student records with their source systems. (`08-192`, `08-255`, `08-087`, `08-089`, [ERPNext](https://docs.frappe.io/erpnext/stock-entry.html))

## How to read the design

Each code below identifies one example business. Read its finance problem first, then look up the workflow number in the catalogue and the code in the matrix.
A retail pharmacy with franchised outlets can combine PH and RC. The scoring exercise counts each example once. (`08-221`, `08-197`, `08-168`, [Marg](https://tutorial.margcompusoft.com/tutorial/101988))

The finance process framework from the American Productivity & Quality Center (APQC) groups this work under “Manage financial resources”. (`08-031`, [APQC](https://www.apqc.org/What-Is-Financial-Management))
The quoted list covers general accounting and reporting, payables, treasury, cash management and taxes. APQC separately discusses budgeting under planning. (`08-032`, [APQC](https://www.apqc.org/What-Is-Financial-Management))
Microsoft connects order to cash and source to pay with record to report. (`08-033`, `08-034`, [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview))

The scenarios propose what to import, what to reconcile and what an owner might ask.
The evidence column points to a documented input or rule. It does not verify a particular firm's costs, reporting preferences or system installation. (`08-079`, `08-083`, `08-087`, `08-089`, `08-161`, [GoFrugal](https://community.gofrugal.com/portal/en/kb/gofrugalretaileasyoncloud/sales-management/sales-bill/articles/sales-related-reports))

## Business types and the questions they raise

Use Goods and Services Tax (GST) summaries alongside source bills where available.
A point of sale can supply financial totals. Keep enough identifiers to detect overlap with detailed postings. (`08-080`, `08-081`, `08-241`, [GoFrugal](https://community.gofrugal.com/portal/en/kb/gofrugalretaileasyoncloud/sales-management/sales-bill/articles/sales-related-reports))

### Trade, distribution and manufacturing

| Code | Business type | Finance work to test | Input to request | Owner question | Evidence |
| --- | --- | --- | --- | --- | --- |
| KR | Kirana and general retail | Match bills and daily cash, digital tenders and customer tabs. Compare sales with goods cost and rent. | GoFrugal sales and GST reports, Petpooja payment methods | Which till is short and which tabs remain open? | `08-079`, `08-080`, `08-086` · [GoFrugal](https://community.gofrugal.com/portal/en/kb/gofrugalretaileasyoncloud/sales-management/sales-bill/articles/sales-related-reports) |
| RC | Retail chain and franchise | Separate owned sales, store float and franchise dues. Apply contractual royalties to the agreed sales base. | GoFrugal outlet model and F&Bos franchisee sales | Which outlet missed close or disputes the royalty? | `08-197`, `08-079`, `08-168` · [GoFrugal](https://cdn.gofrugal.com/retail-chain-features.html) |
| PH | Retail pharmacy | Link the counter bill and reversal. Keep expiry recoveries separate from sales and payroll. | Marg expiry adjustment and a pointer to the separate drug register | Which supplier credits are still due? | `08-221`, `08-198`, `08-199` · [Marg](https://tutorial.margcompusoft.com/tutorial/101988) |
| PD | Pharma distributor | Age retailer balances separately from batch returns, schemes and supplier claims. | GoFrugal supplier recoveries and Bizom returns | Which rejected claims explain lost margin? | `08-222`, `08-083`, `08-085` · [GoFrugal](https://gofrugal.com/distribution/wholesale-pharma-software.html) |
| WH | Fast-moving consumer goods and general wholesale | Allocate dealer collections across invoices. Compare freight and incentives with supplier terms. | Bizom collection, scheme and credit note records | Which overdue accounts create a funding gap? | `08-083`, `08-084`, `08-085` · [Bizom](https://bizom.com/distributor-management-system/) |
| ET | Electronics, hardware and textiles | Hold disputed deductions against the original line. Request serial, lot or roll references for reversals. | Bizom returns and customer credit records | Which credits have no matching return? | `08-083`, `08-085`, `08-079` · [Bizom](https://bizom.com/distributor-management-system/) |
| AC | Agri-commodity trader | Separate resale proceeds from commission. Reconcile weight deductions, freight and brokerage by lot. | Weigh slip and ERPNext commission basis | What remains after deductions and advances? | `08-193`, `08-194`, `08-083` · [ERPNext](https://docs.frappe.io/erpnext/sales-partner) |
| DM | Discrete manufacturer | Reconcile component, labour and overhead values to work in progress and completed orders. | ERPNext work order consumption and project cost | Which unfinished orders still absorb cash? | `08-192`, `08-203` · [ERPNext](https://docs.frappe.io/erpnext/stock-entry.html) |
| PM | Process manufacturer | Allocate input, energy and scrap costs to measured output. Review yield differences in rupees. | Approved batch values and ERPNext consumption entries | Which costs remain unallocated? | `08-192`, `08-106` · [ERPNext](https://docs.frappe.io/erpnext/stock-entry.html) |
| JW | Job worker or principal outsourcing work | Separate customer materials from owned costs. Accrue processing fees against returned work. | ERPNext subcontracting record and completion evidence | Which processing charges remain unbilled? | `08-099`, `08-192` · [ERPNext](https://docs.frappe.io/erpnext/subcontracting) |

### Hospitality, care, education and services

| Code | Business type | Finance work to test | Input to request | Owner question | Evidence |
| --- | --- | --- | --- | --- | --- |
| HT | Hotel, resort or homestay | Apply deposits at checkout. Separate corporate debt, agent commission, refunds and unsettled room receipts. | Hotelogix shift and folio references | Which advances or agency balances remain open? | `08-161`, `08-162`, `08-082` · [Hotelogix](https://blog.hotelogix.com/important-reports-enterprise-hotel-businesses-hlxe/) |
| RQ | Restaurant, quick-service restaurant or cloud kitchen | Match each outlet’s counter sales and delivery orders to refunds, deductions and bank payouts. | Petpooja tenders and UrbanPiper settlement example | Which channel has missing orders or unexplained fees? | `08-081`, `08-082`, `08-086`, `08-171`, `08-172` · [GoFrugal](https://www.gofrugal.com/restaurant/accounting-software/) |
| SG | Salon and gym | Distinguish visit receipts, prepaid packages, redemptions, tips and incentives. Test gym memberships separately. | Zenoti salon close and redemption totals | How much prepaid service remains unused? | `08-100`, `08-101`, `08-193` · [Zenoti](https://answers.zenoti.com/help/v2/zenoti-mobile-app/view-salon-summary-report.html) |
| CL | Outpatient clinic | Apply advances and consultation receipts to invoices using a private account reference. Split practitioner collections. | Practo Ray receipt, invoice and advance report | Which payments still lack a bill? | `08-087`, `08-088` · [Practo Ray](https://help.practo.com/practo-ray/reports/reports-on-payment/) |
| HL | Hospital and diagnostic lab | Split deposits, charges, discounts and tax by payer. Age insurer denials separately from patient balances. | Bahmni with Odoo and a proposed claim link based on CrelioHealth | Who owes the unpaid portion? | `08-102`, `08-103`, `08-104`, `08-202` · [Bahmni](https://bahmni.atlassian.net/wiki/spaces/BAH/pages/13107215/Features) |
| SC | School and coaching centre | Match term demands, concessions, instalments and refunds by fee component and period. | Fedena paid and due items by student and batch | Which cohorts have arrears before payroll? | `08-089`, `08-090`, `08-187` · [Fedena](https://support.fedena.com/support/solutions/articles/211498-how-can-i-view-student-wise-fees-report-) |
| IT | Information technology services firm | Turn approved time or completed milestones into invoices. Track subcontractor costs and foreign receipts. | Zoho Books billing basis and ERPNext activity rates | What time remains unbilled by project? | `08-097`, `08-098`, `08-203`, `08-115` · [Zoho Books](https://www.zoho.com/in/books/help/projects/functions.html) |
| SA | Software as a service startup | Tie subscription bills to cash and deferred obligations. Separate cloud costs, payroll and financing. | Chargebee RevRec, Razorpay settlements and an award schedule | How do recurring revenue, deferred balances and runway reconcile? | `08-169`, `08-170`, `08-094`, `08-108`, `08-186`, `08-049` · [Chargebee](https://www.chargebee.com/docs/revrec/revrec-premium/revrec-premium-understanding-journal-entries) |
| DC | Direct-to-consumer and marketplace seller | Match prepaid and cash on delivery orders to fees, shipping, returns and withheld payouts. | Shopify order export, Amazon India fee basis and Razorpay settlement | Which channel still owes money after returns? | `08-091`, `08-092`, `08-093`, `08-094`, `08-124` · [Amazon India](https://sell.amazon.in/fees-and-pricing) |
| PF | Chartered accountancy, law, architecture and consulting | Apply retainers to earned fees. Separate client money, recoverable expenses and time costs. | Project time, engagement terms and expense references | What rate was realised after unbilled work? | `08-097`, `08-098`, `08-203` · [Zoho Books](https://www.zoho.com/in/books/help/projects/functions.html) |

### Projects, transport, funds and specialist businesses

| Code | Business type | Finance work to test | Input to request | Owner question | Evidence |
| --- | --- | --- | --- | --- | --- |
| CT | Works contractor | Offset mobilisation advances against certified bills. Track retention and uncertified labour or subcontract costs separately. | Site certificate, project costs and subcontract invoices | How much certified work remains unpaid? | `08-203`, `08-097`, `08-099` · [ERPNext](https://docs.frappe.io/erpnext/project-costing) |
| RE | Real estate developer | Reconcile booking money, stage calls, cancellations and land or construction spending by project. | Allottee ledger and separate bank statement | Which funds are restricted and which calls remain due? | `08-184`, `08-203` · [Project account guidance](https://www.mohua.gov.in/static/uploads/2025/12/542144159b61c980253a694f478d3a5d.pdf) |
| TL | Transporter and logistics | Match freight to proof of delivery. Settle driver advances, fuel and hire by trip. | FMS lorry receipt, delivery evidence and trip cost | Which completed trips remain unbilled? | `08-166`, `08-167` · [FMS](https://www.fmsapp.in/) |
| TA | Travel agent | Separate client receipts from commission. Match ticket refunds, supplier settlements and chargebacks. | TRAACS reservation, airline and bank records | Which airline adjustments still await settlement? | `08-164`, `08-165`, `08-193` · [TRAACS](https://www.traacs.in/integrations/) |
| EX | Exporter and importer | Allocate partial remittances and advances to invoices. Separate freight, duties and currency differences. | Shipping documents, entry records and bank advice | What is overdue and what was the landed margin? | `08-113`, `08-114`, `08-115`, `08-119`, `08-074` · [Trade guidance](https://www.rbi.org.in/CommonPerson/english/Scripts/FAQs.aspx?Id=3961) |
| NG | Non-governmental organisation and trust | Track grants, donations and programme fees by purpose. Reconcile restricted spending and overhead to available cash. | Donor file, bank statement and utilisation schedule | What cash can be spent freely? | `08-178`, `08-032` · [Donation guidance](https://www.incometax.gov.in/iec/foportal/help/all-topics/statutory-forms/popular-form/form10bd-10be-faq) |
| CB | Commission agent and broker | Calculate fees on eligible deals. Reverse cancellations and isolate pass-through funds from partner payouts. | ERPNext sales partner basis and principal statement | Which accrued fees remain unconfirmed? | `08-193`, `08-194` · [ERPNext](https://docs.frappe.io/erpnext/sales-partner) |
| JE | Jeweller | Separate old gold purchases from new sales. Match net payment, making charges and deposits. | Marg exchange purchase and sale invoice | Which deposits and exchange credits remain open? | `08-105`, `08-121` · [Marg](https://care.margcompusoft.com/margerp/jewellery/158234/1/How-to-receive-old-gold) |
| PP | Petrol pump | Reconcile shift collections by tender. Keep fleet credit and cash differences separate from fuel purchases. | FuelOps shift and credit balances | Which shifts are short and which fleets owe money? | `08-163`, `08-079` · [FuelOps](https://www.fuelops.org/) |
| AF | Agency and freelancer | Bill retainers, time or milestones. Apply deposits and recover contractor and client media spending. | Timesheets, client expenses and project billing rates | How much client spending remains unrecovered? | `08-097`, `08-098`, `08-203`, `08-115` · [Zoho Books](https://www.zoho.com/in/books/help/projects/functions.html) |

## Shared core and conditional workflows

For each workflow, count only the cells marked **core** and divide by 30.
The shared core includes every row at or above **24 of 30**, equivalent to **80%**.
The examples are equally weighted. The sources identify the work behind the rows. (`08-234`, `08-235`, `08-236`, `08-239`, `08-240`, `08-241`, `08-242`, [Finance groups](https://www.apqc.org/what-we-do/benchmarking/open-standards-benchmarking/measures/total-finance-function-cost-finance-0))

### Where the cut falls

| Workflow | Core types | Default decision | Evidence |
| --- | --- | --- | --- |
| U048 · Input tax reconciliation | 24 of 30 | Include. One fewer core rating would move it below the threshold. | `08-249`, `08-250` · [Credit guide](https://tutorial.gst.gov.in/userguide/returns/FAQ_gstr2b.htm) |
| U015 · Receivable due dates and ageing | 23 of 30 | Enable for credit sales. One more core rating would bring it into the core. | `08-073`, `08-083` · [Kotak agreement](https://www.kotak.bank.in/content/dam/Kotak/Customer-Service/Download-Forms/SME-Banking/Working-Capital-Finance/bba-wc-master-facility-agreement.pdf#page=48) |
| U007 · Location reporting | 9 of 30 | Enable when an owner needs outlet results. | `08-079`, `08-197` · [GoFrugal](https://community.gofrugal.com/portal/en/kb/gofrugalretaileasyoncloud/sales-management/sales-bill/articles/sales-related-reports) |
| U008 · Multiple tax registrations | 12 of 30 | Keep registration identifiers available from the first posting. | `08-195`, `08-196` · [Section 25](https://cbic-gst.gov.in/pdf/CGST-Act-Updated-30092020.pdf#page=53) |
| U009 · Consolidation | 1 of 30 | Enable for a reporting group. | `08-243` · [Finance groups](https://www.apqc.org/what-we-do/benchmarking/open-standards-benchmarking/measures/total-finance-function-cost-finance-0) |
| U066 · Invoice discounting | 0 of 30 | Activate when a receivable is assigned. | `08-035`, `08-039`, `08-076` · [Discounting directions](https://rbi.org.in/scripts/FS_Notification.aspx?Id=13526&Mode=0&fn=9) |

A zero means no example starts with the workflow as a default.
An actual loan, investment or reporting obligation can still trigger it.
For example, a qualifying cross-border issue needs a reporting review even though U099 has zero core types. (`08-109`, `08-110`, `08-111`, `08-112`, [Reporting rules](https://rbi.org.in/Scripts/BS_FemaNotifications.aspx?Id=11723))

### Coverage by area

| Area | All workflows | Shared core | Conditional | Evidence |
| --- | --- | --- | --- | --- |
| Books | 9 | 6 | 3 | `08-031`, `08-033`, `08-073` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| Sales | 10 | 5 | 5 | `08-033`, `08-032`, `08-085` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| Procurement | 9 | 5 | 4 | `08-034`, `08-032`, `08-085` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| Expenses | 3 | 1 | 2 | `08-031`, `08-032`, `08-100` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| Cash | 7 | 5 | 2 | `08-044`, `08-095`, `08-173` · [Consent rules](https://www.pib.gov.in/PressNoteDetails.aspx?ModuleId=3&NoteId=158599&lang=1&reg=5) |
| People | 3 | 1 | 2 | `08-200`, `08-100` · [Challan guide](https://epfindia.gov.in/site_docs/PDFs/OnlineECR_PDFs/FAQs.pdf#page=1) |
| Assets | 3 | 2 | 1 | `08-032` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| Compliance | 5 | 4 | 1 | `08-006`, `08-032`, `08-080` · [Annual report](https://www.msme.gov.in/static/uploads/2026/05/1bfda06b460e72543530b40817573495.pdf?v=1790320973#page=38) |
| Close | 6 | 6 | 0 | `08-032`, `08-031` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| Analysis | 5 | 3 | 2 | `08-032`, `08-091`, `08-049` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| Credit | 7 | 0 | 7 | `08-173`, `08-072`, `08-174` · [Axis](https://www.axis.bank.in/docs/default-source/default-document-library/consolidated-faqs-list-for-msme-corner.pdf#page=8) |
| Goods | 5 | 0 | 5 | `08-091`, `08-221`, `08-099` · [Amazon India](https://sell.amazon.in/fees-and-pricing) |
| Outlet | 8 | 0 | 8 | `08-168`, `08-161`, `08-171` · [F&Bos](https://fandbos.com/restaurant-franchise-management-software) |
| Projects | 4 | 0 | 4 | `08-098`, `08-097`, `08-203` · [Zoho Books](https://www.zoho.com/in/books/help/projects/functions.html) |
| Digital | 3 | 0 | 3 | `08-169`, `08-091`, `08-276` · [Chargebee](https://www.chargebee.com/docs/revrec/revrec-premium/revrec-premium-understanding-journal-entries) |
| Trade | 6 | 0 | 6 | `08-113`, `08-115`, `08-166` · [Trade guidance](https://www.rbi.org.in/CommonPerson/english/Scripts/FAQs.aspx?Id=3961) |
| Funds | 2 | 0 | 2 | `08-178` · [Donation guidance](https://www.incometax.gov.in/iec/foportal/help/all-topics/statutory-forms/popular-form/form10bd-10be-faq) |
| Capital | 7 | 0 | 7 | `08-049`, `08-065`, `08-108` · [Stripe](https://stripe.com/resources/more/how-to-calculate-startup-runway) |
| Total | 102 | 38 | 64 | `08-236`, `08-241`, `08-242`, `08-243`, `08-244` · [Finance groups](https://www.apqc.org/what-we-do/benchmarking/open-standards-benchmarking/measures/total-finance-function-cost-finance-0) |

## Catalogue of U001 to U102

Use the numbers as stable references across both lists and the matrix.
Coverage is the share of example types for which the workflow is a default.
The evidence column names the inputs to the design. No linked source assigns the percentages. (`08-236`, `08-241`, `08-249`, `08-083`, [Finance groups](https://www.apqc.org/what-we-do/benchmarking/open-standards-benchmarking/measures/total-finance-function-cost-finance-0))

### Terms used in the conditional list

| Workflow | Meaning in the catalogue | Evidence |
| --- | --- | --- |
| U007 | Outlet profit and loss (P&L) by location | `08-079`, `08-197` · [GoFrugal](https://community.gofrugal.com/portal/en/kb/gofrugalretaileasyoncloud/sales-management/sales-bill/articles/sales-related-reports) |
| U008 | Goods and Services Tax Identification Numbers (GSTINs) under a Permanent Account Number (PAN) | `08-195`, `08-196` · [Section 25](https://cbic-gst.gov.in/pdf/CGST-Act-Updated-30092020.pdf#page=53) |
| U026 | Match the purchase order (PO) with receipt and invoice | `08-034`, `08-099` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| U037 | Use the unique transaction reference (UTR) for settlement matching when available | `08-095`, `08-096` · [Razorpay](https://razorpay.com/docs/api/settlements/fetch-recon/) |
| U065 | Credit Guarantee Fund Trust for Micro and Small Enterprises (CGTMSE) guarantee records | `08-041`, `08-042` · [Guarantee circular](https://www.cgtmse.in/Default/ViewFile/?id=1742382157365_Circular+No.+2502024-25+5cr+to+10+cr.pdf&path=Circular#page=1) |
| U066 | Trade Receivables Discounting System (TReDS) assignments | `08-035`, `08-039` · [Discounting directions](https://rbi.org.in/scripts/FS_Notification.aspx?Id=13526&Mode=0&fn=9) |
| U067 | Account Aggregator (AA) consent for sharing data | `08-043`, `08-044` · [Portal sharing](https://www.pib.gov.in/PressReleaseIframePage.aspx?PRID=1990977&lang=2&reg=48) |
| U070 | Work in progress (WIP) and completed production values | `08-192` · [ERPNext](https://docs.frappe.io/erpnext/stock-entry.html) |
| U086 | Cash on delivery (COD) as a separate collection channel to test | `08-091`, `08-093` · [Amazon India](https://sell.amazon.in/fees-and-pricing) |
| U096 | Investor management information system (MIS) reports on burn and available cash | `08-049`, `08-257` · [Stripe](https://stripe.com/resources/more/how-to-calculate-startup-runway) |
| U099 | Equity issue report FC-GPR, convertible note report CN and annual foreign liabilities and assets return FLA | `08-109`, `08-110`, `08-111`, `08-112` · [Reporting rules](https://rbi.org.in/Scripts/BS_FemaNotifications.aspx?Id=11723) |

### Universal core

<details><summary>All 38 workflows that reach at least 24 core ratings</summary>

| ID | Area | Workflow | Core types | Coverage | Evidence |
| --- | --- | --- | --- | --- | --- |
| U001 | Books | Legal book, currency and fiscal calendar | 30 | 100.00% | `08-031`, `08-195`, `08-236`, `08-241` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U002 | Books | Chart, opening balances and journal validation | 30 | 100.00% | `08-031`, `08-032`, `08-236`, `08-241` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U003 | Books | Counterparty identity and duplicate check | 30 | 100.00% | `08-033`, `08-034`, `08-236`, `08-241` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| U004 | Books | Source evidence and attachment index | 30 | 100.00% | `08-073`, `08-087`, `08-236`, `08-241` · [Kotak agreement](https://www.kotak.bank.in/content/dam/Kotak/Customer-Service/Download-Forms/SME-Banking/Working-Capital-Finance/bba-wc-master-facility-agreement.pdf#page=48) |
| U005 | Books | Reversal with reason and approval history | 30 | 100.00% | `08-085`, `08-165`, `08-236`, `08-241` · [Bizom](https://bizom.com/distributor-management-system/) |
| U006 | Books | Idempotent import and control totals | 30 | 100.00% | `08-081`, `08-094`, `08-236`, `08-241` · [GoFrugal](https://www.gofrugal.com/restaurant/accounting-software/) |
| U010 | Sales | Invoice or receipt numbering | 30 | 100.00% | `08-033`, `08-087`, `08-235` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| U011 | Sales | Sales or fund classification | 30 | 100.00% | `08-032`, `08-178`, `08-235` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U012 | Sales | Payment capture and allocation | 30 | 100.00% | `08-033`, `08-087`, `08-235` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| U013 | Sales | Refund and credit adjustment | 26 | 86.67% | `08-085`, `08-162`, `08-235` · [Bizom](https://bizom.com/distributor-management-system/) |
| U014 | Sales | Unallocated receipt resolution | 30 | 100.00% | `08-088`, `08-096`, `08-235` · [Practo Ray](https://help.practo.com/practo-ray/reports/reports-on-payment/) |
| U020 | Procurement | Supplier invoice or expense capture | 30 | 100.00% | `08-034`, `08-082`, `08-239`, `08-245` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| U021 | Procurement | Duplicate payable detection | 30 | 100.00% | `08-034`, `08-085`, `08-239`, `08-245` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| U022 | Procurement | Cost and tax split | 30 | 100.00% | `08-032`, `08-103`, `08-239`, `08-245` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U023 | Procurement | Due list and payment approval | 30 | 100.00% | `08-034`, `08-082`, `08-239`, `08-245` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| U024 | Procurement | Disbursement and bill matching | 30 | 100.00% | `08-034`, `08-083`, `08-239`, `08-245` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| U029 | Expenses | Receipt capture and expense coding | 30 | 100.00% | `08-031`, `08-082`, `08-252` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U032 | Cash | Bank feed or statement file | 30 | 100.00% | `08-044`, `08-164`, `08-251` · [Consent rules](https://www.pib.gov.in/PressNoteDetails.aspx?ModuleId=3&NoteId=158599&lang=1&reg=5) |
| U033 | Cash | Match deposits and withdrawals | 30 | 100.00% | `08-095`, `08-161`, `08-251` · [Razorpay](https://razorpay.com/docs/api/settlements/fetch-recon/) |
| U034 | Cash | Bank charges and interest split | 30 | 100.00% | `08-173`, `08-174`, `08-251` · [Axis](https://www.axis.bank.in/docs/default-source/default-document-library/consolidated-faqs-list-for-msme-corner.pdf#page=8) |
| U035 | Cash | Unmatched items and reconciliation signoff | 30 | 100.00% | `08-096`, `08-171`, `08-251` · [Razorpay](https://razorpay.com/docs/api/settlements/fetch-recon/) |
| U036 | Cash | Available funds and upcoming dues | 30 | 100.00% | `08-032`, `08-049`, `08-251` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U039 | People | Payroll accrual and clearing | 26 | 86.67% | `08-200`, `08-201`, `08-255`, `08-256` · [Challan guide](https://epfindia.gov.in/site_docs/PDFs/OnlineECR_PDFs/FAQs.pdf#page=1) |
| U042 | Assets | Capital versus expense review | 30 | 100.00% | `08-032`, `08-188`, `08-237`, `08-253`, `08-254` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U043 | Assets | Asset register and depreciation schedules | 26 | 86.67% | `08-032`, `08-203`, `08-237`, `08-253`, `08-254` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U045 | Compliance | Tax applicability and dated rule selection | 30 | 100.00% | `08-006`, `08-204`, `08-208`, `08-242`, `08-249` · [Annual report](https://www.msme.gov.in/static/uploads/2026/05/1bfda06b460e72543530b40817573495.pdf?v=1790320973#page=38) |
| U046 | Compliance | Tax evidence register and reminders | 30 | 100.00% | `08-032`, `08-112`, `08-242`, `08-249` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U047 | Compliance | Output tax summary and adjustments | 25 | 83.33% | `08-080`, `08-103`, `08-242`, `08-249` · [GoFrugal](https://community.gofrugal.com/portal/en/kb/gofrugalretaileasyoncloud/sales-management/sales-bill/articles/sales-related-reports) |
| U048 | Compliance | Input tax reconciliation queue | 24 | 80.00% | `08-080`, `08-195`, `08-242`, `08-249` · [GoFrugal](https://community.gofrugal.com/portal/en/kb/gofrugalretaileasyoncloud/sales-management/sales-bill/articles/sales-related-reports) |
| U050 | Close | Subledger to general ledger controls | 30 | 100.00% | `08-032`, `08-169`, `08-236`, `08-241` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U051 | Close | Accrual and prepayment review | 26 | 86.67% | `08-032`, `08-187`, `08-236`, `08-241` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U052 | Close | Trial balance validation | 30 | 100.00% | `08-031`, `08-032`, `08-236`, `08-241` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U053 | Close | Period lock and approved reopen | 30 | 100.00% | `08-031`, `08-032`, `08-236`, `08-241` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U054 | Close | Financial statements and comparatives | 30 | 100.00% | `08-032`, `08-236`, `08-241` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U055 | Close | Audit export and change log | 30 | 100.00% | `08-031`, `08-073`, `08-236`, `08-241` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U056 | Analysis | Weekly owner cash and exception view | 30 | 100.00% | `08-032`, `08-163`, `08-234` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U057 | Analysis | Revenue, cost and margin by dimension | 29 | 96.67% | `08-091`, `08-167`, `08-234` · [Amazon India](https://sell.amazon.in/fees-and-pricing) |
| U059 | Analysis | Rolling cash forecast | 25 | 83.33% | `08-032`, `08-049`, `08-234` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |

</details>

### Sector, contract and event needs

The conditional list includes workflows shared by many sectors as well as narrow cases.
For example, supplier statements can apply across businesses, while a separate project account depends on the promoter and project. (`08-085`, `08-221`, `08-184`, [Bizom](https://bizom.com/distributor-management-system/))

<details><summary>All 64 workflows below the shared threshold</summary>

| ID | Area | Workflow | Core types | Coverage | Evidence |
| --- | --- | --- | --- | --- | --- |
| U007 | Books | Location tags and outlet P&L | 9 | 30.00% | `08-079`, `08-197`, `08-236`, `08-241` · [GoFrugal](https://community.gofrugal.com/portal/en/kb/gofrugalretaileasyoncloud/sales-management/sales-bill/articles/sales-related-reports) |
| U008 | Books | GSTIN allocation under one PAN | 12 | 40.00% | `08-195`, `08-196`, `08-236`, `08-241` · [Section 25](https://cbic-gst.gov.in/pdf/CGST-Act-Updated-30092020.pdf#page=53) |
| U009 | Books | Group eliminations and consolidation | 1 | 3.33% | `08-243`, `08-197`, `08-195`, `08-236`, `08-241` · [Finance groups](https://www.apqc.org/what-we-do/benchmarking/open-standards-benchmarking/measures/total-finance-function-cost-finance-0) |
| U015 | Sales | Receivable due dates and ageing | 23 | 76.67% | `08-073`, `08-083`, `08-235` · [Kotak agreement](https://www.kotak.bank.in/content/dam/Kotak/Customer-Service/Download-Forms/SME-Banking/Working-Capital-Finance/bba-wc-master-facility-agreement.pdf#page=48) |
| U016 | Sales | Collection follow-up queue | 21 | 70.00% | `08-083`, `08-089`, `08-235` · [Bizom](https://bizom.com/distributor-management-system/) |
| U017 | Sales | Counter tender reconciliation | 10 | 33.33% | `08-079`, `08-161`, `08-235` · [GoFrugal](https://community.gofrugal.com/portal/en/kb/gofrugalretaileasyoncloud/sales-management/sales-bill/articles/sales-related-reports) |
| U018 | Sales | Advance receipt and application | 14 | 46.67% | `08-088`, `08-162`, `08-235` · [Practo Ray](https://help.practo.com/practo-ray/reports/reports-on-payment/) |
| U019 | Sales | Write-off proposal and dispute hold | 10 | 33.33% | `08-085`, `08-165`, `08-235` · [Bizom](https://bizom.com/distributor-management-system/) |
| U025 | Procurement | Supplier statement tie-out | 21 | 70.00% | `08-085`, `08-221`, `08-239`, `08-245` · [Bizom](https://bizom.com/distributor-management-system/) |
| U026 | Procurement | PO, receipt and invoice matching | 18 | 60.00% | `08-034`, `08-099`, `08-239`, `08-245` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| U027 | Procurement | Vendor advance settlement | 11 | 36.67% | `08-099`, `08-165`, `08-239`, `08-245` · [ERPNext](https://docs.frappe.io/erpnext/subcontracting) |
| U028 | Procurement | Scheme and promotional claims | 3 | 10.00% | `08-084`, `08-222`, `08-239`, `08-245` · [Bizom](https://bizom.com/distributor-management-system/) |
| U030 | Expenses | Employee claim and reimbursement | 15 | 50.00% | `08-032`, `08-203`, `08-252` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U031 | Expenses | Petty cash and float close | 15 | 50.00% | `08-100`, `08-163`, `08-252` · [Zenoti](https://answers.zenoti.com/help/v2/zenoti-mobile-app/view-salon-summary-report.html) |
| U037 | Cash | Gateway UTR and payout bridge | 7 | 23.33% | `08-094`, `08-095`, `08-251` · [Razorpay](https://razorpay.com/docs/api/settlements/fetch-recon/) |
| U038 | Cash | Card disputes and processor reserves | 4 | 13.33% | `08-092`, `08-096`, `08-251` · [Shopify](https://help.shopify.com/en/manual/fulfillment/managing-orders/exporting-orders) |
| U040 | People | Contribution liability and challan match | 15 | 50.00% | `08-200`, `08-201`, `08-255`, `08-256` · [Challan guide](https://epfindia.gov.in/site_docs/PDFs/OnlineECR_PDFs/FAQs.pdf#page=1) |
| U041 | People | Tips, incentives and commission splits | 2 | 6.67% | `08-100`, `08-194`, `08-255`, `08-256` · [Zenoti](https://answers.zenoti.com/help/v2/zenoti-mobile-app/view-salon-summary-report.html) |
| U044 | Assets | Disposal and gain or loss journal | 8 | 26.67% | `08-032`, `08-237`, `08-253`, `08-254` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U049 | Compliance | Withholding payable or receivable control | 20 | 66.67% | `08-032`, `08-166`, `08-242`, `08-249` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U058 | Analysis | Budget and variance by responsibility | 14 | 46.67% | `08-032`, `08-084`, `08-234` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U060 | Analysis | Scenario and funding sensitivity | 8 | 26.67% | `08-049`, `08-173`, `08-234` · [Stripe](https://stripe.com/resources/more/how-to-calculate-startup-runway) |
| U061 | Credit | Cash credit or overdraft utilisation | 10 | 33.33% | `08-173`, `08-177`, `08-240` · [Axis](https://www.axis.bank.in/docs/default-source/default-document-library/consolidated-faqs-list-for-msme-corner.pdf#page=8) |
| U062 | Credit | Stock and debtor statement for lender | 8 | 26.67% | `08-072`, `08-073`, `08-240` · [Kotak agreement](https://www.kotak.bank.in/content/dam/Kotak/Customer-Service/Download-Forms/SME-Banking/Working-Capital-Finance/bba-wc-master-facility-agreement.pdf#page=48) |
| U063 | Credit | Principal, interest and loan schedule | 9 | 30.00% | `08-174`, `08-240` · [Axis](https://www.axis.bank.in/docs/default-source/default-document-library/consolidated-faqs-list-for-msme-corner.pdf#page=8) |
| U064 | Credit | Covenant and lender submission pack | 9 | 30.00% | `08-072`, `08-074`, `08-240` · [Kotak agreement](https://www.kotak.bank.in/content/dam/Kotak/Customer-Service/Download-Forms/SME-Banking/Working-Capital-Finance/bba-wc-master-facility-agreement.pdf#page=48) |
| U065 | Credit | CGTMSE guarantee evidence | 0 | 0.00% | `08-041`, `08-122`, `08-240` · [Guarantee circular](https://www.cgtmse.in/Default/ViewFile/?id=1742382157365_Circular+No.+2502024-25+5cr+to+10+cr.pdf&path=Circular#page=1) |
| U066 | Credit | Invoice discount or TReDS assignment | 0 | 0.00% | `08-035`, `08-039`, `08-240` · [Discounting directions](https://rbi.org.in/scripts/FS_Notification.aspx?Id=13526&Mode=0&fn=9) |
| U067 | Credit | AA consent and GST loan file | 0 | 0.00% | `08-043`, `08-219`, `08-240` · [Portal sharing](https://www.pib.gov.in/PressReleaseIframePage.aspx?PRID=1990977&lang=2&reg=48) |
| U068 | Goods | External cost of sales and stock value | 17 | 56.67% | `08-091`, `08-192` · [Amazon India](https://sell.amazon.in/fees-and-pricing) |
| U069 | Goods | Batch, expiry and breakage credits | 2 | 6.67% | `08-221`, `08-222`, `08-192` · [Marg](https://tutorial.margcompusoft.com/tutorial/101988) |
| U070 | Goods | WIP bridge and completion variance | 5 | 16.67% | `08-099`, `08-192` · [ERPNext](https://docs.frappe.io/erpnext/subcontracting) |
| U071 | Goods | Yield, scrap and by-product allocation | 1 | 3.33% | `08-192` · [ERPNext](https://docs.frappe.io/erpnext/stock-entry.html) |
| U072 | Goods | Customer-owned material and job charges | 1 | 3.33% | `08-099`, `08-192` · [ERPNext](https://docs.frappe.io/erpnext/subcontracting) |
| U073 | Outlet | Franchise royalty base and settlement | 1 | 3.33% | `08-168`, `08-197` · [F&Bos](https://fandbos.com/restaurant-franchise-management-software) |
| U074 | Outlet | Folio to checkout deposit bridge | 1 | 3.33% | `08-161`, `08-162` · [Hotelogix](https://blog.hotelogix.com/important-reports-enterprise-hotel-businesses-hlxe/) |
| U075 | Outlet | Food aggregator order-to-net clearing | 1 | 3.33% | `08-171`, `08-172` · [UrbanPiper](https://www.urbanpiper.com/case-study/the-pizza-bakery-reconciliation-tool) |
| U076 | Outlet | Package redemption liability | 1 | 3.33% | `08-101` · [Zenoti](https://answers.zenoti.com/help/v2/zenoti-mobile-app/view-salon-summary-report.html) |
| U077 | Outlet | Patient or payer split and denial | 1 | 3.33% | `08-087`, `08-202` · [Practo Ray](https://help.practo.com/practo-ray/reports/reports-on-payment/) |
| U078 | Outlet | Student batch fee and concession | 1 | 3.33% | `08-089`, `08-090` · [Fedena](https://support.fedena.com/support/solutions/articles/211498-how-can-i-view-student-wise-fees-report-) |
| U079 | Outlet | Gold exchange purchase offset | 1 | 3.33% | `08-105` · [Marg](https://care.margcompusoft.com/margerp/jewellery/158234/1/How-to-receive-old-gold) |
| U080 | Outlet | Nozzle shift cash and fleet balance | 1 | 3.33% | `08-163` · [FuelOps](https://www.fuelops.org/) |
| U081 | Projects | Time and cost recovery | 3 | 10.00% | `08-098`, `08-203` · [Zoho Books](https://www.zoho.com/in/books/help/projects/functions.html) |
| U082 | Projects | Milestone billing and unbilled work | 5 | 16.67% | `08-097`, `08-203` · [Zoho Books](https://www.zoho.com/in/books/help/projects/functions.html) |
| U083 | Projects | Retention and mobilisation deductions | 1 | 3.33% | `08-203`, `08-088` · [ERPNext](https://docs.frappe.io/erpnext/project-costing) |
| U084 | Projects | Separate project account movements | 1 | 3.33% | `08-184` · [Project account guidance](https://www.mohua.gov.in/static/uploads/2025/12/542144159b61c980253a694f478d3a5d.pdf) |
| U085 | Digital | Subscription obligations and revenue release | 1 | 3.33% | `08-169`, `08-186` · [Chargebee](https://www.chargebee.com/docs/revrec/revrec-premium/revrec-premium-understanding-journal-entries) |
| U086 | Digital | Marketplace deductions and COD | 1 | 3.33% | `08-091`, `08-093` · [Amazon India](https://sell.amazon.in/fees-and-pricing) |
| U087 | Digital | Recurring revenue cohort bridge | 1 | 3.33% | `08-276`, `08-277`, `08-278`, `08-169` · [Stripe](https://stripe.com/resources/more/how-to-use-monthly-recurring-revenue-mrr-and-annual-recurring-revenue-arr-to-guide-growth) |
| U088 | Trade | Foreign currency and realisation bridge | 3 | 10.00% | `08-113`, `08-115`, `08-244` · [Trade guidance](https://www.rbi.org.in/CommonPerson/english/Scripts/FAQs.aspx?Id=3961) |
| U089 | Trade | Export declaration evidence and deadlines | 1 | 3.33% | `08-115`, `08-119`, `08-244` · [Trade guidance](https://www.rbi.org.in/CommonPerson/english/Scripts/FAQs.aspx?Id=3961) |
| U090 | Trade | Import landed cost allocation | 1 | 3.33% | `08-113`, `08-244` · [Trade guidance](https://www.rbi.org.in/CommonPerson/english/Scripts/FAQs.aspx?Id=3961) |
| U091 | Trade | Trip advances and proof of delivery | 1 | 3.33% | `08-166`, `08-167`, `08-244` · [FMS](https://www.fmsapp.in/) |
| U092 | Trade | Ticket refund and airline adjustments | 1 | 3.33% | `08-164`, `08-165`, `08-244` · [TRAACS](https://www.traacs.in/integrations/) |
| U093 | Trade | Client funds versus commission | 2 | 6.67% | `08-193`, `08-194`, `08-244` · [ERPNext](https://docs.frappe.io/erpnext/sales-partner) |
| U094 | Funds | Restricted fund and utilisation schedule | 1 | 3.33% | `08-178`, `08-236`, `08-241` · [Donation guidance](https://www.incometax.gov.in/iec/foportal/help/all-topics/statutory-forms/popular-form/form10bd-10be-faq) |
| U095 | Funds | Donation certificate and foreign receipt file | 1 | 3.33% | `08-178`, `08-241` · [Donation guidance](https://www.incometax.gov.in/iec/foportal/help/all-topics/statutory-forms/popular-form/form10bd-10be-faq) |
| U096 | Capital | Investor MIS, cash burn and runway | 1 | 3.33% | `08-049`, `08-257` · [Stripe](https://stripe.com/resources/more/how-to-calculate-startup-runway) |
| U097 | Capital | Financing round and cap table tie-out | 1 | 3.33% | `08-065`, `08-107`, `08-257` · [Investment direction](https://rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=11200) |
| U098 | Capital | Option vesting and expense bridge | 1 | 3.33% | `08-108`, `08-217`, `08-257` · [EquityList](https://www.equitylist.co/blog-post/product-recap-q2-2025) |
| U099 | Capital | FC-GPR, CN and FLA tracking | 0 | 0.00% | `08-109`, `08-110`, `08-111`, `08-112`, `08-257` · [Reporting rules](https://rbi.org.in/Scripts/BS_FemaNotifications.aspx?Id=11723) |
| U100 | Capital | Development expenditure evidence | 1 | 3.33% | `08-188`, `08-216`, `08-257` · [Development guidance](https://resource.cdn.icai.org/60293asb49121.pdf) |
| U101 | Capital | Startup deduction eligibility file | 0 | 0.00% | `08-209`, `08-210`, `08-211`, `08-257` · [Amended §140](https://wm.incometaxindia.gov.in/w/section-140-91) |
| U102 | Capital | Diligence evidence room | 1 | 3.33% | `08-107`, `08-073`, `08-257` · [EquityList](https://www.equitylist.co/blog-post/product-recap-q2-2025) |

</details>

## Business type by use case matrix

Each table follows the same U001 to U102 sequence. Read across for the business codes listed above.

- **core** puts the control on the standard path for this example, even if used only at close. (`08-236`, `08-241`, [Finance groups](https://www.apqc.org/what-we-do/benchmarking/open-standards-benchmarking/measures/total-finance-function-cost-finance-0))
- **common** enables it for a recurring condition such as taking advances or employing staff. (`08-088`, `08-201`, [Practo Ray](https://help.practo.com/practo-ray/reports/reports-on-payment/))
- **rare** leaves it available for a specific event. A legal trigger takes priority over the default. (`08-109`, `08-112`, [Reporting rules](https://rbi.org.in/Scripts/BS_FemaNotifications.aspx?Id=11723))

<details><summary>Trade, distribution and manufacturing · KR, RC, PH, PD, WH, ET, AC, DM, PM, JW</summary>

| Use case | KR | RC | PH | PD | WH | ET | AC | DM | PM | JW | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| U001 Legal book, currency and fiscal calendar | core | core | core | core | core | core | core | core | core | core | `08-031`, `08-195`, `08-236`, `08-241` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U002 Chart, opening balances and journal validation | core | core | core | core | core | core | core | core | core | core | `08-031`, `08-032`, `08-236`, `08-241` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U003 Counterparty identity and duplicate check | core | core | core | core | core | core | core | core | core | core | `08-033`, `08-034`, `08-236`, `08-241` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| U004 Source evidence and attachment index | core | core | core | core | core | core | core | core | core | core | `08-073`, `08-087`, `08-236`, `08-241` · [Kotak agreement](https://www.kotak.bank.in/content/dam/Kotak/Customer-Service/Download-Forms/SME-Banking/Working-Capital-Finance/bba-wc-master-facility-agreement.pdf#page=48) |
| U005 Reversal with reason and approval history | core | core | core | core | core | core | core | core | core | core | `08-085`, `08-165`, `08-236`, `08-241` · [Bizom](https://bizom.com/distributor-management-system/) |
| U006 Idempotent import and control totals | core | core | core | core | core | core | core | core | core | core | `08-081`, `08-094`, `08-236`, `08-241` · [GoFrugal](https://www.gofrugal.com/restaurant/accounting-software/) |
| U007 Location tags and outlet P&L | common | core | common | core | common | common | common | common | common | common | `08-079`, `08-197`, `08-236`, `08-241` · [GoFrugal](https://community.gofrugal.com/portal/en/kb/gofrugalretaileasyoncloud/sales-management/sales-bill/articles/sales-related-reports) |
| U008 GSTIN allocation under one PAN | common | core | common | core | core | common | common | core | core | common | `08-195`, `08-196`, `08-236`, `08-241` · [Section 25](https://cbic-gst.gov.in/pdf/CGST-Act-Updated-30092020.pdf#page=53) |
| U009 Group eliminations and consolidation | rare | core | rare | common | rare | rare | rare | common | common | rare | `08-243`, `08-197`, `08-195`, `08-236`, `08-241` · [Finance groups](https://www.apqc.org/what-we-do/benchmarking/open-standards-benchmarking/measures/total-finance-function-cost-finance-0) |
| U010 Invoice or receipt numbering | core | core | core | core | core | core | core | core | core | core | `08-033`, `08-087`, `08-235` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| U011 Sales or fund classification | core | core | core | core | core | core | core | core | core | core | `08-032`, `08-178`, `08-235` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U012 Payment capture and allocation | core | core | core | core | core | core | core | core | core | core | `08-033`, `08-087`, `08-235` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| U013 Refund and credit adjustment | core | core | core | core | core | core | core | core | core | common | `08-085`, `08-162`, `08-235` · [Bizom](https://bizom.com/distributor-management-system/) |
| U014 Unallocated receipt resolution | core | core | core | core | core | core | core | core | core | core | `08-088`, `08-096`, `08-235` · [Practo Ray](https://help.practo.com/practo-ray/reports/reports-on-payment/) |
| U015 Receivable due dates and ageing | common | core | common | core | core | core | core | core | core | core | `08-073`, `08-083`, `08-235` · [Kotak agreement](https://www.kotak.bank.in/content/dam/Kotak/Customer-Service/Download-Forms/SME-Banking/Working-Capital-Finance/bba-wc-master-facility-agreement.pdf#page=48) |
| U016 Collection follow-up queue | common | common | common | core | core | core | core | core | core | core | `08-083`, `08-089`, `08-235` · [Bizom](https://bizom.com/distributor-management-system/) |
| U017 Counter tender reconciliation | core | core | core | rare | rare | common | rare | rare | rare | rare | `08-079`, `08-161`, `08-235` · [GoFrugal](https://community.gofrugal.com/portal/en/kb/gofrugalretaileasyoncloud/sales-management/sales-bill/articles/sales-related-reports) |
| U018 Advance receipt and application | common | common | common | common | common | common | common | common | common | common | `08-088`, `08-162`, `08-235` · [Practo Ray](https://help.practo.com/practo-ray/reports/reports-on-payment/) |
| U019 Write-off proposal and dispute hold | common | common | common | core | core | core | common | core | common | common | `08-085`, `08-165`, `08-235` · [Bizom](https://bizom.com/distributor-management-system/) |
| U020 Supplier invoice or expense capture | core | core | core | core | core | core | core | core | core | core | `08-034`, `08-082`, `08-239`, `08-245` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| U021 Duplicate payable detection | core | core | core | core | core | core | core | core | core | core | `08-034`, `08-085`, `08-239`, `08-245` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| U022 Cost and tax split | core | core | core | core | core | core | core | core | core | core | `08-032`, `08-103`, `08-239`, `08-245` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U023 Due list and payment approval | core | core | core | core | core | core | core | core | core | core | `08-034`, `08-082`, `08-239`, `08-245` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| U024 Disbursement and bill matching | core | core | core | core | core | core | core | core | core | core | `08-034`, `08-083`, `08-239`, `08-245` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| U025 Supplier statement tie-out | core | core | core | core | core | core | core | core | core | core | `08-085`, `08-221`, `08-239`, `08-245` · [Bizom](https://bizom.com/distributor-management-system/) |
| U026 PO, receipt and invoice matching | common | core | core | core | core | core | core | core | core | core | `08-034`, `08-099`, `08-239`, `08-245` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| U027 Vendor advance settlement | common | common | common | common | common | common | core | core | core | core | `08-099`, `08-165`, `08-239`, `08-245` · [ERPNext](https://docs.frappe.io/erpnext/subcontracting) |
| U028 Scheme and promotional claims | common | common | common | core | core | core | rare | rare | rare | rare | `08-084`, `08-222`, `08-239`, `08-245` · [Bizom](https://bizom.com/distributor-management-system/) |
| U029 Receipt capture and expense coding | core | core | core | core | core | core | core | core | core | core | `08-031`, `08-082`, `08-252` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U030 Employee claim and reimbursement | common | core | common | core | common | common | common | core | core | common | `08-032`, `08-203`, `08-252` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U031 Petty cash and float close | core | core | core | common | common | common | core | common | common | core | `08-100`, `08-163`, `08-252` · [Zenoti](https://answers.zenoti.com/help/v2/zenoti-mobile-app/view-salon-summary-report.html) |
| U032 Bank feed or statement file | core | core | core | core | core | core | core | core | core | core | `08-044`, `08-164`, `08-251` · [Consent rules](https://www.pib.gov.in/PressNoteDetails.aspx?ModuleId=3&NoteId=158599&lang=1&reg=5) |
| U033 Match deposits and withdrawals | core | core | core | core | core | core | core | core | core | core | `08-095`, `08-161`, `08-251` · [Razorpay](https://razorpay.com/docs/api/settlements/fetch-recon/) |
| U034 Bank charges and interest split | core | core | core | core | core | core | core | core | core | core | `08-173`, `08-174`, `08-251` · [Axis](https://www.axis.bank.in/docs/default-source/default-document-library/consolidated-faqs-list-for-msme-corner.pdf#page=8) |
| U035 Unmatched items and reconciliation signoff | core | core | core | core | core | core | core | core | core | core | `08-096`, `08-171`, `08-251` · [Razorpay](https://razorpay.com/docs/api/settlements/fetch-recon/) |
| U036 Available funds and upcoming dues | core | core | core | core | core | core | core | core | core | core | `08-032`, `08-049`, `08-251` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U037 Gateway UTR and payout bridge | common | core | common | common | common | common | common | common | common | common | `08-094`, `08-095`, `08-251` · [Razorpay](https://razorpay.com/docs/api/settlements/fetch-recon/) |
| U038 Card disputes and processor reserves | rare | common | common | rare | rare | rare | rare | rare | rare | rare | `08-092`, `08-096`, `08-251` · [Shopify](https://help.shopify.com/en/manual/fulfillment/managing-orders/exporting-orders) |
| U039 Payroll accrual and clearing | common | core | core | core | core | core | core | core | core | core | `08-200`, `08-201`, `08-255`, `08-256` · [Challan guide](https://epfindia.gov.in/site_docs/PDFs/OnlineECR_PDFs/FAQs.pdf#page=1) |
| U040 Contribution liability and challan match | common | core | common | core | common | common | common | core | core | common | `08-200`, `08-201`, `08-255`, `08-256` · [Challan guide](https://epfindia.gov.in/site_docs/PDFs/OnlineECR_PDFs/FAQs.pdf#page=1) |
| U041 Tips, incentives and commission splits | rare | common | common | common | common | rare | rare | rare | rare | rare | `08-100`, `08-194`, `08-255`, `08-256` · [Zenoti](https://answers.zenoti.com/help/v2/zenoti-mobile-app/view-salon-summary-report.html) |
| U042 Capital versus expense review | core | core | core | core | core | core | core | core | core | core | `08-032`, `08-188`, `08-237`, `08-253`, `08-254` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U043 Asset register and depreciation schedules | core | core | core | core | core | core | common | core | core | common | `08-032`, `08-203`, `08-237`, `08-253`, `08-254` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U044 Disposal and gain or loss journal | common | common | common | common | common | common | common | core | core | common | `08-032`, `08-237`, `08-253`, `08-254` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U045 Tax applicability and dated rule selection | core | core | core | core | core | core | core | core | core | core | `08-006`, `08-204`, `08-208`, `08-242`, `08-249` · [Annual report](https://www.msme.gov.in/static/uploads/2026/05/1bfda06b460e72543530b40817573495.pdf?v=1790320973#page=38) |
| U046 Tax evidence register and reminders | core | core | core | core | core | core | core | core | core | core | `08-032`, `08-112`, `08-242`, `08-249` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U047 Output tax summary and adjustments | core | core | core | core | core | core | core | core | core | core | `08-080`, `08-103`, `08-242`, `08-249` · [GoFrugal](https://community.gofrugal.com/portal/en/kb/gofrugalretaileasyoncloud/sales-management/sales-bill/articles/sales-related-reports) |
| U048 Input tax reconciliation queue | common | core | core | core | core | core | core | core | core | core | `08-080`, `08-195`, `08-242`, `08-249` · [GoFrugal](https://community.gofrugal.com/portal/en/kb/gofrugalretaileasyoncloud/sales-management/sales-bill/articles/sales-related-reports) |
| U049 Withholding payable or receivable control | common | common | common | core | core | common | common | core | core | core | `08-032`, `08-166`, `08-242`, `08-249` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U050 Subledger to general ledger controls | core | core | core | core | core | core | core | core | core | core | `08-032`, `08-169`, `08-236`, `08-241` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U051 Accrual and prepayment review | common | core | common | core | core | core | core | core | core | core | `08-032`, `08-187`, `08-236`, `08-241` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U052 Trial balance validation | core | core | core | core | core | core | core | core | core | core | `08-031`, `08-032`, `08-236`, `08-241` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U053 Period lock and approved reopen | core | core | core | core | core | core | core | core | core | core | `08-031`, `08-032`, `08-236`, `08-241` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U054 Financial statements and comparatives | core | core | core | core | core | core | core | core | core | core | `08-032`, `08-236`, `08-241` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U055 Audit export and change log | core | core | core | core | core | core | core | core | core | core | `08-031`, `08-073`, `08-236`, `08-241` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U056 Weekly owner cash and exception view | core | core | core | core | core | core | core | core | core | core | `08-032`, `08-163`, `08-234` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U057 Revenue, cost and margin by dimension | core | core | core | core | core | core | core | core | core | core | `08-091`, `08-167`, `08-234` · [Amazon India](https://sell.amazon.in/fees-and-pricing) |
| U058 Budget and variance by responsibility | common | core | common | common | common | common | common | core | core | common | `08-032`, `08-084`, `08-234` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U059 Rolling cash forecast | common | core | common | core | core | core | core | core | core | core | `08-032`, `08-049`, `08-234` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U060 Scenario and funding sensitivity | common | common | common | common | common | common | common | core | core | common | `08-049`, `08-173`, `08-234` · [Stripe](https://stripe.com/resources/more/how-to-calculate-startup-runway) |
| U061 Cash credit or overdraft utilisation | common | common | common | core | core | core | core | core | core | common | `08-173`, `08-177`, `08-240` · [Axis](https://www.axis.bank.in/docs/default-source/default-document-library/consolidated-faqs-list-for-msme-corner.pdf#page=8) |
| U062 Stock and debtor statement for lender | common | common | common | core | core | core | core | core | core | rare | `08-072`, `08-073`, `08-240` · [Kotak agreement](https://www.kotak.bank.in/content/dam/Kotak/Customer-Service/Download-Forms/SME-Banking/Working-Capital-Finance/bba-wc-master-facility-agreement.pdf#page=48) |
| U063 Principal, interest and loan schedule | common | common | common | common | common | common | common | core | core | common | `08-174`, `08-240` · [Axis](https://www.axis.bank.in/docs/default-source/default-document-library/consolidated-faqs-list-for-msme-corner.pdf#page=8) |
| U064 Covenant and lender submission pack | common | common | common | core | core | common | common | core | core | common | `08-072`, `08-074`, `08-240` · [Kotak agreement](https://www.kotak.bank.in/content/dam/Kotak/Customer-Service/Download-Forms/SME-Banking/Working-Capital-Finance/bba-wc-master-facility-agreement.pdf#page=48) |
| U065 CGTMSE guarantee evidence | common | common | common | common | common | common | common | common | common | common | `08-041`, `08-122`, `08-240` · [Guarantee circular](https://www.cgtmse.in/Default/ViewFile/?id=1742382157365_Circular+No.+2502024-25+5cr+to+10+cr.pdf&path=Circular#page=1) |
| U066 Invoice discount or TReDS assignment | rare | rare | rare | common | common | common | common | common | common | common | `08-035`, `08-039`, `08-240` · [Discounting directions](https://rbi.org.in/scripts/FS_Notification.aspx?Id=13526&Mode=0&fn=9) |
| U067 AA consent and GST loan file | common | common | common | common | common | common | common | common | common | common | `08-043`, `08-219`, `08-240` · [Portal sharing](https://www.pib.gov.in/PressReleaseIframePage.aspx?PRID=1990977&lang=2&reg=48) |
| U068 External cost of sales and stock value | core | core | core | core | core | core | core | core | core | common | `08-091`, `08-192` · [Amazon India](https://sell.amazon.in/fees-and-pricing) |
| U069 Batch, expiry and breakage credits | common | common | core | core | common | rare | common | rare | common | rare | `08-221`, `08-222`, `08-192` · [Marg](https://tutorial.margcompusoft.com/tutorial/101988) |
| U070 WIP bridge and completion variance | rare | rare | rare | rare | rare | common | common | core | core | core | `08-099`, `08-192` · [ERPNext](https://docs.frappe.io/erpnext/subcontracting) |
| U071 Yield, scrap and by-product allocation | rare | rare | rare | rare | rare | rare | common | common | core | common | `08-192` · [ERPNext](https://docs.frappe.io/erpnext/stock-entry.html) |
| U072 Customer-owned material and job charges | rare | rare | rare | rare | rare | common | rare | common | common | core | `08-099`, `08-192` · [ERPNext](https://docs.frappe.io/erpnext/subcontracting) |
| U073 Franchise royalty base and settlement | rare | core | rare | rare | rare | rare | rare | rare | rare | rare | `08-168`, `08-197` · [F&Bos](https://fandbos.com/restaurant-franchise-management-software) |
| U074 Folio to checkout deposit bridge | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | `08-161`, `08-162` · [Hotelogix](https://blog.hotelogix.com/important-reports-enterprise-hotel-businesses-hlxe/) |
| U075 Food aggregator order-to-net clearing | common | common | rare | rare | rare | rare | rare | rare | rare | rare | `08-171`, `08-172` · [UrbanPiper](https://www.urbanpiper.com/case-study/the-pizza-bakery-reconciliation-tool) |
| U076 Package redemption liability | rare | common | rare | rare | rare | rare | rare | rare | rare | rare | `08-101` · [Zenoti](https://answers.zenoti.com/help/v2/zenoti-mobile-app/view-salon-summary-report.html) |
| U077 Patient or payer split and denial | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | `08-087`, `08-202` · [Practo Ray](https://help.practo.com/practo-ray/reports/reports-on-payment/) |
| U078 Student batch fee and concession | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | `08-089`, `08-090` · [Fedena](https://support.fedena.com/support/solutions/articles/211498-how-can-i-view-student-wise-fees-report-) |
| U079 Gold exchange purchase offset | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | `08-105` · [Marg](https://care.margcompusoft.com/margerp/jewellery/158234/1/How-to-receive-old-gold) |
| U080 Nozzle shift cash and fleet balance | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | `08-163` · [FuelOps](https://www.fuelops.org/) |
| U081 Time and cost recovery | rare | rare | rare | rare | rare | rare | rare | rare | rare | common | `08-098`, `08-203` · [Zoho Books](https://www.zoho.com/in/books/help/projects/functions.html) |
| U082 Milestone billing and unbilled work | rare | rare | rare | rare | rare | rare | rare | common | rare | common | `08-097`, `08-203` · [Zoho Books](https://www.zoho.com/in/books/help/projects/functions.html) |
| U083 Retention and mobilisation deductions | rare | rare | rare | rare | rare | rare | rare | common | rare | common | `08-203`, `08-088` · [ERPNext](https://docs.frappe.io/erpnext/project-costing) |
| U084 Separate project account movements | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | `08-184` · [Project account guidance](https://www.mohua.gov.in/static/uploads/2025/12/542144159b61c980253a694f478d3a5d.pdf) |
| U085 Subscription obligations and revenue release | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | `08-169`, `08-186` · [Chargebee](https://www.chargebee.com/docs/revrec/revrec-premium/revrec-premium-understanding-journal-entries) |
| U086 Marketplace deductions and COD | common | common | common | rare | rare | common | rare | rare | rare | rare | `08-091`, `08-093` · [Amazon India](https://sell.amazon.in/fees-and-pricing) |
| U087 Recurring revenue cohort bridge | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | `08-276`, `08-277`, `08-278`, `08-169` · [Stripe](https://stripe.com/resources/more/how-to-use-monthly-recurring-revenue-mrr-and-annual-recurring-revenue-arr-to-guide-growth) |
| U088 Foreign currency and realisation bridge | rare | rare | rare | common | common | common | common | common | common | rare | `08-113`, `08-115`, `08-244` · [Trade guidance](https://www.rbi.org.in/CommonPerson/english/Scripts/FAQs.aspx?Id=3961) |
| U089 Export declaration evidence and deadlines | rare | rare | rare | rare | rare | common | rare | common | common | rare | `08-115`, `08-119`, `08-244` · [Trade guidance](https://www.rbi.org.in/CommonPerson/english/Scripts/FAQs.aspx?Id=3961) |
| U090 Import landed cost allocation | rare | rare | rare | rare | common | common | rare | common | common | rare | `08-113`, `08-244` · [Trade guidance](https://www.rbi.org.in/CommonPerson/english/Scripts/FAQs.aspx?Id=3961) |
| U091 Trip advances and proof of delivery | rare | rare | rare | common | common | rare | common | rare | rare | rare | `08-166`, `08-167`, `08-244` · [FMS](https://www.fmsapp.in/) |
| U092 Ticket refund and airline adjustments | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | `08-164`, `08-165`, `08-244` · [TRAACS](https://www.traacs.in/integrations/) |
| U093 Client funds versus commission | rare | rare | rare | rare | rare | rare | common | rare | rare | rare | `08-193`, `08-194`, `08-244` · [ERPNext](https://docs.frappe.io/erpnext/sales-partner) |
| U094 Restricted fund and utilisation schedule | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | `08-178`, `08-236`, `08-241` · [Donation guidance](https://www.incometax.gov.in/iec/foportal/help/all-topics/statutory-forms/popular-form/form10bd-10be-faq) |
| U095 Donation certificate and foreign receipt file | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | `08-178`, `08-241` · [Donation guidance](https://www.incometax.gov.in/iec/foportal/help/all-topics/statutory-forms/popular-form/form10bd-10be-faq) |
| U096 Investor MIS, cash burn and runway | rare | common | rare | rare | rare | rare | rare | rare | rare | rare | `08-049`, `08-257` · [Stripe](https://stripe.com/resources/more/how-to-calculate-startup-runway) |
| U097 Financing round and cap table tie-out | rare | common | rare | rare | rare | rare | rare | rare | rare | rare | `08-065`, `08-107`, `08-257` · [Investment direction](https://rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=11200) |
| U098 Option vesting and expense bridge | rare | common | rare | rare | rare | rare | rare | rare | rare | rare | `08-108`, `08-217`, `08-257` · [EquityList](https://www.equitylist.co/blog-post/product-recap-q2-2025) |
| U099 FC-GPR, CN and FLA tracking | rare | common | rare | rare | rare | rare | rare | common | common | rare | `08-109`, `08-110`, `08-111`, `08-112`, `08-257` · [Reporting rules](https://rbi.org.in/Scripts/BS_FemaNotifications.aspx?Id=11723) |
| U100 Development expenditure evidence | rare | rare | rare | rare | rare | rare | rare | common | common | rare | `08-188`, `08-216`, `08-257` · [Development guidance](https://resource.cdn.icai.org/60293asb49121.pdf) |
| U101 Startup deduction eligibility file | rare | rare | rare | rare | rare | rare | rare | common | common | rare | `08-209`, `08-210`, `08-211`, `08-257` · [Amended §140](https://wm.incometaxindia.gov.in/w/section-140-91) |
| U102 Diligence evidence room | rare | common | rare | rare | rare | rare | rare | common | common | rare | `08-107`, `08-073`, `08-257` · [EquityList](https://www.equitylist.co/blog-post/product-recap-q2-2025) |

</details>

<details><summary>Hospitality, care, education and services · HT, RQ, SG, CL, HL, SC, IT, SA, DC, PF</summary>

| Use case | HT | RQ | SG | CL | HL | SC | IT | SA | DC | PF | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| U001 Legal book, currency and fiscal calendar | core | core | core | core | core | core | core | core | core | core | `08-031`, `08-195`, `08-236`, `08-241` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U002 Chart, opening balances and journal validation | core | core | core | core | core | core | core | core | core | core | `08-031`, `08-032`, `08-236`, `08-241` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U003 Counterparty identity and duplicate check | core | core | core | core | core | core | core | core | core | core | `08-033`, `08-034`, `08-236`, `08-241` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| U004 Source evidence and attachment index | core | core | core | core | core | core | core | core | core | core | `08-073`, `08-087`, `08-236`, `08-241` · [Kotak agreement](https://www.kotak.bank.in/content/dam/Kotak/Customer-Service/Download-Forms/SME-Banking/Working-Capital-Finance/bba-wc-master-facility-agreement.pdf#page=48) |
| U005 Reversal with reason and approval history | core | core | core | core | core | core | core | core | core | core | `08-085`, `08-165`, `08-236`, `08-241` · [Bizom](https://bizom.com/distributor-management-system/) |
| U006 Idempotent import and control totals | core | core | core | core | core | core | core | core | core | core | `08-081`, `08-094`, `08-236`, `08-241` · [GoFrugal](https://www.gofrugal.com/restaurant/accounting-software/) |
| U007 Location tags and outlet P&L | core | core | common | common | core | core | common | common | core | common | `08-079`, `08-197`, `08-236`, `08-241` · [GoFrugal](https://community.gofrugal.com/portal/en/kb/gofrugalretaileasyoncloud/sales-management/sales-bill/articles/sales-related-reports) |
| U008 GSTIN allocation under one PAN | core | core | common | common | core | common | common | common | core | common | `08-195`, `08-196`, `08-236`, `08-241` · [Section 25](https://cbic-gst.gov.in/pdf/CGST-Act-Updated-30092020.pdf#page=53) |
| U009 Group eliminations and consolidation | common | common | rare | rare | common | rare | common | common | common | rare | `08-243`, `08-197`, `08-195`, `08-236`, `08-241` · [Finance groups](https://www.apqc.org/what-we-do/benchmarking/open-standards-benchmarking/measures/total-finance-function-cost-finance-0) |
| U010 Invoice or receipt numbering | core | core | core | core | core | core | core | core | core | core | `08-033`, `08-087`, `08-235` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| U011 Sales or fund classification | core | core | core | core | core | core | core | core | core | core | `08-032`, `08-178`, `08-235` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U012 Payment capture and allocation | core | core | core | core | core | core | core | core | core | core | `08-033`, `08-087`, `08-235` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| U013 Refund and credit adjustment | core | core | core | core | core | core | core | core | core | core | `08-085`, `08-162`, `08-235` · [Bizom](https://bizom.com/distributor-management-system/) |
| U014 Unallocated receipt resolution | core | core | core | core | core | core | core | core | core | core | `08-088`, `08-096`, `08-235` · [Practo Ray](https://help.practo.com/practo-ray/reports/reports-on-payment/) |
| U015 Receivable due dates and ageing | core | common | common | common | core | core | core | core | core | core | `08-073`, `08-083`, `08-235` · [Kotak agreement](https://www.kotak.bank.in/content/dam/Kotak/Customer-Service/Download-Forms/SME-Banking/Working-Capital-Finance/bba-wc-master-facility-agreement.pdf#page=48) |
| U016 Collection follow-up queue | common | common | common | common | core | core | core | core | core | core | `08-083`, `08-089`, `08-235` · [Bizom](https://bizom.com/distributor-management-system/) |
| U017 Counter tender reconciliation | core | core | core | core | core | common | rare | rare | common | rare | `08-079`, `08-161`, `08-235` · [GoFrugal](https://community.gofrugal.com/portal/en/kb/gofrugalretaileasyoncloud/sales-management/sales-bill/articles/sales-related-reports) |
| U018 Advance receipt and application | core | common | core | core | core | core | core | core | common | core | `08-088`, `08-162`, `08-235` · [Practo Ray](https://help.practo.com/practo-ray/reports/reports-on-payment/) |
| U019 Write-off proposal and dispute hold | common | common | common | common | core | common | common | common | core | common | `08-085`, `08-165`, `08-235` · [Bizom](https://bizom.com/distributor-management-system/) |
| U020 Supplier invoice or expense capture | core | core | core | core | core | core | core | core | core | core | `08-034`, `08-082`, `08-239`, `08-245` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| U021 Duplicate payable detection | core | core | core | core | core | core | core | core | core | core | `08-034`, `08-085`, `08-239`, `08-245` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| U022 Cost and tax split | core | core | core | core | core | core | core | core | core | core | `08-032`, `08-103`, `08-239`, `08-245` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U023 Due list and payment approval | core | core | core | core | core | core | core | core | core | core | `08-034`, `08-082`, `08-239`, `08-245` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| U024 Disbursement and bill matching | core | core | core | core | core | core | core | core | core | core | `08-034`, `08-083`, `08-239`, `08-245` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| U025 Supplier statement tie-out | core | core | common | common | core | common | common | common | core | common | `08-085`, `08-221`, `08-239`, `08-245` · [Bizom](https://bizom.com/distributor-management-system/) |
| U026 PO, receipt and invoice matching | core | core | rare | rare | core | common | common | rare | core | rare | `08-034`, `08-099`, `08-239`, `08-245` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| U027 Vendor advance settlement | core | common | common | common | common | common | common | common | common | common | `08-099`, `08-165`, `08-239`, `08-245` · [ERPNext](https://docs.frappe.io/erpnext/subcontracting) |
| U028 Scheme and promotional claims | rare | common | rare | rare | rare | rare | rare | rare | common | rare | `08-084`, `08-222`, `08-239`, `08-245` · [Bizom](https://bizom.com/distributor-management-system/) |
| U029 Receipt capture and expense coding | core | core | core | core | core | core | core | core | core | core | `08-031`, `08-082`, `08-252` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U030 Employee claim and reimbursement | core | common | common | common | core | common | core | core | common | core | `08-032`, `08-203`, `08-252` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U031 Petty cash and float close | core | core | core | core | core | core | common | common | common | common | `08-100`, `08-163`, `08-252` · [Zenoti](https://answers.zenoti.com/help/v2/zenoti-mobile-app/view-salon-summary-report.html) |
| U032 Bank feed or statement file | core | core | core | core | core | core | core | core | core | core | `08-044`, `08-164`, `08-251` · [Consent rules](https://www.pib.gov.in/PressNoteDetails.aspx?ModuleId=3&NoteId=158599&lang=1&reg=5) |
| U033 Match deposits and withdrawals | core | core | core | core | core | core | core | core | core | core | `08-095`, `08-161`, `08-251` · [Razorpay](https://razorpay.com/docs/api/settlements/fetch-recon/) |
| U034 Bank charges and interest split | core | core | core | core | core | core | core | core | core | core | `08-173`, `08-174`, `08-251` · [Axis](https://www.axis.bank.in/docs/default-source/default-document-library/consolidated-faqs-list-for-msme-corner.pdf#page=8) |
| U035 Unmatched items and reconciliation signoff | core | core | core | core | core | core | core | core | core | core | `08-096`, `08-171`, `08-251` · [Razorpay](https://razorpay.com/docs/api/settlements/fetch-recon/) |
| U036 Available funds and upcoming dues | core | core | core | core | core | core | core | core | core | core | `08-032`, `08-049`, `08-251` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U037 Gateway UTR and payout bridge | core | core | core | common | common | common | common | core | core | common | `08-094`, `08-095`, `08-251` · [Razorpay](https://razorpay.com/docs/api/settlements/fetch-recon/) |
| U038 Card disputes and processor reserves | core | common | common | common | common | common | common | core | core | rare | `08-092`, `08-096`, `08-251` · [Shopify](https://help.shopify.com/en/manual/fulfillment/managing-orders/exporting-orders) |
| U039 Payroll accrual and clearing | core | core | core | common | core | core | core | core | core | core | `08-200`, `08-201`, `08-255`, `08-256` · [Challan guide](https://epfindia.gov.in/site_docs/PDFs/OnlineECR_PDFs/FAQs.pdf#page=1) |
| U040 Contribution liability and challan match | core | core | common | common | core | core | core | core | core | common | `08-200`, `08-201`, `08-255`, `08-256` · [Challan guide](https://epfindia.gov.in/site_docs/PDFs/OnlineECR_PDFs/FAQs.pdf#page=1) |
| U041 Tips, incentives and commission splits | common | common | core | common | common | rare | common | common | rare | rare | `08-100`, `08-194`, `08-255`, `08-256` · [Zenoti](https://answers.zenoti.com/help/v2/zenoti-mobile-app/view-salon-summary-report.html) |
| U042 Capital versus expense review | core | core | core | core | core | core | core | core | core | core | `08-032`, `08-188`, `08-237`, `08-253`, `08-254` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U043 Asset register and depreciation schedules | core | core | core | core | core | core | core | core | core | core | `08-032`, `08-203`, `08-237`, `08-253`, `08-254` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U044 Disposal and gain or loss journal | core | common | common | common | core | core | common | common | common | common | `08-032`, `08-237`, `08-253`, `08-254` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U045 Tax applicability and dated rule selection | core | core | core | core | core | core | core | core | core | core | `08-006`, `08-204`, `08-208`, `08-242`, `08-249` · [Annual report](https://www.msme.gov.in/static/uploads/2026/05/1bfda06b460e72543530b40817573495.pdf?v=1790320973#page=38) |
| U046 Tax evidence register and reminders | core | core | core | core | core | core | core | core | core | core | `08-032`, `08-112`, `08-242`, `08-249` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U047 Output tax summary and adjustments | core | core | core | common | common | common | core | core | core | core | `08-080`, `08-103`, `08-242`, `08-249` · [GoFrugal](https://community.gofrugal.com/portal/en/kb/gofrugalretaileasyoncloud/sales-management/sales-bill/articles/sales-related-reports) |
| U048 Input tax reconciliation queue | core | core | core | common | common | common | core | core | core | core | `08-080`, `08-195`, `08-242`, `08-249` · [GoFrugal](https://community.gofrugal.com/portal/en/kb/gofrugalretaileasyoncloud/sales-management/sales-bill/articles/sales-related-reports) |
| U049 Withholding payable or receivable control | core | common | common | common | core | core | core | core | core | core | `08-032`, `08-166`, `08-242`, `08-249` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U050 Subledger to general ledger controls | core | core | core | core | core | core | core | core | core | core | `08-032`, `08-169`, `08-236`, `08-241` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U051 Accrual and prepayment review | core | core | core | core | core | core | core | core | core | core | `08-032`, `08-187`, `08-236`, `08-241` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U052 Trial balance validation | core | core | core | core | core | core | core | core | core | core | `08-031`, `08-032`, `08-236`, `08-241` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U053 Period lock and approved reopen | core | core | core | core | core | core | core | core | core | core | `08-031`, `08-032`, `08-236`, `08-241` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U054 Financial statements and comparatives | core | core | core | core | core | core | core | core | core | core | `08-032`, `08-236`, `08-241` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U055 Audit export and change log | core | core | core | core | core | core | core | core | core | core | `08-031`, `08-073`, `08-236`, `08-241` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U056 Weekly owner cash and exception view | core | core | core | core | core | core | core | core | core | core | `08-032`, `08-163`, `08-234` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U057 Revenue, cost and margin by dimension | core | core | core | core | core | core | core | core | core | core | `08-091`, `08-167`, `08-234` · [Amazon India](https://sell.amazon.in/fees-and-pricing) |
| U058 Budget and variance by responsibility | core | core | common | common | core | core | core | core | core | common | `08-032`, `08-084`, `08-234` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U059 Rolling cash forecast | core | core | common | common | core | core | core | core | core | core | `08-032`, `08-049`, `08-234` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U060 Scenario and funding sensitivity | core | common | common | common | common | common | core | core | core | common | `08-049`, `08-173`, `08-234` · [Stripe](https://stripe.com/resources/more/how-to-calculate-startup-runway) |
| U061 Cash credit or overdraft utilisation | common | common | common | common | common | common | common | common | common | common | `08-173`, `08-177`, `08-240` · [Axis](https://www.axis.bank.in/docs/default-source/default-document-library/consolidated-faqs-list-for-msme-corner.pdf#page=8) |
| U062 Stock and debtor statement for lender | common | rare | rare | rare | rare | rare | rare | rare | common | rare | `08-072`, `08-073`, `08-240` · [Kotak agreement](https://www.kotak.bank.in/content/dam/Kotak/Customer-Service/Download-Forms/SME-Banking/Working-Capital-Finance/bba-wc-master-facility-agreement.pdf#page=48) |
| U063 Principal, interest and loan schedule | core | common | common | common | core | core | common | common | common | common | `08-174`, `08-240` · [Axis](https://www.axis.bank.in/docs/default-source/default-document-library/consolidated-faqs-list-for-msme-corner.pdf#page=8) |
| U064 Covenant and lender submission pack | core | common | common | common | common | common | common | common | common | common | `08-072`, `08-074`, `08-240` · [Kotak agreement](https://www.kotak.bank.in/content/dam/Kotak/Customer-Service/Download-Forms/SME-Banking/Working-Capital-Finance/bba-wc-master-facility-agreement.pdf#page=48) |
| U065 CGTMSE guarantee evidence | common | common | common | common | common | common | common | common | common | common | `08-041`, `08-122`, `08-240` · [Guarantee circular](https://www.cgtmse.in/Default/ViewFile/?id=1742382157365_Circular+No.+2502024-25+5cr+to+10+cr.pdf&path=Circular#page=1) |
| U066 Invoice discount or TReDS assignment | rare | rare | rare | rare | rare | rare | common | rare | rare | common | `08-035`, `08-039`, `08-240` · [Discounting directions](https://rbi.org.in/scripts/FS_Notification.aspx?Id=13526&Mode=0&fn=9) |
| U067 AA consent and GST loan file | common | common | common | common | common | common | common | common | common | common | `08-043`, `08-219`, `08-240` · [Portal sharing](https://www.pib.gov.in/PressReleaseIframePage.aspx?PRID=1990977&lang=2&reg=48) |
| U068 External cost of sales and stock value | core | core | common | common | core | common | rare | rare | core | rare | `08-091`, `08-192` · [Amazon India](https://sell.amazon.in/fees-and-pricing) |
| U069 Batch, expiry and breakage credits | common | common | rare | rare | common | rare | rare | rare | common | rare | `08-221`, `08-222`, `08-192` · [Marg](https://tutorial.margcompusoft.com/tutorial/101988) |
| U070 WIP bridge and completion variance | rare | rare | rare | rare | rare | rare | common | rare | rare | common | `08-099`, `08-192` · [ERPNext](https://docs.frappe.io/erpnext/subcontracting) |
| U071 Yield, scrap and by-product allocation | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | `08-192` · [ERPNext](https://docs.frappe.io/erpnext/stock-entry.html) |
| U072 Customer-owned material and job charges | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | `08-099`, `08-192` · [ERPNext](https://docs.frappe.io/erpnext/subcontracting) |
| U073 Franchise royalty base and settlement | common | common | common | rare | common | common | rare | rare | rare | rare | `08-168`, `08-197` · [F&Bos](https://fandbos.com/restaurant-franchise-management-software) |
| U074 Folio to checkout deposit bridge | core | rare | rare | rare | rare | rare | rare | rare | rare | rare | `08-161`, `08-162` · [Hotelogix](https://blog.hotelogix.com/important-reports-enterprise-hotel-businesses-hlxe/) |
| U075 Food aggregator order-to-net clearing | common | core | rare | rare | rare | rare | rare | rare | rare | rare | `08-171`, `08-172` · [UrbanPiper](https://www.urbanpiper.com/case-study/the-pizza-bakery-reconciliation-tool) |
| U076 Package redemption liability | common | common | core | common | common | common | rare | rare | rare | rare | `08-101` · [Zenoti](https://answers.zenoti.com/help/v2/zenoti-mobile-app/view-salon-summary-report.html) |
| U077 Patient or payer split and denial | rare | rare | rare | common | core | rare | rare | rare | rare | rare | `08-087`, `08-202` · [Practo Ray](https://help.practo.com/practo-ray/reports/reports-on-payment/) |
| U078 Student batch fee and concession | rare | rare | rare | rare | rare | core | rare | rare | rare | rare | `08-089`, `08-090` · [Fedena](https://support.fedena.com/support/solutions/articles/211498-how-can-i-view-student-wise-fees-report-) |
| U079 Gold exchange purchase offset | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | `08-105` · [Marg](https://care.margcompusoft.com/margerp/jewellery/158234/1/How-to-receive-old-gold) |
| U080 Nozzle shift cash and fleet balance | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | `08-163` · [FuelOps](https://www.fuelops.org/) |
| U081 Time and cost recovery | rare | rare | rare | rare | rare | rare | core | common | rare | core | `08-098`, `08-203` · [Zoho Books](https://www.zoho.com/in/books/help/projects/functions.html) |
| U082 Milestone billing and unbilled work | rare | rare | rare | rare | rare | rare | core | common | rare | core | `08-097`, `08-203` · [Zoho Books](https://www.zoho.com/in/books/help/projects/functions.html) |
| U083 Retention and mobilisation deductions | rare | rare | rare | rare | rare | rare | common | rare | rare | common | `08-203`, `08-088` · [ERPNext](https://docs.frappe.io/erpnext/project-costing) |
| U084 Separate project account movements | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | `08-184` · [Project account guidance](https://www.mohua.gov.in/static/uploads/2025/12/542144159b61c980253a694f478d3a5d.pdf) |
| U085 Subscription obligations and revenue release | rare | rare | common | rare | rare | common | common | core | rare | common | `08-169`, `08-186` · [Chargebee](https://www.chargebee.com/docs/revrec/revrec-premium/revrec-premium-understanding-journal-entries) |
| U086 Marketplace deductions and COD | rare | common | rare | rare | rare | rare | rare | rare | core | rare | `08-091`, `08-093` · [Amazon India](https://sell.amazon.in/fees-and-pricing) |
| U087 Recurring revenue cohort bridge | rare | rare | common | rare | rare | rare | common | core | rare | rare | `08-276`, `08-277`, `08-278`, `08-169` · [Stripe](https://stripe.com/resources/more/how-to-use-monthly-recurring-revenue-mrr-and-annual-recurring-revenue-arr-to-guide-growth) |
| U088 Foreign currency and realisation bridge | common | rare | rare | rare | rare | rare | core | core | common | common | `08-113`, `08-115`, `08-244` · [Trade guidance](https://www.rbi.org.in/CommonPerson/english/Scripts/FAQs.aspx?Id=3961) |
| U089 Export declaration evidence and deadlines | rare | rare | rare | rare | rare | rare | common | common | common | common | `08-115`, `08-119`, `08-244` · [Trade guidance](https://www.rbi.org.in/CommonPerson/english/Scripts/FAQs.aspx?Id=3961) |
| U090 Import landed cost allocation | rare | rare | rare | rare | rare | rare | rare | rare | common | rare | `08-113`, `08-244` · [Trade guidance](https://www.rbi.org.in/CommonPerson/english/Scripts/FAQs.aspx?Id=3961) |
| U091 Trip advances and proof of delivery | rare | rare | rare | rare | rare | rare | rare | rare | common | rare | `08-166`, `08-167`, `08-244` · [FMS](https://www.fmsapp.in/) |
| U092 Ticket refund and airline adjustments | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | `08-164`, `08-165`, `08-244` · [TRAACS](https://www.traacs.in/integrations/) |
| U093 Client funds versus commission | rare | rare | rare | rare | rare | rare | rare | rare | rare | common | `08-193`, `08-194`, `08-244` · [ERPNext](https://docs.frappe.io/erpnext/sales-partner) |
| U094 Restricted fund and utilisation schedule | rare | rare | rare | rare | common | common | rare | rare | rare | rare | `08-178`, `08-236`, `08-241` · [Donation guidance](https://www.incometax.gov.in/iec/foportal/help/all-topics/statutory-forms/popular-form/form10bd-10be-faq) |
| U095 Donation certificate and foreign receipt file | rare | rare | rare | rare | common | common | rare | rare | rare | rare | `08-178`, `08-241` · [Donation guidance](https://www.incometax.gov.in/iec/foportal/help/all-topics/statutory-forms/popular-form/form10bd-10be-faq) |
| U096 Investor MIS, cash burn and runway | rare | common | rare | rare | common | rare | common | core | common | rare | `08-049`, `08-257` · [Stripe](https://stripe.com/resources/more/how-to-calculate-startup-runway) |
| U097 Financing round and cap table tie-out | rare | common | rare | rare | common | rare | common | core | common | rare | `08-065`, `08-107`, `08-257` · [Investment direction](https://rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=11200) |
| U098 Option vesting and expense bridge | rare | common | rare | rare | common | rare | common | core | common | rare | `08-108`, `08-217`, `08-257` · [EquityList](https://www.equitylist.co/blog-post/product-recap-q2-2025) |
| U099 FC-GPR, CN and FLA tracking | common | rare | rare | rare | common | rare | common | common | common | rare | `08-109`, `08-110`, `08-111`, `08-112`, `08-257` · [Reporting rules](https://rbi.org.in/Scripts/BS_FemaNotifications.aspx?Id=11723) |
| U100 Development expenditure evidence | rare | rare | rare | rare | rare | rare | common | core | common | rare | `08-188`, `08-216`, `08-257` · [Development guidance](https://resource.cdn.icai.org/60293asb49121.pdf) |
| U101 Startup deduction eligibility file | rare | common | rare | rare | common | rare | common | common | common | rare | `08-209`, `08-210`, `08-211`, `08-257` · [Amended §140](https://wm.incometaxindia.gov.in/w/section-140-91) |
| U102 Diligence evidence room | common | common | rare | rare | common | rare | common | core | common | rare | `08-107`, `08-073`, `08-257` · [EquityList](https://www.equitylist.co/blog-post/product-recap-q2-2025) |

</details>

<details><summary>Projects, transport, funds and specialist businesses · CT, RE, TL, TA, EX, NG, CB, JE, PP, AF</summary>

| Use case | CT | RE | TL | TA | EX | NG | CB | JE | PP | AF | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| U001 Legal book, currency and fiscal calendar | core | core | core | core | core | core | core | core | core | core | `08-031`, `08-195`, `08-236`, `08-241` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U002 Chart, opening balances and journal validation | core | core | core | core | core | core | core | core | core | core | `08-031`, `08-032`, `08-236`, `08-241` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U003 Counterparty identity and duplicate check | core | core | core | core | core | core | core | core | core | core | `08-033`, `08-034`, `08-236`, `08-241` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| U004 Source evidence and attachment index | core | core | core | core | core | core | core | core | core | core | `08-073`, `08-087`, `08-236`, `08-241` · [Kotak agreement](https://www.kotak.bank.in/content/dam/Kotak/Customer-Service/Download-Forms/SME-Banking/Working-Capital-Finance/bba-wc-master-facility-agreement.pdf#page=48) |
| U005 Reversal with reason and approval history | core | core | core | core | core | core | core | core | core | core | `08-085`, `08-165`, `08-236`, `08-241` · [Bizom](https://bizom.com/distributor-management-system/) |
| U006 Idempotent import and control totals | core | core | core | core | core | core | core | core | core | core | `08-081`, `08-094`, `08-236`, `08-241` · [GoFrugal](https://www.gofrugal.com/restaurant/accounting-software/) |
| U007 Location tags and outlet P&L | common | core | common | common | common | common | common | common | core | common | `08-079`, `08-197`, `08-236`, `08-241` · [GoFrugal](https://community.gofrugal.com/portal/en/kb/gofrugalretaileasyoncloud/sales-management/sales-bill/articles/sales-related-reports) |
| U008 GSTIN allocation under one PAN | common | core | core | common | core | common | common | common | common | common | `08-195`, `08-196`, `08-236`, `08-241` · [Section 25](https://cbic-gst.gov.in/pdf/CGST-Act-Updated-30092020.pdf#page=53) |
| U009 Group eliminations and consolidation | rare | common | rare | rare | rare | rare | rare | rare | rare | rare | `08-243`, `08-197`, `08-195`, `08-236`, `08-241` · [Finance groups](https://www.apqc.org/what-we-do/benchmarking/open-standards-benchmarking/measures/total-finance-function-cost-finance-0) |
| U010 Invoice or receipt numbering | core | core | core | core | core | core | core | core | core | core | `08-033`, `08-087`, `08-235` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| U011 Sales or fund classification | core | core | core | core | core | core | core | core | core | core | `08-032`, `08-178`, `08-235` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U012 Payment capture and allocation | core | core | core | core | core | core | core | core | core | core | `08-033`, `08-087`, `08-235` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| U013 Refund and credit adjustment | core | core | core | core | core | common | common | core | core | common | `08-085`, `08-162`, `08-235` · [Bizom](https://bizom.com/distributor-management-system/) |
| U014 Unallocated receipt resolution | core | core | core | core | core | core | core | core | core | core | `08-088`, `08-096`, `08-235` · [Practo Ray](https://help.practo.com/practo-ray/reports/reports-on-payment/) |
| U015 Receivable due dates and ageing | core | core | core | core | core | common | core | core | common | core | `08-073`, `08-083`, `08-235` · [Kotak agreement](https://www.kotak.bank.in/content/dam/Kotak/Customer-Service/Download-Forms/SME-Banking/Working-Capital-Finance/bba-wc-master-facility-agreement.pdf#page=48) |
| U016 Collection follow-up queue | core | core | core | core | core | common | core | core | common | core | `08-083`, `08-089`, `08-235` · [Bizom](https://bizom.com/distributor-management-system/) |
| U017 Counter tender reconciliation | rare | rare | rare | common | rare | common | rare | core | core | rare | `08-079`, `08-161`, `08-235` · [GoFrugal](https://community.gofrugal.com/portal/en/kb/gofrugalretaileasyoncloud/sales-management/sales-bill/articles/sales-related-reports) |
| U018 Advance receipt and application | core | core | common | core | core | common | common | core | common | core | `08-088`, `08-162`, `08-235` · [Practo Ray](https://help.practo.com/practo-ray/reports/reports-on-payment/) |
| U019 Write-off proposal and dispute hold | core | core | common | core | core | common | common | common | common | common | `08-085`, `08-165`, `08-235` · [Bizom](https://bizom.com/distributor-management-system/) |
| U020 Supplier invoice or expense capture | core | core | core | core | core | core | core | core | core | core | `08-034`, `08-082`, `08-239`, `08-245` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| U021 Duplicate payable detection | core | core | core | core | core | core | core | core | core | core | `08-034`, `08-085`, `08-239`, `08-245` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| U022 Cost and tax split | core | core | core | core | core | core | core | core | core | core | `08-032`, `08-103`, `08-239`, `08-245` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U023 Due list and payment approval | core | core | core | core | core | core | core | core | core | core | `08-034`, `08-082`, `08-239`, `08-245` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| U024 Disbursement and bill matching | core | core | core | core | core | core | core | core | core | core | `08-034`, `08-083`, `08-239`, `08-245` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| U025 Supplier statement tie-out | core | core | core | core | core | common | common | core | core | common | `08-085`, `08-221`, `08-239`, `08-245` · [Bizom](https://bizom.com/distributor-management-system/) |
| U026 PO, receipt and invoice matching | core | core | common | rare | core | common | rare | core | core | rare | `08-034`, `08-099`, `08-239`, `08-245` · [Microsoft](https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview) |
| U027 Vendor advance settlement | core | core | core | core | core | common | common | core | common | common | `08-099`, `08-165`, `08-239`, `08-245` · [ERPNext](https://docs.frappe.io/erpnext/subcontracting) |
| U028 Scheme and promotional claims | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | `08-084`, `08-222`, `08-239`, `08-245` · [Bizom](https://bizom.com/distributor-management-system/) |
| U029 Receipt capture and expense coding | core | core | core | core | core | core | core | core | core | core | `08-031`, `08-082`, `08-252` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U030 Employee claim and reimbursement | core | core | core | core | core | core | common | common | common | common | `08-032`, `08-203`, `08-252` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U031 Petty cash and float close | core | common | core | common | common | common | common | core | core | common | `08-100`, `08-163`, `08-252` · [Zenoti](https://answers.zenoti.com/help/v2/zenoti-mobile-app/view-salon-summary-report.html) |
| U032 Bank feed or statement file | core | core | core | core | core | core | core | core | core | core | `08-044`, `08-164`, `08-251` · [Consent rules](https://www.pib.gov.in/PressNoteDetails.aspx?ModuleId=3&NoteId=158599&lang=1&reg=5) |
| U033 Match deposits and withdrawals | core | core | core | core | core | core | core | core | core | core | `08-095`, `08-161`, `08-251` · [Razorpay](https://razorpay.com/docs/api/settlements/fetch-recon/) |
| U034 Bank charges and interest split | core | core | core | core | core | core | core | core | core | core | `08-173`, `08-174`, `08-251` · [Axis](https://www.axis.bank.in/docs/default-source/default-document-library/consolidated-faqs-list-for-msme-corner.pdf#page=8) |
| U035 Unmatched items and reconciliation signoff | core | core | core | core | core | core | core | core | core | core | `08-096`, `08-171`, `08-251` · [Razorpay](https://razorpay.com/docs/api/settlements/fetch-recon/) |
| U036 Available funds and upcoming dues | core | core | core | core | core | core | core | core | core | core | `08-032`, `08-049`, `08-251` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U037 Gateway UTR and payout bridge | common | common | common | core | common | common | common | common | common | common | `08-094`, `08-095`, `08-251` · [Razorpay](https://razorpay.com/docs/api/settlements/fetch-recon/) |
| U038 Card disputes and processor reserves | rare | rare | rare | core | rare | rare | rare | common | common | rare | `08-092`, `08-096`, `08-251` · [Shopify](https://help.shopify.com/en/manual/fulfillment/managing-orders/exporting-orders) |
| U039 Payroll accrual and clearing | core | core | core | core | core | core | common | core | core | common | `08-200`, `08-201`, `08-255`, `08-256` · [Challan guide](https://epfindia.gov.in/site_docs/PDFs/OnlineECR_PDFs/FAQs.pdf#page=1) |
| U040 Contribution liability and challan match | core | core | core | common | core | common | common | common | common | common | `08-200`, `08-201`, `08-255`, `08-256` · [Challan guide](https://epfindia.gov.in/site_docs/PDFs/OnlineECR_PDFs/FAQs.pdf#page=1) |
| U041 Tips, incentives and commission splits | rare | rare | rare | common | rare | rare | core | common | rare | common | `08-100`, `08-194`, `08-255`, `08-256` · [Zenoti](https://answers.zenoti.com/help/v2/zenoti-mobile-app/view-salon-summary-report.html) |
| U042 Capital versus expense review | core | core | core | core | core | core | core | core | core | core | `08-032`, `08-188`, `08-237`, `08-253`, `08-254` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U043 Asset register and depreciation schedules | core | core | core | core | core | core | common | core | core | common | `08-032`, `08-203`, `08-237`, `08-253`, `08-254` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U044 Disposal and gain or loss journal | common | core | core | common | common | common | common | common | core | common | `08-032`, `08-237`, `08-253`, `08-254` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U045 Tax applicability and dated rule selection | core | core | core | core | core | core | core | core | core | core | `08-006`, `08-204`, `08-208`, `08-242`, `08-249` · [Annual report](https://www.msme.gov.in/static/uploads/2026/05/1bfda06b460e72543530b40817573495.pdf?v=1790320973#page=38) |
| U046 Tax evidence register and reminders | core | core | core | core | core | core | core | core | core | core | `08-032`, `08-112`, `08-242`, `08-249` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U047 Output tax summary and adjustments | core | core | core | core | core | common | core | core | common | core | `08-080`, `08-103`, `08-242`, `08-249` · [GoFrugal](https://community.gofrugal.com/portal/en/kb/gofrugalretaileasyoncloud/sales-management/sales-bill/articles/sales-related-reports) |
| U048 Input tax reconciliation queue | core | core | core | core | core | common | core | core | common | core | `08-080`, `08-195`, `08-242`, `08-249` · [GoFrugal](https://community.gofrugal.com/portal/en/kb/gofrugalretaileasyoncloud/sales-management/sales-bill/articles/sales-related-reports) |
| U049 Withholding payable or receivable control | core | core | core | core | core | core | core | common | common | core | `08-032`, `08-166`, `08-242`, `08-249` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U050 Subledger to general ledger controls | core | core | core | core | core | core | core | core | core | core | `08-032`, `08-169`, `08-236`, `08-241` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U051 Accrual and prepayment review | core | core | core | core | core | core | common | core | core | common | `08-032`, `08-187`, `08-236`, `08-241` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U052 Trial balance validation | core | core | core | core | core | core | core | core | core | core | `08-031`, `08-032`, `08-236`, `08-241` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U053 Period lock and approved reopen | core | core | core | core | core | core | core | core | core | core | `08-031`, `08-032`, `08-236`, `08-241` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U054 Financial statements and comparatives | core | core | core | core | core | core | core | core | core | core | `08-032`, `08-236`, `08-241` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U055 Audit export and change log | core | core | core | core | core | core | core | core | core | core | `08-031`, `08-073`, `08-236`, `08-241` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U056 Weekly owner cash and exception view | core | core | core | core | core | core | core | core | core | core | `08-032`, `08-163`, `08-234` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U057 Revenue, cost and margin by dimension | core | core | core | core | core | common | core | core | core | core | `08-091`, `08-167`, `08-234` · [Amazon India](https://sell.amazon.in/fees-and-pricing) |
| U058 Budget and variance by responsibility | core | core | core | common | common | core | common | common | common | common | `08-032`, `08-084`, `08-234` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U059 Rolling cash forecast | core | core | core | core | core | core | common | core | core | core | `08-032`, `08-049`, `08-234` · [APQC](https://www.apqc.org/What-Is-Financial-Management) |
| U060 Scenario and funding sensitivity | common | core | common | common | core | common | common | common | common | common | `08-049`, `08-173`, `08-234` · [Stripe](https://stripe.com/resources/more/how-to-calculate-startup-runway) |
| U061 Cash credit or overdraft utilisation | core | common | common | common | core | common | common | core | core | common | `08-173`, `08-177`, `08-240` · [Axis](https://www.axis.bank.in/docs/default-source/default-document-library/consolidated-faqs-list-for-msme-corner.pdf#page=8) |
| U062 Stock and debtor statement for lender | common | common | rare | rare | core | rare | rare | core | common | rare | `08-072`, `08-073`, `08-240` · [Kotak agreement](https://www.kotak.bank.in/content/dam/Kotak/Customer-Service/Download-Forms/SME-Banking/Working-Capital-Finance/bba-wc-master-facility-agreement.pdf#page=48) |
| U063 Principal, interest and loan schedule | core | core | core | common | common | common | common | common | core | common | `08-174`, `08-240` · [Axis](https://www.axis.bank.in/docs/default-source/default-document-library/consolidated-faqs-list-for-msme-corner.pdf#page=8) |
| U064 Covenant and lender submission pack | core | core | core | common | core | common | common | common | common | common | `08-072`, `08-074`, `08-240` · [Kotak agreement](https://www.kotak.bank.in/content/dam/Kotak/Customer-Service/Download-Forms/SME-Banking/Working-Capital-Finance/bba-wc-master-facility-agreement.pdf#page=48) |
| U065 CGTMSE guarantee evidence | common | common | common | common | common | common | common | common | common | common | `08-041`, `08-122`, `08-240` · [Guarantee circular](https://www.cgtmse.in/Default/ViewFile/?id=1742382157365_Circular+No.+2502024-25+5cr+to+10+cr.pdf&path=Circular#page=1) |
| U066 Invoice discount or TReDS assignment | common | rare | common | rare | common | rare | rare | rare | rare | common | `08-035`, `08-039`, `08-240` · [Discounting directions](https://rbi.org.in/scripts/FS_Notification.aspx?Id=13526&Mode=0&fn=9) |
| U067 AA consent and GST loan file | common | common | common | common | common | common | common | common | common | common | `08-043`, `08-219`, `08-240` · [Portal sharing](https://www.pib.gov.in/PressReleaseIframePage.aspx?PRID=1990977&lang=2&reg=48) |
| U068 External cost of sales and stock value | core | common | common | rare | core | rare | rare | core | core | rare | `08-091`, `08-192` · [Amazon India](https://sell.amazon.in/fees-and-pricing) |
| U069 Batch, expiry and breakage credits | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | `08-221`, `08-222`, `08-192` · [Marg](https://tutorial.margcompusoft.com/tutorial/101988) |
| U070 WIP bridge and completion variance | core | core | rare | rare | rare | rare | rare | common | rare | common | `08-099`, `08-192` · [ERPNext](https://docs.frappe.io/erpnext/subcontracting) |
| U071 Yield, scrap and by-product allocation | rare | rare | rare | rare | rare | rare | rare | common | rare | rare | `08-192` · [ERPNext](https://docs.frappe.io/erpnext/stock-entry.html) |
| U072 Customer-owned material and job charges | common | rare | rare | rare | rare | rare | rare | common | rare | rare | `08-099`, `08-192` · [ERPNext](https://docs.frappe.io/erpnext/subcontracting) |
| U073 Franchise royalty base and settlement | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | `08-168`, `08-197` · [F&Bos](https://fandbos.com/restaurant-franchise-management-software) |
| U074 Folio to checkout deposit bridge | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | `08-161`, `08-162` · [Hotelogix](https://blog.hotelogix.com/important-reports-enterprise-hotel-businesses-hlxe/) |
| U075 Food aggregator order-to-net clearing | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | `08-171`, `08-172` · [UrbanPiper](https://www.urbanpiper.com/case-study/the-pizza-bakery-reconciliation-tool) |
| U076 Package redemption liability | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | `08-101` · [Zenoti](https://answers.zenoti.com/help/v2/zenoti-mobile-app/view-salon-summary-report.html) |
| U077 Patient or payer split and denial | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | `08-087`, `08-202` · [Practo Ray](https://help.practo.com/practo-ray/reports/reports-on-payment/) |
| U078 Student batch fee and concession | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | `08-089`, `08-090` · [Fedena](https://support.fedena.com/support/solutions/articles/211498-how-can-i-view-student-wise-fees-report-) |
| U079 Gold exchange purchase offset | rare | rare | rare | rare | rare | rare | rare | core | rare | rare | `08-105` · [Marg](https://care.margcompusoft.com/margerp/jewellery/158234/1/How-to-receive-old-gold) |
| U080 Nozzle shift cash and fleet balance | rare | rare | rare | rare | rare | rare | rare | rare | core | rare | `08-163` · [FuelOps](https://www.fuelops.org/) |
| U081 Time and cost recovery | common | common | rare | rare | rare | rare | common | rare | rare | core | `08-098`, `08-203` · [Zoho Books](https://www.zoho.com/in/books/help/projects/functions.html) |
| U082 Milestone billing and unbilled work | core | core | common | rare | common | rare | rare | rare | rare | core | `08-097`, `08-203` · [Zoho Books](https://www.zoho.com/in/books/help/projects/functions.html) |
| U083 Retention and mobilisation deductions | core | common | rare | rare | rare | rare | rare | rare | rare | rare | `08-203`, `08-088` · [ERPNext](https://docs.frappe.io/erpnext/project-costing) |
| U084 Separate project account movements | rare | core | rare | rare | rare | rare | rare | rare | rare | rare | `08-184` · [Project account guidance](https://www.mohua.gov.in/static/uploads/2025/12/542144159b61c980253a694f478d3a5d.pdf) |
| U085 Subscription obligations and revenue release | rare | rare | rare | rare | rare | rare | rare | rare | rare | common | `08-169`, `08-186` · [Chargebee](https://www.chargebee.com/docs/revrec/revrec-premium/revrec-premium-understanding-journal-entries) |
| U086 Marketplace deductions and COD | rare | rare | rare | rare | rare | rare | rare | common | rare | rare | `08-091`, `08-093` · [Amazon India](https://sell.amazon.in/fees-and-pricing) |
| U087 Recurring revenue cohort bridge | rare | rare | rare | rare | rare | rare | rare | rare | rare | common | `08-276`, `08-277`, `08-278`, `08-169` · [Stripe](https://stripe.com/resources/more/how-to-use-monthly-recurring-revenue-mrr-and-annual-recurring-revenue-arr-to-guide-growth) |
| U088 Foreign currency and realisation bridge | rare | rare | rare | common | core | rare | rare | common | rare | common | `08-113`, `08-115`, `08-244` · [Trade guidance](https://www.rbi.org.in/CommonPerson/english/Scripts/FAQs.aspx?Id=3961) |
| U089 Export declaration evidence and deadlines | rare | rare | rare | rare | core | rare | rare | rare | rare | common | `08-115`, `08-119`, `08-244` · [Trade guidance](https://www.rbi.org.in/CommonPerson/english/Scripts/FAQs.aspx?Id=3961) |
| U090 Import landed cost allocation | rare | rare | rare | rare | core | rare | rare | common | rare | rare | `08-113`, `08-244` · [Trade guidance](https://www.rbi.org.in/CommonPerson/english/Scripts/FAQs.aspx?Id=3961) |
| U091 Trip advances and proof of delivery | rare | rare | core | rare | common | rare | rare | rare | rare | rare | `08-166`, `08-167`, `08-244` · [FMS](https://www.fmsapp.in/) |
| U092 Ticket refund and airline adjustments | rare | rare | rare | core | rare | rare | rare | rare | rare | rare | `08-164`, `08-165`, `08-244` · [TRAACS](https://www.traacs.in/integrations/) |
| U093 Client funds versus commission | rare | rare | common | core | rare | rare | core | rare | rare | common | `08-193`, `08-194`, `08-244` · [ERPNext](https://docs.frappe.io/erpnext/sales-partner) |
| U094 Restricted fund and utilisation schedule | rare | rare | rare | rare | rare | core | rare | rare | rare | rare | `08-178`, `08-236`, `08-241` · [Donation guidance](https://www.incometax.gov.in/iec/foportal/help/all-topics/statutory-forms/popular-form/form10bd-10be-faq) |
| U095 Donation certificate and foreign receipt file | rare | rare | rare | rare | rare | core | rare | rare | rare | rare | `08-178`, `08-241` · [Donation guidance](https://www.incometax.gov.in/iec/foportal/help/all-topics/statutory-forms/popular-form/form10bd-10be-faq) |
| U096 Investor MIS, cash burn and runway | rare | rare | rare | rare | rare | rare | rare | rare | rare | common | `08-049`, `08-257` · [Stripe](https://stripe.com/resources/more/how-to-calculate-startup-runway) |
| U097 Financing round and cap table tie-out | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | `08-065`, `08-107`, `08-257` · [Investment direction](https://rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=11200) |
| U098 Option vesting and expense bridge | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | `08-108`, `08-217`, `08-257` · [EquityList](https://www.equitylist.co/blog-post/product-recap-q2-2025) |
| U099 FC-GPR, CN and FLA tracking | rare | common | rare | rare | common | rare | rare | rare | rare | rare | `08-109`, `08-110`, `08-111`, `08-112`, `08-257` · [Reporting rules](https://rbi.org.in/Scripts/BS_FemaNotifications.aspx?Id=11723) |
| U100 Development expenditure evidence | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | `08-188`, `08-216`, `08-257` · [Development guidance](https://resource.cdn.icai.org/60293asb49121.pdf) |
| U101 Startup deduction eligibility file | rare | rare | common | rare | rare | rare | rare | rare | rare | rare | `08-209`, `08-210`, `08-211`, `08-257` · [Amended §140](https://wm.incometaxindia.gov.in/w/section-140-91) |
| U102 Diligence evidence room | rare | common | rare | rare | common | rare | rare | rare | rare | rare | `08-107`, `08-073`, `08-257` · [EquityList](https://www.equitylist.co/blog-post/product-recap-q2-2025) |

</details>

## Accounting controls and handoffs

Start each import with the book, period, source identifier, revision, amount, currency and supporting record.
Apply the same duplicate and permission checks to manual entries and automated proposals.
Require approval for transfers, filings and reopening a closed period. These are proposed controls. (`08-241`, `08-252`, `08-256`, `08-257`, `08-124`, [Finance groups](https://www.apqc.org/what-we-do/benchmarking/open-standards-benchmarking/measures/total-finance-function-cost-finance-0))

### From source document to close

| Process and APQC group | Proposed sequence | Exception to flag | Evidence |
| --- | --- | --- | --- |
| Invoice to cash · 9.2 | Import or issue the bill, determine tax and due date, apply receipts and credits, pursue the balance | Summary and bill posted twice, unknown payer or refund without original | `08-235`, `08-033`, `08-087`, `08-089`, `08-248` · [Finance groups](https://www.apqc.org/what-we-do/benchmarking/open-standards-benchmarking/measures/total-finance-function-cost-finance-0) |
| Procurement · 9.6 | Match order, receipt and bill. Resolve differences, approve payment and reconcile bank results. | Duplicate bill, disputed acceptance or missing credit | `08-239`, `08-034`, `08-085`, `08-221`, `08-263` · [Finance groups](https://www.apqc.org/what-we-do/benchmarking/open-standards-benchmarking/measures/total-finance-function-cost-finance-0) |
| Expense · 9.6, 9.8 | Capture receipt, code person and project, approve reimbursement and match transfer | Same cost on a card and a personal claim | `08-252`, `08-239`, `08-241` · [Zoho Expense](https://www.zoho.com/in/expense/help/approvals/overview/) |
| Bank · 9.7 | Match deposits to one or more receipts. Separate charges and sign off a zero difference. | Reused reference, partial refund or unsettled batch | `08-251`, `08-240`, `08-095`, `08-096` · [Zoho Books](https://www.zoho.com/in/books/help/banking/reconciliation.html) |
| Payroll · 9.5 | Import an approved run, split deductions and net payable, then match the bank and contributions | A payroll journal treated as a completed transfer | `08-255`, `08-256`, `08-238`, `08-200`, `08-201` · [Frappe HR](https://docs.frappe.io/hr/how-to-process-payroll-in-frappehr) |
| Assets · 9.4, 9.3 | Reconcile opening value, additions, depreciation, adjustments and closing value. Record sale or scrap. | Depreciation after disposal | `08-253`, `08-254`, `08-237`, `08-236` · [ERPNext](https://docs.frappe.io/erpnext/asset-reports) |
| Tax · 9.9 | Select registration and period, classify output adjustments and reconcile input credits | Missing supplier item or duplicated reversal | `08-242`, `08-195`, `08-248`, `08-249`, `08-250` · [Finance groups](https://www.apqc.org/what-we-do/benchmarking/open-standards-benchmarking/measures/total-finance-function-cost-finance-0) |
| Period close · 9.3, 9.10 | Balance receivables, payables, tax and other subledgers. Accrue, defer, eliminate and lock. | Late documents or unequal intercompany entries | `08-236`, `08-243`, `08-169` · [Finance groups](https://www.apqc.org/what-we-do/benchmarking/open-standards-benchmarking/measures/total-finance-function-cost-finance-0) |
| Reporting · 9.1, 9.3 | Compare balance sheet, profit and loss and cash flow with prior periods by location | Pass-through money counted as sales | `08-234`, `08-236`, `08-091`, `08-197` · [Finance groups](https://www.apqc.org/what-we-do/benchmarking/open-standards-benchmarking/measures/total-finance-function-cost-finance-0) |
| Forecast · 9.1 | Version the sales, cost and collection assumptions. Reforecast using actual receipts. | Booked revenue treated as available cash | `08-234`, `08-049`, `08-169` · [Finance groups](https://www.apqc.org/what-we-do/benchmarking/open-standards-benchmarking/measures/total-finance-function-cost-finance-0) |
| Treasury · 9.7, 9.11 | List facilities and currencies. Match drawdowns, fees, interest and maturities. | Twice-financed invoice or missing remittance evidence | `08-240`, `08-244`, `08-037`, `08-113`, `08-173` · [Finance groups](https://www.apqc.org/what-we-do/benchmarking/open-standards-benchmarking/measures/total-finance-function-cost-finance-0) |
| Audit · 9.8 | Freeze balances and evidence, limit access and preserve signed versions | A replacement document changes an issued schedule | `08-241`, `08-257` · [Finance groups](https://www.apqc.org/what-we-do/benchmarking/open-standards-benchmarking/measures/total-finance-function-cost-finance-0) |
| Investor reporting · 9.1, 9.3 | Tie ownership changes to journals, reconcile investor metrics and publish a dated pack | Financing receipts included in customer collections | `08-107`, `08-049`, `08-257`, `08-258` · [EquityList](https://www.equitylist.co/blog-post/product-recap-q2-2025) |
| Lender reporting · 9.7, 9.8 | Freeze stock and debtor values. Apply contract exclusions and retain the submission. | Ineligible debts included in drawing power | `08-072`, `08-073`, `08-074`, `08-075`, `08-240`, `08-241` · [Kotak agreement](https://www.kotak.bank.in/content/dam/Kotak/Customer-Service/Download-Forms/SME-Banking/Working-Capital-Finance/bba-wc-master-facility-agreement.pdf#page=48) |

### Tax and payroll evidence

| Control | What to reconcile | Evidence |
| --- | --- | --- |
| Outward supplies | Use GST return GSTR-1 table 9B for registered credit and debit notes. Keep the original invoice reference. | `08-248` · [Return guide](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm) |
| Input credit | Compare the GSTR-2B statement with the books before carrying reviewed credit to the relevant GSTR-3B return sections. | `08-249`, `08-250` · [Credit guide](https://tutorial.gst.gov.in/userguide/returns/FAQ_gstr2b.htm) |
| Payroll payable | Frappe HR accrues salary against payroll payable and separates deductions. Its bank posting does not send money to employees. | `08-255`, `08-256` · [Frappe HR](https://docs.frappe.io/hr/how-to-process-payroll-in-frappehr) |
| Provident fund | The Employees’ Provident Fund Organisation (EPFO) discusses the Electronic Challan cum Return (ECR) in its frequently asked questions (FAQ). The EPFO FAQ links challan data to the uploaded ECR. Under the revamped process upload, validate and approve, generate the challan, then pay. | `08-200` · [Challan guide](https://epfindia.gov.in/site_docs/PDFs/OnlineECR_PDFs/FAQs.pdf#page=1) |
| Employee insurance | The Employees’ State Insurance Corporation describes monthly employer and employee contributions based on wages. Reconcile the two components separately. | `08-201` · [Contributions](https://www.esic.gov.in/attachments/files/faq.pdf#page=7) |

## Sector rules and reconciliation examples

### Property, construction and project work

| Trigger | Rule or source example | Finance control to test | Evidence |
| --- | --- | --- | --- |
| Covered real estate promoter | Under RERA §4(2)(l)(D), deposit 70% of amounts realised from allottees in a separate scheduled-bank account for that project's construction and land costs. | Match allottee receipts to deposits for that project. Keep release evidence for review. | `08-184` · [Project account guidance](https://www.mohua.gov.in/static/uploads/2025/12/542144159b61c980253a694f478d3a5d.pdf) |
| Contract work | Zoho Books offers fixed project cost and staff-hour billing. ERPNext separates billing from costing. | Match certified work to bills, advance recovery and retention schedules. | `08-097`, `08-098`, `08-203` · [Zoho Books](https://www.zoho.com/in/books/help/projects/functions.html) |
| Subcontract work | ERPNext illustrates a supplier processing materials supplied by the buyer. | Separate outside processing fees from the value of customer materials. | `08-099` · [ERPNext](https://docs.frappe.io/erpnext/subcontracting) |
| Manufacturing | ERPNext permits multiple consumption entries against one work order. | Reconcile imported values to completion and work in progress before posting variances. | `08-192` · [ERPNext](https://docs.frappe.io/erpnext/stock-entry.html) |

### Hospitality and food businesses

Section 2.1 of the food licensing regulations requires registration or a licence for food business operators. (`08-106`, [Food regulations](https://fssai.gov.in/docs/food-law/regulations/Comp_Licensing_Registration_Version_III_04_12_2026.pdf#page=3))
The revised turnover order applies from **1 April 2026**.
Check the food operation wherever it occurs, including a hotel, retailer or manufacturer. (`08-204`, `08-106`, [Turnover order](https://www.fssai.gov.in/docs/whatsnew/advisories-orders/69b4054bb6cd6Order%20dated%2013thMarch2026_Revised%20Turnover%20threshold.pdf#page=1))

| Turnover under the order | Route | Boundary test | Evidence |
| --- | --- | --- | --- |
| Up to ₹1.5 crore | Registration | ₹1.5 crore belongs here | `08-205`, `08-204` · [Turnover order](https://www.fssai.gov.in/docs/whatsnew/advisories-orders/69b4054bb6cd6Order%20dated%2013thMarch2026_Revised%20Turnover%20threshold.pdf#page=1) |
| Above ₹1.5 crore and up to ₹50 crore | State licence | ₹50 crore belongs here | `08-206`, `08-204` · [Turnover order](https://www.fssai.gov.in/docs/whatsnew/advisories-orders/69b4054bb6cd6Order%20dated%2013thMarch2026_Revised%20Turnover%20threshold.pdf#page=1) |
| Above ₹50 crore | Central licence | Trigger only above the upper state limit | `08-207`, `08-204` · [Turnover order](https://www.fssai.gov.in/docs/whatsnew/advisories-orders/69b4054bb6cd6Order%20dated%2013thMarch2026_Revised%20Turnover%20threshold.pdf#page=1) |

| Source | Financial distinction | Proposed check | Evidence |
| --- | --- | --- | --- |
| Hotelogix | The cashier report separates payment types by shift and offers Settlement, Advance and Refunds. | Apply a prior deposit to the folio without counting another receipt. | `08-161`, `08-162` · [Hotelogix](https://blog.hotelogix.com/important-reports-enterprise-hotel-businesses-hlxe/) |
| GoFrugal | Restaurant sales can sync to accounts. Cost reporting includes suppliers and overhead. | Match the source batch to posted sales and compare food cost by outlet. | `08-081`, `08-082` · [GoFrugal](https://www.gofrugal.com/restaurant/accounting-software/) |
| Petpooja | Payment options include Unified Payments Interface (UPI) and wallets. | Split clearing from cash before closing the till. | `08-086` · [Petpooja](https://blog.petpooja.com/operations-workflows/petpooja-add-ons-to-improve-your-customer-service/) |
| UrbanPiper | The Pizza Bakery reconciles Swiggy and Zomato and receives weekly payouts in this case. | Match orders, cancellations, fees and withheld amounts to each payout. Set frequency by contract. | `08-171`, `08-172` · [UrbanPiper](https://www.urbanpiper.com/case-study/the-pizza-bakery-reconciliation-tool) |

### Pharmacy, clinics and diagnostics

| Source or trigger | Evidence | Accounting boundary | Evidence |
| --- | --- | --- | --- |
| Schedule H1 supply | Make a separate register entry at supply and preserve the records for three years under the cited rules compilation. | Keep a link to that register. Leave the patient record upstream. | `08-198`, `08-199` · [Drug rules](https://cdsco.gov.in/opencms/resources/UploadCDSCOWeb/2022/drug_rules/Drugs%20Rules%201945_2024%2009.09.2024.pdf#page=44) |
| Marg | Breakage or expiry can be adjusted in the bill or through a credit note. | Apply the recovery once and link it to the original claim. | `08-221` · [Marg](https://tutorial.margcompusoft.com/tutorial/101988) |
| GoFrugal pharma wholesale | The product describes supplier recoveries for expired products and schemes. | Age the claim independently of the customer invoice. | `08-222` · [GoFrugal](https://gofrugal.com/distribution/wholesale-pharma-software.html) |
| Practo Ray | The report relates receipt number, invoice number and amount paid. It also shows unsettled advances. | Use a private account key to apply the receipt or retain the advance. | `08-087`, `08-088` · [Practo Ray](https://help.practo.com/practo-ray/reports/reports-on-payment/) |
| Bahmni and Odoo | Billing includes discount, credit and tax heads and allows batch choice. | Bring in the financial split and batch reference where needed. | `08-102`, `08-103`, `08-104` · [Bahmni](https://bahmni.atlassian.net/wiki/spaces/BAH/pages/13107215/Features) |
| CrelioHealth | The insurance billing example comes from its United States product material. | Test payer splits and denied amounts separately before any local use. | `08-202` · [CrelioHealth](https://creliohealth.com/us/lims/laboratory-data/lab-data-management) |

### Education, prepaid services and charitable funds

| Example | Evidence | Accounting boundary | Evidence |
| --- | --- | --- | --- |
| School or coaching centre | Fedena reports student fees paid and due across batches and includes transport fees. | Separate tuition, transport, concessions and refunds. Retain a financial reference per student. | `08-089`, `08-090` · [Fedena](https://support.fedena.com/support/solutions/articles/211498-how-can-i-view-student-wise-fees-report-) |
| Salon or gym scenario | Zenoti’s salon close includes collections, tips and register closures. Redemptions include gift cards, packages and memberships. | Reconcile an unused service balance. A gym is a proposed extension of the salon example. | `08-100`, `08-101` · [Zenoti](https://answers.zenoti.com/help/v2/zenoti-mobile-app/view-salon-summary-report.html) |
| Advance for a future service | Indian Accounting Standard (Ind AS) 115 paragraph 106 describes the obligation to transfer goods or services. | Review the remaining obligation before treating the receipt as earned. | `08-187` · [Revenue standard](https://resource.cdn.icai.org/94042indas2025-26-115.pdf) |
| Charity or trust | The older §80G(5)(viii) guidance describes Form 10BD as a statement of donations received. | Keep donation evidence, fund restrictions and utilisation by purpose. Confirm the applicable form before filing. | `08-178`, `08-236`, `08-241` · [Donation guidance](https://www.incometax.gov.in/iec/foportal/help/all-topics/statutory-forms/popular-form/form10bd-10be-faq) |

### Trade, commissions and settlement differences

| Example | Evidence | Accounting boundary | Evidence |
| --- | --- | --- | --- |
| Retail chain | GoFrugal describes monthly sales by till. Separately, its daily sales report compares branches. | Use the report period and till when matching an outlet close. | `08-079` · [GoFrugal](https://community.gofrugal.com/portal/en/kb/gofrugalretaileasyoncloud/sales-management/sales-bill/articles/sales-related-reports) |
| Franchise | GoFrugal distinguishes owned and franchise outlets. F&Bos reports franchisee sales and leaves royalties to the user. | Apply the signed royalty terms to the agreed base. | `08-197`, `08-168` · [GoFrugal](https://cdn.gofrugal.com/retail-chain-features.html) |
| Distribution | Bizom records collections, schemes, outlet exceptions, returns, claims and credit notes. | Trace each deduction to a claim and close it against the credit. | `08-083`, `08-084`, `08-085` · [Bizom](https://bizom.com/distributor-management-system/) |
| Jewellery | The Bureau of Indian Standards directs applications for registration for hallmarked gold and silver to the National Single Window System. | Keep the application and certificate references. | `08-121` · [Jeweller registration](https://www.bis.gov.in/hallmarking-jewellers/?lang=en) |
| Old gold | Marg allows an old gold purchase at billing. | Match a separate purchase voucher to the net amount collected. | `08-105` · [Marg](https://care.margcompusoft.com/margerp/jewellery/158234/1/How-to-receive-old-gold) |
| Fuel | FuelOps displays cash differences, tank stock and credit dues by shift. | Post approved financial differences and keep fleet balances apart from tender totals. | `08-163` · [FuelOps](https://www.fuelops.org/) |
| Freight | FMS links lorry receipts, delivery proof and payments and shows trip costs. | Track delivered but unbilled trips and outstanding driver advances. | `08-166`, `08-167` · [FMS](https://www.fmsapp.in/) |
| Travel | TRAACS integrates reservations, settlement and bank feeds and supports airline debit memos and refund authorisations. | Match each adjustment to the ticket and separate earned fees from client funds. | `08-164`, `08-165` · [TRAACS](https://www.traacs.in/integrations/) |
| Agents | ERPNext uses a commission rate and eligible sales base. Partner commissions can use a supplier payable. | Separate commission receivable, pass-through funds and partner payouts. | `08-193`, `08-194` · [ERPNext](https://docs.frappe.io/erpnext/sales-partner) |

### Online orders and bank deposits

| Input | What the source supplies | Acceptance test | Evidence |
| --- | --- | --- | --- |
| Shopify order export | `Financial Status` distinguishes paid, authorised and refunded orders. `Paid at` records capture. | An authorisation alone must not create a receipt. | `08-092`, `08-093` · [Shopify](https://help.shopify.com/en/manual/fulfillment/managing-orders/exporting-orders) |
| Shopify references | `Payment Reference` is deprecated. `Payment References` can include failed attempts, captures and refunds. | Use `Refunded Amount` as a control. Posting once per reference would overstate receipts. | `08-279`, `08-280`, `08-281` · [Shopify](https://help.shopify.com/en/manual/fulfillment/managing-orders/exporting-orders) |
| Amazon India | The illustration separates referral, closing, weight handling and other applicable fees from product cost. | Calculate contribution after costs separately from the bank deposit. | `08-091` · [Amazon India](https://sell.amazon.in/fees-and-pricing) |
| Razorpay reconciliation | `/v1/settlements/recon/combined` takes year, month and day. The response includes `settlement_id`. | `settlement_utr`, the bank reference, can be null. Keep the item unresolved until matched. | `08-094`, `08-124`, `08-095`, `08-096` · [Razorpay](https://razorpay.com/docs/api/settlements/fetch-recon/) |
| Razorpay example | Raw amount 100000 less fee 2900 equals credit 97100. The currency code is MYR. | Preserve currency and source precision. This sample supplies no Indian fee rate. | `08-283`, `08-284`, `08-282`, `08-285` · [Razorpay](https://razorpay.com/docs/api/settlements/fetch-recon/) |

## Supplier payments and credit

### Establish the due date

For covered micro and small enterprise (MSE) supplies use the Micro, Small and Medium Enterprises Development (MSMED) Act.
Capture delivery or service, written objections, resolution, payment terms and actual settlement separately. (`08-259`, `08-260`, `08-261`, `08-262`, `08-263`, `08-264`, [Statute](https://indiacode.gov.in/server/api/core/bitstreams/0a6e666f-ea51-4b64-b92c-74fae64c80b7/content#page=13))

| Step | Rule | Data to keep | Evidence |
| --- | --- | --- | --- |
| §2(b), objections | Check written objections within 15 days of delivery or service. | Delivery or service evidence and dated objection | `08-260` · [Statute](https://indiacode.gov.in/server/api/core/bitstreams/0a6e666f-ea51-4b64-b92c-74fae64c80b7/content#page=13) |
| §2(b), acceptance | A timely written objection moves acceptance to the day the supplier removes it. | Resolution evidence and acceptance date | `08-261` · [Statute](https://indiacode.gov.in/server/api/core/bitstreams/0a6e666f-ea51-4b64-b92c-74fae64c80b7/content#page=13) |
| §2(b), appointed day | Take the day immediately following expiry of 15 days from acceptance or deemed acceptance. | Acceptance basis and appointed day | `08-259` · [Statute](https://indiacode.gov.in/server/api/core/bitstreams/0a6e666f-ea51-4b64-b92c-74fae64c80b7/content#page=13) |
| §15, no agreement | Pay before the appointed day. | Due date and payment evidence | `08-262` · [Statute](https://indiacode.gov.in/server/api/core/bitstreams/0a6e666f-ea51-4b64-b92c-74fae64c80b7/content#page=13) |
| §15, written period | The agreed period cannot exceed 45 days from acceptance or deemed acceptance. | Written terms and exception if over the cap | `08-263` · [Statute](https://indiacode.gov.in/server/api/core/bitstreams/0a6e666f-ea51-4b64-b92c-74fae64c80b7/content#page=13) |
| §16, interest start | Start on the appointed day or the day immediately after the agreed date, as applicable. | Separate due and interest dates | `08-264` · [Statute](https://indiacode.gov.in/server/api/core/bitstreams/0a6e666f-ea51-4b64-b92c-74fae64c80b7/content#page=13) |
| Ministry illustration | The 45-day example uses compound interest with monthly rests at three times the Reserve Bank of India (RBI) bank rate. | Preserve the rate history and calculation basis | `08-245`, `08-246`, `08-247` · [Payment illustration](https://www.pib.gov.in/PressReleasePage.aspx?PRID=1906358&lang=2&reg=3) |
| Annual accounts | Under MSMED §22, buyers required to have annual accounts audited must separately disclose unpaid principal and associated interest due to covered suppliers at accounting year-end. | Separate principal and interest schedules | `08-265` · [Statute](https://indiacode.gov.in/server/api/core/bitstreams/0a6e666f-ea51-4b64-b92c-74fae64c80b7/content#page=13) |
| Fresh delayed-payment disputes | The ministry directs fresh cases to the micro, small and medium enterprise (MSME) online dispute resolution portal from 15 October 2025. | Case and submission references | `08-275` · [Ministry statement](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2352404&lang=1&reg=3) |

### Financing an invoice

RBI guidance covers factoring and reverse factoring on TReDS. (`08-040`, [Factoring guide](https://www.rbi.org.in/commonman/english/scripts/FAQs.aspx?Id=3138))
The 2026 directions took effect immediately on 23 June 2026. (`08-035`, [Discounting directions](https://rbi.org.in/scripts/FS_Notification.aspx?Id=13526&Mode=0&fn=9))

| Stage | Evidence or obligation | Finance control | Evidence |
| --- | --- | --- | --- |
| Before financing | The seller undertaking addresses prior financing of the underlying supply. | Block a second assignment of the same invoice. | `08-037` · [Discounting directions](https://rbi.org.in/scripts/FS_Notification.aspx?Id=13526&Mode=0&fn=9) |
| Acceptance | The counterparty accepts the factoring unit. Acceptance makes the buyer’s due-date obligation unconditional. | Record acceptance separately from invoice issuance. | `08-076`, `08-036` · [Factoring guide](https://www.rbi.org.in/commonman/english/scripts/FAQs.aspx?Id=3138) |
| Bidding | Multiple financiers can bid. | Preserve the selected terms. | `08-038` · [Discounting directions](https://rbi.org.in/scripts/FS_Notification.aspx?Id=13526&Mode=0&fn=9) |
| Funding | The financier pays the seller. Paragraph 20 provides for discounting without recourse to the seller. | Link discount, proceeds and assignment to the open bill. | `08-077`, `08-039` · [Factoring guide](https://www.rbi.org.in/commonman/english/scripts/FAQs.aspx?Id=3138) |
| Maturity | The buyer pays the financier on the due date. | Clear against the assigned liability and retain proof. | `08-078` · [Factoring guide](https://www.rbi.org.in/commonman/english/scripts/FAQs.aspx?Id=3138) |

The commencement statement covers amendment sections 7 and 13 from **15 October 2026**.
Those provisions insert §§15A and 22A. (`08-266`, `08-267`, `08-269`, [Ministry statement](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2352404&lang=1&reg=3))

| Provision | Scope | Evidence to retain | Evidence |
| --- | --- | --- | --- |
| §15A(1) | Central Public Sector Enterprises must route settlement of MSME procurement invoices through authorised TReDS in the prescribed manner. | Route, invoice and settlement reference | `08-268`, `08-267` · [Statute](https://indiacode.gov.in/server/api/core/bitstreams/0a6e666f-ea51-4b64-b92c-74fae64c80b7/content#page=13) |
| §22A(1) | Central Public Sector Enterprises and covered notified entities must report MSME invoices routed and settled as prescribed. | Applicable notification, totals and disclosure copy | `08-270`, `08-269` · [Amendment](https://msme.gov.in/static/uploads/2026/09/96a576af2b06519ec2f248c310fcfdfb.pdf) |

### Loan terms, collateral and guarantees

| Decision | Source condition | What to record | Evidence |
| --- | --- | --- | --- |
| Secured term loan | Axis illustrates monthly instalments including principal and interest. | Separate principal, interest, charges and actual debit. | `08-174` · [Axis](https://www.axis.bank.in/docs/default-source/default-document-library/consolidated-faqs-list-for-msme-corner.pdf#page=8) |
| Cash credit or overdraft | Axis charges interest on the amount used in its example. | Store the limit, permitted drawing power, utilisation and value date separately. | `08-173` · [Axis](https://www.axis.bank.in/docs/default-source/default-document-library/consolidated-faqs-list-for-msme-corner.pdf#page=8) |
| Returns-based lending | Axis describes using GST returns. HDFC advertises up to ₹2 crore on its collateral-free GST overdraft page. | Treat the amount as a product example and record the actual sanction. | `08-219`, `08-220` · [Axis](https://axis.bank.in/business-banking/small-business-banking/working-capital-loans/gst-based-overdraft) |
| Consent | Notification 33/2023-CT concerns taxpayer consent to portal sharing with an Account Aggregator. Transfer between financial institutions depends on instruction and consent. | Record lender, purpose, period, revocation and source registration. | `08-043`, `08-044` · [Portal sharing](https://www.pib.gov.in/PressReleaseIframePage.aspx?PRID=1990977&lang=2&reg=48) |
| MSE collateral | For loans sanctioned or renewed from 1 April 2026, covered banks generally must refrain from taking collateral up to ₹20 lakh. | Check sanction or renewal date and lender scope. | `08-271`, `08-272` · [Lending direction](https://rbi.org.in/Scripts/NotificationUser.aspx?Id=13290&Mode=0) |
| Discretionary waiver | A bank may extend the limit to ₹25 lakh based on track record, financial position and internal policy. Voluntarily pledged gold and silver have a carve-out. | Store the bank decision and voluntary pledge separately. | `08-273`, `08-274` · [Lending direction](https://rbi.org.in/Scripts/NotificationUser.aspx?Id=13290&Mode=0) |
| CGTMSE bank guarantee scheme CGS-I | The coverage ceiling rose from ₹5 crore to ₹10 crore for approvals from 1 April 2025, including covered working capital enhancements. | Keep the approval, covered exposure and fee. Verify actual cover. | `08-041`, `08-042` · [Guarantee circular](https://www.cgtmse.in/Default/ViewFile/?id=1742382157365_Circular+No.+2502024-25+5cr+to+10+cr.pdf&path=Circular#page=1) |
| Eligible facility definition | CGS-I includes term loans and fund-based and non-fund-based working capital. | Record the facility type separately from the guarantee. | `08-122`, `08-123` · [Guarantee scheme](https://cgtmse.in/Default/ViewFile/?id=1743176302611_CGTMSE+-+Scheme+Document+CGS+I_updated+as+on+Apr+1+2025.pdf&path=Page#page=4) |

### Lender reporting

| Contract or direction | Requirement or example | Submission test | Evidence |
| --- | --- | --- | --- |
| Kotak §3.4 | Monthly stock statement within 7 days from the respective contractual due dates | Use the agreement’s due dates and a signed location valuation. | `08-072` · [Kotak agreement](https://www.kotak.bank.in/content/dam/Kotak/Customer-Service/Download-Forms/SME-Banking/Working-Capital-Finance/bba-wc-master-facility-agreement.pdf#page=48) |
| Kotak §3.4(e) | Exclude outstanding letter of credit bills covering goods from stock for drawing power. | Show gross values and exclusions separately. | `08-074` · [Kotak agreement](https://www.kotak.bank.in/content/dam/Kotak/Customer-Service/Download-Forms/SME-Banking/Working-Capital-Finance/bba-wc-master-facility-agreement.pdf#page=48) |
| Kotak receivables and §3.5 | Report debtor, amount and age. Provide monthly book debt statements and exclude debts older than the specified period. | Apply the facility’s actual tenor. Preserve the submitted file. | `08-073`, `08-075` · [Kotak agreement](https://www.kotak.bank.in/content/dam/Kotak/Customer-Service/Download-Forms/SME-Banking/Working-Capital-Finance/bba-wc-master-facility-agreement.pdf#page=48) |
| RBI commercial bank directions | From 1 April 2027 the directions introduce expected credit loss staging. Cash credit is bounded by sanctioned limit and permitted drawing power. | Keep this as a future bank-side change. Review lender templates before changing borrower reports. | `08-175`, `08-176`, `08-177` · [Bank directions](https://rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=13400) |

## Exports and foreign investment

### Service export declarations

Keep the transaction start date, invoice date, each inward remittance and receipt date independently.
Use the RBI guidance to decide which Export Declaration Form (EDF) review applies. (`08-113`, `08-114`, `08-115`, `08-117`, `08-118`, `08-119`, [Trade guidance](https://www.rbi.org.in/CommonPerson/english/Scripts/FAQs.aspx?Id=3961))

| Decision | Rule in the trade guidance | Review action | Evidence |
| --- | --- | --- | --- |
| Transition | The framework took effect on 1 October 2026. Transactions already under way remain under the earlier framework. | Identify the initiation date before choosing a rule. | `08-113`, `08-114` · [Trade guidance](https://www.rbi.org.in/CommonPerson/english/Scripts/FAQs.aspx?Id=3961) |
| Q4, threshold | For persons other than resident individuals, screen each inward service remittance exceeding ₹10 lakh equivalent. | Test each remittance separately. Preserve evidence for split receipts. | `08-115` · [Trade guidance](https://www.rbi.org.in/CommonPerson/english/Scripts/FAQs.aspx?Id=3961) |
| Q6, software | The earlier software export form SOFTEX was discontinued from 1 October 2026. | Check the transaction’s transition status. | `08-116`, `08-113`, `08-114` · [Trade guidance](https://www.rbi.org.in/CommonPerson/english/Scripts/FAQs.aspx?Id=3961) |
| Q7, covered software | Submit the EDF within 30 days from the end of the month in which the invoice was raised. | Track invoice month end independently of collection. | `08-117` · [Trade guidance](https://www.rbi.org.in/CommonPerson/english/Scripts/FAQs.aspx?Id=3961) |
| Q7, other covered services | The alternative to 30 days from invoice month end is on or before the date of receipt of payment. | Preserve both dates and the applicable basis. | `08-118` · [Trade guidance](https://www.rbi.org.in/CommonPerson/english/Scripts/FAQs.aspx?Id=3961) |
| Q9, advances | For service export advances including software, Q9 requires EDF submission within 30 days after the end of the month the service invoice was raised. | Link the advance to the later service invoice. | `08-119` · [Trade guidance](https://www.rbi.org.in/CommonPerson/english/Scripts/FAQs.aspx?Id=3961) |

For an exporter or importer, match the invoice, shipping or entry evidence and bank advice before allocating partial receipts or landed costs.
Refer extensions and unclear timing to the authorised dealer. (`08-113`, `08-114`, `08-115`, `08-119`, `08-244`, [Trade guidance](https://www.rbi.org.in/CommonPerson/english/Scripts/FAQs.aspx?Id=3961))

### Instruments and valuation

| Decision | Evidence | Proposed control | Evidence |
| --- | --- | --- | --- |
| Startup convertible note | Under RBI §2.5 the receipt is initially debt, with a holder repayment option or conversion to equity within ten years of issue. | Keep original principal, issue date, repayments and conversion history. | `08-063`, `08-064` · [Investment direction](https://rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=11200) |
| Nonresident tranche | Under §6.14.1 the permitted startup note route requires at least ₹25 lakh in a single tranche, subject to investor exclusions. | Check investor status and each tranche independently. | `08-120` · [Investment direction](https://rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=11200) |
| Preference shares | RBI §§4.7 and 4.7.1 address fully paid, fully and mandatorily convertible preference shares and upfront conversion pricing. | Capture the price or formula at issue and retain the signed terms. | `08-065`, `08-066` · [Investment direction](https://rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=11200) |
| Unlisted pricing | The provision uses a certified arm’s-length valuation with an internationally accepted methodology. | Keep the valuation method and signatory with the instrument. | `08-067` · [Investment direction](https://rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=11200) |
| Certificate age | Under §8.11 the certificate must be no more than 90 days old at investment, subject to the Securities and Exchange Board of India pricing exception. | Compare the investment and certificate dates and store the exception basis. | `08-068`, `08-069` · [Investment direction](https://rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=11200) |
| Ownership scenarios | Y Combinator relates the post-money valuation cap for a simple agreement for future equity (SAFE) to money raised and ownership sold. | Model dilution separately from legal and accounting classification. | `08-048` · [Y Combinator](https://www.ycombinator.com/safe) |
| Instrument register | EquityList describes compulsorily convertible debentures alongside notes and SAFEs. | Reconcile each instrument to bank and approval evidence. Avoid counting conversion as new cash. | `08-107` · [EquityList](https://www.equitylist.co/blog-post/product-recap-q2-2025) |

### Event and annual reporting

| Event | Filer and timing | Record to retain | Evidence |
| --- | --- | --- | --- |
| Equity issue qualifying as foreign direct investment | An Indian company issuing equity to a nonresident reports the issue on Form FC-GPR within 30 days of issue. | Issue date and acknowledgement | `08-109` · [Reporting rules](https://rbi.org.in/Scripts/BS_FemaNotifications.aspx?Id=11723) |
| Startup note issue | An Indian startup issuing convertible notes to a nonresident files Form CN, the convertible note report, within 30 days of issue. | Issue event and residency | `08-110` · [Reporting rules](https://rbi.org.in/Scripts/BS_FemaNotifications.aspx?Id=11723) |
| Covered cross-border note transfer | The resident transferor or transferee files Form CN within 30 days of transfer. | Transfer date and resident party | `08-111` · [Reporting rules](https://rbi.org.in/Scripts/BS_FemaNotifications.aspx?Id=11723) |
| Annual foreign liabilities and assets (FLA) return | Check the relevant foreign investment balances and entity scope. Covered companies and limited liability partnerships (LLPs) file by 15 July each year. | Year-end foreign ownership, asset and liability balances | `08-112`, `08-045`, `08-070` · [Reporting rules](https://rbi.org.in/Scripts/BS_FemaNotifications.aspx?Id=11723) |
| Audit pending | Use available provisional or unaudited statements by the due date. | Provisional figures and original filing receipt | `08-046` · [Investment return](https://rbi.org.in/scripts/FAQDisplay.aspx?Id=95) |
| Revision portal (FLAIR) | If audited figures require revision of the provisional FLA return, seek permission through FLAIR and file the revision after approval. | Permission, revised filing and receipt | `08-047` · [Investment return](https://rbi.org.in/scripts/FAQDisplay.aspx?Id=95) |
| No change after audit | The guidance also requires revision after approval irrespective of variation after provisional filing. | Retain the comparison even if differences are zero. | `08-071` · [Investment return](https://rbi.org.in/scripts/FAQDisplay.aspx?Id=95) |

## Startup and accounting policy reviews

### Deduction under §140

The Income-tax Act, 2025 commenced on 1 April 2026. (`08-208`, [Commencement](https://www.pib.gov.in/PressReleaseIframePage.aspx?PRID=2248005&reg=48&lang=2))
Use the amended section for the turnover test and preserve evidence of the year being reviewed. (`08-210`, `08-211`, [Amended §140](https://wm.incometaxindia.gov.in/w/section-140-91))

| Eligibility check | Condition to review | Evidence |
| --- | --- | --- |
| §140(16)(b) | Under §140(16)(b), an eligible start-up must be a company or LLP conducting eligible business and satisfying incorporation, turnover and certification conditions. | `08-209` · [Amended §140](https://wm.incometaxindia.gov.in/w/section-140-91) |
| Incorporation | On or after 1 April 2016 and before 1 April 2030 | `08-181` · [Section 140](https://wm.incometaxindia.gov.in/w/section-140-87) |
| Eligible business | Obtain the certificate from the Inter-Ministerial Board of Certification. | `08-183` · [Section 140](https://wm.incometaxindia.gov.in/w/section-140-87) |
| Turnover | Business turnover must not exceed ₹300 crore for the relevant claim year. The substitution took effect on 1 April 2026. | `08-210`, `08-211` · [Amended §140](https://wm.incometaxindia.gov.in/w/section-140-91) |
| Profits | The deduction covers 100% of profits and gains derived from the qualifying business. | `08-179` · [Section 140](https://wm.incometaxindia.gov.in/w/section-140-87) |
| §140(2) window | Select three consecutive tax years out of ten beginning with the incorporation year. | `08-180` · [Section 140](https://wm.incometaxindia.gov.in/w/section-140-87) |

Retain the incorporation record, eligibility certificate, relevant-year turnover, eligible profit schedule and prior claims separately.
Check the remaining conditions before approving a claim. (`08-179`, `08-180`, `08-181`, `08-183`, `08-209`, `08-210`, [Section 140](https://wm.incometaxindia.gov.in/w/section-140-87))

### Subscription obligations

| Source | Decision point | Test to perform | Evidence |
| --- | --- | --- | --- |
| Ind AS 115 | Ind AS 115 paragraph 35(a) tests whether the customer simultaneously receives and consumes the benefits as the entity performs. | Review performance timing for each promise. | `08-186` · [Revenue standard](https://resource.cdn.icai.org/94042indas2025-26-115.pdf) |
| Paragraph 106 | A contract liability represents an obligation to transfer goods or services. | Reconcile amounts deferred, released or reversed against the remaining obligation. | `08-187` · [Revenue standard](https://resource.cdn.icai.org/94042indas2025-26-115.pdf) |
| Chargebee RevRec Premium | The example uses accounts receivable clearing to separate billing from recognition. | Match bills, collections and revenue releases independently. | `08-169` · [Chargebee](https://www.chargebee.com/docs/revrec/revrec-premium/revrec-premium-understanding-journal-entries) |
| Discount example | A $100 base less a $10 discount gives a $90 deferred balance. | Reconcile the discount before releasing revenue. | `08-170` · [Chargebee](https://www.chargebee.com/docs/revrec/revrec-premium/revrec-premium-understanding-journal-entries) |
| Three-month illustration | Chargebee uses Accounting Standards Codification 606 in its example of initial deferral and monthly release. | Test the example separately from the applicable Indian policy. | `08-286`, `08-186` · [Chargebee](https://www.chargebee.com/docs/revrec/revrec-premium/revrec-premium-understanding-journal-entries) |

### Research and development costs

The educational material on Ind AS 38 paragraph 54 expenses research as incurred.
Paragraph 57 requires the development tests together. Keep decisions dated and linked to the relevant project phase. (`08-188`, `08-216`, [Development guidance](https://resource.cdn.icai.org/60293asb49121.pdf))

| Development test | Evidence to request | Evidence |
| --- | --- | --- |
| Technical feasibility, paragraph 57(a) | How the entity can complete the intangible asset | `08-189` · [Development guidance](https://resource.cdn.icai.org/60293asb49121.pdf) |
| Intention | Decision to complete and use or sell the asset | `08-212` · [Development guidance](https://resource.cdn.icai.org/60293asb49121.pdf) |
| Ability | How the entity can use or sell the asset | `08-213` · [Development guidance](https://resource.cdn.icai.org/60293asb49121.pdf) |
| Benefits, paragraph 57(d) | Evidence of probable future economic benefits | `08-190` · [Development guidance](https://resource.cdn.icai.org/60293asb49121.pdf) |
| Resources | Adequate technical, financial and other resources | `08-214` · [Development guidance](https://resource.cdn.icai.org/60293asb49121.pdf) |
| Measurement | Reliable measurement of expenditure attributable to development | `08-215` · [Development guidance](https://resource.cdn.icai.org/60293asb49121.pdf) |

### Employee awards and investor reporting

| Review | Source example | Control to test | Evidence |
| --- | --- | --- | --- |
| Grants and vesting | EquityList describes setting vesting schedules and processing grants. The audit confirmed this through an alternate source. | Reconcile opening awards, grants, lapses and exercises to closing awards. | `08-108`, `08-217` · [EquityList](https://www.equitylist.co/blog-post/product-recap-q2-2025) |
| Equity awards | Ind AS 102 training material links employee equity measurement to grant date and separates service and performance conditions. | Keep valuations and vesting events by tranche for policy review. | `08-217`, `08-218` · [Award training](https://www.sirc-icai.org/past_programmes_uploads/1.%20Ind%20AS%20102%20(1).pdf) |
| Service condition | The secondary reproduction of paragraph 15 discusses vesting after a specified service period. | Review expense timing and exceptions before posting. | `08-191` · [Taxmann](https://cdn.taxmann.com/BookshopFiles/bookfiles/1758538152447_Indian_Accounting_Standard--IND_AS-9789371264624.pdf) |
| Runway | Stripe divides current cash by net monthly burn to obtain months. | Agree the cash and burn basis. Suppress a numeric runway for zero or negative burn. | `08-049` · [Stripe](https://stripe.com/resources/more/how-to-calculate-startup-runway) |
| Recurring revenue | Stripe treats additional seats as expansion and downgrade losses as contraction in monthly and annual recurring revenue. | Reconcile opening revenue, new business, expansion, contraction and lost customers to closing revenue. | `08-276`, `08-277` · [Stripe](https://stripe.com/resources/more/how-to-use-monthly-recurring-revenue-mrr-and-annual-recurring-revenue-arr-to-guide-growth) |
| External reporting | Stripe describes annual recurring revenue for investors and boards. | Separate recurring revenue metrics from recognised income and bank collections. | `08-278`, `08-169` · [Stripe](https://stripe.com/resources/more/how-to-use-monthly-recurring-revenue-mrr-and-annual-recurring-revenue-arr-to-guide-growth) |
| Diligence | EquityList describes access controls and logs. Stripe suggests incorporation papers, contracts, intellectual property filings and employment agreements. | Freeze accounts and evidence at one date. Limit access and preserve revisions. | `08-257`, `08-258` · [EquityList](https://www.equitylist.co/blog-post/data-room) |

Two claims were confirmed through alternate sources. The audit found support for grant and vesting administration on the EquityList founder page. (`08-108`, [EquityList](https://www.equitylist.co/blog-post/product-recap-q2-2025))
It confirmed the relevant-year ceiling on page 178 of the consolidated Act. The links here retain the ledger destinations. (`08-210`, [Amended §140](https://wm.incometaxindia.gov.in/w/section-140-91))

## Validation of this page

Both evidence pages use the same topic ledger. These totals cover the entire topic. A machine match checks the quoted text. The independent audit also checked what the text supports.

| Check | Count |
|---|---:|
| Total claims | 315 |
| Distinct source links | 96 |
| Machine-confirmed exact or near | 293 |
| Exact | 293 |
| Near | 0 |
| Fetch failed | 19 |
| Not found | 3 |
| Audited | 47 |
| Audit · `confirmed` | 27 |
| Audit · `confirmed_alt_source` | 2 |
| Audit · `claim_overstated` | 17 |
| Audit · `wrong` | 0 |
| Audit · `outdated` | 0 |
| Audit · `quote_missing` | 1 |
| Audit · `unreachable` | 0 |

## Corrections applied

No claims were rated `wrong` or `outdated`. The audit narrowed 17 statements across the topic. Where those claims appear, the narrower wording governs.

## Not verified, excluded

- The audit could not reproduce the undated state total (`quote_missing`). (`08-062`, [State display](https://dashboard.msme.gov.in/Udyam_Statewise.aspx))

- The foreign contribution filing deadline relies on a low-confidence secondary guide. (`08-185`, [Filing guide](https://compliance.fcraonline.in/2026/08/fcra-compliance-filings.html))

## What this does not establish

- The 30 scenarios and all core, common and rare ratings are design hypotheses. The examples supply no measured frequency, installation share or owner preference. (`08-079`, `08-083`, `08-089`, `08-171`, `08-236`, [GoFrugal](https://community.gofrugal.com/portal/en/kb/gofrugalretaileasyoncloud/sales-management/sales-bill/articles/sales-related-reports))
- Product documentation does not guarantee fields, integration rights or local editions for a particular business. The laboratory insurance example is from United States material. (`08-202`, `08-094`, `08-092`, [CrelioHealth](https://creliohealth.com/us/lims/laboratory-data/lab-data-management))
- The cited food, drug, jewellery and property rules do not establish all local licences, school fee controls, fuel tax rates or project withdrawal conditions. (`08-106`, `08-198`, `08-121`, `08-184`, `08-089`, `08-163`, [Food regulations](https://fssai.gov.in/docs/food-law/regulations/Comp_Licensing_Registration_Version_III_04_12_2026.pdf#page=3))
- The donation guidance does not establish a current-year form mapping. The trade guidance here does not resolve specific import deadlines. (`08-178`, `08-113`, `08-115`, [Donation guidance](https://www.incometax.gov.in/iec/foportal/help/all-topics/statutory-forms/popular-form/form10bd-10be-faq))
- The accounting references require an entity-specific framework and policy review. They do not resolve Indian treatment of every funding instrument, award or contract. (`08-048`, `08-065`, `08-186`, `08-191`, `08-217`, [Y Combinator](https://www.ycombinator.com/safe))
- The amended turnover test does not settle the transition for earlier startup deduction claims. (`08-209`, `08-210`, `08-211`, [Amended §140](https://wm.incometaxindia.gov.in/w/section-140-91))
