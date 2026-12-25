---
title: "Multi-entity, multi-branch and franchise rules"
description: "Trace who keeps the books, which registration handles a supply and how branch, franchise and group balances reach the financial statements."
sidebar:
  order: 10
---

This page follows transactions from the outlet or branch to the tax return and reporting group. It draws on the evidence recorded by 26 December 2026, machine checks of source quotations and an independent audit of failures and a sample. The organisation examples and proposed settings illustrate how to apply the findings.

## Key findings

- Company books cover branch operations. The branch-books option requires periodic summarised returns. (`05-001`, `05-003`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204))
- For goods and services tax (GST), a branch can share a GST identification number (GSTIN) with other branches in the documented Zoho Books workflow. (`05-172`, [Zoho Books India](https://www.zoho.com/in/books/help/branches/basic-functions.html)) Separate registrations can also exist in one state. (`05-065`, `05-066`, [Central GST Act](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act))
- A stock transfer between distinct persons can be taxable for GST even when internal sales disappear from combined results. (`05-118`, [GST audit manual](https://www.tgct.gov.in/tgportal/Docs/MODEL-ALL-INDIA-GST-AUDIT-MANUAL-FINAL.pdf))
- From 1 April 2025, use the mandatory Input Service Distributor (ISD) route for covered invoices. (`05-071`, [Central GST Act](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act)) (`05-124`, [Notification 09/2025](https://www.gstcouncil.gov.in/sites/default/files/2025-04/09-2025-ct-eng.pdf)) Check internally generated services separately. (`05-074`, `05-075`, `05-076`, [Circular 199](https://gstcouncil.gov.in/sites/default/files/2024-06/circular-cgst-199.pdf))
- For ordinary job work track one year for inputs and three years for capital goods. Check direct receipts, exclusions and approved extensions separately. (`05-091`, `05-092`, `05-093`, `05-094`, `05-223`, [Central GST Act](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act))
- Under §186, compare the proposed and existing covered exposure together with the higher of two limits before deciding on prior special resolution. (`05-011`, `05-012`, `05-013`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204))
- The specified domestic transaction test uses more than ₹20 crore in aggregate. (`05-045`, [Income-tax Act](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf)) The international documentation test uses at most ₹1 crore and retains a substantiation duty. (`05-049`, `05-050`, [Income-tax Rules](https://www.incometaxindia.gov.in/documents/d/guest/income-tax-document-income-tax-rules-2026_2026-04-18_10-56-56_45638f_en))
- When matching reporting dates is impracticable, Accounting Standard (AS) 21 allows up to six months and Indian Accounting Standard (Ind AS) 110 up to three months. Both require intervening adjustments. (`05-026`, [AS 21](https://kb.icai.org/pdfs/69249asb55316-as21.pdf)) (`05-040`, [Ind AS 110](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf))
- For a franchise, assess control of each specified good or service. The principal measures gross consideration and the agent earns a fee or commission. (`05-114`, `05-115`, `05-116`, [Ind AS 115](https://www.mca.gov.in/Ministry/pdf/INDAsEngRule2018_29032018.pdf))

## Organisation patterns

### Which records belong together?

| Question | Suggested record | Reason | Evidence |
| --- | --- | --- | --- |
| Who keeps the books? | Company, branch, local book period and summary reference | A company can receive branch summaries while covering the branch in its books. | `05-001`, `05-003`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| Which taxpayer? | Permanent account number (PAN) with a list of registrations | The workflow permits multiple registrations against one PAN. | `05-067`, [GST portal](https://tutorial.gst.gov.in/userguide/registration/Apply_for_Registration_Normal_Taxpayer.htm) |
| Which location? | A dated link between branch and GSTIN | The workflow allows shared and separate registrations. | `05-172`, [Zoho Books India](https://www.zoho.com/in/books/help/branches/basic-functions.html) |
| Which group? | Investee, power, variable returns and ability to affect returns | These are separate elements of the paragraph 7 assessment. | `05-033`, `05-034`, `05-035`, [Ind AS 110](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |
| Who earns the amount? | Specified supply, principal, agent and agreed fee | The revenue measure depends on the role for that supply. | `05-114`, `05-115`, `05-116`, [Ind AS 115](https://www.mca.gov.in/Ministry/pdf/INDAsEngRule2018_29032018.pdf) |

### Reading the examples

The catalogue uses head office (HO) for the central bookkeeper. Company owned, company operated (COCO) and franchisee owned, franchisee operated (FOFO) describe two outlet structures. (`05-095`, `05-097`, [Branch accounting](https://icai.org/resource/62054bos50398cp13.pdf)) (`05-107`, `05-108`, [Brand Concepts](https://www.sebi.gov.in/sebi_data/attachdocs/jan-2018/1514875827536.pdf)) Company owned, franchisee operated (COFO) and franchise owned, company operated (FOCO) split the roles. (`05-110`, [Credo Brands](https://www.sebi.gov.in/sebi_data/attachdocs/dec-2023/1702530365688.pdf)) (`05-109`, [Adela’s](https://adelasrestaurantgroup.com/insights/foco-franchise-model-explained))

<details><summary>All 22 organisation patterns and suggested accounting boundaries</summary>

| Pattern | Proposed book boundary | What to check | Evidence |
| --- | --- | --- | --- |
| 1. Owner-operated shop | One owner book and default place | Attach a registration where applicable. | `05-064`, `05-065`, [Central GST Act](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |
| 2. Dependent stores in one state | HO books with store tags | Match local banking to HO credit and produce a store result. | `05-095`, `05-218`, `05-219`, [Branch accounting](https://icai.org/resource/62054bos50398cp13.pdf) |
| 3. Independent regional branch | Local books within the company | Reconcile the reciprocal HO balance. | `05-096`, `05-097`, `05-098`, [Branch accounting](https://icai.org/resource/62054bos50398cp13.pdf) |
| 4. Two registered places in one state | One company with two registrations | Test distinct-person supplies even without consideration. | `05-066`, `05-068`, `05-070`, [Central GST Act](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |
| 5. Interstate service network | Local offices of one company | Identify each applicable state and registration. | `05-064`, `05-068`, `05-069`, [Central GST Act](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |
| 6. Shared procurement office | Company branches plus a distributor record | Identify invoices received on behalf of distinct persons. | `05-071`, [Central GST Act](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |
| 7. Group service company | Provider and client companies | Review related-party service contracts and terms. | `05-018`, `05-019`, `05-020`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| 8. Sibling private companies | Separate books under a common owner | Review whether a combined view is appropriate outside a group. | `05-103`, `05-104`, [Combined statements](https://kb.icai.org/pdfs/PDFFile5b279819687ed7.60344137.pdf) |
| 9. Limited liability partnership and company | Separate legal books | Screen the company’s funding and service arrangements. | `05-006`, `05-018`, `05-019`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| 10. Partly held subsidiary | Parent and controlled company | Assess control and identify outside interests. | `05-033`, `05-034`, `05-035`, `05-036`, [Ind AS 110](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |
| 11. Intermediate parent and foreign subsidiary | Separate local books at each level | Check every relief condition before omitting a reporting level. | `05-029`, `05-030`, `05-031`, `05-032`, [Ind AS 110](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |
| 12. Joint venture (JV) with outside investor | Separate venture company | Review the precise funding exception and preserve disclosure. | `05-014`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| 13. Mixed COCO and FOFO chain | Brand and independent reseller books | Compare end-consumer sale with delivery to the partner. | `05-216`, `05-217`, [Credo Brands](https://www.sebi.gov.in/sebi_data/attachdocs/dec-2023/1702530365688.pdf) |
| 14. Company outlet run by franchisee | Owner and operator records | Check whether the operator is a reseller. | `05-110`, `05-217`, [Credo Brands](https://www.sebi.gov.in/sebi_data/attachdocs/dec-2023/1702530365688.pdf) |
| 15. Franchise investor with company operator | Investor and operator records | Identify who controls the customer supply. | `05-109`, [Adela’s](https://adelasrestaurantgroup.com/insights/foco-franchise-model-explained) |
| 16. Externally managed hotel | Owner and manager settlements | Separate management fees. | `05-113`, [Hotel disclosure](https://ir.ihcltata.com/media/1s2jmpme/ihcl-global-earnings-call-q4fy26-final.pdf) |
| 17. Revenue-share lease | Lessor and lessee records | Record who funds capital expenditure and what remains after lease payments. | `05-111`, `05-112`, [Hotel disclosure](https://ir.ihcltata.com/media/1s2jmpme/ihcl-global-earnings-call-q4fy26-final.pdf) |
| 18. Retail distribution centre | Warehouse and stores linked to legal owner | Check for a transfer to a distinct person. | `05-118`, [GST audit manual](https://www.tgct.gov.in/tgportal/Docs/MODEL-ALL-INDIA-GST-AUDIT-MANUAL-FINAL.pdf) |
| 19. Pharmacy chain | Central purchasing and separate outlet reporting | Reconcile purchase recipient and outlet balances before merging reports. | `05-193`, `05-194`, [Marg ERP](https://margcompusoft.com/distribution/supply-chain-management-software.html) |
| 20. Factory, depot and external processor | Principal’s records by worker and dispatch | Track custody, receipt and onward supply. | `05-091`, `05-093`, `05-224`, `05-225`, [Central GST Act](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |
| 21. Branch becomes a subsidiary | Old branch through an agreed cut-off, new company thereafter | Reconcile assigned branch openings to the transfer schedule. | `05-232`, [Zoho Books India](https://www.zoho.com/in/books/kb/branches/add-ob-branchwise.html) |
| 22. Subsidiary activity moves to parent | Keep both histories through cut-off | Freeze old entries and record authorised exceptions. | `05-233`, `05-234`, [ERPNext](https://docs.frappe.io/erpnext/freeze-accounting-entries) |

</details>

The two restructuring examples describe proposed accounting cut-offs. The evidence covers assigning opening balances and freezing entries. It supplies no legal conversion procedure. (`05-232`, [Zoho Books India](https://www.zoho.com/in/books/kb/branches/add-ob-branchwise.html)) (`05-233`, `05-234`, [ERPNext](https://docs.frappe.io/erpnext/freeze-accounting-entries))

## Branch books and branch audit

### Statutory records

| Provision | Requirement | Evidence |
| --- | --- | --- |
| Section 128(1), 1 April 2014 | Company books cover branches and use accrual and double entry. | `05-001`, `05-002`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| Section 128(2) | Section 128(2) requires periodic summarised returns under the branch-books option. | `05-003`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| Section 128(5) | Section 128(5) normally requires books and supporting vouchers for the eight immediately preceding financial years. A younger company retains them for its years of existence. | `05-004`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |

### Dependent and independent branches

The Institute of Chartered Accountants of India (ICAI) illustrates both HO accounting and a branch that maintains its own records. The difference determines what to match before combination. (`05-095`, `05-096`, `05-097`, `05-098`, `05-099`, [ICAI branch accounts](https://icai.org/resource/62054bos50398cp13.pdf))

| Method or event | Accounting treatment in the material | Evidence |
| --- | --- | --- |
| Dependent branch | HO can use branch debtor or stock-and-debtors accounting. | `05-095`, [ICAI branch accounts](https://icai.org/resource/62054bos50398cp13.pdf) |
| Collections | The illustration banks local collections to HO credit. | `05-218`, [ICAI branch accounts](https://icai.org/resource/62054bos50398cp13.pdf) |
| Cash float | The example replenishes a petty expense float. | `05-101`, [ICAI branch accounts](https://icai.org/resource/62054bos50398cp13.pdf) |
| Branch result | The illustrated stock-and-debtors method includes a branch profit and loss account. | `05-219`, [ICAI branch accounts](https://icai.org/resource/62054bos50398cp13.pdf) |
| Independent branch | The branch keeps full transaction records. | `05-096`, [ICAI branch accounts](https://icai.org/resource/62054bos50398cp13.pdf) |
| Corresponding balance | The branch maintains a reciprocal HO account. | `05-097`, [ICAI branch accounts](https://icai.org/resource/62054bos50398cp13.pdf) |
| Between branches | The usual illustrated route passes through HO. | `05-102`, [ICAI branch accounts](https://icai.org/resource/62054bos50398cp13.pdf) |
| Goods still in transit | The illustration debits dispatches in transit against HO. | `05-100`, [ICAI branch accounts](https://icai.org/resource/62054bos50398cp13.pdf) |
| Before final accounts | Reconcile mismatched branch and head-office accounts before preparing final accounts. | `05-098`, [ICAI branch accounts](https://icai.org/resource/62054bos50398cp13.pdf) |
| On combination | Eliminate the reciprocal HO and branch accounts. | `05-099`, [ICAI branch accounts](https://icai.org/resource/62054bos50398cp13.pdf) |

### Evidence for a branch review

| Suggested review record | Question it should answer | Evidence |
| --- | --- | --- |
| Summary register | Which local period does each periodic return cover? | `05-003`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| Voucher archive | Can the reviewer retrieve supporting vouchers for the required period? | `05-004`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| Reciprocal reconciliation | Which entries explain the difference between the branch and HO accounts? | `05-097`, `05-098`, [ICAI branch accounts](https://icai.org/resource/62054bos50398cp13.pdf) |
| Transit schedule | Which dispatches remained in transit at cut-off? | `05-100`, [ICAI branch accounts](https://icai.org/resource/62054bos50398cp13.pdf) |
| Combination entries | Which matched accounts were eliminated? | `05-099`, [ICAI branch accounts](https://icai.org/resource/62054bos50398cp13.pdf) |
| Tax documents | Which internal transfers still require tax review? | `05-118`, [GST audit manual](https://www.tgct.gov.in/tgportal/Docs/MODEL-ALL-INDIA-GST-AUDIT-MANUAL-FINAL.pdf) |

**Branch audit limit.** The company evidence here supports branch coverage, returns and retention. It does not establish when a separate branch audit is required, who can conduct it, how to appoint the auditor or what report to submit. Leave those decisions open. (`05-001`, `05-003`, `05-004`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204))

## GST registrations and transfers

### State, place and distinct person

| Provision or workflow | Test | Evidence |
| --- | --- | --- |
| Section 25(1), 22 June 2017 | Apply for registration in each applicable State or Union territory under section 25(1). | `05-064`, [Central GST Act](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |
| Section 25(2) | Section 25(2) defaults to one registration in a State. | `05-065`, [Central GST Act](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |
| Proviso, 1 February 2019 | The section 25(2) proviso addresses separate registration by place of business. | `05-066`, [Central GST Act](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |
| Registration workflow | The portal allows multiple registrations against one PAN. | `05-067`, [GST portal](https://tutorial.gst.gov.in/userguide/registration/Apply_for_Registration_Normal_Taxpayer.htm) |
| Section 25(4) | Section 25(4) treats the person as distinct in respect of each covered registration. | `05-068`, [Central GST Act](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |
| Section 25(5) | Section 25(5) treats qualifying establishments as establishments of distinct persons. | `05-069`, [Central GST Act](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |
| No charge between parties | Schedule I item 2 covers business supplies between related persons or section 25 distinct persons without consideration, subject to its employer-gift proviso. | `05-070`, [Central GST Act](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |
| Rule 11(1)(c) | For supplies between separate registrations in the same state, check tax and issue the applicable invoice or bill of supply. | `05-119`, [GST rules](https://www.gstcouncil.gov.in/sites/default/files/2024-04/01062021-cgst-rules-2017-part-a-rules.pdf) |
| Rule 46 | Use consecutive tax invoice numbers, at most 16 characters, in one or more series, unique for the financial year. | `05-123`, [GST rules](https://www.gstcouncil.gov.in/sites/default/files/2024-04/01062021-cgst-rules-2017-part-a-rules.pdf) |

### Stock transfers and valuation

First check the registrations at both ends. A distinct-person stock transfer can remain taxable even when eliminated in the combined profit and loss account. Retain the tax document with the transfer reference. (`05-068`, `05-070`, [Central GST Act](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act)) (`05-118`, [GST audit manual](https://www.tgct.gov.in/tgportal/Docs/MODEL-ALL-INDIA-GST-AUDIT-MANUAL-FINAL.pdf))

| Rule 28 question | Treatment in the cited rules | Evidence |
| --- | --- | --- |
| Is the recipient eligible for full input tax credit (ITC)? | Under the cited proviso the invoice value is deemed open market value. | `05-122`, [GST rules](https://www.gstcouncil.gov.in/sites/default/files/2024-04/01062021-cgst-rules-2017-part-a-rules.pdf) |
| Are goods supplied onward unchanged? | The supplier has an option based on 90% of the recipient’s comparable price to an unrelated customer. | `05-121`, [GST rules](https://www.gstcouncil.gov.in/sites/default/files/2024-04/01062021-cgst-rules-2017-part-a-rules.pdf) |
| What if the ordinary open market value test fails? | Rule 28 uses like kind and quality as a fallback, subject to applicable provisos. | `05-120`, [GST rules](https://www.gstcouncil.gov.in/sites/default/files/2024-04/01062021-cgst-rules-2017-part-a-rules.pdf) |
| What if neither ordinary test works? | After the open market and like kind and quality tests fail, use rule 30, then rule 31. | `05-226`, [GST rules](https://www.gstcouncil.gov.in/sites/default/files/2024-04/01062021-cgst-rules-2017-part-a-rules.pdf) |

### Internal services and cross charge

Classify the underlying service before applying a valuation or distribution rule. The circular’s internal-service examples and the statutory distributor route answer different questions. (`05-074`, `05-075`, `05-076`, [Circular 199](https://gstcouncil.gov.in/sites/default/files/2024-06/circular-cgst-199.pdf)) (`05-071`, [Central GST Act](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act))

| Situation | Decision | Evidence |
| --- | --- | --- |
| HO generates a service internally and the branch has full ITC | The declared invoice value is accepted as open market value. | `05-074`, [Circular 199/11/2023](https://gstcouncil.gov.in/sites/default/files/2024-06/circular-cgst-199.pdf) |
| Same full-credit case without an invoice | The circular permits a deemed nil declaration. | `05-075`, [Circular 199/11/2023](https://gstcouncil.gov.in/sites/default/files/2024-06/circular-cgst-199.pdf) |
| Staff cost | Circular 199 treats salary inclusion as optional in the specific internal-service valuation case in issue 3. | `05-076`, [Circular 199/11/2023](https://gstcouncil.gov.in/sites/default/files/2024-06/circular-cgst-199.pdf) |
| Earlier distribution option | Circular 199 historically described an ITC distribution option. Apply mandatory ISD rules to covered invoices from April 2025. | `05-073`, [Circular 199/11/2023](https://gstcouncil.gov.in/sites/default/files/2024-06/circular-cgst-199.pdf) |
| Effective date | Notification 09/2025 brings amendment rule 8 of 12/2024, the rule 39 substitution, into force on 1 April 2025. | `05-124`, [Notification 09/2025](https://www.gstcouncil.gov.in/sites/default/files/2025-04/09-2025-ct-eng.pdf) |

### Input service distribution

| Decision | Test | Evidence |
| --- | --- | --- |
| Office receiving invoices from 1 April 2025 | Section 20(1) requires ISD registration for the office receiving qualifying input-service invoices on behalf of distinct persons. The same subsection separately requires credit distribution. | `05-071`, [Central GST Act](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |
| Integrated GST (IGST) and reverse charge | Section 20 refers to IGST Act section 5. Its full text specifies reverse charge under subsections (3) and (4). | `05-072`, [Central GST Act](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |
| Multiple offices | More than one ISD registration is possible within a state or union territory. Test each recipient of qualifying invoices. | `05-077`, [Circular 260/06/2026](https://gst.karnataka.gov.in/Documents/CIRCULARS/CCN260311026.pdf) |
| Initial review | The ISD must ascertain prima facie eligibility of GSTR-6A invoices before treating the credit as available for distribution under Circular 260. | `05-079`, [Circular 260/06/2026](https://gst.karnataka.gov.in/Documents/CIRCULARS/CCN260311026.pdf) |
| Recipient’s eligibility | The recipient remains responsible for the conditions in §§16 and 17. | `05-078`, [Circular 260/06/2026](https://gst.karnataka.gov.in/Documents/CIRCULARS/CCN260311026.pdf) |
| Recipient’s reversals | Handle the discussed §17 reversals after allocation at the recipient. | `05-080`, [Circular 260/06/2026](https://gst.karnataka.gov.in/Documents/CIRCULARS/CCN260311026.pdf) |
| Rule 54(1A) | The specified same-PAN, same-state transfer document to the ISD is excluded from the transferor’s state turnover. | `05-081`, [Circular 260/06/2026](https://gst.karnataka.gov.in/Documents/CIRCULARS/CCN260311026.pdf) |
| Reverse charge | The specified payer transfers the entire available credit to the ISD for distribution. | `05-082`, [Circular 260/06/2026](https://gst.karnataka.gov.in/Documents/CIRCULARS/CCN260311026.pdf) |

### Allocation and return entries

| Step | Treatment | Evidence |
| --- | --- | --- |
| Rule 39(1)(a) | Distribute in the month the credit is available and report in GSTR-6, the distributor return. | `05-083`, [Rule 39 substitution](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf) |
| Rule 39(1)(d) to (f) | Use relevant-period turnover shares for recipients to which the service is attributable and which operate in the current year. Use their aggregate turnover as denominator. | `05-084`, [Rule 39 substitution](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf) |
| Relevant period | Use preceding financial year turnover. If some or all recipients lack turnover then, use the latest prior quarter with details for all recipients. | `05-227`, [Rule 39 substitution](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf) |
| Rule 39(1)(g) | Separate eligible and ineligible distributions. | `05-228`, [Rule 39 substitution](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf) |
| Rule 39(1)(i) | IGST remains IGST. | `05-229`, [Rule 39 substitution](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf) |
| Rule 39(1)(j) | Central and local tax keep their corresponding heads locally. Aggregate them as IGST for out-of-state recipients. | `05-230`, [Rule 39 substitution](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf) |
| Distribution | Use tables 5 and 8 in the documented utility. | `05-085`, [GSTR-6 utility](https://tutorial.gst.gov.in/downloads/gstr6offlineutility.pdf) |
| Amendments | Table 9 handles distribution amendments. | `05-086`, [GSTR-6 utility](https://tutorial.gst.gov.in/downloads/gstr6offlineutility.pdf) |

For a shared invoice, keep the attributable recipients, current-year activity, period used for turnover, numerator for each recipient and common denominator. Preserve tax heads and eligibility on the resulting entries. (`05-084`, `05-227`, `05-228`, `05-229`, `05-230`, [Rule 39](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf))

### Registration-level filing and cash

| Record | Scope or restriction | Evidence |
| --- | --- | --- |
| GSTR-3B | Summarises and discharges period liability. | `05-087`, [GSTR-3B guidance](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm) |
| Generated summary | Draws on outward returns and GSTR-2B, the credit statement used in this workflow. | `05-088`, [GSTR-3B guidance](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm) |
| Electronic credit ledger | The system separates credit by major tax head. | `05-089`, [Credit ledger](https://tutorial.gst.gov.in/userguide/ledgers/Electronic_Credit_Ledger.htm) |
| Exclusions | The portal guidance excludes composition and ISD taxpayers from this ledger. | `05-090`, [Credit ledger](https://tutorial.gst.gov.in/userguide/ledgers/Electronic_Credit_Ledger.htm) |
| Cash transfer | The portal documents transfers between GSTINs on the same PAN for integrated and central tax only. | `05-210`, [GST PMT-09](https://tutorial.gst.gov.in/userguide/ledgers/faq_pmt09.htm) |
| Demand | A positive unstayed demand blocks the transfer. | `05-211`, [GST PMT-09](https://tutorial.gst.gov.in/userguide/ledgers/faq_pmt09.htm) |
| Annual return | For taxpayers required to file, the return is registration-specific. | `05-247`, [GSTR-9 guidance](https://tutorial.gst.gov.in/userguide/returns/FAQs_gstr9.htm) |

## Job work

Track goods sent to a worker separately from the distinct-person transfer test. The evidence gives different starting events, exclusions and extension limits. (`05-091`, `05-092`, `05-093`, `05-094`, `05-223`, [Central GST Act](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act)) (`05-118`, [GST audit manual](https://www.tgct.gov.in/tgportal/Docs/MODEL-ALL-INDIA-GST-AUDIT-MANUAL-FINAL.pdf))

| Provision | Accounting control | Evidence |
| --- | --- | --- |
| Responsibility, §143(2) | Section 143(2) assigns responsibility for proper job-work records to the principal. | `05-224`, [Central GST Act](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |
| Inputs, §19(3) | For ordinary dispatches, check return or qualifying onward supply within one year. Failure generally deems supply on dispatch. Handle direct receipts and extensions separately. | `05-091`, [Central GST Act](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |
| Capital goods, §19(6) | The corresponding baseline is three years. | `05-092`, [Central GST Act](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |
| Direct delivery | Section 19(3) starts the direct-input period on receipt by the worker. Subsection (6) supplies a separate receipt rule for direct capital goods. | `05-093`, [Central GST Act](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |
| Excluded equipment | Section 19(7) excludes moulds and dies, jigs and fixtures, and tools from the deemed-supply provisions of subsections (3) and (6). | `05-094`, [Central GST Act](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |
| Extension from 1 February 2019 | For sufficient cause, section 143(1) permits the Commissioner to extend the input period by up to one year and the capital-goods period by up to two years. | `05-223`, [Central GST Act](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |
| Onward supply | For supplies from job-worker premises, check the principal’s additional-place declaration unless the worker is registered or a notified-goods exception applies. | `05-225`, [Central GST Act](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act) |

Keep the original dispatch date, direct receipt evidence, asset class, return or onward supply, and any extension decision. Review how an extension affects the particular deemed-supply test before adjusting a posting. (`05-091`, `05-093`, `05-094`, `05-223`, `05-225`, [Central GST Act](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act))

## Related parties and inter-company transactions

### Contracts and approval

| Check | Scope | Evidence |
| --- | --- | --- |
| Section 188(1) | Covered arrangements generally require Board consent at a meeting. | `05-018`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| Section 188(1)(d) | The list includes procuring and providing services. | `05-019`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| Ordinary course | The exception also requires arm’s length terms. | `05-020`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| Member test, 9 February 2018 | The relevant §188(1) proviso uses a threshold of at least 90% of members by number. | `05-021`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| Justification | Section 188(2) requires justification for the covered contract or arrangement. | `05-212`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| Ratification | Section 188(3) sets a three-month ratification period. | `05-213`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| Rule 15(3)(a)(iii), 18 November 2019 | The amendment substituted a threshold of at least 10% of company turnover. | `05-221`, [GSR 857(E)](https://indiacode.gov.in/server/api/core/bitstreams/44e3602f-f3e2-4551-b407-f20b70b7fa0b/content) |
| Rule 15(3)(a)(iv), 18 November 2019 | The amendment removed the ₹50 crore lower cap from this clause. | `05-222`, [GSR 857(E)](https://indiacode.gov.in/server/api/core/bitstreams/44e3602f-f3e2-4551-b407-f20b70b7fa0b/content) |
| Counterparty | Disclose the identity for covered related-party transactions. | `05-043`, [AS 18](https://kb.icai.org/pdfs/69246asb55316-as18.pdf) |
| Volume | AS 18 requires transaction volume disclosure for covered related-party transactions. | `05-246`, [AS 18](https://kb.icai.org/pdfs/69246asb55316-as18.pdf) |
| Outstanding items | AS 18 allows disclosure of appropriate proportions of outstanding related-party items. | `05-044`, [AS 18](https://kb.icai.org/pdfs/69246asb55316-as18.pdf) |

Keep a record of the terms, approval, date, justification, counterparty, transaction volume and balance. The two rule 15 changes do not provide the entire current threshold table. (`05-018`, `05-020`, `05-212`, `05-213`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204)) (`05-221`, `05-222`, [Amendment](https://indiacode.gov.in/server/api/core/bitstreams/44e3602f-f3e2-4551-b407-f20b70b7fa0b/content)) (`05-043`, `05-044`, `05-246`, [AS 18](https://kb.icai.org/pdfs/69246asb55316-as18.pdf))

### Loans under §185

| Check from 7 May 2018 | Rule | Evidence |
| --- | --- | --- |
| Form of advance | Section 185(1) includes loans represented by book debts. | `05-006`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| Voting power | Section 185(2)’s voting-power test uses an inclusive 25% threshold. | `05-009`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| Approval | Section 185(2)(a) requires a special resolution. | `05-007`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| Use under §185(2)(b) | The borrowing company must use those loans for its principal business activities. | `05-008`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| Wholly owned subsidiary | Section 185(3)(c) covers a holding company’s loan to its wholly owned subsidiary. The proviso separately limits use to the subsidiary’s principal business activities. | `05-010`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |

### Exposure and approval under §186

| Step | Calculation or decision | Evidence |
| --- | --- | --- |
| Section 186(2), first benchmark | Take 60% of paid-up share capital, free reserves and securities premium taken together. | `05-011`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| Second benchmark | Take 100% of free reserves plus securities premium. Use the higher benchmark. | `05-012`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| Proposed exposure from 7 May 2018 | Section 186(3) generally requires prior special resolution when existing covered exposure plus the proposal exceeds the higher section 186(2) limit. | `05-013`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| Exceptions and disclosure | The first proviso exempts specified wholly owned subsidiary and JV dealings from section 186(3) approval. The securities limb concerns wholly owned subsidiaries only. Disclosure survives under the second proviso. | `05-014`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| Section 186(5), Board | All directors present must consent to the sanctioning resolution. | `05-015`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| Term loan | Check public financial institution approval on a subsisting term loan. The waiver requires exposure within section 186(2) limits and no instalment or interest default to that institution. | `05-016`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| Tenor | The §186(7) benchmark uses the nearest one-, three-, five- or ten-year government security tenor. | `05-017`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |

Record both benchmarks before adding the proposed exposure to existing covered amounts. A proposal that reaches the higher limit exactly does not exceed it. Other approval questions remain separate. (`05-011`, `05-012`, `05-013`, `05-015`, `05-016`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204))

### GST on lending

| Component | Treatment in Circular 218/12/2024 | Evidence |
| --- | --- | --- |
| Interest or discount | Circular 218 exempts the interest or discount component in the discussed lending case. Assess additional fees separately. | `05-207`, [Circular 218](https://gstcouncil.gov.in/sites/default/files/2024-09/circular-no-218-12-2024.pdf) |
| No additional charge | Paragraph 7 rejects imputing a separate processing service at open market value in the case described. | `05-208`, [Circular 218](https://gstcouncil.gov.in/sites/default/files/2024-09/circular-no-218-12-2024.pdf) |
| Actual administration or processing charge | Paragraph 8 treats the additional service charge as subject to GST. | `05-209`, [Circular 218](https://gstcouncil.gov.in/sites/default/files/2024-09/circular-no-218-12-2024.pdf) |

### Transfer pricing and Form 48

The department’s frequently asked questions (FAQ) cover the filing deadline separately from the documentation tests in rule 84. (`05-125`, `05-126`, `05-127`, [Form 48 guidance](https://www.incometaxindia.gov.in/documents/d/guest/form-48-faqs)) (`05-049`, `05-050`, [Income-tax Rules](https://www.incometaxindia.gov.in/documents/d/guest/income-tax-document-income-tax-rules-2026_2026-04-18_10-56-56_45638f_en))

| Test | Scope | Evidence |
| --- | --- | --- |
| Specified domestic transactions from 1 April 2026 | Under section 164, aggregate the listed non-international dealings for the tax year. The total must exceed ₹20 crore. | `05-045`, [Income-tax Act](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf) |
| Records from 1 April 2026 | Rule 84 refers to section 171(1). | `05-046`, [Income-tax Rules](https://www.incometaxindia.gov.in/documents/d/guest/income-tax-document-income-tax-rules-2026_2026-04-18_10-56-56_45638f_en) |
| Rule 84(1)(e) | Document the functions, risks and assets of the parties in scope. | `05-047`, [Income-tax Rules](https://www.incometaxindia.gov.in/documents/d/guest/income-tax-document-income-tax-rules-2026_2026-04-18_10-56-56_45638f_en) |
| Method selection | Identify the most appropriate method selected under rule 84(1)(i). | `05-048`, [Income-tax Rules](https://www.incometaxindia.gov.in/documents/d/guest/income-tax-document-income-tax-rules-2026_2026-04-18_10-56-56_45638f_en) |
| International documentation | Rule 84(2) tests whether aggregate international transactions recorded in the books for the tax year are at most ₹1 crore. Rule 84(3) still applies. | `05-049`, [Income-tax Rules](https://www.incometaxindia.gov.in/documents/d/guest/income-tax-document-income-tax-rules-2026_2026-04-18_10-56-56_45638f_en) |
| Continued substantiation | Even when rule 84(2) applies, use available material to substantiate calculation of international-transaction income under section 161. | `05-050`, [Income-tax Rules](https://www.incometaxindia.gov.in/documents/d/guest/income-tax-document-income-tax-rules-2026_2026-04-18_10-56-56_45638f_en) |
| Eligible domestic transactions | For a rule 95 eligible assessee, use rule 84(4)’s specific records for eligible rule 96 domestic transactions. | `05-051`, [Income-tax Rules](https://www.incometaxindia.gov.in/documents/d/guest/income-tax-document-income-tax-rules-2026_2026-04-18_10-56-56_45638f_en) |
| Form comparison | The FAQ’s comparison table identifies Form 3CEB as the predecessor of Form 48. | `05-125`, [Form 48 guidance](https://www.incometaxindia.gov.in/documents/d/guest/form-48-faqs) |
| Persons in scope | The Form 48 filing test includes persons entering into international transactions. | `05-126`, [Form 48 guidance](https://www.incometaxindia.gov.in/documents/d/guest/form-48-faqs) |
| Timing | Form 48 is due one month before the applicable return deadline. | `05-127`, [Form 48 guidance](https://www.incometaxindia.gov.in/documents/d/guest/form-48-faqs) |

At exactly ₹20 crore, the listed domestic total does not cross the threshold. At exactly ₹1 crore, the international amount meets the size test in rule 84(2). Keep the calculation evidence and assess the filing requirement separately. (`05-045`, [Income-tax Act](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf)) (`05-049`, `05-050`, [Income-tax Rules](https://www.incometaxindia.gov.in/documents/d/guest/income-tax-document-income-tax-rules-2026_2026-04-18_10-56-56_45638f_en)) (`05-126`, `05-127`, [Form 48 guidance](https://www.incometaxindia.gov.in/documents/d/guest/form-48-faqs))

### Matching the two sets of books

| Suggested reconciliation | Documented workflow | Evidence |
| --- | --- | --- |
| Issued and received invoices | Business Central supports mapping charts and dimensions. It creates purchase invoices from sales invoices received through the intercompany process. | `05-143`, `05-145`, [Business Central](https://learn.microsoft.com/en-us/dynamics365/business-central/intercompany-manage) |
| Corresponding journal | The second company’s accounts require selection. Its submission establishes a reciprocal reference. | `05-167`, `05-168`, [ERPNext](https://docs.frappe.io/erpnext/inter-company-journal-entry) |
| Balance and elimination | Configured entries can balance the affected entities. Consolidation can eliminate inter-entity balances for included entities. | `05-141`, `05-142`, [Sage Intacct](https://www-p504.intacct.com/ia/docs/en_US/help_action/Multi-entity/Inter-entity_transactions/interentity-txn-overview.htm?TocPath=Applications%7CMulti-Entity%7CInter-entity+transactions%7C_____1) |
| Group adjustment | Ind AS 110 B86(c) requires full elimination of intragroup assets and liabilities. | `05-037`, [Ind AS 110](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |

## Consolidation and combined reporting

### Duty, exemption and owner reporting

| Question | Scope and conditions | Evidence |
| --- | --- | --- |
| Statutory scope from 7 May 2018 | Section 129(3) expressly covers companies with subsidiaries or associates. | `05-005`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204) |
| Role of the standard | AS 21 governs how to prepare consolidated statements when presented. Check the statutory duty separately. | `05-253`, [AS 21](https://kb.icai.org/pdfs/69249asb55316-as21.pdf) |
| Supporting form | ICAI’s chart identifies Form AOC-1. | `05-105`, [ICAI chart](https://live.icai.org/bos/vcc/pdf/Books_of_Accounts_Charts_12_June.pdf) |
| Teaching summary | The ICAI chart includes a pending-listing test. Use the notified Rule 6 text for the full exemption. | `05-106`, [ICAI chart](https://live.icai.org/bos/vcc/pdf/Books_of_Accounts_Charts_12_June.pdf) |
| Rule 6(i), 27 July 2016 | Under Rule 6(i), document subsidiary ownership, written intimation to the other members, proof of delivery and absence of objections to omitting consolidated statements. | `05-204`, [Companies Accounts Rules](https://www.mca.gov.in/Ministry/pdf/CompaniesAccountsAmendmentRules_28072016.pdf) |
| Rule 6(ii) | Rule 6(ii) connects the unlisted and pending-listing tests with “or”. | `05-205`, [Companies Accounts Rules](https://www.mca.gov.in/Ministry/pdf/CompaniesAccountsAmendmentRules_28072016.pdf) |
| Rule 6(iii) | Rule 6(iii) requires consolidated financial statements filed with the Registrar. | `05-206`, [Companies Accounts Rules](https://www.mca.gov.in/Ministry/pdf/CompaniesAccountsAmendmentRules_28072016.pdf) |
| Separate owner view | The guidance addresses businesses that do not constitute a group. | `05-103`, [ICAI combined statements](https://kb.icai.org/pdfs/PDFFile5b279819687ed7.60344137.pdf) |
| Internal activity | The guidance calls for eliminating internal transactions and results. | `05-104`, [ICAI combined statements](https://kb.icai.org/pdfs/PDFFile5b279819687ed7.60344137.pdf) |

Evaluate the statutory route and any relief before selecting the accounting method. An owner can request a combined view of businesses outside a group. Keep the basis of that view with the output. (`05-005`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204)) (`05-204`, `05-205`, `05-206`, [Rule 6](https://www.mca.gov.in/Ministry/pdf/CompaniesAccountsAmendmentRules_28072016.pdf)) (`05-103`, `05-104`, [Combined statements](https://kb.icai.org/pdfs/PDFFile5b279819687ed7.60344137.pdf))

### AS 21 control and exclusions

| Question | Test | Evidence |
| --- | --- | --- |
| Voting power | AS 21’s voting-power test uses more than half of voting power. | `05-236`, [AS 21](https://kb.icai.org/pdfs/69249asb55316-as21.pdf) |
| Alternative assessment | Control of governing-body composition is one element of the alternative AS 21 control test. | `05-237`, [AS 21](https://kb.icai.org/pdfs/69249asb55316-as21.pdf) |
| Temporary control | Exclude a temporarily controlled subsidiary under AS 21 paragraph 11(a) only when acquired and held exclusively for near-term disposal. | `05-022`, [AS 21](https://kb.icai.org/pdfs/69249asb55316-as21.pdf) |
| Restrictions | AS 21 paragraph 11(b) requires severe long-term restrictions that significantly impair the subsidiary’s ability to send funds to the parent. | `05-023`, [AS 21](https://kb.icai.org/pdfs/69249asb55316-as21.pdf) |
| Reporting dates | When same-date reporting is impracticable, AS 21 allows at most six months between dates and requires adjustment for significant intervening events or transactions. | `05-026`, [AS 21](https://kb.icai.org/pdfs/69249asb55316-as21.pdf) |

### AS 21 consolidation entries

| Step | Treatment | Evidence |
| --- | --- | --- |
| Combine | AS 21 paragraph 13 calls for combining like statement items. | `05-238`, [AS 21](https://kb.icai.org/pdfs/69249asb55316-as21.pdf) |
| Investment | AS 21 paragraph 13(a) uses the parent’s share of subsidiary equity in the investment elimination. | `05-239`, [AS 21](https://kb.icai.org/pdfs/69249asb55316-as21.pdf) |
| Measurement | AS 21 paragraph 13 considers carrying amount in the specified computations. | `05-243`, [AS 21](https://kb.icai.org/pdfs/69249asb55316-as21.pdf) |
| Excess | Recognise goodwill for the excess specified in AS 21 paragraph 13(b). | `05-240`, [AS 21](https://kb.icai.org/pdfs/69249asb55316-as21.pdf) |
| Difference | Recognise a capital reserve for the difference specified in AS 21 paragraph 13(c). | `05-241`, [AS 21](https://kb.icai.org/pdfs/69249asb55316-as21.pdf) |
| Minority result | Paragraph 13(d) identifies minority interests in the net income of consolidated subsidiaries. | `05-242`, [AS 21](https://kb.icai.org/pdfs/69249asb55316-as21.pdf) |
| Profit | Eliminate unrealised intragroup profits in full under AS 21 paragraph 16. | `05-024`, [AS 21](https://kb.icai.org/pdfs/69249asb55316-as21.pdf) |
| Loss | AS 21 qualifies loss elimination where cost cannot be recovered. | `05-025`, [AS 21](https://kb.icai.org/pdfs/69249asb55316-as21.pdf) |
| Presentation | AS 21 presents minority interests separately from liabilities. | `05-027`, [AS 21](https://kb.icai.org/pdfs/69249asb55316-as21.pdf) |

### Ind AS 110 control and relief

| Step | Requirement | Evidence |
| --- | --- | --- |
| Paragraph 4 | A parent generally presents consolidated statements. | `05-028`, [Ind AS 110](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |
| Paragraph 7(a) | Assess power over the investee. | `05-033`, [Ind AS 110](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |
| Returns | Variable returns form part of the paragraph 7(b) control assessment. | `05-034`, [Ind AS 110](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |
| Link to returns | Paragraph 7(c) addresses the ability to affect the amount of investor returns. | `05-035`, [Ind AS 110](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |
| Intermediate parent | All the listed paragraph 4(a) conditions must be met for relief. | `05-029`, [Ind AS 110](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |
| Ownership and objections | Paragraph 4(a)(i) accepts wholly owned status or, for partial ownership, notice to all other owners including non-voters and no objection to omitting consolidation. | `05-030`, [Ind AS 110](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |
| Securities and filing | Check public trading of debt and equity under 4(a)(ii). Separately check filing or filing in progress for a public issue under 4(a)(iii). | `05-031`, [Ind AS 110](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |
| Parent statements | Paragraph 4(a)(iv) requires publicly available Ind AS statements from a qualifying parent, with subsidiaries consolidated or measured at fair value through profit or loss as permitted. | `05-032`, [Ind AS 110](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |
| Investment entity | A qualifying investment entity generally measures subsidiary investments at fair value through profit or loss under paragraph 31, subject to paragraph 32. | `05-244`, [Ind AS 110](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |
| Service subsidiary | Under paragraph 32, consolidate a subsidiary that is not an investment entity when its principal purpose and activities are services related to the parent’s investment activities. | `05-245`, [Ind AS 110](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |

### Ind AS 110 consolidation entries

| Item | Treatment | Evidence |
| --- | --- | --- |
| Policies | B87 requires adjustments to align different policies for like transactions and events in similar circumstances. | `05-039`, [Ind AS 110](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |
| Reporting dates | If matching reporting dates is impracticable, Ind AS 110 B93 permits up to three months and requires adjustments for significant intervening events and transactions. | `05-040`, [Ind AS 110](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |
| Reciprocal balances | Ind AS 110 B86(c) requires full elimination of intragroup assets and liabilities. | `05-037`, [Ind AS 110](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |
| Embedded results | Eliminate intragroup gains and losses included in the carrying amounts of inventory and fixed assets. | `05-038`, [Ind AS 110](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |
| Paragraph 22 | Present non-controlling interests separately within consolidated equity. | `05-036`, [Ind AS 110](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf) |

At group close, record why matching dates was impracticable and keep the adjustments for significant intervening events and transactions. A four-month gap exceeds the Ind AS 110 limit and is within the AS 21 time limit only. (`05-026`, [AS 21](https://kb.icai.org/pdfs/69249asb55316-as21.pdf)) (`05-040`, [Ind AS 110](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf))

### Translation and future presentation

| Item | Rule | Evidence |
| --- | --- | --- |
| Paragraph 24(a) | AS 11 paragraph 24(a) specifies closing-rate translation for the items it covers. | `05-041`, [AS 11](https://kb.icai.org/pdfs/69239asb55316-as11.pdf) |
| Paragraph 24(b) | AS 11 paragraph 24(b) specifies transaction-date rates, subject to permitted approximation. | `05-042`, [AS 11](https://kb.icai.org/pdfs/69239asb55316-as11.pdf) |
| Reserve | AS 11 identifies a foreign currency translation reserve for the relevant differences. | `05-220`, [AS 11](https://kb.icai.org/pdfs/69239asb55316-as11.pdf) |
| Commencement | The Companies (Indian Accounting Standards) Second Amendment Rules, 2026 commence on 1 April 2027. | `05-128`, [G.S.R. 1068(E)](https://www.mca.gov.in/bin/dms/getdocument?mds=vDIP12xKzf%252FDwx1yzqie2A%253D%253D&type=open) |
| First adoption | From 1 April 2027, read Ind AS 101 paragraph 22 with the substituted Ind AS 118 reference under G.S.R. 1068(E), item A(ii). | `05-129`, [G.S.R. 1068(E)](https://www.mca.gov.in/bin/dms/getdocument?mds=vDIP12xKzf%252FDwx1yzqie2A%253D%253D&type=open) |
| Presentation | Ind AS 118 paragraph 69 lists profit or loss before financing and income taxes, subject to paragraph 73, from April 2027. | `05-231`, [G.S.R. 1068(E)](https://www.mca.gov.in/bin/dms/getdocument?mds=vDIP12xKzf%252FDwx1yzqie2A%253D%253D&type=open) |

## Franchise and hotel contracts

### Ownership and operation

| Model | Owner | Operator | Documented example | Evidence |
| --- | --- | --- | --- | --- |
| COCO | Company | Company | Brand Concepts uses company ownership and operation. | `05-107`, [Brand Concepts](https://www.sebi.gov.in/sebi_data/attachdocs/jan-2018/1514875827536.pdf) |
| FOFO | Franchisee | Franchisee | The same prospectus assigns both roles to the franchisee. | `05-108`, [Brand Concepts](https://www.sebi.gov.in/sebi_data/attachdocs/jan-2018/1514875827536.pdf) |
| COFO | Company | Franchisee | Credo Brands defines a company-owned outlet run by a franchisee. | `05-110`, [Credo Brands](https://www.sebi.gov.in/sebi_data/attachdocs/dec-2023/1702530365688.pdf) |
| FOCO | Franchisee | Company | Adela’s describes franchise ownership with company operation. | `05-109`, [Adela’s](https://adelasrestaurantgroup.com/insights/foco-franchise-model-explained) |

### Revenue and royalties

Apply the following tests to each specified supply where Ind AS 115 applies. For a brand licence, record whether the agreement involves a qualifying intellectual property (IP) royalty. (`05-114`, `05-115`, `05-116`, `05-117`, [Ind AS 115](https://www.mca.gov.in/Ministry/pdf/INDAsEngRule2018_29032018.pdf))

| Question | Answer | Evidence |
| --- | --- | --- |
| Principal or agent, B34 to B38 | The principal test examines control of the specified good or service. | `05-114`, [Ind AS 115](https://www.mca.gov.in/Ministry/pdf/INDAsEngRule2018_29032018.pdf) |
| Principal | B35B uses gross consideration for the principal’s revenue measure. | `05-115`, [Ind AS 115](https://www.mca.gov.in/Ministry/pdf/INDAsEngRule2018_29032018.pdf) |
| Agent | B36 describes an agent’s remuneration as a fee or commission. | `05-116`, [Ind AS 115](https://www.mca.gov.in/Ministry/pdf/INDAsEngRule2018_29032018.pdf) |
| Royalty | For B63A qualifying IP royalties, recognise revenue at the later of sale or usage and satisfaction or partial satisfaction of the relevant performance obligation. | `05-117`, [Ind AS 115](https://www.mca.gov.in/Ministry/pdf/INDAsEngRule2018_29032018.pdf) |
| COCO example | The issuer describes recognition on sale to the end consumer. | `05-216`, [Credo Brands](https://www.sebi.gov.in/sebi_data/attachdocs/dec-2023/1702530365688.pdf) |
| Principal partners | For the described partners including COFO and FOFO, the issuer recognises pre-GST billing value on delivery to the partner. | `05-217`, [Credo Brands](https://www.sebi.gov.in/sebi_data/attachdocs/dec-2023/1702530365688.pdf) |

### Conditional accounting and tax examples

The following choices assume the contract establishes the stated role. Select the supplier’s registration for each supply and separately check related or distinct persons. The descriptions of outlet ownership alone cannot set a GST rate. (`05-064`, `05-068`, `05-070`, [Central GST Act](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act)) (`05-114`, `05-115`, `05-116`, [Ind AS 115](https://www.mca.gov.in/Ministry/pdf/INDAsEngRule2018_29032018.pdf))

| Assumed arrangement | Revenue and collections | Costs, assets and settlement | Registration check | Evidence |
| --- | --- | --- | --- | --- |
| COCO with company as principal | Record the end-consumer sale in the company and reconcile outlet collections. | Match outlet costs and supported asset balances to the company. | Identify the company’s supplying registration. | `05-216`, [Credo Brands](https://www.sebi.gov.in/sebi_data/attachdocs/dec-2023/1702530365688.pdf) |
| FOFO with franchisee as reseller | Separate delivery to the partner from its retail sale. | Match purchases to the reseller and keep any contracted brand fee separate. | Check the brand’s supply to the reseller and the reseller’s customer supply independently. | `05-217`, [Credo Brands](https://www.sebi.gov.in/sebi_data/attachdocs/dec-2023/1702530365688.pdf) |
| COFO with franchisee as reseller | Use the delivery event only if the principal-partner terms match the example. | Check purchase costs, outlet assets and deposits against the agreement. | Review both the delivery and the retail supply. | `05-217`, [Credo Brands](https://www.sebi.gov.in/sebi_data/attachdocs/dec-2023/1702530365688.pdf) |
| COFO with franchisee as agent | Assign the retail amount to the principal and a fee to the operator. | Reconcile cash collected on behalf of the principal and expenses covered by the mandate. | Assess the operator service separately from retail. | `05-114`, `05-115`, `05-116`, [Ind AS 115](https://www.mca.gov.in/Ministry/pdf/INDAsEngRule2018_29032018.pdf) |
| FOCO with franchisee controlling the customer supply | Record retail for the franchisee and the contracted operating fee for the company. | Identify the party responsible for staffing, equipment, deposits and expenses. | Review the retail and management services separately. | `05-114`, `05-115`, `05-116`, [Ind AS 115](https://www.mca.gov.in/Ministry/pdf/INDAsEngRule2018_29032018.pdf) |
| FOCO with company controlling the customer supply | Attribute retail consideration to the company as principal. | Reconcile the agreed payment to the investor and check asset rights. | Check the company’s supply independently of the investor’s obligations. | `05-114`, `05-115`, [Ind AS 115](https://www.mca.gov.in/Ministry/pdf/INDAsEngRule2018_29032018.pdf) |

For each settlement, match the collector’s statement to the principal’s sales, refunds, fee base and payment. Avoid counting the same customer collection twice when calculating a network total. Keep the royalty event separate from the cash settlement. (`05-114`, `05-115`, `05-116`, `05-117`, [Ind AS 115](https://www.mca.gov.in/Ministry/pdf/INDAsEngRule2018_29032018.pdf))

### Hotel lease and management examples

The hotel disclosure from IHCL illustrates why the contract matters. A revenue-share payment under a lease and a management fee belong on separate schedules. (`05-111`, `05-112`, `05-113`, [Hotel disclosure](https://ir.ihcltata.com/media/1s2jmpme/ihcl-global-earnings-call-q4fy26-final.pdf))

| Record | Observed treatment | Evidence |
| --- | --- | --- |
| Capital expenditure | IHCL describes a lease where the lessor funds capital expenditure. | `05-111`, [IHCL disclosure](https://ir.ihcltata.com/media/1s2jmpme/ihcl-global-earnings-call-q4fy26-final.pdf) |
| Revenue-share lease | IHCL describes retaining results after revenue-share lease payments. | `05-112`, [IHCL disclosure](https://ir.ihcltata.com/media/1s2jmpme/ihcl-global-earnings-call-q4fy26-final.pdf) |
| Management | The company presents management fees separately. | `05-113`, [IHCL disclosure](https://ir.ihcltata.com/media/1s2jmpme/ihcl-global-earnings-call-q4fy26-final.pdf) |
| Cashier close | OPERA supports reconciling multiple tenders. | `05-202`, [OPERA help](https://docs.oracle.com/en/industries/hospitality/opera-cloud/22.5/ocsuh/t_cashiers_closure.htm?source=%3Aow%3Ams%3Apt%3A%3A) |
| Opening float | The non-blind workflow shows opening float information. | `05-203`, [OPERA help](https://docs.oracle.com/en/industries/hospitality/opera-cloud/22.5/ocsuh/t_cashiers_closure.htm?source=%3Aow%3Ams%3Apt%3A%3A) |

For a managed hotel, identify the party controlling the guest supply and match the cashier close to that party’s settlement. Keep the manager’s fee and any lease amount identifiable. (`05-114`, `05-115`, `05-116`, [Ind AS 115](https://www.mca.gov.in/Ministry/pdf/INDAsEngRule2018_29032018.pdf)) (`05-112`, `05-113`, [IHCL disclosure](https://ir.ihcltata.com/media/1s2jmpme/ihcl-global-earnings-call-q4fy26-final.pdf)) (`05-202`, `05-203`, [OPERA help](https://docs.oracle.com/en/industries/hospitality/opera-cloud/22.5/ocsuh/t_cashiers_closure.htm?source=%3Aow%3Ams%3Apt%3A%3A))

## Branch deductors and establishments

| Identifier or decision | Documented scope | Evidence |
| --- | --- | --- |
| Tax deduction and collection account number (TAN) | Separate TANs are permitted for different branches or divisions. | `05-052`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/faqs-on-tan) |
| Branch identification | The branch TAN guidance calls for the branch name and location. | `05-053`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/faqs-on-tan) |
| Employees’ Provident Fund Organisation | Field 19 of the input sheet maps establishment subcodes to branches. | `05-054`, [Form 5A](https://epfindia.gov.in/site_docs/PDFs/OnlineECR_PDFs/Form5A_IDSheet.pdf) |
| Employees’ State Insurance Corporation (ESIC) | The ESIC manual calls for a subcode for each office in the specified category. | `05-055`, [Revenue Manual](https://www.esic.gov.in/Publications/RevenueManual.pdf) |
| Interstate application | The instruction points to the state of the branch or sales office. | `05-056`, [Revenue Manual](https://www.esic.gov.in/Publications/RevenueManual.pdf) |
| Employer professional tax | The registration guidance uses PAN or TAN. | `05-062`, [Karnataka guidance](https://ptax.karnataka.gov.in/ptemployer/FAQ) |
| Work location | In the Punjab payroll and Bangalore branch example, the guidance places professional tax in the work state. | `05-063`, [Karnataka guidance](https://ptax.karnataka.gov.in/ptemployer/FAQ) |

### Unverified or conflicting

The Maharashtra worker threshold remains unresolved for December 2026. Preserve the version of the text and do not use these conflicting figures to decide a registration automatically. (`05-057`, `05-061`, [State compilation](https://old-lj.maharashtra.gov.in/Site/Upload/Acts/Mah_Act_No_61_of_2017_02-03-26.pdf)) (`05-060`, [Ordinance](https://old-lj.maharashtra.gov.in/Site/Upload/Acts/Mah_Ord_No_8_of_2025.pdf))

| Text | What it says | Evidence |
| --- | --- | --- |
| Sections 6 and 7 | The cited version uses online registration at ten or more workers and intimation below ten. | `05-057`, `05-058`, [State compilation](https://old-lj.maharashtra.gov.in/Site/Upload/Acts/Mah_Act_No_61_of_2017_02-03-26.pdf) |
| Timing in that version | It gives 60 days from applicable commencement for registration or intimation. | `05-059`, [State compilation](https://old-lj.maharashtra.gov.in/Site/Upload/Acts/Mah_Act_No_61_of_2017_02-03-26.pdf) |
| 1 October 2025 | The October 2025 ordinance substituted twenty for ten in registration and intimation provisions. Its continuing application is unresolved. | `05-060`, [Ordinance VIII of 2025](https://old-lj.maharashtra.gov.in/Site/Upload/Acts/Mah_Ord_No_8_of_2025.pdf) |
| Compilation marked 31 December 2025 | The registration provision still shows ten. | `05-061`, [State compilation](https://old-lj.maharashtra.gov.in/Site/Upload/Acts/Mah_Act_No_61_of_2017_02-03-26.pdf) |

## Configuration dimension matrix

The matrix proposes where to maintain each setting. A tenant controls access, a group sets reporting membership, a company owns books, a GSTIN identifies a registration, a branch identifies an operating unit and a department tracks management responsibility. The last two columns give the basis for each proposal. The symbols describe the proposed platform only. (`05-199`, [QuickBooks](https://quickbooks.intuit.com/learn-support/en-ie/help-article/account-management/create-add-another-company-file-quickbooks-online/L1WEnRQs1_IE_en_IE)) (`05-162`, `05-163`, [ERPNext](https://docs.frappe.io/erpnext/company-setup)) (`05-172`, [Zoho Books India](https://www.zoho.com/in/books/help/branches/basic-functions.html)) (`05-185`, [TallyPrime allocations](https://help.tallysolutions.com/tallyprime/accounting/cost-centre/)) (`05-186`, [TallyPrime budgets](https://help.tallysolutions.com/budgets/))

- **D** supplies a default.
- **L** owns the binding setting.
- **I** inherits the setting.
- **O** allows an approved override.
- **S** can only narrow the scope.
- **M** maps an existing value.
- A hyphen means no independent setting.

<details><summary>Full matrix of 25 settings across six levels</summary>

| Setting | Tenant | Group | Company | GSTIN | Branch | Department | Basis for proposal | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Isolation and user admission | L | S | S | S | S | S | Company invitations | `05-199`, [QuickBooks](https://quickbooks.intuit.com/learn-support/en-ie/help-article/account-management/create-add-another-company-file-quickbooks-online/L1WEnRQs1_IE_en_IE) |
| Reporting membership | - | L | M | - | M | M | Group parent outside posting | `05-162`, [ERPNext](https://docs.frappe.io/erpnext/company-setup) |
| Chart template and mapping | D | D | O | M | I | M | Mapping different charts | `05-147`, [Business Central](https://learn.microsoft.com/en-us/dynamics365/business-central/finance-consolidated-company-reporting-setup) |
| General ledger account availability | - | D | L | S | S | S | General or branch-specific accounts | `05-152`, [SAP Business One](https://help.sap.com/doc/download_multimedia_ebooks_businessone91_multiplebranches_story_html/9.1/en-US/story_content/external_files/B1_91_Multi_Branch.pdf) |
| Ledger currency | - | D | L | I | I | I | Entity base currency | `05-136`, [Sage Intacct](https://www.intacct.com/ia/docs/en_AU/help_action/Multi-entity/Setup/configure-multi-entity.htm) |
| Reporting currency and translation | - | L | M | - | I | I | Company currency as translation input | `05-163`, [ERPNext](https://docs.frappe.io/erpnext/company-setup) |
| Fiscal period | - | D | L | M | I | I | Parent manages the common period | `05-235`, [Odoo 19](https://www.odoo.com/documentation/19.0/applications/finance/accounting.html) |
| Period lock | D | S | L | S | S | S | Earlier branch locks subject to parent constraints | `05-160`, [Odoo 19](https://www.odoo.com/documentation/19.0/applications/finance/accounting.html) |
| PAN and other tax identifiers | - | - | L | M | M | - | Multiple registrations for a company | `05-181`, [TallyPrime 3.0](https://help.tallysolutions.com/release-notes-tallyprime-3/) |
| Supplier GSTIN | - | - | M | L | M | - | Shared or separate registrations | `05-172`, [Zoho Books India](https://www.zoho.com/in/books/help/branches/basic-functions.html) |
| TAN and employer codes | - | - | L | - | M | M | Separate branch TAN and location | `05-052`, `05-053`, [Tax department](https://www.incometaxindia.gov.in/documents/d/guest/faqs-on-tan) |
| Voucher series and reset | D | D | D | L | O | S | Series by registration and voucher type | `05-182`, [TallyPrime 3.0](https://help.tallysolutions.com/release-notes-tallyprime-3/) |
| Bank account and mandate | - | - | L | M | S | S | Bank links by file | `05-200`, [QuickBooks](https://quickbooks.intuit.com/learn-support/en-ie/help-article/account-management/create-add-another-company-file-quickbooks-online/L1WEnRQs1_IE_en_IE) |
| Cash journal and imprest | - | - | D | M | O | M | Dedicated branch journals | `05-159`, [Odoo 19](https://www.odoo.com/documentation/19.0/applications/finance/accounting.html) |
| Approval amount bands | D | D | L | S | S | S | Separate sales and purchase limits | `05-148`, `05-149`, [Business Central](https://learn.microsoft.com/en-us/dynamics365/business-central/across-how-to-set-up-approval-users) |
| User and service access | L | S | S | S | S | S | Location users | `05-179`, [Zoho Books India](https://www.zoho.com/in/books/help/settings/organization/locations/basic-functions.html) |
| Sales price list reference | - | D | D | - | O | - | Branch-specific price lists | `05-191`, [Marg Books](https://care.margcompusoft.com/marg-books/branch-master/183217/9/what-is-the-process-of-multi-branch-pharmacy-retail-chain-management-in-marg-books) |
| Cost centre allocation | - | D | O | M | O | O | Predefined class percentages | `05-185`, [TallyPrime](https://help.tallysolutions.com/tallyprime/accounting/cost-centre/) |
| Required dimensions | D | D | O | S | S | S | Validation and mandatory tags by statement | `05-165`, `05-166`, [ERPNext](https://docs.frappe.io/erpnext/accounting-dimensions) |
| Budget and driver | - | D | L | - | O | O | Cost centre budgets and variance | `05-186`, [TallyPrime](https://help.tallysolutions.com/budgets/) |
| Template and statutory footer | D | D | O | L | O | - | Module defaults and contact assignments | `05-251`, `05-252`, [Zoho Books India](https://www.zoho.com/in/books/help/settings/templates.html) |
| Opening balances | - | - | L | M | M | M | Branch assignment of openings | `05-232`, [Zoho Books India](https://www.zoho.com/in/books/kb/branches/add-ob-branchwise.html) |
| Counterparty and clearing map | - | D | L | M | M | - | Basic and advanced account mapping | `05-139`, `05-140`, [Sage Intacct](https://www-p504.intacct.com/ia/docs/en_US/help_action/Multi-entity/Inter-entity_transactions/interentity-txn-overview.htm?TocPath=Applications%7CMulti-Entity%7CInter-entity+transactions%7C_____1) |
| Shared masters | D | D | O | M | S | - | Products and contacts shared by default | `05-157`, [Odoo 19](https://www.odoo.com/documentation/19.0/applications/general/companies.html) |
| Entity conversion | - | M | L | M | M | M | Branches migrated to Business Locations | `05-174`, [Zoho Books India](https://www.zoho.com/in/books/kb/locations/migration-branches-locations.html) |

</details>

### Applying the matrix

| Situation | Suggested decision | Evidence |
| --- | --- | --- |
| Shared registration | Allow a GSTIN to cover several branches. Check the transaction series when the registration changes. | `05-172`, `05-173`, [Zoho Books India](https://www.zoho.com/in/books/help/branches/basic-functions.html) |
| Separate registrations | Resolve both registration and voucher type before assigning a series. | `05-181`, `05-182`, [TallyPrime 3.0](https://help.tallysolutions.com/release-notes-tallyprime-3/) |
| Branch autonomy | Use local journals while retaining the parent chart, currency and tax settings. Check the parent constraint on an earlier branch lock. | `05-158`, `05-159`, `05-160`, [Odoo 19](https://www.odoo.com/documentation/19.0/applications/finance/accounting.html) |
| Freeze | Check the company freeze-through date and exception role before accepting a correction. | `05-233`, `05-234`, [ERPNext](https://docs.frappe.io/erpnext/freeze-accounting-entries) |
| Approval | Keep separate limits for sales and purchases. Avoid giving the same person both requester and approver roles for a single approval. | `05-148`, `05-149`, `05-150`, [Business Central](https://learn.microsoft.com/en-us/dynamics365/business-central/across-how-to-set-up-approval-users) |
| Reciprocal posting | Record the second company’s selected accounts and connection to the original submission. | `05-167`, `05-168`, [ERPNext](https://docs.frappe.io/erpnext/inter-company-journal-entry) |

## Product comparisons

The examples distinguish legal-company trees, branch accounting, reporting tools and outlet close. Read each capability in the named product or edition. (`05-130`, [NetSuite](https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/section_N268563.html)) (`05-158`, [Odoo 19](https://www.odoo.com/documentation/19.0/applications/finance/accounting.html)) (`05-197`, [Syft listing](https://apps.xero.com/uk/app/syft)) (`05-202`, [OPERA](https://docs.oracle.com/en/industries/hospitality/opera-cloud/22.5/ocsuh/t_cashiers_closure.htm?source=%3Aow%3Ams%3Apt%3A%3A))

<details><summary>Company trees, inter-company entries and approvals</summary>

| Product | Feature | Documented behaviour | Evidence |
| --- | --- | --- | --- |
| Oracle NetSuite | Company tree | OneWorld models legal subsidiaries in a parent tree. | `05-130`, [NetSuite OneWorld](https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/section_N268563.html) |
| Oracle NetSuite | Count | The documented baseline is 250 subsidiaries including the root. Elimination and inactive subsidiaries are excluded. The documentation directs higher needs to the account manager. | `05-131`, `05-132`, [NetSuite OneWorld](https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/section_N268563.html) |
| Oracle NetSuite | Balancing | Consolidated balancing uses entries associated with elimination subsidiaries. | `05-133`, [NetSuite OneWorld](https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/section_N268563.html) |
| Oracle NetSuite | Cross charge | Generate during the period or at close. | `05-134`, [NetSuite help](https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/section_1519995046.html?source=%3Aow%3Alp%3Acpo%3A%3A) |
| Oracle NetSuite | Generated records | NetSuite describes read-only intercompany transactions in its cross-charge framework. | `05-135`, [NetSuite help](https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/section_1519995046.html?source=%3Aow%3Alp%3Acpo%3A%3A) |
| Sage Intacct | Scope | Configure entity-specific base currencies and restrict transactions to entity level. | `05-136`, `05-137`, [Sage Intacct](https://www.intacct.com/ia/docs/en_AU/help_action/Multi-entity/Setup/configure-multi-entity.htm) |
| Sage Intacct | Affiliate dimension | The affiliate entity dimension is tied to a Consolidation subscription. | `05-138`, [Sage Intacct](https://www.intacct.com/ia/docs/en_AU/help_action/Multi-entity/Setup/configure-multi-entity.htm) |
| Sage Intacct | Accounts | Basic mapping supports two accounts per entity and advanced mapping four. | `05-139`, `05-140`, [Sage Intacct](https://www-p504.intacct.com/ia/docs/en_US/help_action/Multi-entity/Inter-entity_transactions/interentity-txn-overview.htm?TocPath=Applications%7CMulti-Entity%7CInter-entity+transactions%7C_____1) |
| Sage Intacct | Group entries | Configured journals can automatically balance affected entities. Consolidation can eliminate balances for included entities. | `05-141`, `05-142`, [Sage Intacct](https://www-p504.intacct.com/ia/docs/en_US/help_action/Multi-entity/Inter-entity_transactions/interentity-txn-overview.htm?TocPath=Applications%7CMulti-Entity%7CInter-entity+transactions%7C_____1) |
| Business Central | Intercompany partners | Map different charts and dimensions. | `05-143`, [Microsoft](https://learn.microsoft.com/en-us/dynamics365/business-central/intercompany-manage) |
| Business Central | Sending | Purchase invoices cannot be sent through the described intercompany process. | `05-144`, [Microsoft](https://learn.microsoft.com/en-us/dynamics365/business-central/intercompany-manage) |
| Business Central | Receiving | Business Central creates purchase invoices from sales invoices received through its intercompany process. | `05-145`, [Microsoft](https://learn.microsoft.com/en-us/dynamics365/business-central/intercompany-manage) |
| Business Central | General journal | The documented workflow converts to local currency at the current rate. | `05-146`, [Microsoft](https://learn.microsoft.com/en-us/dynamics365/business-central/intercompany-manage) |
| Business Central | Group reporting | Map different charts for consolidation. | `05-147`, [Microsoft](https://learn.microsoft.com/en-us/dynamics365/business-central/finance-consolidated-company-reporting-setup) |
| Business Central | Approval limits | Separate sales and purchase maxima in local currency. | `05-148`, `05-149`, [Microsoft](https://learn.microsoft.com/en-us/dynamics365/business-central/across-how-to-set-up-approval-users) |
| Business Central | Roles | Microsoft cautions against combining requester and approver roles for the same approval. | `05-150`, [Microsoft](https://learn.microsoft.com/en-us/dynamics365/business-central/across-how-to-set-up-approval-users) |
| SAP Business One 9.1 | Branches | One company database supports multiple branches with branch-specific or general account and numbering assignments. | `05-151`, `05-152`, [SAP training](https://help.sap.com/doc/download_multimedia_ebooks_businessone91_multiplebranches_story_html/9.1/en-US/story_content/external_files/B1_91_Multi_Branch.pdf) |
| SAP Business One 9.1 | Series | Once one series is assigned to a branch, the other series must also be assigned. | `05-153`, [SAP training](https://help.sap.com/doc/download_multimedia_ebooks_businessone91_multiplebranches_story_html/9.1/en-US/story_content/external_files/B1_91_Multi_Branch.pdf) |
| SAP Business One | Integration solution | The solution consolidates journals from subsidiary companies centrally. | `05-154`, [SAP integration](https://help.sap.com/doc/saphelpiis_hc_b1_image_repository_consultant_training_additional_b1if_overview_pdf/9.0/en-US/B1if_Overview.pdf) |
| SAP Business One | Version boundary | SAP’s legacy Business One integration material lists central payments and intercompany purchasing. Check the supported version before treating either as a current bundled feature. | `05-155`, [SAP integration](https://help.sap.com/doc/saphelpiis_hc_b1_image_repository_consultant_training_additional_b1if_overview_pdf/9.0/en-US/B1if_Overview.pdf) |

</details>

<details><summary>Branch controls, master data and outlet close</summary>

| Product | Feature | Documented behaviour | Evidence |
| --- | --- | --- | --- |
| Odoo 19 | Subsidiaries | Use separate companies for independent subsidiaries. | `05-156`, [Odoo 19](https://www.odoo.com/documentation/19.0/applications/general/companies.html) |
| Odoo 19 | Master data | Products and contacts default to sharing across parent and branches. Restrictions are possible. | `05-157`, [Odoo 19](https://www.odoo.com/documentation/19.0/applications/general/companies.html) |
| Odoo 19 | Common settings | Branches share the parent chart, main currency and taxes. The parent manages the common fiscal period. | `05-158`, `05-235`, [Odoo 19](https://www.odoo.com/documentation/19.0/applications/finance/accounting.html) |
| Odoo 19 | Branch scope | Branches can have dedicated journals and see their own data. The parent has branch visibility. | `05-159`, `05-161`, [Odoo 19](https://www.odoo.com/documentation/19.0/applications/finance/accounting.html) |
| Odoo 19 | Locks | Odoo documents earlier branch lock dates subject to parent constraints. | `05-160`, [Odoo 19](https://www.odoo.com/documentation/19.0/applications/finance/accounting.html) |
| ERPNext | Company setup | Group Company is an organisational parent outside normal posting. Base currency belongs to the company. Setup can create a chart and root cost center. | `05-162`, `05-163`, `05-164`, [ERPNext](https://docs.frappe.io/erpnext/company-setup) |
| ERPNext | Dimensions | ERPNext permits different defaults or validation rules for accounting dimensions. | `05-165`, [ERPNext](https://docs.frappe.io/erpnext/accounting-dimensions) |
| ERPNext | Required tags | Profit and loss requirements can differ from balance sheet requirements. | `05-166`, [ERPNext](https://docs.frappe.io/erpnext/accounting-dimensions) |
| ERPNext | Inter-company journal | Select the second company’s accounts explicitly. Its submission creates the reciprocal reference. | `05-167`, `05-168`, [ERPNext](https://docs.frappe.io/erpnext/inter-company-journal-entry) |
| ERPNext | Point of sale (POS) | The described workflow merges session invoices at close. | `05-169`, [ERPNext](https://docs.frappe.io/erpnext/pos-invoice-consolidation) |
| ERPNext | Closing modes | In POS Invoice mode, ERPNext queues consolidation at closing when the invoice count exceeds ten. Direct Sales Invoice mode skips consolidation. | `05-170`, [ERPNext](https://docs.frappe.io/erpnext/pos-invoice-consolidation) |
| Zoho Books India | Companies | Users can add and switch separately managed organisations. | `05-171`, [Zoho Books India](https://www.zoho.com/in/books/help/personalize/more-actions.html) |
| Zoho Books India | Branches | Link shared or separate GSTINs. Zoho advises distinct transaction series per GSTIN. | `05-172`, `05-173`, [Zoho Books India](https://www.zoho.com/in/books/help/branches/basic-functions.html) |
| Zoho Books India | Migration | Branches migrate into Business Locations. | `05-174`, [Zoho Books India](https://www.zoho.com/in/books/kb/locations/migration-branches-locations.html) |
| Zoho Books India | Hierarchy | Up to five levels with warehouses at the leaves. Locations cannot be disabled once enabled. | `05-175`, `05-176`, `05-177`, [Zoho Books India](https://www.zoho.com/in/books/help/settings/organization/locations/basic-functions.html) |
| Zoho Books India | Pricing and access | Associate sales price lists with business locations only and select users for locations. | `05-178`, `05-179`, [Zoho Books India](https://www.zoho.com/in/books/help/settings/organization/locations/basic-functions.html) |
| Zoho Books India | Numbering | Zoho Books supports different transaction series. | `05-180`, [Zoho Books India](https://www.zoho.com/in/books/help/settings/organization/locations/basic-functions.html) |
| Zoho Books India | Openings | The documented workflow assigns account and customer openings by branch. | `05-232`, [Zoho Books India](https://www.zoho.com/in/books/kb/branches/add-ob-branchwise.html) |
| Zoho Books India | Document templates | Change the default template per module or assign templates to customers and vendors. | `05-251`, `05-252`, [Zoho Books India](https://www.zoho.com/in/books/help/settings/templates.html) |
| Zoho Books US | Approval criteria | The guide illustrates invoice amounts and allows prioritising overlapping rules. | `05-214`, `05-215`, [Zoho Books US](https://www.zoho.com/us/books/help/transaction-approval/custom-approval.html) |
| TallyPrime 3.0 | Registrations | Multiple registrations per company with numbering by registration and voucher type. | `05-181`, `05-182`, [TallyPrime](https://help.tallysolutions.com/release-notes-tallyprime-3/) |
| TallyPrime | Group Company | Match base currency symbols and formal names. Tally recommends uniform ledgers and masters. | `05-183`, `05-184`, [TallyPrime](https://help.tallysolutions.com/group-company-tally/) |
| TallyPrime | Cost centres | TallyPrime’s class allocation uses predefined percentages. | `05-185`, [TallyPrime](https://help.tallysolutions.com/tallyprime/accounting/cost-centre/) |
| TallyPrime | Budgets | Cost centre budgets support variance reporting. | `05-186`, [TallyPrime](https://help.tallysolutions.com/budgets/) |
| BUSY Enterprise | Tax reporting | The feature list includes multiple branches, multiple GSTINs and branch-wise GST returns. | `05-187`, `05-190`, [BUSY Enterprise](https://busy.in/enterprise/) |
| BUSY Enterprise | Approval and merge | Lists voucher and master approval and advertises automatic HO and branch merging offline. | `05-188`, `05-189`, [BUSY Enterprise](https://busy.in/enterprise/) |
| Marg Books | Branches | Branch Master permits branch-specific price lists. The material also describes branch transfers. | `05-191`, `05-192`, [Marg Books](https://care.margcompusoft.com/marg-books/branch-master/183217/9/what-is-the-process-of-multi-branch-pharmacy-retail-chain-management-in-marg-books) |
| Marg ERP | Pharmacy chains | Markets central purchasing and merged trial balance, balance sheet and profit and loss. | `05-193`, `05-194`, [Marg ERP](https://margcompusoft.com/distribution/supply-chain-management-software.html) |
| OPERA | Shift close | Cashier closure supports multiple tenders and the non-blind workflow displays the opening float. | `05-202`, `05-203`, [OPERA help](https://docs.oracle.com/en/industries/hospitality/opera-cloud/22.5/ocsuh/t_cashiers_closure.htm?source=%3Aow%3Ams%3Apt%3A%3A) |

</details>

<details><summary>Organisation subscriptions and combined reporting tools</summary>

| Product | Feature | Documented behaviour | Evidence |
| --- | --- | --- | --- |
| Xero US | Subscriptions | Xero US prices subscriptions per organization. | `05-195`, [Xero US](https://www.xero.com/us/accounting-software/multi-entity/) |
| Xero US | Aggregation | Xero identifies Syft for combining organisations. | `05-196`, [Xero US](https://www.xero.com/us/accounting-software/multi-entity/) |
| Syft | Reporting | The listing advertises unlimited entities and elimination support. | `05-197`, [Syft listing](https://apps.xero.com/uk/app/syft) |
| QuickBooks Online | Subscriptions | Each additional QuickBooks Online company requires its own paid subscription. | `05-198`, [Intuit](https://quickbooks.intuit.com/learn-support/en-ie/help-article/account-management/create-add-another-company-file-quickbooks-online/L1WEnRQs1_IE_en_IE) |
| QuickBooks Online | Access | Users need invitations by company. Bank connections are specific to the file. | `05-199`, `05-200`, [Intuit](https://quickbooks.intuit.com/learn-support/en-ie/help-article/account-management/create-add-another-company-file-quickbooks-online/L1WEnRQs1_IE_en_IE) |
| QuickBooks Desktop Enterprise | Combined reports | The training manual lists seven. Intuit’s current Desktop Enterprise help lists six built-in combined reports and opens the result in Excel. | `05-201`, [Intuit](https://quickbooks.intuit.com/oidam/intuit/sbseg/en_us/quickbooks-desktop/web/content/Mastering-QuickBooks-Desktop-Level-2-Manual.pdf) |
| QuickBooks Online Advanced US | Spreadsheet reporting | Spreadsheet Sync supports consolidated reports in spreadsheets. | `05-248`, [Intuit](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-users/add-company-data-spreadsheet-sync/L7qIhR1Zi_US_en_US) |
| QuickBooks Online Advanced US | Access | Intuit lists administrators and standard all-access users for Spreadsheet Sync. Qualifying accountants have client-file admin access. | `05-249`, [Intuit](https://quickbooks.intuit.com/learn-support/en-us/help-article/manage-users/add-company-data-spreadsheet-sync/L7qIhR1Zi_US_en_US) |
| QuickBooks Online Advanced US | Smart Reporting | Intuit’s Smart Reporting powered by Fathom help links to multi-company group consolidation. | `05-250`, [Intuit](https://quickbooks.intuit.com/learn-support/en-us/help-article/run-reports/help-smart-reporting-powered-fathom/L95rv70GT_US_en_US) |

</details>

## Validation of this page

The counts cover the whole topic ledger. A machine match checks the quoted words. The independent audit also checked the scope of the claim. A failed fetch can therefore have an audit finding. Links point to the original ledger URLs even where the auditor used another source.

| Machine check | Claims |
| --- | ---: |
| Total claims | 253 |
| Exact | 145 |
| Near | 0 |
| Machine-confirmed exact or near | 145 |
| Fetch failed | 105 |
| Not found | 3 |

| Independent audit | Claims |
| --- | ---: |
| Audited | 133 |
| Confirmed | 16 |
| Confirmed on an alternative source | 12 |
| Claim overstated | 105 |
| Wrong | 0 |
| Outdated | 0 |
| Quote missing | 0 |
| Unreachable | 0 |

## Corrections applied

No item was classified as wrong or outdated. The page uses the narrower findings for overstated claims.

| Claim ID | What was wrong | Corrected statement |
| --- | --- | --- |
| None | No wrong or outdated verdicts | No replacement required |

## Not verified, excluded

No claim IDs received a quote missing or unreachable verdict. The ledger contains no low-confidence claims. Unresolved questions in the notes are outside the rules above.

## What this does not establish

- Section 128 evidence does not supply a statutory branch audit procedure. (`05-001`, `05-003`, `05-004`, [Companies Act](https://www.indiacode.nic.in/bitstream/123456789/2114/5/A2013-18.pdf?v=20260616044204))
- The registration and valuation evidence does not settle every place-of-supply question, special valuation or current GST rate. (`05-064`, `05-066`, [Central GST Act](https://upload.indiacode.nic.in/view-casepdf?id=AC_CEN_2_2_00042_201712_1517807328102&type=act)) (`05-120`, `05-121`, `05-122`, [GST rules](https://www.gstcouncil.gov.in/sites/default/files/2024-04/01062021-cgst-rules-2017-part-a-rules.pdf))
- The cited company amendments do not give all company-class exemptions or the complete rule 15 table. (`05-221`, `05-222`, [GSR 857(E)](https://indiacode.gov.in/server/api/core/bitstreams/44e3602f-f3e2-4551-b407-f20b70b7fa0b/content))
- A listing test or ownership percentage alone cannot establish consolidation relief. (`05-204`, `05-205`, `05-206`, [Rule 6](https://www.mca.gov.in/Ministry/pdf/CompaniesAccountsAmendmentRules_28072016.pdf)) (`05-029`, `05-030`, `05-031`, `05-032`, [Ind AS 110](https://www.mca.gov.in/Ministry/pdf/IndAS110_2020_10112020.pdf))
- The franchise examples establish particular arrangements. They cannot determine universal royalty percentages, minimum guarantees, asset ownership or the tax due under another agreement. (`05-107`, `05-108`, [Brand Concepts](https://www.sebi.gov.in/sebi_data/attachdocs/jan-2018/1514875827536.pdf)) (`05-216`, `05-217`, [Credo Brands](https://www.sebi.gov.in/sebi_data/attachdocs/dec-2023/1702530365688.pdf)) (`05-114`, `05-117`, [Ind AS 115](https://www.mca.gov.in/Ministry/pdf/INDAsEngRule2018_29032018.pdf))
- The organisation patterns are design examples. Product documentation and individual filings cannot establish how common each pattern is or guarantee feature parity across editions. (`05-151`, [SAP training](https://help.sap.com/doc/download_multimedia_ebooks_businessone91_multiplebranches_story_html/9.1/en-US/story_content/external_files/B1_91_Multi_Branch.pdf)) (`05-187`, [BUSY Enterprise](https://busy.in/enterprise/)) (`05-110`, [Credo Brands](https://www.sebi.gov.in/sebi_data/attachdocs/dec-2023/1702530365688.pdf))
