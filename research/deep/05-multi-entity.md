# Multi-company, branch, GSTIN and franchise accounting

India · Evidence cut-off 26 December 2026 · Finance platform specification

## Summary

- Give the shop owner one default company, place and cash book. Keep separate identifiers underneath. Multiple operating branches can share one GSTIN, and separate registrations can exist within a state. [05-065–068, 05-172]
- Use three separate views of the business for posting, GST and reporting. Common ownership alone cannot select a consolidation method. [05-005, 05-033–035, 05-103–104, 05-236–237]
- An independent branch needs reciprocal accounts and a close process even when it belongs to one company. [05-001–003, 05-096–102]
- A stock transfer can disappear from consolidated sales while still requiring GST treatment. Preserve the tax documents independently. [05-070, 05-118–122]
- For shared input services, implement the mandatory ISD route effective 1 April 2025 and handle internally produced services separately. [05-071–083, 05-124]
- Identify the supplier of each obligation before recognising outlet revenue. Credo describes different recognition events in its COCO and partner channels. [05-107–110, 05-114–117, 05-216–217]
- Keep a due-to or due-from match separate from an invoice match, a cash settlement and an elimination. Each can have a different date or status. This is a design recommendation based on [05-037–040, 05-134–135, 05-141–145, 05-167–168].
- Separate the ₹20 crore specified-domestic-transaction test, ₹1 crore international documentation relief and Form 48 reporting test. [05-045–051, 05-125–127]
- A single reporting-date tolerance would fail one of the two accounting frameworks. AS 21 caps the difference at six months and Ind AS 110 at three in the applicable fallback. [05-026, 05-040]
- Version the reporting package for the notified April 2027 presentation change. [05-128–129, 05-231]

## Findings

### Reading the evidence

The claim ledger is [05-multi-entity.jsonl](claims/05-multi-entity.jsonl). Each numbered finding has its exact text anchor, URL, type, value, date and confidence there. Ranges include both endpoints. Source links in the finding tables lead to the underlying documents. For unchanged statutory tests the date is the applicable section commencement shown in the Act or rules. For replaced provisions it is the identified amendment date. A dash in the effective column means **UNVERIFIED** commencement, represented as JSON null. An undated guide documents behaviour observed in the opened edition. A circular date, deck date, filing date or crawl date is not treated as a commencement date. Confidence measures support for the stated proposition in the source version. Later amendments, regional availability and current deployment require separate evidence.

All structures, fields, entries, tests and controls described as proposed, examples or scenarios are product design deductions. They do not assert prevalence, a taxpayer’s status or a universal accounting policy. Names A and B designate example entities or offices. HO means head office. The boundary ends at accounting documents and reconciliation events from external operational systems.

### 1. What belongs together

Use a dated relationship model. A tenant is the security boundary. A company is a book owner, with a legal person identifier, jurisdiction, constitution, PAN if relevant, calendar and base currency. A reporting group is a versioned membership set with an accounting basis. A branch is an operating unit. A place can also be a warehouse, clinic, factory or hotel. A registration is a time-bounded tax identity. A cost centre describes purpose or responsibility and can cross a management hierarchy. Keep the ownership, operation, registration, fulfilment and approval relationships separately. This proposed separation follows [05-001–005, 05-064–069, 05-103–104, 05-107–117, 05-162–166, 05-172].

| Proposed relationship | Stored attributes | Fail closed when |
|---|---|---|
| Group → reporting member | basis, direct and indirect interests, votes, rights, control evidence, acquisition and loss dates, method, currency | cycle in roll-up, duplicate member path, unexplained ownership change |
| Company → registered office or branch | legal owner, functional books, local bank mandate, independent books flag, valid interval | posting date has no owner or competing owners |
| Place → tax registration | jurisdiction, identifier, type, principal or additional place, state code, validity, supply role | supplier selection ambiguous, wrong PAN, expired mapping |
| Outlet → contract parties | owner, operator, customer-facing supplier, collection agent, employer, asset controller, brand licensor | legal entity inferred only from logo, device, cash drawer or franchise acronym |
| User or service principal → scope | entity, registration, branch, department, document type, verbs, value ceiling, expiry | empty effective intersection, revoked delegation or self-approval |

**Evidence for company books**

