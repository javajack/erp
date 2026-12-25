# 08 · Indian SME and startup finance use cases

Research cut-off **26 December 2026, India**. Evidence ledger [08-sme-usecases.jsonl](claims/08-sme-usecases.jsonl). Each 08-xxx reference resolves to a quote, URL, source class, date and confidence there. The source index below groups the same IDs by page.

## Summary

- Start with one book, priced and navigable for an owner. The ministry’s January snapshot has 7,55,86,593 micro registrations among 7,61,12,097 including UAP (99.31%). A registered enterprise is the counting unit here. 08-001, 08-005
- Prioritise trade and service receipts, supplier bills, bank matching and credit control. Together trading and services account for 79.03% of the January snapshot by arithmetic. Preserve production cost imports for manufacturing. 08-001 to 08-004, 08-192
- Keep an assisted file-import path. Only 39.4% of establishments in ASUSE 2025 reported internet use. This survey cannot estimate willingness to buy accounting software. 08-024 to 08-026
- Give one legal entity multiple registration and location dimensions. Udyam aggregates under PAN while GST distinguishes registrations. National multi-GSTIN and multi-branch incidence is **UNVERIFIED**. 08-195, 08-196
- Treat invoicing, payment, settlement and recognition as separate events. A missing UTR, a redeemed package and a discounted subscription each test a different boundary. 08-096, 08-101, 08-169, 08-170
- Treat working capital as a daily operating question. Connect open bills to funding assignments and lender exclusions. 08-037, 08-073 to 08-075
- Offer optional capital, employee award and cross-border reporting workflows. Use the amended ₹300 crore §140 test in the eligibility review. 08-107 to 08-112, 08-210, 08-211
- The product model below puts **38 of 102** workflows in the shared core at the requested 80% threshold across **30** types. These are equal-weight design priorities. Actual sector adoption rates and owner preferences remain **UNVERIFIED**.

## Findings

### Who the numbers describe

| Question | How to read the evidence | Product decision |
|---|---|---|
| How big is a small business? | Effective 1 April 2025, the respective ceilings for investment in plant and machinery or equipment **and** turnover in ₹ crore are micro 2.5 / 10, small 25 / 100 and medium 125 / 500. Keep both inputs. 08-006 to 08-009 | Store classification date, source certificate, aggregated amounts and overrides. Avoid back-classifying NSS observations. |
| How many customers could exist? | Census counts operating establishments. NSS and ASUSE estimate populations with coverage limits. Udyam includes the trader policy change and UAP intake. GSTN reports registrations and a different revenue-table population. MCA and DPIIT use other filters. 08-010, 08-011, 08-016, 08-023 to 08-025, 08-029, 08-050, 08-051, 08-223, 08-226 | Never sum these series or treat a difference as unserved demand. Segment discovery by legal form, turnover, channel, payment delay and number of books. |
| What structure to support? | Proprietorship dominates the historical NSS base and the GSTN revenue table by count. GSTN's table also identifies partnerships, LLPs and two company categories. 08-022, 08-226 to 08-231 | Support owner drawings and capital, partner ledgers and ownership-class schedules as separate configurations. A tax registration need not define a book. |
| Where to pilot? | Maharashtra and Uttar Pradesh lead November gross registrations. 08-144, 08-158 and state table | Test owner imports in both, plus a multi-outlet pilot in Tamil Nadu (08-154). This is a recruitment choice. No conversion forecast is implied. |

### Finance processes and handoffs

APQC’s financial-resources function supplies the numbered groups below (08-031, 08-234 to 08-244). Microsoft's record-to-report guide connects the upstream order-to-cash and source-to-pay processes (08-033, 08-034). The following steps are proposed accounting controls. APQC numbers identify the nearest group, including where several groups feed one proposed workflow.

| Process and APQC mapping | Proposed sequence from input to control | Failure to surface | Evidence |
|---|---|---|---|
| Invoice to cash · 9.2 | Accept order, fee demand or completed service → issue or ingest invoice → determine tax and due date → apply credits and receipts → chase balance | Bill and POS summary double-posted, refund without original, payer unknown | 08-033, 08-087, 08-089, 08-248 |
| Procure to pay · 9.6 | Import order and receipt references → validate supplier bill → match quantities and charges → route difference → schedule payment → apply bank result and reconcile statement | Duplicate bill, disputed acceptance date, unclaimed supplier credit | 08-034, 08-085, 08-221, 08-245 |
| Expense management · 9.6, 9.8 | Capture receipt → classify person, project and recoverability → approve exception → create reimbursement payable → clear with transfer | Same expense on corporate card and personal claim | 08-239, 08-241, 08-252 |
| Cash and bank · 9.7 | Carry opening balance → collect tender and statement rows → match one-to-many deposits → separate charges → sign off zero difference | Reused reference, cash short, unsettled batch or partial refund | 08-095, 08-096, 08-161, 08-251 |
| Payroll accounting · 9.5 | Import approved pay run → split expense, deductions and net payable → record bank result → reconcile contribution challans | Posting mistaken for payment, amended pay run counted twice | 08-200, 08-201, 08-255, 08-256 |
| Fixed assets · 9.4, 9.3 | Review invoice and in-service evidence → assign class, useful life and location → calculate book schedule → reconcile movements → record sale or scrap | Asset duplicated by expense feed or depreciation after disposal | 08-237, 08-253, 08-254 |
| Tax and compliance · 9.9 | Select period, role and registration → classify output including GSTR-1 9B adjustments → match GSTR-2B to purchases → review GSTR-3B inputs → archive filed version, payment and withholding certificates | Missing supplier item, period shift, reversal already applied | 08-195, 08-242, 08-248 to 08-250 |
| Period close · 9.3, 9.10 | Freeze source batches → balance AR, AP, bank, payroll, WIP and taxes to control accounts → accrue and defer → translate, eliminate and lock | Counterparty asymmetry, late document, opening balance drift | 08-236, 08-243, 08-169 |
| Reporting and analysis · 9.1, 9.3 | Generate balance sheet, profit and loss and cash flow → compare prior period → explain price, volume and cost changes → drill to evidence | Apparent growth from an extra outlet or gross pass-through | 08-234, 08-236, 08-091, 08-197 |
| Budget and forecast · 9.1 | Version volume, fee, wage and collection assumptions → allocate by entity → compare actuals → reforecast receipts and liquidity | Booked revenue used as spendable cash | 08-234, 08-049, 08-169 |
| Treasury and borrowing · 9.7, 9.11 | List facilities, currencies and maturities → forecast utilisation → reconcile drawdowns, fees and interest → monitor headroom and trade evidence | Same receivable pledged twice, FX receipt without invoice | 08-037, 08-073, 08-113, 08-173, 08-244 |
| Audit support · 9.8 | Freeze trial balance and mappings → select evidence → grant scoped access → record questions and corrections → preserve signed versions | Edited evidence after issue or unapproved period reopening | 08-241, 08-257 |
| Investor reporting · 9.1, 9.3 | Tie cap table to journals → reconcile actuals, recurring metrics and cash → publish variance narrative and versioned pack | Financing shown as customer cash or stale dilution model | 08-049, 08-107, 08-257, 08-258 |
| Lender reporting · 9.7, 9.8 | Freeze dated stock and debt file → apply sanction exclusions → compare drawing power to use → obtain sign-off → retain submitted copy | Debts beyond permitted tenor, outstanding LC stock or stale certificate | 08-072 to 08-075, 08-173 |

### Borrowing and lender reporting

| Facility or evidence | Verified scope | Proposed accounting and submission controls |
|---|---|---|
| Cash credit and overdraft | Axis illustrates interest on the utilised amount. Its GST overdraft uses returns. HDFC's collateral-free product advertises up to ₹2 crore. These are product examples. 08-173, 08-219, 08-220 | Capture sanction, permitted drawing power, expiry, utilisation by value date, interest basis and actual debit. Show available draw as the lower applicable ceiling less use, separately highlighting excess. Avoid universal product limits. |
| Stock and book-debt statements | Kotak example §3.4 monthly stock statement within seven days of contractual due dates, LC-backed goods exclusion. §3.5 monthly book-debt reporting and tenor cut. 08-072 to 08-075 | Receive signed location values from operations. List debtors by bill, due date, age, adjustments, pledge and assignment. Show gross, each exclusion, margin, eligible base and approved override. Keep sanction-specific formulas. |
| Secured term debt | Axis example has monthly principal and interest instalments. 08-174 | Store disbursement, effective schedule version, principal, fees, interest, moratorium and prepayment. Reconcile each debit to lender statement, export repayment and security schedule. |
| CGTMSE | CGS-I bank circular raises guarantee coverage ceiling from ₹5 to ₹10 crore for approvals from 1 April 2025 including covered working-capital enhancements. Definition includes term and fund/non-fund working capital. 08-041, 08-042, 08-122, 08-123 | Link guarantee reference, lender class, approval, covered exposure and fee invoice to facility. Check actual coverage independently. Do not infer full debt protection from the ceiling. |
| Discounting and TReDS | RBI FAQ covers factoring and reverse factoring. Directions effective 23 June 2026 require unconditional buyer obligation on acceptance and seller protection from recourse on discounted units. 08-035 to 08-040 | Invoice → factoring unit → counterparty acceptance → bids → selected financier pays seller → buyer pays financier at maturity (08-076 to 08-078). Lock prior financing, link discount, proceeds and maturity evidence. Outside TReDS require contract review before derecognition. |
| Account Aggregator and GST data | Portal sharing with AA depends on taxpayer consent and AA transfer on customer instruction. 08-043, 08-044 | Bind lender, consent ID, purpose, allowed period, revocation, source GSTIN and return revision. Reconcile bank inflows against returns, explain credit notes and transfers. Never derive an approval promise from filing totals. |
| Supplier payment risk | The ministry's 45-day example describes compound interest at three times the RBI bank rate with monthly rests. 08-245 to 08-247 | Keep acceptance, written objections, resolution, terms and historical rates. Avoid setting 45 days as the default contractual due date. |

### Lender and supplier exceptions to test

- For MSE loans sanctioned or renewed from 1 April 2026, RBI generally bars covered banks from taking collateral up to ₹20 lakh. A bank can extend the waiver to ₹25 lakh depending on track record, financial position and policy. Voluntarily pledged gold and silver have a carve-out. Store the actual decision separately from the CGTMSE guarantee record. 08-271 to 08-274
- For a covered supply, derive acceptance from delivery or service evidence. Check written objections within 15 days and the date the supplier removed them. Under MSMED §§2(b), 15, absent agreement pay before the appointed day following the 15-day period. Written terms cannot exceed 45 days from acceptance or deemed acceptance. Start §16 interest at the appointed day or the day after the agreed date as applicable. Separate principal and interest for the audited buyer's §22 schedule. Route fresh disputes through the ministry's ODR process. 08-259 to 08-265, 08-275
- From 15 October 2026, apply the §15A and §22A review to Central Public Sector Enterprise procurement from MSMEs. Track authorised TReDS route, invoices settled and disclosure evidence. For other parties require the applicable notification and prescribed procedure. Do not infer a financing obligation for every private invoice. 08-266 to 08-270

### Startup finance and recognition decisions

Treat legal instrument, regulatory reporting category, accounting classification and fully diluted ownership as separate fields. The policy gates below are product proposals. The Ind AS references are conditional on the entity's reporting framework. No universal accounting election is assumed.

