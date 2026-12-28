---
title: "Automobile dealers and workshops"
description: "Sector pack for vehicle dealers, used-vehicle dealers, workshops and spare-parts and tyre traders."
sidebar:
  order: 15
---

[pack] SEC-AUT requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. See [operation owners](#what-the-pack-contains) for [module: trade], [module: inventory]. Apply the [layer map](/product/layer-map/) across channels.

This page specifies configuration over the core books; the [posting engine](/core/posting-engine/) does not change. Law is as at 28 December 2026. Rates and limits are [rule-pack parameters](/adaptability/rule-packs/).

Terms used here. OEM means the vehicle manufacturer. Floor-plan finance is a lender's funding of dealer stock. A pure agent pays a cost for the customer and recovers only that cost. A margin scheme taxes the dealer's margin on a used vehicle.

## Who this covers

| Sub-type | Typical structure | Who keeps books | Accountant visits |
|---|---|---|---|
| Two-wheeler dealer and sub-dealer | Showroom, service bay, sub-dealers | Accountant and cashier | Resident or weekly |
| Car and commercial-vehicle dealer | Company with several outlets | Accounts team | Resident |
| Used-vehicle dealer | Yard or shop | Owner with a clerk | Monthly |
| Multi-brand workshop | Service bays | Service clerk | Monthly |
| Spare-parts and tyre dealer | Counter and stores | Owner | Monthly |

Common practice, not sourced: sizes and visit patterns vary.

## How money moves

~~~mermaid
flowchart TD
  A["OEM invoice and stock in"] --> B["Floor-plan funding"]
  B --> C["Booking advance"]
  C --> D["On-road quotation"]
  D --> E["Invoice, registration and delivery"]
  E --> F["Loan disbursal and balance"]
  F --> G["Service, warranty and schemes"]
  G --> H["Month-end tax and funding repayment"]
~~~

| Finance event | Source document | How often | Who |
|---|---|---|---|
| Vehicle purchase | OEM invoice, chassis list | Daily | Stock clerk |
| Funding draw and interest | Lender statement `S-AUT-031` | Daily or monthly | Accounts |
| Booking | Booking receipt | Daily | Sales |
| Sale | Invoice, Form 21 `S-AUT-023` | Daily | Sales and accounts |
| Registration and insurance | Challan, policy | Per sale | RTO clerk |
| Job card billing | Job card | Daily | Service |
| Warranty claim | Claim to OEM | Weekly | Service |
| Schemes | Credit note or scheme statement | Monthly or quarterly | Accounts |

## Masters and documents

| Master | Extra fields |
|---|---|
| Vehicle unit | Chassis, engine, model, fuel, capacity, length, funding lot, registration |
| Part | Part number, supersession, warranty flag |
| Customer | Hypothecation, exchange vehicle, registration address |
| Lender and insurer | Commission terms, tax deduction |
| Service contract | Type, start, end, services remaining |

| Document | Fields to keep or print |
|---|---|
| Vehicle invoice | Chassis, engine, value, tax, tax collected at source `S-AUT-006`, hypothecation |
| Form 21 sale certificate | Required for registration `S-AUT-023` |
| Form 22 roadworthiness | From the manufacturer `S-AUT-024` |
| Form 19 register | Trade certificate trips `S-AUT-025` |
| Job card and service invoice | Chassis, kilometres, parts, labour |
| Used vehicle invoice | Margin scheme basis `S-AUT-010` |

Common practice, not sourced: the invoice also shows the model, variant and colour. Temporary registration details are recorded where issued `S-AUT-022`.

## Accounting treatment

See [chart of accounts](/core/chart-of-accounts/).

### Chart overlay

| Core group | Added accounts |
|---|---|
| Current assets | New vehicle stock (by unit), vehicle in transit, used vehicle stock, spare parts, warranty claims receivable, tax deducted receivable |
| Fixed assets | Demo vehicles, workshop equipment |
| Liabilities | Floor-plan loan, booking advances, registration and insurance collections payable, tax collected payable, deferred service contracts |
| Income | Vehicle sales, used vehicle sales, parts, labour, accessories, handling, warranty income, finance and insurance commission, scheme income |
| Expense | Vehicle cost, parts cost, funding interest, delivery and pre-delivery cost, warranty parts cost |

Dimensions: branch, brand, model, salesperson, technician, chassis, job card, lender.

### Valuation and revenue

Vehicles use specific identification by chassis; parts use weighted average or batch. Old stock is written down to net realisable value. Vehicle revenue is recognised on delivery, service revenue on completion, and contract revenue over the term `04-108`. Scheme income is accrued when the target is met and measurable.

### Worked journals

Amounts and rates are illustrative.

**J1. Vehicle received from OEM**, ₹8,00,000 plus 18% `S-AUT-003`.

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| New vehicle stock | 8,00,000 | |
| Input CGST | 72,000 | |
| Input SGST | 72,000 | |
| OEM payable | | 9,44,000 |

**J2. Lender pays the OEM; 60 days interest.**

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| OEM payable | 9,44,000 | |
| Floor-plan loan | | 9,44,000 |
| Funding interest | 14,160 | |
| Floor-plan loan | | 14,160 |

**J3. On-road sale.** Vehicle ₹9,00,000, handling ₹5,000, both at 18%; registration and road tax ₹80,000 and insurance ₹35,000 as pure agent; tax collected at 1% on the ₹10,62,000 vehicle value `S-AUT-006`.

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Customer | 11,93,520 | |
| Vehicle sales | | 9,00,000 |
| Handling income | | 5,000 |
| Output CGST | | 81,450 |
| Output SGST | | 81,450 |
| Registration collections payable | | 80,000 |
| Insurance collections payable | | 35,000 |
| Tax collected payable | | 10,620 |
| Vehicle cost | 8,00,000 | |
| New vehicle stock | | 8,00,000 |

J3 charges GST without including the tax collected at source `S-AUT-037`. The base for collection includes GST by default, because the Act speaks of the amount payable by the buyer `S-LIT-007`. That reading is not settled law. Without GST the value is ₹9,00,000 and nothing would be collected, so the base is a setting that warns when changed.

**J4. Pay registration and insurer.**

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Registration collections payable | 80,000 | |
| Insurance collections payable | 35,000 | |
| Bank | | 1,15,000 |

**J5. Old vehicle taken in exchange** at ₹2,00,000 from an individual.

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Used vehicle stock | 2,00,000 | |
| Customer | | 2,00,000 |

**J6. Used vehicle sold under the margin scheme** for ₹2,50,000; margin ₹50,000 taxed at 18% `S-AUT-012`.

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Customer | 2,59,000 | |
| Used vehicle sales | | 2,50,000 |
| Output CGST | | 4,500 |
| Output SGST | | 4,500 |
| Vehicle cost | 2,00,000 | |
| Used vehicle stock | | 2,00,000 |

**J7. Used vehicle sold at a loss** for ₹1,80,000 (cost ₹2,00,000); no tax `S-AUT-010`.

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Customer | 1,80,000 | |
| Used vehicle sales | | 1,80,000 |
| Vehicle cost | 2,00,000 | |
| Used vehicle stock | | 2,00,000 |

**J8. Warranty replacement invoiced to the OEM** (part ₹5,000, labour ₹1,000) `S-AUT-017`.

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Warranty claim receivable | 7,080 | |
| Warranty income | | 6,000 |
| Output CGST | | 540 |
| Output SGST | | 540 |
| Warranty parts cost | 4,000 | |
| Spare parts stock | | 4,000 |

**J9. Paid job card**, parts ₹3,000 and labour ₹1,500 at 18%, the rate for repair services.

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Customer | 5,310 | |
| Parts sales | | 3,000 |
| Labour income | | 1,500 |
| Output CGST | | 405 |
| Output SGST | | 405 |

**J10. Maintenance contract ₹12,000 received in advance; one of four services done.**

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Bank | 14,160 | |
| Deferred service contracts | | 12,000 |
| Output CGST | | 1,080 |
| Output SGST | | 1,080 |
| Deferred service contracts | 3,000 | |
| Labour income | | 3,000 |

**J11. OEM scheme payout of ₹50,000 by financial credit note**; no input credit reversal `S-AUT-019`. This entry is for a payout earned on sales performance, such as a target incentive. A discount or rebate tied to identified purchases reduces the cost of those units instead: credit New vehicle stock if the unit is unsold, or Vehicle cost if it is sold (SEC-AUT-R-033).

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| OEM payable | 50,000 | |
| Scheme income | | 50,000 |

**J12. Finance company pays commission ₹20,000 plus 18%, after 2% deduction** `S-AUT-009`.

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Bank | 23,200 | |
| Tax deducted receivable | 400 | |
| Commission income | | 20,000 |
| Output CGST | | 1,800 |
| Output SGST | | 1,800 |

**J13. Demo car capitalised** `S-AUT-014`.

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Demo vehicles | 8,00,000 | |
| Input CGST | 72,000 | |
| Input SGST | 72,000 | |
| OEM payable | | 9,44,000 |

## GST

| Supply | Treatment | Source |
|---|---|---|
| Small cars (see engine and length limits) | 18% | `S-AUT-001` |
| Larger cars; motorcycles above 350 cc | 40% | `S-AUT-002` |
| Motorcycles up to 350 cc, goods vehicles, parts | 18% | `S-AUT-003` |
| Electric vehicles | 5% | `S-AUT-004` |
| Compensation cess on vehicles | Nil | `S-AUT-005`, `S-AUT-034` |
| Used vehicles | 18% on the margin for every listed class since 16 January 2025, no credit on that vehicle; a negative margin is ignored | `S-AUT-010`, `S-AUT-011`, `S-LGS-067`, `S-LGS-068` |
| Paid servicing and repair labour | 18% | `gst.rate` by service code |
| Booking amount forfeited or a true penalty | No tax, as it is not payment for a supply. A charge that pays for a service, such as holding or delivery, is taxed at that service's rate | `S-LGS-070` |
| Insurance commission | Paid to an insurance agent, the insurer pays the tax under reverse charge; a dealership that is not such an agent charges 18% itself. The type is held on the insurer record | `S-LGS-012` |
| Free warranty replacement | No further tax | `S-AUT-016` |
| Claim invoiced by dealer to OEM | Taxable | `S-AUT-017` |
| Extended warranty sold later | Separate taxable service | `S-AUT-018` |
| Extended warranty sold with the vehicle | Part of the vehicle supply if the same supplier; separate service if the warranty supplier differs | `S-AUT-036` |
| Scrap tyres from unregistered persons | Reverse charge from 1 November 2026 | `S-AUT-029` |
| Electrical and electronic waste, including spent batteries classed there, from unregistered persons | Reverse charge from 1 November 2026 | `S-AUT-041` |
| Metal scrap from unregistered persons | Reverse charge since 10 October 2024 | `01-381` |
| These scraps and metal scrap bought from registered suppliers | GST tax deducted at source by the registered recipient: metal scrap since 10 October 2024, tyre and electronic scrap from 1 November 2026. The rate is 1% central plus 1% State tax, where the contract value without GST exceeds ₹2,50,000 | `01-183`, `S-AUT-041`, `S-LGS-007`, `S-LGS-009` |
| Income-tax collected at source on a vehicle | Not part of the GST value | `S-AUT-037` |

### Input credit

Passenger vehicles of up to thirteen seats are blocked except for listed uses, including further supply `01-214`. Demo vehicles are not blocked `S-AUT-014`, including agency-model dealers since the 2026 withdrawal `S-AUT-015`. A used-vehicle dealer on the margin scheme may still take credit on other inputs and services `S-AUT-013`, `S-LGS-069`.

### Discounts and schemes

A cash discount shown on the invoice lowers the value. A financial credit note needs no credit reversal `S-AUT-019`. Sale of a capitalised demo vehicle on which credit was taken is subject to the capital-goods rule of section 18(6) and rule 44(6), not only tax on the price `S-AUT-038`. From 1 November 2026 a section 34 credit note with reversal can reduce value without a prior agreement `S-AUT-021`. Promotion done for a defined fee is a separate supply `S-AUT-020`.

### Documents and returns

Covered dealers follow core e-invoice and e-way bill rules. From 1 January 2027 covered taxpayers must e-invoice self-invoices for reverse charge purchases from unregistered persons `S-AUT-042`. Margin scheme sales need a tax invoice that does not charge tax on the full price. Exempt and nil lines are reported separately.

### Place of supply

For an unregistered buyer the address on the invoice decides, and recording only the State's name is enough `S-LGS-065`. A walk-in buyer who gives an address in another State therefore pays integrated tax, and one who gives none is taxed at the showroom's State. For a registered buyer who takes delivery at the showroom, the place is where the movement ends for delivery to that buyer. The screen shows the tax type and the reason before saving, and staff write a State only when the buyer gives it.

## Income tax and other levies

| Matter | Rule | Old section | Source |
|---|---|---|---|
| Vehicle sale above ₹10 lakh | 1% collected under section 394(1); not from governments, embassies, local authorities or public sector passenger transport companies `S-AUT-039`. No collection by default on a sale to a dealer for resale: a 2016 circular said so `S-AUT-040` and continues under the 2025 Act so far as it is not inconsistent `S-LIT-002`. Tax collected is paid within seven days of the month end, 30 April for March `S-LIT-027` | 206C(1F) `02-081` | `S-AUT-006` |
| Benefit or perquisite from business | 10% above ₹20,000, deducted by a specified person, under section 393(1) | 194R `02-045` | `S-AUT-008` |
| Commission and brokerage | 2%, or for insurance commission the rates in force, above ₹20,000 under section 393(1). The rate in force for insurance commission is 2%, or 10% for a domestic company `02-023`. Proposed caps on distributor pay-outs are only a consultation and are not applied `S-AUT-033` | 194H `02-010`, 194D `02-010` | `S-AUT-009` |
| Cash receipt of ₹2,00,000 or more | Barred under section 186 | 269ST `11-093` | `S-AUT-032` |
| PAN on a sale of goods or services above ₹2,00,000 | Quoted by the buyer; a vehicle sale has its own limit in the same rule | not confirmed | `S-LIT-028` |

State road tax and registration fees vary by State and vehicle; they are parameters of a State pack and are not asserted here.

## Licences, registers and regulators

| Item | Software effect | Source |
|---|---|---|
| Trade certificate | Five-year validity; needed only for vehicles not registered even temporarily | `S-AUT-026` |
| Delivery only after registration | Delivery check at level warn [decision SWEEP-SEC3-1] | `S-AUT-022` |
| Registration application | Form 20 within seven days, Forms 21 and 22 attached | `S-AUT-023` |
| Trip register for trade certificate | Form 19 | `S-AUT-025` |
| Used-vehicle dealer authorisation | Five-year authorisation, electronic trip register | `S-AUT-027` |
| Insurance distribution | Proposed caps are not in force | `S-AUT-033` |

Dealer manufacturer codes, pollution and scrap-handling registrations were not researched.

## Branches, chains and franchises

Showrooms, workshops and sub-dealers hold their own stock and cash. A sub-dealer that buys from the dealer is a customer; one that sells on the dealer's account is a location or agent by the contract. Different States need separate GSTINs. See [multi-entity patterns](/multi-entity/patterns/).

## Reports

| Report | Question it answers | How often |
|---|---|---|
| Stock by chassis with age and funding cost | Which units cost money | Daily |
| Funding utilisation | How much headroom | Daily |
| Pending registrations | Which deliveries lack papers | Daily |
| Gross margin per vehicle | Which models earn | Monthly |
| Warranty claims open | What OEM owes | Weekly |
| Job card revenue | Workshop productivity | Daily |
| Collections payable | Money held for RTO and insurers | Weekly |

## Pain points and tools in use today

Lenders offer inventory funding per dealer `S-AUT-031`. Dealer software vendors describe serialised stock, job cards and warranty claim splits; these pages were seen only in search results and are context, not requirements. Common practice, not sourced: dealers reconcile manufacturer scheme statements in spreadsheets.

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| Ledgers, tax, documents | [core] | Configuration | Day one |
| Serialised vehicle stock | [module: inventory] · sector configuration | Field definitions | Day one |
| On-road price and collections | [core] · sector configuration | Document template and Account bindings | Day one |
| Vehicle rates and collection at source | [core] · India statutory pack, sector configuration | Parameters | Day one |
| Margin scheme | [core] · India statutory pack, sector configuration | Account bindings and register | Day one |
| Job card | [module: trade] · sector configuration | Document template type | Day one |
| Floor-plan funding | [core] · sector configuration | Register and accrual defaults | Next |
| Warranty claims and contracts | [core] · sector configuration | Register and schedules | Next |
| Scheme tracking | [core] · sector configuration | Accrual report | Next |
| Manufacturer and RTO imports | [core] · sector configuration | File map | Later |
| Agent skill for pending registration and claims | [core] · sector configuration | Job template | Later |

Manufacturer systems feed daily summaries as [external sub-ledgers](/core/external-subledgers/). See [pack architecture](/compliance/pack-architecture/).

## Requirements

Checks on this page follow the [flexibility principle](/product/flexibility-principle/). The levels are off, inform, warn, ask for a reason, ask for approval and stop. The product sets none to stop, and the entity may raise any check. Each override is recorded (who, when, what the check said, the reason) and shown on the exception list.

### Masters and vehicle stock

| Id | Requirement | Basis |
|---|---|---|
| SEC-AUT-R-001 | Each vehicle must be a serialised stock unit keyed by chassis and engine number, with model, variant, colour, fuel, engine capacity, length, month of manufacture, status and location. | `S-AUT-001`, `S-AUT-002`; Design decision: capacity and length drive the rate. |
| SEC-AUT-R-002 | The system must not save a second unit in open stock with the same chassis or engine number, because two units cannot share one identity. [decision SWEEP-SEC3-2] Billing a unit not in stock is a check at level warn; as with [negative stock](/modules/inventory/#decisions-taken), the unit is marked "not yet received" until its receipt arrives. A unit already billed is not billed again unless the earlier sale has been reversed, so that one vehicle sale is counted once. [decision SWEEP-SEC3-3] | Design decision: stock control of high-value units. |
| SEC-AUT-R-003 | A vehicle master must carry HSN, engine capacity, length, seating capacity and electric flag, and derive the rate from rule-pack parameters. | `S-AUT-001`, `S-AUT-002`, `S-AUT-003`, `S-AUT-004` |
| SEC-AUT-R-004 | A customer master must hold identity, GSTIN, address for place of supply, hypothecation party and any exchange vehicle. | `S-AUT-023`; Design decision. |
| SEC-AUT-R-005 | Spare parts must carry part number, supersession, HSN, warranty flag and bin. | Design decision: parts are searched by number. |
| SEC-AUT-R-006 | A licence register must hold trade certificate and used-vehicle dealer authorisation with expiry. | `S-AUT-026`, `S-AUT-027` |

### Purchase and inventory funding

| Id | Requirement | Basis |
|---|---|---|
| SEC-AUT-R-007 | A manufacturer invoice must be matched unit by unit to chassis numbers and receipt, with transit stock shown separately. | Design decision. |
| SEC-AUT-R-008 | Floor-plan funding must record each unit funded, lender, amount, dates, interest and repayment on sale, and flag units past the funding tenor. Each lender holds the number of days allowed between sale and repayment. A funded unit that is delivered and not repaid within those days is listed each day with the amount due. Because the check protects the lender, marking a funded unit repaid with no matching payment to the lender, or releasing its funding record while the loan is open, is a check at level ask for a reason. The lender's statement is matched unit by unit, and a unit on the statement that is not in stock, or in stock and funded but missing from the statement, is an exception. | `S-AUT-031` |
| SEC-AUT-R-009 | Interest on funding must accrue per unit per day and be reportable against that unit margin. | Design decision: ageing cost decides discounting. |
| SEC-AUT-R-010 | [India] Vehicle and parts purchases must take input credit where allowed and, by default, block it where the rule pack says so. A person may override the computed figure with a reason, as the [tax engine](/core/tax-engine/#stored-once-never-recomputed) allows. [decision SWEEP-SEC3-4] | `01-214`, `S-AUT-014` |

### Sale and on-road price

| Id | Requirement | Basis |
|---|---|---|
| SEC-AUT-R-011 | A quotation and invoice must show ex-showroom value, accessories, handling, registration, road tax and insurance as separate lines, each marked own supply or pure-agent collection. | `S-AUT-028` |
| SEC-AUT-R-012 | [India] A collection may be excluded from taxable value only with customer authorisation, separate invoice line, pass-through at actual and no margin; otherwise it is taxed by default. A person may override the computed figure with a reason, as the [tax engine](/core/tax-engine/#stored-once-never-recomputed) allows. [decision SWEEP-SEC3-4] | `S-AUT-028`; Design decision: the margin test protects the exclusion. |
| SEC-AUT-R-013 | [India] Handling, logistics and documentation charges must be taxed as own supply. | Design decision: they are the dealer supply. |
| SEC-AUT-R-014 | [India] Vehicle rates must come from parameters: small cars and two-wheelers up to 350 cc 18%, larger cars and motorcycles 40%, goods vehicles and parts 18%, electric vehicles 5%, cess nil. | `S-AUT-001`, `S-AUT-002`, `S-AUT-003`, `S-AUT-004`, `S-AUT-005` |
| SEC-AUT-R-015 | [India] Tax must be collected at 1% when a vehicle sale consideration exceeds ₹10 lakh, on the earlier of debit or receipt, and printed on the invoice; buyers excluded by the rule pack are not collected from, and the collected tax is left out of the GST value. A covered booking advance is collected on when received and carried into the invoice. A sale to a dealer for resale defaults to no collection. | `S-LIT-007`, `S-AUT-006`, `S-AUT-007`, `S-AUT-040`, `S-AUT-035`, `S-AUT-037`, `S-AUT-039` |
| SEC-AUT-R-016 | [India] Cash of ₹2,00,000 or more from one buyer in a day, for one transaction or one event, must be a check at level warn that shows the statutory bar and its consequence. Cash already received is still recorded. [decision SWEEP-SEC3-5] | `S-AUT-032` |
| SEC-AUT-R-017 | [India] Marking a vehicle delivered without temporary or permanent registration recorded must be a check at level warn that shows the statutory consequence. [decision SWEEP-SEC3-1] | `S-AUT-022` |
| SEC-AUT-R-018 | [India] The sale certificate (Form 21) and roadworthiness certificate (Form 22) data must be captured, with a Form 20 due date of seven days from delivery. | `S-AUT-023`, `S-AUT-024` |
| SEC-AUT-R-019 | [India] An exchange must record the old vehicle as a purchase at agreed value and the new vehicle at full value; netting must not reduce taxable value. | Design decision: the two supplies are separate. |
| SEC-AUT-R-020 | Booking advances must be held as liability by customer and vehicle, with refund and forfeiture reasons. A forfeiture posts to income without GST by default, and a charge for a service takes that service's rate. | `S-LGS-070`; Design decision. |
| SEC-AUT-R-043 | Registration, road tax and insurance money collected as pure agent must be held per customer and vehicle and cleared only by the payment to the authority or insurer, a refund to the customer, or a transfer the user makes. The system must list, per vehicle, the amount collected, the amount paid out and the difference, with its age. Because the money is held for the customer, moving an unspent balance to income is a check at level ask for a reason; the screen says that the amount kept is no longer a pure-agent collection and that GST is proposed on it (SEC-AUT-R-012). | `S-AUT-028`; Design decision: money held for an outside person, flexibility rule F10 |
| SEC-AUT-R-046 | Where a sale is financed, the loan amount on the financier's delivery order must be a receivable from that financier, per vehicle, separate from the customer's own balance. The system must list vehicles delivered with the disbursal not yet received, by financier and age, and match each disbursal in the bank to its delivery order, showing any amount the financier held back. The payout or commission due from the financier on that loan is accrued against the same vehicle and matched to SEC-AUT-R-036 when paid. | Design decision: disbursals arrive days after delivery, often short, and are the largest receivable a dealer carries; common practice, not sourced |

### Used vehicles

| Id | Requirement | Basis |
|---|---|---|
| SEC-AUT-R-021 | [India] A used vehicle must record purchase price or written down value, supplier class and whether input credit was taken on it. | `S-AUT-010`, `S-AUT-011` |
| SEC-AUT-R-022 | [India] Under the margin scheme tax must be computed only on a positive margin per vehicle; negative margins must not be set off against other sales. | `S-AUT-010` |
| SEC-AUT-R-023 | [India] Margin scheme rate must be a parameter (18%) and, by default, no credit is taken on the vehicle bought, while other input credits stay allowed. A person may override the computed figure with a reason, as the [tax engine](/core/tax-engine/#stored-once-never-recomputed) allows. [decision SWEEP-SEC3-4] | `S-AUT-012`, `S-AUT-011`, `S-AUT-013` |
| SEC-AUT-R-024 | [India] An authorised dealer must keep the electronic trip register for vehicles held. | `S-AUT-027` |

### Service, parts and warranty

| Id | Requirement | Basis |
|---|---|---|
| SEC-AUT-R-025 | A job card must capture chassis number, kilometres, complaints, estimate, approval, parts, labour, technician and delivery. Parts issued to a job card leave the store against that job card and are held as work in progress until billed, claimed or returned. Closing a job card or releasing the vehicle while an issued part is on no bill, warranty claim, internal line or return is a check at level ask for a reason. The system must list open job cards with the value of parts issued and their age. | Design decision: base for billing and warranty. |
| SEC-AUT-R-026 | Job card lines must be typed paid, free service, warranty, extended warranty, insurance or internal. By default only paid and insurer lines bill the customer; billing another line type is a check at level warn. [decision SWEEP-SEC3-6] | `S-AUT-016`; Design decision. |
| SEC-AUT-R-027 | [India] Free warranty replacement must not charge the customer GST or reverse input credit; a claim invoiced to the manufacturer must be taxed. | `S-AUT-016`, `S-AUT-017` |
| SEC-AUT-R-028 | [India] A later-sold extended warranty must be billed as a separate service; one sold with the vehicle must follow the vehicle supply when the supplier is the same and be a separate service when the supplier differs. | `S-AUT-018`, `S-AUT-036` |
| SEC-AUT-R-029 | Extended warranty and maintenance contract money received in advance must be deferred and released by period or service. | `04-108`; Design decision. |
| SEC-AUT-R-030 | An insurance repair must split insurer and customer shares, deductible and salvage. | Design decision. |
| SEC-AUT-R-031 | [India] Scrap tyres, electrical and electronic waste and metal scrap bought from unregistered persons must post reverse charge, and purchases of these from registered suppliers must deduct GST tax at source at the parameter rate, each from its own effective date in the rule pack. Where the workshop sells such scrap to a registered buyer, the amount the buyer deducts must be held as recoverable until it shows in the cash ledger. | `S-AUT-029`, `S-AUT-041`, `01-381`, `01-183` |

### Incentives, commission and deductions

| Id | Requirement | Basis |
|---|---|---|
| SEC-AUT-R-032 | Each manufacturer scheme payout is classified as price discount, financial credit note, tax credit note or service fee, by default before posting. An unclassified payout does not wait: it posts to the unassigned postings account and an exception asks for the class. [decision SWEEP-SEC3-7] | `S-AUT-019`, `S-AUT-020`, `S-AUT-021` |
| SEC-AUT-R-033 | [India] A financial credit note must not reverse input credit; a section 34 credit note must reverse credit. In the books, a discount or rebate tied to identified purchases reduces the cost of those units (stock if unsold, vehicle cost if sold), and a payout earned on sales performance posts to scheme income (J11). The class chosen in SEC-AUT-R-032 sets the default and the entity may choose the other treatment as its policy. | `S-AUT-019`, `S-AUT-021` |
| SEC-AUT-R-044 | The system must keep a scheme register. Each manufacturer scheme holds its period, the condition, the amount per unit or slab, and the units, invoices or job cards that qualify. The expected amount is accrued per chassis or invoice when the condition is met (scheme income or cost reduction as in SEC-AUT-R-033). A credit note or statement from the manufacturer is allocated to those lines; an amount that cannot be allocated stays open as unallocated and is not taken to income a second time. The register shows expected, received, short-paid and rejected amounts by scheme and age. Writing off an expected amount is a check at level ask for a reason. | Design decision: scheme credit notes arrive late and as lump sums, and unclaimed schemes are lost margin; common practice, not sourced |
| SEC-AUT-R-045 | Each warranty, free-service and extended-warranty job card line must create a claim on the manufacturer or warranty provider with parts, labour, submission date, the provider's claim number and status. A credit or payment received is matched to the claim. A rejected or short-paid claim asks for a reason and moves the difference to warranty cost. The system must age open claims and warn when a claim nears the provider's submission limit, held as a parameter per provider. | `S-AUT-017`; Design decision: unclaimed and rejected warranty work is a routine workshop loss; common practice, not sourced |
| SEC-AUT-R-034 | [India] A payment for explicitly agreed promotional service must be invoiced with tax. | `S-AUT-020` |
| SEC-AUT-R-035 | [India] Benefits in kind received from a manufacturer must be recorded at value, with the 10% deduction shown when the manufacturer is a specified person and the value is over ₹20,000. | `S-AUT-008` |
| SEC-AUT-R-036 | [India] Finance and insurance commission must be booked with the tax deducted (2% or rates in force) as tax credit. | `S-AUT-009` |
| SEC-AUT-R-037 | The system must not apply proposed insurance pay-out caps. | `S-AUT-033` |

### Demo vehicles, branches and reports

| Id | Requirement | Basis |
|---|---|---|
| SEC-AUT-R-038 | [India] Demo vehicles must be capitalised as a separate class, with credit taken as allowed; on later sale the system must compute both the tax on the price and the capital-goods reversal amount and post the higher of the two. | `S-AUT-014`, `S-AUT-015`, `S-AUT-038` |
| SEC-AUT-R-039 | One tax amount is counted once: it sits in the depreciation base or in credit, never both. Claiming credit on tax already in the depreciation base, or depreciation on tax already taken as credit, is a check at level warn that shows the statutory consequence; if the user goes on, a new entry moves that tax from the one to the other. [decision SWEEP-SEC3-8] | `S-AUT-014` |
| SEC-AUT-R-040 | Each branch, sub-dealer and workshop must have own stock location and series; transfer to a different GSTIN must raise a tax invoice. | Design decision: follows the multi-entity patterns. |
| SEC-AUT-R-041 | The pack must give stock ageing by chassis with funding cost, pending registrations, warranty claims open, job card revenue and vehicle gross margin reports. Gross margin per vehicle must show, for each chassis and salesperson: price, discount given, accessories given free at cost, any excess of the exchange allowance over the value at which the old vehicle was later sold or is carried, funding interest to the date of sale, scheme amounts expected and received, and finance and insurance commission on that sale. | Design decision. |
| SEC-AUT-R-042 | Imports from manufacturer and dealer systems must be idempotent by chassis and job card number. | Design decision: avoid double posting. |

## Edge cases and scenarios

1. **Vehicle value ₹10,00,000 exactly.** No collection, since the rule says exceeding `S-AUT-006`.
2. **Buyer pays ₹2,50,000 cash towards one sale.** Warn that the law bars the receipt `S-AUT-032` and offer another mode. Cash already taken is recorded and listed. [decision SWEEP-SEC3-5]
3. **Customer wants delivery before registration.** Warn unless temporary registration is recorded `S-AUT-022`; the user may go on. [decision SWEEP-SEC3-1]
4. **Insurance premium billed with a dealer margin.** Not pure agent; tax the line `S-AUT-028`.
5. **Booking cancelled.** Dr Booking advance 25,000, Cr Bank 24,000, Cr Cancellation income 1,000 only if the contract allows. As a forfeited part of the booking money it carries no GST `S-LGS-070`; if the contract makes it a fee for a service, tax it.
6. **Used vehicle bought with input credit taken.** The margin scheme is not applied by default; tax is charged on full value `S-AUT-011`. A person may override the computed figure with a reason, as the [tax engine](/core/tax-engine/#stored-once-never-recomputed) allows. [decision SWEEP-SEC3-4]
7. **Used vehicle margin negative.** No tax and no set-off `S-AUT-010`.
8. **Free service within contract.** No customer invoice; cost goes to warranty or free-service cost.
9. **Demo car sold after use.** Dr Customer 7,08,000, Cr Demo vehicles at book value 6,00,000, Cr Output CGST 54,000, Cr Output SGST 54,000, here the sale price equals book value of ₹6,00,000, plus 18%. Before posting, compare this tax with the section 18(6) amount and pay the higher `S-AUT-038`.
10. **OEM later issues a tax credit note.** Reverse the matching input credit, unlike a financial note `S-AUT-019`, `S-AUT-021`.
11. **Funded vehicle stolen from yard.** Mark the unit stolen, so that a later bill for it is a check at level warn; if the user goes on, a new entry first takes the unit back into stock and reverses the write-off, so its cost is charged once [decision SWEEP-SEC3-3]; Dr Loss or insurance claim 8,00,000, Cr New vehicle stock 8,00,000; review credit reversal under core rules.
12. **Chassis mismatch between OEM invoice and truck.** Warn. By default hold it in transit; the user may receive the unit under the chassis actually on the truck, and the difference goes to the exception list. [decision SWEEP-SEC3-9]
13. **Sub-dealer sells and collects on the dealer's behalf.** Post to agent settlement, not the sub-dealer's sales.

## Not verified and open questions

- Whether the base for tax collected at source includes GST is not settled, and the pack defaults to including it (unsettled law).
- State road tax, registration fee, temporary registration, hypothecation entry and RTO forms after 2022 are State parameters, and the central rules copy used is older (State-specific).
- What a particular cancellation charge pays for decides whether it is taxed, so the reason is recorded on each one (needs adviser).

## Verification

Independently checked on 27 December 2026. 33 statutory claims were re-opened: 31 confirmed, 2 corrected, 0 unconfirmed. Seven claims were added (`S-AUT-036` to `S-AUT-042`).

- Used-vehicle margin rate: the 12% to 18% rise applied only to the residual class; larger cars and SUVs were already at 18%.
- Benefit deduction at 10%: applies where the provider is a specified person.
- Added: extended warranty sold with the vehicle, demo vehicle sale under section 18(6), excluded buyers for collection, TCS outside GST value, and the 2026 scrap rules.

Reviewed on 28 December 2026: the used-vehicle rate, scrap deduction rate, place of supply rule and forfeiture circular were read in official copies. The exclusion of sales to dealers rests on the saved 2016 circular, read in a reproduction; the 2025 Act's list of excluded buyers does not name dealers. The 18% on repair labour follows the general services entry, which the 2025 and 2026 amendments did not change.

## Sources

### Primary

- [Notification 4/2025-Central Tax (Rate), official copy](https://taxinformation.cbic.gov.in/api/cbic-notification-msts/download/1010261/ENG)
- [Integrated GST Act, section 10, official copy](https://taxinformation.cbic.gov.in/content/pdf/tax_repository/gst/acts/2017_IGST_Act/active/chapterv/section10_v1.00.html)
- [Notification 9/2025-Central Tax (Rate), 17 Sep 2025 (gazette copy)](https://a2ztaxcorp.net/wp-content/uploads/2025/09/CBIC-N-No.-9-2025-Central-Tax-Rate.pdf)
- [Income-tax Act, 2025 as amended by Finance Act, 2026 (departmental booklet, hosted copy)](https://a2ztaxcorp.net/wp-content/uploads/2026/04/IT_Act_2025_with_index.pdf)
- [Central Motor Vehicles Rules, 1989 (State transport department copy)](https://cgtransport.gov.in/Notification/CMVR_1989.pdf)

- [Corrigendum to CBIC Circular 76/50/2018-GST](https://cbic-gst.gov.in/pdf/Corrigendum_76-2018.pdf)

### Product documentation

- [Dealer finance product page](https://www.primeloans.kotak.com/dealerFinance.htm)

### Secondary

- [CBIC Circular 216/10/2024-GST on warranty (copy)](https://cdn.taxo.online/wp-content/uploads/2024/06/Circular-No-216-10-2024.pdf)
- [Article quoting CBDT Circular 22/2016](https://taxguru.in/income-tax/section-206c1f-tcs-sale-motor-vehicles.html)
- [Article on removal of compensation cess on vehicles](https://taxguru.in/goods-and-service-tax/gst-cess-automobiles-transitional-chaos.html)
- [Notification 8/2018-Central Tax (Rate), copy of gazette text](https://www.ca-sunilkumar.com/wp-content/uploads/2018/01/notfctn-08-2018-cgst-rate-english.pdf)
- [Report on Notification 4/2025-Central Tax (Rate)](https://taxguru.in/goods-and-service-tax/gst-rate-increased-18-percent-old-used-vehicles.html)
- [Advisory note on the 57th GST Council notifications and circulars (November 2026)](https://www.dhruvaadvisors.com/wp-content/uploads/2026/11/57th-GST-Council-Meeting.pdf)
- [CBIC Circular 231/25/2024-GST (copy)](https://njjain.com/wp-content/uploads/2024/09/cir-cgst-231-2024.pdf)
- [CBIC Circular 195/07/2023-GST (reproduced)](https://taxguru.in/goods-and-service-tax/cbic-circular-195-07-2023-gst-itc-availability-warranty-replacement.html)
- [Article on CBIC Circular 251/08/2025 on post-sale discounts](https://taxguru.in/goods-and-service-tax/cbic-circular-251-08-2025-clarifies-gst-treatment-post-sale-discounts.html)
- [Article on CMVR Fifteenth Amendment 2022 (trade certificates)](https://taxguru.in/corporate-law/central-motor-vehicles-fifteenth-amendment-rules-2022.html)
- [Report on G.S.R. 901(E) for used-vehicle dealers](https://www.autocarpro.in/news-national/morth-tightens-grip-on-used-vehicle-dealers-to-ensure-transparency-113707)
- [CGST rule 33 (reproduction)](https://gst.taxbykk.com/gst-library/centre-gst-law/cgst-bare-rules/rule-33/)
- [CareEdge note on the IRDAI consultation paper on distribution pay-outs](https://www.careratings.com/uploads/newsfiles/1790329473_Insurance_Distribution_Reset_-_IRDAI_Caps_Distributor_Pay-outs.pdf)
- [CBIC FAQs on the 56th Council decisions (reproduced)](https://taxguru.in/goods-and-service-tax/faqs-decisions-56th-gst-council-meeting.html)