| Claim | Provision or setting | Finding | Effective | Confidence | Source |
|---|---|---|---|---|---|
| 05-001 | s128(1) | Company books cover branches. | 2014-04-01 | high | [S01](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| 05-002 | s128(1) | The Act specifies accrual and double entry. | 2014-04-01 | high | [S01](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| 05-003 | s128(2) | The branch-books route requires proper local records and periodic summaries to the company. | 2014-04-01 | high | [S01](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| 05-004 | s128(5) | Baseline retention covers eight preceding financial years, or the shorter existence of a newer company. | 2014-04-01 | high | [S01](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| 05-005 | s129(3) | A company with subsidiaries or associates falls within the additional consolidated statement requirement, subject to applicable relief. | 2018-05-07 | high | [S01](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |


### 2. Closing a branch

| Claim | Provision or setting | Finding | Effective | Confidence | Source |
|---|---|---|---|---|---|
| 05-095 | Dependent | ICAI illustrates branch debtor and stock-and-debtors accounting at HO. | — | medium | [S22](https://icai.org/resource/62054bos50398cp13.pdf) |
| 05-096 | Independent | An independent branch keeps full transaction records. | — | medium | [S22](https://icai.org/resource/62054bos50398cp13.pdf) |
| 05-097 | Reciprocal | Independent branch books include a reciprocal HO account. | — | medium | [S22](https://icai.org/resource/62054bos50398cp13.pdf) |
| 05-098 | Close | Resolve differences in reciprocal balances before combining. | — | medium | [S22](https://icai.org/resource/62054bos50398cp13.pdf) |
| 05-099 | Close | Eliminate reciprocal HO and branch accounts on combination. | — | medium | [S22](https://icai.org/resource/62054bos50398cp13.pdf) |
| 05-100 | Cut-off | ICAI illustrates a debit for dispatches still in transit against HO. | — | medium | [S22](https://icai.org/resource/62054bos50398cp13.pdf) |
| 05-101 | Cash | ICAI illustrates replenishment of a branch petty expense float. | — | medium | [S22](https://icai.org/resource/62054bos50398cp13.pdf) |
| 05-102 | Routing | ICAI describes the usual inter-branch route via HO. | — | medium | [S22](https://icai.org/resource/62054bos50398cp13.pdf) |
| 05-218 | Dependent branch | ICAI illustrates branch collections banked locally to HO credit. | — | medium | [S22](https://icai.org/resource/62054bos50398cp13.pdf) |
| 05-219 | Stock and debtors | The illustrated method includes a branch P&L account. | — | medium | [S22](https://icai.org/resource/62054bos50398cp13.pdf) |


**Proposed accounting flows** based on [05-003, 05-095–102, 05-169–170, 05-185–186, 05-202–203, 05-218–219]. Illustrations omit tax lines unless indicated. Authorise accounting policy and account mapping before automation.

| Event | Local or originating entry | HO, destination or close action |
|---|---|---|
| Dependent shop | Send signed daily sales, returns, tenders, supplier documents, count and deposit evidence | HO posts once with shop dimension. Reconcile cash, debtors and externally valued goods control to the shop statement |
| Independent unit | Maintain full local journals and HO current account. Export dated trial balance and open items | HO maintains branch current account. Compare opposite signs, reconcile then remove reciprocal balances in entity view |
| A ships to B through HO | For an at-cost example A debits HO current and credits goods control. HO debits B current and credits A current | B debits goods control and credits HO on acceptance. For a cut-off difference book an approved transit debit against HO, then move transit to goods on receipt |
| Cash remitted before banking | Sending branch debits HO and credits branch cash | HO records debit remittance in transit, credit branch current, then debit bank and credit transit on statement match |
| Direct debtor receipt by HO | HO debits bank and credits branch current | Branch debits HO and credits customer. Link receipt ID to invoice to prevent repeat collection |
| POS or PMS close | Debit cash, card and payment clearing or guest ledger. Credit revenue, separately identified taxes and other liabilities. Reverse refunds against originals | Match expected tenders to counted amounts and settlement batches. Debit bank and separately supported fees against clearing. Route differences to review |
| Imprest | Debit float against bank on issue. Capture custodian, receipt and permitted expense | In a fixed-float design debit verified expense against replenishing bank. Compare cash plus valid vouchers with sanctioned float before paying |
| Central expense | Record supplier liability once. Choose documented beneficiary and driver, such as headcount, area or actual usage | Debit recipient expense dimensions and credit allocation recovery. Preserve original and allocated views. Evaluate GST separately |

Suggested daily batch key is company, GSTIN, location, external system, device or property, business date, shift and close revision. Store invoice count, cancellation chain, tender currency, gross, discounts, returns, net sales, tax by head, tips, advances, folio receivables, cash paid out, bank bag and settlement reference. Compare source totals with the journal. Replays return the original posting. A correction produces a linked delta or reversal. Block simultaneous posting of details and summary. Keep card proceeds in clearing until matched.

For monthly close, expose a branch trial balance, direct and allocated P&L, balance sheet, budget versus actual and unassigned balance report. Require opening plus movement equals closing by branch and account. Balance every separately reported unit with explicit current accounts. Reconcile the sum to company books after reciprocals and disclose central assets and residual allocations separately. Roll budgets by period and version. Require a reviewed change to reopen a signed month. [05-001–004, 05-098–099, 05-185–186, 05-219, 05-233–234]

### 3. Intercompany invoicing, funding and governance

**Proposed transaction lifecycle** based on [05-006–021, 05-037–038, 05-070, 05-119–122, 05-134–135, 05-140–145, 05-167–168, 05-207–213].

1. Register the counterparty pair with company IDs, PAN, applicable GSTINs, direction, relationship, transfer agreement, supply and valuation evidence, currency, reciprocal accounts and settlement policy.
2. A seller issues one sales invoice. Draft the recipient payable from that source. A services example debits receivable and credits fee income and output tax in A. B debits expense or eligible asset plus separately approved recoverable tax, credits payable and holds disputed tax for review. Apply the recipient’s own chart, tax tests and period lock.
3. Match by pair ID, external invoice and revision, document currency, amount, taxes and dates. Queue missing, duplicated, misdated, exchange, tax, withholding or partial differences. Accept partial matches explicitly. Preserve one-sided postings as exceptions with owner and ageing.
4. Example loan drawdown uses debit group loan receivable, credit bank at lender and debit bank, credit loan payable at borrower. Record dated principal, rate basis, reset dates, accruals, security, guarantee, repayment and tax evidence separately. Distinguish interest from actual service charges. Route management and franchise fees through contract approval, evidence of delivery and tax determination.
5. In a payment-on-behalf scenario, central treasury credits its bank and debits due from the beneficiary. Beneficiary debits supplier liability and credits due to treasury. Require mandate evidence and reconcile both to statement and remittance. A local release follows the local mandate with the same separation of duties.
6. Settle or net only authorised pairs. Match gross components even when settlement is net. Keep a consolidation-only copy of eliminations. Reverse or replace linked legs through their own approval cycles.

**Decision gates for Indian companies.** Apply each applicable section separately. Do not let a subsidiary exception in one section suppress another section’s review.

| Claim | Provision or setting | Finding | Effective | Confidence | Source |
|---|---|---|---|---|---|
| 05-006 | s185(1) | The prohibition for specified directors, partners, relatives and firms includes loans represented by book debts, with statutory exceptions. | 2018-05-07 | high | [S01](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| 05-007 | s185(2)(a) | The interested-person lending route requires a special resolution and explanatory disclosure. | 2018-05-07 | high | [S01](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| 05-008 | s185(2)(b) | The borrowing company must use those loans for principal business activities. | 2018-05-07 | high | [S01](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| 05-009 | 25% | One s185(2) interest test is director voting power exercisable or controlled singly or together at or above 25%. | 2018-05-07 | high | [S01](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| 05-010 | s185(3)(c) | The holding-company to wholly owned subsidiary loan exception has a principal-business-use condition. | 2018-05-07 | high | [S01](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| 05-011 | 60% | First s186(2) exposure benchmark uses 60% of paid-up share capital plus free reserves plus securities premium taken together. | 2014-04-01 | high | [S01](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| 05-012 | 100% | Compare against 100% of free reserves plus securities premium and use the larger benchmark. | 2014-04-01 | high | [S01](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| 05-013 | s186(3) | Above the aggregate threshold including the proposal, prior special resolution is the default. | 2018-05-07 | high | [S01](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| 05-014 | s186(3) provisos | Relief covers loans, guarantees and security to a wholly owned subsidiary or JV company and specified wholly owned subsidiary securities acquisitions. Disclosure remains. | 2018-05-07 | high | [S01](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| 05-015 | s186(5) | The sanctioning Board resolution requires all directors present to consent. | 2014-04-01 | high | [S01](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| 05-016 | s186(5) | For a subsisting term loan check institution approval, with relief conditional on being within limits and no specified repayment default. | 2014-04-01 | high | [S01](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| 05-017 | 1/3/5/10 years | For covered loans s186(7) sets a minimum interest rate using prevailing yield of the closest listed government security tenor. | 2014-04-01 | high | [S01](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| 05-018 | s188(1) | Covered related party arrangements generally need Board consent in a meeting. | 2014-04-01 | high | [S01](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| 05-019 | s188(1)(d) | Service procurement and provision are listed. | 2014-04-01 | high | [S01](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| 05-020 | s188(1) proviso | The ordinary-course exception also requires arm’s length terms. | 2014-04-01 | high | [S01](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| 05-021 | 90% by count | The related-member voting bar has relief where at least 90% by number are promoter relatives or related parties. | 2018-02-09 | high | [S01](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| 05-221 | Rule 15(3)(a)(iii) | GSR 857(E) substituted a threshold of at least 10% of company turnover for clause (iii). | 2019-11-18 | high | [S70](https://indiacode.gov.in/server/api/core/bitstreams/44e3602f-f3e2-4551-b407-f20b70b7fa0b/content) |
| 05-222 | Rule 15(3)(a)(iv) | The same amendment omitted the ₹50 crore lower cap from clause (iv). | 2019-11-18 | high | [S70](https://indiacode.gov.in/server/api/core/bitstreams/44e3602f-f3e2-4551-b407-f20b70b7fa0b/content) |
| 05-212 | s188(2) | Capture the related arrangement and justification for Board reporting. | 2014-04-01 | high | [S01](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| 05-213 | s188(3) | For unauthorised arrangements check ratification within three months and voidability if missed. | — | high | [S01](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| 05-207 | Circular 218/12/2024 | The loan clarification treats the interest or discount component as exempt in the case discussed. | — | high | [S67](https://gstcouncil.gov.in/sites/default/files/2024-09/circular-no-218-12-2024.pdf) |
| 05-208 | Circular 218 para 7 | The circular rejects imputing a separate loan-processing service at open market value absent additional charges. | — | high | [S67](https://gstcouncil.gov.in/sites/default/files/2024-09/circular-no-218-12-2024.pdf) |
| 05-209 | Circular 218 para 8 | Actual additional administration or processing charges attract GST on the service. | — | high | [S67](https://gstcouncil.gov.in/sites/default/files/2024-09/circular-no-218-12-2024.pdf) |


For the s186 screen calculate both benchmarks on the same approved capital snapshot. Compare existing plus proposed covered exposure against the greater amount, using a strict greater-than test. Keep capital components, outstanding exposures, resolutions, institution response, end use and dated yield evidence. For s188 record activity class, aggregate to date, turnover or net worth basis, member interests, approval authority, evidence of ordinary course and comparable terms. Use manual escalation where the current threshold or exception is unresolved. [05-011–021, 05-212–213, 05-221–222]

**Pricing and disclosures**

| Claim | Provision or setting | Finding | Effective | Confidence | Source |
|---|---|---|---|---|---|
| 05-045 | s164 > INR 20 crore | Under the 2025 Act, specified domestic transactions require listed non-international dealings exceeding ₹20 crore in aggregate in a tax year. | 2026-04-01 | high | [S06](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf) |
| 05-046 | Rule 84 | Income-tax Rules 2026 rule 84 sets the s171(1) documentation framework. | 2026-04-01 | high | [S07](https://www.incometaxindia.gov.in/documents/d/guest/income-tax-document-income-tax-rules-2026_2026-04-18_10-56-56_45638f_en) |
| 05-047 | 84(1)(e) | Document functions, risks and assets of the parties in scope. | 2026-04-01 | high | [S07](https://www.incometaxindia.gov.in/documents/d/guest/income-tax-document-income-tax-rules-2026_2026-04-18_10-56-56_45638f_en) |
| 05-048 | 84(1)(i) | Record methods considered and explain selection and application. | 2026-04-01 | high | [S07](https://www.incometaxindia.gov.in/documents/d/guest/income-tax-document-income-tax-rules-2026_2026-04-18_10-56-56_45638f_en) |
| 05-049 | 84(2) ≤ INR 1 crore | Rule 84(1) relief tests aggregate international transaction book value for the tax year at or below ₹1 crore. | 2026-04-01 | high | [S07](https://www.incometaxindia.gov.in/documents/d/guest/income-tax-document-income-tax-rules-2026_2026-04-18_10-56-56_45638f_en) |
| 05-050 | 84(3) | That relief still requires substantiation of s161 computation from available material. | 2026-04-01 | high | [S07](https://www.incometaxindia.gov.in/documents/d/guest/income-tax-document-income-tax-rules-2026_2026-04-18_10-56-56_45638f_en) |
| 05-051 | 84(4) | Check separate documentation for eligible rule 95 taxpayers with rule 96 transactions. | 2026-04-01 | high | [S07](https://www.incometaxindia.gov.in/documents/d/guest/income-tax-document-income-tax-rules-2026_2026-04-18_10-56-56_45638f_en) |
| 05-125 | Form 48 | The 2025 Act FAQ maps old Form 3CEB to Form 48 under section 172. | — | high | [S33](https://www.incometaxindia.gov.in/documents/d/guest/form-48-faqs) |
| 05-126 | Form 48 | The FAQ states the reporting test covers international or specified domestic transactions. | — | high | [S33](https://www.incometaxindia.gov.in/documents/d/guest/form-48-faqs) |
| 05-127 | ss172–173 | The accountant report deadline is one month before the relevant s263(1) return due date. | — | high | [S33](https://www.incometaxindia.gov.in/documents/d/guest/form-48-faqs) |
| 05-043 | AS 18 | For covered related party transactions disclose counterparty identity. | — | high | [S05](https://kb.icai.org/pdfs/69246asb55316-as18.pdf) |
| 05-044 | AS 18 | Related party reporting includes outstanding amounts or appropriate proportions. | — | high | [S05](https://kb.icai.org/pdfs/69246asb55316-as18.pdf) |
| 05-246 | AS 18 | Related party disclosure covers relationship, transaction nature and volume. | — | high | [S05](https://kb.icai.org/pdfs/69246asb55316-as18.pdf) |


Proposed boundary tests use exact rupees. At ₹20 crore of listed domestic transactions, the amount alone does not clear the strict threshold. At ₹20 crore plus ₹1 it does. For international transactions at ₹1 crore retain substantiation and report evaluation. At ₹1 crore plus ₹1 remove the specific small-value documentation relief. Never aggregate unrelated domestic sales into that test. Retain agreements, party graph, function and risk analysis, comparable selection, working papers and reconciliation between return, disclosure and GL. [05-045–051, 05-125–127]

### 4. Consolidation versus owner reporting

**Scope and relief**

| Claim | Provision or setting | Finding | Effective | Confidence | Source |
|---|---|---|---|---|---|
| 05-253 | AS 21 scope note 1 | AS 21 governs preparation when presented. The duty to present can arise separately under statute. | — | high | [S02](https://kb.icai.org/pdfs/69249asb55316-as21.pdf) |
| 05-028 | Ind AS 110 para 4 | A parent generally presents consolidated statements. | — | high | [S03](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |
| 05-029 | Ind AS 110 para 4(a) | The intermediate parent relief requires all listed conditions. | — | high | [S03](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |
| 05-030 | 4(a)(i) | Check wholly owned status or, for partial ownership, notice to and non-objection by all other owners including non-voters. | — | high | [S03](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |
| 05-031 | 4(a)(ii–iii) | Check absence of publicly traded debt or equity and of public-issue filing or filing in progress. | — | high | [S03](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |
| 05-032 | 4(a)(iv) | Check the ultimate or intermediate parent’s public Ind AS financial statements with subsidiaries consolidated or measured at permitted fair value through profit or loss. | — | high | [S03](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |
| 05-033 | para 7(a) | Control requires power over the investee. | — | high | [S03](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |
| 05-034 | para 7(b) | Control also requires exposure or rights to variable returns. | — | high | [S03](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |
| 05-035 | para 7(c) | Power must be usable to affect returns. | — | high | [S03](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |
| 05-236 | AS 21 para 5 | Control includes direct or indirect ownership through subsidiaries of over half of voting power. | — | high | [S02](https://kb.icai.org/pdfs/69249asb55316-as21.pdf) |
| 05-237 | AS 21 para 5 | Alternatively assess control of board or equivalent governing body composition to obtain economic benefits. | — | high | [S02](https://kb.icai.org/pdfs/69249asb55316-as21.pdf) |
| 05-022 | AS 21 para 11 | One exclusion concerns temporary control where acquisition and holding are exclusively for near-term disposal. | — | high | [S02](https://kb.icai.org/pdfs/69249asb55316-as21.pdf) |
| 05-023 | AS 21 para 11 | Another exclusion concerns severe long-term restrictions significantly impairing transfers of funds to the parent. | — | high | [S02](https://kb.icai.org/pdfs/69249asb55316-as21.pdf) |
| 05-244 | Ind AS 110 para 31 | For a qualifying investment entity apply fair value through profit or loss subject to paragraph 32. | — | high | [S03](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |
| 05-245 | Ind AS 110 para 32 | Consolidate a non-investment-entity subsidiary mainly providing services related to the investment entity’s investment activities. | — | high | [S03](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |
| 05-105 | Rule 5 | ICAI teaching material identifies AOC-1 for salient subsidiary and associate financial details. | — | medium | [S24](https://live.icai.org/bos/vcc/pdf/Books_of_Accounts_Charts_12_June.pdf) |
| 05-106 | Rule 6 teaching chart | The chart lists a non-listing test and compliant higher-parent CFS filed with Registrar. Complete exemption conditions need statutory verification. | — | medium | [S24](https://live.icai.org/bos/vcc/pdf/Books_of_Accounts_Charts_12_June.pdf) |
| 05-204 | Companies Accounts Rule 6(i) | GSR 742(E) describes wholly owned or partially owned status, written intimation with proof and other member non-objection. | 2016-07-27 | high | [S66](https://www.mca.gov.in/Ministry/pdf/CompaniesAccountsAmendmentRules_28072016.pdf) |
| 05-205 | Rule 6(ii) | The Gazette uses an OR for securities listing and pending listing on Indian or foreign exchanges. | 2016-07-27 | high | [S66](https://www.mca.gov.in/Ministry/pdf/CompaniesAccountsAmendmentRules_28072016.pdf) |
| 05-206 | Rule 6(iii) | The rule requires a compliant filing by the ultimate or an intermediate holding company. | 2016-07-27 | high | [S66](https://www.mca.gov.in/Ministry/pdf/CompaniesAccountsAmendmentRules_28072016.pdf) |
| 05-103 | ICAI Guidance Note | Combined historical information can cover businesses outside a consolidatable group. | — | high | [S23](https://kb.icai.org/pdfs/PDFFile5b279819687ed7.60344137.pdf) |
| 05-104 | Combined statements | The guidance calls for eliminating internal transactions and results. | — | high | [S23](https://kb.icai.org/pdfs/PDFFile5b279819687ed7.60344137.pdf) |


Apply the company filing test, then independently check the reporting standard and any exception. Require entity-by-entity sign-off. For Ind AS 110 paragraph 4(a)(iv), retain the public higher-parent Ind AS statements with consolidation or permitted fair-value treatment [05-032, 05-244–245]. For a sibling LLP and private company under a common individual, offer an explicitly labelled management combination pending an accountant’s perimeter decision. For a JV, record decision rights and evidence of joint control separately from percentage capital. Do not assume the full-consolidation method. [05-005, 05-033–035, 05-103–104, 05-236–237]

**Close and translation evidence**

| Claim | Provision or setting | Finding | Effective | Confidence | Source |
|---|---|---|---|---|---|
| 05-238 | AS 21 para 13 | Combine like statement items line by line. | — | high | [S02](https://kb.icai.org/pdfs/69249asb55316-as21.pdf) |
| 05-239 | AS 21 para 13(a) | Eliminate parent investment against the corresponding equity share at investment date. | — | high | [S02](https://kb.icai.org/pdfs/69249asb55316-as21.pdf) |
| 05-240 | AS 21 para 13(b) | An investment excess gives rise to goodwill under the specified AS 21 comparison. | — | high | [S02](https://kb.icai.org/pdfs/69249asb55316-as21.pdf) |
| 05-241 | AS 21 para 13(c) | The reverse difference goes to capital reserve. | — | high | [S02](https://kb.icai.org/pdfs/69249asb55316-as21.pdf) |
| 05-242 | AS 21 para 13(d) | Identify minority income to calculate the parent owners’ share. | — | high | [S02](https://kb.icai.org/pdfs/69249asb55316-as21.pdf) |
| 05-243 | AS 21 para 13 | Use carrying amount in these computations if different from cost. | — | high | [S02](https://kb.icai.org/pdfs/69249asb55316-as21.pdf) |
| 05-024 | AS 21 para 16 | Eliminate intragroup balances, transactions and unrealised profits in full. | — | high | [S02](https://kb.icai.org/pdfs/69249asb55316-as21.pdf) |
| 05-025 | AS 21 paras 16–17 | The unrealised loss elimination rule has a cost-recovery exception. | — | high | [S02](https://kb.icai.org/pdfs/69249asb55316-as21.pdf) |
| 05-026 | AS 21 para 18 | The permitted reporting-date difference is capped at six months with significant intervening activity adjusted. | — | high | [S02](https://kb.icai.org/pdfs/69249asb55316-as21.pdf) |
| 05-027 | AS 21 para 25 | Present minority interests separately from liabilities and parent shareholder equity. | — | high | [S02](https://kb.icai.org/pdfs/69249asb55316-as21.pdf) |
| 05-036 | para 22 | Present non-controlling interests separately within consolidated equity. | — | high | [S03](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |
| 05-037 | B86 | Full intragroup elimination extends to balance sheet, income, expenses and cash flows. | — | high | [S03](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |
| 05-038 | B86 | Remove embedded intragroup results in inventory and fixed assets. | — | high | [S03](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |
| 05-039 | B87 | Adjust for policy differences on like events in similar circumstances. | — | high | [S03](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |
| 05-040 | B92–93 | The impracticability fallback for differing dates limits the gap to three months with intervening significant events adjusted. | — | high | [S03](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |
| 05-041 | AS 11 para 24 | For non-integral foreign operations translate assets and liabilities at closing rate. | — | high | [S04](https://kb.icai.org/pdfs/69239asb55316-as11.pdf) |
| 05-042 | AS 11 paras 24–26 | Translate non-integral foreign income and expenses using transaction-date rates. | — | high | [S04](https://kb.icai.org/pdfs/69239asb55316-as11.pdf) |
| 05-220 | AS 11 para 24 | Accumulate resulting non-integral translation differences in reserve until net investment disposal. | — | high | [S04](https://kb.icai.org/pdfs/69239asb55316-as11.pdf) |


**Proposed consolidation run** based on [05-024–042, 05-103–104, 05-220, 05-238–245].

| Step | Required input | Output or blocker |
|---|---|---|
| Freeze perimeter | version, effective dates, ownership and changes, basis and signed packs | reject overlapping membership. Keep legal CFS, owner combination and operational roll-up as different report types |
| Align dates | common reporting date first, alternative pack, impracticability record where needed | apply framework-specific tolerance, post supported intervening adjustments or request fresh pack |
| Map | local account, group account, nature, policy, partner dimension | reject unmapped balances. Retain mapping version and reconcile source totals |
| Translate | transaction, ledger and group currencies, rate type, source, date, functional classification | apply applicable basis. Separate currency reserve from matching differences. Never use an AS 11 recipe without framework selection |
| Investment layer | investment basis, subsidiary equity at investment, subsequent movements | AS 21 example compares adjusted carrying amount to equity share. Identify goodwill or capital reserve and minority movements |
| Reciprocal balances | seller receivable, buyer payable, loans and interest | example debit payable and credit receivable for matched balance. Keep unresolved variances visible |
| Internal flows | paired sales, purchases, fees, interest, cash movements | example debit internal fee income and credit fee expense. Remove internal cash movements in reporting. Preserve third-party tax balances |
| Embedded margin | external system closing quantities and cost, transfer price, disposals | example debit cost of sales and credit inventory for remaining internal profit. Track subsequent release, fixed asset depreciation correction and loss-recoverability review |
| Attribution | effective ownership and adjusted results | minority or NCI roll-forward by subsidiary, separate presentation per framework. Review ownership changes and loss of control manually |
| Publish | signed trial balances, translation, adjustments and run hash | drill from group line to adjustments and source entries. Lock run. New evidence creates a new version |

### 5. GST routing across places and entities

| Claim | Provision or setting | Finding | Effective | Confidence | Source |
|---|---|---|---|---|---|
| 05-064 | s25(1) | Apply wherever liable under s22 or s24. The general window is thirty days from liability, subject to special cases. | 2017-06-22 | high | [S14](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |
| 05-065 | s25(2) | State or UT registration defaults to one. | 2017-06-22 | high | [S14](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |
| 05-066 | s25(2) proviso | Conditional separate registration is available for multiple places in the same state or UT. | 2019-02-01 | high | [S14](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |
| 05-067 | GST portal | The registration workflow contemplates multiple registrations against one PAN. | — | high | [S15](https://tutorial.gst.gov.in/userguide/registration/Apply_for_Registration_Normal_Taxpayer.htm) |
| 05-068 | s25(4) | Multiple actual or required registrations create distinct persons even within one state. | 2017-06-22 | high | [S14](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |
| 05-069 | s25(5) | Where registered or liable for one establishment, another state or UT establishment also engages the distinct-establishment rule. | 2017-06-22 | high | [S14](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |
| 05-070 | Schedule I item 2 | Business supplies of goods or services between related or s25 distinct persons enter Schedule I even without consideration, subject to its proviso. | — | high | [S14](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |
| 05-118 | GST audit manual | The audit manual flags distinct-person stock transfers as taxable despite consolidated P&L treatment. | — | high | [S30](https://www.tgct.gov.in/tgportal/Docs/MODEL-ALL-INDIA-GST-AUDIT-MANUAL-FINAL.pdf) |
| 05-119 | Rule 11(1)(c) | For separate same-state registrations, check tax and issue the applicable invoice or bill of supply for supplies between them. | — | high | [S31](https://www.gstcouncil.gov.in/sites/default/files/2024-04/01062021-cgst-rules-2017-part-a-rules.pdf) |
| 05-120 | Rule 28 | Ordinary related or distinct valuation starts with open market value then like kind and quality if unavailable. | — | high | [S31](https://www.gstcouncil.gov.in/sites/default/files/2024-04/01062021-cgst-rules-2017-part-a-rules.pdf) |
| 05-121 | Rule 28 | For unchanged onward supply of goods the supplier has an option based on 90% of recipient’s comparable unrelated customer price. | — | high | [S31](https://www.gstcouncil.gov.in/sites/default/files/2024-04/01062021-cgst-rules-2017-part-a-rules.pdf) |
| 05-122 | Rule 28 | Where recipient qualifies for full ITC, invoice value is deemed open market value under the cited proviso. | — | high | [S31](https://www.gstcouncil.gov.in/sites/default/files/2024-04/01062021-cgst-rules-2017-part-a-rules.pdf) |
| 05-123 | Rule 46 | Tax invoice serial numbers are consecutive, at most 16 characters in one or more series, unique for the financial year. | — | high | [S31](https://www.gstcouncil.gov.in/sites/default/files/2024-04/01062021-cgst-rules-2017-part-a-rules.pdf) |
| 05-226 | Rule 28 | After the ordinary open-market and like-kind tests fail, use rule 30 then 31. | — | high | [S31](https://www.gstcouncil.gov.in/sites/default/files/2024-04/01062021-cgst-rules-2017-part-a-rules.pdf) |


| Input to the proposed router | Accounting and GST response | Basis |
|---|---|---|
| Same company and same registration | Route physical movement to location reconciliation. Do not trigger the distinct-person rule solely from a branch change. Check other supply and documentation rules | 05-065–070 |
| Same PAN, different regular GSTINs, even same state | Evaluate deemed supply, supplier and recipient evidence, invoice or bill, valuation, tax and destination receipt. Reconcile without inflating owner sales | 05-066–070, 05-118–122 |
| Different companies, related or otherwise | Require commercial counterparty and contract. Evaluate relationship, consideration, tax and valuation independently of group roll-up | 05-018–020, 05-070, 05-120–122 |
| Service supplied from several offices | Establish state-by-state liability and actual supplying establishment. Central billing permissions do not decide registration | 05-064–069 |
| Third-party input service for distinct persons | Route invoice and beneficiary set to the relevant ISD and prevent duplicate distribution and ordinary credit | 05-071–072, 05-077–086 |
| Internal HO service | Record service, recipient, credit eligibility, invoice and rule 28 position separately from the purchased service pool | 05-074–076, 05-120–122 |
| Goods with outside processor | Track principal, dispatch and direct receipt dates, exceptions, return or qualifying onward delivery, granted extensions and deadline | 05-091–094, 05-223–225 |

**Purchased versus internally generated services**

| Claim | Provision or setting | Finding | Effective | Confidence | Source |
|---|---|---|---|---|---|
| 05-071 | s20(1), s24(viii) | An office receiving covered input-service invoices for distinct persons must register as ISD and distribute the credit. | 2025-04-01 | high | [S14](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |
| 05-072 | s20 | The amended text includes specified IGST reverse charge services alongside central reverse charge cases. | 2025-04-01 | high | [S14](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |
| 05-073 | Circular 199/11/2023 issue 1 | Historically the circular allowed a choice of ISD or invoicing for the discussed third-party common services. | — | high | [S16](https://gstcouncil.gov.in/sites/default/files/2024-06/circular-cgst-199.pdf) |
| 05-074 | Circular 199 issue 2 | For internally generated HO services with full branch ITC, the declared invoice value is accepted as open market value. | — | high | [S16](https://gstcouncil.gov.in/sites/default/files/2024-06/circular-cgst-199.pdf) |
| 05-075 | Circular 199 issue 2 | In that full-credit case absent an invoice the circular permits a deemed nil declaration. | — | high | [S16](https://gstcouncil.gov.in/sites/default/files/2024-06/circular-cgst-199.pdf) |
| 05-076 | Circular 199 issue 3 | HO employee salary inclusion in the discussed internal service value is not compulsory even without full branch credit. | — | high | [S16](https://gstcouncil.gov.in/sites/default/files/2024-06/circular-cgst-199.pdf) |
| 05-077 | Circular 260/06/2026 issue 1 | Multiple ISD registrations within a state or UT are possible. Test each registrant receiving qualifying invoices. | — | high | [S17](https://gst.karnataka.gov.in/Documents/CIRCULARS/CCN260311026.pdf) |
| 05-078 | Circular 260 issue 2 | Recipients bear the eligibility conditions under sections 16 and 17. | — | high | [S17](https://gst.karnataka.gov.in/Documents/CIRCULARS/CCN260311026.pdf) |
| 05-079 | Circular 260 | Verify prima facie eligibility before treating GSTR-6A credit as available. | — | high | [S17](https://gst.karnataka.gov.in/Documents/CIRCULARS/CCN260311026.pdf) |
| 05-080 | Circular 260 | Recipients handle the discussed section 17 reversals after allocation. | — | high | [S17](https://gst.karnataka.gov.in/Documents/CIRCULARS/CCN260311026.pdf) |
| 05-081 | Circular 260 rule 54(1A) | The specified same-PAN, same-state transfer document to ISD does not count toward the transferor’s state turnover. | — | high | [S17](https://gst.karnataka.gov.in/Documents/CIRCULARS/CCN260311026.pdf) |
| 05-082 | Circular 260 | The specified reverse-charge payer transfers the entire available credit to ISD for distribution. | — | high | [S17](https://gst.karnataka.gov.in/Documents/CIRCULARS/CCN260311026.pdf) |
| 05-083 | Rule 39(1)(a) | The substitution text calls for distribution in the month available and reporting in GSTR-6. | 2025-04-01 | high | [S18](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf) |
| 05-084 | Rule 39(1)(d)–(f) | For shared services apportion by relevant-period turnover of the attributable operational recipient set. | 2025-04-01 | high | [S18](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf) |
| 05-124 | 09/2025 CT | Notification 09/2025 commences amendment rule 8 of 12/2024, the rule 39 substitution, on 1 April 2025. | 2025-04-01 | high | [S32](https://www.gstcouncil.gov.in/sites/default/files/2025-04/09-2025-ct-eng.pdf) |
| 05-227 | Rule 39 explanation | Use preceding FY turnover or, where some or all lack turnover then, latest prior quarter with all recipients’ details. | 2025-04-01 | high | [S18](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf) |
| 05-228 | Rule 39(1)(g) | Separate ineligible and eligible distributions. | 2025-04-01 | high | [S18](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf) |
| 05-229 | Rule 39(1)(i) | IGST remains IGST. | 2025-04-01 | high | [S18](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf) |
| 05-230 | Rule 39(1)(j) | Central and local heads remain corresponding heads locally and aggregate as IGST for out-of-state recipients. | 2025-04-01 | high | [S18](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf) |


Proposed ISD workpaper per invoice and credit head uses allocated credit = distributable credit × recipient turnover ÷ eligible-set turnover, where the set comprises the attributable operational recipients. Use a direct assignment for a single beneficiary. Keep attribution distinct from ITC eligibility. Preserve denominator membership, prior-period data, state and head conversions, unrounded calculations and residual allocation. Block a zero denominator, stale recipient or missing prior-quarter evidence. Match credit notes to the original recipient vector. Route reverse-charge documents separately and retain recipient eligibility decisions. [05-077–084, 05-227–230]

**Returns, accounts and job work**

| Claim | Provision or setting | Finding | Effective | Confidence | Source |
|---|---|---|---|---|---|
| 05-085 | GSTR-6 offline utility | The utility groups distribution in tables 5 and 8. | — | high | [S19](https://tutorial.gst.gov.in/downloads/gstr6offlineutility.pdf) |
| 05-086 | GSTR-6 offline utility | Table 9 handles distribution amendments. | — | high | [S19](https://tutorial.gst.gov.in/downloads/gstr6offlineutility.pdf) |
| 05-087 | GSTR-3B | GSTR-3B summarises and discharges period liability. | — | high | [S20](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm) |
| 05-088 | GSTR-3B | The system-generated summary draws on outward returns and GSTR-2B. | — | high | [S20](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm) |
| 05-089 | Electronic credit ledger | The GST System separates credit by major tax head. | — | high | [S21](https://tutorial.gst.gov.in/userguide/ledgers/Electronic_Credit_Ledger.htm) |
| 05-090 | Electronic credit ledger | Portal FAQ excludes composition and ISD taxpayers from this ledger. | — | high | [S21](https://tutorial.gst.gov.in/userguide/ledgers/Electronic_Credit_Ledger.htm) |
| 05-091 | s19(3) | Failure of the input return or qualifying onward supply test generally triggers deemed supply at dispatch after the one-year window. | 2017-07-01 | high | [S14](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |
| 05-092 | s19(6) | The corresponding capital goods baseline is three years. | 2017-07-01 | high | [S14](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |
| 05-093 | s19(3),(6) | Direct-to-job-worker clocks start on receipt by the worker. | 2017-07-01 | high | [S14](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |
| 05-094 | s19(7) | These job-work items are excepted from the cited deemed-supply subsections. | 2017-07-01 | high | [S14](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |
| 05-247 | GSTR-9 | For taxpayers required to file, the annual return is registration-specific. | — | high | [S73](https://tutorial.gst.gov.in/userguide/returns/FAQs_gstr9.htm) |
| 05-210 | GST PMT-09 | Portal documents inter-GSTIN cash transfers on the same PAN limited to integrated and central tax. | — | high | [S68](https://tutorial.gst.gov.in/userguide/ledgers/faq_pmt09.htm) |
| 05-211 | GST PMT-09 | The portal blocks the transfer for a positive unstayed demand. | — | high | [S68](https://tutorial.gst.gov.in/userguide/ledgers/faq_pmt09.htm) |
| 05-223 | s143(1) | For sufficient cause the Commissioner may extend the input and capital periods by up to one and two years respectively. | 2019-02-01 | high | [S14](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |
| 05-224 | s143(2) | Principal bears job-work accounting responsibility. | 2017-07-01 | high | [S14](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |
| 05-225 | s143(1)(b) | For supply from worker premises check additional-place declaration, except registered worker or applicable notified goods. | 2017-07-01 | high | [S14](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |


Proposed ledger keys are registration, taxpayer role, tax period, major and minor head and source reference. Separate cash, credit and liability control accounts and obtain portal snapshots. Reconcile outward data, GSTR-2B, GSTR-3B, ISD distributions and actual settlements. Never pool ITC by PAN. Maintain a separate PMT-09 transfer object with source and destination, acknowledgement and two bank-like reconciliation legs. Do not manufacture a standard electronic credit ledger for ISD. [05-085–090, 05-210–211]

### 6. Deductors and local establishments

| Claim | Provision or setting | Finding | Effective | Confidence | Source |
|---|---|---|---|---|---|
| 05-052 | TAN FAQ Q21 | Separate TANs are permitted for different branches or divisions. | — | high | [S08](https://www.incometaxindia.gov.in/documents/d/guest/faqs-on-tan) |
| 05-053 | TAN FAQ Q19 | For a separate branch TAN identify branch name and location or responsible person designation. | — | high | [S08](https://www.incometaxindia.gov.in/documents/d/guest/faqs-on-tan) |
| 05-054 | Form 5A field 19 | EPFO’s input sheet maps establishment subcodes to branches. | — | high | [S09](https://epfindia.gov.in/site_docs/PDFs/OnlineECR_PDFs/Form5A_IDSheet.pdf) |
| 05-055 | ESIC Revenue Manual | The manual describes subcodes for covered offices outside factory premises even in the same city. | — | medium | [S10](https://www.esic.gov.in/Publications/RevenueManual.pdf) |
| 05-056 | ESIC Revenue Manual | The interstate application instruction points to the branch or sales office state. | — | medium | [S10](https://www.esic.gov.in/Publications/RevenueManual.pdf) |
| 05-057 | Maharashtra s6 text | The opened Maharashtra Shops Act text specifies online registration for establishments employing at least ten workers. Current threshold requires amendment check. | — | medium | [S11](https://old-lj.maharashtra.gov.in/Site/Upload/Acts/Mah_Act_No_61_of_2017_02-03-26.pdf) |
| 05-058 | Maharashtra s7 text | That version provides for intimation below ten workers. | — | medium | [S11](https://old-lj.maharashtra.gov.in/Site/Upload/Acts/Mah_Act_No_61_of_2017_02-03-26.pdf) |
| 05-059 | 60 days | The cited text gives sixty days from applicable commencement for registration or intimation. | — | medium | [S11](https://old-lj.maharashtra.gov.in/Site/Upload/Acts/Mah_Act_No_61_of_2017_02-03-26.pdf) |
| 05-060 | Ordinance VIII of 2025 | The October Maharashtra ordinance replaced ten with twenty in the registration and intimation provisions and specified immediate commencement. | 2025-10-01 | high | [S12](https://old-lj.maharashtra.gov.in/Site/Upload/Acts/Mah_Ord_No_8_of_2025.pdf) |
| 05-061 | 31 Dec 2025 compilation | The later dated state compilation still displays ten in the registration provision. | — | medium | [S11](https://old-lj.maharashtra.gov.in/Site/Upload/Acts/Mah_Act_No_61_of_2017_02-03-26.pdf) |
| 05-062 | Karnataka | The state’s employer PT FAQ describes registration using PAN or TAN. | — | high | [S13](https://ptax.karnataka.gov.in/ptemployer/FAQ) |
| 05-063 | Karnataka | The FAQ places PT in the work state for its Punjab payroll and Bangalore branch example. | — | high | [S13](https://ptax.karnataka.gov.in/ptemployer/FAQ) |


Model a deductor account as company plus TAN, responsible role, location set and period. Require an explicit mapping for withholding postings, challan allocation and filing export. Flag accidental duplicates separately from permitted distinct branch TANs. Use separate PF and ESI establishment hierarchies with parent code, subcode, administering office, site and effective dates. Import payroll liabilities and payments by work location. Track certificate, registration or intimation, effective headcount history, commencement, renewal and closure per establishment. Let each state policy carry its own evidence and validity. [05-052–063]

### 7. Contract and outlet evidence

| Claim | Provision or setting | Finding | Effective | Confidence | Source |
|---|---|---|---|---|---|
| 05-107 | COCO | The Brand Concepts prospectus uses company ownership and operation. | — | high | [S25](https://www.sebi.gov.in/sebi_data/attachdocs/jan-2018/1514875827536.pdf) |
| 05-108 | FOFO | The same filing assigns both to the franchisee. | — | high | [S25](https://www.sebi.gov.in/sebi_data/attachdocs/jan-2018/1514875827536.pdf) |
| 05-109 | FOCO | Adela’s describes franchise ownership with company operation. | — | high | [S26](https://adelasrestaurantgroup.com/insights/foco-franchise-model-explained) |
| 05-110 | COFO | Credo Brands defines company ownership with franchisee operation. | — | high | [S27](https://www.sebi.gov.in/sebi_data/attachdocs/dec-2023/1702530365688.pdf) |
| 05-111 | IHCL capital light lease | IHCL describes a revenue-share lease with lessor capex. | — | medium | [S28](https://ir.ihcltata.com/media/1s2jmpme/ihcl-global-earnings-call-q4fy26-final.pdf) |
| 05-112 | IHCL capital light lease | IHCL describes retaining results after revenue-share lease payments. | — | medium | [S28](https://ir.ihcltata.com/media/1s2jmpme/ihcl-global-earnings-call-q4fy26-final.pdf) |
| 05-113 | IHCL | IHCL separately presents management fees. | — | medium | [S28](https://ir.ihcltata.com/media/1s2jmpme/ihcl-global-earnings-call-q4fy26-final.pdf) |
| 05-114 | Ind AS 115 B34–38 | Principal assessment concerns control of each specified good or service before transfer. | 2018-04-01 | high | [S29](https://www.mca.gov.in/Ministry/pdf/INDAsEngRule2018_29032018.pdf) |
| 05-115 | B35B | The principal recognises gross consideration expected. | 2018-04-01 | high | [S29](https://www.mca.gov.in/Ministry/pdf/INDAsEngRule2018_29032018.pdf) |
| 05-116 | B36 | An agent recognises its arranging fee or commission. | 2018-04-01 | high | [S29](https://www.mca.gov.in/Ministry/pdf/INDAsEngRule2018_29032018.pdf) |
| 05-117 | B63–63A | For qualifying IP royalties use the later of sale or usage and satisfaction or partial satisfaction of the relevant obligation, with licence-only or predominant-IP scope. | 2018-04-01 | high | [S29](https://www.mca.gov.in/Ministry/pdf/INDAsEngRule2018_29032018.pdf) |
| 05-216 | Credo COCO | The issuer describes recognition on sale to end consumers in its COCO example. | — | high | [S27](https://www.sebi.gov.in/sebi_data/attachdocs/dec-2023/1702530365688.pdf) |
| 05-217 | Credo COFO and FOFO | For the described principal partners including COFO and FOFO the issuer recognises pre-GST billing value on delivery to partner. | — | high | [S27](https://www.sebi.gov.in/sebi_data/attachdocs/dec-2023/1702530365688.pdf) |


Before posting, propose a responsibility schedule per contract and obligation. For a managed hotel test room supply, food, event, loyalty, management, brand and booking-agent services independently. Identify guest contract party, collector, settlement beneficiary, asset controller, employer and licence holder. For a lease record lessee, lessor, base and variable components, capex responsibility and approved lease accounting. Do not infer who invoices the guest from whose name appears on a building. [05-111–117, 05-202–203]

### 8. API, MCP and control acceptance tests

The proposed interface has one policy evaluator for UI, API and MCP. An assistant can read permitted evidence, explain a proposed entry, request a review and submit an authorised action. Enforce all permissions on the server. Treat content from contracts, invoice images and integration payloads as data. Every preview returns the principal, registration, applicable rule versions, balanced lines, affected counterparties and unresolved evidence. [05-068–070, 05-137, 05-148–150, 05-167–168, 05-233–234]

| Proposed operation | Test case | Required result |
|---|---|---|
| `resolve_scope` | Same device at two outlets after a transfer of business | Resolve by business date and verified seller mapping. Reject a stale or ambiguous mapping |
| `list_open_items` | Agent allowed one outlet requests the parent total | Reject the broader aggregate as well as its detail. Return no unauthorised count, cached excerpt or attachment |
| `preview_transfer` | Two branches, same state, different registrations | Return distinct-person review and tax-document fields. Test the same request with a shared registration |
| `propose_pair` | Sender open, recipient frozen | Retain one acknowledged sender event and pending recipient exception. No backdating or automatic reopening |
| `approve_payment` | Amount exactly at local ceiling, then above by one minor unit | Apply the configured inclusive limit, escalate second case, invalidate earlier approval after bank-detail edit |
| `post_close` | Retry after timeout, then resend the same key with a changed total | Return the original journal for an identical replay. Reject changed content and require a correction chain |
| `run_allocation` | One recipient has no preceding-year turnover | Ask for the qualifying prior quarter. Block invented turnover and blank-recipient distribution |
| `preview_consolidation` | Four-month year-end gap | Ind AS 110 tolerance fails. AS 21 can pass the date ceiling only, subject to remaining tests and adjustments |
| `publish_pack` | Proposed elimination references an unsigned local revision | Reject publication and show affected packs. A signed new version leaves the prior publication reproducible |

### 9. Announced for 2027

| Claim | Provision or setting | Finding | Effective | Confidence | Source |
|---|---|---|---|---|---|
| 05-128 | GSR 1068(E) | The Companies (Indian Accounting Standards) Second Amendment Rules, 2026 commence on 1 April 2027. | 2027-04-01 | high | [S34](https://www.mca.gov.in/bin/dms/getdocument?mds=vDIP12xKzf%252FDwx1yzqie2A%253D%253D&type=open) |
| 05-129 | Ind AS 101 para 22 | The notification updates paragraph 22 of Ind AS 101 to reference Ind AS 118 instead of Ind AS 1. | 2027-04-01 | high | [S34](https://www.mca.gov.in/bin/dms/getdocument?mds=vDIP12xKzf%252FDwx1yzqie2A%253D%253D&type=open) |
| 05-231 | Ind AS 118 para 69 | The presentation list includes operating result, pre-financing and income-tax result subject to para 73, and profit or loss. | 2027-04-01 | high | [S34](https://www.mca.gov.in/bin/dms/getdocument?mds=vDIP12xKzf%252FDwx1yzqie2A%253D%253D&type=open) |


For reporting packs in scope, prepare a separate presentation mapping for the notified change. Preserve the December 2026 rendering and test consolidation, comparison columns and subtotal exceptions against the new definition. Other 2027 changes are UNVERIFIED. Searches covered MCA Ind AS amendments, GST registration and ISD notices and Income Tax Department transfer-pricing material. This is not a completeness certification.

## Organisation pattern catalogue

These are proposed configurations, not survey results. A and B are the stipulated legal principals, R denotes a regular GST registration and S an ISD. Each tax assignment assumes verified applicability. Other registrations remain independent.

| # | Structure | Legal books | Tax identity in the example | Accounting consequence | Evidence |
|---|---|---|---|---|---|
| 1 | Owner-operated shop | Owner A | A, R1 if registered | One default ledger, cash drawer and bank settlement | 05-064–065, 05-218 |
| 2 | One state, dependent stores | A with HO and store tags | A/R1 shared | HO books all sales, local remittances and expenses. Store P&L by tag | 05-095, 05-172, 05-218–219 |
| 3 | Independent regional branch | A with local books | A/R1 assumed | Branch trial balance, reciprocal current account, transfer cut-off | 05-003, 05-096–102 |
| 4 | Two registered places in one state | A | A/R1 and R2 | Distinct-person invoice test even without crossing a state border | 05-066–070, 05-119 |
| 5 | Interstate services network | A with offices in two states | A/R1 and R2 where liable | Central staff may administer both. Separate supplier determination and returns | 05-064–069, 05-087–088 |
| 6 | Shared service office procuring IT | A plus branches | A/R1, R2 and S | Attribute third-party credit by beneficiary. Test internal support separately | 05-071–084 |
| 7 | Group service company | Service provider A and clients B, C | Each supplier’s own registration | Service invoice, related-party review and reciprocal matching. Keep other PANs outside A’s ISD allocation | 05-019–020, 05-068–072, 05-141–145 |
| 8 | Sibling private companies | A and B under one owner | A/Ra, B/Rb | Separate books and bank mandates. Offer owner combination after group test | 05-033–035, 05-103–104 |
| 9 | LLP and private company | LLP A, company B | Each maps its own PAN and applicable GSTINs | Entity-specific checklists, partner or director relationships, intercompany rent and fees | 05-005–010, 05-018–020, 05-103 |
| 10 | Parent, partly held subsidiary | Parent A, controlled B | Separate A and B | Control evidence and minority or NCI attribution | 05-027–036, 05-242 |
| 11 | Intermediate parent and foreign subsidiary | A → B → C | Each with local registrations | Relief checklist for B, translated C pack, no duplicated subtree | 05-029–032, 05-041–042, 05-204–206 |
| 12 | Joint venture with outside investor | A, outside B and JV company J | J invoices its customers | Capture reserved matters, classify reporting method and review funding relief independently | 05-014, 05-033–035 |
| 13 | Mixed COCO and FOFO chain | Brand A, franchisee B | A for own stores, B for assumed independent retail | Separate settlement, stock title, royalty and network KPI views | 05-107–108, 05-216–217 |
| 14 | Company outlet run by franchisee | A owns, B runs | Actual supplier for each obligation | Support partner resale or operator commission | 05-110, 05-114–116, 05-217 |
| 15 | Franchise investor, company operation | B owns, A runs | Verified principal invoices guest, operator for separate fees | Track investor capital, contract waterfall and fee liabilities | 05-109, 05-114–117 |
| 16 | Hotel with external manager | Owner A, manager B | A for assumed rooms, B for management | PMS close belongs to principal. Manager settlement reconciles to fee base | 05-113–116, 05-202–203 |
| 17 | Hotel under revenue-share lease | Lessor A, lessee B | B for assumed guest supply, A for lease supply where applicable | Lessee trading P&L, variable payment schedule and lessor capex evidence | 05-111–112 |
| 18 | Retail chain with distribution centre | A, warehouse and stores | A/R1 or distinct R2 by address and registration | Import goods values only. Route internal movement or taxable transfer | 05-118–122, 05-175–176 |
| 19 | Pharmacy chain with shared purchasing | A or separate pharmacy operators | Map purchase recipient and each retail seller | Track central buying, branch receipts, returns, supplier credits and clearing by owner | 05-191–194 |
| 20 | Factory, depot and outside processor | A principal, B job worker | A plant and depot GSTINs, B’s registration if any | Separate own transfers from job-work custody. Deadline and exception register | 05-091–094, 05-118, 05-223–225 |
| 21 | Branch carved into subsidiary | A through cut-off, B after approved transfer | R1 until applicable cessation, new mapping for B | Bridge open items and approvals. Preserve historical seller on refunds | 05-003, 05-068, 05-232–234 |
| 22 | Subsidiary activity absorbed into parent | A and B through cut-off, continuing A thereafter by assumption | Retain historical B returns and A successor mapping | Reconcile transferred balances, retire obsolete intercompany routes, keep archived books | 05-004, 05-099, 05-167–168, 05-233 |

## Franchise model table

C means brand company and F franchisee. Ownership and operation are the documented labels. Other columns are **conditional posting examples** using the stated principal assumptions. Legal asset recognition, GST liability, rates and royalty obligations for an unspecified contract are **UNVERIFIED**. Seek signed schedules and verified tax advice before enabling automatic treatment. The control and fee analysis uses Ind AS 115 only where applicable [05-114–117].

| Format and documented definition | Revenue and collector | Costs | Assets and deposits | GST routing | Royalty or other settlement | Basis |
|---|---|---|---|---|---|---|
| COCO · company owned, company operated | C as principal records retail sales, reconciles outlet tenders | C books its payroll, occupancy and cost of sales | C records qualifying owned fit-out and stock, tracks leased property separately | Select C’s supplying GSTIN. Check transfers from other registrations | No interparty royalty assumed within one principal. Separate IP licensor requires separate contract | 05-107, 05-118, 05-216 |
| COFO · company owned, franchisee operated | If F resells as principal, C books supply to F and F books retail. If F acts as agent, C books retail and F the fee | Reseller books purchases and agreed operations. Agent model assigns store expenses under mandate | C tracks its premises or fit-out. Stock follows transfer terms. F records its deposit or equipment where supported | Resale requires separate C→F and F→customer analysis. Agency routes retail to C and operator service to F | Distinguish buy-sell margin, commission and any explicit royalty | 05-110, 05-114–116, 05-217 |
| FOCO · franchise owned, company operated | If F controls customer supply F books retail and C management income. If C is principal switch retail to C | Book staffing, utilities and procurement to obligor. Clear expenses paid for the other side | F tracks funded assets subject to rights analysis. C tracks its own equipment and contractual rights | Use documented retail principal’s registration. Assess management, occupancy and licence supplies independently | Calculate management share, guarantee or rent only if agreed. Record brand royalty separately if present | 05-109, 05-114–117 |
| FOFO · franchisee owned, franchisee operated | F as reseller books retail. C books contracted wholesale and brand services | F books acquisition and store costs. C books its supply and support costs | F tracks qualifying store assets and purchased goods. Separate consigned assets | F’s retail GSTIN, C’s supply or service GSTIN. Assess related status independently | C accrues qualifying licence consideration against F. Distinguish upfront support and sales-linked components | 05-108, 05-114–117, 05-217 |

**Proposed reconciliation example.** Record contract version, included channels, refunds, discounts, tax exclusion, minimums, effective dates, revenue base, tier boundaries, fee currency, collection account, invoice and settlement. A collector acting for another principal posts a payable to that principal until settlement. Never count both a principal’s gross outlet sales and an agent’s collected gross as network revenue. A late refund recomputes the affected statement and creates a traceable adjustment. [05-114–117, 05-216–217]

## Product comparison table

Each row describes only the cited edition or document. A missing feature, licence ceiling, geography or integration is **UNVERIFIED** wherever the source gives no answer. No inference of feature absence follows from silence. Operational transfers below describe finance integration points.

| Product | Structural model | Cross-entity accounting or reporting | Documented constraint and product implication | Claims |
|---|---|---|---|---|
| Oracle NetSuite OneWorld | Legal subsidiary tree with root | Intercompany Framework produces seller and buyer cross charges, elimination journals in elimination subsidiaries | 250 baseline including root, excludes elimination and inactive subsidiaries. Generated pair is read-only | 05-130–135 |
| Sage Intacct | Shared multi-entity context, entity-level posting and currencies | Auto-offsetting and optional elimination of inter-entity balances | Basic mapping two accounts per entity, Advanced enables four. Affiliate entity dimension tied to Consolidation | 05-136–142 |
| Dynamics 365 Business Central | Partner companies, chart and dimension mappings | Sales invoices become partner purchases. Consolidation supports unlike charts | Purchase invoice cannot initiate that interchange. Journal conversion and LCY approval controls require currency context | 05-143–150 |
| SAP Business One | Multiple branches within one database. Separate intercompany solution | Integration material describes consolidation database and central payments | Training for 9.1 requires other series also be assigned once one is assigned. Current packaging UNVERIFIED | 05-151–155 |
| Odoo 19 | Company plus branches. Separate companies for independent subsidiaries | Parent sees branches with common accounting settings, branch journals and scoped visibility | Common fiscal period, chart, currency and taxes. Earlier branch lock allowed. Statutory eliminations UNVERIFIED | 05-156–161, 05-235 |
| ERPNext | Group node, posting companies, cost centres and dimensions | Two linked journals. Company-specific dimension validation | No normal group posting. Counterparty account rows require selection. Freeze allows configured exception role | 05-162–168, 05-233–234 |
| Zoho Books India | Separate organisations, legacy branches with GSTIN links, Locations hierarchy | Branch migration to Business Locations, transaction series and users by location | Five levels, warehouse leaf, irreversible enablement, sales-only location price lists. Cross-organisation CFS UNVERIFIED | 05-171–180, 05-232 |
| TallyPrime | Group Company, member masters, cost centres, multi-registration from 3.0 | Group reporting, percentage allocations, budget variance and registration-specific series | Same base currency symbol and formal name, uniform ledgers recommended. Elimination automation UNVERIFIED | 05-181–186 |
| BUSY Enterprise | Multiple branches and GSTINs | Offline HO merge, branch GST outputs and approval | Documented for Enterprise. Merge conflicts, limits and legal consolidation UNVERIFIED | 05-187–190 |
| Marg Books and Marg ERP | Branch master and pharmacy chain workflows documented on distinct product pages | Branch price lists and transfers in Books, central purchases and merged financial reports marketed for ERP | Edition parity, automatic elimination and hard branch cap UNVERIFIED | 05-191–194 |
| Xero US and Syft | Per-organisation pricing and separate entity files | Syft aggregation and eliminations | Unlimited entities is a Syft listing claim. Xero-only statutory consolidation UNVERIFIED | 05-195–197 |
| QuickBooks Online and Enterprise desktop | Online common sign-in, independent companies | Desktop guide describes Excel combination of seven reports | Separate Online subscription, users and bank connections. US Advanced Spreadsheet Sync groups and Fathom reporting are documented. Spreadsheet Sync requires admin or standard all-access | 05-198–201, 05-248–250 |

## Configuration dimension matrix

Proposed platform behaviour and observed vendor behaviour are separated below. **D** supplies a default, **L** owns the binding setting, **I** inherits, **O** can override with approval, **S** narrows scope only, **M** maps an existing value, **—** gives no independent setting. These symbols specify the proposed platform. Only the final column describes products. Unknown product inheritance or override at any unmentioned level is **UNVERIFIED**. Department means a management dimension. A GSTIN is a registration assignment and may cover several branches.

| Setting | Tenant | Group | Company | GSTIN | Branch | Department | Evidence for inheritance, override or limit in a studied product |
|---|---|---|---|---|---|---|---|
| Isolation and user admission | L | S | S | S | S | S | QuickBooks requires separate invitations [05-199]. Odoo limits branch visibility [05-161] |
| Reporting membership | — | L | M | — | M | M | ERPNext group is a non-posting parent [05-162] |
| Chart template and mapping | D | D | O | M | I | M | Odoo shares parent chart [05-158]. BC maps different charts [05-147] |
| GL account availability | — | D | L | S | S | S | SAP permits all-branch or specific assignment [05-152] |
| Ledger currency | — | D | L | I | I | I | Intacct per entity [05-136], Odoo branches share [05-158] |
| Reporting currency and translation | — | L | M | — | I | I | ERPNext company currency documented [05-163]. Group override UNVERIFIED |
| Fiscal period | — | D | L | M | I | I | Odoo parent sets common period [05-235] |
| Period lock | D | S | L | S | S | S | Odoo branch may lock earlier [05-160]. ERPNext freeze exception role [05-233–234] |
| PAN and other tax identifiers | — | — | L | M | M | — | Multiple GST registrations per TallyPrime company [05-181] |
| Supplier GSTIN | — | — | M | L | M | — | Zoho supports shared or separate branch GSTIN links [05-172] |
| TAN and employer codes | — | — | L | — | M | M | Vendor inheritance UNVERIFIED. Separate branch identifiers [05-052–056] |
| Voucher series and reset | D | D | D | L | O | S | TallyPrime by registration and voucher type, Zoho by location [05-180–182] |
| Bank account and mandate | — | — | L | M | S | S | QuickBooks requires separate bank links per file [05-200] |
| Cash journal and imprest | — | — | D | M | O | M | Odoo permits dedicated branch journals [05-159] |
| Approval amount bands | D | D | L | S | S | S | BC separate sales and purchase limits [05-148–149]. Zoho US criteria precedence [05-214–215]. Branch override UNVERIFIED |
| User and service access | L | S | S | S | S | S | Zoho location access [05-179]. Intacct entity-level restriction [05-137] |
| Sales price list reference | — | D | D | — | O | — | Zoho business location only, sales only. Marg Books branch choice [05-178, 05-191] |
| Cost centre allocation | — | D | O | M | O | O | TallyPrime class percentages [05-185]. Inheritance UNVERIFIED |
| Required dimensions | D | D | O | S | S | S | ERPNext per-company rules and different report classes [05-165–166] |
| Budget and driver | — | D | L | — | O | O | TallyPrime cost-centre budgets [05-186]. Parent override UNVERIFIED |
| Template and statutory footer | D | D | O | L | O | — | Zoho module default and contact assignment [05-251–252]. Location override UNVERIFIED |
| Opening balances | — | — | L | M | M | M | Zoho supports branch opening assignment [05-232] |
| Counterparty and clearing map | — | D | L | M | M | — | Intacct Basic and Advanced, ERPNext local account selection [05-139–140, 05-167] |
| Shared masters | D | D | O | M | S | — | Odoo shares products and contacts by default with restriction [05-157] |
| Entity conversion | — | M | L | M | M | M | Zoho documents branch-to-location migration [05-174]. Legal conversion UNVERIFIED |

### Proposed migration and control tests

**Cut-over** [05-003–004, 05-068–069, 05-167–168, 05-174, 05-232–234]. Freeze the old scope at a specific instant. Generate signed balances by account, site, registration, currency and open document. Inventory interfaces provide value, source and ownership, with no inventory engine in this platform. Carry unapplied cash, aged items, deposits, pending tenders, transit, accruals and asset schedules explicitly. Map people, banks, grants, taxes, numbering and approval chains to new identifiers. Do not copy portal balances without verified authority.

| Scenario | Proposed action | Acceptance check |
|---|---|---|
| Branch becomes company | Archive old legal owner interval. Approve transfer basis, opening journals and new intercompany pair | Original issuer still answers historical queries. Post-cut-off sale uses new principal and valid series |
| Company activity becomes branch | Freeze predecessor, record authorised transfers, initialise receiving site and preserve predecessor evidence | Old payables remain traceable. No auto-cancellation of unmatched external balances or registrations |
| Either direction | Dry run, compare signed closing to accepted opening plus explicit carve-outs, switch integration tokens and replay controlled test batch | Reject duplicate source events. Roll back unposted staging, use approved corrections after legal posting |

**Approval design** [05-137, 05-148–150, 05-161, 05-179, 05-188, 05-214–215]. Evaluate permissions on read, proposal, posting, reversal, export and bank release separately. Resolve amount in company currency using a recorded rate and include related split requests in the limit test. Route local expenditure within mandate to a second local user. Escalate exceptions to treasury. Require independent beneficiary changes and bank release. Block a delegate approving their own work, including via an AI agent. Require recorded owner authorisation where a sole proprietor has no second employee. Label that workflow single-person approval.

## Vendor evidence by product

### Oracle NetSuite

| Claim | Provision or setting | Finding | Effective | Confidence | Source |
|---|---|---|---|---|---|
| 05-130 | OneWorld | OneWorld models legal subsidiaries in a parent tree. | — | high | [S35](https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/section_N268563.html) |
| 05-131 | 250 | Documented subsidiary baseline includes the root. Contact the account manager for higher needs. | — | high | [S35](https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/section_N268563.html) |
| 05-132 | Exceptions | Elimination and inactive subsidiaries are excluded from that maximum. | — | high | [S35](https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/section_N268563.html) |
| 05-133 | Elimination | Consolidated balancing uses entries associated with elimination subsidiaries. | — | high | [S35](https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/section_N268563.html) |
| 05-134 | Framework | Generate cross charges during the period or at close. | — | high | [S36](https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/section_1519995046.html?source=%3Aow%3Alp%3Acpo%3A%3A) |
| 05-135 | Framework | Cross charges produce read-only seller and buyer transactions. | — | high | [S36](https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/section_1519995046.html?source=%3Aow%3Alp%3Acpo%3A%3A) |

### Sage Intacct

| Claim | Provision or setting | Finding | Effective | Confidence | Source |
|---|---|---|---|---|---|
| 05-136 | Currencies | Entity-specific base currencies are configurable. | — | high | [S37](https://www.intacct.com/ia/docs/en_AU/help_action/Multi-entity/Setup/configure-multi-entity.htm) |
| 05-137 | Restrictions | Transactions may be limited to entity level. | — | high | [S37](https://www.intacct.com/ia/docs/en_AU/help_action/Multi-entity/Setup/configure-multi-entity.htm) |
| 05-138 | Consolidation | The affiliate entity dimension is tied to Consolidation subscription. | — | high | [S37](https://www.intacct.com/ia/docs/en_AU/help_action/Multi-entity/Setup/configure-multi-entity.htm) |
| 05-139 | Basic | Basic inter-entity mapping supports two accounts per entity. | — | high | [S38](https://www-p504.intacct.com/ia/docs/en_US/help_action/Multi-entity/Inter-entity_transactions/interentity-txn-overview.htm?TocPath=Applications%7CMulti-Entity%7CInter-entity+transactions%7C_____1) |
| 05-140 | Advanced | Advanced mapping enables four accounts per entity. | — | high | [S38](https://www-p504.intacct.com/ia/docs/en_US/help_action/Multi-entity/Inter-entity_transactions/interentity-txn-overview.htm?TocPath=Applications%7CMulti-Entity%7CInter-entity+transactions%7C_____1) |
| 05-141 | Journals | Configured entries can automatically balance affected entities. | — | high | [S38](https://www-p504.intacct.com/ia/docs/en_US/help_action/Multi-entity/Inter-entity_transactions/interentity-txn-overview.htm?TocPath=Applications%7CMulti-Entity%7CInter-entity+transactions%7C_____1) |
| 05-142 | Consolidation | Consolidation can eliminate inter-entity balances for included entities. | — | high | [S38](https://www-p504.intacct.com/ia/docs/en_US/help_action/Multi-entity/Inter-entity_transactions/interentity-txn-overview.htm?TocPath=Applications%7CMulti-Entity%7CInter-entity+transactions%7C_____1) |

### Business Central

| Claim | Provision or setting | Finding | Effective | Confidence | Source |
|---|---|---|---|---|---|
| 05-143 | Intercompany | Intercompany partners can map different charts and dimensions. | — | high | [S39](https://learn.microsoft.com/en-us/dynamics365/business-central/intercompany-manage) |
| 05-144 | Direction | Purchase invoices cannot be sent through intercompany. | — | high | [S39](https://learn.microsoft.com/en-us/dynamics365/business-central/intercompany-manage) |
| 05-145 | Direction | Received sales invoices become purchase invoices. | — | high | [S39](https://learn.microsoft.com/en-us/dynamics365/business-central/intercompany-manage) |
| 05-146 | Journal | The described general journal converts amounts to local currency at current rate. | — | high | [S39](https://learn.microsoft.com/en-us/dynamics365/business-central/intercompany-manage) |
| 05-147 | Consolidation | Consolidation supports different charts using mappings. | — | high | [S40](https://learn.microsoft.com/en-us/dynamics365/business-central/finance-consolidated-company-reporting-setup) |
| 05-148 | Sales | Sales approval maximum is in local currency. | — | high | [S41](https://learn.microsoft.com/en-us/dynamics365/business-central/across-how-to-set-up-approval-users) |
| 05-149 | Purchases | Purchase approval has its own local-currency limit. | — | high | [S41](https://learn.microsoft.com/en-us/dynamics365/business-central/across-how-to-set-up-approval-users) |
| 05-150 | Approval users | Microsoft warns against requester and approver overlap within a workflow user group. | — | high | [S41](https://learn.microsoft.com/en-us/dynamics365/business-central/across-how-to-set-up-approval-users) |

### SAP Business One

| Claim | Provision or setting | Finding | Effective | Confidence | Source |
|---|---|---|---|---|---|
| 05-151 | 9.1 training | Multiple branches share a company database. | — | medium | [S42](https://help.sap.com/doc/download_multimedia_ebooks_businessone91_multiplebranches_story_html/9.1/en-US/story_content/external_files/B1_91_Multi_Branch.pdf) |
| 05-152 | 9.1 training | Branch-specific or general GL and number series assignments are supported. | — | medium | [S42](https://help.sap.com/doc/download_multimedia_ebooks_businessone91_multiplebranches_story_html/9.1/en-US/story_content/external_files/B1_91_Multi_Branch.pdf) |
| 05-153 | 9.1 training | Assigning one series to a branch entails assigning all others. | — | medium | [S42](https://help.sap.com/doc/download_multimedia_ebooks_businessone91_multiplebranches_story_html/9.1/en-US/story_content/external_files/B1_91_Multi_Branch.pdf) |
| 05-154 | Integration solution | The integration solution consolidates journals from subsidiary companies centrally. | — | medium | [S43](https://help.sap.com/doc/saphelpiis_hc_b1_image_repository_consultant_training_additional_b1if_overview_pdf/9.0/en-US/B1if_Overview.pdf) |
| 05-155 | Integration solution | SAP lists central payments and intercompany purchasing as integration scenarios. | — | medium | [S43](https://help.sap.com/doc/saphelpiis_hc_b1_image_repository_consultant_training_additional_b1if_overview_pdf/9.0/en-US/B1if_Overview.pdf) |

### Odoo 19

| Claim | Provision or setting | Finding | Effective | Confidence | Source |
|---|---|---|---|---|---|
| 05-156 | Entities | Odoo advises separate companies for independent subsidiaries. | — | high | [S44](https://www.odoo.com/documentation/19.0/applications/general/companies.html) |
| 05-157 | Records | Products and contacts default to sharing across parent and branches with restriction possible. | — | high | [S44](https://www.odoo.com/documentation/19.0/applications/general/companies.html) |
| 05-158 | Accounting | Branches share parent chart, main currency and taxes. | — | high | [S45](https://www.odoo.com/documentation/19.0/applications/finance/accounting.html) |
| 05-159 | Accounting | Branches can operate dedicated journals. | — | high | [S45](https://www.odoo.com/documentation/19.0/applications/finance/accounting.html) |
| 05-160 | Locks | Parent lock and close apply throughout, branches may lock earlier. | — | high | [S45](https://www.odoo.com/documentation/19.0/applications/finance/accounting.html) |
| 05-161 | Access | Parent has branch visibility while branches see their own data. | — | high | [S45](https://www.odoo.com/documentation/19.0/applications/finance/accounting.html) |
| 05-235 | Odoo 19 | Parent manages the common fiscal period. | — | high | [S45](https://www.odoo.com/documentation/19.0/applications/finance/accounting.html) |

### ERPNext

| Claim | Provision or setting | Finding | Effective | Confidence | Source |
|---|---|---|---|---|---|
| 05-162 | Tree | Group Company is an organisational parent outside normal posting. | — | high | [S46](https://docs.frappe.io/erpnext/company-setup) |
| 05-163 | Currency | Base currency is company-specific. | — | high | [S46](https://docs.frappe.io/erpnext/company-setup) |
| 05-164 | Setup | Setup can create a chart and root cost center. | — | high | [S46](https://docs.frappe.io/erpnext/company-setup) |
| 05-165 | Dimensions | Accounting dimension defaults and mandatory settings can vary by company. | — | high | [S47](https://docs.frappe.io/erpnext/accounting-dimensions) |
| 05-166 | Dimensions | Mandatory P&L and balance sheet tagging can differ. | — | high | [S47](https://docs.frappe.io/erpnext/accounting-dimensions) |
| 05-167 | Inter Company Journal Entry | Second-company account rows require explicit selection. | — | high | [S48](https://docs.frappe.io/erpnext/inter-company-journal-entry) |
| 05-168 | Inter Company Journal Entry | Second submission establishes a reciprocal reference. | — | high | [S48](https://docs.frappe.io/erpnext/inter-company-journal-entry) |
| 05-169 | POS consolidation | The described consolidated POS workflow merges session invoices at close. | — | high | [S49](https://docs.frappe.io/erpnext/pos-invoice-consolidation) |
| 05-170 | POS consolidation | Above ten invoices the documented POS consolidation runs as a background job. | — | high | [S49](https://docs.frappe.io/erpnext/pos-invoice-consolidation) |
| 05-233 | ERPNext | Company has a freeze-through date protecting entries through that date. | — | high | [S72](https://docs.frappe.io/erpnext/freeze-accounting-entries) |
| 05-234 | ERPNext | An exception role setting controls frozen entries. | — | high | [S72](https://docs.frappe.io/erpnext/freeze-accounting-entries) |

### Zoho Books India

| Claim | Provision or setting | Finding | Effective | Confidence | Source |
|---|---|---|---|---|---|
| 05-171 | Organisation | Users can add and switch separately managed organisations. | — | high | [S50](https://www.zoho.com/in/books/help/personalize/more-actions.html) |
| 05-172 | Branches | One GSTIN may serve multiple branches or separate GSTINs may be linked. | — | high | [S51](https://www.zoho.com/in/books/help/branches/basic-functions.html) |
| 05-173 | Branches | Zoho advises distinct transaction series per GSTIN. | — | high | [S51](https://www.zoho.com/in/books/help/branches/basic-functions.html) |
| 05-174 | Migration | Branches migrate into Business Locations. | — | high | [S52](https://www.zoho.com/in/books/kb/locations/migration-branches-locations.html) |
| 05-175 | Locations | Location hierarchy supports up to five levels. | — | high | [S53](https://www.zoho.com/in/books/help/settings/organization/locations/basic-functions.html) |
| 05-176 | Warehouse | Warehouse locations are leaves. | — | high | [S53](https://www.zoho.com/in/books/help/settings/organization/locations/basic-functions.html) |
| 05-177 | Locations | Enabling Locations cannot be undone through disable. | — | high | [S53](https://www.zoho.com/in/books/help/settings/organization/locations/basic-functions.html) |
| 05-178 | Pricing | Sales price lists can be associated with business locations only. | — | high | [S53](https://www.zoho.com/in/books/help/settings/organization/locations/basic-functions.html) |
| 05-179 | Access | Users can be selected for locations. | — | high | [S53](https://www.zoho.com/in/books/help/settings/organization/locations/basic-functions.html) |
| 05-180 | Numbering | Location-specific transaction series are configurable. | — | high | [S53](https://www.zoho.com/in/books/help/settings/organization/locations/basic-functions.html) |
| 05-232 | Zoho Books India | Opening balances for accounts and customers can be assigned by branch in this workflow. | — | high | [S71](https://www.zoho.com/in/books/kb/branches/add-ob-branchwise.html) |
| 05-214 | Custom approvals | The US approval guide illustrates invoice amount criteria. | — | high | [S69](https://www.zoho.com/us/books/help/transaction-approval/custom-approval.html) |
| 05-215 | Custom approvals | Overlapping rules may be prioritised. | — | high | [S69](https://www.zoho.com/us/books/help/transaction-approval/custom-approval.html) |
| 05-251 | Zoho Books India | Modules have a default PDF template that can be changed. | — | high | [S76](https://www.zoho.com/in/books/help/settings/templates.html) |
| 05-252 | Zoho Books India | Template assignment is available for customers and vendors. | — | high | [S76](https://www.zoho.com/in/books/help/settings/templates.html) |

### TallyPrime

| Claim | Provision or setting | Finding | Effective | Confidence | Source |
|---|---|---|---|---|---|
| 05-181 | Release 3.0 | TallyPrime 3.0 documents multiple GST registrations per company. | — | high | [S54](https://help.tallysolutions.com/release-notes-tallyprime-3/) |
| 05-182 | Release 3.0 | Numbering series may be scoped by registration and voucher type. | — | high | [S54](https://help.tallysolutions.com/release-notes-tallyprime-3/) |
| 05-183 | Group Company | Member companies should use matching base currency symbols and formal names. | — | high | [S55](https://help.tallysolutions.com/group-company-tally/) |
| 05-184 | Group Company | Tally advises uniform ledgers and masters for consolidation. | — | high | [S55](https://help.tallysolutions.com/group-company-tally/) |
| 05-185 | Cost Centre Class | Cost Centre Classes can allocate income and expenses automatically by percentage. | — | high | [S56](https://help.tallysolutions.com/tallyprime/accounting/cost-centre/) |
| 05-186 | Budgets | Budgets include cost centres with budget variance reporting. | — | high | [S57](https://help.tallysolutions.com/budgets/) |

### BUSY

| Claim | Provision or setting | Finding | Effective | Confidence | Source |
|---|---|---|---|---|---|
| 05-187 | Enterprise | Enterprise lists multi-branch and multi-GSTIN support. | — | high | [S58](https://busy.in/enterprise/) |
| 05-188 | Enterprise | Voucher and master approval are listed. | — | high | [S58](https://busy.in/enterprise/) |
| 05-189 | Enterprise | Offline mode advertises automatic HO and branch merging. | — | high | [S58](https://busy.in/enterprise/) |
| 05-190 | Enterprise | The feature list includes branch-wise GST returns. | — | high | [S58](https://busy.in/enterprise/) |

### Marg

| Claim | Provision or setting | Finding | Effective | Confidence | Source |
|---|---|---|---|---|---|
| 05-191 | Marg Books | Branch Master permits branch-specific price lists. | — | high | [S59](https://care.margcompusoft.com/marg-books/branch-master/183217/9/what-is-the-process-of-multi-branch-pharmacy-retail-chain-management-in-marg-books) |
| 05-192 | Marg Books | Marg describes transfers between branches. | — | high | [S59](https://care.margcompusoft.com/marg-books/branch-master/183217/9/what-is-the-process-of-multi-branch-pharmacy-retail-chain-management-in-marg-books) |
| 05-193 | Marg ERP | Pharmacy chain features include central purchasing. | — | high | [S60](https://margcompusoft.com/distribution/supply-chain-management-software.html) |
| 05-194 | Marg ERP | Marg markets merged trial balance, balance sheet and profit and loss for pharmacy chains. | — | high | [S60](https://margcompusoft.com/distribution/supply-chain-management-software.html) |

### Xero

| Claim | Provision or setting | Finding | Effective | Confidence | Source |
|---|---|---|---|---|---|
| 05-195 | US | Each legal entity uses a separate priced organisation. | — | high | [S61](https://www.xero.com/us/accounting-software/multi-entity/) |
| 05-196 | US | Xero identifies Syft for combining organisations. | — | high | [S61](https://www.xero.com/us/accounting-software/multi-entity/) |
| 05-197 | Syft listing | Syft’s Xero listing advertises unlimited entities and elimination support. | — | high | [S62](https://apps.xero.com/uk/app/syft) |

### QuickBooks

| Claim | Provision or setting | Finding | Effective | Confidence | Source |
|---|---|---|---|---|---|
| 05-198 | Online | Each company requires a separate paid subscription despite common login. | — | high | [S63](https://quickbooks.intuit.com/learn-support/en-ie/help-article/account-management/create-add-another-company-file-quickbooks-online/L1WEnRQs1_IE_en_IE) |
| 05-199 | Online | Users require per-company invitations. | — | high | [S63](https://quickbooks.intuit.com/learn-support/en-ie/help-article/account-management/create-add-another-company-file-quickbooks-online/L1WEnRQs1_IE_en_IE) |
| 05-200 | Online | Bank connections are file specific. | — | high | [S63](https://quickbooks.intuit.com/learn-support/en-ie/help-article/account-management/create-add-another-company-file-quickbooks-online/L1WEnRQs1_IE_en_IE) |
| 05-201 | Enterprise Solutions | Intuit’s desktop manual describes seven combinable reports via Excel. | — | high | [S64](https://quickbooks.intuit.com/oidam/intuit/sbseg/en_us/quickbooks-desktop/web/content/Mastering-QuickBooks-Desktop-Level-2-Manual.pdf) |
| 05-248 | QuickBooks Online Advanced US | Spreadsheet Sync can group companies for consolidated reporting. | — | high | [S74](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-users/add-company-data-spreadsheet-sync/L7qIhR1Zi_US_en_US) |
| 05-249 | QuickBooks Online Advanced US | Intuit restricts opening and managing Spreadsheet Sync to the named user types. | — | high | [S74](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-users/add-company-data-spreadsheet-sync/L7qIhR1Zi_US_en_US) |
| 05-250 | QuickBooks Online Advanced US | Intuit’s Smart Reporting powered by Fathom help links multi-company group consolidation. | — | high | [S75](https://quickbooks.intuit.com/learn-support/en-us/help-article/run-reports/help-smart-reporting-powered-fathom/L95rv70GT_US_en_US) |

### OPERA

| Claim | Provision or setting | Finding | Effective | Confidence | Source |
|---|---|---|---|---|---|
| 05-202 | Shift Drop | OPERA cashier closure supports reconciling multiple tenders. | — | high | [S65](https://docs.oracle.com/en/industries/hospitality/opera-cloud/22.5/ocsuh/t_cashiers_closure.htm?source=%3Aow%3Ams%3Apt%3A%3A) |
| 05-203 | Shift Drop | The non-blind workflow shows opening float information. | — | high | [S65](https://docs.oracle.com/en/industries/hospitality/opera-cloud/22.5/ocsuh/t_cashiers_closure.htm?source=%3Aow%3Ams%3Apt%3A%3A) |


## Conflicts and unknowns

| Question | Evidence and precedence | Decision or remaining work |
|---|---|---|
| Can HO still elect ordinary invoicing for covered third-party input credits? | Circular 199 of 17 July 2023 describes an option [05-073]. Amended CGST s20 and commencement notification govern from 1 April 2025 [05-071–072, 05-124]. Circular 260 of 26 October 2026 addresses registrants and recipients [05-077–082] | Use the later Act and operative rules for the purchased pool. The earlier circular’s internal-service discussion addresses a different question [05-074–076] |
| Ten or twenty workers in Maharashtra? | The October 2025 ordinance says twenty [05-060]. The official compilation marked 31 December 2025 and another opened state text say ten [05-057–059, 05-061] | **UNVERIFIED** for December 2026. Searched state law and labour gazettes for replacement, continuation and amendment. An amending instrument controls while operative, but the compilation alone cannot resolve its continued force. Require dated local confirmation |
| Rule 6 relief | ICAI teaching chart [05-106] omits the detailed ownership test in the retrieved 2016 replacement [05-204–206]. Its non-listing conjunction also differs. The MCA Gazette is the controlling amendment evidence | Use all Gazette conditions. **UNVERIFIED** subsequent relief for a particular filer after searching for later amendments. Require review of written notices, ownership, securities status and higher-parent filing before exemption |
| AS versus Ind AS | Different minority presentation, reporting-date caps and control tests [05-026–027, 05-033–036, 05-040, 05-236–237] | Select the governing framework first. **UNVERIFIED** complete entity applicability, sector carve-outs, JV measurement and Ind AS foreign currency policy. Reviewed AS 11, AS 21 and Ind AS 110, which do not establish this entire decision |
| Group funding and approvals | s185, s186 and s188 have different tests [05-006–021]. The 2019 amendment changes specific rule 15 tests [05-221–222] | **UNVERIFIED** full current rule 15 table, company-class relief and changes since the opened amendments. Searched MCA and India Code for Board Powers rules. Escalate ambiguous thresholds and fee contracts |
| GST rates and state determination | Opened CGST Act, 2021 rules compilation, 2024 amendment and circulars distinguish registration, valuation and credit [05-064–084, 05-119–124] | **UNVERIFIED** complete December 2026 rule text, special valuations, service-by-service place of supply, exceptions permitting centralised treatment, and contract-specific GST or withholding rates. Do not derive a rate from branch or franchise labels |
| Job-work clock | General deemed-supply text [05-091–094] and Commissioner extension route [05-223–225] | Preserve original clock and approval evidence. **UNVERIFIED** treatment of a specific extension under every connected provision. Review before suppressing any deadline |
| Payroll footprints | Branch TAN permission differs from a duplicate TAN. EPFO sheet describes representation and ESIC manual describes procedures [05-052–056] | **UNVERIFIED** current mandatory subcode triggers, successor labour instruments, complete state PT slabs and Shops Act register. Searched EPFO Form 5A, ESIC Revenue Manual, Karnataka PT and Maharashtra labour resources |
| Franchise economics and hotel contracts | Prospectuses, operator descriptions and IHCL lease example [05-107–117, 05-216–217] | **UNVERIFIED** universal splits, ownership of individual assets, royalty percentages, minimum guarantees and hotel operator tax roles. SEBI and IHCL materials do not substitute for a signed contract |
| Products | Opened product manuals, release notes, support pages and marketplace listings below. SAP training, historical desktop workflows and vendor marketing describe particular editions | **UNVERIFIED** current price, feature parity across countries or plans, unsupported hierarchy limits, bidirectional legal cut-over and elimination completeness where absent. A merged trial balance alone is insufficient evidence of statutory consolidation |
| Representativeness | Examples cover the requested operating patterns and named primary filings | **UNVERIFIED** prevalence of each pattern among Indian SMEs. The research sought documented configurations and contracts, without a representative sample |

## Product requirements derived

- MUST Separate tenant, legal person, company books, GST registration, branch, reporting group and analysis dimension. Resolve dated mappings before every write. [05-064–069, 05-103, 05-162–166, 05-172]
- MUST Offer a default single-shop flow with an explicit transition to dependent or independent branches and reconciled opening balances. [05-095–099, 05-218–219, 05-232]
- MUST Carry source system, original issuer, close batch, idempotency key and revision through POS and PMS intake. Reject duplicate summary and detail posting. [05-169–170, 05-202–203]
- MUST Maintain branch cash counts, imprest, bank deposit and settlement matching with reviewed shortages and overages. [05-101, 05-202–203, 05-218]
- MUST Reconcile current accounts, goods and cash in transit before final branch close. Provide branch balance sheet, P&L and an unassigned column. [05-096–102, 05-219]
- MUST Enforce company and registration scope on every API and MCP read, search, export and action. Do not infer access to another company from shared login. [05-137, 05-161, 05-179, 05-198–200]
- MUST Separate maker, checker, beneficiary editor and bank releaser. Validate delegation and amount on approval and again before release. [05-148–150, 05-155, 05-188, 05-214–215]
- MUST Make the assistant propose linked drafts with source evidence. Reject stale approvals when amount, scope, date, tax identity, counterparty or period status changes. [05-150, 05-167–168, 05-233–234]
- MUST Store invoice, reciprocal journal, acknowledgement, settlement and elimination as distinct linked records. Expose unmatched ageing and partial completion. [05-133–135, 05-141–145, 05-167–168]
- MUST Keep contract roles and settlement rules per obligation. Require explicit approval of gross versus fee recognition. [05-114–117, 05-216–217]
- MUST Retain registration-specific invoice numbering checks, return workpapers and separate portal cash, liability and credit reconciliation. [05-087–090, 05-123, 05-173, 05-181–182, 05-210–211]
- MUST Preserve the tax trail on distinct-person stock movements even when internal turnover is eliminated. Accept transfer and job-work events at the accounting boundary. [05-070, 05-091–094, 05-118–122, 05-223–226]
- MUST Separate cross charge, ISD, reverse-charge transfer and managerial allocation. Persist rule version, recipient vector, eligibility and denominator. [05-071–086, 05-124, 05-227–230]
- MUST Maintain a per-entity relationship register and separate loan, guarantee, approval, pricing and disclosure tests. [05-006–021, 05-043–051, 05-125–127, 05-207–213, 05-246]
- MUST Treat filing thresholds as dated predicates with strict boundary tests. Block automatic clearance for unresolved relief or conflicts. [05-045–051, 05-057–061, 05-204–206, 05-221–222]
- MUST Maintain TAN, PF, ESI and establishment assignments independently of GSTIN with dated work-state attribution. [05-052–063]
- MUST Version control, reporting basis, year-end, chart mappings, FX rates, minority schedules and elimination entries outside company books. [05-022–042, 05-220, 05-236–245]
- MUST Label owner combinations separately and prevent double counting of subsidiaries or agency collections. [05-103–104, 05-114–116, 05-216–217]
- MUST Support freeze and audited correction, old-to-new mapping and balance proof for carve-out or absorption. Never rewrite historical issuer identity. [05-003–004, 05-068, 05-232–234]
- SHOULD Provide percentage and measured-driver allocations with source totals, rounding explanation and budget variance by department and branch. [05-165–166, 05-185–186]
- SHOULD Provide offline in-transit and duplicate queues with local numbering reservations and controlled conflict resolution. [05-123, 05-182, 05-189]
- SHOULD Prepare a separate April 2027 presentation version and run comparative tests before activation. [05-128–129, 05-231]
- COULD Let an authorised owner simulate new reporting groups, compare allocated and direct profit and drill to source without write permission. [05-103–104, 05-161, 05-185–186]

## Sources

The index links each cited source to its claim IDs. The ledger contains each verbatim anchor. PDF extraction normalises line wraps and whitespace. A Python 3 audit sampled 16 distinct URLs without replacement from the 76 in first-appearance order using seed 26052026. All 51 associated excerpts matched after whitespace normalisation. The full set was also checked. Sample references were S42, S05, S48, S67, S09, S36, S40, S18, S02, S65, S25, S06, S76, S30, S58 and S27. **Indexed** means the page was opened through the research browser and rechecked there because a direct fetch redirected, failed or returned different extraction. Other entries passed a direct text recheck. Broken origin links may require locating the same edition by title. A filing is primary evidence of what its issuer described.

| Ref | Source | Type | Claim IDs | Recheck |
|---|---|---|---|---|
| S01 | [Companies Act 2013, India Code](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) | primary | 05-001–05-021, 05-212–05-213 | Indexed |
| S02 | [ICAI AS 21, Consolidated Financial Statements](https://kb.icai.org/pdfs/69249asb55316-as21.pdf) | primary | 05-022–05-027, 05-236–05-243, 05-253 | Indexed |
| S03 | [MCA Ind AS 110, Consolidated Financial Statements](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) | primary | 05-028–05-040, 05-244–05-245 | Indexed |
| S04 | [ICAI AS 11, Changes in Foreign Exchange Rates](https://kb.icai.org/pdfs/69239asb55316-as11.pdf) | primary | 05-041–05-042, 05-220 | Indexed |
| S05 | [ICAI AS 18, Related Party Disclosures](https://kb.icai.org/pdfs/69246asb55316-as18.pdf) | primary | 05-043–05-044, 05-246 | Indexed |
| S06 | [Income-tax Act 2025 as amended by Finance Act 2026](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf) | primary | 05-045 | Indexed |
| S07 | [Income-tax Rules 2026, GSR 198(E)](https://www.incometaxindia.gov.in/documents/d/guest/income-tax-document-income-tax-rules-2026_2026-04-18_10-56-56_45638f_en) | primary | 05-046–05-051 | Indexed |
| S08 | [Income Tax Department TAN FAQ](https://www.incometaxindia.gov.in/documents/d/guest/faqs-on-tan) | primary | 05-052–05-053 | Indexed |
| S09 | [EPFO Form 5A input data sheet](https://epfindia.gov.in/site_docs/PDFs/OnlineECR_PDFs/Form5A_IDSheet.pdf) | primary | 05-054 | Indexed |
| S10 | [ESIC Revenue Manual](https://www.esic.gov.in/Publications/RevenueManual.pdf) | primary | 05-055–05-056 | Direct |
| S11 | [Maharashtra Shops and Establishments Act compilation](https://old-lj.maharashtra.gov.in/Site/Upload/Acts/Mah_Act_No_61_of_2017_02-03-26.pdf) | primary | 05-057–05-059, 05-061 | Direct |
| S12 | [Maharashtra Ordinance VIII of 2025](https://old-lj.maharashtra.gov.in/Site/Upload/Acts/Mah_Ord_No_8_of_2025.pdf) | primary | 05-060 | Direct |
| S13 | [Karnataka employer professional tax FAQ](https://ptax.karnataka.gov.in/ptemployer/FAQ) | primary | 05-062–05-063 | Direct |
| S14 | [CGST Act 2017, India Code](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) | primary | 05-064–05-066, 05-068–05-072, 05-091–05-094, 05-223–05-225 | Indexed |
| S15 | [GST portal normal taxpayer registration](https://tutorial.gst.gov.in/userguide/registration/Apply_for_Registration_Normal_Taxpayer.htm) | primary | 05-067 | Direct |
| S16 | [CBIC Circular 199/11/2023-GST](https://gstcouncil.gov.in/sites/default/files/2024-06/circular-cgst-199.pdf) | primary | 05-073–05-076 | Direct |
| S17 | [CBIC Circular 260/06/2026-GST, state-hosted copy](https://gst.karnataka.gov.in/Documents/CIRCULARS/CCN260311026.pdf) | primary | 05-077–05-082 | Direct |
| S18 | [Notification 12/2024 CT, amendment rule 8](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf) | primary | 05-083–05-084, 05-227–05-230 | Direct |
| S19 | [GST portal GSTR-6 offline tool](https://tutorial.gst.gov.in/downloads/gstr6offlineutility.pdf) | primary | 05-085–05-086 | Direct |
| S20 | [GST portal GSTR-3B FAQ](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm) | primary | 05-087–05-088 | Direct |
| S21 | [GST portal electronic credit ledger](https://tutorial.gst.gov.in/userguide/ledgers/Electronic_Credit_Ledger.htm) | primary | 05-089–05-090 | Direct |
| S22 | [ICAI Chapter 13, Accounting for Branches](https://icai.org/resource/62054bos50398cp13.pdf) | primary | 05-095–05-102, 05-218–05-219 | Direct |
| S23 | [ICAI Guidance Note on Combined and Carve-Out Financial Statements](https://kb.icai.org/pdfs/PDFFile5b279819687ed7.60344137.pdf) | primary | 05-103–05-104 | Indexed |
| S24 | [ICAI teaching chart, Accounts of Companies](https://live.icai.org/bos/vcc/pdf/Books_of_Accounts_Charts_12_June.pdf) | primary | 05-105–05-106 | Direct |
| S25 | [Brand Concepts prospectus, SEBI](https://www.sebi.gov.in/sebi_data/attachdocs/jan-2018/1514875827536.pdf) | primary | 05-107–05-108 | Direct |
| S26 | [Adela’s Restaurant Group, FOCO](https://adelasrestaurantgroup.com/insights/foco-franchise-model-explained) | primary | 05-109 | Direct |
| S27 | [Credo Brands Marketing red herring prospectus, SEBI](https://www.sebi.gov.in/sebi_data/attachdocs/dec-2023/1702530365688.pdf) | primary | 05-110, 05-216–05-217 | Direct |
| S28 | [IHCL FY26 global conference call](https://ir.ihcltata.com/media/1s2jmpme/ihcl-global-earnings-call-q4fy26-final.pdf) | primary | 05-111–05-113 | Direct |
| S29 | [MCA notified Ind AS 115, 2018 rules](https://www.mca.gov.in/Ministry/pdf/INDAsEngRule2018_29032018.pdf) | primary | 05-114–05-117 | Indexed |
| S30 | [Model All India GST Audit Manual, Telangana tax portal](https://www.tgct.gov.in/tgportal/Docs/MODEL-ALL-INDIA-GST-AUDIT-MANUAL-FINAL.pdf) | primary | 05-118 | Direct |
| S31 | [GST Council CGST Rules compilation, June 2021](https://www.gstcouncil.gov.in/sites/default/files/2024-04/01062021-cgst-rules-2017-part-a-rules.pdf) | primary | 05-119–05-123, 05-226 | Direct |
| S32 | [Notification 09/2025 CT, commencement](https://www.gstcouncil.gov.in/sites/default/files/2025-04/09-2025-ct-eng.pdf) | primary | 05-124 | Direct |
| S33 | [Income Tax Department Form 48 FAQ](https://www.incometaxindia.gov.in/documents/d/guest/form-48-faqs) | primary | 05-125–05-127 | Indexed |
| S34 | [MCA GSR 1068(E), Companies (Indian Accounting Standards) Second Amendment Rules 2026](https://www.mca.gov.in/bin/dms/getdocument?mds=vDIP12xKzf%252FDwx1yzqie2A%253D%253D&type=open) | primary | 05-128–05-129, 05-231 | Indexed |
| S35 | [Oracle NetSuite, Subsidiaries in OneWorld](https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/section_N268563.html) | official-vendor | 05-130–05-133 | Direct |
| S36 | [Oracle NetSuite, Intercompany Cross Charges](https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/section_1519995046.html?source=%3Aow%3Alp%3Acpo%3A%3A) | official-vendor | 05-134–05-135 | Direct |
| S37 | [Sage Intacct, Manage multiple entities](https://www.intacct.com/ia/docs/en_AU/help_action/Multi-entity/Setup/configure-multi-entity.htm) | official-vendor | 05-136–05-138 | Direct |
| S38 | [Sage Intacct, Inter-entity transactions](https://www-p504.intacct.com/ia/docs/en_US/help_action/Multi-entity/Inter-entity_transactions/interentity-txn-overview.htm?TocPath=Applications%7CMulti-Entity%7CInter-entity+transactions%7C_____1) | official-vendor | 05-139–05-142 | Direct |
| S39 | [Microsoft BC, Manage intercompany transactions](https://learn.microsoft.com/en-us/dynamics365/business-central/intercompany-manage) | official-vendor | 05-143–05-146 | Direct |
| S40 | [Microsoft BC, Set up consolidation](https://learn.microsoft.com/en-us/dynamics365/business-central/finance-consolidated-company-reporting-setup) | official-vendor | 05-147 | Direct |
| S41 | [Microsoft BC, Approval users](https://learn.microsoft.com/en-us/dynamics365/business-central/across-how-to-set-up-approval-users) | official-vendor | 05-148–05-150 | Direct |
| S42 | [SAP Business One 9.1, Multiple Branches](https://help.sap.com/doc/download_multimedia_ebooks_businessone91_multiplebranches_story_html/9.1/en-US/story_content/external_files/B1_91_Multi_Branch.pdf) | official-vendor | 05-151–05-153 | Direct |
| S43 | [SAP Business One 9.0, Integration Framework](https://help.sap.com/doc/saphelpiis_hc_b1_image_repository_consultant_training_additional_b1if_overview_pdf/9.0/en-US/B1if_Overview.pdf) | official-vendor | 05-154–05-155 | Direct |
| S44 | [Odoo 19, Companies](https://www.odoo.com/documentation/19.0/applications/general/companies.html) | official-vendor | 05-156–05-157 | Direct |
| S45 | [Odoo 19, Accounting and Invoicing](https://www.odoo.com/documentation/19.0/applications/finance/accounting.html) | official-vendor | 05-158–05-161, 05-235 | Direct |
| S46 | [ERPNext, Company](https://docs.frappe.io/erpnext/company-setup) | official-vendor | 05-162–05-164 | Direct |
| S47 | [ERPNext, Accounting Dimensions](https://docs.frappe.io/erpnext/accounting-dimensions) | official-vendor | 05-165–05-166 | Direct |
| S48 | [ERPNext, Inter Company Journal Entry](https://docs.frappe.io/erpnext/inter-company-journal-entry) | official-vendor | 05-167–05-168 | Direct |
| S49 | [ERPNext, POS Invoice Consolidation](https://docs.frappe.io/erpnext/pos-invoice-consolidation) | official-vendor | 05-169–05-170 | Direct |
| S50 | [Zoho Books India, Organisation actions](https://www.zoho.com/in/books/help/personalize/more-actions.html) | official-vendor | 05-171 | Direct |
| S51 | [Zoho Books India, Branches](https://www.zoho.com/in/books/help/branches/basic-functions.html) | official-vendor | 05-172–05-173 | Direct |
| S52 | [Zoho Books India, Migration to Locations](https://www.zoho.com/in/books/kb/locations/migration-branches-locations.html) | official-vendor | 05-174 | Direct |
| S53 | [Zoho Books India, Locations](https://www.zoho.com/in/books/help/settings/organization/locations/basic-functions.html) | official-vendor | 05-175–05-180 | Direct |
| S54 | [TallyPrime 3.0 release notes](https://help.tallysolutions.com/release-notes-tallyprime-3/) | official-vendor | 05-181–05-182 | Direct |
| S55 | [TallyPrime, Group Company](https://help.tallysolutions.com/group-company-tally/) | official-vendor | 05-183–05-184 | Direct |
| S56 | [TallyPrime, Cost Centres](https://help.tallysolutions.com/tallyprime/accounting/cost-centre/) | official-vendor | 05-185 | Direct |
| S57 | [TallyPrime, Budgets](https://help.tallysolutions.com/budgets/) | official-vendor | 05-186 | Direct |
| S58 | [BUSY Enterprise edition](https://busy.in/enterprise/) | official-vendor | 05-187–05-190 | Direct |
| S59 | [Marg Books, Multi Branch and Pharmacy Retail Chain](https://care.margcompusoft.com/marg-books/branch-master/183217/9/what-is-the-process-of-multi-branch-pharmacy-retail-chain-management-in-marg-books) | official-vendor | 05-191–05-192 | Indexed |
| S60 | [Marg ERP, Supply Chain Management](https://margcompusoft.com/distribution/supply-chain-management-software.html) | official-vendor | 05-193–05-194 | Direct |
| S61 | [Xero US, Multi-entity Accounting](https://www.xero.com/us/accounting-software/multi-entity/) | official-vendor | 05-195–05-196 | Direct |
| S62 | [Xero UK App Store, Syft listing](https://apps.xero.com/uk/app/syft) | official-vendor | 05-197 | Direct |
| S63 | [QuickBooks Online Ireland, Add another company](https://quickbooks.intuit.com/learn-support/en-ie/help-article/account-management/create-add-another-company-file-quickbooks-online/L1WEnRQs1_IE_en_IE) | official-vendor | 05-198–05-200 | Direct |
| S64 | [Intuit Desktop training manual, Combine reports](https://quickbooks.intuit.com/oidam/intuit/sbseg/en_us/quickbooks-desktop/web/content/Mastering-QuickBooks-Desktop-Level-2-Manual.pdf) | official-vendor | 05-201 | Indexed |
| S65 | [Oracle OPERA Cloud, Closing Cashiers](https://docs.oracle.com/en/industries/hospitality/opera-cloud/22.5/ocsuh/t_cashiers_closure.htm?source=%3Aow%3Ams%3Apt%3A%3A) | official-vendor | 05-202–05-203 | Direct |
| S66 | [MCA GSR 742(E), Companies (Accounts) Amendment Rules 2016](https://www.mca.gov.in/Ministry/pdf/CompaniesAccountsAmendmentRules_28072016.pdf) | primary | 05-204–05-206 | Indexed |
| S67 | [CBIC Circular 218/12/2024-GST](https://gstcouncil.gov.in/sites/default/files/2024-09/circular-no-218-12-2024.pdf) | primary | 05-207–05-209 | Direct |
| S68 | [GST portal PMT-09 FAQ](https://tutorial.gst.gov.in/userguide/ledgers/faq_pmt09.htm) | primary | 05-210–05-211 | Direct |
| S69 | [Zoho Books US, Custom Approvals](https://www.zoho.com/us/books/help/transaction-approval/custom-approval.html) | official-vendor | 05-214–05-215 | Direct |
| S70 | [MCA GSR 857(E), India Code](https://indiacode.gov.in/server/api/core/bitstreams/44e3602f-f3e2-4551-b407-f20b70b7fa0b/content) | primary | 05-221–05-222 | Direct |
| S71 | [Zoho Books India, Branch opening balances](https://www.zoho.com/in/books/kb/branches/add-ob-branchwise.html) | official-vendor | 05-232 | Direct |
| S72 | [ERPNext, Freeze Accounting Entries](https://docs.frappe.io/erpnext/freeze-accounting-entries) | official-vendor | 05-233–05-234 | Direct |
| S73 | [GST portal GSTR-9 FAQ](https://tutorial.gst.gov.in/userguide/returns/FAQs_gstr9.htm) | primary | 05-247 | Direct |
| S74 | [QuickBooks US, Spreadsheet Sync reporting groups](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-users/add-company-data-spreadsheet-sync/L7qIhR1Zi_US_en_US) | official-vendor | 05-248–05-249 | Direct |
| S75 | [QuickBooks US, Smart Reporting powered by Fathom](https://quickbooks.intuit.com/learn-support/en-us/help-article/run-reports/help-smart-reporting-powered-fathom/L95rv70GT_US_en_US) | official-vendor | 05-250 | Direct |
| S76 | [Zoho Books India, PDF Templates](https://www.zoho.com/in/books/help/settings/templates.html) | official-vendor | 05-251–05-252 | Direct |
