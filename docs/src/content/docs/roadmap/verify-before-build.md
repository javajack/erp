---
title: "Verify before build"
description: "Items the research could not confirm, found in conflict, or that are scheduled to change. Each must be settled from the notified text before the matching rule pack is written."
sidebar:
  order: 3
---

[core] Statutory and integration verification. Each module retains its [operation scope](/product/layer-map/).

This is the working list of doubts. Nothing here should be built into automation until it is settled from a primary source by someone qualified. Items come from three places: gaps the research itself flagged, corrections from the independent audit, and discrepancies found in spot checks.

## Highest priority

| # | Item | Why it matters | Status |
|---|---|---|---|
| 1 | Provident fund wage ceiling of ₹25,000 from 17 September 2026 | Changes payroll contribution for many employees; September 2026 is a split month | PIB and the EPFO FAQ are primary entries (`03-073`, `03-074`, `03-078`); [review S5-83] Replay the two September segments in one ECR (`S-RSF-019`). Settled: the Gazette is S.O. 5109(E) (`S-LIT-035`) and the EPFO examples agree with it (`S-LIT-036`) [review L2-078] |
| 2 | E-invoicing threshold at exactly ₹5 crore | "Exceeds" versus "at or above" decides who is covered | [review S5-82] Test any preceding financial year from 2017-18. Exactly ₹5 crore alone does not exceed the threshold. Test ₹1 above, earlier qualifying years and exclusions separately (`S-RSF-012`, `S-RSF-013`, `S-RSF-014`). Warn on conflicting portal guidance |
| 3 | 30-day invoice registration limit (turnover ₹10 crore and above) | Portal reporting may fail independently of coverage | [review S5-82] IRP guidance covers invoices and credit and debit notes (`S-RSF-020`). Warn before submission and preserve the books. Recheck current portal enforcement |
| 4 | End of compensation cess | Affects rate tables and returns by period | Specified entries nil from 22 September 2025 (`01-271`), listed tobacco and pan masala entries nil from 1 February 2026 (`01-026`). Collection period through 31 March 2026 (`01-270`). Confirm product coverage |
| 5 | Income-tax Act 2025 form numbers | Statement and certificate numbering changed from 1 April 2026 | Check reported discrepancies in form numbers against the notified rules. The ledger covers specified virtual digital asset cases in Form 141 (`02-098`) and certificates in `02-101` to `02-103` |
| 6 | Timing of withholding on partner payments when only credited | Decides the deduction date | The row names sums credited, including to the capital account (`S-LIT-011`). Default to the earlier of credit and payment, with a warning about the general clause [review L2-018] |
| 7 | Movement-document (e-way bill) changes announced for August 2026 and then put on hold | Validations may arrive at short notice | Hold advisory dated 29 July 2026; live API status unverified |
| 8 | Self-invoice e-invoicing for reverse charge from 1 January 2027 | New document flow days after the research cut-off | [review S5-82] Notified for covered recipients including qualifying unregistered reverse-charge supplies and service imports. Test INV-01 v1.2 separately (`R-CMP-021`, `S-RSF-015`, `S-RSF-016`). Transition cases remain open |
| 9 | Labour code state rules | Wage definition, working hours and registers vary by state as rules are notified | Central rules notified May 2026. A secondary table at 28 December 2026 shows nine States and Union Territories with all four sets, ten with some and seventeen with none (`S-LIT-059`). Attach each Gazette link before use [review L2-083] |
| 10 | Phased personal-data duties under the November 2025 instruments [review S5-83] | Notice, consent, breach and retention duties | Compare immediate, one-year and 18-month Act groups with the Rules timetable (`S-RSF-004`, `S-RSF-005`). A shorter period was proposed (`12-033`). No gazetted change was found on 28 December 2026. Plan for 13 May 2027 (`S-LIT-040`, `S-LIT-041`) [review L2-095] (`10-009`, `10-189` audit) |

## By topic

### GST

