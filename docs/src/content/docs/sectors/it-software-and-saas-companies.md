---
title: "IT, software and SaaS companies"
description: "Sector pack for software services firms, SaaS product companies, IT-enabled services and small outsourcing units selling in India and abroad."
sidebar:
  order: 33
---

[pack] SEC-ITS requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. See [operation owners](#what-the-pack-contains) for [module: trade], [module: payroll and HR]. Apply the [layer map](/product/layer-map/) across channels.

This page specifies the sector pack for information technology businesses. A sector pack is configuration on the shared finance core: it never changes the kernel. The law is stated as on 27 December 2026. Statutory numbers are rule-pack parameters; the values shown are the current ones with their claim ids.

Terms used on this page:

| Term | Meaning |
|---|---|
| SaaS | Software as a service: access to hosted software for a period |
| LUT | Letter of undertaking, which lets an exporter supply without paying integrated tax |
| RCM | Reverse charge: the recipient pays the GST |
| OIDAR | Online information and database access or retrieval services |
| EDF | Export declaration form filed for exchange control |
| e-BRC, FIRC | Bank evidence that export money was received |
| PA-CB | Cross-border payment aggregator regulated by the RBI |
| Contract liability or deferred revenue | Money billed or received for service not yet given |
| Unbilled revenue | Service given that cannot yet be invoiced |
| AE | Associated enterprise, for transfer pricing |
| ESOP | Employee stock option plan |

## Who this covers

The sizes and staffing below are common practice, not sourced. They are design assumptions for templates.

| Sub-type | Typical structure | Who keeps the books | Accountant visits | What is different |
|---|---|---|---|---|
| Software services firm | Company or firm, one or two offices | Accounts executive, outside accountant | Weekly to monthly | Time-and-material and milestone billing, unbilled revenue |
| SaaS product company | Private company, often investor funded | Finance lead or outsourced team | Continuous | Subscriptions, deferred revenue, gateway payouts, foreign tools |
| IT-enabled services unit | Small team, few clients | Owner | Monthly | Export of services, one or two large receipts a month |
| Captive unit of a foreign parent | Indian company with one customer | In-house team and advisers | Continuous | Cost-plus billing, transfer pricing, group stock options |
| Unit in a special economic zone or software technology park | As above, in a notified area | As above | As above | Extra declarations and zone rules |

Freelancers and consultants are served by [services and professional firms](/sectors/services-and-professional-firms/). Exporters of physical goods are in [exporters of goods](/sectors/exporters-of-goods/).

## How money moves

~~~mermaid
flowchart TD
  C["Contract or subscription"] --> D["Time, milestone or period"]
  D --> R["Revenue recognised or deferred"]
  D --> I["Invoice or export invoice"]
  I --> P["Bank, gateway or marketplace receipt"]
  P --> M["Match, FX difference, tax withheld"]
  M --> E["Export declaration and bank certificate"]
  V["Cloud and software vendors"] --> X["Reverse charge and withholding"]
  R --> S["Month end: deferred, unbilled, revaluation, returns"]
  M --> S
  X --> S
~~~

| Finance event | Source document | How often | Who does it |
|---|---|---|---|
| Subscription bill | Billing system invoice | Daily or monthly | Billing system; accountant reviews |
| Time or milestone bill | Approved timesheet or acceptance (`08-097`, `08-098`) | Monthly | Delivery lead and accountant |
| Gateway or marketplace payout | Settlement report (`08-094`, `08-095`) | Daily to weekly | Accountant or agent |
| Foreign receipt | Bank advice, e-BRC | As received | Accountant |
| Export declaration | EDF (`08-117`, `08-118`) | Monthly | Accountant |
| Cloud and tool spend | Vendor invoice, card statement | Monthly | Accountant |
| Self-invoice for reverse charge | Self-invoice | Within the period allowed | Accountant |
| Revenue and unbilled run | Contract schedules | Month end | Accountant |
| Refund of input credit | Refund application | Monthly or quarterly | Accountant |
| Stock option charge | Grant and vesting schedule | Month or quarter end | Finance lead |

## Masters and documents

### Extra master fields

| Master | Fields the pack adds |
|---|---|
| Customer | Country; location indicators for online services; registered or not; related establishment or AE flag; currency; withholding rate expected and treaty; special economic zone flag |
| Contract | Billing basis (subscription, time, milestone, fixed price, cost plus); term; renewal; performance obligations and standalone prices; acceptance clause; payment terms |
| Service item | SAC; nature (development, SaaS, licence, support, implementation, hosting); revenue pattern (point or over time) |
| Vendor | Country; resident or not; residency certificate and Form 41 status; treaty rate; nature of payment for withholding |
| Receiving channel | Bank, gateway, PA-CB or marketplace; fee rule; who is the seller to the end user |
| Entity | LUT reference and year; software technology park or zone registration; authorised dealer bank |
| Employee grant | Plan, grant date, options, exercise price, vesting, value at grant |

### Documents and what must print

| Document | When | Must print or carry |
|---|---|---|
| Domestic tax invoice | Supply to an Indian customer | Rule 46 particulars (`01-064`) |
| Export invoice | Supply to a foreign customer | Export endorsement stating LUT or tax paid (`S-ITS-016`), currency and rupee value |
| Self-invoice | Reverse charge purchase | Within 30 days of receipt (`01-059`); e-invoiced for covered taxpayers from 1 January 2027 (`07-161`) |
| Receipt voucher | Advance | Advance and tax |
| Credit note | Churn, refund, service credit | Link to original invoices (`01-069`) |
| Export declaration | Exchange control | Invoice list by month |
| Accountant's transfer pricing report | International transactions with AEs | Form 48 (`05-125`) |

## Accounting treatment

### Chart-of-accounts overlay

The pack enables the IT and SaaS overlay in [chart of accounts](/core/chart-of-accounts/) and adds:

| Account | Core group | Note |
|---|---|---|
| Deferred subscription revenue | Contract liabilities | Current and non-current |
| Customer advances | Liabilities | Retainers |
| Unbilled revenue | Current assets | Contract asset or receivable by right to consideration |
| Export and domestic revenue by stream | Income | Stream and country as dimensions |
| Gateway and marketplace clearing | Clearing | One per channel; must return to zero |
| Channel commission and fees | Expenses | |
| Cloud hosting and software subscriptions | Expenses | By project or product |
| RCM tax payable | Liabilities | Paid in cash (`S-ITS-036`) |
| GST refund receivable | Tax assets | By application |
| Foreign tax credit receivable | Tax assets | By country and tax year |
| Exchange gain or loss, realised and unrealised | Other income or expense | |
| Tax on unrealised exports | Holding account | See J14 |
| Stock option expense and reserve | Expenses and equity | |
| Development asset under way | Intangible assets | Only for approved development |

### Stock and revenue norms

- Revenue follows the transfer of each promise in the contract (`04-108`). Under Ind AS 115 a service consumed as it is performed is recognised over time (`08-186`). A subscription billed for a year is a contract liability released over the term (`08-187`). Businesses on the older Accounting Standards record their policy with the accountant.
- A bundle of licence, implementation and support is allocated once across its parts.
- An unconditional right to payment is a receivable (`04-114`); work done without that right is shown separately as unbilled.
- Research cost is expensed; development is capitalised only under an approved policy (`04-078`, `04-102`).
- A share-based payment with a service condition is charged over the service period (`04-105`).
- Foreign currency transactions are first recorded at the transaction date rate (`04-065`); open monetary balances are revalued at period end.

### Dimensions and cost centres

Customer, project or product, revenue stream, country, currency, delivery team and billing basis.

### Worked journals

Amounts and exchange rates are illustrations. Domestic supplies are intra-state at 18%.

**J1. Annual subscription billed** to an Indian customer for ₹1,20,000 plus 18%.

| Account | Debit | Credit |
|---|---|---|
| Customer | ₹1,41,600 | |
| Deferred subscription revenue | | ₹1,20,000 |
| Output CGST | | ₹10,800 |
| Output SGST | | ₹10,800 |
| **Total** | **₹1,41,600** | **₹1,41,600** |

**J2. First month's revenue.**

| Account | Debit | Credit |
|---|---|---|
| Deferred subscription revenue | ₹10,000 | |
| Subscription revenue | | ₹10,000 |

**J3. Customer pays after deducting tax** at 2% on ₹1,20,000. Whether 2% or 10% applies depends on the nature of the payment (`02-040`).

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹1,39,200 | |
| Income tax deducted receivable | ₹2,400 | |
| Customer | | ₹1,41,600 |
| **Total** | **₹1,41,600** | **₹1,41,600** |

**J4. Export invoice under LUT** for USD 10,000 at ₹88.

| Account | Debit | Credit |
|---|---|---|
| Foreign customer | ₹8,80,000 | |
| Export revenue | | ₹8,80,000 |

**J5. Receipt at ₹89**, with bank charges of ₹1,000 plus 18%.

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹8,88,820 | |
| Bank charges | ₹1,000 | |
| Input CGST | ₹90 | |
| Input SGST | ₹90 | |
| Foreign customer | | ₹8,80,000 |
| Exchange gain | | ₹10,000 |
| **Total** | **₹8,90,000** | **₹8,90,000** |

**J6. Customer withholds 10% abroad** on a USD 5,000 invoice booked at ₹88.

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹3,96,000 | |
| Foreign tax credit receivable | ₹44,000 | |
| Foreign customer | | ₹4,40,000 |
| **Total** | **₹4,40,000** | **₹4,40,000** |

At year end, any part not creditable against Indian tax moves to tax expense.

**J7. Marketplace payout** on sales of ₹2,00,000 already booked to the channel, net of ₹30,000 commission.

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹1,70,000 | |
| Channel commission | ₹30,000 | |
| Marketplace clearing | | ₹2,00,000 |
| **Total** | **₹2,00,000** | **₹2,00,000** |

**J8. Reverse charge on that commission**, where the marketplace is abroad.

| Account | Debit | Credit |
|---|---|---|
| Input IGST | ₹5,400 | |
| RCM tax payable | | ₹5,400 |

**J9. Cloud services bought from abroad**, USD 2,000 at ₹88, with 18% reverse charge.

| Account | Debit | Credit |
|---|---|---|
| Cloud hosting | ₹1,76,000 | |
| Input IGST | ₹31,680 | |
| Foreign vendor | | ₹1,76,000 |
| RCM tax payable | | ₹31,680 |
| **Total** | **₹2,07,680** | **₹2,07,680** |

**J10. Technical fee to a non-resident** of ₹1,00,000 with a 10% treaty rate, paid through the bank. Reverse charge applies as in J9.

| Account | Debit | Credit |
|---|---|---|
| Professional and technical fees | ₹1,00,000 | |
| Tax deducted payable | | ₹10,000 |
| Bank | | ₹90,000 |
| **Total** | **₹1,00,000** | **₹1,00,000** |

**J11. Fixed-price work done but not billable** of ₹3,00,000.

| Account | Debit | Credit |
|---|---|---|
| Unbilled revenue | ₹3,00,000 | |
| Project revenue | | ₹3,00,000 |

**J12. The milestone is accepted and invoiced.**

| Account | Debit | Credit |
|---|---|---|
| Customer | ₹3,54,000 | |
| Unbilled revenue | | ₹3,00,000 |
| Output CGST | | ₹27,000 |
| Output SGST | | ₹27,000 |
| **Total** | **₹3,54,000** | **₹3,54,000** |

**J13. Month-end revaluation** of an open export receivable that has gained ₹8,000.

| Account | Debit | Credit |
|---|---|---|
| Foreign customer | ₹8,000 | |
| Unrealised exchange gain | | ₹8,000 |

**J14. Export money not received in time** on the ₹8,80,000 invoice of J4: integrated tax at 18% becomes payable with interest (`S-ITS-014`) (`S-LGS-036`). Interest runs at the section 50(1) rate, 18% a year in the parameter, by default from the invoice date, and is not shown here.

| Account | Debit | Credit |
|---|---|---|
| Tax on unrealised exports | ₹1,58,400 | |
| Output IGST | | ₹1,58,400 |

**J15. Churn refund** of ₹40,000 plus 18% from the unused part of a subscription, with the credit note in time and its tax condition met (SEC-ITS-R-049).

| Account | Debit | Credit |
|---|---|---|
| Deferred subscription revenue | ₹40,000 | |
| Output CGST | ₹3,600 | |
| Output SGST | ₹3,600 | |
| Bank | | ₹47,200 |
| **Total** | **₹47,200** | **₹47,200** |

**J16. Refund of unutilised input credit claimed**, ₹80,000.

| Account | Debit | Credit |
|---|---|---|
| GST refund receivable | ₹80,000 | |
| Input IGST | | ₹80,000 |

**J17. Stock option charge** for the month.

| Account | Debit | Credit |
|---|---|---|
| Stock option expense | ₹50,000 | |
| Stock option reserve | | ₹50,000 |

## GST

### Rates and classification

| Supply | Rate on 27 December 2026 | Parameter |
|---|---|---|
| Professional, technical and business services, including IT services under heading 9983 | 18% total (`S-ITS-021`); the November 2026 rate changes do not touch headings 9973 or 9983 (`S-LGS-021`) | gst.rate by SAC and date |
| Transfer or permitted use of intellectual property in information technology software | 18% total (`S-ITS-020`) | gst.rate |
| Packaged software sold as goods | Rate by HSN; not stated here | gst.rate by HSN |

The pack asks for the nature of each service item and proposes the code; classification of a particular product is the accountant's decision.

### Export of services

- A supply is an export when the supplier is in India, the recipient and place of supply are outside India, payment is in convertible foreign exchange or permitted rupees, and the two are not establishments of one person (`S-ITS-001`, `S-ITS-002`). Exports and authorised supplies to a special economic zone are zero-rated (`S-ITS-006`).
- The 57th GST Council recommended dropping the one-person condition (`S-ITS-003`) and the rule that places services on goods where performed (`S-ITS-004`). Parliament approved the amendment Bills on 28 December 2026, and these changes are to apply from 1 January 2027 (`S-LGS-058`). Assent and Gazette publication were not found, so both are held as pending dated values and switched on only when the Gazette text is loaded.
- Intermediaries: the special rule was omitted with effect from 30 March 2026 (`S-ITS-013`) (`S-LGS-057`), so intermediary services now follow the default rule.
- The default place of supply is the recipient's location, or the supplier's where that is not available (`S-ITS-008`).
- Under LUT: furnish Form GST RFD-11 before the export (`S-ITS-015`); it is tendered for a financial year (`01-406`).
- If payment has not come within one year of the invoice or the exchange control period with extensions, whichever is later, integrated tax with interest falls due fifteen days after (`S-ITS-014`).

### Refunds

Unutilised credit can be refunded on zero-rated supplies under LUT (`S-ITS-007`). The maximum is zero-rated turnover multiplied by net input tax credit, divided by adjusted total turnover (`01-392`). Net credit in this formula covers inputs and input services. Apply within two years of the relevant date, which for services turns on the receipt or, after an advance, the invoice (`01-300`). Attach the statement of invoices with bank realisation or inward remittance certificates (`S-ITS-017`). The exchange rate for services is the accounting rate at the time of supply (`S-ITS-018`). From 1 November 2026 the portal generates the provisional refund order within three working days of the acknowledgement, after a risk check (`S-ITS-043`). Credit on capital goods enters the formula only where it was availed on or after 1 April 2027 (`S-ITS-044`). Both followed Council recommendations (`S-ITS-005`). The old restrictions in rules 89(4A), 89(4B) and 96(10) are treated as omitted for pending cases (`S-LGS-041`).

### Online services and registration

OIDAR covers services delivered over the internet that cannot be supplied without information technology, including cloud and software (`S-ITS-010`). Its place of supply is the recipient's location, taken as India when any two of the listed indicators point to India (`S-ITS-009`). An unregistered Indian recipient, including one registered only to deduct tax, is a non-taxable online recipient (`S-ITS-011`); a foreign supplier to such a person pays the integrated tax itself (`S-ITS-012`). An Indian SaaS company selling to Indian consumers charges GST in the ordinary way.

Exports count towards the registration limit. A small exporter of services may stay unregistered while all-India turnover is within ₹20 lakh, or ₹10 lakh in special category States (`S-ITS-046`), but then has no input credit or refund. The pack warns as the limit approaches.

### Reverse charge on imports

A registered recipient pays integrated tax on any service from a supplier outside India (`S-ITS-019`), whether it arrives on an invoice or a card statement. This tax is not output tax, so input tax credit cannot be used to pay it; it is paid in cash (`S-ITS-036`). Time of supply is the earlier of payment and the day after sixty days from the supplier's invoice; for an associated enterprise abroad it is the earlier of the book entry and payment (`01-057`). The self-invoice is due within 30 days of receipt (`01-059`), and e-invoicing of these self-invoices by covered taxpayers starts on 1 January 2027 (`07-161`, `01-309`).

### Returns and documents

E-invoicing applies above ₹5 crore turnover (`01-084`) and covers exports (`01-326`). In GSTR-3B, zero-rated exports go to 3.1(b); GSTR-1 exports go to table 6A (`01-388`). HSN or SAC digits depend on turnover (`01-029`).

A credit note for churn or a service credit reduces output tax only if it is declared by 30 November after the financial year of the supply, or the annual return date if earlier (parameter gst.credit_note.cutoff, `S-ITS-039`). A registered customer must also have reversed any input tax credit it took on the amount; in other cases the tax must not have been passed on (`S-ITS-040`).

## Income tax and other levies

| Levy or rule | What applies |
|---|---|
| Deduction by Indian customers | Section 393(1), table 6(iii) (old 194J): 2% for technical services and call centres, 10% for professional services and other royalty, threshold ₹50,000 (`02-040`) |
| Sales through an e-commerce operator | 0.1% of gross by the operator (`02-046`) |
| Software licences bought from Indian suppliers | Royalty under section 393(1), table 6(iii): 10% above ₹50,000, where the buyer is a person who must deduct (`S-ITS-041`, `02-040`). Parameters it.tds.royalty.rate and .threshold |
| Payments to non-residents for royalty or technical fees | 20% plus surcharge and cess, or the lower treaty rate (`S-ITS-028`); a treaty rate needs a residency certificate and Form 41 (`S-ITS-029`) (`S-LIT-025`). Whether surcharge and cess are added to a treaty rate is unsettled law; the default adds none, with a check at level warn |
| Software licences from abroad | The Supreme Court held certain end-user and distribution payments without copyright transfer not to be royalty under treaties (`S-ITS-030`); each payment needs a chargeability decision. Cloud access has no single ruling that covers every contract |
| Remittance reporting | Forms 145 and 146 replace 15CA and 15CB (`S-ITS-031`) |
| Foreign tax credit | Form 44 within twelve months of the tax year end where the return was timely (`S-ITS-034`); credit is the lower of Indian and foreign tax. An accountant verifies Form 44 for a company, and for others where the foreign tax is ₹1,00,000 or more (`S-ITS-035`) |
| Transfer pricing | International transactions with AEs need an accountant's report in Form 48 (`05-125`, `05-126`). Documentation relief tests an aggregate of ₹1 crore (`05-049`). The safe harbour for IT services is a 15.5% margin up to ₹2,000 crore of operating revenue (`S-ITS-032`) (`S-LIT-029`) |
| Stock options of an eligible start-up | Tax on the perquisite can be deferred to fourteen days after the earliest of 60 months from the end of the tax year, sale or leaving (`S-ITS-033`) (`S-LIT-051`). The employer must be a company or LLP incorporated from 1 April 2016 to before 1 April 2030, hold the Inter-Ministerial Board certificate and have turnover up to ₹300 crore (`S-ITS-045`). DPIIT recognition alone is not the test |

Cash limits, tax audit and advance tax follow the core tax pack. Presumptive schemes for individuals and firms are in [services and professional firms](/sectors/services-and-professional-firms/); companies do not use them.

## Licences, registers and regulators

| Item | What it changes in the software |
|---|---|
| Export declaration | From 1 October 2026 SOFTEX has ended and services exports are declared on the EDF (`08-116`, `11-065`). The EDF is deemed filed for a resident individual, and for others where the inward remittance for the service does not exceed ₹10 lakh (parameter fema.edf.threshold, `S-ITS-038`). The test uses the value of the invoice, not each instalment received against it. Above that, a non-individual exporter files before the remittance is credited, export advances excepted (`S-ITS-023`), and within 30 days of the end of the invoice month for software (`08-117`); other services may instead file by receipt (`08-118`). For an advance the period runs from the invoice month (`08-119`). No EDF is needed for a service invoice dated before 1 October 2026 (`S-ITS-023`) |
| Realisation period | For services, nine months from the invoice date, twelve where invoiced or settled in rupees (`S-ITS-024`) (`S-LGS-037`). For an invoice already open on 1 October 2026 the default keeps the old period and shows the nine-month date as an early reminder. Proceeds more than a year overdue restrict further exports to advance or letter of credit (`S-ITS-025`) |
| Small entries | Banks may close entries up to ₹10 lakh per invoice by declaration (`S-ITS-026`) |
| Bank certificate | DGFT issues the e-BRC (`S-ITS-022`) |
| Payment aggregators | A PA-CB handles at most ₹25 lakh per transaction (`S-ITS-027`) |
| Software technology park or zone unit | Declarations may go through the park authority or zone commissioner; unit-specific returns are not specified here |

The exchange control period and the GST period are two different clocks. [core] The document service keeps both on each export invoice.

## Branches, chains and franchises

Multiple forms: Indian branches in several States (separate GST registrations and cross charges), a foreign subsidiary or parent (separate entity, AE transactions), a foreign branch (same person, so supplies to it are not exports while the condition stands, `S-ITS-002`), and resellers (their own businesses). Intercompany recharges and eliminations follow [organisation patterns](/multi-entity/patterns/). Franchising is not a feature of this sector.

## Reports owners and accountants expect

| Report | Question it answers | How often |
|---|---|---|
| Deferred revenue roll-forward | Opening, billed, recognised, refunded, closing | Month end |
| Unbilled and unbilled ageing | What work is not yet billed, and why? | Weekly |
| Recurring revenue and churn | What repeats and what was lost? | Monthly |
| Project margin | Revenue against people, cloud and sub-contract cost | Monthly |
| Utilisation | Billable against available hours | Weekly |
| Export realisation tracker | Which invoices are near either deadline? | Weekly |
| Refund working | What can be claimed and by when? | Monthly |
| Withholding and foreign tax credit | What was deducted and is it claimed? | Quarterly |
| Reverse charge register | Which foreign spend lacks a self-invoice or tax? | Monthly |
| Cash runway | How many months of cash remain? | Monthly |
| AE transaction and margin | Are billings within the chosen margin? | Monthly |

## Pain points and tools in use today

- Billing on time or cost is offered by common books products (`08-097`, `08-098`); ERPNext computes cost and billing from time (`08-203`).
- Billing and recognition are separate in subscription revenue tools (`08-169`).
- Gateway settlement reports need matching by settlement reference, which can be missing (`08-095`, `08-096`).
- The exchange control change in 2026 removed SOFTEX and set new filing dates (`08-116`, `08-117`).
- Added in audit as the reviewer's judgement, not researched: the commonest audit finding in a small software company is foreign tools paid by card with no reverse charge (SEC-ITS-R-027); and tax deducted by Indian customers that never reaches the credit statement is found only when the refund is cut (SEC-ITS-R-037 now matches it each quarter).

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| IT and SaaS overlay | [core] · sector configuration | Chart overlay | Day one |
| Contract and billing basis | [core] [module: trade] · sector configuration | Field definitions | Day one |
| Deferred and unbilled schedules | [core] · sector configuration | Account bindings | Day one |
| Export invoice and LUT | [core] · India statutory pack | Document template | Day one |
| Reverse charge on foreign spend | [core] · India statutory pack, sector configuration | Account bindings | Day one |
| Export realisation and EDF tracker | [core] · sector configuration | Register | Day one |
| Dated rates and thresholds | [core] · India statutory pack | Rule-pack parameter | Day one |
| Refund working | [core] · sector configuration | Report | Next |
| Withholding and foreign tax credit register | [core] · sector configuration | Register | Next |
| Billing system, gateway and bank imports | [core] · sector configuration | File map | Next |
| Stock option schedule | [module: payroll and HR] · sector configuration | Register | Later |
| Transfer pricing margin monitor | [core] · sector configuration | Report | Later |
| Agent skill: match payouts and foreign receipts | [core] · sector configuration | Job template | Next |

## Requirements

Checks use the levels of the [flexibility principle](/product/flexibility-principle/): off, inform, warn, ask for a reason, ask for approval, stop. An entity may raise any level. Every override is recorded with who, when, the message and the reason, and is shown on the exception list.

### Contracts and revenue

| Id | Requirement | Basis |
|---|---|---|
| SEC-ITS-R-001 | Each contract must record billing basis, term, currency, obligations and standalone prices; missing values must not stop billing and must raise an exception. | Design decision: rule F6 |
| SEC-ITS-R-002 | A bill for a future period must post to deferred revenue and release by the recognition schedule, by day or month as the entity sets; the last period takes the rounding difference. | `08-187` |
| SEC-ITS-R-003 | A bundle must be allocated once by standalone price, and a change of contract must show the prospective or catch-up effect before posting. | `04-108` |
| SEC-ITS-R-004 | Time-and-material billing must use approved time and dated rates; unapproved time on a bill is a check at level warn. | `08-098`, `08-203` |
| SEC-ITS-R-005 | A fixed-price project must record progress or milestone evidence; recognition without it is a check at level ask for a reason. | `08-186` |
| SEC-ITS-R-006 | Unbilled revenue must be a separate balance per contract that the later invoice clears; it must never go negative, the excess going to deferred revenue. | `04-114` |
| SEC-ITS-R-007 | A churn or service credit must reverse deferred revenue first and recognised revenue only for the consumed part. | `04-108` |
| SEC-ITS-R-008 | A billing system feed must be posted once per source record and reconciled to its control totals. This is the firm rule that an event is counted once. | Design decision: firm point 5 |
| SEC-ITS-R-009 | A month-end run must list contracts with a bill due by date or event but no invoice, at level warn. [India] | `S-ITS-037` |

### Export and zero rating

| Id | Requirement | Basis |
|---|---|---|
| SEC-ITS-R-010 | The export test must evaluate each condition from stored facts and show which failed; marking a failing supply as export is a check at level ask for a reason. [India] | `S-ITS-001`, `S-ITS-002` |
| SEC-ITS-R-011 | An export without tax with no LUT reference for the financial year is a check at level ask for a reason, saying that without a letter of undertaking or bond integrated tax is payable. [India] | `S-ITS-015`, `01-406` |
| SEC-ITS-R-012 | The export invoice must print the endorsement, currency, rate and rupee value. [India] | `S-ITS-016`, `S-ITS-018` |
| SEC-ITS-R-013 | Each export invoice must show two dates from parameters: the exchange control realisation date and the GST tax-payment date. [India] | `S-ITS-014`, `S-ITS-024` |
| SEC-ITS-R-014 | Reminders must start before each date, at a lead time the entity sets (default 60 days). | Design decision: the default is a setting |
| SEC-ITS-R-015 | When the GST date passes unpaid, the system must propose the integrated tax and interest entry to the holding account; the user decides. [India] | `S-ITS-014` |
| SEC-ITS-R-016 | An extension allowed by the bank or the Commissioner must be recorded with its reference and move the date. [India] | `S-ITS-014` |
| SEC-ITS-R-017 | A receipt in rupees for an export must record the basis on which it is permitted; with none it is a check at level warn. [India] | `S-ITS-001` |
| SEC-ITS-R-018 | Refund working must compute the formula from parameters, show each input, round to the rupee downward and exclude amounts already claimed. [India] | `01-392`, `S-ITS-007` |
| SEC-ITS-R-019 | The refund file must list invoices with their bank certificates; an invoice without one is left out with an exception, unless the user includes it with a reason. [India] | `S-ITS-017` |
| SEC-ITS-R-020 | A claim near or past the two-year limit must be shown with its relevant date; past it is a check at level ask for a reason, saying the claim is out of time. [India] | `01-300` |
| SEC-ITS-R-021 | The system must not invent an EDF, refund or bank reference; references are stored only from the issuing system (firm point 4). | Design decision: firm point 4 |

### Exchange control declarations

| Id | Requirement | Basis |
|---|---|---|
| SEC-ITS-R-022 | [core] The report service must build a monthly EDF list of export invoices with due dates by service type, showing for each whether an EDF must be filed or is deemed filed from the exporter's status, invoice date and the parameter remittance value. [India] | `08-117`, `08-118`, `S-ITS-023`, `S-ITS-038` |
| SEC-ITS-R-023 | Advances must appear by the month the service invoice is raised. [India] | `08-119` |
| SEC-ITS-R-024 | A receipt through a PA-CB above the parameter limit per transaction is a check at level warn. [India] | `S-ITS-027` |
| SEC-ITS-R-025 | A receipt must be matched to invoices with its bank reference; an unmatched receipt stays in a holding account and keeps its date. | Design decision: rule F6 |
| SEC-ITS-R-026 | When any export proceeds are overdue more than a year past the due date or extension, every new export of the business, to any customer, without full advance or an irrevocable letter of credit is a check at level ask for a reason. [India] | `S-ITS-025` |

### Foreign spend and withholding

| Id | Requirement | Basis |
|---|---|---|
| SEC-ITS-R-027 | A service purchase from a supplier outside India must raise the reverse charge entry and self-invoice draft, including card payments imported from statements. [India] | `S-ITS-019` |
| SEC-ITS-R-028 | The tax date must follow the time of supply rule, with the associated enterprise variant. [India] | `01-057` |
| SEC-ITS-R-029 | Reverse charge tax must be paid from cash; a proposal to set it against credit is a check at level ask for a reason, saying that the law does not allow it and the portal will not accept it. [India] | `S-ITS-036` |
| SEC-ITS-R-030 | A self-invoice past the parameter days is a check at level warn; from the e-invoicing start date a covered taxpayer must register it, and one without a reference number is a check at level ask for a reason, saying it is not treated as an invoice. [India] | `01-059`, `07-161`, `S-ITS-042` |
| SEC-ITS-R-031 | Each foreign payment must record the nature of payment and the taxability decision with its author; none is a check at level ask for a reason. [India] | `S-ITS-028`, `S-ITS-030` |
| SEC-ITS-R-032 | A treaty rate with no residency certificate or Form 41 on file is a check at level ask for a reason. [India] | `S-ITS-029` |
| SEC-ITS-R-033 | The remittance file must produce the data for Forms 145 and 146. It must not mark them filed without the portal's acknowledgement. [India] | `S-ITS-031` |
| SEC-ITS-R-034 | Where tax is borne by the payer, the gross-up must be shown and posted to expense. | Design decision: cost is the grossed amount |

### Tax credit, group and people

| Id | Requirement | Basis |
|---|---|---|
| SEC-ITS-R-035 | Foreign tax withheld must be an open item by country, invoice and tax year until credited or written to expense. One amount must never be both. | `S-ITS-035`; Design decision: firm point 5 |
| SEC-ITS-R-036 | The credit working must take the lower of Indian tax on the income and foreign tax, and show the date Form 44 is due and whether an accountant must verify it. [India] | `S-ITS-034`, `S-ITS-035` |
| SEC-ITS-R-037 | Tax deducted by Indian customers must be expected from the item's nature, the difference from the actual deduction listed, and the actual posted. Each deduction posted must stay open by customer, TAN where known, invoice and quarter until it is matched to the tax credit statement downloaded from the tax portal; after each quarter's statement the system must list deductions in the books that are missing or lower in the statement, with the customer to chase, and credits in the statement with no entry in the books. Claiming an unmatched deduction in the tax working is a check at level warn. [India] | `02-040` |
| SEC-ITS-R-038 | AE customers and vendors must be flagged and their transactions listed for Form 48. [India] | `05-125`, `05-126` |
| SEC-ITS-R-039 | For cost-plus contracts the margin on operating expense must be computed with a stated cost base, including group stock option cost, and compared with the parameter. [India] | `S-ITS-032` |
| SEC-ITS-R-040 | The option schedule must charge expense over vesting, reverse forfeitures and hold value at grant. | `04-105` |
| SEC-ITS-R-041 | A deferred perquisite tax must be stored per employee and allotment with its trigger dates; the earliest of the parameter months, sale or leaving must raise it in payroll, once. Deferral is offered by default only when the incorporation date, the board certificate and the turnover are recorded and within the parameters; using it without them is a check at level ask for a reason. [India] | `S-ITS-033`, `S-LIT-051`, `S-ITS-045` |
| SEC-ITS-R-042 | Capitalising development needs an approved project; a transfer without it is a check at level ask for a reason by default, and the entity may raise it to ask for approval. | `04-078`, `04-102` |

### Channels, currency and reports

| Id | Requirement | Basis |
|---|---|---|
| SEC-ITS-R-043 | Each gateway or marketplace must have a clearing account; payout, fee, fee tax, refund, withheld tax and reserve post separately, and an unexplained difference stays in clearing with an exception. | `08-094`, `08-095` |
| SEC-ITS-R-044 | A channel record must say who sells to the end user; revenue is gross where the business sells and net commission where it only agents, as the entity records. | Design decision: depends on the channel agreement |
| SEC-ITS-R-045 | Online sales must keep the location indicators used to decide the place of supply. [India] | `S-ITS-009` |
| SEC-ITS-R-046 | Period-end revaluation must cover open receivables, payables and foreign bank balances at a dated rate, reversible and repeatable without double posting. | `04-065`; Design decision: firm point 5 |
| SEC-ITS-R-047 | A closed exchange rate or a zero rate must not be used to compute an amount; the entry waits in a holding place. | Design decision: firm point 5 |
| SEC-ITS-R-048 | The reports listed above must filter by customer, project, currency and period and drill to entries. | Design decision: audit trail |

### Credit notes and domestic withholding

| Id | Requirement | Basis |
|---|---|---|
| SEC-ITS-R-049 | A credit note must not reduce output tax past the parameter cut-off, or for a registered customer whose credit reversal is not recorded; the note posts without tax until the condition is met, and a user choosing to reduce it earlier is a check at level ask for a reason, saying the law does not allow it. An unregistered customer needs a record that the tax was refunded or not passed on. [India] | `S-ITS-039`, `S-ITS-040` |
| SEC-ITS-R-050 | A purchase of a software licence from an Indian supplier must record the nature of payment and the expected tax deduction from parameters; none recorded is a check at level ask for a reason. [India] | `S-ITS-041` |

## Edge cases and scenarios

| No. | Situation | Treatment |
|---|---|---|
| 1 | Customer pays USD 9,950 against USD 10,000; the bank abroad kept a fee | Post the fee as a bank charge in rupees and settle the invoice; show the shortfall against the realisation record for the bank to close |
| 2 | Export unpaid at one year but the exchange control period was extended | The later date applies; record the extension (`S-ITS-014`) |
| 3 | Payment arrives after integrated tax was paid under R-015 | Settle the invoice. The tax paid stays in the holding account as a claim under review, never as income, and the system prompts a refund application. No text names a form for it, so recovery is the accountant's decision |
| 4 | A foreign customer turns out to be the company's own branch | Not an export; re-classify with a credit note or amendment and tax it (`S-ITS-002`) |
| 5 | A consumer abroad pays by an Indian card | Indicators conflict; keep them all and ask; do not decide by one |
| 6 | Annual plan cancelled in month five with a partial refund | J15 for the unused part; any kept fee is revenue if the contract gives the right |
| 7 | A multi-year prepayment spans a rate change | Tax by the time of supply at billing or receipt; revenue schedule is unaffected |
| 8 | Cloud bill charged to a director's personal card | Record the reimbursement; reverse charge depends on who the recipient is, so ask || 9 | Marketplace payout nets refunds from an earlier month | Credit notes first, then the payout; never net revenue silently |
| 10 | Service invoice dated before 1 October 2026, money received after | No EDF is needed (`S-ITS-023`) |
| 11 | Advance for a fixed-price project never started | Keep as advance; refund with a refund voucher and tax reversal under the return rules |
| 12 | Customer disputes a milestone already recognised | Keep revenue if the right still exists; otherwise reverse to unbilled or deferred with a reason |
| 13 | Employee leaves with unvested options | Reverse the charge on the unvested part (`04-105`) |
| 14 | Treaty certificate arrives after tax was deducted at the higher rate | Keep the deduction as posted; record a correction only through the tax return process |
| 15 | Rupee-invoiced export to a foreign customer paid from a non-resident rupee account | Use the twelve-month period (`S-ITS-024`); check the permitted basis (`S-ITS-001`) |
| 16 | Staff seconded by a foreign group company, or hired through an employer of record abroad | Ask who controls and pays the person. By default draft a reverse charge line on the full charge, at level warn |

## Not verified and open questions

- Whether the ₹10 lakh declaration test looks at the invoice or at each instalment is not stated in terms; the default tests the invoice value. (needs adviser)
- Whether the nine-month realisation period shortens invoices open on 1 October 2026 is not stated; the default keeps the old period with an early reminder, to be confirmed with the bank. (needs adviser)
- How tax paid on an unrealised export is recovered when the money arrives has no named procedure; it stays as a claim under review with a prompt to apply for refund. (needs adviser)
- Whether surcharge and cess are added to a treaty rate is disputed; the default adds none, with a warning. (unsettled law)
- Whether a cloud subscription from abroad is royalty, a technical fee or neither depends on the contract and treaty; the payment stays unresolved until a person records the decision. (needs adviser)
- Whether secondment and employer-of-record charges from abroad are a taxable service depends on who the employer is; the default drafts reverse charge with a warning. (needs adviser)
- Reporting by software technology park and special economic zone units is not built in; a unit records its own due dates as tasks until its needs are studied. (needs user research)
## Verification

Checked independently on 27 December 2026. Statutory claims (statute, rate, threshold, deadline, licence, register) re-opened: 37. Confirmed: 35. Corrected: 2. Unconfirmed: 0. The RBI site refused automated reading, so exchange control points rest on reproductions.

Several confirmations rest on secondary sources only: the exchange control periods and thresholds, the payment aggregator limit, the non-resident rate and treaty documents, the software ruling, the safe harbour margin, the option deferral and Form 44.

Corrections that changed a figure or a rule:

- `S-ITS-023`: the export declaration threshold does not cover export advances, and no declaration is needed for invoices before 1 October 2026.
- `S-ITS-035`: accountant verification of Form 44 also applies to non-companies with foreign tax of ₹1,00,000 or more.
- Outside the claim values: the restriction on overdue exporters covers every new export, not only exports to the late customer.

Claims added: `S-ITS-038` to `S-ITS-042`. Requirements added: SEC-ITS-R-049 and SEC-ITS-R-050. All worked journals were added up and balance.

On 28 December 2026 the open points were taken up again. The exchange control amendment was read on the Reserve Bank's mobile site, and rules 34, 46, 89, 91 and 96A in the CBIC text. The treaty document rule, safe harbour, option deferral and start-up conditions were read in the Gazette. Two points were replaced: provisional refund orders are now law, and the start-up turnover limit is ₹300 crore. The customer country's own tax on digital services, and tax holidays for special economic zones, are outside this page.

## Sources

### Primary

- [IGST Act, consolidated to 2025](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)
- [Finance Act, 2026, copy](https://cdn.taxo.online/wp-content/uploads/2026/03/FinanceAct2026.pdf)
- [CGST Rules consolidated to September 2021](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)
- [Notification 12/2024-Central Tax](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf)
- [Notification 10/2017-Integrated Tax (Rate)](https://gstcouncil.gov.in/sites/default/files/2024-02/10-reverse_charge-igst-01.04.2019.pdf)
- [Notification 11/2017, union territory consolidated copy](https://gstcouncil.gov.in/sites/default/files/2024-02/consolidated_notification_ugst_11.pdf)
- [CGST Act, 2017](https://www.gstcouncil.gov.in/sites/default/files/2024-04/annexure-3_cgst-act_2017.pdf)
- [57th GST Council recommendations](https://gstcouncil.gov.in/sites/default/files/2026-10/press_release_0.pdf)
- [RBI FAQ on the 2026 export and import regulations](https://www.rbi.org.in/CommonPerson/english/Scripts/FAQs.aspx?Id=3961)
- [DGFT e-BRC FAQ](https://content.dgft.gov.in/Website/DGFT%20FAQs%20on%20Self-Certification%20of%20eBRC.pdf)
- [Income tax form mapping guide](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/Guide%20to%20IT%20Act%202025%20forms.pdf)

### Product documentation

- [Zoho Books project billing](https://www.zoho.com/in/books/help/projects/functions.html)
- [ERPNext project costing](https://docs.frappe.io/erpnext/project-costing)
- [Chargebee revenue journals](https://www.chargebee.com/docs/revrec/revrec-premium/revrec-premium-understanding-journal-entries)
- [Razorpay settlement reconciliation](https://razorpay.com/docs/api/settlements/fetch-recon/)

### Secondary

- [FEMA amendment of 22 September 2026, reproduction](https://taxguru.in/rbi/foreign-exchange-management-export-import-goods-services-amendment-regulations-2026.html)
- [RBI FAQ on the 2026 regulations, reproduction](https://taxguru.in/rbi/rbi-faqs-fema-export-import-regulations-2026-clarify-edf-filing-reporting.html)
- [Export declaration threshold, second amendment](https://taxguru.in/rbi/rbi-relaxes-edf-filing-idpms-reporting-services-rs-10-lakh-threshold-october-2026.html)
- [Credit note time limit analysis](https://taxguru.in/goods-and-service-tax/analysis-amendment-section-34-2-cgst-act-2017-finance-bill-2025.html)
- [Finance Act 2025 commencement notification, reproduction](https://taxguru.in/goods-and-service-tax/gst-amendments-finance-act-2025-effective-oct-1-2025-notified.html)
- [FEMA export and import regulations note](https://ksmg.co/insights/fema/fema-export-import-regulations-2026)
- [Payment aggregator limit note](https://www.serviceexportguide.com/blog/pa-cb-transaction-limit-export)
- [Tax on payments to non-residents](https://krystal7.com/insights/tds-on-payments-to-non-residents)
- [Software payments and tax deduction](https://www.casahuja.com/2026/12/software-payments-in-2026-when-tds.html)
- [IT services safe harbour note](https://casaurabhkhatri.com/analysis/transfer-pricing-2026-safe-harbour-analysis/)
- [Option tax deferral note](https://www.pvtltd.co/insights/esop-tax-deferral-ita-2025-60-month-rule)
- [Foreign tax credit note](https://rdatax.in/blog/foreign-tax-credit-form-44-rule-76)