| Decision | Evidence and boundary | Proposed record, posting review and exception |
|---|---|---|
| SAFE | YC describes post-money cap economics. EquityList documents tracking these instruments alongside notes and CCDs. 08-048, 08-107 | Store signed terms, cap, discount, instrument currency, cash date, conversion trigger and alternatives. Compare ownership scenarios before and after the round. Hold receipt in a review queue pending classification. Indian permissibility and standard journal **UNVERIFIED**. |
| CCPS and valuation | RBI foreign-investment §§4.7–4.7.1 address fully paid mandatorily convertible preference shares and upfront conversion pricing. Unlisted pricing uses certified arm's-length valuation. §8.11 limits certificate age to 90 days at investment except SEBI-based pricing. 08-065 to 08-069 | Capture investor residency, issue class, face value, premium, liquidation terms, conversion formula, valuation method, signatory, dates and bank evidence. Compare payment, allotment and cap-table quantities before posting approved capital or liability components. |
| Convertible note | RBI §2.5 describes debt initially and repayment option or conversion within ten years. §6.14.1 nonresident route has a ₹25 lakh single-tranche minimum subject to investor exclusions. 08-063, 08-064, 08-120 | Test each tranche independently. Route residency and permitted-investor screening to reviewer. Reconcile principal, contract interest, conversion, repayment and extinguished balance. Prevent counting converted principal again as cash. |
| Foreign investment filings | Covered FDI equity issuance requires FC-GPR within 30 days of issue. Startup note issue to nonresident and covered resident transfer have separate Form CN clocks of 30 days. 08-109 to 08-111 | Key by issue or transfer, never just receipt. Assign company or resident-side filer, due date, acknowledgement, correction version and evidence. Link later conversion to fresh event review. |
| Annual FLA | Check investment and foreign balance scope. Covered filers have 15 July deadline. Provisional data can be used pending audit. FLAIR revision needs permission even if no variation. 08-045 to 08-047, 08-070, 08-071, 08-112 | Reconcile year-end foreign ownership, assets and liabilities to cap table, bank and trial balance. Keep provisional, approved revision and filing receipt distinct. |
| ESOP | EquityList describes grant and vesting administration. ICAI training links employee equity measurement to grant date and distinguishes service and performance. Secondary §15 reproduction addresses service conditions. 08-108, 08-191, 08-217, 08-218 | Import grant, tranche, units, grant-date valuation, vesting events, lapses and exercises. Reconcile opening + grants − lapses − exercises to closing options. Propose cumulative approved cost less prior postings, with separate expense and counterpart review. Amendments, cash-settled awards and forfeitures need policy review. |
| Fundraising diligence | EquityList discusses controlled room access and audit logs. Stripe identifies incorporation, contract, IP and employee evidence. 08-257, 08-258 | Freeze trial balance, bank reconciliations, tax acknowledgements, material contracts, instrument versions, cap table and board evidence at one cut. Redact, grant expiring read access, log downloads and link questions to replacement versions. |
| Investor MIS | Stripe gives runway as available cash divided by monthly net burn. 08-049, 08-276 to 08-278 | Define a signed-off burn basis and averaging period. Show bank cash less restrictions, operating payments less operating receipts, financing separately and downside collection scenario. If burn ≤0, suppress numeric runway. Reconcile opening recurring revenue + new + expansion − contraction − churn to closing before sharing. |
| Startup tax review | Income-tax Act 2025 commenced 1 April 2026. Under §140 review company/LLP, eligible business certificate from IMB, incorporation on or after 1 April 2016 and before 1 April 2030, relevant turnover ≤₹300 crore under amended text. Deduction is 100% of qualifying profits for three consecutive tax years chosen in ten beginning with incorporation year. 08-179 to 08-183, 08-208 to 08-211 | Preserve incorporation date, recognition and IMB documents separately. Compute candidate contiguous windows against eligible profit schedules and prior claims. Require review of all remaining conditions and tax regime before use. Do not infer entitlement from DPIIT count. |
| R&D | ICAI educational material on Ind AS 38 ¶54 expenses research as incurred. ¶57 development tests require feasibility, intent, ability to use/sell, probable benefits, adequate resources and reliable measurement together. 08-188 to 08-190, 08-212 to 08-216 | Tag time and invoices by project and phase. Lock capitalisation until all evidence and decision date are approved. Keep prior research expense and later eligible cost separate. Review ready-for-use date, useful life and impairment outside automated ingestion. |
| Subscription revenue | Ind AS 115 ¶35(a) addresses simultaneous receipt and consumption. ¶106 identifies a transfer obligation. Chargebee illustrates clearing and discount-adjusted deferred revenue. 08-186, 08-187, 08-169, 08-170, 08-286 | Identify contract, promises, consideration and allocation. Test performance timing by obligation. Where service remains due on prepayment, review contract liability then release using approved progress. Distinguish setup, usage, upgrades, credits, refunds and tax. Reconcile opening deferred + new deferrals − releases − reversals to closing. Do not default every subscription to equal monthly revenue. |

### Cross-border transition and the 2027 watchlist

**In force by December 2026.** RBI's trade FAQ dates commencement to 1 October 2026 and preserves the earlier framework for transactions already under way (08-113, 08-114). Keep initiation date independent of receipt. Under Q4 screen service exports by persons other than resident individuals for **each** inward remittance above ₹10 lakh equivalent (08-115). Q6 discontinues SOFTEX from commencement (08-116). For covered software service exports schedule EDF within 30 days after invoice month end. For other covered services preserve the stated alternative on or before receipt. Q9 uses invoice month end plus 30 days for service advances (08-117 to 08-119). Flag staggered receipts, backdated invoices and extensions for authorised-dealer review.

**Announced for 2027.** The RBI commercial-bank asset classification, provisioning and income recognition directions commence **1 April 2027** and introduce expected-credit-loss staging. Their cash credit definition includes the sanctioned limit and drawing power (08-175 to 08-177). Keep this as a bank-side change. Ask for updated lender templates before changing a borrower's submission. Further 2027 changes to these workflows are **UNVERIFIED**. Searches covered RBI commencement clauses and startup tax amendments, without an exhaustive all-regulator future calendar.

### Accounting interfaces

The proposed intake contract below separates documented source fields from the platform's mapping decisions. A vendor report establishes a capability. Availability of a particular Indian edition, API, export format, partner agreement or market share requires separate confirmation.

| Observed input | Proposed import grain and accounting effect | Reject, hold or reconcile | Claims |
|---|---|---|---|
| GoFrugal register sales and GST summary, restaurant POS sync | Choose bill detail or mutually exclusive summary by book, GSTIN, shop, business date, till, tender and tax bucket. Debit tender clearing or debtor and credit sales and applicable output tax | Compare tax, discounts, return count and source net. Hold overlapping bill and summary batches | 08-079 to 08-081 |
| Hotelogix shift payment types, Zenoti redemptions, FuelOps shift variance | Keep separate batch lines for tender, deposit applied, package use, refund, tip and cash over/short | Require opening float + signed flows − drops = counted closing cash plus explained difference. Redemption is not fresh cash | 08-100, 08-101, 08-161 to 08-163 |
| Shopify order CSV fields **Financial Status**, **Paid at**, Amazon India fee classes | Join channel, order, capture, adjustment and payout. Preserve referral, closing, weight handling and other fees separately | Reconcile signed captures − refunds − deductions + adjustments to expected remittance. Mark unavailable settlement components unknown | 08-091 to 08-093 |
| Razorpay **/v1/settlements/recon/combined** with year, month, day, **settlement_id**, nullable **settlement_utr** | Import processor events by account, external transaction and version. Group into settlement, then match bank amount and reference | Null UTR stays unresolved. Retry safely, including late refunds after the original clearing period | 08-094 to 08-096, 08-124 |
| UrbanPiper case on Swiggy and Zomato | Preserve channel and outlet order keys. Calculate gross, cancellation, platform deductions, withheld amounts and payout per available statement | Compare contract to actual, classify short pay and escalate missing statement. Weekly cadence is specific to one operator | 08-171, 08-172 |
| Bizom schemes and claims, Marg expiry adjustments, ERPNext subcontracting | Ingest signed cost movements, supplier claims, consumption and completion totals with source document references | Never generate stock from accounting purchases when a valuation feed also posts the same effect. Check owner and cut-off | 08-083 to 08-085, 08-099, 08-192, 08-221 |
| Practo and Fedena financial records | Tokenise patient or student identifier. Split fee, receipt, credit, outstanding and payer | Exclude clinical notes and educational records from general-ledger payloads. Keep private evidence in source | 08-087 to 08-090 |
| Frappe HR and asset reports, Chargebee journal | Ingest pay-run and asset-book totals or obligation movements against a signed control file | Keep payment initiation, approval and accounting separate. Reconcile payroll payable, asset carrying value and contract balances | 08-169, 08-253 to 08-256 |

**Two connector acceptance tests**

1. Shopify marks singular Payment Reference deprecated. The plural **Payment References** can include failed attempts, refunds and captures. Use **Refunded Amount** as a control and process only confirmed financial events. Reject a design that creates a bank receipt per reference. 08-279 to 08-281
2. Replay Razorpay's example using its raw API units. The payment amount 100000 less fee 2900 gives credit 97100. Its currency code is MYR. Require the source currency and precision before converting, never assume the sample establishes an Indian fee rate. Preserve a separate null-UTR test. 08-282 to 08-285, 08-096

## 1. Business-type catalogue

**How to use the catalogue.** Each row is a proposed test scenario for finance design. It combines a documented capability or legal trigger with an example business from the brief. Revenue patterns, cost baskets, working-capital exposures, weekly questions and system mappings are hypotheses for interviews. Their prevalence, use by a particular firm and owner preference are **UNVERIFIED**. The evidence column supports the named examples and controls. It supplies no adoption rankings. Operations retain order fulfilment, scheduling, stock quantities, production, payroll calculation and clinical records.

**Conditional statutory checks beyond GST and TDS.** Apply the trigger across rows whenever present, irrespective of the example vertical. These are review prompts, never a comprehensive licence checklist.

| Code | Trigger and evidence to retain | Source |
|---|---|---|
| E | Covered employer. Reconcile EPFO ECR and challan, ESIC employer and employee amounts monthly where applicable. Headcount tests, wages and rates UNVERIFIED here. | 08-200, 08-201 |
| F | Food business. Check registration/licence. Turnover order from 1 April 2026 gives registration up to ₹1.5 crore, state above ₹1.5 through ₹50 crore, central above ₹50 crore. Validate special cases separately. | 08-106, 08-204 to 08-207 |
| D | Applicable drug supply. Preserve pointer to separate Schedule H1 supply register and three-year record rule. Patient detail stays upstream. | 08-198, 08-199 |
| R | Covered promoter under RERA §4(2)(l)(D). Ministry FAQ describes 70% of allottee receipts for construction and land in separate project account. Verify project scope and withdrawal documents. | 08-184 |
| B | Jeweller seeking BIS registration for hallmarked gold or silver. Store NSWS application and certificate reference. | 08-121 |
| X | Trade FEMA review by initiation date, resident status, remittance and service type. | 08-113 to 08-119 |
| I | Cross-border issue, note, transfer and annual investment reporting review. | 08-109 to 08-112 |
| N | Donations and foreign contributions. Legacy Form 10BD guidance exists. Verify current year equivalent. Secondary FC-4 guidance indicates 31 December, primary deadline **UNVERIFIED**. | 08-178, 08-185 |

All rows also inherit the covered-supplier payment review and any applicable audited-buyer reporting (08-259 to 08-265).

