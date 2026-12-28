---
title: "Services and professional firms"
description: "What the platform must do for IT and software firms, agencies, consultants, chartered accountants, law firms, architects, staffing and facility firms and freelancers in India."
sidebar:
  order: 9
---

[pack] SEC-SVC requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. See [operation owners](#what-the-pack-contains) for [module: trade], [module: assets and projects], [module: payroll and HR]. Apply the [layer map](/product/layer-map/) across channels.

This sector pack sits on the finance core. It adds account bindings, master fields, document templates, parameter references, registers and reports. It does not change the kernel. The law is stated as at 27 December 2026. Points that could not be confirmed are listed under [Not verified and open questions](#not-verified-and-open-questions).

Terms used on this page:

| Term | Meaning |
|---|---|
| Engagement | One agreed piece of work for a client: a project, matter, audit, retainer or deployment |
| Retainer | Money agreed or received in advance for work to be done, or a fixed periodic fee |
| Unbilled revenue | Work performed and earned that is not yet invoiced |
| Deferred revenue | Money billed or received for work not yet performed |
| Pure agent | A supplier who pays a third party on the client's behalf and recovers only the actual amount, meeting the GST conditions |
| LUT | Letter of undertaking, which allows export or special economic zone supply without paying integrated tax |
| EDF | Export declaration form filed for foreign exchange reporting |
| TDS | Tax deducted at source |

## Who this covers

The size, structure and visit columns are common practice, not sourced.

| Sub-type | Typical structure | Who keeps the books | Accountant visits |
|---|---|---|---|
| IT and software services, SaaS | Company or LLP, often one office plus remote staff, export clients | In-house accountant | Monthly review, quarterly filings |
| Marketing and design agency | Company, LLP or proprietor; heavy third-party spend for clients | Accounts executive | Monthly |
| Consultants | Proprietor, LLP or company | Owner or part-time clerk | Monthly or quarterly |
| Chartered accountant firm | Proprietor or partnership, branches | Office staff under a partner | Partner reviews |
| Law firm or advocate | Individual or partnership of advocates | Clerk | Quarterly |
| Architects and interior designers | Proprietor or partnership; long projects in stages | Office accountant | Monthly |
| Staffing and facility management | Company; many deployed workers at client sites | Accounts and payroll team | Continuous |
| Security agency | Proprietor, firm or company | Accounts and payroll team | Monthly |
| Freelancer | Individual | Self | Around return dates |

## How money moves

~~~mermaid
flowchart TD
  E["Engagement letter or contract"] --> R["Retainer or advance"]
  E --> W["Time, milestones, deployed staff, expenses"]
  W --> U["Unbilled revenue at month end"]
  R --> I["Tax invoice"]
  U --> I
  I --> C["Client pays net of TDS"]
  C --> B["Bank reconciliation"]
  C --> T["TDS receivable"]
  T --> S["Match with annual tax statement"]
  I --> X["Export: realisation and EDF tracking"]
  I --> G["GSTR-1 and GSTR-3B"]
~~~

| Finance event | Source document | How often | Who does it |
|---|---|---|---|
| Time and expense capture | Timesheet, expense claim | Daily or weekly | Staff, approved by manager |
| Advance or retainer receipt | Receipt voucher | As received | Accounts |
| Billing | Tax invoice, export invoice, bill of supply | Monthly, on milestone, or on completion | Accounts, approved by partner |
| Collection | Bank statement, client's deduction advice | Daily | Accounts |
| TDS certificate and statement match | Form 131, Form 168 (`02-100`, `S-SVC-007`) | Quarterly | Accountant |
| Deployed staff payroll | Payroll register, attendance from client | Monthly | Payroll |
| Vendor and subcontractor bills | Bill, self-invoice for reverse charge | As received | Accounts |
| Revenue cut-off | Unbilled and deferred schedules | Month end | Accountant |
| Partner remuneration, interest, drawings | Partnership or LLP deed, journal | Monthly or year end | Partner, accountant |

## Masters and documents

### Fields beyond the core

| Master | Field | Why |
|---|---|---|
| Client | Country, location for place of supply, SEZ unit or developer flag, business or non-business (for legal services), body corporate or partnership, TDS section and expected rate, currency | Tax determination |
| Engagement | Type (time and material, fixed fee, milestone, retainer, subscription, deployment), billing rules, rate card, cap, revenue method, start and end, property location if any, partner in charge | Billing and revenue |
| Service item | Service classification code, tax class, income account, whether composite | Rates and returns |
| Employee | Cost rate, billable rate, deployment client and site | Margin and staffing bills |
| Vendor | Body corporate flag, advocate flag, non-resident flag, MSME status | Reverse charge and payment limits |
| Partner | Working or not, deed clauses, remuneration and interest terms with effective dates | Deduction limits and TDS |
| Reimbursable line | Recovery basis: pure agent, part of value, or not recoverable; authorisation reference | GST value |
| Bank account | Own, or client money account | Segregation |

The classification list includes contract staffing services as 998513 (`S-SVC-023`).

### Documents and what they must print

| Document | When | Points |
|---|---|---|
| Tax invoice | Taxable supply | Core GST fields (`01-062`, `01-064`). For services, normally within 30 days of supply (`01-061`) |
| Export or SEZ invoice | Zero-rated supply | The endorsement for supply under LUT or with tax paid (`01-294`) |
| Receipt voucher | Advance taken | Amount, rate, tax, place of supply, reverse charge (`01-066`) |
| Refund voucher | Advance returned without a supply | Refers to the receipt voucher (`01-067`) |
| Self-invoice and payment voucher | Reverse charge on an unregistered or foreign supplier | Self-invoice within 30 days of receipt (`01-059`) |
| Credit note | Fee reduced or disputed | Links to the invoice; time limit applies (`01-070`) |
| Expense statement | Recoveries | Pure-agent amounts shown separately (`11-036`) |
| Proforma or fee note | Request for money | Not a tax document. Design: it posts no journal |

## Accounting treatment

### Chart-of-accounts overlay

Start from the services overlay in the [chart of accounts library](/core/chart-of-accounts/).

| Account to enable or add | Core group | Note |
|---|---|---|
| Unbilled conditional rights, accrued service revenue | Contract assets | Two accounts: right conditional on more work, and earned but not billed |
| Customer advances and deferred revenue | Contract liabilities | Per engagement |
| Recoverable from client (pure agent) | Advances | Never income or expense |
| Client money bank and client funds payable | Restricted deposits; other current liabilities | Balances must agree |
| TDS suffered, split by tax year | Income tax | Ties to the annual statement |
| Consulting, subscription, implementation, staffing and export fees | Revenue from operations | Export separate from domestic |
| Reimbursement income | Revenue from operations | Recoveries that form part of value |
| Deployed staff cost, subcontractor cost, client media cost | Expenses | By engagement |
| Partner remuneration, interest on partner capital | Expenses | Firm and LLP only |
| Exchange gain and loss | Other income, other expenses | Realised and unrealised |

### Revenue timing

Under AS 9, service revenue is recognised as the service is performed, by the proportionate completion method or the completed service contract method (`S-SVC-008`). Completed service contract recognises only on completion or substantial completion (`S-SVC-009`). Where collection is not reasonably certain, recognition is postponed (`S-SVC-010`). Ind AS 115 entities follow the contract-liability and over-time tests (`08-186`, `08-187`). Design: each engagement carries one method, chosen by the accountant, and billing does not decide revenue by itself.

A services business holds little or no stock. Software or goods resold use the inventory module.

### Dimensions

Engagement (the core project dimension), client, partner in charge, service line, branch or registration, and cost centre for deployed staff.

### Worked journals

Rupee figures are illustrations. Rates are parameters; see the GST and income tax sections. All supplies are within one state unless stated.

**1. Retainer received, ₹1,18,000 including GST**

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹1,18,000 | |
| Customer advances | | ₹1,00,000 |
| Output CGST | | ₹9,000 |
| Output SGST | | ₹9,000 |

**2. Milestone invoice of ₹2,00,000 plus GST, absorbing that retainer**

| Account | Debit | Credit |
|---|---|---|
| Trade receivables | ₹1,18,000 | |
| Customer advances | ₹1,00,000 | |
| Output CGST (advance tax adjusted) | ₹9,000 | |
| Output SGST (advance tax adjusted) | ₹9,000 | |
| Consulting fees | | ₹2,00,000 |
| Output CGST | | ₹18,000 |
| Output SGST | | ₹18,000 |

**3. Client pays the balance after deducting ₹10,000**

The deducted amount is taken from the client's advice, never computed as a balancing figure. Here the client deducted only on this payment. A client who also deducts when paying the retainer sends less in journal 1, and the difference is booked to TDS suffered there in the same way.

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹1,08,000 | |
| TDS suffered | ₹10,000 | |
| Trade receivables | | ₹1,18,000 |

**4. Month end: ₹3,50,000 of time worked, not yet billed**

| Account | Debit | Credit |
|---|---|---|
| Accrued service revenue | ₹3,50,000 | |
| Consulting fees | | ₹3,50,000 |

**5. The same work is invoiced next month**

| Account | Debit | Credit |
|---|---|---|
| Trade receivables | ₹4,13,000 | |
| Accrued service revenue | | ₹3,50,000 |
| Output CGST | | ₹31,500 |
| Output SGST | | ₹31,500 |

**6. Government fee of ₹15,000 paid as pure agent, then billed with a ₹20,000 fee**

| Account | Debit | Credit |
|---|---|---|
| Recoverable from client (pure agent) | ₹15,000 | |
| Bank | | ₹15,000 |

| Account | Debit | Credit |
|---|---|---|
| Trade receivables | ₹38,600 | |
| Consulting fees | | ₹20,000 |
| Output CGST | | ₹1,800 |
| Output SGST | | ₹1,800 |
| Recoverable from client (pure agent) | | ₹15,000 |

**7. Travel of ₹8,000 recharged without pure-agent status**

| Account | Debit | Credit |
|---|---|---|
| Trade receivables | ₹9,440 | |
| Reimbursement income | | ₹8,000 |
| Output CGST | | ₹720 |
| Output SGST | | ₹720 |

**8. Export of USD 10,000 under LUT, booked at ₹85.00, realised at ₹86.20, bank charge ₹1,000 plus GST**

| Account | Debit | Credit |
|---|---|---|
| Export receivables | ₹8,50,000 | |
| Export service fees | | ₹8,50,000 |

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹8,60,820 | |
| Bank charges | ₹1,000 | |
| Input CGST | ₹90 | |
| Input SGST | ₹90 | |
| Export receivables | | ₹8,50,000 |
| Exchange gain | | ₹12,000 |

**9. Year-end restatement: USD 5,000 open at ₹85.00, closing rate ₹84.40**

| Account | Debit | Credit |
|---|---|---|
| Exchange loss (unrealised) | ₹3,000 | |
| Export receivables | | ₹3,000 |

**10. Cloud service bought from abroad for ₹1,00,000, reverse charge**

| Account | Debit | Credit |
|---|---|---|
| Software subscription expense | ₹1,00,000 | |
| Input IGST | ₹18,000 | |
| Foreign vendor | | ₹1,00,000 |
| IGST payable on reverse charge | | ₹18,000 |

Income tax withheld on the foreign payment is a separate line. The vendor master holds one of three answers: not taxable under a treaty with the evidence on file, royalty, or technical fee. The default is unresolved, which posts the bill and warns before payment (see [tax deducted](#tax-deducted-by-clients-and-by-the-firm)).

**11. Staffing invoice: wages ₹10,00,000, employer contributions ₹1,30,000, fee ₹80,000**

The deployed workers are the agency's own employees, so the full amount is the value of supply in this design.

| Account | Debit | Credit |
|---|---|---|
| Trade receivables | ₹14,27,800 | |
| Staffing fees | | ₹12,10,000 |
| Output CGST | | ₹1,08,900 |
| Output SGST | | ₹1,08,900 |

The client deducts 2% on ₹12,10,000, the value without the GST shown separately (`S-LIT-004`):

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹14,03,600 | |
| TDS suffered | ₹24,200 | |
| Trade receivables | | ₹14,27,800 |

**12. Deployed staff payroll**

| Account | Debit | Credit |
|---|---|---|
| Deployed staff wages | ₹10,00,000 | |
| Employer contributions | ₹1,30,000 | |
| Net pay payable | | ₹8,80,000 |
| Statutory dues payable | | ₹2,50,000 |

**13. Annual software subscription of ₹1,20,000 billed in advance, then one month earned**

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹1,41,600 | |
| Deferred revenue | | ₹1,20,000 |
| Output CGST | | ₹10,800 |
| Output SGST | | ₹10,800 |

| Account | Debit | Credit |
|---|---|---|
| Deferred revenue | ₹10,000 | |
| Subscription revenue | | ₹10,000 |

**14. Partner remuneration of ₹1,00,000 credited, tax deducted at 10%**

| Account | Debit | Credit |
|---|---|---|
| Partner remuneration | ₹1,00,000 | |
| Partner current account | | ₹90,000 |
| TDS payable, partners | | ₹10,000 |

**15. Client money: ₹2,00,000 received for expenses, ₹1,80,000 spent, ₹20,000 applied to fees with written consent**

| Account | Debit | Credit |
|---|---|---|
| Client money bank | ₹2,00,000 | |
| Client funds payable | | ₹2,00,000 |

| Account | Debit | Credit |
|---|---|---|
| Client funds payable | ₹1,80,000 | |
| Client money bank | | ₹1,80,000 |

| Account | Debit | Credit |
|---|---|---|
| Client funds payable | ₹20,000 | |
| Bank (own) | ₹20,000 | |
| Client money bank | | ₹20,000 |
| Trade receivables | | ₹20,000 |

## GST

### Registration, rates and composition

| Point | Rule | Parameter and basis |
|---|---|---|
| Registration threshold | Aggregate turnover above ₹20 lakh, over ₹10 lakh in the special-category states | `gst.registration.threshold` (`01-003`, `01-204`) |
| Inter-state service suppliers | Relief from compulsory registration up to the same thresholds | `01-319` |
| Rate for professional, technical and business services | 9% central tax, 18% in all | `gst.rate` by code and date (`S-SVC-020`, `S-SVC-021`) |
| Support services not listed elsewhere (heading 9985) | 9% central tax, 18% in all; not changed by the 2025 and 2026 amendments read | `S-SVC-022`, `S-LGS-017`, `S-LGS-021` |
| Composition | A conditional scheme for suppliers outside goods composition with prior turnover up to ₹50 lakh, 3% central component | `01-013` |
| Return frequency | Quarterly returns with monthly payment are optional up to ₹5 crore | `01-016` |

### Time of supply and advances

Services are taxed at the earlier of payment, including an advance, or timely invoice (`01-044`). This is why journal 1 carries tax. Continuous services are invoiced by the ascertainable due date, otherwise by receipt (`01-324`). Where the rate changes around a supply, the change-of-rate rule applies (`01-045`).

### Place of supply

| Case | Place of supply | Basis |
|---|---|---|
| Domestic service, general | Registered client's location; otherwise the address on record, else supplier | `01-039` |
| Architects, surveyors and other property work in India | Property location; recipient location if the property is abroad | `S-SVC-026` |
| Training and appraisal | Registered recipient location, or place of performance for unregistered | `01-366` |
| Events | Registered client location, otherwise event location | `01-367` |
| One party outside India | Specific exceptions first, then recipient location | `01-041`, `01-372` |
| Intermediary services | The separate supplier-location rule was omitted by the Finance Act, 2026 from 30 March 2026 | `01-287`, `S-LGS-057` |

Supply to or by an SEZ unit or developer is inter-state even within one state (`01-035`). Zero-rating covers authorised operations (`01-390`).

### Export of services

A service is an export only when the supplier is in India, the recipient is outside India, the place of supply is outside India, payment is in convertible foreign exchange or permitted rupees, and the two are not merely establishments of the same person (`01-292`). Circular 263/09/2026 accepts repatriable rupee accounts and permitted set-off (`S-LGS-095`, `S-SVC-029`, `S-SVC-030`). Ask for bank evidence of the account type. The 57th Council recommended removing the establishment condition and changing one place-of-supply rule; both need amendments to the IGST Act. The IGST (Amendment) Bill, 2026 carrying them passed the Lok Sabha on 24 December 2026 (`S-SVC-031`, `S-SVC-032`) and was approved by Parliament on 28 December 2026, to apply from 1 January 2027 (`S-LGS-058`, `S-SVC-036`). Assent and gazette publication were not found, so it is **not** treated as law on this date. The export tests are effective-dated rule-pack data: the changes are held as pending and switched on only when the gazette text is loaded.

A subscription sold to a consumer abroad follows the same tests: the place of supply is the recipient's location (`S-LGS-057`), so it is an export when the payment condition is met. Keep evidence of the buyer's country. Tax in that country is a separate setting.

| Route | What the system tracks |
|---|---|
| Under LUT, no tax | LUT for the financial year (`01-406`). Unpaid export: tax with interest falls due within 15 days after the later of one year from invoice or the foreign-exchange period, including extensions (`01-297`) |
| With tax paid, then refund | Available only as the notified route allows (`01-293`) |
| Refund of unused credit | Formula on zero-rated turnover, counting advances correctly (`01-392`); time limit of two years from the relevant date (`01-300`) |

### Foreign exchange reporting

| Point | Rule | Basis |
|---|---|---|
| Framework | A new export and import framework started in October 2026; transactions already under way stay under the old one | `08-113`, `08-114` |
| Realisation | Nine months from invoice for services; twelve months where invoiced or settled in rupees | `S-SVC-027`, `S-SVC-028` |
| Software declaration | The SOFTEX form is discontinued | `08-116` |
| EDF for software | Within 30 days after the end of the invoice month | `08-117` |
| EDF for other services | That date, or on or before receipt of payment | `08-118` |
| Advances | EDF timing runs from the month of the later invoice | `08-119` |
| Deemed EDF | A resident individual is deemed to have submitted the EDF on giving the bank the details needed to credit the receipt; other services exporters get the same treatment only for a remittance of not more than ₹10 lakh | `S-SVC-037`, `08-115` |

### Reverse charge

| Supply received or made | Treatment | Basis |
|---|---|---|
| Legal services by advocate or advocates' firm to a business entity | Recipient pays | `S-SVC-016` |
| Legal services to a non-business entity or a small business entity | Exempt | `S-SVC-017` |
| Security personnel from a supplier that is not a body corporate, to a registered person | Recipient pays | `S-SVC-018` |
| Manpower supply | Not the same as security service; do not apply the security rule | `S-SVC-019` |
| Service from a foreign supplier with Indian place of supply | Recipient pays; self-invoice | `11-026`, `01-059` |

Reverse-charge tax is paid in cash (`01-233`) and reported as imports or other reverse-charge credit in GSTR-3B (`01-403`).

### Pure agent

Exclusion from value needs all of these: contractual appointment as agent (`11-022`); no title held or intended in what is procured (`11-023`); the client authorises the third-party payment (`11-035`); the payment is shown separately on the invoice (`11-036`); and the procurement is in addition to the firm's own service (`11-037`). Failing any one, the amount is part of the taxable value (`11-034`).

### Input credit and special documents

- Blocked items such as food, health and club costs need review (`01-215`). The 57th Council recommended relaxing several of these. Parliament approved the bill on 28 December 2026 with a proposed start of 1 April 2027 (`S-LGS-058`); the current list stays until the gazette is loaded.
- A buyer who has not paid a supplier within 180 days reverses the credit (`01-225`).
- Government and other notified clients may deduct GST TDS: 2% in all, above the contract value limit (`01-182`, `01-268`). The deductee claims it in the cash ledger (`01-187`).
- E-invoicing applies above the turnover test (`01-084`). From 1 January 2027 covered taxpayers also report reverse-charge receipts from unregistered persons and imports of services (`01-309`). Those with turnover of ₹10 crore or more have a 30-day reporting window (`01-103`).
- Advances without invoices go in GSTR-1 table 11A (`11-075`). Exports and SEZ supplies go in table 6, which maps to GSTR-3B 3.1(b) (`01-388`).

## Income tax and other levies

The Income-tax Act, 2025 applies from 1 April 2026. Earlier periods keep old sections and forms (`02-001`, `02-003`).

### Tax deducted by clients and by the firm

| Payment | Rate and limit | Basis |
|---|---|---|
| Professional fees, section 393 (old 194J) | 10%, above ₹50,000 in the year | `02-040` |
| Technical services that are not professional, and specified cases | 2% | `02-040` |
| Work contract, including manpower supply (old 194C) | 1% individual or HUF contractor, 2% others; above ₹30,000 single or ₹1,00,000 aggregate | `02-038`, `S-SVC-001` |
| Payments by individuals and HUFs outside the main duty (old 194M) | 2% above ₹50 lakh | `02-039` |
| Firm to partner (old 194T) | 10% above ₹20,000 | `02-075` |
| No valid PAN | Higher rate | `02-113` |
| Royalty or technical fee to a non-resident | 20% plus surcharge and cess, or a treaty rate with evidence | `S-ITS-028`, `S-LIT-025` |

The base leaves out GST where it is shown separately on the bill or in the contract; otherwise the whole amount is the base (`S-LIT-004`, `S-LIT-002`). Parameter `tds.base_excludes_gst`, default true for services to residents. A reimbursement is left out only when it is billed separately with proof of the actual cost.

A treaty rate needs the vendor's residence certificate and Form No. 41 for the tax year (`S-LIT-025`); without them the system warns and uses the domestic rate.

Parameters: `tds.rate` and `tds.threshold` by nature of payment and date. "Professional services" is a defined list (`S-SVC-002`). A manpower contract is "work" from 1 April 2026, so staffing bills must not default to the 10% professional rate (`S-SVC-001`).

### Credit and reconciliation

The annual statement is Form 168 from tax year 2026-27; Form 26AS and AIS cover earlier years (`S-SVC-006`, `S-SVC-007`, `02-009`). The client's certificate is Form 131 (`02-100`), due within 15 days of the statement due date (`02-102`). Quarterly statements are due 31 July, 31 October, 31 January and 31 May (`02-095`). Usual causes of a missing credit are a wrong PAN, tax not deposited or filed, mismatched details or a different tax year (`S-SVC-035`).

### Presumptive taxation, books, audit and advance tax

| Point | Rule | Basis |
|---|---|---|
| Presumptive for specified professions, section 58 (old 44ADA) | Resident individual or non-LLP firm, receipts up to ₹50 lakh, or ₹75 lakh if cash is at most 5%; income is the higher of 50% and the amount claimed | `02-128` |
| Who must keep books | Every specified profession; the list includes IT and company secretary | `S-SVC-003`, `S-SVC-004` |
| Which books | Day-to-day cash book, journal, ledger, issued bills and expense evidence | `02-317`, `02-318` |
| Retention | Seven tax years from the year end | `02-321` |
| Electronic records | Accessible in India, daily backup on servers in India | `02-320` |
| Audit of a profession | Gross receipts above ₹50 lakh, or a lower-than-presumptive claim | `02-131` |
| Advance tax | Presumptive taxpayers pay all by 15 March | `02-124` |

### Partners' remuneration and interest

A firm (including an LLP) deducts working partners' remuneration only if the deed authorises it, up to the higher of ₹3,00,000 or 90% of book profit on the first ₹6,00,000, and 60% on the balance; interest to partners up to 12% simple a year (`S-SVC-005`, `04-126`, `04-130`). Under the LLP Act default terms, partners take no remuneration (`04-017`), so the deed or agreement must be on file.

### Cash limits

Receipts of ₹2 lakh or more from a person in a day, a transaction or an event must be by non-cash means (`02-137`). Loans and deposits of ₹20,000 or more have their own test (`02-138`). Expense paid in cash above ₹10,000 a day per payee is disallowed (`02-139`).

### State levies

Professional tax on the firm's staff and on the professional depends on the state; rates are state-pack data. Final state rules under the labour codes also differ by state (`S-LIT-059`); a state with no gazette link shows as not loaded.

## Licences, registers and regulators

| Item | What it changes in software | Basis |
|---|---|---|
| Client money account (advocates) | Ledger per client with receipts, expenses and fee debits, each marked fee or expense; client notified; no loans from client funds | `S-SVC-012` to `S-SVC-015` |
| Client money account (chartered accountants) | Client money other than fees, or money to be spent shortly, is kept in a separate bank account and used within a reasonable time. The same client money ledger serves | `S-SVC-038` |
| Contract-labour licence | Manpower supply contractors with 50 or more contract workers need one; store number and validity | `S-SVC-024`, `S-SVC-025` |
| MSME payment limit | A registered micro or small supplier is paid by the agreed date, at most 45 days; late payment affects deduction | `02-214`, `02-134` |
| LUT | Reference and financial year printed on export invoices | `01-406` |
| LLP books | Partner-wise contribution records, kept eight years | `02-300` |

## Branches, chains and franchises

A firm with offices in several states registers in each state where it is liable and picks the supplying office for every invoice; internal services between registrations are cross-charged (see [organisation patterns](/multi-entity/patterns/), pattern 5). Related firms and companies keep separate books and invoice each other (patterns 7 and 9). Branch or partner profit sharing is a management report on the branch and partner dimensions; it does not move money until the deed's appropriation is posted. A network or franchise arrangement (for example a brand-sharing alliance) is booked as royalty or fee by whoever controls the client supply.

## Reports owners and accountants expect

| Report | Question it answers | How often |
|---|---|---|
| Unbilled work by engagement and age | What have we earned and not billed? | Weekly |
| Retainer and deferred revenue balances | How much work do we still owe? | Monthly |
| Realisation and utilisation by person | What rate did we earn after write-offs? (common practice, not sourced) | Monthly |
| Engagement margin | Which clients and matters make money? | Monthly |
| Receivables ageing with TDS expected | What cash is really due? | Weekly |
| TDS books against Form 168 | Which credits are missing? | Quarterly |
| Export realisation and EDF tracker | Which invoices are near a time limit? | Weekly |
| LUT and refund working | Can credit be claimed back? | Monthly |
| Client money reconciliation | Does the client bank equal client funds payable? | Daily or weekly |
| Partner capital and current statement | What does each partner have? | Monthly |
| Presumptive and audit limit watch | Are we near ₹50 lakh or ₹75 lakh? | Monthly |

## Pain points and tools in use today

Context only.

- Firms track time and bill it from project tools; hours and fixed-fee billing are both common (`08-097`, `08-098`, `08-203`).
- Zoho Books applies a paid retainer to pending invoices (`S-SVC-033`) and prompts for unbilled expenses when invoicing (`S-SVC-034`).
- Subscription tools separate billing from recognition through a clearing account (`08-169`, `08-286`).
- Tax credit mismatches are a recurring chore (`S-SVC-035`).

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| Services chart overlay and engagement dimension | [core] · sector configuration | Chart overlay | Day one |
| Client, engagement and partner fields | [core] · sector configuration | Field definitions | Day one |
| Time and expense capture | [module: assets and projects] | Standard settings | Day one |
| Billing by time, milestone, retainer, subscription | [core] [module: trade] · sector configuration | Account bindings | Day one |
| Unbilled and deferred schedules | [core] | Account bindings | Day one |
| Rate and reverse-charge tables | [core] · India statutory pack, sector configuration | Rule-pack parameter | Day one |
| Export invoice, LUT and EDF tracker | [core] · sector configuration | Document template, register | Day one |
| Form 168 and Form 131 matching | [core] · India statutory pack | Report, file map | Day one |
| Client money ledger | [core] · sector configuration | Register | Next |
| Staffing billing from attendance and payroll | [core] [module: payroll and HR] · sector configuration | Account bindings | Next |
| Partner remuneration and interest calculator | [core] · sector configuration | Report, job template | Next |
| Refund working for zero-rated supplies | [core] · India statutory pack | Report | Next |
| Agent skills: draft month-end unbilled, chase missing credits, flag realisation limits | [core] · sector configuration | Job template | Later |

## Requirements

"Must" states a requirement. Basis is claim ids or a design decision.

Checks on this page follow the [flexibility principle](/product/flexibility-principle/). Each names its level, and the entity may raise any of them for itself. An override is recorded (who, when, what the check said and any reason given) and shown on the exception list.

### Engagements and billing

| Id | Requirement | Basis |
|---|---|---|
| SEC-SVC-R-001 | Every engagement carries a billing type, currency, rate card, revenue method and partner in charge. Time booked before they are all set is accepted, with an exception until the engagement is completed. [decision SWEEP-SEC5-58] | Design decision: billing and revenue need them |
| SEC-SVC-R-002 | Approved time is billed once only: a billed entry is not billed again unless the invoice is cancelled. [decision SWEEP-SEC5-59] | Design decision: stops double billing |
| SEC-SVC-R-003 | Fixed-fee milestones record their acceptance evidence. Releasing the invoice without it is at level ask for a reason; approval is an option the entity may set. [decision SWEEP-SEC5-60] | Design decision: milestone billing needs proof |
| SEC-SVC-R-004 | A capped time-and-material engagement bills up to the cap by default and shows the excess as unbillable. Billing above the cap is a check at level warn. [decision SWEEP-SEC5-61] | Design decision: contract limit |
| SEC-SVC-R-005 | Write-downs of time must be recorded with reason and user, and never delete the time entry | Design decision: realisation reporting |
| SEC-SVC-R-006 | A proforma or fee note must post no journal and use a series separate from tax invoices | Design decision: not a tax document |
| SEC-SVC-R-007 [India] | The system must warn when a service invoice is not raised within the parameter period after supply, now 30 days | `01-061` |

### Advances, unbilled and deferred revenue

| Id | Requirement | Basis |
|---|---|---|
| SEC-SVC-R-008 [India] | An advance for a taxable service must raise a receipt voucher and book output tax in the period received | `01-044`, `01-066` |
| SEC-SVC-R-009 [India] | Applying an advance to an invoice must reverse the advance tax so tax is counted once | `01-044`, `11-075` |
| SEC-SVC-R-010 [India] | Returning an unused advance must issue a refund voucher referring to the receipt voucher | `01-067` |
| SEC-SVC-R-011 | Unbilled revenue must be accrued per engagement and cleared by the invoice that bills it, never netted against advances of another engagement | `04-060`, `S-SVC-008` |
| SEC-SVC-R-012 | Under completed service contract, no revenue posts by schedule before completion is marked. Posting it by hand earlier is a check at level warn. [decision SWEEP-SEC5-62] | `S-SVC-009` |
| SEC-SVC-R-013 | Where the accountant marks collection uncertain, revenue must be held in a deferred account and reported | `S-SVC-010` |
| SEC-SVC-R-014 | Subscriptions must be recognised by a schedule over the service period, with rounding residue in the last period | Design decision: to the paisa, sum equals billed value |

### Reimbursements and pure agent

| Id | Requirement | Basis |
|---|---|---|
| SEC-SVC-R-015 [India] | Each recoverable expense is classified as pure agent or part of value before invoicing. An unclassified one is treated as part of value, with an exception. [decision SWEEP-SEC5-63] | `11-034` |
| SEC-SVC-R-016 [India] | Pure-agent classification expects the contract appointment and authorisation reference, and recovery at actual cost. Using it without them, or above cost, is a check at level warn. [decision SWEEP-SEC5-64] | `11-022`, `11-035` |
| SEC-SVC-R-017 [India] | Pure-agent amounts must print on a separate line outside taxable value | `11-036` |
| SEC-SVC-R-018 [India] | Recoveries that are part of value must take the tax of the main service | `01-046`, `01-376` |

### GST determination

| Id | Requirement | Basis |
|---|---|---|
| SEC-SVC-R-019 [India] | Rates come by default from a dated table keyed by classification code, never from the item alone. Changing one by hand is a check at level warn. [decision SWEEP-SEC5-25] | `S-SVC-020`, `S-SVC-022` |
| SEC-SVC-R-020 [India] | Property-linked engagements ask for the property location and use it for place of supply. If it is not given, the recipient's location is used provisionally, with an exception. [decision SWEEP-SEC5-65] | `S-SVC-026` |
| SEC-SVC-R-021 [India] | The client's SEZ flag sets inter-state treatment by default. Changing it by hand is a check at level warn. [decision SWEEP-SEC5-25] | `01-035` |
| SEC-SVC-R-022 [India] | Purchases of legal services must trigger reverse charge when the business is a business entity above the exemption test | `S-SVC-016`, `S-SVC-017` |
| SEC-SVC-R-023 [India] | Security-personnel bills from non-body-corporate suppliers must trigger reverse charge; manpower bills must not | `S-SVC-018`, `S-SVC-019` |
| SEC-SVC-R-024 [India] | Import of services must create a self-invoice within the parameter period and book reverse-charge tax payable in cash | `01-059`, `01-233` |
| SEC-SVC-R-025 [India] | From the date in parameter `gst.einvoice.rcm_self_invoice.from` (1 January 2027), covered taxpayers must send self-invoices for imports of services and unregistered reverse charge to the invoice portal | `01-309` |

### Export and foreign currency

| Id | Requirement | Basis |
|---|---|---|
| SEC-SVC-R-026 [India] | An invoice is marked export by default only when recipient location, place of supply and currency pass the export tests; otherwise it is taxed. Marking export when they fail is a check at level warn. [decision SWEEP-SEC5-66] | `01-292` |
| SEC-SVC-R-027 [India] | Zero-rated invoicing without tax when no LUT is on file for that financial year is a check at level warn that shows the tax consequence. No LUT reference is made up. The system must also alert from 30 days before each financial year starts (a setting) until the new LUT reference is recorded, because an LUT lasts one financial year. [decision SWEEP-SEC5-67] | `01-406` |
| SEC-SVC-R-028 [India] | Each export invoice must carry a realisation due date from a dated parameter, with alerts 60 and 15 days before (alert days are settings) | `S-SVC-027`, `S-SVC-028` |
| SEC-SVC-R-029 [India] | The LUT unpaid-export date must be tracked separately from the realisation date | `01-297` |
| SEC-SVC-R-030 [India] | EDF due date must be computed from the invoice month and declaration type, and a receipt that meets the deemed-submission conditions (limit from a dated parameter) must close the item | `08-117`, `08-118`, `08-119`, `S-SVC-037` |
| SEC-SVC-R-031 [India] | Foreign remittance evidence must be linked to invoices, many to many, with unmatched amounts listed | `01-294` |
| SEC-SVC-R-032 | The GST exchange rate for a service must follow the generally accepted accounting principles rate at time of supply | `11-007` |
| SEC-SVC-R-033 | Open foreign-currency balances must be restated at closing rate with differences to profit and loss | `S-SVC-011`, `04-066` |

### Tax deducted by clients and by the firm

| Id | Requirement | Basis |
|---|---|---|
| SEC-SVC-R-034 [India] | A receipt short by deduction must record the amount, section and certificate expectation, not write it off | `02-040` |
| SEC-SVC-R-035 [India] | Expected deduction must be proposed from the nature of engagement: professional, technical, or work including manpower, on the value without separately shown GST. The amount in the client's advice is what posts; a difference is shown | `S-SVC-001`, `02-038`, `02-040`, `S-LIT-004` |
| SEC-SVC-R-036 [India] | The annual statement import must match by deductor TAN, period, section and amount, and list unmatched items both ways | `S-SVC-007`, `S-SVC-035` |
| SEC-SVC-R-037 [India] | Periods before tax year 2026-27 must use old form names and sections | `02-001`, `02-005` |
| SEC-SVC-R-054 [India] | The receivables follow-up list and the client statement must show, for each open invoice, the gross amount, the deduction expected (income tax and, for notified clients, GST deduction) and the net cash due, with the engagement and partner in charge. A receipt that is short of the net due must be classified at posting as tax deducted, agreed fee reduction, dispute, bank charge or still due; an unclassified shortfall stays on the receivable and on the exception list. | `02-040`, `01-182`; Design decision: firms chase the wrong amount and old invoices stay open for small unexplained differences |
| SEC-SVC-R-038 [India] | The firm's own deductions on contractors, professionals, rent and partners must be computed by the India pack with cumulative thresholds. A foreign vendor with no recorded tax position posts and warns before payment | `02-038`, `02-075`, `S-ITS-028`, `S-LIT-025` |

### Professions, partners and client money

| Id | Requirement | Basis |
|---|---|---|
| SEC-SVC-R-039 [India] | Books for a specified profession must give a daily cash book and be retained seven tax years | `02-318`, `02-321` |
| SEC-SVC-R-040 [India] | The system must warn at set percentages of the presumptive and audit receipt limits | `02-128`, `02-131` |
| SEC-SVC-R-041 [India] | Partner remuneration and interest must be checked against the deed and the deduction limits, showing the disallowed excess without blocking payment | `S-SVC-005`, `04-126` |
| SEC-SVC-R-042 | Each partner must have capital and current balances by party dimension | `02-300` |
| SEC-SVC-R-043 | Client money must sit in a restricted bank role with a per-client liability. A payment that would take a client below zero is a check at level ask for a reason by default. The screen states in plain words that the payment is more than the money held for that client, and the negative balance shows on the exception list. The reason, the user and the time are recorded and shown on the exception list, and the entity may raise the check to ask for approval or stop. [decision SWEEP-SEC5-68] | `S-SVC-012` |
| SEC-SVC-R-044 | Transfer from client money to fees expects a fee-or-expense tag and, where funds were for expenses, a stored written consent. A transfer without them is a check at level ask for a reason by default. The screen states in plain words that each receipt must be marked as fees or expenses, and that expense money cannot be moved to fees during proceedings without the client's written consent. The reason, the user and the time are recorded and shown on the exception list, and the entity may raise the check to ask for approval or stop. [decision SWEEP-SEC5-69] | `S-SVC-013` |
| SEC-SVC-R-045 | Every client-money movement must generate a client intimation record | `S-SVC-014` |
| SEC-SVC-R-046 | Client funds are not posted to loan or borrowing accounts by default. Doing so is a check at level ask for a reason by default. The screen states in plain words what the rule forbids: client funds are not to be converted into loans. The reason, the user and the time are recorded and shown on the exception list, and the entity may raise the check to ask for approval or stop. [decision SWEEP-SEC5-69] | `S-SVC-015` |

### Staffing and facility management

| Id | Requirement | Basis |
|---|---|---|
| SEC-SVC-R-047 | A staffing invoice is built by default from approved attendance and the payroll run, showing wages, employer costs and fee separately. Raising one before they are ready is a check at level warn. [decision SWEEP-SEC5-70] | Design decision: clients check each component |
| SEC-SVC-R-048 [India] | The full billed amount must be the value of supply unless the pure-agent tests are met | `11-034` |
| SEC-SVC-R-049 [India] | The system must warn when contract workers reach the licence threshold without a licence on file | `S-SVC-024`, `S-SVC-025` |
| SEC-SVC-R-055 | For each staffing or facility invoice the system must be able to assemble a compliance set for that client, site and month: attendance, wage register, and the provident fund and state insurance payment references covering the deployed workers. A missing item is shown before the invoice is sent (level inform) and listed per client, because principal employers hold payment until they have it. A payment reference is taken from the payment record and is never made up. | Design decision: payment of staffing bills waits on proof of statutory payments |
| SEC-SVC-R-050 | Engagement margin must include deployed wages, employer contributions and accrued leave or gratuity | Design decision: true margin |

### Reports and agents

| Id | Requirement | Basis |
|---|---|---|
| SEC-SVC-R-051 | Every unbilled and deferred figure must drill to engagement, time entries and documents | Design decision: audit |
| SEC-SVC-R-052 | Agents may draft invoices, accruals and match proposals but must not submit them beyond the granted autonomy level | Design decision: partner approval |
| SEC-SVC-R-053 [India] | Small-supplier bills must show the payment limit date and flag amounts unpaid past it | `02-214` |

## Edge cases and scenarios

| # | Situation | Treatment |
|---|---|---|
| 1 | Engagement cancelled after a retainer with tax was booked | Refund voucher: Dr customer advances, Dr output tax, Cr bank. Any retained fee is invoiced |
| 2 | Client deducts tax on the GST amount too | Record what the client deducted, flag the difference from the firm's expectation; do not alter revenue |
| 3 | Client pays in the next tax year and reports deduction there | Keep the receivable settled; hold the credit in a year-mismatch list (`S-SVC-035`) |
| 4 | Deduction under old section for a March 2026 credit, paid in April | Old section and forms apply (`02-003`) |
| 5 | Export invoice unpaid at one year | Warn; 15 days after that date post tax and interest payable (Dr recoverable or expense, Cr IGST payable) and keep the invoice open (`01-297`) |
| 6 | Foreign client pays in rupees from an ordinary rupee account | Tax by default until the payment condition is confirmed; marking it zero-rated before then warns (`01-292`, `S-SVC-029`) [decision SWEEP-SEC5-66] |
| 7 | Indian company with a foreign branch bills that branch | Not treated as export on this date; the amending Bill is approved by Parliament but no gazette was found (`S-LGS-058`). From its start date the pending rule applies |
| 8 | Architect in one state, client in another, building in a third | Place of supply is the building's state (`S-SVC-026`) |
| 9 | Property in two states under one fee | Apportion by contract value (`S-SVC-026`) |
| 10 | Credit note for disputed fees after the time limit | Offer a commercial credit note with no tax change by default; a tax credit note warns and shows the consequence before sending (`01-070`, `01-341`) [decision SWEEP-SEC5-24] |
| 11 | Expense recharged at a markup but tagged pure agent | Treat as part of value by default; keeping the pure-agent tag warns (`11-034`) [decision SWEEP-SEC5-64] |
| 12 | Freelancer crosses ₹20 lakh turnover mid-year | Alert; tax applies from the liability date; do not back-tax earlier invoices automatically (`01-003`, `01-006`) |
| 13 | Cash receipts push a professional above the 5% cash test | Presumptive limit drops from ₹75 lakh to ₹50 lakh; raise an alert (`02-128`) |
| 14 | Client of a law firm asks for a refund of expense money during a case | Refund from client money; a transfer to fees without consent asks for a reason, showing that the client's written consent is needed (`S-SVC-013`) [decision SWEEP-SEC5-69] |
| 15 | Milestone invoice raised before the work is done | Revenue goes to deferred revenue; tax follows the invoice (`01-044`, `S-SVC-008`) |
| 16 | Customer pays one amount for invoices in two currencies with bank charges | Allocate by user choice; the engine books exchange difference and charges separately |

## Not verified and open questions

- When a reimbursement may be left out of the deduction base rests on separate billing and proof of cost, which no 2025 Act text states for every case (needs adviser).
- Whether a payment for standard software or a cloud service to a foreign vendor is royalty depends on the treaty and the contract, so the vendor starts as unresolved and only warns (needs adviser).
- How a bank records a deemed declaration against each invoice was found only in secondary reports, so the item closes on the receipt and the bank's record is matched later (needs live access).
- Assent, gazette publication and start dates of the three GST amendment bills were not found on 28 December 2026, so the changes are held as pending (needs live access).
- Whether architects have a client money rule beyond their engagement terms was not found, so the client money ledger is optional for them (needs adviser).
- Professional tax, shop-and-establishment and labour code rules are state entries (State-specific).

## Verification

Checked on 27 December 2026. 31 statutory claims were re-opened: 29 confirmed, 2 corrected, 0 unconfirmed. Two claims were added (`S-SVC-036`, `S-SVC-037`).

Corrections that changed a figure or status:

- `S-SVC-031` and `S-SVC-032`: no longer only Council recommendations; the amending Bill passed the Lok Sabha on 24 December 2026 and is not yet law.
- Unpaid export under LUT: tax and interest are payable within 15 days after the later date, not on it (`01-297`).
- EDF: the deemed-submission rule of November 2026, earlier left open, is now stated (`S-SVC-037`).

Further check on 28 December 2026:

- Tax deduction base: without GST shown separately (`S-LIT-004`, read in a reproduction of the circular that the 2025 Act keeps alive under `S-LIT-002`).
- Circular 263/09/2026 was read in the official copy (`S-LGS-095`).
- The GST amendment bills were approved by Parliament on 28 December 2026; assent was not found (`S-LGS-058`).
- Parts of the Income-tax Act, 2025 cited here were read in the ICAI publication hosted by a third party.

## Sources

### Primary

- [Recommendations of the 57th GST Council](https://gstcouncil.gov.in/sites/default/files/2026-10/press_release.pdf)
- [CBIC press release on legal services](https://cbic-gst.gov.in/pdf/press-release/legal-services-15072017.pdf)
- [Occupational Safety, Health and Working Conditions Code](https://indiacode.gov.in/server/api/core/bitstreams/3a7333e5-1f94-4f64-aff7-be67c0e63435/content)
- [RBI amendment of 22 September 2026 to the export and import regulations](https://m.rbi.org.in/Scripts/BS_FemaNotifications.aspx?Id=13714) and [the regulations as amended](https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13277&Mode=0)
- [Reverse charge notification 13/2017, GST Council consolidated copy](https://gstcouncil.gov.in/sites/default/files/2024-02/13-reverse_charge-cgst-01.04.2019-revised.pdf)
- [ICAI AS 9](https://resource.cdn.icai.org/251as9new.pdf) and [AS 11](https://resource.cdn.icai.org/69239asb55316-as11.pdf)
- [Bar Council of India conduct rules, Delhi High Court appendix](https://delhihighcourt.nic.in/files/2024-04/courtrulefile_x09d4f6e.pdf)
- Primary sources behind reused claim ids are recorded in the research claim files.

### Product documentation

- [Zoho Books retainer invoices](https://www.zoho.com/in/books/help/retainer-invoice/functions.html)
- [Zoho Books unbilled expenses](https://www.zoho.com/us/books/kb/time-tracking/include-unbilled-expense.html)

### Secondary

- [Income-tax Act, 2025, ICAI publication](https://assets.studycafe.in/uploads/2026/04/Income-Tax-Act-2025.pdf)
- [Notification 11/2017 annotated](https://d23z1tp9il9etb.cloudfront.net/download/gstlaw/NOTIFICATION%20NO.%2011_2017-CENTRAL%20TAX%20(RATE)1724408331.pdf), [12/2017 annotated](https://d23z1tp9il9etb.cloudfront.net/download/gstlaw/NOTIFICATION%20NO.%2012_2017-CENTRAL%20TAX%20(RATE)1727950717.pdf), [15/2025 copy](https://cdn.taxo.online/wp-content/uploads/2025/09/15-2025-CTR-eng.pdf)
- [ICAI reverse charge handbook](https://d23z1tp9il9etb.cloudfront.net/download/pdf25/Handbook%20on%20Reverse%20Charge%20under%20GST12-2-25.pdf)
- [Section 12, IGST Act](https://indiankanoon.org/doc/19752346/)
- [Circular 263 report](https://taxguru.in/goods-and-service-tax/export-proceeds-rupees-set-offs-net-retention-circular-263-09-2026-widens-door-export-services.html)
- [IGST (Amendment) Bill, 2026, PRS bill track](https://prsindia.org/billtrack/the-integrated-goods-and-services-tax-amendment-bill-2026) and [TaxGuru note](https://taxguru.in/goods-and-service-tax/igst-amendment-bill-2026-proposes-relaxation-export-services-sez-rating-commerce-tax-liability.html)
- [Rule 245, Income-tax Rules, 2026](https://taxcode.in/rule-245-of-income-tax-rules-2026-annual-information-statement/)
- [Form 168 article](https://carajput.com/blog/form-26as-replaced-by-form-168-under-income-tax-act-2025/) and [mismatch causes](https://www.riffit.in/blog/tds-deducted-not-showing-in-form-26as)
