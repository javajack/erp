---
title: "Manpower, security and facility-service agencies"
description: "Sector pack for staffing and contract-labour suppliers, security agencies and housekeeping or facility-management firms that bill clients for people deployed at client sites."
sidebar:
  order: 26
---

[pack] SEC-MPW requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. See [operation owners](#what-the-pack-contains) for [module: trade], [module: inventory], [module: payroll and HR]. Apply the [layer map](/product/layer-map/) across channels.

This page specifies the sector pack for agencies that employ people and deploy them to clients. The pack adds configuration on the shared finance core and the [payroll and HR module](/modules/payroll-and-hr/). It does not change the kernel. The law is stated as on 27 December 2026. Statutory numbers are rule-pack parameters; the values shown are the current ones with their claim ids. The research gaps are listed under "Not verified and open questions".

| Term | Meaning |
|---|---|
| Agency | The business described here: it employs or supplies workers and bills clients |
| Client or principal employer | The business at whose establishment the workers work. "Principal employer" is the labour-law term |
| Site | One client location with its own strength, rates, attendance and billing |
| Post | One position to be filled at a site, for example a night-shift gate guard |
| Man-day or guard-day | One person present for one shift |
| Reliever | A worker who covers another worker's rest day or absence |
| Service charge | The agency's fee over and above wages and statutory costs |
| Reverse charge | GST paid by the recipient of a supply instead of the supplier |
| PF, ESI | Provident fund and employees' state insurance |
| PSARA | Private Security Agencies (Regulation) Act, 2005 |
| OSH Code | Occupational Safety, Health and Working Conditions Code, 2020 |

## Who this covers

Sizes and staffing patterns are common practice, not sourced. They are design assumptions for templates.

| Sub-type | Typical structure | Who keeps the books | Accountant visits | What is different |
|---|---|---|---|---|
| Staffing and contract-labour supplier | Proprietor, firm or company with tens to thousands of workers | In-house payroll and accounts team | Monthly; outside CA for audit | Contract labour licence, principal employer liability, payroll is most of the cost |
| Security agency | Guards at many small sites, some with arms | Owner and a small office | Monthly or weekly | PSARA licence, guard register and identity card, reverse charge when not a body corporate |
| Housekeeping and facility management | Cleaners, technicians and helpdesk staff at offices, malls, hospitals, schools | Accounts team | Monthly | Consumables and machines supplied with labour; exemptions for some clients |
| Multi-State agency | Branches and sites in several States | Head office | Continuous | State minimum wages, GST registrations, professional tax, State licences |

## How money moves

~~~mermaid
flowchart TD
  A["Contract and site strength agreed"] --> B["Daily attendance at site"]
  B --> C["Client signs attendance for the month"]
  C --> D["Payroll run"]
  C --> E["Client invoice"]
  D --> F["Wages paid by the 7th"]
  D --> G["PF and ESI paid by the 15th"]
  E --> H["Client deducts tax and contract deductions"]
  F --> I["Proof of wages and dues sent to client"]
  G --> I
  I --> H
  H --> J["Collection, often after payroll has gone out"]
~~~

The main cash problem is timing: wages fall due within days of the month end (`03-026`), while clients pay later.

| Finance event | Source document | How often | Who does it |
|---|---|---|---|
| Deployment and attendance | Muster, biometric or app punches, client sign-off | Daily and monthly | Site supervisor |
| Payroll of deployed staff | Payroll register | Monthly | Payroll team |
| Wage payment | Bank file and wage slips | Monthly | Accounts |
| PF, ESI and professional tax payment | Challans | Monthly | Accounts |
| Client billing | Tax invoice with site and post annexure | Monthly | Billing team |
| Collection and tax deducted | Bank statement, tax certificate | Daily | Accounts |
| Client deductions (vacant posts, penalties) | Client's deduction note | Monthly | Operations and accounts |
| Bonus and gratuity provision | Payroll computation | Monthly | Accounts |
| Uniform and equipment issue and return | Issue slip | As needed | Store |
| Compliance pack to client | Wage register, challans, licence copy | Monthly | Accounts |

Agency products in this line bill guard-days actually deployed at the daily rate for each post, less deductions for unfilled posts (`S-MPW-060`). One product offers billing on manual days or calendar days, chosen for each client (`S-MPW-061`).

## Masters and documents

### Extra master fields

| Master | Fields the pack adds |
|---|---|
| Agency (entity) | Legal form, and whether it is a body corporate (drives reverse charge); PSARA licences by State with validity; contract labour licences with workers covered, security deposit and validity; PF and ESI codes; Udyam registration and class; client-facing authorised signatory |
| Client | Body corporate or not (for information); GSTIN; registered or composition; tax deductor under GST or not; exemption category with evidence; tax deduction at source treatment; credit days; certification needed before payment |
| Contract or work order | Client, sites, start and end, billing method (per man-day, per post per month, cost plus service charge, fixed fee), service charge rate and base, what is billed at actual, overtime and holiday rates, penalty rules, retention, work order intimation date |
| Site | State, city wage area, GST registration that bills it, sanctioned strength by post and shift, supervisor, client sign-off contact |
| Post | Skill category, armed or unarmed, wage rate, billing rate, hours per shift |
| Worker (payroll employee) | Skill category, site and post history, UAN and ESI number, photograph, identity card number and validity, antecedent verification and training dates (guards), arms details where relevant, bank account, uniform and kit issued |
| Item | Uniform, kit and consumable items with returnable flag |

A security agency's statutory register holds managers, guards and supervisors with photographs and salaries, and the clients served (`S-MPW-056`). The central model rules put this in an electronic Form X with registers for management, guards, customers and duty roster (`S-MPW-058`), and a photo identity card in Form XI (`S-MPW-059`). States make their own rules, so the form is a State parameter.

### Documents and what must print

| Document | When | Must print or carry |
|---|---|---|
| Tax invoice, forward charge | Taxable supply where the agency pays GST | Rule 46 particulars `01-064`, service code, site and billing month; annexure of posts, man-days and rates |
| Invoice for a reverse-charge supply | Security supply under reverse charge | No GST charged; a statement that tax is payable on reverse charge |
| Bill of supply | Exempt supply | Rule 49 particulars `01-066` and the exemption entry relied on |
| Credit note | Deductions agreed after invoicing | Link to the original invoice `01-069`; the client's input-credit reversal status, which decides whether output tax reduces (`S-MPW-017`) |
| Wage slip | Each wage payment | State or central form; central rules name Form V under the wages rules `03-216` and Form XVI under the OSH rules (`S-MPW-034`) |
| Attendance sheet for client sign-off | Month end | Site, post, worker, days, overtime, reliever |
| Photo identity card | Guard on duty | Agency name, employee number, validity (`S-MPW-059`) |
| Uniform and equipment issue slip | Issue and return | Worker, item, value, returnable or not |

The invoice states whether tax is payable on reverse charge (`S-MPW-069`). No GST rule asks for a labour or security licence number on it; the pack offers one as an optional print field, because some contracts ask for it.

## Accounting treatment

### Chart-of-accounts overlay

| Account | Core group | Note |
|---|---|---|
| Service income, forward charge | Income | By client, site and service line as dimensions |
| Service income, reverse charge | Income | Kept apart because it counts as exempt for credit (`S-MPW-013`) |
| Service income, exempt | Income | Schools and government functions |
| Deductions from billing | Income, contra | Vacant posts, penalties |
| Deployed staff wages, overtime, relievers | Direct expense | Split by site |
| Employer PF, EDLI, PF administration, ESI | Direct expense | Separate from the employee share |
| Bonus and gratuity of deployed staff | Direct expense | With matching provisions |
| Bonus payable provision; gratuity provision | Liabilities | By worker |
| Net wages payable; PF, ESI and professional tax payable | Liabilities | Employee as party where per worker |
| Unbilled service revenue | Other current assets | Work done, invoice not yet raised |
| Client retention receivable; security deposits with clients | Assets | Aged by release condition |
| Licence bank guarantee margin | Assets | For the guarantee under the contractor licence |
| Uniform and kit stock; uniform expense | Inventories; direct expense | |
| Tax deducted at source receivable; GST tax deducted credit | Assets | Matched to certificates and returns |

### Revenue timing and dimensions

- Service revenue follows performance `04-060`: recognise each month's man-days in that month, as unbilled revenue if the invoice is not raised. Treatment under Ind AS 115 is for the accountant to confirm.
- An agency that is only an agent earns commission `04-059`. An agency that employs the workers and bills their cost is treated here as principal and books gross. Design decision: the contract record holds this choice.
- Dimensions: client, contract, site, post, worker, branch, GST registration.

### Worked journals

Amounts are illustrations. Where two entries deal with the same invoice (J4 and J12, or J8 and a later receipt), they are not added together: a rupee leaves the client receivable once. The example site has ten housekeepers at ₹20,000 wages each. The bonus calculation wage of ₹10,000 (taken as the notified amount or minimum wage, whichever is higher) and the 10% service charge are assumptions, not parameters. The client is registered and in the same State unless stated.

**J1. Payroll of the site for a month.** PF at 12% each side and 0.50% each for EDLI and administration (`S-MPW-050`); ESI at 3.25% and 0.75% `03-082`. Professional tax and salary tax are ignored.

| Account | Debit | Credit |
|---|---|---|
| Deployed staff wages | ₹2,00,000 | |
| Employer PF contribution | ₹24,000 | |
| EDLI and PF administration | ₹2,000 | |
| Employer ESI | ₹6,500 | |
| PF payable | | ₹50,000 |
| ESI payable | | ₹8,000 |
| Net wages payable | | ₹1,74,500 |
| **Total** | **₹2,32,500** | **₹2,32,500** |

**J2. Monthly bonus and gratuity accrual.** Bonus at 8.33% (`S-MPW-041`) on ₹10,000 each. Gratuity approximated as 15/26 of a month's wages per year of service `03-033`, spread over twelve months. The accountant may replace this with an actuarial figure. A company following the Accounting Standards must value gratuity by the Projected Unit Credit Method at the reporting date, even when it is a small company (`S-MPW-072`), so this accrual is only the monthly estimate.

| Account | Debit | Credit |
|---|---|---|
| Bonus expense | ₹8,330.00 | |
| Gratuity expense | ₹9,615.38 | |
| Bonus provision | | ₹8,330.00 |
| Gratuity provision | | ₹9,615.38 |
| **Total** | **₹17,945.38** | **₹17,945.38** |

**J3. Forward-charge invoice by a company.** Wages ₹2,00,000, employer contributions ₹32,500, bonus and gratuity ₹17,500, service charge ₹25,000. GST at 18% (`S-MPW-005`) on the whole.

| Account | Debit | Credit |
|---|---|---|
| Client receivable | ₹3,24,500 | |
| Service income | | ₹2,75,000 |
| Output CGST | | ₹24,750 |
| Output SGST | | ₹24,750 |
| **Total** | **₹3,24,500** | **₹3,24,500** |

**J4. Receipt with tax deducted at 2%** on the value without GST `02-038` `11-064`.

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹3,19,000 | |
| Tax deducted at source receivable | ₹5,500 | |
| Client receivable | | ₹3,24,500 |
| **Total** | **₹3,24,500** | **₹3,24,500** |

**J5. Security bill by a proprietorship under reverse charge, then receipt with 1% deducted** `02-038`.

| Account | Debit | Credit |
|---|---|---|
| Client receivable | ₹1,00,000 | |
| Service income, reverse charge | | ₹1,00,000 |
| Bank | ₹99,000 | |
| Tax deducted at source receivable | ₹1,000 | |
| Client receivable | | ₹1,00,000 |
| **Total** | **₹2,00,000** | **₹2,00,000** |

**J6. The same bill in the client's books** (for clients that also use the product).

| Account | Debit | Credit |
|---|---|---|
| Security expense | ₹1,00,000 | |
| Input CGST | ₹9,000 | |
| Input SGST | ₹9,000 | |
| Agency payable | | ₹99,000 |
| Tax deducted at source payable | | ₹1,000 |
| Reverse-charge CGST payable | | ₹9,000 |
| Reverse-charge SGST payable | | ₹9,000 |
| **Total** | **₹1,18,000** | **₹1,18,000** |

**J7. Government client deducting both income tax and GST.** Value ₹5,00,000, GST ₹90,000. Income tax at 2% and GST deduction at 1% CGST plus 1% SGST, both on value without GST `01-182`.

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹5,70,000 | |
| Tax deducted at source receivable | ₹10,000 | |
| GST deducted credit receivable | ₹10,000 | |
| Client receivable | | ₹5,90,000 |
| **Total** | **₹5,90,000** | **₹5,90,000** |

**J8. Client disallows vacant post-days after invoicing**, ₹4,000 plus GST, by credit note. The output tax lines post only when the client has reversed its input credit (`S-MPW-017`); until then the tax engine leaves the tax unreduced.

| Account | Debit | Credit |
|---|---|---|
| Deductions from billing | ₹4,000 | |
| Output CGST | ₹360 | |
| Output SGST | ₹360 | |
| Client receivable | | ₹4,720 |
| **Total** | **₹4,720** | **₹4,720** |

**J9. Uniform issued and a lost radio set recovered** from a guard's wages, after neglect is established (`S-MPW-037`).

| Account | Debit | Credit |
|---|---|---|
| Uniform expense | ₹15,000 | |
| Uniform stock | | ₹15,000 |
| Net wages payable | ₹1,500 | |
| Recovery of equipment loss | | ₹1,500 |
| **Total** | **₹16,500** | **₹16,500** |

**J10. Month's dues paid.**

| Account | Debit | Credit |
|---|---|---|
| Net wages payable | ₹1,74,500 | |
| PF payable | ₹50,000 | |
| ESI payable | ₹8,000 | |
| Bank | | ₹2,32,500 |
| **Total** | **₹2,32,500** | **₹2,32,500** |

**J11. Client pays ₹50,000 of wages the agency missed** and sets it off against the agency's bill (`S-MPW-027`).

| Account | Debit | Credit |
|---|---|---|
| Net wages payable | ₹50,000 | |
| Client receivable | | ₹50,000 |
| **Total** | **₹50,000** | **₹50,000** |

**J12. Client holds 5% retention** on the ₹3,24,500 invoice. This is read instead of J4, not after it: the receipt is then smaller by the retention.

| Account | Debit | Credit |
|---|---|---|
| Client retention receivable | ₹16,225 | |
| Client receivable | | ₹16,225 |
| **Total** | **₹16,225** | **₹16,225** |

**J13. Common input credit reversed** by an agency with both forward-charge and reverse-charge sales. Common credit ₹18,000, reverse-charge share of turnover 60%. The rule 42 share is exempt turnover divided by total turnover in the State, times common credit (`S-MPW-068`): 60% × ₹18,000 = ₹10,800. Reverse-charge turnover counts as exempt here (`S-MPW-013`).

| Account | Debit | Credit |
|---|---|---|
| Ineligible input tax expense | ₹10,800 | |
| Input CGST | | ₹5,400 |
| Input SGST | | ₹5,400 |
| **Total** | **₹10,800** | **₹10,800** |

## GST

### Rates and classification

| Point | Rule on 27 December 2026 | Parameter |
|---|---|---|
| Manpower, security, cleaning and other support services | 9% CGST and 9% SGST, or 18% IGST (`S-MPW-005`) | `gst.rate` by service code and date |
| Pure services, or composite supply with goods up to 25% of value, to government for a Panchayat or Municipality function | Exempt (`S-MPW-016`) (`S-MPW-062`) | `gst.exemption` |
| Housekeeping through an e-commerce operator, supplier not liable to register | 2.5% CGST without credit (`S-MPW-006`) | same |
| Service codes | 998513 to 998519 staffing and labour supply, 998525 guards, 998533 general cleaning (`S-MPW-007`) | item master |

The consolidated rate notification read here predates September 2025. Notification 15/2025-Central Tax (Rate), in force from 22 September 2025, amends other serial numbers and not serial 23, under which these services fall (`S-MPW-005`). The rate changes of 1 November 2026 also leave serial 23 alone (`S-LGS-021`), so 18% stands.

### Value of supply

The value includes what the supplier charges for anything done in respect of the supply (`S-MPW-008`). Wages, PF and ESI billed to the client are therefore part of the value by default, not only the service charge. A cost is left out only where all pure agent conditions hold, including that it is in addition to the agency's own service (`S-MPW-009`). An advance ruling held that salary paid by a manpower supplier cannot be excluded (`S-MPW-010`). The pack's default is tax on the whole bill.

### Reverse charge

| Question | Answer |
|---|---|
| Which service | Security services by way of supply of security personnel (`S-MPW-001`) |
| Which supplier | Any person other than a body corporate, as the Companies Act defines it (`S-MPW-001`) (`S-MPW-002`) |
| Which recipient | A registered person (`S-MPW-001`) |
| Excluded recipients | Government departments, local authorities and governmental agencies registered only to deduct tax; composition taxpayers (`S-MPW-003`) |
| Manpower and housekeeping supply | No reverse-charge entry for these was found in the consolidated notification read; the agency charges GST. The security entry itself reads the same in the text seen to 2026 (`S-LGS-012`) |
| LLP as supplier | The law is unsettled. An LLP is a body corporate under its own Act, but the notification says an LLP is also to be considered a firm (`S-MPW-004`) (`S-LGS-013`). The pack default is forward charge at 18% on the LLP's invoice, with a check at level warn to supplier and client, and the agreed treatment is stored on the contract |

### Recoveries from workers

Notice pay, bond amounts and recovery for lost equipment are not consideration, so no GST is charged on them (`S-LGS-070`). Goods sold to workers at a price raise a check at level warn, because that is a sale.

### Effects on the agency's credit and registration

- Reverse-charge supplies count as exempt supplies when credit is apportioned (`S-MPW-013`). A security proprietorship therefore loses the credit attributable to them.
- A person making only supplies fully under reverse charge is exempt from registration (`S-MPW-014`). Otherwise the duty to register depends on aggregate turnover against parameter `gst.registration.threshold`, ₹20 lakh, or ₹10 lakh in special category States, subject to notified changes (`S-MPW-064`). An agency that also supplies housekeeping or bouncers without security personnel, or supplies to unregistered or excluded recipients, is outside that exemption on those supplies.

### Exemptions

| Supply | Condition |
|---|---|
| Security, cleaning or housekeeping performed in an educational institution | Only institutions providing pre-school to higher secondary education (`S-MPW-015`) |
| Pure services to Central or State Government, Union territory or local authority | Only activity relating to a Panchayat or Municipality function (`S-MPW-016`). A governmental authority or government entity has been outside this entry since 1 January 2022 (`S-LGS-110`) |
| Composite supply of services with goods to the same recipients | Same function test, and goods not above 25% of the value (`S-MPW-062`) |
| Listed services to a governmental authority | Water supply, public health, sanitation conservancy, solid waste management and slum improvement only (`S-MPW-073`) |

Exemption depends on who the client is and what the work is, so the contract records the entry relied on and the evidence.

### Documents, time and returns

| Point | Rule |
|---|---|
| Invoice time | Normally within 30 days of supply for a service `01-061`; continuous supply follows the contract's due dates `01-324` |
| Time of supply when the invoice is late | The date of provision of the service, or of receipt of payment if earlier (`S-MPW-063`). Waiting for a sign-off does not move the tax to a later month |
| E-invoice | Turnover above ₹5 crore in any year from 2017-18 `01-076`. The 30-day reporting limit applies at ₹10 crore and above `01-103` |
| Client non-payment | The client reverses its credit if it does not pay within 180 days, and takes it again on payment `01-225`. Reverse-charge supplies are excluded |
| Credit note deadline | 30 November after the financial year, or the annual return date if earlier (`S-MPW-017`) |
| Output tax on a credit note | Reduces only if a registered client has reversed the input credit it availed, or, for other clients, the tax was not passed on; in force from 1 October 2025 (`S-MPW-017`) |
| GSTR-1 | Forward-charge business supplies in 4A, reverse-charge supplies in 4B `11-044` |
| GSTR-3B | The agency's reverse-charge turnover is not taxed by it; the client pays in cash and takes credit `01-233` |
| GST deducted by government clients | 1% CGST plus matching State tax where the contract's taxable value exceeds ₹2.5 lakh, unless the location test excludes it `01-182`. The credit is claimed from the deductor's return `01-187` |

### Place of supply

For a registered client the place of supply is normally the client's location (`S-MPW-011`). Where a service is directly in relation to immovable property, it is where the property is (`S-MPW-012`). Whether a given facility-management contract falls in the second rule is a judgement. The contract record holds the chosen rule, and the invoice takes the site's or the client's State accordingly. Where an agency is registered in several States, the registration that bills each site is a master field.

## Income tax and other levies

| Topic | Rule on 27 December 2026 |
|---|---|
| Tax deducted by clients | Section 393(1), table 6(i) (old 194C): 1% where the agency is an individual or HUF, 2% otherwise, above ₹30,000 for one payment or ₹1,00,000 in the year `02-038` `03-221`. Labour supplied to work under the client's supervision, control or direction is in this row, not professional fees (`S-LIT-052`) |
| GST in the deduction base | GST shown separately is left out `11-064` |
| Lower deduction certificate | Assessing Officer's certificate under section 395 applies until it expires `02-112` |
| Additional employee deduction | Section 146 (old 80JJAA): for an assessee under tax audit (section 63), 30% of additional employee cost for three tax years, for new employees with emoluments up to ₹25,000 a month who work 240 days, join a recognised provident fund and are paid by account payee or electronic mode; an accountant's report is needed (`S-MPW-018`) (`S-LIT-053`) |
| Employee PF and ESI contributions | From tax year 2026-27, deductible if credited by the return due date (`S-MPW-019`) (`S-MPW-070`). Labour-law due dates and charges still apply |
| Late payments to micro and small suppliers | Disallowance under section 37(2)(g) (old 43B(h)) `02-134` `02-218` |
| Tax audit | Section 63 thresholds `02-366` |
| Professional tax and labour welfare fund | State parameters, handled by the State content of the India pack |

## Licences, registers and regulators

### Payroll dues

| Due | Rate or limit | When | Claim |
|---|---|---|---|
| Wages, monthly | Electronic payment with intimation to the principal employer (`S-MPW-026`) | Before the 7th day of the next month | `03-026` |
| PF | 12% employee; employer 3.67% PF and 8.33% pension; 0.50% EDLI and 0.50% administration; wage ceiling ₹25,000 from 17 September 2026 | Within 15 days of month end | (`S-MPW-049`) (`S-MPW-050`) (`S-MPW-048`) |
| ESI | 3.25% employer, 0.75% employee; coverage ceiling ₹21,000, or ₹25,000 for a person with disability | Within 15 days from the end of the month in which due | `03-082` `03-085` (`S-MPW-051`) (`S-LIT-032`) (`S-LIT-033`) |
| Bonus | Minimum 8.33%; eligibility wage up to ₹21,000; calculation wage the higher of ₹7,000 and the minimum wage | Within 8 months of year end | (`S-MPW-041`) `03-141` `03-098` `03-046` |
| Gratuity | 15/26 of last monthly wage per completed year; one year's service for fixed-term | Within 30 days of entitlement | `03-033` `03-036` `03-034` |
| PF arrears | 12% a year interest, and monthly damages | On default | `03-072` `03-071` |

"Wages" for these contributions follows the labour-code definition with its half-of-remuneration rule `03-015` `03-017`.

### Minimum wages

Minimum wage is a parameter by State, wage area, skill category, work type and date. A State rate cannot be below the central floor wage (`S-MPW-042`). For central-sphere work from 1 October 2026 the daily rates for watch and ward without arms are ₹1,024, ₹933 and ₹794 in areas A, B and C (`S-MPW-043`), and for unskilled sweeping and cleaning ₹840, ₹704 and ₹565 (`S-MPW-044`). State-sphere sites follow State rates (`S-MPW-044`). Which government is "appropriate" for a site is a master field.

### Contractor liability and labour licences

| Item | Rule | What the software does |
|---|---|---|
| Contract labour Part applies | 50 or more contract labour; includes manpower supply contractors (`S-MPW-020`) | Counts workers by day over twelve months and warns at the threshold |
| Contractor licence | Required, stating number of workers and security (`S-MPW-021`); five years (`S-MPW-022`) | Licence register, headcount against licensed number, expiry alerts |
| Security deposit, central sphere | ₹1,000 a worker (`S-MPW-032`) | Parameter by appropriate government |
| Work order | Intimate to the authority (`S-MPW-024`); 15 days in the central sphere (`S-MPW-033`) | Due date on each new contract |
| No fee from workers | (`S-MPW-023`) | Check on deductions |
| Unlicensed contractor | Contravention for the principal employer (`S-MPW-025`) | Client compliance pack shows licence |
| Wages default | Principal employer pays and recovers (`S-MPW-027`); under central rules within 15 days of the miss (`S-MPW-036`) | Shows client-paid wages against the bill |
| Core activity | Security, sanitation and support housekeeping are non-core where the client is not set up for them (`S-MPW-028`). Contract labour in core activities is prohibited, save where the work is ordinarily contracted, needs no full-time workers or is a sudden rise in work (`S-MPW-065`) | Activity type and the exception relied on, on the contract |
| Regular employees of the contractor | Not contract labour if the conditions of the definition are met (`S-MPW-029`) | Worker attribute, excluded from the count |
| Welfare facilities | Provided by the principal employer (`S-MPW-030`) | Contract note |
| Deductions for amenities supplied | Need government authorisation; tools and raw materials needed for the job cannot be charged (`S-MPW-039`) | Deduction type list |
| Dues an employer fails to pay | The proprietor entity of the establishment is responsible (`S-MPW-040`) | Client compliance pack |

For PF and ESI the employer pays both contributions for workers engaged through a contractor and may recover from the contractor (`S-MPW-045`) (`S-MPW-046`) (`S-MPW-047`). The contractor keeps a register of those workers and submits it before settlement (`S-MPW-046`). Under the PF scheme, where the contractor has no independent registration the principal employer pays (`S-MPW-048`) `03-234`. The employer's share is never taken from wages (`S-MPW-047`).

### PSARA

| Item | Rule |
|---|---|
| Licence | Needed to carry on the business (`S-MPW-052`), and running it without one is punishable with up to one year's imprisonment, a fine up to ₹25,000 or both (`S-MPW-066`); valid five years (`S-MPW-053`); apply to renew at least 45 days before expiry (`S-MPW-054`) |
| Guard eligibility | Citizen (or notified country), 18 to under 65, verified and trained (`S-MPW-055`) |
| Register | Managers, guards and supervisors with photographs and salaries; clients (`S-MPW-056`) |
| Penalty | Contravening the guard eligibility and related provisions: fine up to ₹25,000 and licence action (`S-MPW-057`) |

### Registers and returns

| Register | Source | Kept |
|---|---|---|
| Employee, attendance-cum-muster, wages with overtime and deductions, wage slips | Central OSH rules Forms XIII to XVI (`S-MPW-034`); central wage rules registers `03-215` | Five years (`S-MPW-034`) |
| Fines register | Code on Wages (`S-MPW-038`) | Per State rule |
| Contractor's half-yearly return and employer's annual return, central sphere | (`S-MPW-035`) | Within 30 days of the half-year; annual by the last day of February |
| Security agency registers | (`S-MPW-058`) | State rule |
| GST accounts and records | `01-064` | GST retention period |

State forms replace central forms where the State is the appropriate government.

## Branches, chains and franchises

See [organisation patterns](/multi-entity/patterns/).

| Arrangement | Money treatment |
|---|---|
| Branches in one State | One registration; branch and site are dimensions |
| Branches in several States | Separate registrations; supplies between them are between distinct persons `01-048` |
| Licences by State | PSARA and contractor licences, minimum wages and professional tax are held per State |
| Sub-contracting part of a contract | The agency is the sub-contractor's client: it deducts tax, keeps the sub-contractor's worker register and carries the principal-employer exposure where the law makes it one |
| Franchise or associate agency under one brand | Separate entities; each books its own contracts, and the fee between them is a supply |
| Group companies sharing staff | Each employs or cross-charges under [inter-company](/multi-entity/inter-branch-and-inter-company/) rules |

## Reports

| Report | Question it answers | How often |
|---|---|---|
| Site and client profitability | Which sites earn after wages, statutory cost, uniforms, supervision and credit cost? | Monthly |
| Strength versus deployed | Which posts were vacant or over-filled? | Daily |
| Attendance to payroll to billing reconciliation | Was every paid day billed, and every billed day paid? | Monthly |
| Payroll versus collections | Which payroll is being funded before the client pays? | Weekly |
| Client ageing with deduction and retention split | What is collectable, disputed or held? | Weekly |
| Statutory dues status | PF, ESI, professional tax: paid, due, late | Monthly |
| Client compliance pack | Wages, challans, licence, register for this site | Monthly |
| Minimum wage exceptions | Who was paid below the rate for site and category? | Each payroll |
| Licence and identity card expiry | What lapses soon? | Weekly |
| Provision for bonus and gratuity by client | What is owed and was it billed? | Monthly |
| MSME ageing of receivables | Which dues are past the statutory period? | Weekly |
| Tax deducted reconciliation | Which deductions lack a credit? | Quarterly |

## Pain points and tools in use

- Disputes arise when attendance and billing records are kept apart, a vendor says (`S-MPW-060`).
- Agency products combine attendance, duty roster, invoicing and payroll with uniform deductions (`S-MPW-061`). These are vendor statements, not measured usage.
- Where the agency is a registered micro or small enterprise, the buyer must pay by the agreed date, at most 45 days from acceptance `02-214`, with compound interest at three times the bank rate after that `02-215`. A service business is an enterprise under the Act, so staffing, security and cleaning work qualifies once the agency is registered as micro or small (`S-MPW-071`).

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| Agency chart of accounts | [core] · sector configuration | Chart overlay | Day one |
| Contract, site, post and rate masters | [core] · sector configuration | Field definitions | Day one |
| Site attendance and client sign-off | [module: payroll and HR] · sector configuration | Field definitions, file map | Day one |
| Payroll of deployed staff with statutory dues | [core] [module: payroll and HR] · India statutory pack | Account bindings, register | Day one |
| Attendance-based billing with annexure | [core] [module: trade] · sector configuration | Document template, account bindings | Day one |
| Reverse charge, exemption and value rules for services | [core] · India statutory pack | Rule-pack parameter | Day one |
| Minimum wage table by State and category | [core] · India statutory pack, State content | Rule-pack parameter | Day one |
| Deductions, retention and collection matching | [core] | Account bindings, report | Day one |
| Site profitability | [core] · sector configuration | Report | Day one |
| Statutory registers, wage slips, client compliance pack | [core] · sector configuration | Register, report | Day one |
| Licence, guard document and due-date register | [core] · sector configuration | Register | Next |
| Bonus and gratuity provisioning | [module: payroll and HR] | Account bindings | Next |
| Uniform and kit issue and recovery | [module: inventory] · sector configuration | Field definitions, register | Next |
| Agent skills: build the bill from attendance, chase sign-off, chase collections, assemble compliance pack | [core] [module: trade] · sector configuration | Job template | Next |
| Sub-contractor compliance tracking | [core] · sector configuration | Register, report | Later |

## Requirements

"Must" marks a requirement. Parameters live in [rule packs](/adaptability/rule-packs/). A "check" has a level: off, inform, warn, ask for a reason, ask for approval or stop. The default is warn and the entity may change it. Checks that protect a worker's wages or dues are at ask for a reason by default. When a user, API caller or agent goes on past a check, the override is recorded and shown on the exception list, under the [flexibility principle](/product/flexibility-principle/). Missing set-up never stops an event: it goes to a named holding place with an exception.

### Contracts, sites and attendance

| Id | Requirement | Basis |
|---|---|---|
| SEC-MPW-R-001 | A contract must hold client, sites, billing method, rate basis, service charge base, pass-through items, penalty terms, retention, credit days and validity, each dated so that a change applies from its date. | Design decision: billing and margin depend on terms that change mid-contract |
| SEC-MPW-R-002 | A site must hold State, wage area, appropriate government, billing GST registration and sanctioned strength by post and shift. A site without a State or wage area must still take attendance, and pay runs for it must raise an exception. [India] | Design decision: wage and tax rules depend on the site |
| SEC-MPW-R-003 | Attendance must be captured per worker, site, post and shift from punches, an import or manual entry, with relievers marked, and corrections kept as new records. | Design decision: it drives both pay and billing |
| SEC-MPW-R-004 | The same worker, date and shift must be counted once. A second record for it must be rejected as a duplicate (firm point: an event is counted once). Two different shifts on one day are allowed, with a warning on hours. | Design decision: prevents double pay and double billing |
| SEC-MPW-R-005 | Working beyond the daily or weekly limit must compute overtime from parameters and raise a check at level ask for a reason. [India] | `03-212` `03-229` |
| SEC-MPW-R-006 | A client sign-off must be recordable per site and month with signer, date and attachment. Billing before sign-off must be a check at level warn. | Design decision: some clients pay only on certified attendance |
| SEC-MPW-R-007 | Deploying more or fewer people than sanctioned strength must be a check at level inform, and must show on the strength report. | `S-MPW-060` |

### Payroll, wages and statutory dues

| Id | Requirement | Basis |
|---|---|---|
| SEC-MPW-R-008 | The minimum wage must come from parameter `wage.minimum` by State, area, skill category, work type and date. Paying below it must be a check at level ask for a reason that states the shortfall per worker. [India] | `S-MPW-042` `S-MPW-043` `S-MPW-044` `03-030` |
| SEC-MPW-R-009 | A minimum wage revision dated in the past must list affected workers and sites, compute arrears and offer a supplementary bill where the contract passes wages through. Arrears for one worker and period must be paid once and billed once (firm point). [India] | Design decision: variable dearness allowance changes on fixed dates |
| SEC-MPW-R-010 | PF, pension, EDLI, administration and ESI must be computed from parameters for rate, ceiling and rounding, with a split month where a ceiling changes inside it. Each side of ESI is rounded up to the next rupee per worker and wage period. A worker whose wages cross the ESI ceiling during a contribution period (April to September, October to March) stays covered, with both contributions on actual wages, until that period ends. [India] | `S-MPW-049` `S-MPW-050` `03-078` `03-082` `S-LIT-030` `S-LIT-031` |
| SEC-MPW-R-011 | The wage base must apply the labour-code definition of wages from parameters, and show the computation per worker. [India] | `03-015` `03-017` |
| SEC-MPW-R-012 | Wage, PF and ESI due dates must show on a due list. An unpaid amount past its date must stay flagged, with interest and damages shown as estimates from parameters. [India] | `03-026` `S-MPW-048` `S-MPW-051` `03-072` `03-071` |
| SEC-MPW-R-013 | Wage payment in cash or by an untraced mode must be a check at level ask for a reason that states that the law requires bank or electronic payment and intimation to the principal employer, save where impracticable and as prescribed. [India] | `S-MPW-026` |
| SEC-MPW-R-014 | A deduction from wages must carry a type from the statutory list. A type outside it, a total above the cap or a fine above its limit must be a check at level ask for a reason that states that the law does not permit the deduction. [India] | `S-MPW-037` `S-MPW-038` `03-028` |
| SEC-MPW-R-015 | A deduction described as a recruitment, placement or commission fee must be a check at level ask for a reason that shows the prohibition. [India] | `S-MPW-023` |
| SEC-MPW-R-016 | The employer's PF or ESI share must never be included in a wage deduction computed by the system. A manual line that does so must be a check at level ask for a reason. [India] | `S-MPW-047` |
| SEC-MPW-R-017 | Wage slips must be issued electronically or in print on or before payment, in the form set for the appropriate government. [India] | `S-MPW-031` `S-MPW-034` `03-216` |
| SEC-MPW-R-018 | On exit, the system must list wages, leave pay, bonus share and gratuity due, with their due dates. [India] | `03-027` `03-034` |
| SEC-MPW-R-057 | The system must produce the monthly PF and ESI contribution files in the portal formats from the payroll run, and tie each challan to the run by site. A worker with no UAN, ESI number or verified identity is still paid; the worker is listed as an exception with the dues held against them, and the list is shown before the files are produced. [India] | `S-MPW-049`, `S-MPW-051`; Design decision: joiners and leavers change every month |
| SEC-MPW-R-058 | Two workers sharing a bank account, identity number, UAN or phone, a worker with attendance at two sites in overlapping hours, and attendance for a worker with no joining record must each be a check at level ask for a reason before the wage is released. | Design decision: ghost and duplicate workers are the common payroll leak at remote sites |

### Bonus and gratuity

| Id | Requirement | Basis |
|---|---|---|
| SEC-MPW-R-019 | Bonus must accrue monthly per eligible worker from parameters for rate, eligibility wage, calculation wage and minimum days, and carry the client and site. [India] | `S-MPW-041` `03-098` `03-141` `03-043` |
| SEC-MPW-R-020 | Gratuity must accrue per worker with fixed-term workers treated by their own service test. An actuarial figure may replace the formula, with the difference allocated to sites by a stated basis. [India] | `03-033` `03-036` `04-233` |
| SEC-MPW-R-021 | When a contract ends or a worker moves site, the accrued and billed amounts of bonus and gratuity must remain visible by client. | Design decision: an agency must know what it has recovered and still owes |

### Licences and client compliance

| Id | Requirement | Basis |
|---|---|---|
| SEC-MPW-R-022 | The system must count contract labour by day and by appropriate government, leaving out workers flagged as regular employees. When the count on any day of the preceding twelve months reaches the threshold parameter it must warn and show that the Part and its licence duty apply. [India] | `S-MPW-020` `S-MPW-029` |
| SEC-MPW-R-023 | Deploying above the licensed number, without a licence or after expiry must be a check at level ask for a reason that states the consequence. [India] | `S-MPW-021` `S-MPW-022` `S-MPW-025` |
| SEC-MPW-R-024 | A security agency's licences must be held by State with validity, and a renewal task raised from a lead-time parameter. [India] | `S-MPW-052` `S-MPW-053` `S-MPW-054` |
| SEC-MPW-R-025 | Deploying a guard who is under or over the age limits, not an eligible citizen, unverified or untrained must be a check at level ask for a reason that states that the Act forbids it and the penalty, including licence action. [India] | `S-MPW-055` |
| SEC-MPW-R-026 | The system must produce the guard, customer, management and duty roster registers, and identity cards with expiry. [India] | `S-MPW-056` `S-MPW-058` `S-MPW-059` |
| SEC-MPW-R-027 | Muster, wage, deduction, fine and employee registers must be produced in the form for the appropriate government and retained for the parameter period. [India] | `S-MPW-031` `S-MPW-034` `03-215` |
| SEC-MPW-R-028 | A client compliance pack for a site and month must assemble wage register, payment proof, PF and ESI challans, the contractor register of workers and licence copy, and list what is missing. [India] | `S-MPW-046` `S-MPW-026` |
| SEC-MPW-R-029 | Wages or contributions paid by a client on the agency's behalf must settle the worker-level payable and the client receivable together, with the client's evidence attached. [India] | `S-MPW-027` `S-MPW-045` |
| SEC-MPW-R-030 | A new work order must raise its intimation task with a due date from a parameter. [India] | `S-MPW-024` `S-MPW-033` |

### Billing

| Id | Requirement | Basis |
|---|---|---|
| SEC-MPW-R-031 | An invoice must be built from approved attendance and contract rates, with an annexure by site, post, worker or man-days, overtime and deductions. | `S-MPW-060` `S-MPW-061` |
| SEC-MPW-R-032 | The bill must support cost plus service charge, per man-day, per post per month and fixed fee, with the day basis (calendar, fixed days or worked days) set on the contract. | `S-MPW-061` |
| SEC-MPW-R-033 | A man-day already billed must not be billed again (firm point: an event is counted once). Unbilled approved days must show as unbilled revenue. | `04-060` |
| SEC-MPW-R-034 | Rounding must be at line level to two decimals, with invoice round-off within the entity's bound shown separately. | Design decision: client annexures must add up to the invoice |
| SEC-MPW-R-035 | Arrears from a wage revision or late overtime must be billed by a supplementary invoice or debit note that names the period. [India] | `01-069` |
| SEC-MPW-R-036 | Client deductions agreed after invoicing must be recorded against invoice lines with a reason, and a GST credit note offered. The tax engine must reduce output tax only where the statutory date is met and the recipient's reversal, or for other recipients non-passing of the tax, is recorded; otherwise the note posts without a tax reduction and says why. A credit note after the statutory date must be a check at level warn and a financial credit note offered. One deduction must reduce the receivable once: a GST note, a financial note and a receipt line for it must be linked, not added. [India] | `S-MPW-017` `01-341` |

### Tax on services

| Id | Requirement | Basis |
|---|---|---|
| SEC-MPW-R-037 | The value for GST must default to the whole charge including wages and statutory costs. Excluding a cost as pure agent shows the three conditions to tick, asks for the evidence and is a check at level ask for a reason by default; approval is an option the entity may set. From 28 December 2026 this replaces the default level ask for approval [decision OPUS-20]. [India] | `S-MPW-008` `S-MPW-009` `S-MPW-010` |
| SEC-MPW-R-038 | The tax engine must derive reverse charge from service type, agency legal form, client registration and excluded-client flags on the invoice date; it is never typed. A user who disagrees must record a tax position for the engine, at level ask for a reason, showing who bears the tax if the position is wrong. [India] | `S-MPW-001` `S-MPW-002` `S-MPW-003` |
| SEC-MPW-R-039 | For an LLP agency the entity must choose the treatment; until it does, the invoice must raise an exception at level warn and follow the parameter default, which is forward charge at 18%. The message must say that the law is unsettled and that the notification can also support reverse charge, and the choice must be stored on the contract. [India] | `S-MPW-004` `S-LGS-013` |
| SEC-MPW-R-040 | A change of the agency's legal form must take effect from a date and leave earlier invoices unchanged. [India] | Design decision: conversion to a company changes who pays tax |
| SEC-MPW-R-041 | A reverse-charge invoice must show no tax, carry the reverse-charge statement and go to the reverse-charge line of GSTR-1. [India] | `11-044` |
| SEC-MPW-R-042 | Exemption must be chosen per contract line with the entry relied on and evidence. With no entry recorded the engine must treat the line as taxable; an exemption without evidence, or one whose conditions are not met, must be a check at level ask for a reason that shows the tax at risk. [India] | `S-MPW-015` `S-MPW-016` (`S-MPW-062`) |
| SEC-MPW-R-043 | The credit attributable to reverse-charge and exempt supplies must be computed for each registration and period, with its working. The reversed amount must be moved from input credit to cost once, so it is never both claimed and expensed; a recomputation posts only the difference. The year must be recalculated before the return for September after it. [India] | `S-MPW-013` `S-MPW-068` `S-LGS-099` |
| SEC-MPW-R-044 | The place of supply rule must be set on the contract, defaulting to the client's location for a registered client. [India] | `S-MPW-011` `S-MPW-012` |
| SEC-MPW-R-045 | An entity whose supplies are all under reverse charge must be able to run unregistered. A first forward-charge supply must end that exemption and test aggregate turnover against `gst.registration.threshold`, with a check at level warn that states when registration is required. [India] | `S-MPW-014` (`S-MPW-064`) |

### Collections and tax deducted

| Id | Requirement | Basis |
|---|---|---|
| SEC-MPW-R-046 | A receipt must split into bank, income tax deducted, GST deducted, contract deductions, retention and unexplained balance. The unexplained balance stays open. A deduction already booked by a credit note or journal, or wages the client paid directly, must be matched to it and not booked again. | `02-038` `01-182` |
| SEC-MPW-R-047 | Expected income tax deduction must come from parameters on the value without GST, and a lower-deduction certificate must be held with rate, limit and validity. [India] | `02-038` `11-064` `02-112` |
| SEC-MPW-R-048 | Deductions booked must be matched to the portal statements, and unmatched ones listed. Matching or importing a statement must never post a second credit for a deduction already booked. [India] | `01-187` `02-108` |
| SEC-MPW-R-049 | A micro or small agency must see each bill's statutory pay-by date and computed interest as a memorandum figure. Interest must be booked only when the entity chooses. [India] | `02-214` `02-215` |
| SEC-MPW-R-050 | Retention must be a separate open item with its release condition and expected date. | Design decision: it is not collectable on the invoice due date |

### Stock, profitability and agents

| Id | Requirement | Basis |
|---|---|---|
| SEC-MPW-R-051 | Uniform and equipment issues must be recorded per worker, returnable items tracked, and unreturned items listed at exit before any recovery. | Design decision: recovery needs evidence |
| SEC-MPW-R-052 | A recovery for loss must require the worker, item, value and note of neglect, and be a check at level ask for a reason. [India] | `S-MPW-037` |
| SEC-MPW-R-053 | Site profit must include wages, relievers, employer contributions, bonus and gratuity accrual, uniforms, consumables, supervision allocation and deductions, and show unallocated cost separately. | Design decision: margin is thin and hidden by shared cost |
| SEC-MPW-R-054 | A funding view must show, for each client, payroll paid and not yet collected, with its age. It must also show the GST and statutory dues already paid on that client's unpaid invoices. | Design decision: wages fall due before clients pay |
| SEC-MPW-R-055 | The system must flag employees who may count for the additional-employee deduction, with wages, days, payment mode and PF status, for the accountant to certify. [India] | `S-MPW-018` |
| SEC-MPW-R-056 | An agent may draft bills, challans, reminders and the compliance pack. It must not release a wage or statutory payment or file a return without the approval the entity sets. | Design decision: separation of duties |

## Edge cases and scenarios

| No. | Situation | Treatment |
|---|---|---|
| 1 | Client signs attendance after the GST return for the month is filed | Recognise unbilled revenue in the month (Dr Unbilled service revenue, Cr Service income) and invoice on sign-off, crediting unbilled revenue and not income again. If the invoice period has passed, the tax engine dates the supply by provision or payment (`S-MPW-063`) and reports the tax in that period, with a warning; the output tax posts once and the later invoice does not repeat it |
| 2 | Minimum wage revised from a past date | Supplementary payroll for arrears with PF and ESI, supplementary invoice; if the contract does not pass it through, book the cost and show the margin loss |
| 3 | Security proprietorship converts to a private limited company mid-month | Invoices dated before conversion stay under reverse charge; later ones carry GST; the old and new entity balances transfer by journal |
| 4 | Security client is a composition taxpayer | Reverse charge does not apply to that client (`S-MPW-003`); charge GST if the agency is registered |
| 5 | Guards supplied to a higher secondary school | Exempt (`S-MPW-015`); bill of supply; credit attributable reversed |
| 6 | Same school group also runs a degree college | College site is taxable; split sites into two contract lines |
| 7 | Client deducts 2% from a proprietorship | Book the receivable for what was deducted; warn that the rate for an individual is 1% `02-038` and draft a note to the client |
| 8 | Client pays workers' wages directly after the agency misses the date | J11; PF and ESI effect of those wages still recorded in the agency's payroll |
| 9 | Client disallows 6 vacant post-days four months after year end, past the credit note date | Financial credit note only: Dr Deductions from billing, Cr Client receivable; output tax stays (`S-MPW-017`). If the client's receipt already booked the deduction, link the note to that line and do not post it again |
| 10 | Worker leaves without returning a uniform and has no dues left | No deduction possible. If the kit was expensed on issue (as in J9), record a memorandum only and post nothing; if it is still carried in stock, Dr Uniform expense, Cr Uniform stock |
| 11 | Guard works a second shift as reliever at another client | Two shifts recorded, overtime computed across sites, cost allocated to the second site, warning on hours |
| 12 | Worker's wages cross the ESI ceiling in mid contribution period | The worker stays covered to the end of that period, and both contributions continue on actual wages (`S-LIT-031`). From the next period coverage ends if wages are still above the ceiling. The September 2026 style split applies to PF ceiling changes `03-078` |
| 13 | Client is bankrupt with three months unpaid | Wages and dues still payable; provide for the receivable: Dr Loss allowance expense, Cr Loss allowance; the GST credit note route is not available for a bad debt |
| 14 | Contract labour licence limit 100, 104 deployed for an event | Check at ask for a reason; record the override; raise licence amendment task |
| 15 | Biometric feed re-sends the month | Recognised as the same records and not counted again |

In case 13 the statement that no GST credit note is available for a bad debt follows the grounds for a credit note, which are excess value or tax, return or deficiency `01-069`.

On 28 December 2026 the open points were taken up again. The rate, reverse-charge, credit reversal, invoice wording, ESI and income tax points were read in official text or its Gazette copy and corrected above. Two sources remain weaker: the model-rule Forms X and XI were read in a reproduction, and the advance ruling on salary in the value of supply was read only as reported.

## Not verified and open questions

- Whether an LLP security agency is a "body corporate" outside the reverse charge is not decided; the default is forward charge with a warning to both sides. (unsettled law)
- State rules under the four labour codes are held as one dated row per State and code with a Gazette link, and a State without a link stays marked unverified (`S-LIT-059`). (State-specific)
- Minimum wage rates by State, area and category come from dated State notifications in the [core] rule packs, and a missing rate raises a warning without stopping the pay run. (State-specific)
- Professional tax and labour welfare fund rates and due dates are dated State parameters that the accountant confirms before use. (State-specific)
## Verification

Independently checked on 27 December 2026. 59 statutory claims were re-opened: 56 confirmed, 3 corrected, 0 unconfirmed. 6 claims were added (`S-MPW-062` to `S-MPW-067`). Some confirmations rest on secondary sources only (the advance ruling, the model-rule forms, section 29). Claims cited from the shared research files (ids such as `02-038`) were not re-opened. All worked journals balance. No worked amount changed.

- Credit notes: output tax reduces only after the recipient's credit reversal (section 34(2) as substituted from 1 October 2025).
- Section 146: tax audit, payment mode, provident fund and report conditions added; the figures stand.
- ESI due date: now under the 2026 Regulations, 15 days from the end of the month in which due.
- Added: ESI disability ceiling ₹25,000; government composite-supply exemption up to 25% goods; time of supply for a late invoice; registration threshold; core-activity prohibition; penalty for an unlicensed security agency.

## Sources

### Primary

- [OSH (Central) Rules, 2026 (gazette copy)](https://prsindia.org/files/bills_acts/bills_parliament/2026/Occupational_Safety_Rules,%202026.pdf)
- [Labour Bureau VDA orders from 1 October 2026](https://clc.gov.in/wp-content/uploads/2026/10/VDA-Oct-26.pdf)
- [Finance Act, 2025 extract: section 126](https://d23z1tp9il9etb.cloudfront.net/download/pdf25/Relevant%20Extract%20of%20Finance%20Act,%202025.pdf)
- [Notification 15/2025-Central Tax (Rate) (copy)](https://accounts.iith.ac.in/pdf/GST/15-2025-CTR-eng1758171762.pdf)
- [Notification 13/2017-Central Tax (Rate), revised to 01.04.2019](https://www.gstcouncil.gov.in/sites/default/files/2024-02/13-reverse_charge-cgst-01.04.2019-revised.pdf)
- [Notification 11/2017-Central Tax (Rate), consolidated (ICAI print)](https://d23z1tp9il9etb.cloudfront.net/download/gstlaw/NOTIFICATION%20NO.%2011_2017-CENTRAL%20TAX%20%28RATE%291724408331.pdf)
- [Central Goods and Services Tax Act, 2017](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)
- [CGST Rules, 2017 (Part A)](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)
- [Integrated Goods and Services Tax Act, 2017](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)
- [Notification 5/2017-Central Tax (copy)](https://cdn.teachoo.com/8d871734-3787-499e-a2b3-7075964b5385/notfctn-5-central-tax-english.pdf)
- [Notification 12/2017-Central Tax (Rate), consolidated (ICAI print)](https://d23z1tp9il9etb.cloudfront.net/download/gstlaw/NOTIFICATION%20NO.%2012_2017-CENTRAL%20TAX%20%28RATE%291724408407.pdf)
- [Occupational Safety, Health and Working Conditions Code, 2020 (Gazette copy)](https://www.mhrspl.com/uploads/5/6/5/4/56541763/the_osh_and_working_conditions_act_2020_goi_gazette.pdf)
- [Code on Wages, 2019](https://meglc.gov.in/labour_codes/THE%20CODE%20ON%20WAGES,%202019.pdf)
- [Code on Social Security, 2020](https://prsindia.org/files/bills_acts/acts_parliament/2020/Code%20On%20Social%20Security,%202020.pdf)
- [Employees’ Provident Funds Scheme, 2026 (EPFO copy)](https://pdunass.epfo.gov.in/wp-content/uploads/pdunass-documents/research/e-resources/labour-codes/schemes-2026/epf-scheme-2026.pdf)
- [EPFO FAQs on revision of the statutory wage ceiling](https://pmvbry-cdn.epfindia.gov.in/wp-content/uploads/2026/09/EPFO_Wage_Ceiling_FAQs.pdf)
- [Private Security Agencies (Regulation) Act, 2005](https://prsindia.org/files/bills_acts/acts_parliament/2005/the-private-security-agencies-%28regulation%29-act-2005.pdf)
- [Code on Wages (Central) Rules, 2026 (meglc.gov.in, claim 03-216)](https://meglc.gov.in/labour_codes/Code%20on%20Wages%20%28Central%29%20Rules,%202026.pdf)
- [asb.html (indasaccess.icai.org, claim 04-060)](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=110)
- [printrelease.aspx (pib.gov.in, claim 03-082)](https://www.pib.gov.in/newsite/printrelease.aspx?lang=2&reg=48&relid=190452)
- [THE CODE ON SOCIAL SECURITY, 2020 (meglc.gov.in, claim 03-033)](https://meglc.gov.in/labour_codes/THE%20CODE%20ON%20SOCIAL%20SECURITY,%202020.pdf)
- [265620 (egazette.gov.in, claim 02-038)](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)
- [tds tcs recent reforms provisions pdf (incometaxindia.gov.in, claim 11-064)](https://www.incometaxindia.gov.in/documents/d/guest/tds-tcs-recent-reforms-provisions-pdf)
- [content (indiacode.gov.in, claim 01-324)](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)
- [notfctn 70 central tax english 2020 (gstcouncil.gov.in, claim 01-076)](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-70-central-tax-english-2020.pdf)
- [release notes (einvoice6.gst.gov.in, claim 01-103)](https://einvoice6.gst.gov.in/content/release-notes/)
- [19 2022 ct eng 1 (gstcouncil.gov.in, claim 01-225)](https://gstcouncil.gov.in/sites/default/files/2024-05/19-2022-ct-eng_1.pdf)
- [Creation of Outward Supplies Return in GSTR 1.htm (tutorial.gst.gov.in, claim 11-044)](https://tutorial.gst.gov.in/userguide/returns/Creation_of_Outward_Supplies_Return_in_GSTR-1.htm)
- [cir 172 04 2022 cgst (gstcouncil.gov.in, claim 01-233)](https://www.gstcouncil.gov.in/sites/default/files/2024-06/cir-172-04-2022-cgst.pdf)
- [income tax act 2025 as amended by fa act 2026 pdf (incometaxindia.gov.in, claim 03-221)](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf)
- [En Notified IT Rules 2026 20 03 2026 (incometax.gov.in, claim 02-134)](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)
- [Webinar PPT for 3CA 3CD 3CB 3CD 13.09.2024 (incometax.gov.in, claim 02-218)](https://www.incometax.gov.in/iec/foportal/sites/default/files/2024-09/Webinar%20PPT%20for%203CA-3CD_3CB-3CD_13.09.2024.pdf)
- [income tax forms (incometax.gov.in, claim 02-366)](https://www.incometax.gov.in/iec/foportal/help/all-topics/e-filing-services/income-tax-forms)
- [c04cb2d8b2c5c0cf867ffa37f23f7f43 (labour.gov.in, claim 03-085)](https://www.labour.gov.in/static/uploads/2026/12/c04cb2d8b2c5c0cf867ffa37f23f7f43.pdf)
- [da640b1558a315e81e22ce5ac12f463f (labour.gov.in, claim 03-036)](https://www.labour.gov.in/static/uploads/2026/11/da640b1558a315e81e22ce5ac12f463f.pdf)
- [730db9e9a2b244dba77b741b37fd842d (labour.gov.in, claim 03-072)](https://www.labour.gov.in/static/uploads/2026/06/730db9e9a2b244dba77b741b37fd842d.pdf)
- [content (indiacode.gov.in, claim 02-214)](https://indiacode.gov.in/server/api/core/bitstreams/0a6e666f-ea51-4b64-b92c-74fae64c80b7/content)
- [oshwc code 2020 (pdunass.epfo.gov.in, claim 03-212)](https://pdunass.epfo.gov.in/wp-content/uploads/pdunass-documents/research/e-resources/labour-codes/oshwc-code-2020.pdf)
- [c328da14bbb15fc4ad571dc33e7a4ab3 (labour.gov.in, claim 03-229)](https://www.labour.gov.in/static/uploads/2025/06/c328da14bbb15fc4ad571dc33e7a4ab3.pdf?v=20261019174322)
- [asb.html (indasaccess.icai.org, claim 04-233)](https://indasaccess.icai.org/Volume-III-25-26/AS/asb.html?a=116)
- [september newsletter (gstcouncil.gov.in, claim 01-341)](https://gstcouncil.gov.in/sites/default/files/2025-10/september_newsletter.pdf)

### Product documentation

- [Security agency workforce management software (NexaEx)](https://nexaex.in/blog/security-agency-workforce-management-software)
- [KAAPAN security guard management software (Braionics)](https://braionics.in/product/kaapan-security-guard-management-software)

### Secondary

- [Salary paid by manpower supplier is part of value: AAR report (Taxscan)](https://www.taxscan.in/payment-of-salary-by-supplier-cant-be-excluded-from-value-of-supply-for-the-purpose-of-valuation-under-gst-aar-read-order/138706)
- [Section 146 deduction for additional employee cost (TaxSocial)](https://taxsocial.pro/article/section-146-form-34-additional-employee-cost-deduction-income-tax-act-2025)
- [Section 29, Income-tax Act, 2025: employee welfare deductions (TaxProof)](https://taxproof.in/income-tax-act-2025/section-29-employee-welfare-deductions/)
- [ESIC General Regulations 2026 (TaxGst.in)](https://taxgst.in/esic-general-regulations-2026/)
- [Section 146, Income-tax Act, 2025 (Indian Kanoon)](https://indiankanoon.org/doc/176332531/)
- [Private Security Agencies Central Model Rules, 2020 (reproduction)](https://www.legitquest.com/act/private-security-agencies-central-model-rules-2020/9D5E)
- [MoLE Bonus 21k monthly (ascent-hr.com, claim 03-141)](https://ascent-hr.com/wp-content/uploads/2026/08/MoLE-Bonus-21k-monthly.pdf)
- [MOLE Bonus as of 7k (ascent-hr.com, claim 03-098)](https://ascent-hr.com/wp-content/uploads/2026/08/MOLE-Bonus-as-of-7k.pdf)
- [income tax act 2025 decoded part 5 rules 2026 form mapping (sschandak.com, claim 02-108)](https://sschandak.com/insights/income-tax-act-2025-decoded-part-5-rules-2026-form-mapping/)