[review S5-82] Replay supply, payment and invoice dates across 22 September 2025 including listed exceptions (`S-RSF-018`). Compare the resulting time of supply and rates to the dated item notifications. For the 1 November 2026 Rule 54(1A) change test service attribution to one distinct person and to several (`S-RSF-017`). Reconcile allocations to one original credit.

- State-level thresholds for intra-state movement documents: the only table found was a secondary source, marked unverified. Build as per-state pack data with a named source for each state.
- Recommendations of the GST Council that are not yet law (return correction mechanism, rule changes targeted for April 2027): announced only.
- What exactly is locked in the summary return: confirmed for the specific table covered by the advisory; unverified for other fields.
- Input service distribution is mandatory for covered offices from 1 April 2025 (`01-175`). Verify the reported 1 April 2026 change separately from the documented November 2026 amendments (`01-179`).
- Retrospective omission of the export-refund restriction (rule 96(10)): the research recorded only a recommendation; the audit found a later circular confirming retrospective effect (correction 01-363). Confirm the circular and its treatment of pending proceedings.

### Direct tax and company law

- Old-to-new section mapping is confirmed only for the subset in the official guide; other mappings come from secondary concordances.
- The legacy collection-at-source sub-sections were mis-described in two claims (audit corrections 02-148, 02-235). Historical periods must be modelled from the legacy text.
- Non-resident rates: 20% plus surcharge and cess on royalty and technical fees under domestic law [review L2-020]. Tribunals mostly hold that a treaty rate already includes surcharge and cess, and one High Court differs on surcharge. Default to no addition on a treaty rate, with a warning [review L2-021]. Each treaty rate still needs loading. The ledger covers specific cases (`02-061`, `02-066`).
- Collection under §394 on the amount with or without GST is unsettled. Default to including GST, with a warning (`S-LIT-007`) [review L2-006]. Whether a pure scrap trader must collect is also disputed between tribunals. Default to collecting (`S-LIT-008`) [review L2-011].
- [review S5-83] Replay the same employee across the 1 April 2026 transition. Keep the earlier forms on old-period corrections (`S-RSF-011`). Test new salary Forms 138 and 130, and perquisite reporting at and just above the salary boundary (`S-RSF-008`, `S-RSF-009`, `S-RSF-010`). The correction window is two years from the end of the tax year in which the statement was due (`S-LIT-014`) [review L2-028].
- Small-supplier disallowance: the 2025 Act §37(1), (2)(g) and (3) records the actual-payment test from 1 April 2026 (`02-219`). Confirmed in the Gazette: the return-date relief does not reach it (`S-LIT-015`) [review L2-039]. Whether traders are covered is undecided. Default to outside, with a warning [review L2-041].
- Small-supplier half-yearly return: the 2024 Order and item 3 fields have primary sources (`02-221`, `02-222`). The half-year due dates are 31 October and 30 April, read in a reproduction of the 2019 Order (`S-LIT-039`) [review L2-047].
- Registrar form versions, validation rules and periodic KYC cohorts.
- Non-company and LLP statement formats: phasing confirmed from the institute's announcement; final guidance covers owner and partner presentation and LLP contributions (`04-149`, `04-151`, `04-204`, `04-206`, `04-207`). Verify remaining template details.

### Payroll and labour

- The state table for professional tax and labour welfare fund is a research register: 61 of 321 payroll claims are low confidence, mostly here. Every state row needs local confirmation.
- Overtime thresholds in state shops Acts after the labour codes.
- Leave encashment exemption for non-government staff: ₹25,00,000 for a lifetime under the 2023 notification, which continues (`S-LIT-002`). No 2026 replacement was found and the cap rests on secondary sources [review L2-086]. Mixed-income surcharge cases stay open.
- [review S5-91] Do not infer a benefit limit from a membership test. From 21 November 2026 the ESI membership ceiling is ₹21,000 monthly generally and ₹25,000 for the specified disability class (`S-RSF-024`). Test entry below, at and above both limits and a continuing member separately. Recheck the benefit issue in the audit note on 03-051.
- Treatment of international workers.

### Accounting