| Code | Business type | Revenue, document and billing flow | Costs and working capital | Operational source → accounting handoff or special treatment | Other statutory checks | Weekly owner view to test | Evidence |
|---|---|---|---|---|---|---|---|
| KR | Kirana and general retail | Counter, cash or UPI, optional neighbourhood credit. Bill → tender → day close | Goods and rent. Bridge replenishment to card clearing and customer tabs | GoFrugal register totals + GST summary → day journal, exception drill to bill | F for food | Till variance, tabs due, gross margin | 08-079, 08-080, 08-086 |
| RC | Retail chain and franchise | Separate owned-store sales from franchisee sales. Contract base → royalty invoice | Rent, merchandise, promotion sharing. Separate store float from franchise dues | GoFrugal outlets + store code → location P&L. Use F&Bos sales-base pattern for contract calculation, no inferred royalty API | E, F if food | Same-store contribution, missing closes, royalty base disputes | 08-197, 08-079, 08-168 |
| PH | Retail pharmacy | Prescription or counter bill → payment or tab, reversal tied to lot | Medicines and pharmacist payroll. Carry expiry recovery separately from saleable value | Marg breakage/expiry challan → bill offset or vendor credit. Keep patient register upstream | D, E | Expiring value, credit notes due, cash difference | 08-221, 08-198, 08-199 |
| PD | Pharma distributor | Credit supply by batch, scheme deduction and retailer returns | Supplier purchases and logistics. Receivables age while claims await approval | GoFrugal pharma claim + Bizom-style return register → supplier claim ageing, recoveries and customer credit | D where applicable | Debt by chemist, rejected claims, net margin after schemes | 08-222, 08-083, 08-085 |
| WH | FMCG and general wholesale | Dealer invoices on terms, amount collected across bills, discounts | Purchases, freight, incentives. Compare buyer days with supplier terms | Bizom collections + scheme file → allocate route deposits and track claim to credit note | F for food, E | Overdue dealers, open schemes, cash gap | 08-083, 08-084, 08-085 |
| ET | Electronics, hardware and textiles | Dealer credit or counter sale. Keep serial, roll or lot references for reversals | Goods and carriage. Hold back disputed warranty, quantity or shade deductions | DMS as in Bizom → return, credit, exception code and bill reference. Serial/roll feed needs validation | E | Unmatched returns, overdue buyers, margin by line | 08-083, 08-085, 08-079 |
| AC | Agri-commodity trader | Lot purchase and bulk resale, weight/quality adjustments, possible commission contract | Commodity cost, freight, brokerage. Fund time from lot purchase to buyer acceptance | Weigh-slip file + ERPNext-style partner basis → separate principal trades from fees, reconcile deductions | F if in scope. Market levies UNVERIFIED | Net realisation per lot, advances at risk, ageing | 08-193, 08-194, 08-083 |
| DM | Discrete manufacturer | B2B dispatch against order, credit invoice and warranty credit | Components, labour, overhead. Hold work in progress (WIP) until completion evidence | ERPNext work order and consumption values → WIP bridge, completion and variance journal | E | Unclosed WIP, order contribution, component cash needs | 08-192, 08-203 |
| PM | Process manufacturer | Batch output billed by measured quantity, quality credits | Inputs, energy, yield loss. Tie period costs to output and residual WIP | Production batch control + ERPNext consumption → approved yield, scrap and joint-cost allocation | F if food, E | Yield variance in ₹, unallocated cost, receivable exposure | 08-192, 08-106 |
| JW | Job worker or principal outsourcing work | Service challan → processing fee, or external processing invoice on principal side | Labour, power, outside processing. Distinguish customer material from owned costs | ERPNext subcontracting document + return acknowledgement → processing accrual and material value bridge | E | Unbilled jobs, open material acknowledgements, subcontractor due | 08-099, 08-192 |
| HT | Hotel, resort or homestay | Reservation deposit → folio → checkout, corporate credit or OTA remittance | Rooms payroll, linen and commissions. Bridge advance liabilities and unsettled agent balances | Hotelogix cashier report → post tender, advance, settlement and refund separately, attach folio reference | F for food, E | Unapplied deposits, agency debt, contribution per occupied room | 08-161, 08-162, 08-082 |
| RQ | Restaurant, QSR or cloud kitchen | Counter bill or delivery order → tender or aggregator payout, void/refund | Food, kitchen wages, platform charges. Bridge delivery receivable to payout | Petpooja tender + UrbanPiper/Swiggy/Zomato payout pattern → reconcile order, store and bank net | F, E | Net by channel, missing orders, food cost, voids | 08-081, 08-082, 08-086, 08-171, 08-172 |
| SG | Salon and gym | Per visit, package or membership. Receipt → redemption or refund | Staff incentives, rent and consumables. Track unused prepaid balances | Zenoti salon close → split cash, tips, gift and membership redemptions. Gym adaptation proposed | E | Unused package value, collections, commissions payable | 08-100, 08-101, 08-193 |
| CL | Outpatient clinic | Consultation fee, advance or follow-up receipt | Clinician fees, rent, supplies. Allocate patient credits without copying clinical files | Practo Ray payment report → pseudonymous account, receipt, invoice and residual advance | E. Clinical licences UNVERIFIED | Unsettled advances, practitioner collections, missing receipts | 08-087, 08-088 |
| HL | Hospital and diagnostic lab | Episode deposit, itemised bill, payer split, insurance or institutional claim | Drugs, reagents, salaries and equipment. Age claim, denial and patient portions separately | Bahmni/Odoo bill + CrelioHealth-style claim reference → payer subledger and allowed adjustment | D for relevant dispensing, E | Claim ageing, short pays, unallocated deposits | 08-102, 08-103, 08-104, 08-202 |
| SC | School and coaching centre | Term or course fee demand, instalment, concession, refund | Teachers, leases, transport. Match intake receipts to service periods | Fedena paid/due fee items → student token, batch and fee component balances | E. Charity rules only after entity review | Arrears by cohort, cash for payroll, concessions | 08-089, 08-090, 08-187 |
| IT | IT services firm | Time and material or fixed milestones, export invoicing | Staff and subcontractors. Approved time → unbilled amount → invoice → FX collection | Zoho Books project time or ERPNext activity rates → project cost and billable time control | X for exports, E | Unbilled hours, utilisation, receipts due by currency | 08-097, 08-098, 08-203, 08-115 |
| SA | SaaS startup | Subscription in advance, usage and credits. Separate bill, collection and recognition | Cloud, payroll, acquisition. Deferred service obligations and financing runway | Chargebee RevRec journal + Razorpay recon + EquityList award register → three independent tie-outs | X for exports, I for investment, E | Recurring bridge, deferred balance, burn, runway | 08-169, 08-170, 08-094, 08-108, 08-186, 08-049 |
| DC | D2C and marketplace seller | Prepaid order, marketplace sale or COD. Link returns to order and payout | Product, shipping, ads, marketplace fees. Isolate reserves, COD and disputed deductions | Shopify CSV + Amazon.in fee basis + Razorpay → order-to-bank bridge. Require actual channel settlement file | F if food, X if exporting | Contribution after fees and returns, overdue remittances | 08-091, 08-092, 08-093, 08-094, 08-124 |
| PF | CA, law, architecture and consulting | Retainer, hourly bill or stage fee. Apply deposits to earned fees | Professional hours and reimbursables. Separate client funds and disbursements pending approval | Zoho project time plus engagement and expense file → fee, recovery and unbilled ledger | E, X if exporting. Professional restrictions UNVERIFIED | Realised rate, unbilled value, client advances | 08-097, 08-098, 08-203 |
| CT | Works contractor | Certified progress claim, mobilisation advance, retention release | Materials, subcontract work and labour. Fund uncertified work and retention separately | Site certificate + ERPNext project costs → stage invoice, advance recoupment and retention schedule | E. Construction levies UNVERIFIED | Certified versus billed, retention ageing, project cash gap | 08-203, 08-097, 08-099 |
| RE | Real estate developer | Booking money and stage calls, cancellation and settlement | Land, construction, finance. Ring-fence project cash and track eligible releases | Project booking ledger + bank statement → allottee balance and separate-account bridge | R, E | Project cash restrictions, collections versus calls, cost to finish | 08-184, 08-203 |
| TL | Transporter and logistics | Trip freight invoice, proof of delivery, part or consolidated payment | Diesel, hire and driver advances. Track delivered but unbilled and unsettled advances | FMS lorry receipt, POD and trip charges → invoice reference, driver settlement and trip P&L | E. Vehicle permits UNVERIFIED | Unbilled PODs, trip margin, outstanding advances | 08-166, 08-167 |
| TA | Travel agent | Booking receipt, service fee or commission, airline settlement and cancellation | Supplier tickets, booking fees and chargebacks. Separate collected client money from earned fees | TRAACS GDS/BSP reconciliation → ticket, refund authorisation and airline debit memo bridge | X on qualifying flows, E | Refund backlog, BSP exposure, net commission | 08-164, 08-165, 08-193 |
| EX | Exporter and importer | Foreign-currency invoice, advance, trade credit, partial remittances | Freight, goods, duties and FX. Match documentary balances to authorised dealer references | Shipping/bill-of-entry data + bank advice → invoice allocations, landed cost, FX and evidence register | X. Import deadlines UNVERIFIED | Overdue remittances, currency exposure, landed margins | 08-113, 08-114, 08-115, 08-119, 08-074 |
| NG | NGO and trust | Donation receipt, grant tranche or programme fee. Separate restricted inflows | Programme spending, payroll and overhead. Track restricted bank cash and unspent funds | Donor file + bank statement → fund, purpose, receipt and utilisation schedule | N, E | Free cash versus earmarked, grant spend, unsupported expenses | 08-178, 08-185, 08-032 |
| CB | Commission agent and broker | Deal completion → commission calculation and settlement, reversal if cancelled | Partner payouts, acquisition costs. Segregate pass-through funds from fee receivables | ERPNext partner basis + principal statement → commission receivable or supplier payable | E. Licence by asset class UNVERIFIED | Accrued versus confirmed fees, clawbacks, client balances | 08-193, 08-194 |
| JE | Jeweller | Metal plus making charge bill, old gold exchange and order deposit | Metal, making and finance. Link exchange credit to distinct purchase and valuation | Marg old gold purchase + invoice → net tender, purchase voucher and weight/value cross-check | B, E | Metal value exposure, making margin, open deposits | 08-105, 08-121 |
| PP | Petrol pump | Nozzle shift summary, cash/UPI/card or fleet credit | Fuel purchases, wages, handling differences. Reconcile shift and corporate debtor | FuelOps shift close → cash, digital clearing, credit and stock value variance | E. State fuel taxes UNVERIFIED | Cash shortage, fleet arrears, shift contribution | 08-163, 08-079 |
| AF | Agency and freelancer | Project retainer, hourly invoice, milestone or media spend recharge | Contractors, software and client outlay. Track deposits, billable costs and late clients | Timesheet + client expense file → Zoho-style bill proposal and receipt match | X if exporting, E if staffed | Unbilled time, ad advances, next cash-in date | 08-097, 08-098, 08-203, 08-115 |

## 2. Use-case frequency matrix

**Measured frequency is UNVERIFIED.** These labels are product design decisions for the specific catalogue cases. They describe the proposed place of a workflow in the default configuration. No opened survey cross-tabulated these workflows by business type.

- **core** means include in the standard path for the example, including a control needed at close even if used annually.
- **common** means enable when a recurring condition is present, such as employing staff, taking a loan, using an aggregator or accepting an advance.
- **rare** means leave off until a distinct operating model or event calls for it. The label never disables a legal obligation.

Read codes against table 1. Each row inherits the cited financial or sector evidence in table 3 plus the business scenario in table 1. For example, a salon redemption belongs in SG by design (08-101). A hotel can enable the same treatment for packages, while a pure trip-ledger TL example starts without it. A franchise pharmacy can combine RC and PH. Cross-cutting examples such as EX count once, so this exercise cannot be weighted by enterprise registrations.

