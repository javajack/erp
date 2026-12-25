---
type: research
title: India-specific building blocks of an ERP
created: 2026-12-26
updated: 2026-12-26
agent: claude-code
repo: erp
status: draft
tags: [erp, architecture, india, accounting]
---

# 02 — India-specific building blocks

Status of facts: spot-checked by web search on 2026-12-26 where marked "(checked)". Everything else is from background knowledge of Indian law and practice. Section 9 lists what to verify against official notifications before coding.

## 1. GST stack

GST is the largest India block and it touches every layer.

### 1.1 Structural facts that shape the data model

| Fact | Consequence for the system |
|---|---|
| A company (one PAN) holds a separate GSTIN in each state where it operates, and sometimes more than one per state | The tax entity is the GSTIN, not the company. The organisation model needs company, then GSTIN, then branch and warehouse |
| GSTINs of the same PAN are "distinct persons" | A stock transfer between two states of the same company is a taxable supply and needs a tax invoice, e-way bill and input credit on the other side |
| Tax splits by place of supply: CGST plus SGST or UTGST within a state, IGST across states | Addresses and state codes on both parties drive tax; ship-to and bill-to can differ |
| Input tax credit is matched invoice by invoice against what the supplier reported | Purchase invoices must store the supplier's GSTIN, invoice number and date exactly as the supplier filed them |
| Tax ledgers are kept per GSTIN on the government portal (cash, credit, liability) | The general ledger needs input and output accounts per tax head per GSTIN |

### 1.2 Blocks

| Block | Content |
|---|---|
| Party tax profile | GSTIN with checksum and portal validation, registration type (regular, composition, unregistered, SEZ, overseas, UIN holder), state code |
| Item tax profile | HSN code for goods, SAC for services (4 digits up to ₹5 crore turnover, 6 digits above, 8 for import and export), rate, exempt or nil or non-GST flag, cess |
| Rate master | Date-effective. Since 22 September 2025 the main slabs are 5% and 18% with 40% for sin and luxury goods, plus nil and a few special rates (checked). The 12% and 28% slabs were removed in one stroke, which is the proof that rates must be effective-dated data, never code |
| Tax determination | Place-of-supply rules, reverse charge (notified goods and services, goods transport agency, imports of services), composition dealers, exports with LUT or with IGST, SEZ supplies, advances received for services |
| Statutory documents | Tax invoice, bill of supply, credit note, debit note, receipt voucher, refund voucher, self-invoice and payment voucher for reverse charge, delivery challan. Invoice number: at most 16 characters, consecutive, unique within the financial year |
| E-invoicing | Report B2B invoices, credit notes and debit notes to an Invoice Registration Portal and get back an IRN and signed QR code before the invoice is valid. Applies above ₹5 crore aggregate turnover; businesses at ₹10 crore and above cannot report documents older than 30 days (checked). Cancellation on the portal only within 24 hours; after that, a credit note. Some entity classes are exempt (banks, insurers, transport agencies, SEZ units, government bodies) |
| B2C dynamic QR | For very large businesses (above ₹500 crore), a payment QR on consumer invoices |
| E-way bill | For goods movement above ₹50,000 per consignment (some states set a different limit for movement within the state). Part A (what) and Part B (vehicle), validity by distance, extension, cancellation. Cannot be raised against a document older than 180 days; two-factor login is mandatory (checked) |
| Returns | GSTR-1 or IFF (outward supplies), GSTR-1A (amendment before filing 3B), GSTR-3B (summary and payment), GSTR-9 and 9C (annual), CMP-08 (composition), ITC-04 (job work), GSTR-6 (input service distributor), GSTR-7 and GSTR-8 (tax deducted or collected at source under GST) |
| Inward reconciliation | Purchase register against GSTR-2B. The Invoice Management System on the portal lets the buyer accept, reject or keep pending each supplier invoice. Output liability in GSTR-3B is locked to GSTR-1 from the July 2025 period; locking of input credit is expected but the date is not confirmed (checked) |
| Input credit rules | Blocked credits, proportionate reversal for exempt supplies, reversal when the supplier is unpaid after 180 days, time limit for claiming, credit only if it appears in GSTR-2B |
| Job work | Send-out and receive-back on challan without tax, with one-year (inputs) and three-year (capital goods) return limits, and ITC-04 reporting |
| Non-GST regimes | Petrol, diesel, natural gas, aviation fuel and alcohol for human consumption remain under state VAT and excise. The tax engine cannot be GST-only |
| Record keeping | CGST rules require a log of every edit or deletion in electronic records, independent of company law (checked) |

### 1.3 What e-invoicing does to the document lifecycle

