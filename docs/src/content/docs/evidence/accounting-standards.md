---
title: "Accounting frameworks and practice"
description: "Choose a reporting framework and trace how entity form, agreements and accounting standards affect balances, vouchers and financial statements."
sidebar:
  order: 9
---

This page connects the choice of books to the amounts and dates an accountant needs at close. It uses the claims recorded by 26 December 2026, machine checks of quotations and an independent review of failed checks and a sample. The suggested controls explain how to use that evidence.

## Key findings

- A company keeps accrual, double-entry books. (`04-001`, [Companies Act](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content)) A limited liability partnership (LLP) may use cash or accrual, with double entry in either case. (`04-013`, [LLP Act](https://indiacode.gov.in/server/api/core/bitstreams/4c276fd9-58d3-4f10-9ba1-760d41f74b43/content))
- The Income-tax Act 2025 has a separate method test for business or professional profits and income from other sources. (`04-123`, `04-124`, [Income-tax Act](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf))
- The corporate roadmap for Indian Accounting Standards (Ind AS) uses net worth, listing and group relationships. (`04-251`, `04-252`, `04-253`, `04-256`, [Ministry announcement](https://www.pib.gov.in/newsite/PrintRelease.aspx?lang=2&reg=48&relid=114300)) The relief tests for Accounting Standards (AS) use turnover and borrowings. (`04-242`, `04-243`, `04-244`, [Standards appendix](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=103))
- For periods starting from 1 April 2026, the Institute of Chartered Accountants of India (ICAI) guidance applies to all entities within the announcement’s scope. (`04-019`, [ICAI announcement](https://www.icai.org/post/23950)) Check for a specifically prescribed format first. (`04-201`, [ICAI guidance](https://resource.cdn.icai.org/75516asb61093-a.pdf))
- Keep a partner’s contributions, withdrawals, remuneration, interest and share of the result separately identifiable. (`04-151`, `04-152`, `04-153`, `04-154`, `04-298`, `04-299`, [Owner reconciliation](https://resource.cdn.icai.org/75516asb61093-a.pdf))
- Under Ind AS 115 a customer payment can create a contract liability before revenue arises. An unconditional right to consideration is a receivable. (`04-108`, `04-113`, `04-114`, [Ind AS 115](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=15))
- Under AS 10 and Ind AS 16, depreciation starts when the asset is available for use. (`04-063`, [AS 10](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=111)) (`04-092`, [Ind AS 16](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=23))
- A post-supply discount under the revised goods and services tax (GST) rule needs both a supplier credit note and reversal of the attributable credit. (`04-259`, `04-260`, [Central GST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content))
- Ind AS 118 applies to annual periods starting from 1 April 2027. Retain comparative data for retrospective presentation subject to the specified relief. (`04-045`, `04-046`, `04-047`, [Gazette](https://egazette.gov.in/WriteReadData/2026/278961.pdf))
- TallyPrime starts with two ledgers and 28 groups. (`04-158`, `04-159`, `04-160`, [TallyPrime help](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/)) Odoo 20 has separate India base and Schedule III templates. (`04-339`, [Odoo base](https://raw.githubusercontent.com/odoo/odoo/20.0/addons/l10n_in/data/template/account.account-in.csv)) (`04-340`, [Odoo Schedule III](https://raw.githubusercontent.com/odoo/odoo/20.0/addons/l10n_in/data/template/account.account-in_sch3.csv))

## Choosing the books

### Start with the entity

| Book owner | Suggested starting point | What needs a separate decision | Evidence |
| --- | --- | --- | --- |
| Private or public company | Use company books and distinguish share premium. | Check cash flow statement eligibility separately, including for a One Person Company (OPC). | `04-001`, `04-004`, `04-007`, [Companies Act](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Section 8 company | Track use of profit against the company’s objects. | Check the restriction on member dividends. | `04-005`, `04-006`, [Companies Act](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Sole proprietor | Reconcile one owner’s capital and current movements. | Separate introductions from withdrawals. | `04-149`, `04-151`, `04-152`, `04-153`, [ICAI guidance](https://resource.cdn.icai.org/75516asb61093-a.pdf) |
| Hindu undivided family (HUF) | Select the family’s own reporting record. | Check any specifically prescribed format. | `04-150`, `04-201`, [ICAI guidance](https://resource.cdn.icai.org/75516asb61093-a.pdf) |
| Partnership | Maintain a reconciliation for each partner. | Separate remuneration and capital interest from profit shares. | `04-151`, `04-154`, `04-204`, `04-205`, [ICAI guidance](https://resource.cdn.icai.org/75516asb61093-a.pdf) |
| LLP | Use the partner contribution and current account note. | Compare agreed and recorded contributions and identify capital interest. | `04-206`, `04-207`, `04-208`, [LLP guidance](https://resource.cdn.icai.org/75517asb61093-b.pdf) |
| Trust or society | Start with the governing format and then check non-corporate guidance. | Confirm the entity falls within scope. | `04-201`, `04-202`, `04-203`, [ICAI guidance](https://resource.cdn.icai.org/75516asb61093-a.pdf) |
| Multi-state co-operative | Keep separate profit allocations for the statutory funds. | Identify the applicable version of the allocation rules. | `04-020`, `04-021`, `04-022`, [Ministry compilation](https://www.cooperation.gov.in/sites/default/files/2022-11/Multi-State-Cooperatives-Societies-Act-2022.pdf) |
| Foreign company | Identify the Indian books and financial statement obligations. | Check exceptions before fixing the reporting scope. | `04-209`, `04-210`, [Companies Act](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |

### Authority for the accounting method

| Decision | Rule | What to record | Evidence |
| --- | --- | --- | --- |
| Company, §128(1) | Use accrual and double entry. | Set the basis at company level. | `04-001`, [Companies Act](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Branch, §128(2) | Local books may be kept with periodic summaries to the company. | Link the local period to the company return. | `04-002`, [Companies Act](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Retention, §128(5) | The general baseline is eight financial years, subject to the section’s exceptions. | Check exceptions before removing history. | `04-003`, [Companies Act](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Cash flow statement, §2(40) | The omission option includes an OPC, a small company and a dormant company. | Store the reporting choice separately from the basis of accounting. | `04-004`, [Companies Act](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| LLP, §34 | Choose cash or accrual and use double entry. | Retain the method used for each period. | `04-013`, [LLP Act](https://indiacode.gov.in/server/api/core/bitstreams/4c276fd9-58d3-4f10-9ba1-760d41f74b43/content) |
| LLP, §34(2) | Prepare the Statement of Account and Solvency within six months of the financial year end. | Track preparation separately from filing. | `04-014`, [LLP Act](https://indiacode.gov.in/server/api/core/bitstreams/4c276fd9-58d3-4f10-9ba1-760d41f74b43/content) |
| Accrual | AS 1 accrual recognises revenues and costs as earned or incurred, independently of cash receipt or payment. | Keep performance and settlement dates. | `04-300`, [AS 1](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=104) |
| Commencement | Section 1(3) generally brings the Income-tax Act 2025 into force on 1 April 2026 except where otherwise provided. | Identify the tax period before applying the method. | `04-122`, [Income-tax Act](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf) |
| Tax computation | Section 276(1) generally uses the regularly employed cash or mercantile method for business or professional profits and income from other sources, subject to subsection (2). | Record the regular method for the relevant income. | `04-123`, [Income-tax Act](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf) |
| Standards for computation | Section 276(2) permits the Central Government to notify income computation and disclosure standards. | Keep the applicable tax adjustments separate from book entries. | `04-124`, [Income-tax Act](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf) |

A cash flow statement exemption concerns the statements a company presents. The company’s accrual obligation still applies. (`04-001`, `04-004`, [Companies Act](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content))

### Corporate framework and reporting division

Use the Ministry of Corporate Affairs announcement as a screening tool. Confirm the applicable rules and any sector exception before relying on an old phase date. (`04-251`, `04-252`, `04-253`, `04-254`, `04-255`, `04-256`, [Corporate roadmap](https://www.pib.gov.in/newsite/PrintRelease.aspx?lang=2&reg=48&relid=114300))

| Screen | Cases in the announcement | Evidence |
| --- | --- | --- |
| 1 April 2016 | The first mandatory phase included net worth of ₹500 crore or more. | `04-251`, [Corporate roadmap](https://www.pib.gov.in/newsite/PrintRelease.aspx?lang=2&reg=48&relid=114300) |
| 1 April 2017, unlisted | The next phase included otherwise uncovered unlisted companies with net worth of ₹250 crore or more but below ₹500 crore. | `04-252`, [Corporate roadmap](https://www.pib.gov.in/newsite/PrintRelease.aspx?lang=2&reg=48&relid=114300) |
| 1 April 2017, listing | The phase also included listed companies and companies in the process of listing below ₹500 crore net worth, subject to exceptions. | `04-256`, [Corporate roadmap](https://www.pib.gov.in/newsite/PrintRelease.aspx?lang=2&reg=48&relid=114300) |
| Group | Check holding companies, subsidiaries, joint ventures and associates. | `04-253`, [Corporate roadmap](https://www.pib.gov.in/newsite/PrintRelease.aspx?lang=2&reg=48&relid=114300) |
| Exchange | Check the carve-out for small and medium enterprise (SME) exchange listings. | `04-254`, [Corporate roadmap](https://www.pib.gov.in/newsite/PrintRelease.aspx?lang=2&reg=48&relid=114300) |
| Previous choice | An election carries through to subsequent financial statements. | `04-255`, [Corporate roadmap](https://www.pib.gov.in/newsite/PrintRelease.aspx?lang=2&reg=48&relid=114300) |

| Reporting basis | Company statement mapping | Evidence |
| --- | --- | --- |
| AS | Division I refers to the AS rules. | `04-292`, [Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Ind AS | Division II refers to the Ind AS rules. | `04-291`, [Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |

### Relief within AS

The small and medium-sized company (SMC) test and the non-company micro, small and medium enterprise (MSME) test need separate assessments. Keep the evidence for each period and each relief. (`04-240`, `04-242`, `04-243`, `04-244`, `04-245`, `04-246`, `04-247`, [ICAI appendix](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=103))

| Test | Eligibility condition | Evidence |
| --- | --- | --- |
| Securities | Check both listing and listing in progress for equity or debt securities. | `04-240`, [ICAI appendix](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=103) |
| Business type | Exclude a bank, financial institution or insurance company. | `04-241`, [ICAI appendix](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=103) |
| Turnover for both tests | The preceding year’s turnover excluding other income must not exceed ₹250 crore. | `04-242`, [ICAI appendix](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=103) |
| Company borrowings | Peak borrowings including public deposits in the preceding year must not exceed ₹50 crore. | `04-243`, [ICAI appendix](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=103) |
| Non-company borrowings | For the non-company MSME classification test, borrowings must not exceed ₹50 crore at any time during the immediately preceding accounting year. Other eligibility criteria also apply. | `04-244`, [ICAI appendix](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=103) |
| Company relationship | Check holding and subsidiary links to a non-SMC. | `04-245`, [ICAI appendix](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=103) |
| Non-company relationship | Check links to a non-MSME. | `04-246`, [ICAI appendix](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=103) |
| New non-company entrant | An entity entering from outside the MSME category needs two consecutive years before relief. | `04-247`, [ICAI appendix](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=103) |
| AS 22 | The non-company MSME relief retains current tax requirements. | `04-248`, [ICAI appendix](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=103) |
| AS 18 and AS 28 | Additional non-company relief has sublimits of ₹50 crore turnover and ₹10 crore borrowings, with a group condition. | `04-249`, `04-250`, [ICAI appendix](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=103) |

### Non-corporate and LLP formats

| Period or scope | Application | Evidence |
| --- | --- | --- |
| History | ICAI initially set April 2024 commencement, allowed voluntary application for 2024–25 and then introduced phased applicability from April 2025 and April 2026. | `04-199`, [ICAI guidance](https://resource.cdn.icai.org/75516asb61093-a.pdf) |
| 2024–25 | Use was voluntary for this period. | `04-200`, [ICAI announcement](https://www.icai.org/post/asb-announ-190925) |
| From 1 April 2025 | Phase I covers entities within scope with turnover exceeding ₹5 crore. Exactly ₹5 crore does not exceed the threshold. | `04-018`, [ICAI phases](https://www.icai.org/post/23950) |
| From 1 April 2026 | Phase II covers all entities within the announcement’s scope for periods beginning from this date. | `04-019`, [ICAI phases](https://www.icai.org/post/23950) |
| Specific authority | Check whether a prescribed format or accounting principle takes priority. | `04-201`, [Non-corporate guidance](https://resource.cdn.icai.org/75516asb61093-a.pdf) |
| Owner or family | The guidance lists sole proprietorships and HUFs. | `04-149`, `04-150`, [Non-corporate guidance](https://resource.cdn.icai.org/75516asb61093-a.pdf) |
| Other bodies | Societies and public and private trusts appear subject to the scope conditions. | `04-202`, `04-203`, [Non-corporate guidance](https://resource.cdn.icai.org/75516asb61093-a.pdf) |
| LLP | Use the agreed contribution and partner-level contribution and current account note. | `04-206`, `04-207`, [LLP guidance](https://resource.cdn.icai.org/75517asb61093-b.pdf) |

## Capital, funds and distributions

### Owners and partnerships

A proprietor’s statement can reconcile one owner. For a partnership, retain the same movements by partner, whether capital fluctuates or current movements sit in a separate account. These are suggested ledger arrangements for the disclosures below. (`04-149`, `04-151`, `04-152`, `04-153`, `04-154`, `04-298`, `04-299`, [ICAI guidance](https://resource.cdn.icai.org/75516asb61093-a.pdf))

| Movement | How to reconcile the owner note | Evidence |
| --- | --- | --- |
| Balance | Distinguish capital from the current account. | `04-151`, [Owner note](https://resource.cdn.icai.org/75516asb61093-a.pdf) |
| Contributions | Show introductions separately. | `04-152`, [Owner note](https://resource.cdn.icai.org/75516asb61093-a.pdf) |
| Withdrawals | Show amounts drawn by the owner. | `04-153`, [Owner note](https://resource.cdn.icai.org/75516asb61093-a.pdf) |
| Remuneration | Keep remuneration identifiable in the reconciliation. | `04-298`, [Owner note](https://resource.cdn.icai.org/75516asb61093-a.pdf) |
| Interest | Keep interest identifiable in the reconciliation. | `04-299`, [Owner note](https://resource.cdn.icai.org/75516asb61093-a.pdf) |
| Profit or loss | Report the share as both a percentage and an amount. | `04-154`, [Owner note](https://resource.cdn.icai.org/75516asb61093-a.pdf) |
| Remuneration expense | Deduct partner remuneration before arriving at profit before tax in the non-corporate statement. | `04-204`, [Non-corporate statements](https://resource.cdn.icai.org/75516asb61093-a.pdf) |
| Finance cost | Identify interest on partner or member capital. | `04-205`, [Non-corporate statements](https://resource.cdn.icai.org/75516asb61093-a.pdf) |

For a closing check, start with opening capital and current balances. Add contributions, remuneration, interest and the signed share of the result, then deduct drawings. Compare the result with the two closing balances together. (`04-151`, `04-152`, `04-153`, `04-154`, `04-298`, `04-299`, [Owner note](https://resource.cdn.icai.org/75516asb61093-a.pdf))

### Agreement defaults

| Entity and provision | Default or priority | Evidence |
| --- | --- | --- |
| Firm, §13 | The partners’ contract takes priority over the defaults. | `04-008`, [Partnership Act](https://indiacode.gov.in/server/api/core/bitstreams/76667c36-1a13-44b2-8fd3-c0166fb30105/content) |
| §13(a) | No remuneration for participating in the business. | `04-009`, [Partnership Act](https://indiacode.gov.in/server/api/core/bitstreams/76667c36-1a13-44b2-8fd3-c0166fb30105/content) |
| §13(b) | Equal shares of profits and losses. | `04-010`, [Partnership Act](https://indiacode.gov.in/server/api/core/bitstreams/76667c36-1a13-44b2-8fd3-c0166fb30105/content) |
| §13(c) | Where interest on capital is due, it is payable only from profits by default. | `04-011`, [Partnership Act](https://indiacode.gov.in/server/api/core/bitstreams/76667c36-1a13-44b2-8fd3-c0166fb30105/content) |
| §13(d) | Qualifying business payments or advances beyond agreed capital carry 6% per annum by default. | `04-012`, [Partnership Act](https://indiacode.gov.in/server/api/core/bitstreams/76667c36-1a13-44b2-8fd3-c0166fb30105/content) |
| LLP agreement | Under LLP Act §23(4) the First Schedule governs mutual rights and duties for matters the agreement leaves uncovered. | `04-015`, [LLP Act](https://indiacode.gov.in/server/api/core/bitstreams/4c276fd9-58d3-4f10-9ba1-760d41f74b43/content) |
| First Schedule, item 2 | The default is equal participation in capital and profits. | `04-016`, [LLP Act](https://indiacode.gov.in/server/api/core/bitstreams/4c276fd9-58d3-4f10-9ba1-760d41f74b43/content) |
| First Schedule, item 6 | No default remuneration for acting in management or the business. | `04-017`, [LLP Act](https://indiacode.gov.in/server/api/core/bitstreams/4c276fd9-58d3-4f10-9ba1-760d41f74b43/content) |
| Agreed amount | Disclose the agreed contribution. | `04-206`, [LLP guidance](https://resource.cdn.icai.org/75517asb61093-b.pdf) |
| Balances | Separate contribution and current account for each partner. | `04-207`, [LLP guidance](https://resource.cdn.icai.org/75517asb61093-b.pdf) |
| Finance cost | Identify interest on capital. | `04-208`, [LLP guidance](https://resource.cdn.icai.org/75517asb61093-b.pdf) |

### Companies and distributions

| Account or restriction | Treatment | Evidence |
| --- | --- | --- |
| Pending allotment | Show share application money pending allotment separately in Division I. | `04-025`, [Companies Act](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Issue premium | Section 52(1) routes premium to the securities premium account. | `04-007`, [Companies Act](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Reserves | Division I distinguishes reserves within shareholders’ funds and includes an options account in reserves. | `04-222`, `04-026`, [Companies Act](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Retained earnings | Division II presents retained earnings within other equity. | `04-042`, [Companies Act](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Equity movements | Division II calls for a statement of changes in equity. | `04-041`, [Companies Act](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Dividend funding | Section 123(4) requires a separate scheduled bank deposit within five days of declaration, including for interim dividends. | `04-211`, [Companies Act](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Section 8 | The objects test includes applying profits to the objects and an intention to prohibit dividends to members. | `04-005`, `04-006`, [Companies Act](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Declaration after period end | A dividend declared after the period does not create a liability at the reporting date. | `04-089`, [Ind AS 10](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=21) |

### Trusts, societies and co-operatives

For a trust or society, first identify the prescribed format. (`04-201`, `04-202`, `04-203`, [ICAI scope](https://resource.cdn.icai.org/75516asb61093-a.pdf)) Where the format permits, keep capital and each special purpose fund separate. Reconcile cash receipts and payments to income and expenditure by identifying outstanding items. (`04-155`, `04-156`, `04-157`, [ICAI illustration](https://live.icai.org/bos/vcc/pdf/9_Financial_Statements_of_Not_For_Profit_Organisations.pdf))

| View | What it shows | Evidence |
| --- | --- | --- |
| Receipts and payments | A classified cash summary. | `04-155`, [ICAI illustration](https://live.icai.org/bos/vcc/pdf/9_Financial_Statements_of_Not_For_Profit_Organisations.pdf) |
| Income and expenditure | An account adjusted for outstanding amounts. | `04-156`, [ICAI illustration](https://live.icai.org/bos/vcc/pdf/9_Financial_Statements_of_Not_For_Profit_Organisations.pdf) |
| Capital and special purpose funds | The illustration keeps these funds separate. | `04-157`, [ICAI illustration](https://live.icai.org/bos/vcc/pdf/9_Financial_Statements_of_Not_For_Profit_Organisations.pdf) |

For a multi-state co-operative, separate the reserve calculations from the education credit. Keep the statutory version with the calculation. (`04-020`, `04-021`, `04-022`, [Ministry compilation](https://www.cooperation.gov.in/sites/default/files/2022-11/Multi-State-Cooperatives-Societies-Act-2022.pdf)) (`04-283`, `04-284`, `04-285`, `04-286`, [Amendment](https://www.cooperation.gov.in/sites/default/files/2023-11/MSCS_Amendment_Act_2023.pdf))

| Provision | Basis in the cited text | Evidence |
| --- | --- | --- |
| §63(1)(a) | At least 25% of net profits to reserve. | `04-020`, [Ministry compilation](https://www.cooperation.gov.in/sites/default/files/2022-11/Multi-State-Cooperatives-Societies-Act-2022.pdf) |
| §63(1)(b) | 1% for co-operative education. | `04-021`, [Ministry compilation](https://www.cooperation.gov.in/sites/default/files/2022-11/Multi-State-Cooperatives-Societies-Act-2022.pdf) |
| §63(1)(c) | At least 10% to reserve for unforeseen losses. | `04-022`, [Ministry compilation](https://www.cooperation.gov.in/sites/default/files/2022-11/Multi-State-Cooperatives-Societies-Act-2022.pdf) |
| Amendment §23 | The replacement for §63(1)(b) describes an annual 1% of net profit and central maintenance of the education fund. | `04-283`, `04-284`, [Amending text](https://www.cooperation.gov.in/sites/default/files/2023-11/MSCS_Amendment_Act_2023.pdf) |
| §63A scope | The annual fund provision addresses multi-state co-operatives profitable for the preceding three financial years. | `04-285`, [Amending text](https://www.cooperation.gov.in/sites/default/files/2023-11/MSCS_Amendment_Act_2023.pdf) |
| §63A amount | For covered multi-State co-operative societies profitable for the preceding three financial years, §63A uses the lesser of ₹1 crore and 1% of net profits. | `04-286`, [Amending text](https://www.cooperation.gov.in/sites/default/files/2023-11/MSCS_Amendment_Act_2023.pdf) |

Treat the replacement as a separate version of the education rule. The cited texts alone do not settle commencement for a particular society. (`04-021`, [Ministry compilation](https://www.cooperation.gov.in/sites/default/files/2022-11/Multi-State-Cooperatives-Societies-Act-2022.pdf)) (`04-283`, `04-284`, [Amendment](https://www.cooperation.gov.in/sites/default/files/2023-11/MSCS_Amendment_Act_2023.pdf))

### Foreign companies and offices

| Profile | Book or reporting boundary | Evidence |
| --- | --- | --- |
| Foreign company, §381 | A balance sheet and profit and loss account are required subject to exceptions. | `04-209`, [Companies Act](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| India books, §384(3) | Section 128 applies to the specified books kept at the principal Indian business location. | `04-210`, [Companies Act](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Branch office | Software development in India appears among activities subject to permission conditions. | `04-024`, [Reserve Bank direction](https://www.rbi.org.in/scriptS/BS_ViewMasDirections.aspx?id=10404) |
| Liaison office | The Reserve Bank of India lists a communication role. | `04-287`, [Reserve Bank direction](https://www.rbi.org.in/scriptS/BS_ViewMasDirections.aspx?id=10404) |
| Multiple offices | The direction describes a combined annual activity certificate for multiple branch or liaison offices. | `04-288`, [Reserve Bank direction](https://www.rbi.org.in/scriptS/BS_ViewMasDirections.aspx?id=10404) |
| Indian income | Direction B.1 bars liaison office income in India. | `04-023`, [Liaison direction](https://www.rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=10195) |

## Company statement layouts

### Balance sheet mapping

| Area | Fields to preserve | Evidence |
| --- | --- | --- |
| Current classification | Realisation within 12 months after reporting is one test. | `04-032`, [Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Operating cycle | Use 12 months if the cycle cannot be identified. | `04-033`, [Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Division I debt | Identify long-term debt. | `04-223`, [Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Division I advances | Identify short-term loans and advances. | `04-027`, [Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Division I supplier status | Distinguish dues to micro and small suppliers within trade payables. | `04-028`, [Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Inventory | Map inventories to current assets. | `04-224`, [Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Fixed assets | Keep capital work in progress visible alongside property, plant and equipment (PPE). | `04-225`, [Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Division II financial assets | Preserve the financial asset classification. | `04-037`, [Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Division II property | Identify investment property separately. | `04-038`, [Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Division II tax | Identify net current tax assets. | `04-039`, [Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Division II leases | Identify lease liabilities. | `04-040`, [Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |

### Performance and equity

| Statement line | Presentation | Evidence |
| --- | --- | --- |
| Division I materials and trading | Keep materials consumed and purchases of trading stock separate. | `04-034`, `04-035`, [Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Inventory changes | Distinguish changes in inventory from purchases. | `04-219`, [Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Staff | Show employee benefits separately. | `04-226`, [Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Financing | Identify finance costs. | `04-036`, [Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Division II asset costs | Identify depreciation and amortisation expense. | `04-227`, [Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Discontinued operations | Separate the associated taxes in Division II. | `04-389`, [Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Other comprehensive income (OCI) | In Division II split items that may be reclassified from those that may not. | `04-043`, `04-390`, [Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Total | Show total comprehensive income in Division II. | `04-391`, [Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Continuing operations | Show basic and diluted earnings per share in Division II. | `04-392`, [Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |

### Ageing, comparatives and rounding

| Input | How it affects the statement or note | Evidence |
| --- | --- | --- |
| Trade receivable age | The first band is under six months. | `04-029`, `04-217`, [Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Trade payable age | Division II has a separate ageing schedule. Preserve disputed status. | `04-030`, `04-218`, [Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Missing due date | Age from the transaction date. | `04-215`, [Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Billing status | Show unbilled dues separately. | `04-216`, [Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Project history | Age capital work in progress. | `04-031`, [Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Prior period | Comparatives normally cover the preceding period. | `04-220`, [Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| References | Link statement items to the relevant notes. | `04-221`, [Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Division I rounding | Use total income as the basis. | `04-212`, [Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| Lower band | Below ₹100 crore total income, Schedule III allows rounding to hundreds, thousands, lakhs or millions, or decimals thereof. | `04-213`, [Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |
| ₹100 crore and above | Display choices include lakhs, millions and crores. | `04-214`, [Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content) |

The company text used here is consolidated on 1 September 2026. (`04-295`, [Companies Act](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content)) A separate older copy uses turnover. (`04-296`, [Earlier Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/136f58e9-1215-4416-83e8-55ad6eb7e8f7/content)) Retain the reporting version when reproducing a prior statement. (`04-212`, [Schedule III](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content))

### Presentation from 2027

| Change | Reporting consequence | Evidence |
| --- | --- | --- |
| Notification | G.S.R. 1068(E) dated 16 December 2026 names Ind AS 118, Presentation and Disclosure in Financial Statements. | `04-044`, `04-293`, [Gazette](https://egazette.gov.in/WriteReadData/2026/278961.pdf) |
| Commencement | The Second Amendment Rules commence on 1 April 2027. | `04-045`, [Gazette](https://egazette.gov.in/WriteReadData/2026/278961.pdf) |
| C1 | Apply to annual periods beginning on or after 1 April 2027. | `04-046`, [Gazette](https://egazette.gov.in/WriteReadData/2026/278961.pdf) |
| C2 | Apply retrospectively under Ind AS 8 with the specified relief. | `04-047`, [Gazette](https://egazette.gov.in/WriteReadData/2026/278961.pdf) |
| Paragraph 47 | Use five profit or loss categories, operating, investing, financing, income taxes and discontinued operations. | `04-048`, `04-294`, [Gazette](https://egazette.gov.in/WriteReadData/2026/278961.pdf) |
| Paragraph 69 | Include operating profit or loss. | `04-049`, [Gazette](https://egazette.gov.in/WriteReadData/2026/278961.pdf) |
| Paragraph 69(b) | Include profit or loss before financing and income taxes subject to paragraph 73. | `04-050`, [Gazette](https://egazette.gov.in/WriteReadData/2026/278961.pdf) |

## Revenue and customer balances

### Sales, services and agency under AS 9

| Decision | Recognition test | Evidence |
| --- | --- | --- |
| Goods | Check the transfer of significant ownership risks and rewards. | `04-058`, [AS 9](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=110) |
| Collection | Consider the expectation of ultimate collection. | `04-301`, [AS 9](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=110) |
| Services | Recognition generally follows performance. | `04-060`, [AS 9](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=110) |
| Service method | AS 9 permits proportionate completion or completed service contract recognition as appropriate to the service transaction. | `04-085`, [AS 9](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=110) |
| Agency | Recognise the commission as revenue. | `04-059`, [AS 9](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=110) |

### Construction under AS 7

| Condition | Treatment | Evidence |
| --- | --- | --- |
| Reliable outcome | Use stage of completion. | `04-055`, [AS 7](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=109) |
| Billing evidence | Progress payments and advances can differ from work performed. | `04-372`, [AS 7](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=109) |
| Retentions | AS 7 retentions are progress billings withheld pending contract conditions or rectification of defects. | `04-057`, [AS 7](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=109) |
| Unreliable outcome, paragraph 31 | Limit revenue to costs whose recovery is probable. | `04-373`, [AS 7](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=109) |
| Costs in that case | Expense contract costs as incurred. | `04-374`, [AS 7](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=109) |
| Expected loss | Recognise the expected construction loss as expense immediately. | `04-056`, [AS 7](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=109) |

### Performance obligations under Ind AS 115

| Step | Test or treatment | Evidence |
| --- | --- | --- |
| Identify transfer | Recognise revenue as the promised transfer satisfies a performance obligation. | `04-108`, [Ind AS 115](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=15) |
| Allocate consideration | Generally use relative standalone selling prices. | `04-109`, [Ind AS 115](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=15) |
| Assess agency | An agent recognises the expected fee or commission for arranging supply. | `04-115`, [Ind AS 115](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=15) |
| Test timing | Over-time recognition requires one of the paragraph 35 tests. | `04-303`, [Ind AS 115](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=15) |
| Paragraph 35(a) | Does the customer simultaneously receive and consume the benefits? | `04-110`, [Ind AS 115](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=15) |
| Paragraph 35(b) | Does the customer control the asset being created or enhanced? | `04-111`, [Ind AS 115](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=15) |
| Paragraph 35(c) | Check both lack of alternative use and an enforceable right to payment. | `04-112`, [Ind AS 115](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=15) |
| Over time | Remeasure progress at reporting dates. | `04-236`, [Ind AS 115](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=15) |
| Paragraph 38 | If the over-time test fails, assess performance at a point in time. | `04-382`, [Ind AS 115](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=15) |
| Contract balances | Distinguish a contract asset from a contract liability. | `04-302`, [Ind AS 115](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=15) |
| Before transfer | Under Ind AS 115, if payment or an unconditional right precedes transfer, present a contract liability at payment or when due, whichever is earlier. | `04-113`, [Ind AS 115](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=15) |
| Receivable | Present an unconditional right to consideration as a receivable. | `04-114`, [Ind AS 115](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=15) |

A useful reconciliation starts with each obligation, its allocated price and progress. Then compare the dates of transfer, payment and unconditional entitlement. This allows an advance, a receivable and earned revenue to be reviewed separately. (`04-108`, `04-109`, `04-113`, `04-114`, `04-236`, [Ind AS 115](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=15))

### Credit losses and interest

| Item | Measurement | Evidence |
| --- | --- | --- |
| Paragraph 5.5.15 | Measure lifetime expected credit losses for specified receivables, including Ind AS 115 trade receivables without significant financing. | `04-106`, `04-381`, [Ind AS 109](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=9) |
| Paragraph 5.4.1 | Use effective interest for interest revenue on applicable assets, subject to exceptions. | `04-107`, [Ind AS 109](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=9) |

## Valuation and long-lived assets

### Inventory values received from operations

| Basis | Accounting treatment | Evidence |
| --- | --- | --- |
| AS 2, paragraph 5 | Use the lower of cost and net realisable value (NRV). | `04-052`, [AS 2](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=105) |
| Conversion | Include conversion costs. | `04-231`, [AS 2](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=105) |
| Fixed production overhead | Allocate on normal capacity. | `04-053`, [AS 2](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=105) |
| Unallocated overhead | Charge to expense in the current period. | `04-378`, [AS 2](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=105) |
| Abnormal waste | Exclude from inventory cost. | `04-232`, [AS 2](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=105) |
| Selling and distribution | Exclude from inventory cost. | `04-305`, [AS 2](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=105) |
| Cost formula | Outside specific identification, use first in, first out (FIFO) or weighted average. | `04-054`, [AS 2](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=105) |
| Ind AS 2, paragraph 9 | Use the lower of cost and NRV. | `04-086`, [Ind AS 2](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=18) |
| Fixed overhead | Allocate on normal capacity. | `04-379`, [Ind AS 2](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=18) |
| Cost formula | FIFO and weighted average are options for applicable items. | `04-087`, [Ind AS 2](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=18) |
| Recovery | Review reversal of the write-down when NRV increases. | `04-088`, [Ind AS 2](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=18) |

For a valuation received from another system, keep the cost formula, capacity assumption, previous write-down and revised NRV with the amount. These fields explain why a closing adjustment changed. (`04-053`, `04-054`, [AS 2](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=105)) (`04-087`, `04-088`, `04-379`, [Ind AS 2](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=18))

### Property, plant and equipment

| Decision | Treatment | Evidence |
| --- | --- | --- |
| AS 10 recognition | Require probable benefits and reliably measured cost. | `04-370`, [AS 10](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=111) |
| Cost | Include directly attributable preparation costs. | `04-061`, [AS 10](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=111) |
| Components | Depreciate significant components separately. | `04-062`, [AS 10](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=111) |
| Paragraph 57 | Begin depreciation when available for use. | `04-063`, [AS 10](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=111) |
| Disposal | Derecognise the asset on disposal. | `04-064`, [AS 10](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=111) |
| Disposal result | Compare net proceeds with the carrying amount. | `04-289`, [AS 10](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=111) |
| Ind AS 16 recognition | Require probable benefits and reliable cost. | `04-371`, [Ind AS 16](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=23) |
| Components | Depreciate significant parts separately. | `04-093`, [Ind AS 16](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=23) |
| Start | Begin depreciation when available for use. | `04-092`, [Ind AS 16](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=23) |

### Borrowing costs

| Basis and event | Treatment | Evidence |
| --- | --- | --- |
| AS 16, qualifying cost | Capitalise directly attributable borrowing costs for a qualifying asset. | `04-070`, [AS 16](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=117) |
| Interruption | An extended interruption ordinarily suspends capitalisation. | `04-235`, [AS 16](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=117) |
| Completion | Under AS 16 cease capitalising borrowing costs when substantially all activities needed to prepare the qualifying asset for intended use or sale are complete. | `04-071`, [AS 16](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=117) |
| Ind AS 23, qualifying cost | Capitalise directly attributable qualifying borrowing costs. | `04-097`, [Ind AS 23](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=27) |
| Pause | An extended suspension of active development generally suspends capitalisation. | `04-098`, [Ind AS 23](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=27) |

### Research and development

Keep a dated assessment of the transition to development. The recognition evidence covers several conditions beyond technical feasibility. (`04-078`, `04-079`, `04-393`, `04-394`, `04-395`, `04-396`, `04-397`, [AS 26](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=127)) (`04-102`, `04-103`, `04-398`, `04-399`, `04-400`, `04-401`, `04-402`, [Ind AS 38](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=37))

| Phase or condition | Required assessment | Evidence |
| --- | --- | --- |
| AS 26 research | Do not recognise an internally created intangible from research. | `04-078`, [AS 26](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=127) |
| Development plan | Demonstrate technical feasibility and intention to complete. | `04-079`, `04-393`, [AS 26](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=127) |
| Use and benefit | Show the ability to use or sell and evidence of probable benefits. | `04-394`, `04-395`, [AS 26](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=127) |
| Delivery and cost | Show adequate resources and reliably measurable attributable expenditure. | `04-396`, `04-397`, [AS 26](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=127) |
| Ind AS 38 research | Do not recognise an intangible from research. | `04-102`, [Ind AS 38](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=37) |
| Development plan | Check feasibility and intention to complete. | `04-103`, `04-398`, [Ind AS 38](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=37) |
| Use and benefit | Show the ability to use or sell and evidence of probable benefits. | `04-399`, `04-400`, [Ind AS 38](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=37) |
| Delivery and cost | Check resources and reliable measurement of development cost. | `04-401`, `04-402`, [Ind AS 38](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=37) |

## Leases and estimated liabilities

### Lessee accounting

| Question | Answer in the cited framework | Evidence |
| --- | --- | --- |
| AS 19 classification | A finance lease involves substantial transfer of risks and rewards. | `04-072`, [AS 19](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=120) |
| Finance lease recognition | Recognise an asset and a liability. | `04-073`, [AS 19](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=120) |
| Measurement | Where fair value exceeds the present value of minimum lease payments, use the lower present value. | `04-290`, [AS 19](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=120) |
| Operating lease | Expense generally follows a straight line over the lease term. | `04-074`, [AS 19](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=120) |
| Ind AS 116, paragraph 22 | The general model recognises a right-of-use asset and lease liability at commencement. | `04-116`, [Ind AS 116](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=16) |
| Short-term election | The lessee may elect the short-term treatment for eligible leases. | `04-306`, [Ind AS 116](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=16) |
| Short-term test | The term is at most 12 months at commencement. A purchase option prevents short-term classification. | `04-117`, `04-118`, [Ind AS 116](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=16) |
| Low-value election | Leases of eligible low-value underlying assets also qualify for an election. | `04-119`, [Ind AS 116](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=16) |
| Initial liability | Use the present value of unpaid lease payments. | `04-120`, [Ind AS 116](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=16) |
| Discount rate | Use the implicit rate if readily determinable. | `04-383`, [Ind AS 116](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=16) |
| Fallback | Otherwise use the lessee’s incremental borrowing rate. | `04-384`, [Ind AS 116](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=16) |
| Later periods | Increase the liability for interest. | `04-121`, [Ind AS 116](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=16) |

### Provisions and contingencies

| Step | Rule | Evidence |
| --- | --- | --- |
| AS 29 obligation | Identify a present obligation from a past event. | `04-080`, [AS 29](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=130) |
| Outflow | Paragraph 14 requires a probable outflow. | `04-084`, [AS 29](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=130) |
| Estimate | Recognition also requires a reliable estimate. | `04-081`, [AS 29](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=130) |
| Amount | Measure at the best estimate. | `04-082`, [AS 29](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=130) |
| Discounting | Generally do not discount, subject to specified exceptions including decommissioning and restoration. | `04-083`, `04-304`, [AS 29](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=130) |
| Contingent liability | Paragraph 26 prohibits recognition. | `04-375`, [AS 29](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=130) |
| Ind AS 37 obligation | A present obligation can be legal or constructive. | `04-099`, [Ind AS 37](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=36) |
| Paragraph 45 | Where the time value of money is material, use the present value of expected settlement spending. | `04-100`, `04-101`, [Ind AS 37](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=36) |

## Currency, grants, employees and income taxes

### Foreign currency

| Stage | Treatment | Evidence |
| --- | --- | --- |
| AS 11 initial translation | Use the transaction date for initial translation. | `04-065`, [AS 11](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=112) |
| Period end | Generally translate monetary items at the closing rate. | `04-066`, [AS 11](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=112) |
| Difference | Ordinary monetary exchange differences generally enter income or expense for the period. | `04-376`, [AS 11](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=112) |
| Ind AS 21 functional currency | Identify the currency of the primary economic environment. | `04-095`, [Ind AS 21](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=26) |
| Period end | Translate monetary balances at the closing rate. | `04-096`, [Ind AS 21](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=26) |
| Difference | Generally take monetary exchange differences to profit or loss, subject to exceptions. | `04-377`, [Ind AS 21](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=26) |

### Government grants

| Basis | Test or choice | Evidence |
| --- | --- | --- |
| AS 12 recognition | Check reasonable assurance of compliance with the conditions. | `04-067`, [AS 12](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=113) |
| Depreciable asset | Deferred income treatment is available for a related grant. | `04-068`, [AS 12](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=113) |
| Ind AS 20 recognition | Require reasonable assurance of both compliance and receipt. | `04-094`, [Ind AS 20](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=25) |

### Employee benefits and equity awards

| Item | Posting consequence | Evidence |
| --- | --- | --- |
| Short-term benefits | Measure the obligation using undiscounted benefits. | `04-069`, [AS 15](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=116) |
| AS 15, paragraph 92 | Recognise actuarial gains and losses immediately in profit or loss. | `04-233`, [AS 15](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=116) |
| Defined benefits | Under Ind AS 19, remeasurements including actuarial gains and losses go to OCI. | `04-234`, `04-307`, [Ind AS 19](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=24) |
| Equity-settled services | Recognise a corresponding increase in equity. | `04-104`, [Ind AS 102](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=2) |
| Service vesting | Recognise as the service is delivered. | `04-105`, [Ind AS 102](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=2) |
| Employee measurement | Use grant-date fair value of the equity instruments. | `04-380`, [Ind AS 102](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=2) |

### Taxes on income

| Basis | Recognition or measurement test | Evidence |
| --- | --- | --- |
| AS 22 | Compute deferred tax from timing differences. | `04-075`, [AS 22](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=123) |
| Deferred tax asset | Ordinarily require reasonable certainty of future taxable income. | `04-076`, [AS 22](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=123) |
| Loss cases | Unabsorbed depreciation or carryforward tax losses require virtual certainty supported by convincing evidence. | `04-077`, [AS 22](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=123) |
| Ind AS 12 | Compare carrying amounts with tax bases to identify temporary differences. | `04-090`, [Ind AS 12](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=22) |
| Deductible difference | A deferred tax asset generally requires probable taxable profit. | `04-091`, [Ind AS 12](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=22) |

## Partner charges and tax computation

The deed determines entitlement in the firm. Apply the income-tax limits to the recorded charges, then run the withholding test by partner. (`04-008`, [Partnership Act](https://indiacode.gov.in/server/api/core/bitstreams/76667c36-1a13-44b2-8fd3-c0166fb30105/content)) (`04-125`, `04-126`, `04-127`, `04-130`, [Income-tax Act](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf)) (`04-132`, `04-135`, [Department guidance](https://www.incometaxindia.gov.in/documents/d/guest/tds-tcs-recent-reforms-provisions-pdf))

### Deductibility under §35(e)

| Check | Rule | Evidence |
| --- | --- | --- |
| Working status | A working partner is an individual actively engaged in conducting the firm's business or profession. | `04-369`, [Income-tax Act](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf) |
| Non-working partner | Section 35(e)(i) disallows remuneration paid by a firm to a non-working partner. | `04-125`, [Income-tax Act](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf) |
| Authority | Section 35(e)(ii) tests working-partner remuneration and partner interest against deed authority for the relevant period, including earlier deed terms. | `04-126`, [Income-tax Act](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf) |
| Book profit | Under §35(e)(v) compute book profit from Chapter IV-D net profit, adding back partner remuneration deducted in computing it. | `04-368`, [Income-tax Act](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf) |
| Aggregate limit | For all working partners together, §35(e)(iii) uses the first ₹6 lakh of book profit or the loss case for its first limb. | `04-127`, [Income-tax Act](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf) |
| First calculation | The first limb uses the higher of ₹3 lakh and 90% of applicable book profit. | `04-128`, [Income-tax Act](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf) |
| Remaining book profit | Apply 60% to the remaining book profit. | `04-129`, [Income-tax Act](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf) |
| Interest | Apply the 12% simple annual ceiling to authorised partner interest after the representative-capacity adjustments in §35(e)(iv). | `04-130`, [Income-tax Act](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf) |

### Tax deducted at source (TDS)

| Question | Answer | Evidence |
| --- | --- | --- |
| Provision | The department identifies §393(3) table item 7 as the successor to §194T for covered firm-to-partner payments. | `04-131`, [Department guidance](https://www.incometaxindia.gov.in/documents/d/guest/tds-tcs-recent-reforms-provisions-pdf) |
| Covered amounts | Covered firm payments to partners include salary, remuneration, commission, bonus and interest. | `04-132`, [Department guidance](https://www.incometaxindia.gov.in/documents/d/guest/tds-tcs-recent-reforms-provisions-pdf) |
| Capital account | The department explicitly includes credits to capital accounts. | `04-133`, [Department guidance](https://www.incometaxindia.gov.in/documents/d/guest/tds-tcs-recent-reforms-provisions-pdf) |
| Threshold | Test covered amounts per partner per tax year, including expected credits or payments. Above ₹20,000 apply withholding to the whole covered amount. | `04-135`, [Department guidance](https://www.incometaxindia.gov.in/documents/d/guest/tds-tcs-recent-reforms-provisions-pdf) |
| Ordinary rate | Apply 10% to the covered aggregate. | `04-134`, [Department guidance](https://www.incometaxindia.gov.in/documents/d/guest/tds-tcs-recent-reforms-provisions-pdf) |
| Missing permanent account number (PAN) | For covered partner payments the department specifies 20% TDS when that partner fails to furnish PAN. | `04-136`, [Department guidance](https://www.incometaxindia.gov.in/documents/d/guest/tds-tcs-recent-reforms-provisions-pdf) |
| Timing | Section 393(3)(c) uses payment timing unless the table specifies otherwise. Check each row before applying it. | `04-137`, [Income-tax Act](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf) |
| Ordinary resident rule | Section 393(1) ordinarily compares account credit and payment, taking the earlier event unless otherwise specified. | `04-362`, [Income-tax Act](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf) |

For a credit-only posting, flag the timing for review. The guidance includes capital credits and the statutory timing provision refers to the applicable table. (`04-133`, [Department guidance](https://www.incometaxindia.gov.in/documents/d/guest/tds-tcs-recent-reforms-provisions-pdf)) (`04-137`, [Income-tax Act](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf))

<details><summary>Other withholding and collection entries in the evidence</summary>

| Entry | Rule | Evidence |
| --- | --- | --- |
| Resident credit | For the ordinary resident rule in §393(1), credit to the payee's account is a trigger alongside payment. | `04-361`, [Income-tax Act](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf) |
| Attribution | Treat covered tax deducted or collected and paid to the Central Government as tax paid on behalf of the statutorily identified person. | `04-363`, [Income-tax Act](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf) |
| Collection timing | Section 394(1) generally uses the earlier of debit to the buyer, licensee or lessee's account and receipt of the amount. | `04-364`, [Income-tax Act](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf) |
| Scrap | Section 394(1) table item 4 gives a 2% seller rate where applicable. | `04-365`, [Income-tax Act](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf) |
| Covered sale | Section 394(1) item 6 covers a motor vehicle or notified goods when sale consideration exceeds ₹10 lakh. | `04-366`, [Income-tax Act](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf) |
| Item 6 rate | The seller rate is 1%. | `04-367`, [Income-tax Act](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf) |

</details>

## GST in the books

The Central Goods and Services Tax (CGST) text used here is dated 1 November 2026. Keep tax events separate from the revenue recognition date. (`04-257`, `04-273`, `04-274`, `04-275`, `04-276`, [CGST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)) (`04-108`, [Ind AS 115](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=15))

### Discounts, returns and credit notes

| Event | Test | Evidence |
| --- | --- | --- |
| Supply-time discount | Section 15(3)(a) requires recording on the invoice for exclusion. | `04-258`, [CGST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content) |
| Post-supply discount | Revised §15(3)(b) requires a supplier credit note and reversal of attributable input tax credit (ITC) under §34. | `04-259`, `04-260`, [CGST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content) |
| Credit note grounds | Section 34(1) includes goods returns and qualifying §15(3)(b) discounts. | `04-144`, `04-261`, [CGST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content) |
| Registered recipient | Section 34(2) bars reduction if attributable credit taken by the recipient remains unreversed. | `04-262`, [CGST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content) |
| Other cases | Test whether the tax incidence was passed on. | `04-263`, [CGST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content) |
| Declaration | Declare for the month of issue, capped by the earlier of the following 30 November and filing the relevant annual return. | `04-264`, [CGST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content) |
| Undercharge | Section 34(3) covers debit notes for undercharges. | `04-308`, [CGST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content) |

### Credit eligibility and reversal

| Control | Requirement | Evidence |
| --- | --- | --- |
| Documents | Section 16(2) tests possession of qualifying documents. | `04-139`, [CGST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content) |
| Lots | Apply the last-lot rule when testing receipt. | `04-230`, [CGST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content) |
| Supplier information | Check supplier reporting and communication under §16(2)(aa) and unrestricted communicated credit under §16(2)(ba). | `04-265`, `04-266`, [CGST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content) |
| Payment and return | Check tax actually paid subject to §41 and the return requirement in §16(2)(d). | `04-267`, `04-268`, [CGST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content) |
| Capital assets | Section 16(3) disallows credit on a qualifying tax component claimed in depreciation. | `04-141`, [CGST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content) |
| Mixed use | Restrict to the business portion under §17(1). The taxable share under §17(2) includes zero-rated supplies. | `04-385`, `04-386`, [CGST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content) |
| Blocks | Check personal consumption under §17(5)(g) and specified losses, destruction, write-offs, gifts and samples under §17(5)(h). | `04-387`, `04-388`, [CGST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content) |
| Supplier payment | The window runs 180 days from invoice. The proviso excludes specified reverse-charge supplies. | `04-269`, `04-140`, [CGST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content) |
| Failure | Pay the amount availed and applicable §50 interest. | `04-270`, [CGST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content) |
| Reclaim | Credit may be reclaimed on payment of value plus tax. | `04-271`, [CGST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content) |
| General deadline | Apply the general §16(4) limit at the earlier of 30 November following the relevant financial year and furnishing the relevant annual return, subject to statutory relief. | `04-272`, [CGST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content) |
| Order of use | Section 49A requires exhausting integrated GST (IGST) credit first. | `04-282`, [CGST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content) |
| Cross-use | Section 49 bars central credit against state GST (SGST) and union territory tax. | `04-281`, [CGST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content) |

<details><summary>Reverse charge, operators and transfers</summary>

| Event | Date or amount to test | Evidence |
| --- | --- | --- |
| Liability | Section 2(98) places reverse-charge liability on the recipient. | `04-138`, [CGST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content) |
| Goods, §12(3) | Include receipt and the day following 30 days from the supplier invoice or equivalent in the earliest-event test. | `04-273`, `04-275`, [CGST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content) |
| Payment, §§12 and 13 | Compare the payment entry in the recipient’s books with bank debit. | `04-274`, [CGST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content) |
| Services, §13(3) | The supplier invoice case tests the day following 60 days. | `04-276`, [CGST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content) |
| Recipient invoice | The recipient invoice case uses the recipient’s issue date. | `04-277`, [CGST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content) |
| Undetermined services date | Fall back to entry in the recipient’s books. | `04-278`, [CGST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content) |
| Foreign associated enterprise services | Use the earlier of book entry and payment. | `04-279`, [CGST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content) |
| Operator collection | Section 52 considers net taxable supplies where the operator collects consideration. The notified rate is subject to a 1% ceiling. | `04-145`, `04-309`, [CGST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content) |
| Registrations | Section 25 treats multiple registrations as distinct. | `04-142`, [CGST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content) |
| No consideration | CGST Schedule I item 2 covers supplies between §25 distinct persons in the course or furtherance of business even without consideration. | `04-143`, [CGST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content) |
| Job work | Section 143(2) leaves responsibility for accounts with the principal. | `04-228`, [CGST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content) |

</details>

## How products organise accounts and vouchers

### Chart structure by product

TallyPrime places named subgroups under primary groups. (`04-312`, `04-320`, `04-326`, [TallyPrime help](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/)) ERPNext gives debtors a Receivable type. (`04-189`, [ERPNext India](https://raw.githubusercontent.com/frappe/erpnext/develop/erpnext/accounts/doctype/account/chart_of_accounts/verified/in_standard_chart_of_accounts.json)) Odoo 20 adds parent references and a share capital tag in its Schedule III template. (`04-193`, `04-194`, [Odoo Schedule III](https://raw.githubusercontent.com/odoo/odoo/20.0/addons/l10n_in/data/template/account.account-in_sch3.csv))

<details><summary>Chart types, default accounts and template sizes by product</summary>

| Product | Observed structure | Evidence |
| --- | --- | --- |
| TallyPrime | Two predefined ledgers, Cash and Profit and Loss. | `04-158`, `04-159`, [TallyPrime help](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/) |
| TallyPrime | 28 default groups, comprising 15 primary groups and 13 subgroups. | `04-160`, `04-161`, `04-162`, [TallyPrime help](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/) |
| Zoho Books | Asset types include Other Asset, Other Current Assets, Cash, Bank, Fixed Asset and Stock. | `04-341`, [Zoho Books India](https://www.zoho.com/in/books/help/accountant/chart-of-accounts.html) |
| Zoho Books | Additional types include Payment Clearing, Accounts Receivable and Deferred Tax Asset. | `04-176`, [Zoho Books India](https://www.zoho.com/in/books/help/accountant/chart-of-accounts.html) |
| Zoho Books | Other Current Liability, Credit Card, Long Term Liability and Other Liability appear as types. | `04-342`, [Zoho Books India](https://www.zoho.com/in/books/help/accountant/chart-of-accounts.html) |
| Zoho Books | Also distinguishes Overseas Tax Payable, Accounts Payable and Deferred Tax Liability. | `04-177`, [Zoho Books India](https://www.zoho.com/in/books/help/accountant/chart-of-accounts.html) |
| Zoho Books | The list includes Equity, Income, Other Income and Expense. | `04-343`, [Zoho Books India](https://www.zoho.com/in/books/help/accountant/chart-of-accounts.html) |
| BUSY | The chart view supports grouping. | `04-178`, [BUSY help](https://busy.in/faqs/configurations/master-configuration/142) |
| BUSY | Predefined groups include debtors, creditors and expenses. | `04-195`, [BUSY help](https://busy.in/faqs/configurations/master-configuration/184/) |
| BUSY | Sale and purchase accounts are created for each company. | `04-196`, [BUSY help](https://busy.in/faqs/configurations/master-configuration/190/) |
| Marg ERP | The predefined list includes Sundry Creditors (Expenses Payable) and Sundry Creditors (Suppliers). | `04-179`, `04-181`, `04-183`, [Marg ERP help](https://care.margcompusoft.com/margerp/account-groups/10982/1/null) |
| Marg ERP | A utility copies default groups. | `04-184`, [Marg ERP help](https://care.margcompusoft.com/margerp/copy/2780/1/if-all-account-groups-does-not-display-while-creating-ledger-then-how-to-resolve-it-in-marg-software) |
| Vyapar | Journal help identifies pre-created Debtors, Creditors and Bank Accounts. | `04-185`, [Vyapar help](https://vyaparapp.in/videos/how-to-do-journal-entry) |
| ERPNext develop | The India chart uses Application of Funds (Assets) and Source of Funds (Liabilities). | `04-186`, `04-187`, `04-188`, [ERPNext India](https://raw.githubusercontent.com/frappe/erpnext/develop/erpnext/accounts/doctype/account/chart_of_accounts/verified/in_standard_chart_of_accounts.json) |
| ERPNext | Debtors have the Receivable type. The chart also includes Current Liabilities. | `04-189`, `04-350`, [ERPNext India](https://raw.githubusercontent.com/frappe/erpnext/develop/erpnext/accounts/doctype/account/chart_of_accounts/verified/in_standard_chart_of_accounts.json) |
| ERPNext | Direct Income, Indirect Income, Sales and Service appear in the chart. | `04-344`, `04-345`, `04-351`, `04-352`, [ERPNext India](https://raw.githubusercontent.com/frappe/erpnext/develop/erpnext/accounts/doctype/account/chart_of_accounts/verified/in_standard_chart_of_accounts.json) |
| ERPNext | Stock Expenses and Cost of Goods Sold are separate names. | `04-346`, `04-347`, [ERPNext India](https://raw.githubusercontent.com/frappe/erpnext/develop/erpnext/accounts/doctype/account/chart_of_accounts/verified/in_standard_chart_of_accounts.json) |
| ERPNext | The chart includes Reserves and Surplus, Capital Account and Temporary Accounts. | `04-348`, `04-349`, `04-353`, [ERPNext India](https://raw.githubusercontent.com/frappe/erpnext/develop/erpnext/accounts/doctype/account/chart_of_accounts/verified/in_standard_chart_of_accounts.json) |
| Odoo 20 | The India base template has 113 records excluding the header, counting any parent rows. | `04-339`, [Odoo India base](https://raw.githubusercontent.com/odoo/odoo/20.0/addons/l10n_in/data/template/account.account-in.csv) |
| Odoo 20 | Debtors (PoS) is a separate, reconcilable point-of-sale account. | `04-190`, [Odoo India base](https://raw.githubusercontent.com/odoo/odoo/20.0/addons/l10n_in/data/template/account.account-in.csv) |
| Odoo 20 | SGST Receivable and TDS Receivable are current assets. | `04-191`, `04-192`, [Odoo India base](https://raw.githubusercontent.com/odoo/odoo/20.0/addons/l10n_in/data/template/account.account-in.csv) |
| Odoo 20 | The India Schedule III template has 285 records excluding the header, counting any parent rows. | `04-340`, [Odoo Schedule III](https://raw.githubusercontent.com/odoo/odoo/20.0/addons/l10n_in/data/template/account.account-in_sch3.csv) |
| Odoo 20 | The template uses parent references and a share capital tag. | `04-193`, `04-194`, [Odoo Schedule III](https://raw.githubusercontent.com/odoo/odoo/20.0/addons/l10n_in/data/template/account.account-in_sch3.csv) |

</details>

<details><summary>TallyPrime default groups and their placement</summary>

| Group | Level | Statement or parent | Evidence |
| --- | --- | --- | --- |
| Branch/Divisions | Primary | Balance Sheet | `04-311`, [TallyPrime help](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/) |
| Bank Accounts | Subgroup | Current Assets | `04-312`, [TallyPrime help](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/) |
| Capital Account | Primary | Balance Sheet | `04-313`, [TallyPrime help](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/) |
| Bank OD A/c | Subgroup | Loans (Liability) | `04-314`, [TallyPrime help](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/) |
| Current Assets | Primary | Balance Sheet | `04-315`, [TallyPrime help](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/) |
| Cash-in-hand | Subgroup | Current Assets | `04-316`, [TallyPrime help](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/) |
| Current Liabilities | Primary | Balance Sheet | `04-317`, [TallyPrime help](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/) |
| Deposits (Asset) | Subgroup | Current Assets | `04-318`, [TallyPrime help](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/) |
| Direct Expenses | Primary | Profit & Loss A/c | `04-319`, [TallyPrime help](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/) |
| Duties & Taxes | Subgroup | Current Liabilities | `04-320`, [TallyPrime help](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/) |
| Direct Incomes | Primary | Profit & Loss A/c | `04-321`, [TallyPrime help](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/) |
| Loans & Advances (Asset) | Subgroup | Current Assets | `04-322`, [TallyPrime help](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/) |
| Fixed Assets | Primary | Balance Sheet | `04-323`, [TallyPrime help](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/) |
| Provisions | Subgroup | Current Liabilities | `04-324`, [TallyPrime help](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/) |
| Indirect Expenses | Primary | Profit & Loss A/c | `04-325`, [TallyPrime help](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/) |
| Reserves & Surplus | Subgroup | Capital Account | `04-326`, [TallyPrime help](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/) |
| Indirect Incomes | Primary | Profit & Loss A/c | `04-327`, [TallyPrime help](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/) |
| Secured Loans | Subgroup | Loans (Liability) | `04-328`, [TallyPrime help](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/) |
| Investments | Primary | Balance Sheet | `04-329`, [TallyPrime help](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/) |
| Stock-in-hand | Subgroup | Current Assets | `04-330`, [TallyPrime help](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/) |
| Loans (Liability) | Primary | Balance Sheet | `04-331`, [TallyPrime help](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/) |
| Sundry Creditors | Subgroup | Current Liabilities | `04-332`, [TallyPrime help](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/) |
| Misc. Expenses (ASSET) | Primary | Balance Sheet | `04-333`, [TallyPrime help](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/) |
| Sundry Debtors | Subgroup | Current Assets | `04-334`, [TallyPrime help](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/) |
| Purchase Accounts | Primary | Profit & Loss A/c | `04-335`, [TallyPrime help](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/) |
| Unsecured Loans | Subgroup | Loans (Liability) | `04-336`, [TallyPrime help](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/) |
| Sales Accounts | Primary | Profit & Loss A/c | `04-337`, [TallyPrime help](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/) |
| Suspense A/c | Primary | Balance Sheet | `04-338`, [TallyPrime help](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/) |

</details>

### Voucher entry, settlement and period controls

In TallyPrime a voucher can have a number, a bill reference and a deferred effective date. Keep those fields distinct when importing open items. (`04-165`, [Voucher types](https://help.tallysolutions.com/voucher-types-tally-2/)) (`04-171`, `04-172`, [Bill references](https://help.tallysolutions.com/receivables-payables-tracking-methods/)) (`04-354`, `04-355`, [Post-dated vouchers](https://help.tallysolutions.com/accounting-entry-tally/))

<details><summary>Voucher, settlement and closing features by workflow</summary>

| Control | Observed behaviour | Evidence |
| --- | --- | --- |
| Voucher numbers | TallyPrime choices include Automatic (Manual Override), Manual and Multi-user Auto. | `04-165`, [TallyPrime help](https://help.tallysolutions.com/voucher-types-tally-2/) |
| Bill allocation | In TallyPrime, New Ref creates a reference and Against Ref applies an amount to an existing outstanding reference. | `04-171`, [TallyPrime help](https://help.tallysolutions.com/receivables-payables-tracking-methods/) |
| On Account | A bill link is optional. | `04-172`, [TallyPrime help](https://help.tallysolutions.com/receivables-payables-tracking-methods/) |
| Post-dated vouchers | Ledger impact is deferred until the last entry date reaches or passes the voucher date. | `04-354`, `04-355`, [TallyPrime help](https://help.tallysolutions.com/accounting-entry-tally/) |
| Currency | Exchange rates can be set for specific dates. | `04-166`, [TallyPrime help](https://help.tallysolutions.com/multi-currency-accounting-made-simple-with-tallyprime/) |
| Transaction interest | Bill-wise details support transaction-level interest. | `04-168`, [TallyPrime help](https://help.tallysolutions.com/interest-calculation-tally/) |
| Rate history | Advanced interest parameters accommodate rate changes. | `04-198`, [TallyPrime help](https://help.tallysolutions.com/interest-calculation-tally/) |
| Cost centres | Allocations can run in parallel. | `04-167`, [TallyPrime help](https://help.tallysolutions.com/cost-centre/) |
| Cost categories | Allocate across multiple centres. | `04-197`, [TallyPrime help](https://help.tallysolutions.com/cost-centre/) |
| Budgets | Targets include ledgers, groups and cost centres. | `04-169`, [TallyPrime help](https://help.tallysolutions.com/budgets/) |
| Scenarios | Compare optional payments with actuals. | `04-170`, [TallyPrime help](https://help.tallysolutions.com/scenarios/) |
| Reconciliation | Bank setup supports automatic reconciliation of exact matches. | `04-173`, [TallyPrime help](https://help.tallysolutions.com/bank-recon-setup/) |
| Potential matches | Review instrument date, amount and party. | `04-359`, [TallyPrime help](https://help.tallysolutions.com/auto-bank-reconciliation/) |
| Partial settlement | Transactions can be partially reconciled. | `04-360`, [TallyPrime help](https://help.tallysolutions.com/auto-bank-reconciliation/) |
| Opening balances | Profit and Loss carries the previous result. Ledger openings can be entered at the start of the books. | `04-163`, `04-164`, [TallyPrime help](https://help.tallysolutions.com/ledgers-and-groups-in-tallyprime/) |
| Period change | Changing the current period carries balances automatically. | `04-356`, [TallyPrime help](https://help.tallysolutions.com/moving-to-the-next-financial-year-india-change-current-period/) |
| Split | The workflow retains a copy and produces child companies. | `04-357`, [TallyPrime help](https://help.tallysolutions.com/moving-to-the-next-financial-year-india-change-current-period/) |
| Order boundary | A data split does not carry forward sales or purchase orders. | `04-174`, [TallyPrime help](https://help.tallysolutions.com/split-company-data-in-tallyprime-faq/) |
| New company | The workflow permits importing opening balances. | `04-358`, [TallyPrime help](https://help.tallysolutions.com/moving-to-the-next-financial-year-india-change-current-period/) |
| Module locks | Zoho Books supports transaction locking by individual module. | `04-175`, [Zoho Books help](https://www.zoho.com/in/books/help/accountant/transaction-lock.html) |

</details>

For migration, capture the account’s type, its parent, the statement mapping and any outstanding references separately. A receipt allocated against an existing bill needs more information than a ledger opening alone. (`04-189`, [ERPNext India](https://raw.githubusercontent.com/frappe/erpnext/develop/erpnext/accounts/doctype/account/chart_of_accounts/verified/in_standard_chart_of_accounts.json)) (`04-193`, `04-194`, [Odoo Schedule III](https://raw.githubusercontent.com/odoo/odoo/20.0/addons/l10n_in/data/template/account.account-in_sch3.csv)) (`04-171`, `04-172`, [TallyPrime references](https://help.tallysolutions.com/receivables-payables-tracking-methods/))

## Validation of this page

The counts cover the whole topic ledger. A machine match checks the quoted words. The independent audit also checked the scope of the claim. A failed fetch can therefore have an audit finding. Links point to the original ledger URLs even where the auditor used another source.

| Machine check | Claims |
| --- | ---: |
| Total claims | 402 |
| Exact | 374 |
| Near | 0 |
| Machine-confirmed exact or near | 374 |
| Fetch failed | 28 |
| Not found | 0 |

| Independent audit | Claims |
| --- | ---: |
| Audited | 53 |
| Confirmed | 20 |
| Confirmed on an alternative source | 0 |
| Claim overstated | 33 |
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

- The corporate announcement cannot resolve every current listing, conversion, group or sector case. (`04-251`, `04-253`, `04-254`, `04-256`, [Corporate roadmap](https://www.pib.gov.in/newsite/PrintRelease.aspx?lang=2&reg=48&relid=114300))
- The company and LLP rules do not settle cash permission for proprietors, trusts or societies. Check the governing requirements for the entity. (`04-001`, [Companies Act](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content)) (`04-013`, [LLP Act](https://indiacode.gov.in/server/api/core/bitstreams/4c276fd9-58d3-4f10-9ba1-760d41f74b43/content)) (`04-201`, [ICAI guidance](https://resource.cdn.icai.org/75516asb61093-a.pdf))
- A multi-state co-operative provision does not establish state-specific allocations. The amendment text alone does not resolve its commencement. (`04-020`, `04-021`, `04-022`, [Ministry compilation](https://www.cooperation.gov.in/sites/default/files/2022-11/Multi-State-Cooperatives-Societies-Act-2022.pdf)) (`04-283`, `04-286`, [Amendment](https://www.cooperation.gov.in/sites/default/files/2023-11/MSCS_Amendment_Act_2023.pdf))
- The low-value lease election does not supply a universal monetary ceiling in this evidence. (`04-119`, [Ind AS 116](https://indasaccess.icai.org/2025-2026/AS/asb.html?a=16))
- The examples show documented account types, groupings and workflows. They do not establish complete factory defaults across releases. (`04-178`, [BUSY](https://busy.in/faqs/configurations/master-configuration/142)) (`04-179`, [Marg ERP](https://care.margcompusoft.com/margerp/account-groups/10982/1/null)) (`04-185`, [Vyapar](https://vyaparapp.in/videos/how-to-do-journal-entry)) (`04-341`, [Zoho Books](https://www.zoho.com/in/books/help/accountant/chart-of-accounts.html))