| Use case | KR | RC | PH | PD | WH | ET | AC | DM | PM | JW | HT | RQ | SG | CL | HL | SC | IT | SA | DC | PF | CT | RE | TL | TA | EX | NG | CB | JE | PP | AF |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| U001 Legal book, currency and fiscal calendar | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core |
| U002 Chart, opening balances and journal validation | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core |
| U003 Counterparty identity and duplicate check | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core |
| U004 Source evidence and attachment index | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core |
| U005 Reversal with reason and approval history | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core |
| U006 Idempotent import and control totals | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core |
| U007 Location tags and outlet P&L | common | core | common | core | common | common | common | common | common | common | core | core | common | common | core | core | common | common | core | common | common | core | common | common | common | common | common | common | core | common |
| U008 GSTIN allocation under one PAN | common | core | common | core | core | common | common | core | core | common | core | core | common | common | core | common | common | common | core | common | common | core | core | common | core | common | common | common | common | common |
| U009 Group eliminations and consolidation | rare | core | rare | common | rare | rare | rare | common | common | rare | common | common | rare | rare | common | rare | common | common | common | rare | rare | common | rare | rare | rare | rare | rare | rare | rare | rare |
| U010 Invoice or receipt numbering | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core |
| U011 Sales or fund classification | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core |
| U012 Payment capture and allocation | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core |
| U013 Refund and credit adjustment | core | core | core | core | core | core | core | core | core | common | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | common | common | core | core | common |
| U014 Unallocated receipt resolution | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core |
| U015 Receivable due dates and ageing | common | core | common | core | core | core | core | core | core | core | core | common | common | common | core | core | core | core | core | core | core | core | core | core | core | common | core | core | common | core |
| U016 Collection follow-up queue | common | common | common | core | core | core | core | core | core | core | common | common | common | common | core | core | core | core | core | core | core | core | core | core | core | common | core | core | common | core |
| U017 Counter tender reconciliation | core | core | core | rare | rare | common | rare | rare | rare | rare | core | core | core | core | core | common | rare | rare | common | rare | rare | rare | rare | common | rare | common | rare | core | core | rare |
| U018 Advance receipt and application | common | common | common | common | common | common | common | common | common | common | core | common | core | core | core | core | core | core | common | core | core | core | common | core | core | common | common | core | common | core |
| U019 Write-off proposal and dispute hold | common | common | common | core | core | core | common | core | common | common | common | common | common | common | core | common | common | common | core | common | core | core | common | core | core | common | common | common | common | common |
| U020 Supplier invoice or expense capture | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core |
| U021 Duplicate payable detection | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core |
| U022 Cost and tax split | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core |
| U023 Due list and payment approval | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core |
| U024 Disbursement and bill matching | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core |
| U025 Supplier statement tie-out | core | core | core | core | core | core | core | core | core | core | core | core | common | common | core | common | common | common | core | common | core | core | core | core | core | common | common | core | core | common |
| U026 PO, receipt and invoice matching | common | core | core | core | core | core | core | core | core | core | core | core | rare | rare | core | common | common | rare | core | rare | core | core | common | rare | core | common | rare | core | core | rare |
| U027 Vendor advance settlement | common | common | common | common | common | common | core | core | core | core | core | common | common | common | common | common | common | common | common | common | core | core | core | core | core | common | common | core | common | common |
| U028 Scheme and promotional claims | common | common | common | core | core | core | rare | rare | rare | rare | rare | common | rare | rare | rare | rare | rare | rare | common | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare |
| U029 Receipt capture and expense coding | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core |
| U030 Employee claim and reimbursement | common | core | common | core | common | common | common | core | core | common | core | common | common | common | core | common | core | core | common | core | core | core | core | core | core | core | common | common | common | common |
| U031 Petty cash and float close | core | core | core | common | common | common | core | common | common | core | core | core | core | core | core | core | common | common | common | common | core | common | core | common | common | common | common | core | core | common |
| U032 Bank feed or statement file | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core |
| U033 Match deposits and withdrawals | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core |
| U034 Bank charges and interest split | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core |
| U035 Unmatched items and reconciliation signoff | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core |
| U036 Available funds and upcoming dues | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core |
| U037 Gateway UTR and payout bridge | common | core | common | common | common | common | common | common | common | common | core | core | core | common | common | common | common | core | core | common | common | common | common | core | common | common | common | common | common | common |
| U038 Card disputes and processor reserves | rare | common | common | rare | rare | rare | rare | rare | rare | rare | core | common | common | common | common | common | common | core | core | rare | rare | rare | rare | core | rare | rare | rare | common | common | rare |
| U039 Payroll accrual and clearing | common | core | core | core | core | core | core | core | core | core | core | core | core | common | core | core | core | core | core | core | core | core | core | core | core | core | common | core | core | common |
| U040 Contribution liability and challan match | common | core | common | core | common | common | common | core | core | common | core | core | common | common | core | core | core | core | core | common | core | core | core | common | core | common | common | common | common | common |
| U041 Tips, incentives and commission splits | rare | common | common | common | common | rare | rare | rare | rare | rare | common | common | core | common | common | rare | common | common | rare | rare | rare | rare | rare | common | rare | rare | core | common | rare | common |
| U042 Capital versus expense review | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core |
| U043 Asset register and depreciation schedules | core | core | core | core | core | core | common | core | core | common | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | common | core | core | common |
| U044 Disposal and gain or loss journal | common | common | common | common | common | common | common | core | core | common | core | common | common | common | core | core | common | common | common | common | common | core | core | common | common | common | common | common | core | common |
| U045 Tax applicability and dated rule selection | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core |
| U046 Tax evidence register and reminders | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core |
| U047 Output tax summary and adjustments | core | core | core | core | core | core | core | core | core | core | core | core | core | common | common | common | core | core | core | core | core | core | core | core | core | common | core | core | common | core |
| U048 Input tax reconciliation queue | common | core | core | core | core | core | core | core | core | core | core | core | core | common | common | common | core | core | core | core | core | core | core | core | core | common | core | core | common | core |
| U049 Withholding payable or receivable control | common | common | common | core | core | common | common | core | core | core | core | common | common | common | core | core | core | core | core | core | core | core | core | core | core | core | core | common | common | core |
| U050 Subledger to general ledger controls | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core |
| U051 Accrual and prepayment review | common | core | common | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | common | core | core | common |
| U052 Trial balance validation | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core |
| U053 Period lock and approved reopen | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core |
| U054 Financial statements and comparatives | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core |
| U055 Audit export and change log | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core |
| U056 Weekly owner cash and exception view | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core |
| U057 Revenue, cost and margin by dimension | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | core | common | core | core | core | core |
| U058 Budget and variance by responsibility | common | core | common | common | common | common | common | core | core | common | core | core | common | common | core | core | core | core | core | common | core | core | core | common | common | core | common | common | common | common |
| U059 Rolling cash forecast | common | core | common | core | core | core | core | core | core | core | core | core | common | common | core | core | core | core | core | core | core | core | core | core | core | core | common | core | core | core |
| U060 Scenario and funding sensitivity | common | common | common | common | common | common | common | core | core | common | core | common | common | common | common | common | core | core | core | common | common | core | common | common | core | common | common | common | common | common |
| U061 Cash credit or overdraft utilisation | common | common | common | core | core | core | core | core | core | common | common | common | common | common | common | common | common | common | common | common | core | common | common | common | core | common | common | core | core | common |
| U062 Stock and debtor statement for lender | common | common | common | core | core | core | core | core | core | rare | common | rare | rare | rare | rare | rare | rare | rare | common | rare | common | common | rare | rare | core | rare | rare | core | common | rare |
| U063 Principal, interest and loan schedule | common | common | common | common | common | common | common | core | core | common | core | common | common | common | core | core | common | common | common | common | core | core | core | common | common | common | common | common | core | common |
| U064 Covenant and lender submission pack | common | common | common | core | core | common | common | core | core | common | core | common | common | common | common | common | common | common | common | common | core | core | core | common | core | common | common | common | common | common |
| U065 CGTMSE guarantee evidence | common | common | common | common | common | common | common | common | common | common | common | common | common | common | common | common | common | common | common | common | common | common | common | common | common | common | common | common | common | common |
| U066 Invoice discount or TReDS assignment | rare | rare | rare | common | common | common | common | common | common | common | rare | rare | rare | rare | rare | rare | common | rare | rare | common | common | rare | common | rare | common | rare | rare | rare | rare | common |
| U067 AA consent and GST loan file | common | common | common | common | common | common | common | common | common | common | common | common | common | common | common | common | common | common | common | common | common | common | common | common | common | common | common | common | common | common |
| U068 External cost of sales and stock value | core | core | core | core | core | core | core | core | core | common | core | core | common | common | core | common | rare | rare | core | rare | core | common | common | rare | core | rare | rare | core | core | rare |
| U069 Batch, expiry and breakage credits | common | common | core | core | common | rare | common | rare | common | rare | common | common | rare | rare | common | rare | rare | rare | common | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare |
| U070 WIP bridge and completion variance | rare | rare | rare | rare | rare | common | common | core | core | core | rare | rare | rare | rare | rare | rare | common | rare | rare | common | core | core | rare | rare | rare | rare | rare | common | rare | common |
| U071 Yield, scrap and by-product allocation | rare | rare | rare | rare | rare | rare | common | common | core | common | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | common | rare | rare |
| U072 Customer-owned material and job charges | rare | rare | rare | rare | rare | common | rare | common | common | core | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | common | rare | rare | rare | rare | rare | rare | common | rare | rare |
| U073 Franchise royalty base and settlement | rare | core | rare | rare | rare | rare | rare | rare | rare | rare | common | common | common | rare | common | common | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare |
| U074 Folio to checkout deposit bridge | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | core | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare |
| U075 Food aggregator order-to-net clearing | common | common | rare | rare | rare | rare | rare | rare | rare | rare | common | core | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare |
| U076 Package redemption liability | rare | common | rare | rare | rare | rare | rare | rare | rare | rare | common | common | core | common | common | common | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare |
| U077 Patient or payer split and denial | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | common | core | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare |
| U078 Student batch fee and concession | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | core | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare |
| U079 Gold exchange purchase offset | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | core | rare | rare |
| U080 Nozzle shift cash and fleet balance | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | core | rare |
| U081 Time and cost recovery | rare | rare | rare | rare | rare | rare | rare | rare | rare | common | rare | rare | rare | rare | rare | rare | core | common | rare | core | common | common | rare | rare | rare | rare | common | rare | rare | core |
| U082 Milestone billing and unbilled work | rare | rare | rare | rare | rare | rare | rare | common | rare | common | rare | rare | rare | rare | rare | rare | core | common | rare | core | core | core | common | rare | common | rare | rare | rare | rare | core |
| U083 Retention and mobilisation deductions | rare | rare | rare | rare | rare | rare | rare | common | rare | common | rare | rare | rare | rare | rare | rare | common | rare | rare | common | core | common | rare | rare | rare | rare | rare | rare | rare | rare |
| U084 Separate project account movements | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | core | rare | rare | rare | rare | rare | rare | rare | rare |
| U085 Subscription obligations and revenue release | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | common | rare | rare | common | common | core | rare | common | rare | rare | rare | rare | rare | rare | rare | rare | rare | common |
| U086 Marketplace deductions and COD | common | common | common | rare | rare | common | rare | rare | rare | rare | rare | common | rare | rare | rare | rare | rare | rare | core | rare | rare | rare | rare | rare | rare | rare | rare | common | rare | rare |
| U087 Recurring revenue cohort bridge | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | common | rare | rare | rare | common | core | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | common |
| U088 Foreign currency and realisation bridge | rare | rare | rare | common | common | common | common | common | common | rare | common | rare | rare | rare | rare | rare | core | core | common | common | rare | rare | rare | common | core | rare | rare | common | rare | common |
| U089 Export declaration evidence and deadlines | rare | rare | rare | rare | rare | common | rare | common | common | rare | rare | rare | rare | rare | rare | rare | common | common | common | common | rare | rare | rare | rare | core | rare | rare | rare | rare | common |
| U090 Import landed cost allocation | rare | rare | rare | rare | common | common | rare | common | common | rare | rare | rare | rare | rare | rare | rare | rare | rare | common | rare | rare | rare | rare | rare | core | rare | rare | common | rare | rare |
| U091 Trip advances and proof of delivery | rare | rare | rare | common | common | rare | common | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | common | rare | rare | rare | core | rare | common | rare | rare | rare | rare | rare |
| U092 Ticket refund and airline adjustments | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | core | rare | rare | rare | rare | rare | rare |
| U093 Client funds versus commission | rare | rare | rare | rare | rare | rare | common | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | common | rare | rare | common | core | rare | rare | core | rare | rare | common |
| U094 Restricted fund and utilisation schedule | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | common | common | rare | rare | rare | rare | rare | rare | rare | rare | rare | core | rare | rare | rare | rare |
| U095 Donation certificate and foreign receipt file | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | common | common | rare | rare | rare | rare | rare | rare | rare | rare | rare | core | rare | rare | rare | rare |
| U096 Investor MIS, cash burn and runway | rare | common | rare | rare | rare | rare | rare | rare | rare | rare | rare | common | rare | rare | common | rare | common | core | common | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | common |
| U097 Financing round and cap table tie-out | rare | common | rare | rare | rare | rare | rare | rare | rare | rare | rare | common | rare | rare | common | rare | common | core | common | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare |
| U098 Option vesting and expense bridge | rare | common | rare | rare | rare | rare | rare | rare | rare | rare | rare | common | rare | rare | common | rare | common | core | common | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare |
| U099 FC-GPR, CN and FLA tracking | rare | common | rare | rare | rare | rare | rare | common | common | rare | common | rare | rare | rare | common | rare | common | common | common | rare | rare | common | rare | rare | common | rare | rare | rare | rare | rare |
| U100 Development expenditure evidence | rare | rare | rare | rare | rare | rare | rare | common | common | rare | rare | rare | rare | rare | rare | rare | common | core | common | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare | rare |
| U101 Startup deduction eligibility file | rare | rare | rare | rare | rare | rare | rare | common | common | rare | rare | common | rare | rare | common | rare | common | common | common | rare | rare | rare | common | rare | rare | rare | rare | rare | rare | rare |
| U102 Diligence evidence room | rare | common | rare | rare | rare | rare | rare | common | common | rare | common | common | rare | rare | common | rare | common | core | common | rare | rare | common | rare | rare | common | rare | rare | rare | rare | rare |

## 3. Derived universal core and sector packs

For each row count exact **core** cells only. Divide by 30 with equal weights. Include a row when the count is at least 24 (80%). Each U-number appears once below. Evidence identifies the basis for the workflow, without assigning measured frequency.

### Universal core · 38 use cases

| ID | Area | Workflow | Core types | Coverage | Evidence |
|---|---|---|---|---|---|
| U001 | Books | Legal book, currency and fiscal calendar | 30 | 100.00% | 08-031, 08-195, 08-236, 08-241 |
| U002 | Books | Chart, opening balances and journal validation | 30 | 100.00% | 08-031, 08-032, 08-236, 08-241 |
| U003 | Books | Counterparty identity and duplicate check | 30 | 100.00% | 08-033, 08-034, 08-236, 08-241 |
| U004 | Books | Source evidence and attachment index | 30 | 100.00% | 08-073, 08-087, 08-236, 08-241 |
| U005 | Books | Reversal with reason and approval history | 30 | 100.00% | 08-085, 08-165, 08-236, 08-241 |
| U006 | Books | Idempotent import and control totals | 30 | 100.00% | 08-081, 08-094, 08-236, 08-241 |
| U010 | Sales | Invoice or receipt numbering | 30 | 100.00% | 08-033, 08-087, 08-235 |
| U011 | Sales | Sales or fund classification | 30 | 100.00% | 08-032, 08-178, 08-235 |
| U012 | Sales | Payment capture and allocation | 30 | 100.00% | 08-033, 08-087, 08-235 |
| U013 | Sales | Refund and credit adjustment | 26 | 86.67% | 08-085, 08-162, 08-235 |
| U014 | Sales | Unallocated receipt resolution | 30 | 100.00% | 08-088, 08-096, 08-235 |
| U020 | Procurement | Supplier invoice or expense capture | 30 | 100.00% | 08-034, 08-082, 08-239, 08-245 |
| U021 | Procurement | Duplicate payable detection | 30 | 100.00% | 08-034, 08-085, 08-239, 08-245 |
| U022 | Procurement | Cost and tax split | 30 | 100.00% | 08-032, 08-103, 08-239, 08-245 |
| U023 | Procurement | Due list and payment approval | 30 | 100.00% | 08-034, 08-082, 08-239, 08-245 |
| U024 | Procurement | Disbursement and bill matching | 30 | 100.00% | 08-034, 08-083, 08-239, 08-245 |
| U029 | Expenses | Receipt capture and expense coding | 30 | 100.00% | 08-031, 08-082, 08-252 |
| U032 | Cash | Bank feed or statement file | 30 | 100.00% | 08-044, 08-164, 08-251 |
| U033 | Cash | Match deposits and withdrawals | 30 | 100.00% | 08-095, 08-161, 08-251 |
| U034 | Cash | Bank charges and interest split | 30 | 100.00% | 08-173, 08-174, 08-251 |
| U035 | Cash | Unmatched items and reconciliation signoff | 30 | 100.00% | 08-096, 08-171, 08-251 |
| U036 | Cash | Available funds and upcoming dues | 30 | 100.00% | 08-032, 08-049, 08-251 |
| U039 | People | Payroll accrual and clearing | 26 | 86.67% | 08-200, 08-201, 08-255, 08-256 |
| U042 | Assets | Capital versus expense review | 30 | 100.00% | 08-032, 08-188, 08-237, 08-253, 08-254 |
| U043 | Assets | Asset register and depreciation schedules | 26 | 86.67% | 08-032, 08-203, 08-237, 08-253, 08-254 |
| U045 | Compliance | Tax applicability and dated rule selection | 30 | 100.00% | 08-006, 08-204, 08-208, 08-242, 08-249 |
| U046 | Compliance | Tax evidence register and reminders | 30 | 100.00% | 08-032, 08-112, 08-242, 08-249 |
| U047 | Compliance | Output tax summary and adjustments | 25 | 83.33% | 08-080, 08-103, 08-242, 08-249 |
| U048 | Compliance | Input tax reconciliation queue | 24 | 80.00% | 08-080, 08-195, 08-242, 08-249 |
| U050 | Close | Subledger to general ledger controls | 30 | 100.00% | 08-032, 08-169, 08-236, 08-241 |
| U051 | Close | Accrual and prepayment review | 26 | 86.67% | 08-032, 08-187, 08-236, 08-241 |
| U052 | Close | Trial balance validation | 30 | 100.00% | 08-031, 08-032, 08-236, 08-241 |
| U053 | Close | Period lock and approved reopen | 30 | 100.00% | 08-031, 08-032, 08-236, 08-241 |
| U054 | Close | Financial statements and comparatives | 30 | 100.00% | 08-032, 08-236, 08-241 |
| U055 | Close | Audit export and change log | 30 | 100.00% | 08-031, 08-073, 08-236, 08-241 |
| U056 | Analysis | Weekly owner cash and exception view | 30 | 100.00% | 08-032, 08-163, 08-234 |
| U057 | Analysis | Revenue, cost and margin by dimension | 29 | 96.67% | 08-091, 08-167, 08-234 |
| U059 | Analysis | Rolling cash forecast | 25 | 83.33% | 08-032, 08-049, 08-234 |