A sales invoice gains states the generic document engine does not have: IRN pending, IRN generated, IRN failed, IRN cancelled. After the IRN is generated the invoice cannot be edited. The portal call must be idempotent and retried safely. This is the clearest example of compliance sitting inside the transaction path.

## 2. Direct tax: TDS and TCS

The Income-tax Act, 2025 replaced the 1961 Act from 1 April 2026 (checked, CBDT press release). "Tax year" replaces previous year and assessment year. Section numbers changed; rates and thresholds were largely carried over.

| Block | Content |
|---|---|
| Deductor setup | TAN per deductor (a company can hold several), responsible person |
| Party withholding profile | PAN and its validity, deductee type (individual, company, non-resident), lower-deduction certificate with validity and limit |
| Withholding categories | Nature of payment (contract, professional fees, rent, commission, interest, purchase of goods, salary) with rate, per-transaction threshold and yearly cumulative threshold, all date-effective |
| Section mapping | New Act: salary under section 392, most other payments under section 393, TCS under section 394. Old Act: 192, 194C, 194J, 194I, 194H, 194Q and so on. Which Act applies depends on whether the earlier of credit or payment fell before or after 1 April 2026, so both mappings must coexist (checked, secondary sources) |
| Deduction timing | At the earlier of credit (invoice booking) or payment (including advances). This forces TDS into the posting engine: the same vendor bill can have tax deducted partly on the advance and partly on the invoice |
| Higher rate without PAN | Automatic rate override when PAN is missing or invalid |
| Deposit and returns | Monthly challan, challan-to-deduction mapping, quarterly returns (24Q salary, 26Q resident, 27Q non-resident, 27EQ TCS under the old numbering), certificates to deductees |
| Reconciliation | TDS receivable in the books against the government statement of tax credit, customer by customer |
| TCS | Collection at source on notified sales. TCS on general sale of goods was withdrawn from April 2025; some TCS rates changed from April 2026 (checked) |
| Tax audit support | Cash payment and receipt limits, expense disallowance flags, depreciation as per the tax law (block of assets, written-down value) alongside company-law depreciation |

## 3. Company law, accounting standards and audit

| Block | Content |
|---|---|
| Financial year | Fixed April to March for companies |
| Schedule III statements | Prescribed balance sheet and profit-and-loss format, with ageing schedules for receivables, payables and capital work-in-progress, and prescribed ratios. The chart of accounts needs a grouping that maps to Schedule III |
| Accounting standards | Ind AS for larger and listed companies, AS for others; different treatment of leases, revenue, financial instruments |
| Audit trail | Companies must use accounting software that records an audit trail of every transaction and an edit log of every change with date, and it must not be possible to disable it. In force for financial years from 1 April 2023; auditors must report on it (checked). Scope is changes to the books of account |
| Data location and retention | Books kept electronically must remain accessible in India with a daily backup on servers located in India; books are retained for eight years |
| Dual depreciation | Useful-life method under company law; block-of-assets method under tax law; deferred tax from the difference |
| MSME payables | Flag suppliers with Udyam registration as micro or small. Track payment within 45 days (15 without a written agreement). Late payment means the expense is disallowed for tax until paid, interest at three times the bank rate, a half-yearly MSME-1 return and a balance-sheet disclosure (checked) |
| Other statutory | Cost records for notified industries, CSR spend tracking, related-party transaction register, XBRL filing of financial statements |
| Non-company entities | Proprietorships, partnerships and LLPs have capital and drawings accounts per partner and lighter statutory formats |

## 4. Payroll and labour

| Block | Content |
|---|---|
| Salary structuring | Cost-to-company breakup: basic, HRA, allowances, employer contributions, variable pay, flexible benefits |
| Provident fund | Employee and employer contributions, pension split, wage ceiling, monthly electronic return, universal account number |
| ESI | Contributions for employees under the wage ceiling |
| Professional tax | State-wise slabs and returns; some states have none |
| Labour welfare fund | State-wise, small amounts, odd frequencies |
| Gratuity, bonus, leave encashment | Provision monthly, pay on exit or annually; actuarial valuation for larger companies |
| Income tax on salary | Old and new regime per employee, investment declarations and proofs, perquisite valuation, monthly deduction, annual certificate |
| Minimum wages | By state, industry and skill level, revised twice a year in many states |
| Labour codes | The four codes took effect on 21 November 2025. A single definition of "wages" applies across laws, and if excluded allowances exceed 50% of remuneration the excess is added back to wages. Gratuity for fixed-term employees after one year. Detailed central and state rules were still settling during 2026 and the effect on the PF base was not confirmed in the sources found (checked). The wage base for each statutory component must therefore be configurable, not hard-coded |
| State matrix | Shops-and-establishment rules, holidays, overtime, leave entitlements differ by state |