- Which entities must apply Ind AS at the edges (listing, sector, group conversions).
- Formats for trusts and societies under state law; co-operative appropriations by state.
- Outside Ind AS the allowance for doubtful debts stays under AS 4: provide for likely loss at the balance sheet date, and a group estimate is allowed (`S-LIT-046`) [review L2-091].
- Presentation changes under Ind AS 118 start on 1 April 2027 under G.S.R. 1068(E) of 16 December 2026 (`S-LIT-047`): comparatives must be replayable [review L2-092].
- The chart library and posting catalogue are design proposals and need review by a practising chartered accountant.

### Multi-entity

- National prevalence of multi-registration and multi-branch businesses: not available from public data.
- Franchise accounting and tax treatment depends on each contract; the patterns given are conditional examples.
- Competitor multi-entity capabilities are as documented; silence in documentation was not read as absence, and nothing was tested hands-on.
- Loan and guarantee benchmarks, transfer pricing thresholds and related forms under the 2025 Act.

### Competitors and pains

- Prices and editions change often; one price claim could not be confirmed (06-063).
- Three review quotations could not be found again on the cited pages and are excluded (07-056, 07-088, 07-104).
- Review evidence shows that a problem exists, not how common it is.
- Adoption of AI in accounting among Indian small businesses: no reliable denominator found.

### AI, platform and integrations

- MCP client support changes quickly; one client entry was already outdated at audit (09-040).
- Government sandbox addresses, quotas and fees need live confirmation; one address was mis-transcribed (10-264).
- Bank API availability by bank and product; account aggregator coverage by institution.
- Vendor guarantees about historical replay of tax content.
- Personal-data Act commencement by section (audit correction 10-189).

## How items leave this list

| Step | Who | Output |
|---|---|---|
| Locate the notified text | Compliance analyst | Source reference stored in the pack's legal map |
| Encode as pack data with tests | Compliance engineer | Decision-table rows, golden cases |
| Review | Chartered accountant or lawyer | Sign-off recorded on the pack version |
| Label | System | Certainty moves from unverified or interpreted to verified |

[review S5-84] Show unverified content with its label. It cannot supply an automated determination. Keep the event, show a warning with reporting consequences, accept a manual value or a provisional holding entry with a task and record overrides. Use ask for a reason for F10.

## From the invoice and payables scenarios