### Sector packs · 64 use cases

Enable from business model, channel, instrument and legal applicability. A zero means an event trigger across types, such as applying for a guarantee. Even if a pack is disabled, retain its identifiers on source evidence. Avoid a data migration when an owner opens another branch.

| ID | Area | Workflow | Core types | Coverage | Evidence |
|---|---|---|---|---|---|
| U007 | Books | Location tags and outlet P&L | 9 | 30.00% | 08-079, 08-197, 08-236, 08-241 |
| U008 | Books | GSTIN allocation under one PAN | 12 | 40.00% | 08-195, 08-196, 08-236, 08-241 |
| U009 | Books | Group eliminations and consolidation | 1 | 3.33% | 08-197, 08-195, 08-236, 08-241 |
| U015 | Sales | Receivable due dates and ageing | 23 | 76.67% | 08-073, 08-083, 08-235 |
| U016 | Sales | Collection follow-up queue | 21 | 70.00% | 08-083, 08-089, 08-235 |
| U017 | Sales | Counter tender reconciliation | 10 | 33.33% | 08-079, 08-161, 08-235 |
| U018 | Sales | Advance receipt and application | 14 | 46.67% | 08-088, 08-162, 08-235 |
| U019 | Sales | Write-off proposal and dispute hold | 10 | 33.33% | 08-085, 08-165, 08-235 |
| U025 | Procurement | Supplier statement tie-out | 21 | 70.00% | 08-085, 08-221, 08-239, 08-245 |
| U026 | Procurement | PO, receipt and invoice matching | 18 | 60.00% | 08-034, 08-099, 08-239, 08-245 |
| U027 | Procurement | Vendor advance settlement | 11 | 36.67% | 08-099, 08-165, 08-239, 08-245 |
| U028 | Procurement | Scheme and promotional claims | 3 | 10.00% | 08-084, 08-222, 08-239, 08-245 |
| U030 | Expenses | Employee claim and reimbursement | 15 | 50.00% | 08-032, 08-203, 08-252 |
| U031 | Expenses | Petty cash and float close | 15 | 50.00% | 08-100, 08-163, 08-252 |
| U037 | Cash | Gateway UTR and payout bridge | 7 | 23.33% | 08-094, 08-095, 08-251 |
| U038 | Cash | Card disputes and processor reserves | 4 | 13.33% | 08-092, 08-096, 08-251 |
| U040 | People | Contribution liability and challan match | 15 | 50.00% | 08-200, 08-201, 08-255, 08-256 |
| U041 | People | Tips, incentives and commission splits | 2 | 6.67% | 08-100, 08-194, 08-255, 08-256 |
| U044 | Assets | Disposal and gain or loss journal | 8 | 26.67% | 08-032, 08-237, 08-253, 08-254 |
| U049 | Compliance | Withholding payable or receivable control | 20 | 66.67% | 08-032, 08-166, 08-242, 08-249 |
| U058 | Analysis | Budget and variance by responsibility | 14 | 46.67% | 08-032, 08-084, 08-234 |
| U060 | Analysis | Scenario and funding sensitivity | 8 | 26.67% | 08-049, 08-173, 08-234 |
| U061 | Credit | Cash credit or overdraft utilisation | 10 | 33.33% | 08-173, 08-177, 08-240 |
| U062 | Credit | Stock and debtor statement for lender | 8 | 26.67% | 08-072, 08-073, 08-240 |
| U063 | Credit | Principal, interest and loan schedule | 9 | 30.00% | 08-174, 08-240 |
| U064 | Credit | Covenant and lender submission pack | 9 | 30.00% | 08-072, 08-074, 08-240 |
| U065 | Credit | CGTMSE guarantee evidence | 0 | 0.00% | 08-041, 08-122, 08-240 |
| U066 | Credit | Invoice discount or TReDS assignment | 0 | 0.00% | 08-035, 08-039, 08-240 |
| U067 | Credit | AA consent and GST loan file | 0 | 0.00% | 08-043, 08-219, 08-240 |
| U068 | Goods | External cost of sales and stock value | 17 | 56.67% | 08-091, 08-192, 08-192 |
| U069 | Goods | Batch, expiry and breakage credits | 2 | 6.67% | 08-221, 08-222, 08-192 |
| U070 | Goods | WIP bridge and completion variance | 5 | 16.67% | 08-099, 08-192, 08-192 |
| U071 | Goods | Yield, scrap and by-product allocation | 1 | 3.33% | 08-192, 08-192 |
| U072 | Goods | Customer-owned material and job charges | 1 | 3.33% | 08-099, 08-192 |
| U073 | Outlet | Franchise royalty base and settlement | 1 | 3.33% | 08-168, 08-197 |
| U074 | Outlet | Folio to checkout deposit bridge | 1 | 3.33% | 08-161, 08-162 |
| U075 | Outlet | Food aggregator order-to-net clearing | 1 | 3.33% | 08-171, 08-172 |
| U076 | Outlet | Package redemption liability | 1 | 3.33% | 08-101 |
| U077 | Outlet | Patient or payer split and denial | 1 | 3.33% | 08-087, 08-202 |
| U078 | Outlet | Student batch fee and concession | 1 | 3.33% | 08-089, 08-090 |
| U079 | Outlet | Gold exchange purchase offset | 1 | 3.33% | 08-105 |
| U080 | Outlet | Nozzle shift cash and fleet balance | 1 | 3.33% | 08-163 |
| U081 | Projects | Time and cost recovery | 3 | 10.00% | 08-098, 08-203 |
| U082 | Projects | Milestone billing and unbilled work | 5 | 16.67% | 08-097, 08-203 |
| U083 | Projects | Retention and mobilisation deductions | 1 | 3.33% | 08-203, 08-088 |
| U084 | Projects | Separate project account movements | 1 | 3.33% | 08-184 |
| U085 | Digital | Subscription obligations and revenue release | 1 | 3.33% | 08-169, 08-186 |
| U086 | Digital | Marketplace deductions and COD | 1 | 3.33% | 08-091, 08-093 |
| U087 | Digital | Recurring revenue cohort bridge | 1 | 3.33% | 08-169 |
| U088 | Trade | Foreign currency and realisation bridge | 3 | 10.00% | 08-113, 08-115, 08-244 |
| U089 | Trade | Export declaration evidence and deadlines | 1 | 3.33% | 08-115, 08-119, 08-244 |
| U090 | Trade | Import landed cost allocation | 1 | 3.33% | 08-113, 08-244 |
| U091 | Trade | Trip advances and proof of delivery | 1 | 3.33% | 08-166, 08-167, 08-244 |
| U092 | Trade | Ticket refund and airline adjustments | 1 | 3.33% | 08-164, 08-165, 08-244 |
| U093 | Trade | Client funds versus commission | 2 | 6.67% | 08-193, 08-194, 08-244 |
| U094 | Funds | Restricted fund and utilisation schedule | 1 | 3.33% | 08-178, 08-185 |
| U095 | Funds | Donation certificate and foreign receipt file | 1 | 3.33% | 08-178, 08-185 |
| U096 | Capital | Investor MIS, cash burn and runway | 1 | 3.33% | 08-049, 08-257 |
| U097 | Capital | Financing round and cap table tie-out | 1 | 3.33% | 08-065, 08-107, 08-257 |
| U098 | Capital | Option vesting and expense bridge | 1 | 3.33% | 08-108, 08-217, 08-257 |
| U099 | Capital | FC-GPR, CN and FLA tracking | 0 | 0.00% | 08-109, 08-110, 08-112, 08-257 |
| U100 | Capital | Development expenditure evidence | 1 | 3.33% | 08-188, 08-216, 08-257 |
| U101 | Capital | Startup deduction eligibility file | 0 | 0.00% | 08-209, 08-210, 08-257 |
| U102 | Capital | Diligence evidence room | 1 | 3.33% | 08-107, 08-073, 08-257 |

**Sensitivity.** Input tax reconciliation sits at 24/30. One downgrade moves it out. Receivable due dates and ageing sit at 23/30. One upgrade brings them in. Ship optional ageing on the same open-item ledger as receipt allocation so that a cash retailer can start granting credit without changing systems. Test these two boundaries first. Reclassify using observed invoice terms, channel mix and overdue samples before sizing engineering effort.

## 4. Market statistics

The percentage column specifies its own base. Calculations divide the displayed count by the indicated denominator and round to two decimals unless marked published. One lakh = 100,000 and one crore = 10,000,000 in the arithmetic below.