## 5. Banking and payments

| Block | Content |
|---|---|
| Payment rails | NEFT, RTGS, IMPS, UPI, cheques including post-dated cheques, NACH mandates for recurring collection |
| Bank integration | Bank-specific bulk payment files, host-to-host or API banking, statement import, virtual accounts for automatic receipt matching |
| UPI on invoices | Dynamic QR with amount and invoice reference, payment links, auto-reconciliation |
| Cash controls | Limits on cash receipts and cash expenses built into validation |
| Invoice financing | TReDS discounting of receivables from large buyers |
| Collections practice | Bill-by-bill outstanding, on-account receipts, credit days, overdue interest, reminders over WhatsApp and SMS |

## 6. Trade, customs and foreign exchange

| Block | Content |
|---|---|
| Imports | Bill of entry, customs duty, social welfare surcharge and IGST; landed cost allocation to stock; IGST on import as input credit |
| Exports | Shipping bill, export under LUT or with IGST refund, incentive schemes (RoDTEP, duty drawback, advance authorisation, EPCG) |
| FEMA tracking | Realisation of export proceeds and settlement of import payments against bank records |
| Exchange rates | Customs-notified rate for import valuation, bank rate for payment, period-end revaluation |

## 7. Indian business practice (not law, but expected)

| Area | What users expect |
|---|---|
| Formats | Lakh and crore digit grouping, amount in words in the Indian system, dd-mm-yyyy dates, April-to-March year, regional-language print formats |
| Accountant's idiom | Voucher types as Tally taught them (payment, receipt, contra, journal, sales, purchase, debit note, credit note), keyboard-first entry, day book |
| The CA as a user | An outside chartered accountant needs access, exports, and often a Tally-compatible data exchange |
| Pricing | MRP printed on packs is inclusive of tax, so retail pricing is tax-inclusive and tax is back-calculated; trade and cash discounts; schemes such as free quantity; invoice round-off |
| Units | Dual units (bags and kilograms, boxes and pieces), loose and packed |
| Challan culture | Goods move on a delivery challan first and are invoiced later; job work and sale-on-approval are common |
| Intermediaries | Brokers, commission agents, transporters with to-pay and paid freight |
| Distribution | Distributor, dealer and retailer tiers, secondary sales, beat plans, van sales |
| Licences on documents | Drug licence, FSSAI number, hallmark ID and similar must print on invoices in regulated trades |
| Connectivity | Mobile-first use, tolerance for patchy internet, WhatsApp as the delivery channel for invoices and statements |

Sector overlays add more: pharma (batch, expiry, schedule drugs), textiles (size and colour matrix), jewellery (purity, making charges, hallmark), agriculture (mandi and commission agents), construction (running bills, retention, works contract), real estate (RERA).

## 8. Data protection and security

| Block | Content |
|---|---|
| DPDP Act and Rules | Rules were notified in November 2025. Core obligations for data fiduciaries (notice, consent, rights of individuals, breach intimation, processor contracts) fall due around May 2027, with consent-manager provisions from November 2026 (checked, law-firm sources). An ERP holds employee, customer and vendor personal data, so it needs consent records, purpose and retention tags, erasure workflows and breach logging |
| CERT-In directions | Log retention within India and short incident-reporting windows apply to service providers |
| Signing | Digital signature certificates and Aadhaar-based e-sign on invoices and statutory filings |

## 9. Where each India block plugs into the common blocks

| India block | Common block it changes | Kind of change |
|---|---|---|
| GSTIN as tax entity | Organisation model | New level between company and branch |
| HSN, SAC, rates | Item master, tax master | New fields, date-effective rates |
| Place of supply | Party addresses, tax engine | Determination rules |
| E-invoice, e-way bill | Document engine, integration layer | New document states, blocking API calls |
| GSTR-2B and IMS | Payables, tax engine | Reconciliation engine and credit eligibility state per invoice |
| TDS and TCS | Posting engine, payables, receivables | Extra ledger lines decided at posting time |
| Audit trail | Platform | Non-disableable change log |
| Schedule III | Chart of accounts, report builder | Mandatory grouping and disclosures |
| Dual depreciation | Fixed-asset register | Two depreciation books per asset |
| MSME 45-day rule | Party master, payables | Supplier flag, due-date rule, disallowance report |
| Statutory payroll | Payroll engine | State-wise and date-effective rule tables |
| UPI and bank files | Bank and payment block | Rails and reconciliation |
| Data residency | Platform and hosting | Where data and backups live |

Count the rows where the "common block" is in the platform or kernel layer: most of them. India compliance cannot be delivered as a reporting add-on over a generic ERP; it has to be designed into the kernel through the localisation framework.

