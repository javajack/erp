---
title: "Construction, contractors and real estate"
description: "The sector pack for works contractors, sub-contractors and labour contractors, fit-out firms, government contractors and real-estate developers."
sidebar:
  order: 8
---

[pack] SEC-CON requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. See [operation owners](#what-the-pack-contains) for [module: trade], [module: assets and projects], [module: payroll and HR]. Apply the [layer map](/product/layer-map/) across channels.

This pack sits on the finance core, with the project, inventory, selling and buying, and payroll modules. It is two related packs in one: **contracting** (you build for a client) and **development** (you build to sell). A tenant may enable both.

[Build guide for construction, contractors and real estate](/sectors/deep-dives/construction-and-real-estate/)

Terms used here. A **running-account (RA) bill** is a periodic bill for cumulative work measured to date, less earlier bills. **Retention** is money the client holds back until conditions are met. A **mobilisation advance** is paid to start work and recovered from later bills. A **secured advance** is paid against materials brought to site. A **bill of quantities (BOQ)** is the priced list of work items. **RERA** is the Real Estate (Regulation and Development) Act. **TDR** is transferable development rights and **FSI** floor space index. **JDA** is a joint development agreement between a landowner and a developer. **BOCW** means building and other construction workers.

## Who this covers

Sizes and visit patterns are common practice, not sourced.

| Sub-type | Typical structure | Who keeps books | Accountant visits |
|---|---|---|---|
| Civil and works contractor | Proprietor, firm or company; several sites | Accounts clerk at head office; site cashier | Monthly |
| Sub-contractor | Works for a main contractor | Owner or clerk | Monthly or quarterly |
| Labour contractor | Supplies workers or labour-only work | Owner plus muster clerk | Monthly |
| Interior and fit-out firm | Short projects, design and supply | Clerk | Monthly |
| Government contractor | Departmental contracts, measurement books, deductions at source | Clerk and a billing engineer | Monthly |
| Developer or builder | One company or a partnership or LLP per project | Accounts team | Weekly to monthly |

## How money moves

~~~mermaid
flowchart LR
  T[Tender or agreement] --> ADV[Advance received]
  T --> MAT[Materials and subcontract]
  MAT --> SITE[Site consumption and labour]
  SITE --> MB["Measurement and certification"]
  MB --> RA[RA bill]
  RA --> DED["Deductions: retention, advance, tax, cess"]
  DED --> BANK[Bank receipt]
  RA --> RET["Retention release later"]
  BK[Booking] --> DEM[Demand on milestone]
  DEM --> ESC["Project account under RERA"]
  ESC --> WD["Certified withdrawal"]
~~~

| Finance event | Source document | How often | Who does it |
|---|---|---|---|
| Advance from client | Agreement, bank advice, receipt voucher | Per contract | Accounts |
| Material bought for site | Order, goods receipt, supplier bill | Daily | Purchase |
| Petty cash at site | Vouchers, site cash book | Daily | Site cashier |
| Labour attendance and wages | Muster roll, contractor bill | Daily to fortnightly | Site supervisor |
| Measurement and RA bill | Measurement book, certificate | Monthly or by milestone | Engineer, then accounts |
| Sub-contractor bill | Measurement, work order | Monthly | Accounts |
| Retention and guarantee release | Completion or defect-liability certificate | Occasional | Accounts |
| Booking and demand | Agreement for sale, demand letter | Per milestone | Sales, accounts |
| Project-account withdrawal | Engineer, architect and accountant certificates | As needed | Accounts |
| Month and year close | Cost to complete estimate, WIP count | Monthly | Accountant |

## Masters and documents

### Master fields beyond the core

| Master | Field | Why |
|---|---|---|
| Project or contract | Type (works, supply and labour, pure labour, development), site State and address, client type (government, registered, unregistered) | Tax and reporting |
| Contract | Value, BOQ, retention percentage and cap, advance terms and recovery rate, escalation formula, defect-liability period, guarantee list | Billing and follow-up |
| BOQ item | Unit, rate, approved quantity, variation flag | RA bill |
| Development project | RERA registration number and validity, project account numbers, estimated land and construction cost, affordable-test facts | RERA, GST and revenue |
| Unit | Type, carpet area, agreement value, land share, booking and completion dates | GST rate and revenue |
| Party (sub-contractor, labour contractor) | PAN, entity type, licence number and validity, PF and ESI codes | Tax and labour compliance |
| Party (client) | Deductor flags for income tax, GST and cess; guarantee beneficiary | Expected deductions |
| Entity | GST registration per State, TAN, BOCW registration, contractor class | Returns |

### Documents

| Document | Issued or received | Content and notes |
|---|---|---|
| RA bill as tax invoice | Issued | Core invoice fields (`01-064`), contract and work order number, bill number, cumulative and current quantity, deductions shown below the invoice value |
| Receipt voucher for advance | Issued | Advance for services is taxed on receipt (`01-044`, `01-066`) |
| Delivery challan for site transfer | Issued | Rule 55 fields; e-way bill above the threshold (`01-068`, `01-110`) |
| Credit and debit notes | Issued | Price escalation and reductions; time limit (`01-069`, `04-264`) |
| Demand letter and agreement for sale | Issued | Project registration number, unit, stage, tax shown separately (design choice) |
| Completion certificate and occupancy | Received | Fixes whether a sale of building is outside GST (`S-CON-017`) |
| Withdrawal certificates | Received | Engineer, architect and chartered accountant (`S-CON-022`) |
| Deduction certificates and GST TDS statements | Received | Credit matching |

## Accounting treatment

### Chart overlay

The base chart has contract revenue (`R229`), unbilled conditional rights (`A025`), conditional retention (`A026`), customer advances (`L139`), subcontract retention payable (`L127`), loss contract provision (`L180`) and subcontract costs (`X278`). The overlay adds:

| Account role to add | Core group |
|---|---|
| Materials at site; contract work in progress; project inventory (land, development rights, construction) | Inventories |
| Mobilisation advance received; secured advance received; booking advances from buyers | Other current liabilities |
| Secured and mobilisation advances given to sub-contractors | Other current assets |
| RERA project account; RERA collection account | Bank |
| Guarantee margin deposit; earnest and security deposits | Other assets |
| Guarantee register (memorandum, no value) | Off balance sheet |
| Labour cess deducted or payable; tax on contract deductions; GST TDS credit | Tax assets and liabilities |
| Site overheads; plant hire; defect-liability provision | Expenses and provisions |

### Revenue timing and valuation

- **Contractors on AS.** AS 7 measures stage of completion by cost proportion, survey or physical progress; progress payments may not reflect work done (`S-CON-034`). Variations, claims and incentives count only when probable and measurable (`S-CON-035`). Retentions are part of progress billings and are shown separately (`S-CON-032`). An expected loss is expensed at once (`S-CON-033`).
- **Ind AS entities** apply the over-time tests of Ind AS 115 (`04-110`, `04-111`, `04-112`).
- **Developers on AS** follow the ICAI real estate guidance note: recognise by percentage of completion only when all critical approvals to start the project are in hand (`S-CON-046`), construction and development cost incurred is at least 25% (`S-CON-028`), at least 25% of saleable area is contracted (`S-CON-029`) and at least 10% of each contract value is realised (`S-CON-030`); progress then uses total cost including land (`S-CON-031`). A sale with the features of a delivery of goods follows AS 9 instead. The pack never assumes percentage of completion for a developer without the framework and contract review.
- **Income tax** computes construction contract profit on percentage of completion under section 57, with retention money in revenue (`S-CON-036`) (`S-LIT-001`). This can differ from the books, so the difference is kept as an adjustment in the tax book, a [core] [parallel book](/core/dimensions-and-books/) that leaves the main accounts unchanged [decision OPUS-17].
- **Stock of units** is at the lower of cost and net realisable value (`04-052`); qualifying borrowing cost enters cost (`04-070`).
- On sale of stock below stamp duty value, section 53 substitutes the stamp value when it exceeds 110% of the price (`S-CON-037`) (`S-CON-050`).
- **Unsold finished stock.** A unit held as stock and not let has a nil annual value for two years from the end of the financial year of the completion certificate (`S-CON-051`). After that a notional rent can enter the tax working, so the pack lists such units for the accountant and posts nothing in the books.

### Dimensions

Project, site, block or tower, BOQ item or cost code, sub-contractor, and for developers the RERA registration.

### Worked entries

Illustrations. Rates are read from parameters; works contract at 18%, contractor tax at 2% or 1% and cess at 1% show the arithmetic.

### C1 Mobilisation advance received

₹5,00,000 plus tax, taxed on receipt because it will be adjusted against bills (`S-LGS-104`). If the client pays only ₹5,00,000 and adds no tax, that sum is treated as including tax: ₹4,23,728.81 advance and ₹76,271.19 tax at 18%.

| Account | Debit | Credit |
|---|---:|---:|
| Bank | ₹5,90,000 |  |
| Customer advances |  | ₹5,00,000 |
| Output CGST |  | ₹45,000 |
| Output SGST |  | ₹45,000 |
| **Total** | **₹5,90,000** | **₹5,90,000** |

### C2 RA bill to a government department

Work ₹10,00,000. This example assumes the work is newly earned at billing (J002). For earnings already posted by J019, use J020 to release the contract asset. Defer excess billing. See [project recognition](/modules/assets-and-projects/).

| Account | Debit | Credit |
|---|---:|---:|
| Trade receivables | ₹11,80,000 |  |
| Contract revenue |  | ₹10,00,000 |
| Output CGST |  | ₹90,000 |
| Output SGST |  | ₹90,000 |
| **Total** | **₹11,80,000** | **₹11,80,000** |

### C3 Receipt of that bill with deductions

Here the holdback is unconditional, identified on advice and not already split at billing. The cess has not already accrued. Otherwise clear the liability. Retention 5%, advance recovery ₹1,00,000 with its tax already paid; income tax 2%; GST TDS 1% plus 1%; labour cess 1% deducted by the client.

| Account | Debit | Credit |
|---|---:|---:|
| Bank | ₹9,62,000 |  |
| Retention receivable | ₹50,000 |  |
| Customer advances | ₹1,00,000 |  |
| Output CGST (paid on advance) | ₹9,000 |  |
| Output SGST (paid on advance) | ₹9,000 |  |
| Income-tax credit receivable | ₹20,000 |  |
| GST TDS credit | ₹20,000 |  |
| Labour cess cost | ₹10,000 |  |
| Trade receivables |  | ₹11,80,000 |
| **Total** | **₹11,80,000** | **₹11,80,000** |

### C4 Retention released after defect-liability period



| Account | Debit | Credit |
|---|---:|---:|
| Bank | ₹50,000 |  |
| Retention receivable |  | ₹50,000 |
| **Total** | **₹50,000** | **₹50,000** |

### C5 Sub-contractor bill

Individual sub-contractor: tax at 1%; retention ₹20,000.

| Account | Debit | Credit |
|---|---:|---:|
| Subcontract costs | ₹4,00,000 |  |
| Input CGST | ₹36,000 |  |
| Input SGST | ₹36,000 |  |
| Trade payables |  | ₹4,48,000 |
| Subcontract retention payable |  | ₹20,000 |
| Tax deducted at source payable |  | ₹4,000 |
| **Total** | **₹4,72,000** | **₹4,72,000** |

### C6 Material issued from site store



| Account | Debit | Credit |
|---|---:|---:|
| Contract work in progress | ₹2,50,000 |  |
| Materials at site |  | ₹2,50,000 |
| **Total** | **₹2,50,000** | **₹2,50,000** |

### C7 Year-end stage of completion

Contract ₹1,00,00,000, 40% complete on cost. Assume both billings and cumulative revenue already recognised are ₹35,00,000. J019 recognises the remaining ₹5,00,000. If prior recognition differs from billings, subtract the recognised amount instead.

| Account | Debit | Credit |
|---|---:|---:|
| Unbilled contract rights | ₹5,00,000 |  |
| Contract revenue |  | ₹5,00,000 |
| **Total** | **₹5,00,000** | **₹5,00,000** |

### C8 Expected loss

Revenue ₹1,00,00,000; revised cost ₹1,05,00,000; 40% complete, so ₹2,00,000 of the loss is already in the figures. Provide the rest.

| Account | Debit | Credit |
|---|---:|---:|
| Expected contract loss | ₹3,00,000 |  |
| Loss contract provision |  | ₹3,00,000 |
| **Total** | **₹3,00,000** | **₹3,00,000** |

### C9 Developer instalment from a buyer who deducts tax

Non-affordable flat: ₹6,00,000 instalment; effective 5% (7.5% on two-thirds); buyer deducts 1% on a property of ₹50 lakh or more. The base is the ₹6,00,000 without the separately shown GST. That applies the general circular on GST in services (`S-LIT-004`); no text speaks of this row by name, so the base is a setting. Club, parking, maintenance and similar charges are part of the consideration (`S-CON-053`).

| Account | Debit | Credit |
|---|---:|---:|
| RERA collection account | ₹6,24,000 |  |
| Income-tax credit receivable | ₹6,000 |  |
| Booking advances from buyers |  | ₹6,00,000 |
| Output CGST |  | ₹15,000 |
| Output SGST |  | ₹15,000 |
| **Total** | **₹6,30,000** | **₹6,30,000** |

### C10 Move 70% to the project account

This illustration assumes ₹6,00,000 as the eligible base. The base leaves out separately shown GST and does not reduce the collection for tax the buyer deducted. It is a State setting; see SEC-CON-R-033. The transfer task and confirmed bank movement are separate.

| Account | Debit | Credit |
|---|---:|---:|
| RERA project account | ₹4,20,000 |  |
| RERA collection account |  | ₹4,20,000 |
| **Total** | **₹4,20,000** | **₹4,20,000** |

### C11 Certified withdrawal

Assume an authorised withdrawal for the project’s construction costs within the certified cumulative limit (`S-CON-021`, `S-CON-022`). The operating bank line retains the project reference.

| Account | Debit | Credit |
|---|---:|---:|
| Operating bank | ₹3,00,000 |  |
| RERA project account |  | ₹3,00,000 |
| **Total** | **₹3,00,000** | **₹3,00,000** |

### C12 80% shortfall

Eligible purchases ₹1,00,00,000; registered ₹70,00,000; shortfall ₹10,00,000, of which cement from unregistered suppliers ₹4,00,000. The entry shows the combined effect: ₹72,000 on the cement is posted in the month of receipt and ₹1,08,000 on the other ₹6,00,000 at year end, each at 18%.

| Account | Debit | Credit |
|---|---:|---:|
| Project inventory | ₹1,80,000 |  |
| Reverse charge CGST payable |  | ₹90,000 |
| Reverse charge SGST payable |  | ₹90,000 |
| **Total** | **₹1,80,000** | **₹1,80,000** |

### C13 Money paid to a landowner under a JDA

Individual landowner; 10% deducted.

| Account | Debit | Credit |
|---|---:|---:|
| Project inventory, development rights | ₹50,00,000 |  |
| Trade payables |  | ₹45,00,000 |
| Tax deducted at source payable |  | ₹5,00,000 |
| **Total** | **₹50,00,000** | **₹50,00,000** |

### C14 Booking cancelled within the credit-note limit

Refund of instalment and tax.

| Account | Debit | Credit |
|---|---:|---:|
| Booking advances from buyers | ₹6,00,000 |  |
| Output CGST | ₹15,000 |  |
| Output SGST | ₹15,000 |  |
| Bank |  | ₹6,30,000 |
| **Total** | **₹6,30,000** | **₹6,30,000** |

### C15 Building cess paid in advance on self-assessment

Cost of construction ₹2,00,00,000 excluding land.

| Account | Debit | Credit |
|---|---:|---:|
| Project inventory | ₹2,00,000 |  |
| Bank |  | ₹2,00,000 |
| **Total** | **₹2,00,000** | **₹2,00,000** |

### C16 Wages paid for a defaulting labour contractor



| Account | Debit | Credit |
|---|---:|---:|
| Recoverable from contractor | ₹1,20,000 |  |
| Bank |  | ₹1,20,000 |
| **Total** | **₹1,20,000** | **₹1,20,000** |

### C17 Tax on the landowner's flats under an area-share JDA

A registered landowner gave development rights on or after 1 April 2019 for two flats. Similar flats sold to independent buyers at ₹60,00,000 each on the date nearest the transfer of rights. Total ₹1,20,00,000 less one-third for land is ₹80,00,000 (`S-LGS-022`); tax at 7.5% is ₹6,00,000, which is 5% of the total. It falls due on the completion certificate or first occupation, whichever is earlier (`S-LGS-023`). This entry assumes the agreement lets the developer recover the tax from the landowner. Where the developer bears it, debit project inventory.

| Account | Debit | Credit |
|---|---:|---:|
| Trade receivables, landowner | ₹6,00,000 |  |
| Output CGST |  | ₹3,00,000 |
| Output SGST |  | ₹3,00,000 |
| **Total** | **₹6,00,000** | **₹6,00,000** |

The value of the rights received and of the flats owed is a separate book entry that the accountant sets.

## GST

### Works contracts

A works contract is building or similar work on immovable property with transfer of goods, and is treated as a service (`11-017`, `11-018`). Place of supply for a site in India with both parties in India is the site (`11-090`), so the engine must use the site State.

| Supply | Rate on 27 December 2026 | Claim |
|---|---|---|
| Government work mainly earthwork (over 75%) | 18%, was 12% | `S-CON-001` |
| Sub-contract of that work to the main contractor | 18%, was 12% | `S-CON-002` |
| Offshore works contracts and other items left at 12% before | 18% from 22 September 2025 | `S-CON-049` |
| Other works contracts and commercial construction, government clients included | 18% with credit | `S-CON-003` |
| Pure labour for PMAY beneficiary house or a single residential unit | Nil, subject to conditions; the single unit must not be part of a residential complex | `S-CON-004`, `S-LGS-117` |
| New residential project, affordable | Effective 1% without credit | `S-CON-005` |
| New residential project, other | Effective 5% without credit | `S-CON-005` |
| Commercial units in a residential real estate project | Effective 5% without credit | `S-CON-047` |
| Commercial units in other real estate projects | Effective 12% with credit | `S-CON-047` |

Rates come from `gst.rate` by service class, client type and date. Cement is 18% (`S-CON-045`).

### Residential development

- **Affordable** means carpet area up to 60 square metres in metropolitan cities or 90 elsewhere and gross amount up to ₹45 lakh (`S-CON-006`); the metropolitan list is fixed in the notification (`S-CON-007`).
- **Land value** is deemed one-third of the total and actual land value may not be used under the notification (`S-CON-015`). A High Court has read this down where actual value is ascertainable and the appeal is pending in the Supreme Court (`S-CON-016`). No final ruling was found on 28 December 2026, so this point is unsettled law. [core] The tax engine applies the notification by default and records any contrary position with its advice reference.
- **80% rule.** At least 80% of inputs and input services, leaving out development rights, long-term lease, FSI, electricity, diesel, petrol and gas, must come from registered suppliers (`S-CON-008`). Shortfall is taxed at 18% under reverse charge (`S-CON-009`); cement from unregistered persons is taxed at the cement rate (`S-CON-010`). Accounts are project-wise and the year's shortfall goes into a return no later than June's (`S-CON-011`).
- **TDR and FSI.** For residential units booked before completion or first occupation the supply is exempt; on unbooked units it is 18% capped at 1% or 5% of unit value; for commercial units 18% (`S-CON-012`). The promoter pays by reverse charge (`S-CON-013`), at completion or first occupation for unbooked residential units (`S-CON-014`) (`S-LGS-024`).
- **Landowner's share of flats.** A developer who gives flats for development rights supplies construction service to the landowner. For a registered landowner the value is the price of similar flats to independent buyers nearest the date the rights were transferred, less the land share (`S-LGS-022`). The project rate applies, and the tax arises on the completion certificate or first occupation, whichever is earlier (`S-LGS-023`). A landowner who sells those flats earlier may take that tax as credit if it pays at least as much on them (`S-CON-054`). See C17. The valuation paragraph names a registered person only. For an unregistered landowner the same figure is the default, with a check at level warn.
- **Completed property.** Sale of land is outside GST, and so is sale of a building unless it is a taxable construction service (`S-CON-017`).

### Credit, documents, reverse charge and composition

- Works contract and own-account construction of immovable property are blocked credits, except works contract used for a further works contract (`S-CON-018`, `01-216`). A contractor's own inputs are creditable; a developer in the 1% or 5% scheme takes none.
- Renting of non-residential property by an unregistered person to a registered person enters reverse charge (`01-073`), with later exclusions such as composition recipients (`01-269`).
- Specified public bodies deduct GST at source: 1% central (and the State share) where the contract exceeds ₹2.5 lakh, excluding tax (`01-182`, `01-181`). Credit comes to the cash ledger (`01-187`).
- Whether a works contractor may opt for composition was not checked; the pack does not switch it on by default. Choosing it is a check at level warn that says eligibility was not checked. [decision SWEEP-SEC3-10] Added on 28 December 2026: the eligibility rule is now read. A works contractor may pay 6% on turnover up to ₹50 lakh if it makes no inter-State supply and no supply through an operator that collects tax (`S-LGS-103`). The check now tests those conditions and stays at level warn.
- Credit notes reduce tax only within the time limit and where the recipient reverses its credit (`04-262`, `04-264`). E-invoice applies above ₹5 crore (`01-084`) to the supplies the India pack determines.

### Returns

GSTR-1: business-to-business bills, unregistered buyer supplies, advances (tables 11A and 11B, `11-075`, `11-077`), notes. GSTR-3B: outward tax, reverse charge, credit and ineligible credit (ineligible credit, including what developers in the 1% and 5% schemes do not avail, goes in Table 4(B)(1) of the present form, although the 2019 notification named row 4(D)(2) (`S-CON-048`)).

## Income tax and other levies

| Area | Rule for the pack | Claim |
|---|---|---|
| Contractor and labour payments | Section 393(1) table 6(i) (old 194C): 1% individual or HUF, 2% others; ₹30,000 single, ₹1 lakh a year. Deducted on the full bill, retention included, when credited (`S-LIT-012`); nothing on release | `02-038`, `03-221` |
| Individual or HUF not otherwise required, large work payments | Table 6(ii) (old 194M): 2% above ₹50 lakh | `02-039` |
| Purchase of immovable property | Table 3(i) (old 194IA): 1% where consideration or stamp value is ₹50 lakh or more | `02-028` |
| JDA money consideration | Table 3(ii) (old 194IC): 10%, no threshold | `02-029` |
| Landowner under a registered JDA | Individual or HUF: capital gain taxed in the year of the completion certificate, on the stamp value of the share on that date plus money; selling the share earlier brings the tax forward. Other owners do not get this deferral | `S-CON-052` |
| Machinery and site rent | Table 2(ii) (old 194I): 2% on machinery, 10% on land and building, ₹50,000 a month | `02-027` |
| Fees to architects and engineers | Table 6(iii) (old 194J): 10% professional, 2% technical, ₹50,000 | `02-040`, `03-227` |
| Cash receipts | Section 186: ₹2 lakh or more not in cash | `02-137` |
| Property advances and loans | Sections 185 and 188: test from ₹20,000 | `02-138` |
| Presumptive tax | Section 58 row 1 within its limits | `02-126` |
| Building workers cess | 1% of construction cost excluding land and compensation; advance on self-assessment, final within 60 days of completion; 1% a month interest | `S-CON-038`, `S-CON-039`, `S-CON-040`, `S-CON-041` |

Stamp duty, registration charges, local development charges, royalty on minor minerals and State professional tax are State or local levies and are not rated here.

## Licences, registers and regulators

| Item | What changes in software | Claim |
|---|---|---|
| RERA registration | Project cannot be marketed or sold without it, unless land is up to 500 square metres or units up to eight (a State may lower this) | `S-CON-019`, `S-CON-020` |
| Project account | 70% of collections; withdrawal in proportion to completion with three certificates | `S-CON-021`, `S-CON-022` |
| RERA audit | Audit within six months of year end | `S-CON-023` |
| Buyer advance | No more than 10% before a registered agreement | `S-CON-024` |
| Defect liability | Five years from possession, rectify within thirty days | `S-CON-025` |
| Website disclosures | Quarterly bookings, approvals, status | `S-CON-026` |
| Delay or withdrawal | Refund with prescribed interest and compensation | `S-CON-027` |
| Labour | Contract labour rules from 50 contract workers; principal employer pays wages the contractor does not | `S-CON-042`, `S-CON-043` |
| Registers | Workers, hours, wages, leave, overtime, attendance, accidents | `S-CON-044`, `03-215` |
| Social security | Contract workers count as employees for it | `03-197`, `03-234` |

## Branches, chains and franchises

Contractors typically run several sites under one State registration; a site in another State may need attention to registration (the India pack decides). A developer often uses one entity per project, or a partnership, LLP or company with a landowner; [organisation patterns](/multi-entity/patterns/) cover joint ventures and sibling companies. Transfers of material between sites under one registration are location transfers with a challan; between registrations they are taxable supplies (`01-048`). Franchising is not typical here.

## Reports owners and accountants expect

| Report | Question it answers | How often |
|---|---|---|
| Project profit and loss with cost to complete | Will this job make money? | Monthly |
| RA bill register and unbilled work | What is done but not billed? | Weekly |
| Deduction reconciliation by client | Where did each rupee of the bill go? | Per receipt |
| Retention and guarantee ageing | What can be claimed now? | Monthly |
| Advance recovery schedule | How much advance is still owed? | Monthly |
| BOQ versus actual quantity | Where is overrun? | Weekly |
| Sub-contractor ledger and retention | What do we owe and hold? | Monthly |
| RERA account statement and 70% test | Is the project account compliant? | Monthly and yearly |
| 80% registered purchase tracker | Will a reverse charge arise? | Monthly |
| Revenue recognition working | Which projects crossed the thresholds? | Quarterly |
| Cess and labour compliance by site | Is each site covered? | Monthly |

## Pain points and tools in use today

Context only. Zoho Books offers fixed-cost and staff-hour project billing and ERPNext computes billing and costing from time and rates (`08-097`, `08-203`). Whether either handles measurement books, retention or project accounts was not examined. A [contractor using Vyapar](https://play.google.com/store/apps/details?gl=IN&hl=en_IN&id=in.android.vyapar) reports spreadsheet work for project profit (`D-CON-001`). An [ERPNext user](https://discuss.frappe.io/t/retention-money/127161) asks how to track a holdback (`D-CON-005`). Neither establishes how often deductions are lost. Added in audit as the reviewer's judgement, not researched: site cash is sent as a lump and its vouchers arrive weeks later; cement and steel issued are never compared with the work measured; and labour gangs are paid weekly advances that are not netted off their bills. SEC-CON-R-048 to SEC-CON-R-050 answer these.

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| Project dimension, costing, budgets | [module: assets and projects] | Standard settings | Day one |
| Chart overlay for contracts and development | [core] · sector configuration | Chart overlay | Day one |
| BOQ, measurement, RA bill | [module: trade] [module: assets and projects] · sector configuration | Pack labels and document template | Day one |
| Deduction split on receipt | [core] · sector configuration | Pack deduction labels | Day one |
| Retention, advance and guarantee registers | [core] · sector configuration | Register | Day one |
| Sub-contractor bills and retention | [core] [module: trade] · sector configuration | Pack terms | Day one |
| GST rates for works and residential schemes, 80% tracker | [core] · India statutory pack, sector configuration | Rule-pack parameter, report | Day one for contractors; next for developers |
| Unit inventory, booking and demand | [core] [module: assets and projects] · sector configuration | Field definitions, document template | Next |
| RERA account and withdrawal working | [core] · State content, sector configuration | Register, report | Next |
| Percentage of completion and tax book | [core] [module: assets and projects] · India statutory pack, sector configuration | Pack policy and report | Next |
| Cess and labour registers | [core] [module: payroll and HR] · India statutory pack | Register | Next |
| Bank feeds for project accounts | [core] | File map | Day one |
| RERA portal filing support | [core] · State content, sector configuration | Pack format | Later |
| Billing and deduction-matching agent | [core] · sector configuration | Pack template | Next |

## Requirements

Checks on this page follow the [flexibility principle](/product/flexibility-principle/). The levels are off, inform, warn, ask for a reason, ask for approval and stop. The product sets none to stop, and the entity may raise any check. Each override is recorded (who, when, what the check said, the reason) and shown on the exception list.

### Contracts and running-account bills

| Id | Requirement | Basis |
|---|---|---|
| SEC-CON-R-001 | A contract must hold value, BOQ, retention rate and cap, advance terms, escalation formula, defect-liability period and guarantees, each version dated. | Design decision: bills depend on the terms in force. |
| SEC-CON-R-002 | An RA bill must show, per BOQ item, previous, current and cumulative quantity and amount, computed from approved measurements by default. Billing a measurement not yet approved is a check at level ask for a reason. [decision SWEEP-SEC3-11] | Design decision: cumulative billing avoids double claims. |
| SEC-CON-R-003 | Cumulative quantity above the approved BOQ quantity, with no approved variation to cover it, must be a check at level warn. [decision SWEEP-SEC3-12] | Design decision: control of excess billing. |
| SEC-CON-R-004 | When certification is below the claim, default the invoice to the certified amount and keep the difference as an unbilled claim memo. Warn on a different billing basis. Assess earnings independently. | `S-CON-035` |
| SEC-CON-R-005 | Line amounts must round to paise and the invoice total by the core round-off setting. | Design decision: consistent with core. |
| SEC-CON-R-006 | [India] Default the RA invoice to gross certified work. Warn if settlement deductions reduce taxable value and show the tax difference. Record a genuine price change separately. | Design decision: deductions are payments, not price reductions. |
| SEC-CON-R-007 | Escalation must be a separate line or debit note computed from the contract formula and dated index values, and a reduction must be a credit note. | `01-069` |

### Retention, advances and guarantees

| Id | Requirement | Basis |
|---|---|---|
| SEC-CON-R-008 | Retention must be computed from the contract rate and cap and aged by release condition and expected date. Keep a conditional right in contract assets until it becomes unconditional (J021). Split an unconditional right once at billing (J020) or on later advice if previously unsplit (J055). | `S-CON-032` |
| SEC-CON-R-009 | Retention is released against a recorded certificate or event, and aged separately from trade dues. Releasing it without one must be a check at level warn. [decision SWEEP-SEC3-13] | `S-CON-032` |
| SEC-CON-R-010 | An advance received must be held as a liability and recovered at the contract rate from each bill, never below zero, with the balance shown on the bill. | Design decision: recovery is contractual. |
| SEC-CON-R-011 | [India] Tax paid on an advance for services must be adjusted against the invoice that absorbs it, and reported in the advance-adjustment table. | `01-044`, `11-075`, `11-077` |
| SEC-CON-R-012 | Performance and advance guarantees must be a register with bank, amount, margin, expiry and claim period, warning before expiry. | Design decision: lapse is a cash risk. |
| SEC-CON-R-013 | A receipt must be applied to a bill with named deduction lines (retention, advance, income tax, GST TDS, cess, penalty, other), and an unexplained short payment must stay open. | Design decision: every rupee must be traceable. |

### GST on contracts and site movement

| Id | Requirement | Basis |
|---|---|---|
| SEC-CON-R-014 | [India] The place of supply for works on immovable property must be the site State and the rate must be chosen from parameters by service class, client type and date. | `11-090`, `S-CON-001`, `S-CON-003` |
| SEC-CON-R-015 | [India] Government earthwork classification must ask for the earthwork share and test it against `gst.works.earthwork_share`. If it is not recorded, the bill goes through at the general works contract rate from parameters, marked for review, and an exception asks for the share. [decision SWEEP-SEC3-14] | `S-CON-001`, `S-CON-002` |
| SEC-CON-R-016 | [India] GST TDS credit must be matched to the deductor statement. Using unmatched credit is a check at level warn that shows the consequence. [decision SWEEP-SEC3-15] | `01-182`, `01-187` |
| SEC-CON-R-017 | [India] Input credit on works contract or own-account construction of immovable property must be blocked by default unless the input is used for further works contract supply. A person may override the computed figure with a reason, as the [tax engine](/core/tax-engine/#stored-once-never-recomputed) allows. [decision SWEEP-SEC3-4] | `S-CON-018`, `01-216` |
| SEC-CON-R-018 | [India] Material moved between sites must travel on a challan with rule 55 fields, with an e-way bill when the threshold applies. | `01-068`, `01-110` |
| SEC-CON-R-019 | Client-issued material must be a quantity register with no cost, showing received, used, wasted and returned by project. | Design decision: the contractor does not own it. |
| SEC-CON-R-020 | Whether client-supplied material enters taxable value must be a contract setting with an advice note and no default. Until it is set, a bill still goes through with the material left out of value, marked provisional, and an exception asks for the setting. [decision SWEEP-SEC3-16] Added on 28 December 2026: the question the setting asks is whose duty the material is. If the contract makes supply the client's duty, its value stays out. If the contractor was bound to supply it and the client paid for it, the value is added. | `S-LGS-105` |

### Costing and revenue

| Id | Requirement | Basis |
|---|---|---|
| SEC-CON-R-021 | Every purchase, issue, wage, hire and subcontract line on a project must carry project and cost code. A line on a project account without them still posts, with the entity's default cost centre if there is one, and an exception asks for the project and code. [decision SWEEP-SEC3-17] | Design decision: WIP must be complete. |
| SEC-CON-R-022 | Stage of completion must be computed by the contract's chosen method (cost, survey or physical), with costs not reflecting work done left out. | `S-CON-034` |
| SEC-CON-R-023 | The cost-to-complete estimate must be versioned; a change must affect the current period only. | Design decision: estimates change prospectively. |
| SEC-CON-R-024 | An expected loss must be provided in full when the estimate is approved. | `S-CON-033` |
| SEC-CON-R-025 | For a developer on AS, a revenue run must by default include a contract only when critical approvals are recorded and all three numeric guidance-note tests pass, tested per contract and project, using parameters `rev.re.cost_min`, `rev.re.area_min`, `rev.re.collection_min`. Including another contract is a check at level warn that shows the effect on the statutory statements. [decision SWEEP-SEC3-18] | `S-CON-028`, `S-CON-029`, `S-CON-030`, `S-CON-046` |
| SEC-CON-R-026 | A revenue run must show the working, post the change since the last run and be reversible as a whole run, which is the default. One contract may instead be corrected by a new adjustment entry, with a reason. The adjustment is linked to the run, so the next run and any later reversal of the whole run take it into account and no amount is recognised or reversed twice. [decision SWEEP-SEC3-19] | `S-CON-031` |
| SEC-CON-R-027 | [India] The tax book must compute contract profit on percentage of completion with retention included, and report the difference from the accounting book. | `S-CON-036` |
| SEC-CON-R-028 | [India] A sale of stock land or building below stamp value beyond the tolerance must be flagged and the tax book adjusted. | `S-CON-037` |

### Residential development and RERA

| Id | Requirement | Basis |
|---|---|---|
| SEC-CON-R-029 | [India] A booking for a project that needs registration and has none must be a check at level ask for a reason by default, using `rera.exempt_area` and `rera.exempt_units` by State. The screen states in plain words the statutory consequence: the project cannot be marketed or sold without registration. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC3-20] | `S-CON-019`, `S-CON-020` |
| SEC-CON-R-030 | [India] The affordable test must use carpet area, city class and gross amount including all charges the notification counts, and record the facts used on the unit. | `S-CON-006`, `S-CON-007` |
| SEC-CON-R-031 | [India] Demands must by default deduct the land share in `gst.re.land_share` before computing tax and show the deduction separately; a different land value should carry an advice reference, and using one without it is a check at level warn. [decision SWEEP-SEC3-21] | `S-CON-015`, `S-CON-016` |
| SEC-CON-R-032 | [India] An advance or fee above `rera.advance_limit` of unit cost without a registered agreement must be a check at level ask for a reason by default. The screen states in plain words the statutory consequence: no more than that limit may be taken before a registered agreement. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC3-22] | `S-CON-024` |
| SEC-CON-R-033 | [India] Each collection must compute the project-account share at `rera.deposit_share` and create the transfer task. The base is a State setting. Until the State rule is loaded, the default is the collection without separately shown GST and without reducing it for tax the buyer deducted, with a check at level warn that also shows the share on the amount including GST. | `S-CON-021` |
| SEC-CON-R-034 | [India] A withdrawal from the project account without the three certificates, or above the certified percentage less earlier withdrawals, must be a check at level ask for a reason, because it protects money held for buyers, and shows the consequence before any payment instruction is sent. [decision SWEEP-SEC3-23] | `S-CON-022` |
| SEC-CON-R-035 | [India] The yearly audit pack must list collections, transfers, withdrawals and project spend for each registration. | `S-CON-023` |
| SEC-CON-R-036 | [India] The registered-purchase tracker (threshold `gst.re.registered_min`) must classify every inward supply by project as registered, unregistered or excluded, forecast the year-end shortfall and post reverse charge at the parameter rates, cement separately. | `S-CON-008`, `S-CON-009`, `S-CON-010`, `S-CON-011` |
| SEC-CON-R-037 | [India] TDR and FSI must be recorded by project with the booked and unbooked area split at completion, computing exempt and taxable portions with the cap. | `S-CON-012`, `S-CON-013`, `S-CON-014` |
| SEC-CON-R-051 | [India] An area-share JDA must hold the landowner, its registration, the date the rights were transferred, the flats promised and the price of similar flats to independent buyers nearest that date. On the completion certificate or first occupation, whichever is earlier, the system must raise a task and a draft tax invoice on the landowner at the project rate. A missing price is a check at level warn and the draft uses the nearest price on record. | `S-LGS-022`, `S-LGS-023`, `S-CON-054` |
| SEC-CON-R-038 | [India] A sale of a building with the whole price received after completion certificate or first occupation must carry no GST. | `S-CON-017`, `S-CON-005` |
| SEC-CON-R-039 | [India] Defect reports within the liability period must be dated against possession and tracked to closure within `rera.rectify_days`. | `S-CON-025` |
| SEC-CON-R-040 | [India] The quarterly disclosure data (bookings, approvals, status) must be exportable. | `S-CON-026` |

### Labour, cess and sub-contractors

| Id | Requirement | Basis |
|---|---|---|
| SEC-CON-R-041 | [India] Each site must carry a cess computation at `bocw.rate` on construction cost excluding land, with advance, final assessment date and interest. | `S-CON-038`, `S-CON-039`, `S-CON-040`, `S-CON-041` |
| SEC-CON-R-042 | [India] Cess deducted by a client must be matched against the site liability. Paying more than the liability that remains is a check at level warn. [decision SWEEP-SEC3-24] | Design decision: avoids double payment. |
| SEC-CON-R-043 | [India] Approving a labour contractor bill when the licence has expired or wage and contribution proofs for the period are missing must be a check at level ask for a reason. The bill is recorded either way. [decision SWEEP-SEC3-11] | `S-CON-042`, `S-CON-043` |
| SEC-CON-R-044 | [India] Wages paid for a defaulting contractor must post as recoverable and be set off against its next bill. | `S-CON-043` |
| SEC-CON-R-045 | [India] Sub-contractor withholding must use the payee type and thresholds in `tds.contract` on the transaction date. | `02-038` |
| SEC-CON-R-046 | [India] Contract-worker registers must be produced by site from the muster. | `S-CON-044` |

### Site cash, materials and labour advances

Added in audit. These answer pains that the research did not source; see the note under Pain points.

| Id | Requirement | Basis |
|---|---|---|
| SEC-CON-R-048 | Each site must be able to hold a cash imprest in the name of a person. Money sent to the site is an advance to that person, not an expense. Each voucher entered against it carries project, cost code, payee and a photo of the bill where there is one, and reduces the imprest. The imprest balance per person is shown daily, and a balance with no voucher for more than a set number of days (default 15) is an exception. [India] A cash payment to one payee in one day above the cash expense limit parameter is a check at level warn that shows the disallowance (`02-139`). | Design decision: site cash is where cost is lost or late; `02-139` |
| SEC-CON-R-049 | For each project the system must produce a material reconciliation for the main materials the entity lists (by default cement, steel, aggregate, sand, bricks or blocks): received at site, issued to work, expected consumption from measured quantities multiplied by the entity's norm per BOQ item, stock by count, and the variance in quantity and value. A variance above a set percentage (default 5%) is an exception for the project manager. Where no norms are entered the report still shows received, issued and stock. | Design decision: wastage and theft show only against measured work |
| SEC-CON-R-050 | Advances to a sub-contractor or labour gang (weekly subsistence payments included) must be held as an advance against that party and work order, and shown and recovered on its next bill, so that the bill prints gross work, tax, retention, tax deducted, advances recovered and net payable. An advance that takes the party's total advances above the value of its measured work not yet billed is a check at level warn that shows both figures. | Design decision: overpaid gangs leave the site |

### Agents

| Id | Requirement | Basis |
|---|---|---|
| SEC-CON-R-047 | The deduction-matching agent may propose a split of a receipt and must not post without approval. [decision SWEEP-SEC3-25] | Design decision: wrong splits distort tax credits. |

## Edge cases and scenarios

| No. | Situation | Treatment |
|---|---|---|
| 1 | Client pays less than the bill with no advice | Apply what is received; leave the balance open. Do not invent a deduction. |
| 2 | Retention released after five years, partly forfeited for defects | Receive the paid part; write off the rest as defect cost. Issue a credit note only if the price is reduced and the time limit allows (`04-264`); else no tax adjustment. |
| 3 | Escalation agreed two years after completion | Debit note or supplementary bill; the rate to apply is not verified, so issuing it is a check at level ask for a reason, for the accountant to review. [decision SWEEP-SEC3-11] |
| 4 | Rate changed on 22 September 2025 while a bill straddled it | Apply time-of-supply rules to each receipt and invoice (the 56th Council FAQ lists the cases); never re-rate posted bills silently. |
| 5 | Mobilisation advance larger than remaining work after descoping | Recover only what bills allow; refund the rest. Where only a receipt voucher was issued for the advance, the refund goes on a refund voucher and the tax paid on that part is taken back through the advance-adjustment table of the return. A credit note is the document only where a tax invoice had been issued, and then within its time limit. (The refund voucher rule is added in audit from the reviewer's own knowledge of CGST section 31(3)(e), not from the claims file.) |
| 6 | Booking cancelled after the credit-note time limit | Cancel the booking. By default there is no tax reversal; raising one is a check at level warn that shows the time limit has passed. Refund is a payment; the tax not adjustable is expensed or recovered per the agreement. [decision SWEEP-SEC3-26] |
| 7 | Flat booked at ₹44 lakh, extra charges take it to ₹46 lakh | The unit no longer passes the affordable test. Recompute all demands and raise the differential. This is a check at level ask for a reason; the entity may require the accountant's approval. [decision SWEEP-SEC3-11] |
| 8 | Project passes the 25% cost test but one buyer has paid only 8% | By default no revenue for that contract; include others that pass. Including it is a check at level warn. [decision SWEEP-SEC3-18] |
| 9 | Registered purchases fall to 70% and some of the gap is cement | Tax cement at its rate, then the remaining shortfall at 18% (C12). |
| 10 | Withdrawal certificate shows 45% but books show 38% | Flag the gap for review before release; a withdrawal above the certified 45% is a check at level ask for a reason. [decision SWEEP-SEC3-23] |
| 11 | Client free-issue steel is short at count | No value entry; report the quantity; book any recovery the client charges as site expense. |
| 12 | Unbooked units sold after completion | No GST on the sale; TDR tax on the unbooked share arises at completion, capped. |
| 13 | Sub-contractor business converts from proprietor to company | The new PAN is a new party; its rate is 2% from then; earlier bills unchanged. |
| 14 | Contract expected to lose money before work starts | Provide the whole loss when the estimate is approved. |
| 15 | Buyer of a flat deducts 1% but files late | Keep the credit as unmatched until it appears; do not treat the 1% as an unpaid demand. |

## Not verified and open questions

- The base for the 70% project account, its account structure, and the State forms, interest rate and quarterly formats are held in the State overlay, and until a State is loaded the default and warning in SEC-CON-R-033 apply. (State-specific)
- Whether actual land value may replace the one-third deduction is before the Supreme Court; the default is one-third, and a stated land price shows both values with a warning. (unsettled law)
- Building cess exemptions and the State collection procedure differ, so the 1% is a dated value and the deduction on the client's bill is accepted as shown. (State-specific)
- Joint venture and consortium accounting for government contracts depends on the agreement, so the pack keeps a project dimension and share per member and leaves the method to the accountant. (needs adviser)
- The book value of development rights received and flats owed under an area-share JDA depends on the accounting framework, so C17 posts only the tax and a check at level warn asks for the value. (needs adviser)
- The value of construction service to an unregistered landowner is not stated in the valuation paragraph, so the default follows the rule for a registered one with a warning. (needs adviser)
## Verification

Checked on 27 December 2026. 45 statutory claims were re-opened: 45 confirmed, 0 corrected, 0 unconfirmed. Three claims were added (`S-CON-046` to `S-CON-048`).

No claim figure changed. The page was corrected as follows.

- Percentage of completion for developers also needs all critical approvals (`S-CON-046`).
- Commercial units were missing from the rate table: 5% or 12% effective by project type (`S-CON-047`).
- GSTR-3B row for ineligible credit changed from 4(D)(2) to 4(B)(1) (`S-CON-048`).

On 28 December 2026 the open points were taken up again. The works contract rates, pure-labour entries, sections 53, 57 and 67, the development rights notifications and section 15 were read in official text. C17 and SEC-CON-R-051 were added for the landowner's share of flats. The cess text is still a commentary.

## Sources

Primary

- [Recommendations of the 56th Meeting of the GST Council](https://gstcouncil.gov.in/sites/default/files/2025-09/press_release_press_information_bureau_0.pdf)
- [PIB FAQs on the decisions of the 56th GST Council](https://gstcouncil.gov.in/sites/default/files/2025-09/faq.pdf)
- [Notification No. 03/2019-Central Tax (Rate)](https://keralataxes.gov.in/wp-content/uploads/2018/07/notfctn-3-2019-cgst-rate-english.pdf)
- [CBIC (TRU) FAQ on real estate, F. No. 354/32/2019-TRU](https://www.gstcouncil.gov.in/sites/default/files/2024-02/faq-real-estate-sector.pdf)
- [Real Estate (Regulation and Development) Act, 2016 (UP RERA copy of the gazette)](https://www.up-rera.in/pdf/reraact.pdf)
- [Notification No. 11/2017-Central Tax (Rate), updated copy](https://gstcouncil.gov.in/sites/default/files/2024-02/11-rate_notification-cgst-01.04.2019.pdf)
- [Notification No. 12/2017-Central Tax (Rate), updated copy](https://gstcouncil.gov.in/sites/default/files/2024-02/12-exemption_cgst-01.04.2019-revised.pdf)
- [Notification No. 15/2025-Central Tax (Rate)](https://bcasonline.org/wp-content/uploads/2025/09/No.15-2025-Central-Tax-Rate.pdf)
- [CBIC Circular No. 170/02/2022-GST](https://www.gstcouncil.gov.in/sites/default/files/2024-06/cir-170-02-2022-cgst.pdf)
- [Companies (Accounting Standards) Rules, 2021 (gazette copy)](https://cdn.taxguru.in/wp-content/uploads/2021/06/Companies-Accounting-Standards-Rules-2021.pdf)

Product documentation (through existing research claims)

- [Zoho Books project billing](https://www.zoho.com/in/books/help/projects/functions.html)
- [ERPNext project costing](https://docs.frappe.io/erpnext/project-costing)

Secondary

- [BUSY: SAC 9954 rates after 22 September 2025](https://busy.in/sac-code-9954/)
- [ICAI Guidance Note on Accounting for Real Estate Transactions (Revised 2012), reproduction](https://taxguru.in/chartered-accountant/guidance-note-accounting-real-estate-transactions-revised-2012.html)
- [Taxmann: BOCW cess under the Code on Social Security](https://www.taxmann.com/post/blog/analysis-bocw-cess-under-code-on-social-security)
- [Income-tax Act, 2025, section 57 (reproduction)](https://bharattax.co/income-tax/act-2025/section/57)
- [Income-tax Act, 2025, section 53 (reproduction)](https://bharattax.co/income-tax/act-2025/section/53)
- [Section 17 of the CGST Act (reproduction)](https://constitutionofindia.in/section-17-of-the-central-goods-and-services-tax-act-2017/)
- [Schedule III of the CGST Act (reproduction)](https://taxcode.in/schedule-iii-of-cgst-act-2017-activities-or-transactions-which-hall-be-treated-neither-as-a-supply-of-goods-nor-a-supply-of-services/)
- [Land-deduction dispute before the Supreme Court (report)](https://taxguru.in/goods-and-service-tax/gst-land-valuation-dispute-supreme-court-bars-coercive-recovery-directs-refund.html)
- [Occupational Safety, Health and Working Conditions Code, 2020, as on 28 November 2025 (hosted copy)](https://cjp.org.in/wp-content/uploads/2025/12/251128-OSH-Code-2020.pdf)