| Observation | Population or measure | Count or value | Share or scope | Claims |
|---|---|---|---|---|
| 2013–14 | Sixth Economic Census, operating establishments | 58.5 million | Rounded historical level | 08-023 |
| Jul 2015–Jun 2016 | NSS 73, eligible unincorporated MSMEs | 633.88 lakh | Historical base | 08-016 |
| 2015–16 | NSS · Manufacturing | 196.65 lakh | 31% published | 08-017 |
| 2015–16 | NSS · Trade | 230.35 lakh | 36% published | 08-018 |
| 2015–16 | NSS · Other services | 206.85 lakh | 33% published | 08-019 |
| 2015–16 | NSS · Electricity | 0.03 lakh | 0% published | 08-020 |
| 2015–16 | NSS · Micro | 630.52 lakh | 99.47% | 08-021 |
| 2015–16 | NSS · Small | 3.31 lakh | 0.52% | 08-021 |
| 2015–16 | NSS · Medium | 0.05 lakh | 0.01% | 08-021 |
| 2015–16 | NSS · Proprietary | 608.41 lakh | 95.98% published | 08-022 |
| Dec 2020 | Udyam II · proprietorship | — | >78% published | 08-052 |
| Mar 2021 | Udyam III · proprietorship / partnership / private limited | — | >86% / 8% / 6.5% narrative only | 08-232, 08-233 |
| Jan–Dec 2025 | ASUSE · unincorporated non-agricultural manufacturing, trade, other services excluding construction | 7.92 crore establishments | 39.4% use internet | 08-024, 08-025, 08-026 |
| Jan–Dec 2025 | ASUSE workers | 12.81 crore | Different unit | 08-027 |
| 31 Jan 2026 | Udyam including UAP | 7,61,12,097 | Activity and size base | 08-001 |
| 31 Jan 2026 | ↳ Manufacturing | 1,59,56,949 | 20.97% | 08-002 |
| 31 Jan 2026 | ↳ Services | 2,72,74,600 | 35.83% | 08-003 |
| 31 Jan 2026 | ↳ Trading | 3,28,80,548 | 43.20% | 08-004 |
| 31 Jan 2026 | ↳ Micro | 7,55,86,593 | 99.31% | 08-005 |
| 31 Jan 2026 | ↳ Small | 4,88,688 | 0.64% | 08-005 |
| 31 Jan 2026 | ↳ Medium | 36,816 | 0.05% | 08-005 |
| 26 Dec 2026 | Udyam including UAP | 10,52,79,773 | Activity and size base | 08-053 |
| 26 Dec 2026 | ↳ Manufacturing | 2,05,62,425 | 19.53% | 08-059 |
| 26 Dec 2026 | ↳ Services | 4,12,83,046 | 39.21% | 08-060 |
| 26 Dec 2026 | ↳ Trading | 4,34,34,244 | 41.26% | 08-061 |
| 26 Dec 2026 | ↳ Micro | 10,46,89,400 | 99.44% | 08-056 |
| 26 Dec 2026 | ↳ Small | 5,48,161 | 0.52% | 08-057 |
| 26 Dec 2026 | ↳ Medium | 42,212 | 0.04% | 08-058 |
| 26 Dec 2026 | Udyam / UAP components | 5,75,30,066 / 4,77,49,707 | 54.64% / 45.36% | 08-054, 08-055 |
| Through Mar 2026 | GSTN p26 · revenue by constitution, count column | 2,15,70,358 | Constitution base | 08-226 |
| Through Mar 2026 | ↳ Proprietorship | 1,72,44,218 | 79.94% | 08-227 |
| Through Mar 2026 | ↳ Partnership | 21,96,366 | 10.18% | 08-228 |
| Through Mar 2026 | ↳ LLP | 2,38,123 | 1.10% | 08-229 |
| Through Mar 2026 | ↳ Private limited company | 13,94,751 | 6.47% | 08-230 |
| Through Mar 2026 | ↳ Public limited company | 1,04,905 | 0.49% | 08-231 |
| Through Mar 2026 | ↳ Society, club, trust, AOP | 1,85,078 | 0.86% | 08-291 |
| Through Mar 2026 | ↳ HUF | 1,22,600 | 0.57% | 08-292 |
| 30 Jun 2026 | GSTN p3 · proprietorship in active base | — | 76.9% | 08-289 |
| May 2026 | GST taxpayers · PIB | 1.65 crore | Rounded | 08-028 |
| 30 Jun 2026 | GSTN p5 · all active / normal | 1,67,14,646 / 1,48,70,332 | 88.97% normal | 08-223, 08-224 |
| Jun 2026 | GSTN p4 · active chart | 1,67,12,262 | Excludes UIN (08-287) | 08-225 |
| 30 Sep 2026 | MSME credit at scheduled commercial banks | ₹42.89 lakh crore | Outstanding balance | 08-015 |
| 30 Nov 2026 | URP + UAP cumulative registered / deregistered | 10,26,78,837 / 6,31,826 | Separate flows since 1 Jul 2020 | 08-012, 08-013, 08-014 |
| 30 Nov 2026 | MCA active companies / active LLPs | 22,23,344 / 5,49,464 | Corporate registers, all sizes | 08-050, 08-051 |
| Dec 2026 review | DPIIT-recognised startups | >2.6 lakh | >45% have a woman director or partner | 08-029, 08-030 |

### State and union territory distribution

Gross registrations in the ministry annexure for 1 July 2020 through 30 November 2026, denominator 10,26,78,837 (08-012, 08-013). Rank uses unrounded counts. The 36 rows reconcile to that denominator. No deregistration adjustment or extrapolation to December.

| Rank | State or UT as reported | Registrations | Share | Claim |
|---|---|---|---|---|
| 1 | Maharashtra | 1,27,68,750 | 12.44% | 08-144 |
| 2 | Uttar Pradesh | 1,19,76,606 | 11.66% | 08-158 |
| 3 | Tamil Nadu | 77,68,298 | 7.57% | 08-154 |
| 4 | West Bengal | 69,05,865 | 6.73% | 08-160 |
| 5 | Karnataka | 63,16,991 | 6.15% | 08-139 |
| 6 | Madhya Pradesh | 62,02,293 | 6.04% | 08-143 |
| 7 | Rajasthan | 59,57,710 | 5.80% | 08-152 |
| 8 | Bihar | 57,50,938 | 5.60% | 08-129 |
| 9 | Gujarat | 55,03,629 | 5.36% | 08-134 |
| 10 | Telangana | 51,99,356 | 5.06% | 08-155 |
| 11 | Andhra Pradesh | 50,96,773 | 4.96% | 08-126 |
| 12 | Odisha | 33,46,216 | 3.26% | 08-149 |
| 13 | Haryana | 27,68,754 | 2.70% | 08-135 |
| 14 | Punjab | 26,60,433 | 2.59% | 08-151 |
| 15 | Kerala | 24,26,848 | 2.36% | 08-140 |
| 16 | Assam | 22,82,720 | 2.22% | 08-128 |
| 17 | Delhi | 20,81,328 | 2.03% | 08-132 |
| 18 | Jharkhand | 20,43,111 | 1.99% | 08-138 |
| 19 | Chhattisgarh | 17,35,419 | 1.69% | 08-131 |
| 20 | Jammu And Kashmir | 10,44,018 | 1.02% | 08-137 |
| 21 | Uttarakhand | 8,83,697 | 0.86% | 08-159 |
| 22 | Himachal Pradesh | 4,53,970 | 0.44% | 08-136 |
| 23 | Tripura | 3,75,223 | 0.37% | 08-157 |
| 24 | Manipur | 2,27,244 | 0.22% | 08-145 |
| 25 | Goa | 1,63,762 | 0.16% | 08-133 |
| 26 | Puducherry | 1,35,972 | 0.13% | 08-150 |
| 27 | Chandigarh | 1,17,240 | 0.11% | 08-130 |
| 28 | Meghalaya | 1,11,672 | 0.11% | 08-146 |
| 29 | Nagaland | 93,641 | 0.09% | 08-148 |
| 30 | Mizoram | 69,460 | 0.07% | 08-147 |
| 31 | Arunachal Pradesh | 67,538 | 0.07% | 08-127 |
| 32 | Sikkim | 45,479 | 0.04% | 08-153 |
| 33 | The Dadra And Nagar Haveli And Daman And Diu | 45,081 | 0.04% | 08-156 |
| 34 | Andaman And Nicobar Islands | 26,649 | 0.03% | 08-125 |
| 35 | Ladakh | 23,285 | 0.02% | 08-141 |
| 36 | Lakshadweep | 2,868 | 0.00% | 08-142 |

### Invoice workload by turnover

GSTN p13 groups by FY 2025–26 outward supply at GSTIN level. The invoice columns cover GSTR-1 for January to March 2026. The lowest slab excludes nil filers (08-293, 08-294). Use these published averages as workload fixtures, never as counts of every retail till slip or of distinct businesses. Design for sparse monthly entry, reviewable daily totals and resumable high-volume imports. Do not impose the sample maximum as a limit.

| Turnover slab (₹) | Taxpayers | Jan invoices | Feb invoices | Mar invoices | Published monthly mean per taxpayer | Claim |
|---|---|---|---|---|---|---|
| Upto 5 Lakhs (leaving aside Nil files) | 18,28,798 | 7,07,772 | 8,10,061 | 17,89,204 | 0.6 | 08-295 |
| 5 to 10 Lakhs | 9,05,171 | 11,13,710 | 11,72,069 | 23,05,205 | 1.7 | 08-296 |
| 10 to 20 Lakhs | 12,15,708 | 26,60,287 | 27,03,438 | 49,50,181 | 2.8 | 08-297 |
| 20 to 30 Lakhs | 8,58,678 | 28,54,794 | 28,88,393 | 48,90,658 | 4.1 | 08-298 |
| 30 to 40 Lakhs | 6,52,038 | 28,47,293 | 29,04,678 | 46,70,390 | 5.3 | 08-299 |
| 40 to 50 Lakhs | 5,18,217 | 28,08,244 | 28,23,523 | 44,74,678 | 6.5 | 08-300 |
| 50 to 70 Lakhs | 7,74,420 | 53,04,237 | 53,72,331 | 81,60,225 | 8.1 | 08-301 |
| 70 Lakh to 1 Crore | 7,89,985 | 73,84,794 | 74,14,018 | 1,07,70,813 | 10.8 | 08-302 |
| 1 Crore to 1.5 Crores | 7,96,536 | 1,07,99,732 | 1,08,35,397 | 1,47,49,906 | 15.2 | 08-303 |
| 1.5 Crores to 2 Crores | 5,01,389 | 93,91,891 | 93,25,740 | 1,20,96,334 | 20.5 | 08-304 |
| 2 Crores to 3 Crores | 5,90,591 | 1,55,06,866 | 1,54,09,239 | 1,89,32,678 | 28.1 | 08-305 |
| 3 Crores to 4 Crores | 3,54,996 | 1,28,81,894 | 1,26,94,839 | 1,48,60,050 | 38.0 | 08-306 |
| 4 Crores to 5 Crores | 2,53,590 | 1,14,17,467 | 1,12,16,225 | 1,24,71,873 | 46.1 | 08-307 |
| 5 Crores to 8 Crores | 3,90,852 | 2,33,22,475 | 2,28,78,564 | 2,46,14,454 | 60.4 | 08-308 |
| 8 Crores to 10 Crores | 1,57,784 | 1,21,39,565 | 1,17,91,607 | 1,24,20,798 | 76.8 | 08-309 |
| 10 Crores to 20 Crores | 3,46,241 | 3,59,44,616 | 3,51,89,179 | 3,65,25,768 | 103.6 | 08-310 |
| 20 Crores to 50 Crores | 2,35,221 | 4,03,93,737 | 3,93,47,747 | 4,10,45,318 | 171.2 | 08-311 |
| 50 Crores to 100 Crores | 79,873 | 2,39,06,943 | 2,36,14,950 | 2,51,89,391 | 303.4 | 08-312 |
| 100 Crores to 500 Crores | 63,963 | 4,58,47,916 | 4,74,65,151 | 5,47,82,631 | 771.8 | 08-313 |
| Above 500 Crores | 16,194 | 9,57,10,538 | 10,92,34,757 | 12,94,32,387 | 6,882.7 | 08-314 |
| GRAND TOTAL | 1,13,30,245 | 36,29,44,771 | 37,50,91,906 | 43,91,32,942 | 34.6 | 08-315 |

## Conflicts and unknowns

| Issue | Evidence and attempts | Resolution for this specification |
|---|---|---|
| Live Udyam counts | National display total 10,52,79,773. Its three activity counts sum to 10,52,79,715, leaving 58. Size counts reconcile. The separate undated state view moved by four during checking and showed 10,53,06,174 on the later retrieval. 08-053 to 08-062 | The national display carries a 26 December label. Use its own denominator for indicative shares, leaving the residual unexplained. Prefer the dated annual report and parliamentary statement for repeatable comparisons. Live counts may drift. |
| Annual report versus historical ownership | Bulletin II says above 78% proprietary, Bulletin III above 86%. Different dates and uncertain chart extraction preclude a precise change calculation. 08-052, 08-232, 08-233 | **UNVERIFIED** current Udyam legal-form proportions after checking ministry reports and registration bulletins. Use the GSTN constitution table only for its own denominator. No inferred four-way ownership split of all SMEs. |
| GSTN registration totals | June chart is 2,384 below the p5 state total. The normal column accounts for only one class. 08-223 to 08-225 | Prefer p5 all-types total because the state table labels the columns and separates registration classes. The chart explicitly excludes UIN. The 2,384 UIN holders account for the entire gap (08-287, 08-288). Use 76.9% for active proprietorship share (08-289). Keep the p26 revenue table separate, with status on 30 June for return periods through March (08-290). |
| Branch and registration multiplicity | Searched GST portal material, GSTN statistical report and government parliamentary sources for a unique-PAN histogram and branch counts. Legal capacity to hold multiple registrations does not quantify it. 08-195, 08-196 | **UNVERIFIED** India-wide share with multiple GSTINs, multiple premises or multiple companies. Do not subtract one registration dataset from another to estimate it. |
| Survey detail | Opened ASUSE press release and checked for an activity-by-ownership distribution. Tried MoSPI census highlights, which led to an archive page, and obtained the sixth census level from PIB. 08-023 to 08-027 | **UNVERIFIED** newer census comparison and ASUSE 2025 establishment cross-tab by activity and ownership. No substitution of value-added shares for establishment shares. |
| §140 turnover | Earlier departmental page gives ₹100 crore, amended text gives ₹300 crore with substitution dated 1 April 2026. 08-182, 08-210, 08-211 | The version carrying the amendment footnote controls. Preserve the earlier page as conflict evidence. **UNVERIFIED** transition mechanics for previous claims under 80-IAC after checking the older startup portal guidance and current provision. |
| Payment clock | PIB illustration uses 45 days. The statute distinguishes the written-term cap, no-agreement path and objections. 08-245 to 08-247, 08-259 to 08-264 | Prefer §§2(b), 15 and 16 of the consolidated Act. Do not start all clocks on supplier invoice date. |
| Accounting policies | MCA PDF links for Ind AS 102, 38 and 115 were inaccessible in the initial attempts. ICAI-hosted 115, educational material for 38 and training slides for 102 supplemented by a **secondary** Taxmann reproduction were available. 08-186 to 08-191, 08-212 to 08-218 | Training material informs review prompts. Entity-specific applicability, grant expense exceptions, SAFE classification, CCPS liability/equity split and final journal policy remain **UNVERIFIED**. The vendor example in 08-286 uses ASC 606. Apply the applicable Indian policy independently. |
| Charities | Tried the FCRA FAQ, its official PDF and MHA searches. Official text could not be reopened through those routes. The FC-4 annual deadline is from a **secondary** compliance guide. The income-tax portal FAQ names 10BD under older provisions. 08-178, 08-185 | **UNVERIFIED** operative FC-4 exceptions and 2026 donation form mapping. Block automated filing from legacy form names alone. |
| Sector specificity | Inspected the operational reports cited in table 1 and sector regulator pages for food, pharmacy, jewellery and real estate. Lab insurance example is US-facing. Salon evidence is used for a gym scenario. Reviewed CBIC fuel FAQ but could not establish a December state rate table. 08-100, 08-101, 08-121, 08-184, 08-198, 08-202, 08-204 | **UNVERIFIED** current local licences, sector payroll coverage, fuel VAT, mandi levies, construction cess, clinical and professional limits, school fee rules, transport permits, broker rules and specific import deadlines. The selected sources cannot establish them. Require jurisdiction-specific review. |
| Systems and usage | Examined vendor documentation for products in table 1. It supplies examples of functionality and individual case studies. None establishes comparative installation shares or owner reporting preferences. | **UNVERIFIED** prevalence, exact field availability by version, named API rights, timing of reports and frequency of use. Validate with sample exports, redacted books and owner interviews. |
| Future effective dates | RBI identifies a 2027 commencement. Checked the cited amended §140 version and RBI dates separately. 08-175 to 08-177, 08-211 | Keep proposed rules off unless a binding effective date is known. A recurring filing falling in 2027 is not a newly announced change. |