| Scenario | Open question |
|---|---|
| [S06](/workflows/sales-scenarios/#s06-exempt-nil-rated-and-non-gst-lines) | A bill of supply covers exempt goods and services. Nil, exempt and non-GST values go in their own return lines, and a receipt that is not a supply is not reported. The form for a standalone non-GST sale, such as fuel or liquor, follows the State law [review L1-121] [review L1-116] |
| [S16](/workflows/sales-scenarios/#s16-movement-approval-sales-and-job-work) | Delhi needs no e-way bill up to ₹1 lakh within Delhi (`S-LGS-062`) [review L1-011]. Load other State limits from their own notifications. Accept 12 to 14 digits. The official notes describe the longer numbers for the sandbox (`S-LGS-061`), and the production date needs a live check [review L1-006] |
| [S20](/workflows/sales-scenarios/#s20-disposal-of-used-capital-goods) | The Act gives no priority between rule 40(2) (`S-LGS-083`) and rule 44(6) (`S-LGS-084`). Default to rule 40(2), compare it with tax on the price and pay the higher. Show the rule 44(6) figure and warn when it is larger [review L1-019] |
| [S21](/workflows/sales-scenarios/#s21-outward-reverse-charge) | A supplier whose taxable supplies are all taxed in the recipient's hands is exempt from registration. From 1 November 2026 this does not cover used cooking oil, plastic, tyre, metal scrap or e-waste suppliers (`S-LGS-010`) [review L1-028] |
| [S25](/workflows/sales-scenarios/#s25-marketplace-sales-and-settlements) | State counterpart notifications outside the illustrated jurisdiction |
| [S31](/workflows/sales-scenarios/#s31-interest-and-late-fees) | Income-tax character of an unusual late fee. Default to other business income [review L2-104] |
| [S32](/workflows/sales-scenarios/#s32-invoice-series-fields-rounding-and-signature) | Any service-specific SAC concession beyond the general coding guidance |
| [S34](/workflows/sales-scenarios/#s34-security-deposits-and-retention) | Contract-specific GST base for retention. Income-tax timing is settled [review L2-016] [review L2-017] |
| [S38](/workflows/sales-scenarios/#s38-second-hand-margin-and-pure-agent-costs) | Income-tax treatment of a reimbursement billed inside a fee [review L2-104] |
| [P05](/workflows/purchase-scenarios/#p05-reverse-charge-purchases) | Security: an unregistered recipient, a composition taxpayer and a body registered only to deduct tax are outside the entry (`S-LGS-012`) [review L1-058]. An LLP agency is disputed, because the notification also treats an LLP as a firm (`S-LGS-013`). Default to forward charge on its invoice with a warning [review L1-057] |
| [P06](/workflows/purchase-scenarios/#p06-imported-goods-and-landed-cost) | Duty is dated tariff data taken from the assessed bill of entry [review L1-090]. Interest on late duty is 15% a year (`S-LGS-043`, `S-LGS-044`) [review L1-085]. The credit time limit does not name a bill of entry (`S-LGS-073`) and rulings applied it (`S-LGS-074`). Default to the ordinary cut-off with a warning [review L1-017] |
| [P07](/workflows/purchase-scenarios/#p07-imported-services-and-non-resident-remittances) | Treaty-specific rate and service-specific place exceptions. The remittance list is settled (`S-LIT-026`) [review L2-023] |
| [P08](/workflows/purchase-scenarios/#p08-capital-goods-and-changes-of-use) | The Act gives no priority. Default to rule 40(2) (`S-LGS-083`), show the rule 44(6) figure (`S-LGS-084`) and warn when it is larger [review L1-019] |
| [P21](/workflows/purchase-scenarios/#p21-business-and-individual-rent) | Settled by date. A dwelling let to a registered person is under reverse charge from 18 July 2022 (`S-LGS-123`), except a proprietor renting a home in a personal capacity (`S-LGS-124`). Ask use, tenant registration and owner registration [review L1-143] |
| [P22](/workflows/purchase-scenarios/#p22-employee-travel-and-expense-claims) | No credit where the invoice names only the employee (`S-LGS-109`) [review L1-099] [review L2-105] |
| [P23](/workflows/purchase-scenarios/#p23-petty-cash-purchases) | Transaction-specific payment mode. The cash exceptions are in rule 26 [review L2-055] |
| [P24](/workflows/purchase-scenarios/#p24-prepaid-subscriptions-and-insurance) | Point of service receipt for the specific annual contract |
| [P25](/workflows/purchase-scenarios/#p25-bank-charges-utilities-and-telecom) | A bank or insurer may issue one document for a month, with or without a serial number (`S-LGS-108`). Telecom follows the ordinary invoice rule. Rates are dated data [review L1-098] |
| [P30](/workflows/purchase-scenarios/#p30-works-bills-retention-and-mobilisation) | Contract-specific credit exceptions. GST on an adjustable mobilisation advance falls due on receipt (`S-LGS-104`) [review L1-100]. The withholding date is settled [review L2-016] |
| [P31](/workflows/purchase-scenarios/#p31-cancelled-or-non-filing-supplier) | The Act has no express protection and court relief turned on facts. Default: keep the credit, mark it at risk, attach proof of receipt, payment and the registration status on the invoice date, and warn before filing [review L1-016] |
| [P34](/workflows/purchase-scenarios/#p34-free-goods-and-supplier-schemes) | Classification of an unusual incentive. For GST, pay tax only where the scheme names a defined service [review L1-070]. Ordinary discounts and rebates carry no deduction (`S-LIT-060`) [review L2-035] |

## Left open by the consistency review

| Page | What is not verified |
|---|---|
| [Dimensions and books](/core/dimensions-and-books/) | Does any applicable standard require reversal on the first day of the next period? |
| [Ledger kernel](/core/ledger-kernel/) | When is a transfer of profit to reserves or capital required by law? |
| [Organisation model](/core/organisation-model/) | For each sector licence, which branches does it cover, when does it expire and where must its details appear? |
| [Banking and cash](/workflows/banking-and-cash/) | Do UPI providers share a settlement timetable or a requirement for a separate fee invoice? |
| [Fixed assets](/workflows/fixed-assets/) | Is a particular format mandatory for recording asset movements? |
| [Sales and receivables](/workflows/sales-and-receivables/) | Which current reverse-charge entry, if any, covers the proposed works and parties? |
| [Sales and receivables](/workflows/sales-and-receivables/) | What share of education and healthcare supplies is exempt? Check each sector and service separately. |
| [Consolidation](/multi-entity/consolidation/) | When must equity be translated at historical exchange rates? |
| [Inter-branch and inter-company](/multi-entity/inter-branch-and-inter-company/) | Which documents does the law require for each transfer? The platform has its own documentation requirement. |
| [Company law and entities](/compliance/company-law-and-entities/) | Settled for the income-tax return: the karta, or another adult member if the karta is abroad or incapacitated (`S-LIT-019`) [review L2-053]. Other forms are not verified. |
| [Company law and entities](/compliance/company-law-and-entities/) | Settled: section 43 gives every company limited by shares the same two kinds, equity and preference. Issue conditions differ [review L2-106]. |
| [Company law and entities](/compliance/company-law-and-entities/) | Which fund disclosures must a Section 8 company make? |
| [Company law and entities](/compliance/company-law-and-entities/) | The earlier notification continues: mercantile taxpayers, except individuals and Hindu undivided families not liable to tax audit (`S-LIT-018`, `S-LIT-002`). No 2026 notification was found [review L2-052]. |
| [GST](/compliance/gst/) | Settled for development rights: tax falls due on the completion certificate or first occupation (`S-LGS-023`), and flats given to the landowner are valued at the price of similar flats (`S-LGS-022`). The project type still needs a user's choice [review L1-039] [review L1-040]. |
| [Integrations](/platform/integrations/) | Who may sign each filing? A general restriction to company officers remains unverified. |
| [Income-tax forms](/roadmap/verify-before-build/#highest-priority) | Do secondary sources actually disagree about virtual digital asset statements or certificate numbers? |
| [Personal-data rules](/roadmap/verify-before-build/#highest-priority) | No gazetted change was found on 28 December 2026 (`S-LIT-041`) [review L2-095]. |
| [Input service distribution](/roadmap/verify-before-build/#gst) | Which notification, if any, introduced the reported revision on 1 April 2026? |
| [Non-resident rates](/roadmap/verify-before-build/#direct-tax-and-company-law) | Disputed. Default to no addition to a treaty rate, with a warning [review L2-021]. |
| [Accounting](/roadmap/verify-before-build/#accounting) | Settled: AS 4 applies to receivables, with a group estimate allowed (`S-LIT-046`) [review L2-091]. |
| [Scope and non-goals](/start/scope-and-non-goals/) | Which licensing requirements apply separately to audit, advice and return filing? |
| [Scope and non-goals](/start/scope-and-non-goals/) | Which lending and insurance activities need licences? The payment aggregator review covered a different activity. |

## Open questions from review

[review S5-84] The document date decides whether a reverse charge self-invoice needs an IRN. Before 15 December 2026 it cannot be reported, from 15 to 31 December it may be, and from 1 January 2027 it must be. The duty is in the notification (`S-LGS-005`) and the December window rests on a report of two portal advisories (`S-LGS-059`) [review L1-004]. Test in the sandbox what each IRP accepts [review L1-122].

[review L1-084] The export benefit scheme RoDTEP was continued only to 31 December 2026 (`S-LGS-049`), and no later notification was found on 28 December 2026. Stop accrual for later let export orders until an extension is loaded.

[review L1-092] Parliament approved the IGST, CGST and UTGST amendment bills on 28 December 2026 (`S-LGS-058`). Assent was not found. Hold their changes as pending data and activate them only from the gazette text.

Verify newer enforcement notices, item-level GST and state overlays, and the remaining labour-code state rules. Legacy correction windows and the DPDP date are settled above [review L2-028] [review L2-095].