## 10. Verify before coding

Each of these was either found only in secondary sources or not confirmed at all in the December 2026 check.

1. E-invoicing turnover threshold (₹5 crore) and the 30-day reporting limit (₹10 crore): no 2026 change found, but no official notification was read.
2. Date from which input tax credit in GSTR-3B is locked to GSTR-2B and IMS: sources conflict.
3. E-way bill changes planned for August 2026 (mandatory ship-to GSTIN, closure after delivery): one August 2026 report says they were put on hold; current status not confirmed. State-wise limits for movement within a state.
4. Tobacco and pan masala: move to the 40% slab and the end of compensation cess, date not confirmed.
5. Income-tax Act 2025: exact section and table references for each payment type, new form numbers for returns and certificates, and the new home of the MSME payment disallowance (one source says section 37(2)(g), uncorroborated).
6. TCS rates changed by the 2026 Budget.
7. Labour codes: final central and state rules, and whether PF is computed on the new wage definition.
8. PF and ESI wage ceilings and rates, bonus eligibility limits, professional tax slabs per state: not searched; treat any number as needing a check.
9. DPDP commencement dates (sources differ by a day) and whether the business qualifies as a significant data fiduciary.
10. Exact wording of the audit-trail rule on non-disablement and its retention period.

## Sources (searched 2026-12-26)

- [E-invoicing threshold limit — Tally Solutions](https://tallysolutions.com/gst/e-invoicing-threshold/)
- [E-invoice 30-day rule for ₹10 crore turnover — IndiaFilings](https://www.indiafilings.com/learn/gst-einvoice-30-day-rule-10crore-turnover/)
- [Hard-locking of auto-populated values in GSTR-3B — ClearTax](https://cleartax.in/s/hard-locking-in-gstr-3b)
- [Hard-locking GSTR-3B, a new compliance milestone — Lakshmikumaran and Sridharan](https://www.lkslaw.com/insights/articles/hard-locking-gstr-3b-a-new-compliance-milestone-and-its-pitfalls)
- [GST Council adopts two-rate structure — Business Standard](https://www.business-standard.com/economy/news/gst-council-adopts-two-rate-structure-with-exemptions-125090301624_1.html)
- [New GST rate structure 2025 — Tally Solutions](https://tallysolutions.com/gst/new-gst-rate-structure/)
- [E-way bill changes 2026 put on hold — Busy](https://busy.in/business-updates/e-way-bill-changes-2026-gstn-puts-august-updates-on-hold/)
- [E-way bill guide 2026 — Tally Solutions](https://tallysolutions.com/gst/e-way-bill-under-gst)
- [Income-tax Act, 2025 comes into force — CBDT press release](https://www.incometaxindia.gov.in/documents/d/guest/press-release-income-tax-act-2025-comes-into-force-from-01-april-2026-pdf)
- [TDS and TCS changes under the Income Tax Act, 2025 — Zoho Books](https://www.zoho.com/in/books/academy/taxes-and-compliance/income-tax-act-tds-tcs-updates-india.html)
- [Section 393 of the Income-tax Act, 2025 — India Briefing](https://india-briefing.com/news/section-393-income-tax-act-2025-tds-rules-rates-compliance-guide-44450.html/)
- [Budget 2026 highlights: GST and business compliance — ClearTax](https://cleartax.in/s/budget-2026-highlights-gst-business-compliance)
- [Implementation of labour codes — KPMG India](https://kpmg.com/in/en/blogs/2025/12/implementation-of-labour-codes-what-changes-and-road-ahead.html)
- [India's long-awaited labor codes in effect — WTW](https://www.wtwco.com/en-in/insights/2025/12/india-long-awaited-labor-codes-in-effect)
- [Audit trail: requirements and responsibilities — ICAI Journal](https://cajournal.icai.org/article-details/audit-trail-requirements-responsibilities)
- [Audit trail applicability — ClearTax](https://cleartax.in/s/audit-trail-applicability)
- [Form MSME-1 filing — TaxGuru](https://taxguru.in/company-law/form-msme-1-filing-due-date-applicability-penalties.html)
- [MSME 45-day payment rule — Cashfree](https://www.cashfree.com/blog/msme-45-days-payment-rule-section-43bh-explained/)
- [MeitY notifies DPDP Rules 2025 — Bar and Bench](https://www.barandbench.com/law-firms/view-point/meity-notifies-final-digital-personal-data-protection-rules-2025)
- [DPDP Act and Rules: timeline and obligations — Taxmann](https://www.taxmann.com/post/blog/analysis-indias-dpdp-act-and-rules/)