## Product requirements derived

- MUST preserve entity, PAN, GSTIN, branch, channel and counterparty as distinct keys. Keep owner entry to a single default book until another dimension is needed. [08-022, 08-195, 08-196, 08-197]
- MUST expose identical validation and permissions for UI, API and MCP actions. Require entity, period, idempotency key, source ID, original and revision, currency, amount and evidence for each posting proposal. [08-081, 08-094, 08-124, 08-241]
- MUST restrict AI to producing evidence-linked suggestions until a scoped posting policy authorises the action. Require explicit approval for funds movement, filing, grant changes and period reopening. Log the actor and preview. [08-241, 08-252, 08-256, 08-257]
- MUST retain CSV and assisted manual entry alongside connectors, with duplicate detection shared across all paths. [08-026, 08-092, 08-094]
- MUST support bills, signed credits, partial receipts, advances, returns, allocations, write-offs and statement matching on both sides of the ledger. [08-083, 08-085, 08-088, 08-162]
- MUST reconcile processor events to bank deposits without losing gross amount, fees, refunds, credit, tax evidence, source currency or unresolved identifiers. [08-095, 08-096, 08-279 to 08-285]
- MUST keep operations external. Accept approved valuation, cost, payroll, claim and tender batches with balancing totals. Exclude patient and student detail beyond a financial link. [08-087, 08-089, 08-099, 08-192, 08-255]
- MUST distinguish receipt, invoice, earned amount, performance period and remaining service liability. Handle prepaid services and package redemptions without double revenue. [08-101, 08-169, 08-186, 08-187]
- MUST version rules by jurisdiction, effective interval, evidence and entity scope. Keep country-specific identifiers outside the common journal schema. [08-006, 08-113, 08-195, 08-204, 08-211]
- MUST check MSE acceptance, objections, written terms, disputed claims, separate interest and TReDS applicability. Preserve the routed invoice and disclosure trail. [08-259 to 08-270]
- MUST generate reconciled trial balance, statements, tax control totals, period locks and a read-only evidence pack that reproduces signed balances. [08-236, 08-241, 08-249, 08-253, 08-257]
- SHOULD offer a live owner view of available cash, bills due, unresolved receipts, margin after fees and sector exceptions with links to evidence. [08-049, 08-073, 08-091, 08-163]
- SHOULD import external lender templates and retain submitted snapshots. Block reuse of assigned invoices and calculate drawing power only from recorded sanction terms. [08-037, 08-072 to 08-075, 08-177]
- SHOULD model consent separately from ledger access, track data purpose and expiry, and require review before sharing banking or GST evidence. [08-043, 08-044, 08-219]
- SHOULD reconcile cap-table movements, award schedules, investor cash metrics, valuation evidence and FEMA events to original approvals. [08-049, 08-065 to 08-069, 08-107 to 08-112, 08-217]
- SHOULD preflight eligible-profit windows, project development gates and service export declarations. Escalate missing evidence or a conflicting tax version. [08-115 to 08-119, 08-179 to 08-183, 08-210 to 08-216]
- COULD generate a separate diligence workspace with expiring access, redacted copies, document index and signed cut-off. [08-257, 08-258]
- COULD let an owner compare cash under delayed collections, additional inventory funding and planned hiring without changing posted books. [08-049, 08-073, 08-234, 08-255]

## Sources

The [claim ledger](claims/08-sme-usecases.jsonl) contains 315 records from 96 distinct URLs. IDs resolve to page text or PDF text with layout whitespace normalised. A short numeric excerpt identifies a cell within the stated table. Category, scope and units appear in the claim and value. Dates are commencement or observation dates, with period end for closed survey periods. A null date means no exact applicable day was established. No publication date was substituted for an unknown commencement.

High confidence indicates direct support in the cited text. Medium flags a qualification such as changing data, historical compilation, training material or a single case. Low flags an unstable unconfirmed retrieval or secondary evidence awaiting authoritative confirmation. Official-vendor covers product documentation and first-party examples. Primary includes issuing bodies, survey agencies and framework owners. Recommendations and computed percentages inherit the cited inputs, without claiming independent observation.

### Quote audit

Two random draws selected 18 distinct URLs and six further distinct URLs from later claims. Direct reopened page-text matches were 08-031, 08-023, 08-084, 08-107, 08-121, 08-016, 08-079, 08-028, 08-090, 08-086, 08-095, 08-171, 08-123, 08-178, 08-196, 08-194, 08-276, 08-234, 08-249, 08-231. A browser recheck also matched 08-051 and 08-188. Dashboard retrieval confirmed 08-056 indirectly. The state figure in 08-062 moved on refresh. The later figure is retained at low confidence and excluded from state calculations. The original direct-page checks ignored query echoes and error messages.

### URL index

| # | Subject | Class | Opened source | Claim IDs |
|---|---|---|---|---|
| 1 | Udyam, Classification | primary | [www.msme.gov.in](<https://www.msme.gov.in/static/uploads/2026/05/1bfda06b460e72543530b40817573495.pdf?v=1790320973#page=38>) | 08-001, 08-002, 08-003, 08-004, 08-005, 08-006, 08-007, 08-008, 08-009 |
| 2 | Udyam, Credit | primary | [www.pib.gov.in](<https://www.pib.gov.in/PressReleasePage.aspx?PRID=2352290&lang=1&reg=48>) | 08-010, 08-011, 08-015 |
| 3 | Udyam, State registrations | primary | [www.pib.gov.in](<https://www.pib.gov.in/PressReleasePage.aspx?PRID=2352406&lang=1&reg=3>) | 08-012, 08-013, 08-014, 08-125, 08-126, 08-127, 08-128, 08-129, 08-130, 08-131, 08-132, 08-133, 08-134, 08-135, 08-136, 08-137, 08-138, 08-139, 08-140, 08-141, 08-142, 08-143, 08-144, 08-145, 08-146, 08-147, 08-148, 08-149, 08-150, 08-151, 08-152, 08-153, 08-154, 08-155, 08-156, 08-157, 08-158, 08-159, 08-160 |
| 4 | NSS | primary | [www.pib.gov.in](<https://www.pib.gov.in/PressReleasePage.aspx?PRID=1555596&lang=2&reg=48>) | 08-016 |
| 5 | NSS | primary | [www.msme.gov.in](<https://www.msme.gov.in/static/uploads/2025/06/59e26b1acf37ac7f1a4deeb6df86e18e.pdf#page=37>) | 08-017, 08-018, 08-019, 08-020, 08-021, 08-022 |
| 6 | Census | primary | [www.pib.gov.in](<https://www.pib.gov.in/PressReleasePage.aspx?PRID=1523906&lang=2&reg=48>) | 08-023 |
| 7 | ASUSE | primary | [www.pib.gov.in](<https://www.pib.gov.in/PressReleasePage.aspx?PRID=2244457&lang=1&reg=3>) | 08-024, 08-025, 08-026, 08-027 |
| 8 | GST | primary | [www.pib.gov.in](<https://www.pib.gov.in/PressReleasePage.aspx?PRID=2279318&lang=1&reg=3>) | 08-028 |
| 9 | DPIIT | primary | [www.pib.gov.in](<https://www.pib.gov.in/PressReleasePage.aspx?PRID=2352952&lang=1&reg=3>) | 08-029, 08-030 |
| 10 | Framework | primary | [www.apqc.org](<https://www.apqc.org/What-Is-Financial-Management>) | 08-031, 08-032 |
| 11 | Framework | official-vendor | [learn.microsoft.com](<https://learn.microsoft.com/en-us/dynamics365/guidance/business-processes/record-to-report-overview>) | 08-033, 08-034 |
| 12 | TReDS | primary | [rbi.org.in](<https://rbi.org.in/scripts/FS_Notification.aspx?Id=13526&Mode=0&fn=9>) | 08-035, 08-036, 08-037, 08-038, 08-039 |
| 13 | TReDS | primary | [www.rbi.org.in](<https://www.rbi.org.in/commonman/english/scripts/FAQs.aspx?Id=3138>) | 08-040, 08-076, 08-077, 08-078 |
| 14 | CGTMSE | primary | [www.cgtmse.in](<https://www.cgtmse.in/Default/ViewFile/?id=1742382157365_Circular+No.+2502024-25+5cr+to+10+cr.pdf&path=Circular#page=1>) | 08-041, 08-042 |
| 15 | Account aggregator | primary | [www.pib.gov.in](<https://www.pib.gov.in/PressReleaseIframePage.aspx?PRID=1990977&lang=2&reg=48>) | 08-043 |
| 16 | Account aggregator | primary | [www.pib.gov.in](<https://www.pib.gov.in/PressNoteDetails.aspx?ModuleId=3&NoteId=158599&lang=1&reg=5>) | 08-044 |
| 17 | FEMA | primary | [rbi.org.in](<https://rbi.org.in/scripts/FAQDisplay.aspx?Id=95>) | 08-045, 08-046, 08-047, 08-070, 08-071 |
| 18 | SAFE | primary | [www.ycombinator.com](<https://www.ycombinator.com/safe>) | 08-048 |
| 19 | Runway | official-vendor | [stripe.com](<https://stripe.com/resources/more/how-to-calculate-startup-runway>) | 08-049 |
| 20 | MCA | primary | [www.mca.gov.in](<https://www.mca.gov.in/content/mca/global/en/home.html>) | 08-050, 08-051 |
| 21 | Udyam | primary | [udyamregistration.gov.in](<https://udyamregistration.gov.in/docs/Buletin-II-Analysis-of-Udyam-Registration-Data.pdf>) | 08-052 |
| 22 | Live dashboard | primary | [dashboard.msme.gov.in](<https://dashboard.msme.gov.in/>) | 08-053, 08-054, 08-055, 08-056, 08-057, 08-058, 08-059, 08-060, 08-061 |
| 23 | Live dashboard | primary | [dashboard.msme.gov.in](<https://dashboard.msme.gov.in/Udyam_Statewise.aspx>) | 08-062 |
| 24 | FEMA | primary | [rbi.org.in](<https://rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=11200>) | 08-063, 08-064, 08-065, 08-066, 08-067, 08-068, 08-069, 08-120 |
| 25 | Bank covenant | official-vendor | [www.kotak.bank.in](<https://www.kotak.bank.in/content/dam/Kotak/Customer-Service/Download-Forms/SME-Banking/Working-Capital-Finance/bba-wc-master-facility-agreement.pdf#page=48>) | 08-072, 08-073, 08-074, 08-075 |
| 26 | Retail | official-vendor | [community.gofrugal.com](<https://community.gofrugal.com/portal/en/kb/gofrugalretaileasyoncloud/sales-management/sales-bill/articles/sales-related-reports>) | 08-079, 08-080 |
| 27 | Restaurant | official-vendor | [www.gofrugal.com](<https://www.gofrugal.com/restaurant/accounting-software/>) | 08-081, 08-082 |
| 28 | Wholesale | official-vendor | [bizom.com](<https://bizom.com/distributor-management-system/>) | 08-083, 08-084, 08-085 |
| 29 | Restaurant | official-vendor | [blog.petpooja.com](<https://blog.petpooja.com/operations-workflows/petpooja-add-ons-to-improve-your-customer-service/>) | 08-086 |
| 30 | Clinic | official-vendor | [help.practo.com](<https://help.practo.com/practo-ray/reports/reports-on-payment/>) | 08-087, 08-088 |
| 31 | Education | official-vendor | [support.fedena.com](<https://support.fedena.com/support/solutions/articles/211498-how-can-i-view-student-wise-fees-report->) | 08-089, 08-090 |
| 32 | Marketplace | official-vendor | [sell.amazon.in](<https://sell.amazon.in/fees-and-pricing>) | 08-091 |
| 33 | Commerce | official-vendor | [help.shopify.com](<https://help.shopify.com/en/manual/fulfillment/managing-orders/exporting-orders>) | 08-092, 08-093, 08-279, 08-280, 08-281 |
| 34 | Gateway | official-vendor | [razorpay.com](<https://razorpay.com/docs/api/settlements/fetch-recon/>) | 08-094, 08-095, 08-096, 08-124, 08-282, 08-283, 08-284, 08-285 |
| 35 | Projects | official-vendor | [www.zoho.com](<https://www.zoho.com/in/books/help/projects/functions.html>) | 08-097, 08-098 |
| 36 | Factory | official-vendor | [docs.frappe.io](<https://docs.frappe.io/erpnext/subcontracting>) | 08-099 |
| 37 | Wellness | official-vendor | [answers.zenoti.com](<https://answers.zenoti.com/help/v2/zenoti-mobile-app/view-salon-summary-report.html>) | 08-100, 08-101 |
| 38 | Hospital | official-vendor | [bahmni.atlassian.net](<https://bahmni.atlassian.net/wiki/spaces/BAH/pages/13107215/Features>) | 08-102, 08-103, 08-104 |
| 39 | Jewellery | official-vendor | [care.margcompusoft.com](<https://care.margcompusoft.com/margerp/jewellery/158234/1/How-to-receive-old-gold>) | 08-105 |
| 40 | Food | primary | [fssai.gov.in](<https://fssai.gov.in/docs/food-law/regulations/Comp_Licensing_Registration_Version_III_04_12_2026.pdf#page=3>) | 08-106 |
| 41 | Capital | official-vendor | [www.equitylist.co](<https://www.equitylist.co/blog-post/product-recap-q2-2025>) | 08-107, 08-108 |
| 42 | FEMA | primary | [rbi.org.in](<https://rbi.org.in/Scripts/BS_FemaNotifications.aspx?Id=11723>) | 08-109, 08-110, 08-111, 08-112 |
| 43 | Trade FEMA | primary | [www.rbi.org.in](<https://www.rbi.org.in/CommonPerson/english/Scripts/FAQs.aspx?Id=3961>) | 08-113, 08-114, 08-115, 08-116, 08-117, 08-118, 08-119 |
| 44 | Jewellery | primary | [www.bis.gov.in](<https://www.bis.gov.in/hallmarking-jewellers/?lang=en>) | 08-121 |
| 45 | CGTMSE | primary | [cgtmse.in](<https://cgtmse.in/Default/ViewFile/?id=1743176302611_CGTMSE+-+Scheme+Document+CGS+I_updated+as+on+Apr+1+2025.pdf&path=Page#page=4>) | 08-122, 08-123 |
| 46 | Hotel | official-vendor | [blog.hotelogix.com](<https://blog.hotelogix.com/important-reports-enterprise-hotel-businesses-hlxe/>) | 08-161, 08-162 |
| 47 | Fuel | official-vendor | [www.fuelops.org](<https://www.fuelops.org/>) | 08-163 |
| 48 | Travel | official-vendor | [www.traacs.in](<https://www.traacs.in/integrations/>) | 08-164, 08-165 |
| 49 | Transport | official-vendor | [www.fmsapp.in](<https://www.fmsapp.in/>) | 08-166, 08-167 |
| 50 | Franchise | official-vendor | [fandbos.com](<https://fandbos.com/restaurant-franchise-management-software>) | 08-168 |
| 51 | Subscriptions | official-vendor | [www.chargebee.com](<https://www.chargebee.com/docs/revrec/revrec-premium/revrec-premium-understanding-journal-entries>) | 08-169, 08-170, 08-286 |
| 52 | Restaurant | official-vendor | [www.urbanpiper.com](<https://www.urbanpiper.com/case-study/the-pizza-bakery-reconciliation-tool>) | 08-171, 08-172 |
| 53 | Bank product | official-vendor | [www.axis.bank.in](<https://www.axis.bank.in/docs/default-source/default-document-library/consolidated-faqs-list-for-msme-corner.pdf#page=8>) | 08-173, 08-174 |
| 54 | 2027 | primary | [rbi.org.in](<https://rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=13400>) | 08-175, 08-176, 08-177 |
| 55 | Charity | primary | [www.incometax.gov.in](<https://www.incometax.gov.in/iec/foportal/help/all-topics/statutory-forms/popular-form/form10bd-10be-faq>) | 08-178 |
| 56 | Startup tax | primary | [wm.incometaxindia.gov.in](<https://wm.incometaxindia.gov.in/w/section-140-87>) | 08-179, 08-180, 08-181, 08-182, 08-183 |
| 57 | Real estate | primary | [www.mohua.gov.in](<https://www.mohua.gov.in/static/uploads/2025/12/542144159b61c980253a694f478d3a5d.pdf>) | 08-184 |
| 58 | Foreign contribution | secondary | [compliance.fcraonline.in](<https://compliance.fcraonline.in/2026/08/fcra-compliance-filings.html>) | 08-185 |
| 59 | Ind AS 115 | primary | [resource.cdn.icai.org](<https://resource.cdn.icai.org/94042indas2025-26-115.pdf>) | 08-186, 08-187 |
| 60 | Ind AS 38 | primary | [resource.cdn.icai.org](<https://resource.cdn.icai.org/60293asb49121.pdf>) | 08-188, 08-189, 08-190, 08-212, 08-213, 08-214, 08-215, 08-216 |
| 61 | Ind AS 102 | secondary | [cdn.taxmann.com](<https://cdn.taxmann.com/BookshopFiles/bookfiles/1758538152447_Indian_Accounting_Standard--IND_AS-9789371264624.pdf>) | 08-191 |
| 62 | Manufacturing | official-vendor | [docs.frappe.io](<https://docs.frappe.io/erpnext/stock-entry.html>) | 08-192 |
| 63 | Agents | official-vendor | [docs.frappe.io](<https://docs.frappe.io/erpnext/sales-partner>) | 08-193, 08-194 |
| 64 | GST | primary | [cbic-gst.gov.in](<https://cbic-gst.gov.in/pdf/CGST-Act-Updated-30092020.pdf#page=53>) | 08-195 |
| 65 | Udyam | primary | [udyamregistration.gov.in](<https://udyamregistration.gov.in/docs/Udyam%20Registration%20Booklet.pdf#page=5>) | 08-196 |
| 66 | Retail | official-vendor | [cdn.gofrugal.com](<https://cdn.gofrugal.com/retail-chain-features.html>) | 08-197 |
| 67 | Drugs | primary | [cdsco.gov.in](<https://cdsco.gov.in/opencms/resources/UploadCDSCOWeb/2022/drug_rules/Drugs%20Rules%201945_2024%2009.09.2024.pdf#page=44>) | 08-198, 08-199 |
| 68 | Employment | primary | [epfindia.gov.in](<https://epfindia.gov.in/site_docs/PDFs/OnlineECR_PDFs/FAQs.pdf#page=1>) | 08-200 |
| 69 | Employment | primary | [www.esic.gov.in](<https://www.esic.gov.in/attachments/files/faq.pdf#page=7>) | 08-201 |
| 70 | Laboratory | official-vendor | [creliohealth.com](<https://creliohealth.com/us/lims/laboratory-data/lab-data-management>) | 08-202 |
| 71 | Projects | official-vendor | [docs.frappe.io](<https://docs.frappe.io/erpnext/project-costing>) | 08-203 |
| 72 | Food | primary | [www.fssai.gov.in](<https://www.fssai.gov.in/docs/whatsnew/advisories-orders/69b4054bb6cd6Order%20dated%2013thMarch2026_Revised%20Turnover%20threshold.pdf#page=1>) | 08-204, 08-205, 08-206, 08-207 |
| 73 | Startup tax | primary | [www.pib.gov.in](<https://www.pib.gov.in/PressReleaseIframePage.aspx?PRID=2248005&reg=48&lang=2>) | 08-208 |
| 74 | Startup tax | primary | [wm.incometaxindia.gov.in](<https://wm.incometaxindia.gov.in/w/section-140-91>) | 08-209, 08-210, 08-211 |
| 75 | Ind AS 102 | primary | [www.sirc-icai.org](<https://www.sirc-icai.org/past_programmes_uploads/1.%20Ind%20AS%20102%20(1).pdf>) | 08-217, 08-218 |
| 76 | GST lending | official-vendor | [axis.bank.in](<https://axis.bank.in/business-banking/small-business-banking/working-capital-loans/gst-based-overdraft>) | 08-219 |
| 77 | GST lending | official-vendor | [hdfc.bank.in](<https://hdfc.bank.in/msme-banking/business-overdraft-loan/gst-overdraft-loan>) | 08-220 |
| 78 | Pharmacy | official-vendor | [tutorial.margcompusoft.com](<https://tutorial.margcompusoft.com/tutorial/101988>) | 08-221 |
| 79 | Pharmacy | official-vendor | [gofrugal.com](<https://gofrugal.com/distribution/wholesale-pharma-software.html>) | 08-222 |
| 80 | GSTN, Invoice volumes | primary | [tutorial.gst.gov.in](<https://tutorial.gst.gov.in/offlineutilities/gst_statistics/9YearsReport.pdf>) | 08-223, 08-224, 08-225, 08-226, 08-227, 08-228, 08-229, 08-230, 08-231, 08-287, 08-288, 08-289, 08-290, 08-291, 08-292, 08-293, 08-294, 08-295, 08-296, 08-297, 08-298, 08-299, 08-300, 08-301, 08-302, 08-303, 08-304, 08-305, 08-306, 08-307, 08-308, 08-309, 08-310, 08-311, 08-312, 08-313, 08-314, 08-315 |
| 81 | Udyam | primary | [udyamregistration.gov.in](<https://udyamregistration.gov.in/docs/Buletin-III-Analysis-of-Udyam-Registration-Data.pdf>) | 08-232, 08-233 |
| 82 | Framework | primary | [www.apqc.org](<https://www.apqc.org/what-we-do/benchmarking/open-standards-benchmarking/measures/total-finance-function-cost-finance-0>) | 08-234, 08-235, 08-236, 08-237, 08-238, 08-239, 08-240, 08-241, 08-242, 08-243, 08-244 |
| 83 | MSE payments | primary | [www.pib.gov.in](<https://www.pib.gov.in/PressReleasePage.aspx?PRID=1906358&lang=2&reg=3>) | 08-245, 08-246, 08-247 |
| 84 | GST | primary | [tutorial.gst.gov.in](<https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm>) | 08-248 |
| 85 | GST | primary | [tutorial.gst.gov.in](<https://tutorial.gst.gov.in/userguide/returns/FAQ_gstr2b.htm>) | 08-249, 08-250 |
| 86 | Cash | official-vendor | [www.zoho.com](<https://www.zoho.com/in/books/help/banking/reconciliation.html>) | 08-251 |
| 87 | Expense | official-vendor | [www.zoho.com](<https://www.zoho.com/in/expense/help/approvals/overview/>) | 08-252 |
| 88 | Assets | official-vendor | [docs.frappe.io](<https://docs.frappe.io/erpnext/asset-reports>) | 08-253, 08-254 |
| 89 | Payroll | official-vendor | [docs.frappe.io](<https://docs.frappe.io/hr/how-to-process-payroll-in-frappehr>) | 08-255, 08-256 |
| 90 | Capital | official-vendor | [www.equitylist.co](<https://www.equitylist.co/blog-post/data-room>) | 08-257 |
| 91 | Capital | official-vendor | [stripe.com](<https://stripe.com/resources/more/investment-fundraising-strategies>) | 08-258 |
| 92 | MSE payments, TReDS | primary | [indiacode.gov.in](<https://indiacode.gov.in/server/api/core/bitstreams/0a6e666f-ea51-4b64-b92c-74fae64c80b7/content#page=13>) | 08-259, 08-260, 08-261, 08-262, 08-263, 08-264, 08-265, 08-268 |
| 93 | MSMED amendment, MSE payments | primary | [www.pib.gov.in](<https://www.pib.gov.in/PressReleasePage.aspx?PRID=2352404&lang=1&reg=3>) | 08-266, 08-275 |
| 94 | MSMED amendment, TReDS | primary | [msme.gov.in](<https://msme.gov.in/static/uploads/2026/09/96a576af2b06519ec2f248c310fcfdfb.pdf>) | 08-267, 08-269, 08-270 |
| 95 | MSE lending | primary | [rbi.org.in](<https://rbi.org.in/Scripts/NotificationUser.aspx?Id=13290&Mode=0>) | 08-271, 08-272, 08-273, 08-274 |
| 96 | Investor metrics | official-vendor | [stripe.com](<https://stripe.com/resources/more/how-to-use-monthly-recurring-revenue-mrr-and-annual-recurring-revenue-arr-to-guide-growth>) | 08-276, 08-277, 08-278 |
