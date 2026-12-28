---
title: "Transport and logistics"
description: "Sector pack for goods transport agencies, fleet owners, couriers, freight forwarders, warehouses and passenger operators."
sidebar:
  order: 13
---

[pack] SEC-TRN requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. See [operation owners](#what-the-pack-contains) for [module: trade], [module: inventory], [module: assets and projects]. Apply the [layer map](/product/layer-map/) across channels.

[Build guide and acceptance tests](/sectors/deep-dives/transport-and-logistics/)

This page specifies configuration over optional modules and the core books. It does not change the [posting engine](/core/posting-engine/). Law is stated as at 28 December 2026; every rate and limit is a [rule-pack parameter](/adaptability/rule-packs/).

Terms used here. A goods transport agency (GTA) carries goods by road and issues a consignment note `S-TRN-001`. A lorry receipt (LR) is that note. Reverse charge (RCM) means the recipient pays the GST; forward charge means the agency pays it. POD is proof of delivery.

## Who this covers

| Sub-type | Typical size and structure | Who keeps books | Accountant visits |
|---|---|---|---|
| Truck owner with a few vehicles | Proprietor, 1 to 10 goods carriages | Owner with a clerk | Monthly or at return time |
| Goods transport agency | Booking office plus destination branches | Booking clerk and accountant | Weekly |
| Fleet owner or contract carrier | Company or firm, many vehicles | Accounts team | Resident accountant |
| Courier and express operator | Hub and franchise counters | Branch staff and accountant | Daily at hub |
| Freight forwarder or customs broker | Job-wise files | Job accountant | Weekly |
| Warehousing and third-party logistics | Sites with client stock | Site clerk and accountant | Weekly |
| Passenger transport operator | Buses, cabs, contract and stage service | Cashier and accountant | Weekly |

Common practice, not sourced: sizes and visit patterns vary widely and only guide screen design.

## How money moves

~~~mermaid
flowchart TD
  A["Booking and lorry receipt"] --> B["Driver advance and FASTag balance"]
  B --> C["Trip: fuel, toll, loading"]
  C --> D["Delivery and proof of delivery"]
  D --> E["Freight bill or to-pay collection"]
  E --> F["Receipt net of tax deducted and claims"]
  F --> G["Trip settlement and vehicle profit"]
  G --> H["Monthly GST, deductions and vehicle loan EMI"]
~~~

| Finance event | Source document | How often | Who |
|---|---|---|---|
| Booking freight | Goods forwarding note, lorry receipt | Daily | Booking clerk |
| Driver advance | Advance voucher | Daily | Cashier |
| Fuel and toll | Pump bill, FASTag statement | Daily | Driver, clerk |
| Trip settlement | Trip sheet `S-TRN-038` | Per trip | Accountant |
| Freight bill | Bill with LR list and POD | Weekly or monthly | Accountant |
| Hired vehicle payment | Owner bill, declaration | Per trip or weekly | Accountant |
| EMI, insurance, road tax | Loan schedule, policy, challan | Monthly or yearly | Accountant |
| GST and tax deducted | Returns and challans | Monthly or quarterly | CA |

## Masters and documents

| Master | Extra fields |
|---|---|
| Party | GSTIN, constitution class, pays freight or not, contract rates, credit days, detention free time |
| Vehicle | Registration number, class, gross and unladen weight, heavy goods flag, ownership, FASTag id, insurance, permit, tax and fitness expiry, loan reference |
| Driver | Licence number and expiry, advance balance, payroll link |
| Attached owner | PAN, vehicle count, declaration and tax year, bank details |
| Route | Origin, destination, distance, standard fuel and toll |
| Item or goods | HSN, description, exempt-freight class, dangerous flag |
| Branch and franchise | Number series, GSTIN, commission terms, settlement account |

| Document | Fields the pack must print or keep |
|---|---|
| Goods forwarding note | Value, dangerous goods declaration, consignor indemnity `S-TRN-048` |
| Lorry receipt (goods receipt) | Three copies, original to consignor, liability undertaking `S-TRN-027`; Form 8 under the 2011 Rules `S-TRN-029` |
| GTA tax invoice | Gross weight, consignor, consignee, vehicle number, goods, origin, destination, GSTIN of person liable `S-TRN-012` |
| E-way bill | Part A and vehicle Part B `01-110`, `01-113` |
| Trip sheet | Vehicle, driver, advance, diesel with odometer, toll, loading, halting, balance `S-TRN-038` |
| POD | Receiver, date, condition, shortage |
| Hired vehicle declaration | PAN and vehicle count `S-TRN-032` |

One freight bill may cover many lorry receipts. Common practice, not sourced: the three freight terms are paid (consignor pays at booking), to-pay (consignee pays on delivery) and to-be-billed (billed later to a credit customer).

## Accounting treatment

### Chart of accounts overlay

See [chart of accounts](/core/chart-of-accounts/). The library already has freight revenue, subcontract cost, freight outward and vehicle depreciation accounts.

| Core group | Added accounts |
|---|---|
| Current assets | Driver advances, FASTag wallet, toll clearing, to-pay freight receivable, pure agent recoverable, tyre stock, fuel stock, prepaid insurance and tax |
| Fixed assets | Goods carriages, passenger vehicles, trailers |
| Liabilities | Freight received in advance, attached owner payable, vehicle loans, branch and franchise settlement, RCM output tax |
| Income | Freight income, detention and accessorial income, courier income, storage income, forwarding fee, passenger fare |
| Direct expense | Diesel, toll, driver allowance, loading, repairs, tyres, hired vehicle charges, claims |
| Indirect expense | Penalties, permits and road tax, insurance, vehicle loan interest |

Dimensions: vehicle, trip, route, branch, client job and customer contract. Fuel stock exists only where the business holds its own diesel. Tyres are stocked and charged to a vehicle when fitted; long-life tyres with serial tracking are a design choice.

Revenue timing: freight is earned as transport is performed `04-108`. Money taken at booking is held in advance until then. An unfinished trip at month end is a cut-off item.

### Worked journals

Figures are illustrative. Tax rates come from the rule pack.

**J1. Freight billed under reverse charge (agency charges no GST).**

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Customer (registered company) | 50,000 | |
| Freight income | | 50,000 |

**J2. Freight billed under forward charge at 5% without input credit, within one State.**

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Customer | 52,500 | |
| Freight income | | 50,000 |
| Output CGST | | 1,250 |
| Output SGST | | 1,250 |

**J3. The same freight in the shipper's books under reverse charge, where credit is allowed.**

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Freight inward | 50,000 | |
| GTA payable | | 50,000 |
| RCM pending CGST | 1,250 | |
| RCM pending SGST | 1,250 | |
| CGST payable (reverse charge) | | 1,250 |
| SGST payable (reverse charge) | | 1,250 |

On cash payment debit RCM payable ₹2,500 and credit GST cash ledger ₹2,500. Once eligible, debit input CGST and SGST ₹1,250 each and credit pending tax ₹2,500. See `D-TRN-007` and [J040 to J044](/core/posting-rule-catalogue/).

**J4. Driver advance and trip settlement.** Advance ₹15,000; driver spends diesel ₹9,800, loading ₹800, allowance ₹1,500, repair ₹600 and returns ₹2,300.

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Driver advance | 15,000 | |
| Cash | | 15,000 |
| Diesel | 9,800 | |
| Loading charges | 800 | |
| Driver allowance | 1,500 | |
| Repairs | 600 | |
| Cash | 2,300 | |
| Driver advance | | 15,000 |

**J5. FASTag toll from the wallet, matched to the trip.**

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Toll expense | 2,100 | |
| FASTag wallet | | 2,100 |

**J6. Hired vehicle, owner is an individual with more than ten goods carriages.** Deduction at 1% `S-TRN-033`.

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Hired vehicle charges | 60,000 | |
| Attached owner | | 59,400 |
| Tax deducted payable | | 600 |

**J7. Same hire, owner has ten or fewer and has given the declaration with PAN.** No deduction `S-TRN-032`.

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Hired vehicle charges | 60,000 | |
| Attached owner | | 60,000 |

**J8. Freight paid at booking, then delivered.**

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Cash | 12,000 | |
| Freight received in advance | | 12,000 |
| Freight received in advance | 12,000 | |
| Freight income | | 12,000 |

**J9. To-pay freight collected at the destination franchise, commission ₹1,200 kept by it.** Tax is left out here; it follows the line treatment.

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| To-pay freight receivable | 12,000 | |
| Freight income | | 12,000 |
| Franchise settlement | 12,000 | |
| To-pay freight receivable | | 12,000 |
| Booking commission | 1,200 | |
| Franchise settlement | | 1,200 |
| Bank | 10,800 | |
| Franchise settlement | | 10,800 |

**J10. Customer pays a ₹50,000 bill after a ₹4,000 shortage claim and 2% deduction (agency is a firm).**

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Bank | 45,000 | |
| Tax deducted receivable | 1,000 | |
| Shortage and damage claims | 4,000 | |
| Customer | | 50,000 |

**J11. Forwarder pays port charges as pure agent and bills its own fee.** The fee bears 18% as a supporting transport service `S-LGS-076`.

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Pure agent recoverable | 25,000 | |
| Bank | | 25,000 |
| Customer | 36,800 | |
| Pure agent recoverable | | 25,000 |
| Forwarding fee income | | 10,000 |
| Output CGST | | 900 |
| Output SGST | | 900 |

**J12. Tyres bought where input credit is not available, then one fitted.** Four tyres ₹80,000 plus 18% `S-TRN-041`.

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Tyre stock | 94,400 | |
| Tyre supplier | | 94,400 |
| Tyre expense (vehicle) | 23,600 | |
| Tyre stock | | 23,600 |

**J13. Truck bought with a loan, no input credit.** Price ₹30,00,000 plus 18% `S-TRN-041`.

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Goods carriage | 35,40,000 | |
| Bank (margin) | | 5,40,000 |
| Vehicle loan | | 30,00,000 |

**J14. Loan instalment of ₹77,500, of which interest is ₹22,500.**

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Vehicle loan | 55,000 | |
| Interest on vehicle loan | 22,500 | |
| Bank | | 77,500 |

**J15. Third party insurance, ₹40,000 plus 5% with credit taken** `S-TRN-013`, then one month charged.

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Prepaid insurance | 40,000 | |
| Input GST | 2,000 | |
| Insurer | | 42,000 |
| Insurance expense | 3,333 | |
| Prepaid insurance | | 3,333 |

Where the business takes no input credit, the ₹2,000 goes into prepaid insurance instead. Monthly spreading puts the rounding difference in the last month. The premium is spread over the policy period.

## GST

### Treatments

| Supply | Treatment | Source |
|---|---|---|
| Road goods transport without a consignment note, not courier | Exempt | `S-TRN-006` |
| GTA, recipient in the listed classes | 5%, recipient pays under RCM | `S-TRN-002`, `S-TRN-005`, `S-TRN-045` |
| GTA opting forward charge | 5% without credit, or 18% with credit | `S-TRN-002`, `01-384` |
| GTA to unregistered person outside listed classes | Exempt | `S-TRN-009` |
| GTA carrying agricultural produce, milk, salt, food grain, flour, pulses, rice, organic manure and other listed goods | Exempt | `S-TRN-007` |
| Hire of goods vehicle to a GTA | Exempt | `S-TRN-010` |
| GTA service to an unregistered person for goods supplied through an e-commerce operator (from 1 November 2026) | Not exempt | `S-TRN-049` |
| Passenger transport by electric vehicle, or renting of electric vehicles for passengers or goods, charging cost included (from 1 November 2026) | 5% restricted credit, or 18% | `S-TRN-050` |
| Fuel-inclusive passenger vehicle renting to a body corporate by a non-corporate supplier not charging 9% central tax | Reverse charge; rate reference corrected from 1 November 2026. Between 22 September 2025 and 31 October 2026 the entry still named 6%, so on its words a supplier charging 18% was not taken out of reverse charge. The pack lists those bills and warns; it never posts a second tax by itself | `S-TRN-051`, `S-LGS-014`, `S-LGS-015` |
| Renting a goods carriage with fuel to others | 5% restricted credit, or 18% | `S-TRN-047` |
| Courier and local delivery | 18% | `S-TRN-014` |
| Forwarding and other supporting services, and storage of goods not listed as exempt | 18% | `S-LGS-076` |
| Detention, halting and loading billed by the carrier for its own consignment | Default: the same treatment as the freight, as one bundled supply. This is a reading of the composite supply rule, not a circular, so it is a setting and a change is noted at inform. Demurrage of a port or warehouse defaults to 18% | Default setting |
| Delivery through an e-commerce operator by an unregistered supplier, or for goods supplied through one (from 1 November 2026) | 5% without input credit | `S-TRN-014` |
| Multimodal goods transport | 5% restricted credit without an air leg; 18% with one | `S-TRN-016` |
| Passenger road transport with fuel | 5% restricted credit, or 18% | `S-TRN-017` |
| Non air-conditioned stage and contract carriage (not tour, charter or hire) | Exempt | `S-TRN-018` |
| Passenger vehicle renting with fuel | 5% or 18% | `S-TRN-046` |
| Toll, including the higher toll for no FASTag | Exempt | `S-TRN-011` |
| Storage of agricultural produce, cereals, pulses, fruit and vegetables, and (from 1 November 2026) seeds for sowing | Exempt | `S-TRN-043`, `S-TRN-044` |
| Third party insurance of goods carriage (purchase) | 5% with credit | `S-TRN-013` |

The older exemption for freight up to ₹1,500 per consignment or ₹750 per consignee has been gone since 18 July 2022 `S-TRN-008`. Do not build it.

### Forward charge choice

The option is exercised from 1 January to 31 March before the financial year `S-TRN-003` and continues until a reversion declaration (Annexure VI) is filed `S-TRN-004`. A new or newly liable agency has its own window `S-TRN-040`. The [core] [tax registration record](/core/organisation-model/) keeps one choice per GSTIN per year, with its dates, and the tax engine reads it [decision OPUS-17]. Each forward charge invoice prints the Annexure III declaration, which names the financial year from which the option runs `S-TRN-053`. Under the definition in force since 22 September 2025 an agency is anyone who issues a consignment note by whatever name, other than an e-commerce delivery platform `S-LGS-081`.

### Credit, composition and documents

- At the 5% GTA rate the agency takes no input credit `S-TRN-002`; tax on its purchases becomes cost.
- Passenger vehicles of up to thirteen seats carry a credit block with stated exceptions `01-214`.
- Agencies and passenger operators are outside e-invoicing `S-TRN-042`. Other businesses in this pack that are covered by e-invoicing (for example a forwarder) must from 1 January 2027 also report reverse charge self-invoices and import of services `S-TRN-052`.
- A bill of supply applies to exempt lines; core document rules decide its form.
- A transport business is not barred by type from the 6% composition option for service suppliers. It needs turnover up to ₹50 lakh, no inter-State supply and no supply through a tax-collecting operator `S-LGS-103`, so one inter-State trip rules it out. The setup screen shows these tests.

### E-way bill

A bill is needed above ₹50,000 `01-110`. Validity runs at 200 km a day `01-116`. Distance alone does not decide Part B. Within one State or Union Territory the rule text allows omission of vehicle details on the consignor to transporter leg for onward transport up to 50 km, and omission of an update on the final transporter to consignee leg up to 50 km `S-TRN-023` `D-TRN-010`. Exactly 50 km is inside the relief, because the rule says up to fifty kilometres `S-LGS-052`; Part A is still needed. The portal FAQ says less than 50 km for the first leg `D-TRN-011`, so at exactly 50 km the user sees a note at inform. Extension is possible from eight hours before to eight hours after expiry `01-423`. The recipient is taken to accept after 72 hours `S-TRN-024`. Ship-to GSTIN and closure changes are on hold `S-TRN-025`.

### Place of supply traps

For freight within India the registered recipient's location applies, else the handover point `01-368`. When the supplier or recipient is outside India, the default rule of the recipient's location applies `S-TRN-020` and the old destination rule is gone `01-374`. Outbound international freight stopped being exempt after 30 September 2022 `S-TRN-021`. Zero rating needs the export conditions and a bond or letter of undertaking route `01-293`.

### Returns

Exempt lines go to the nil and exempt columns, forward charge lines to normal outward tables, and the recipient's reverse charge to GSTR-3B table 3.1(d) with credit in table 4(A) `01-239`. The agency reports its own reverse charge sales in GSTR-1 as outward supplies on which the recipient pays tax (table 4B), with no tax of its own. Such sales count as exempt supplies when the agency works out how much of its common input credit to reverse `S-TRN-054`. The table number is a file-map setting that is checked against the current return form.

E-commerce: the operator pays tax on omnibus passenger bookings unless the supplier is a company `S-TRN-019`, and from 1 November 2026 on delivery services of unregistered suppliers `S-TRN-015`.

## Income tax and other levies

| Matter | Rule | Old section | Source |
|---|---|---|---|
| Freight and hire are contract work | Section 402(47) | 194C `02-038` | `S-TRN-031` |
| Contract deduction | Payer who is a designated person deducts 1% individual or HUF, 2% others, above ₹30,000 a sum or ₹1,00,000 a year, under section 393(1) | 194C `10-026` | `S-TRN-033` |
| Vehicle hired without a driver | Rent of plant or machinery `S-TRN-055`: 2% above ₹50,000 a month, section 393(1) `S-TRN-056`. With a driver, the hire is carriage work at contract rates. The hire record asks whether the driver is included | 194-I `02-027` | `S-TRN-055`, `S-TRN-056` |
| Courier bills | Carriage by any mode except railways is work, so contract rates apply | 194C `02-038` | `S-TRN-057` |
| Warehouse rent | 10% on land and buildings above ₹50,000 a month; a storage service without a letting of space is contract work by default | 194-I `02-027` | `S-TRN-056` |
| GST in the deduction base | Left out where shown separately on the bill | 23/2017 circular | `S-LIT-002`, `S-LIT-004` |
| Overload and other offence penalties | Not deductible by default | not confirmed | `S-TRN-058` |
| Small fleet owner exemption | Ten or fewer goods carriages, declaration with PAN, section 393(4) | not confirmed | `S-TRN-032` |
| Missing PAN | Higher rate, section 397(2) | 206AA `11-096` | `02-113` |
| Cash payment limit for goods carriage hire | ₹35,000 a day, section 36(6); ₹10,000 otherwise | not confirmed | `S-TRN-034` |
| Presumptive income | Up to ten goods carriages; ₹1,000 per tonne of gross or unladen weight (heavy), ₹7,500 per vehicle (other), for each month or part, section 58(2) | 44AE | `S-TRN-035` |
| Depreciation on hire vehicles | 30% | Rules 2026 appendix | `S-TRN-036` |

State road tax, goods tax, passenger tax and professional tax vary by State and are parameters of a State pack; no rates are asserted here.

## Licences, registers and regulators

| Item | What it changes in software | Source |
|---|---|---|
| Common carrier registration (includes booking agents and courier agencies) | Registration number on documents; a warning if missing [decision SWEEP-SEC3-54] | `S-TRN-026` |
| Goods receipt and transaction register (Form 8, Form 5 under the 2011 Rules) | Numbered series and register export | `S-TRN-029` |
| Carrier liability (ten times freight under the 2011 Rules, subject to declared value) | Claim cap | `S-TRN-029` |
| Unclaimed consignment | 30 days from notice, 24 hours for perishables | `S-TRN-028` |
| Customs broker records | Keep at least five years | `S-TRN-030` |
| Overloading | Penalty ₹20,000 plus ₹2,000 per extra tonne; vehicle held until excess removed | `S-TRN-037` |

Vehicle permits, fitness, pollution certificates and State road tax are tracked as expiry fields; their rules were not researched.

## Branches, chains and franchises

A booking office keeps paid collections; a destination office or franchise keeps to-pay collections. Each owes head office the freight less its commission. Use the settlement account and the patterns in [multi-entity patterns](/multi-entity/patterns/). Branches in different States need their own GSTIN and number series. A franchise under its own GSTIN is a separate business: record its commission or principal arrangement in the contract and post accordingly.

## Reports

| Report | Question it answers | How often |
|---|---|---|
| Vehicle profit and loss | Which trucks earn or lose | Monthly |
| Route and customer profit | Which lanes and contracts pay | Monthly |
| Trip settlement pending | Which advances are open | Daily |
| Driver advance ageing | Who holds cash | Weekly |
| Delivered but not billed | What revenue is stuck | Daily `08-166` |
| POD pending | Which bills still wait for proof (billing without it is a check at level warn) [decision SWEEP-SEC3-55] | Daily |
| To-pay outstanding by branch | What destinations owe | Daily |
| Fuel kilometres per litre | Which vehicle is off norm | Weekly |
| Document expiry | Insurance, permit, licence due | Weekly |
| Hired vehicle deductions | Who declared, who was deducted | Monthly |

## Pain points and tools in use today

A fleet operator describes thin returns after running costs `D-TRN-001`. A reviewer reports a blacklisted tag despite wallet funds `D-TRN-003`. Neither account measures prevalence.

Vendor pages show transport software that records lorry receipts and logs fuel, toll and driver advances against trips `S-TRN-039`, and links trip finance with delivery proof `08-166` with trip cost views `08-167`. Common practice, not sourced: paper PODs returning late delay billing, and drivers' cash is settled from handwritten slips. Added in audit as the reviewer's judgement, not researched: an agency that uses market vehicles pays most of the hire at loading and the balance on return of the POD, and loses track of balances, deductions and margin per lorry receipt (SEC-TRN-R-059 answers this); and an e-way bill that expires on the road brings tax and penalty at a check post (SEC-TRN-R-027). These are vendor claims and context only, not proof of demand.

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| Ledgers, taxes, parties, documents | [core] | Configuration | Day one |
| Transport account overlay and dimensions | [core] · sector configuration | CoA overlay | Day one |
| Lorry receipt, freight terms, POD | [module: trade] · sector configuration | Document template types and fields | Day one |
| GTA tax determination and option register | [core] · India statutory pack, sector configuration | Rule-pack parameters and Account bindings | Day one |
| Trip sheet and driver advance | [core] [module: trade] · sector configuration | Sheet and account mapping | Day one |
| Vehicle master and expiry alerts | [module: assets and projects] · sector configuration | Field definitions | Day one |
| Attached owner deduction and declaration | [core] · India statutory pack, sector configuration | Master and report | Day one |
| FASTag and fuel card import | [core] · sector configuration | Statement mapping | Next |
| E-way bill | [core] · India statutory pack, sector configuration | File map | Next |
| Route and vehicle profit | [core] · sector configuration | Reports | Next |
| Forwarding and customs job files | [module: assets and projects] · sector configuration | Job register | Later |
| Warehousing and storage receipts | [module: inventory] · sector configuration | Third-party stock | Later |
| Passenger ticketing | [core] External feed | Daily summary map | Later |
| Agent skill for trip settlement and pending POD | [core] [module: trade] · sector configuration | Job template | Later |

Third-party stock in a warehouse is held in quantity only and never enters the operator's balance sheet. Summaries from ticketing or courier systems come in as [external sub-ledger](/core/external-subledgers/) feeds. Pack structure follows [pack architecture](/compliance/pack-architecture/).

## Requirements

Checks on this page follow the [flexibility principle](/product/flexibility-principle/). The levels are off, inform, warn, ask for a reason, ask for approval and stop. The product sets none to stop, and the entity may raise any check. Each override is recorded (who, when, what the check said, the reason) and shown on the exception list.

### Parties, vehicles and masters

| Id | Requirement | Basis |
|---|---|---|
| SEC-TRN-R-001 | [India] A customer or consignor master must hold GSTIN, registration status, constitution class (factory, society, body corporate, partnership firm, other) and whether it pays or is liable to pay freight, because these decide who accounts for GTA tax. | `S-TRN-005`, `S-TRN-045`, `S-TRN-009` |
| SEC-TRN-R-002 | [India] The vehicle master must hold registration number, goods or passenger class, gross vehicle weight and unladen weight, heavy goods vehicle flag, ownership (own, hired, attached), owner party and document expiry dates. | `S-TRN-035` for weight and class; Design decision: expiry dates are needed for alerts. |
| SEC-TRN-R-003 | The system must keep the count of goods carriages owned at any time in the tax year and by default not apply a transporter benefit limited to ten vehicles when the count exceeds the rule-pack limit. Applying it anyway is a check at level warn that shows the statutory consequence. [decision SWEEP-SEC3-56] | `S-TRN-035`, `S-TRN-032` |
| SEC-TRN-R-004 | A route master must hold origin, destination, approved distance and contracted rate basis (per trip, per tonne, per kilometre, per package). | Design decision: distance drives e-way bill validity checks and route costing. |
| SEC-TRN-R-005 | [India] An attached-vehicle owner master must hold PAN, the declaration of vehicles owned, its date and tax year. | `S-TRN-032`, `S-TRN-033` |

### Booking and consignment note

| Id | Requirement | Basis |
|---|---|---|
| SEC-TRN-R-006 | [India] A goods transport agency booking must produce a serially numbered consignment note (lorry receipt) with consignor, consignee, origin, destination, goods, weight, packages, declared value, vehicle number, freight terms and liability undertaking, in the copies set by the rule pack (three, original to consignor). | `S-TRN-001`, `S-TRN-027`, `S-TRN-012` |
| SEC-TRN-R-007 | The booking must capture the goods forwarding note with declared value and a dangerous goods declaration. Issuing the receipt without it is a check at level warn; the note stays open for completion and is listed. [decision SWEEP-SEC3-57] | `S-TRN-048` |
| SEC-TRN-R-008 | Each consignment must carry one freight term: paid, to-pay or to-be-billed; changing it after issue must need an authorised amendment with the old value kept. [decision SWEEP-SEC3-58] | Design decision: the term decides who owes and where cash is collected. |
| SEC-TRN-R-009 | Freight revenue must be recognised when transport is performed under the book policy; money received before that must sit in freight received in advance. | `04-108` |
| SEC-TRN-R-010 | [India] Where the rule pack marks the business as a common carrier, issuing a freight document without a common carrier registration number must be a check at level warn that shows the statutory consequence. [decision SWEEP-SEC3-54] | `S-TRN-026` |
| SEC-TRN-R-011 | Proof of delivery must be captured with date, receiver, condition, shortage or damage and an attachment; a consignment without it must appear in the pending POD register. | `08-166` |
| SEC-TRN-R-012 | An undelivered consignment must be flagged as possibly unclaimed after the rule-pack period from the notice date (30 days; 24 hours for perishables), with no automatic disposal. | `S-TRN-028` |

### GST determination

| Id | Requirement | Basis |
|---|---|---|
| SEC-TRN-R-013 | [India] Every freight line must resolve to one treatment, with the facts used stored on the line: exempt, reverse charge by recipient, forward charge 5% without input credit, or forward charge 18% with input credit. | `S-TRN-002`, `S-TRN-005`, `S-TRN-007` |
| SEC-TRN-R-014 | [India] GTA rates must come from rule-pack parameters `gst.rate.gta_no_itc` and `gst.rate.gta_itc` (5% and 18% from 22 September 2025). | `S-TRN-002` |
| SEC-TRN-R-015 | [India] The forward charge choice must be held per financial year, with the Annexure V filing date; the choice must carry to later years until an Annexure VI reversion is recorded. | `S-TRN-003`, `S-TRN-004` |
| SEC-TRN-R-016 | [India] The system must check the filing date of an option against the parameter window (1 January to 31 March of the preceding year) or, for a new or newly registered agency, the later of 45 days from applying or one month from registration. An option outside it is a check at level warn that shows the statutory consequence. [decision SWEEP-SEC3-59] | `S-TRN-003`, `S-TRN-040` |
| SEC-TRN-R-017 | [India] Where forward charge applies, the invoice must carry the Annexure III declaration, worded from a dated template; where it does not, the invoice must state that the recipient pays tax and show no GST charged by the agency. | `01-384`, `S-TRN-053` |
| SEC-TRN-R-018 | [India] The system must not apply any small-value freight exemption; the old ₹1,500 and ₹750 limits must not be seeded as current parameters. | `S-TRN-008` |
| SEC-TRN-R-019 | [India] GTA freight for agricultural produce, milk, salt, food grain including flour, pulses and rice, organic manure and other listed goods must be marked exempt from the goods code, and mixed loads must be split line by line. A load not yet split is billed with the line marked for review, and an exception is raised. [decision SWEEP-SEC3-46] | `S-TRN-007`; Design decision: splitting avoids exempting taxable goods. |
| SEC-TRN-R-020 | [India] GTA freight to an unregistered person outside the listed recipient classes must be marked exempt. | `S-TRN-009` |
| SEC-TRN-R-021 | [India] Road transport by a person who issues no consignment note (not a GTA and not a courier) must be classed under the exempt road transport entry. | `S-TRN-006`, `S-TRN-001` |
| SEC-TRN-R-022 | [India] Freight agencies and passenger operators must be excluded from e-invoice generation by a rule-pack flag, while their other supplies must be checked separately. | `S-TRN-042` |
| SEC-TRN-R-023 | [India] A GTA invoice must print gross weight, consignor, consignee, vehicle registration number, goods, origin, destination and the GSTIN of the person liable to pay tax. | `S-TRN-012` |
| SEC-TRN-R-024 | [India] Accrue reverse charge against pending tax. Expect cash ledger settlement before releasing eligible credit. Charge denied amounts to cost. Warn on a different treatment and show the return impact. | `S-TRN-045`, `04-138`; Design decision: cash payment follows the core reverse charge posting rule. |

### E-way bill

| Id | Requirement | Basis |
|---|---|---|
| SEC-TRN-R-025 | [India] An e-way bill is needed before movement when the consignment value exceeds `ewb.value_threshold` (₹50,000) or an override applies. Marking dispatch without it must be a check at level warn that shows the consequence. [decision SWEEP-SEC3-53] | `01-110` |
| SEC-TRN-R-026 | [India] Vehicle number (Part B) must be captured and every change logged with reason; test leg purpose, endpoints, jurisdiction and `ewb.partb_exempt_km` (50 km, that distance included). Outside the applicable first or final leg exception, dispatch without required Part B details is a check at level warn, and the user is told before anything the portal would reject is sent. [decision SWEEP-SEC3-47] | `S-TRN-023`, `S-LGS-052`, `01-113`, `13-331` |
| SEC-TRN-R-027 | [India] Validity must be computed from `ewb.km_per_day` (200 km for ordinary cargo), and the portal takes an extension only from eight hours before to eight hours after expiry, from the current transporter. A request outside that is warned before sending. The system must list every e-way bill for a consignment not yet delivered that expires within a set number of hours (default 12), with vehicle, driver phone and place last recorded, and show it to the branch that holds the trip. [decision SWEEP-SEC3-47] | `01-116`, `01-423` |
| SEC-TRN-R-028 | [India] The portal does not generate a second e-way bill for the same document, so the system must warn before sending and show the first bill [decision SWEEP-SEC3-47]. It must allow a consolidated bill for one vehicle without merging invoices. | `13-330`, `13-240`, `01-398` |
| SEC-TRN-R-029 | [India] Proposed ship-to GSTIN and closure features must stay switched off until the rule pack records them as in force. | `S-TRN-025` |

### Trips, advances, fuel and tolls

| Id | Requirement | Basis |
|---|---|---|
| SEC-TRN-R-030 | A trip sheet must link vehicle, driver, route, consignments, opening and closing odometer, advance, fuel entries, tolls, loading, halting, repairs and settlement. | `S-TRN-038`, `S-TRN-039` |
| SEC-TRN-R-031 | A driver advance must be an asset until settled by trip; settlement must show balance to recover or pay, and a new advance above the rule-pack limit with an unsettled trip must be a check at level warn and appears on the owner's daily exception list [decision OPUS-12]. From 28 December 2026 this replaces the default level ask for a reason of [decision SWEEP-SEC3-11]. | `S-TRN-038`; Design decision: the approval limit controls leakage. |
| SEC-TRN-R-032 | [India] FASTag statement lines must import with transaction id, vehicle, plaza, time and amount, post once, and match to trips; unmatched lines must stay in toll clearing. | Design decision: statement-to-trip matching; toll exemption `S-TRN-011` |
| SEC-TRN-R-033 | Fuel entries must record litres, rate, odometer and pump bill, and the system must report kilometres per litre per vehicle and flag variance from the vehicle norm. | `S-TRN-038`; Design decision: norms are business settings. |
| SEC-TRN-R-034 | Trip profit must be freight revenue less fuel, toll, driver cost, hire, loading, claims and allocated standing costs, shown with and without standing costs. Standing costs of a vehicle for a month are spread over its trips by trip days by default; the entity may choose kilometres instead. Days with no trip stay on the vehicle as idle cost and are not loaded on to trips. | Design decision: allocation hides cash margin if only one figure is shown. |
| SEC-TRN-R-035 | Vehicle costs without a trip (insurance, tax, permit, interest, depreciation) must post with a vehicle dimension. | Design decision: vehicle profit needs them. |

### Hired vehicles, deductions and income tax

| Id | Requirement | Basis |
|---|---|---|
| SEC-TRN-R-036 | [India] Where the tenant is flagged as a designated person, payment to a vehicle contractor must test deduction at `tds.contract_rate` (1% individual or HUF, 2% others) when a sum exceeds ₹30,000 or the year total exceeds ₹1,00,000. | `S-TRN-031`, `S-TRN-033` |
| SEC-TRN-R-037 | [India] Default to no deduction for a qualifying owner with a declaration and PAN covering ten or fewer goods carriages. Warn on a departure and show the withholding impact. The system must keep the declaration and report these particulars. | `S-TRN-032` |
| SEC-TRN-R-038 | [India] Where PAN is missing, by default the higher rate rule applies and the exemption is not applied. Doing otherwise is a check at level warn that shows the statutory consequence. [decision SWEEP-SEC3-56] | `02-113`, `S-TRN-032` |
| SEC-TRN-R-039 | [India] Cash paid to one person in a day for goods carriage hire must be a check at level warn above `cash.limit.transport` (₹35,000); other cash expenses must use the general limit (₹10,000). A payment that goes ahead posts with a disallowance flag. [decision SWEEP-SEC3-5] | `S-TRN-034` |
| SEC-TRN-R-040 | [India] For an owner choosing presumptive taxation, the system must compute ₹1,000 per tonne of gross vehicle weight or unladen weight per month for heavy goods vehicles and ₹7,500 per month for other goods carriages, counting a part month as a month, and allow a higher declared profit. | `S-TRN-035` |
| SEC-TRN-R-041 | [India] Tax depreciation for vehicles run on hire must use a separate rate parameter (30%), independent of book depreciation. | `S-TRN-036` |

Added in audit:

| Id | Requirement | Basis |
|---|---|---|
| SEC-TRN-R-059 | A consignment carried on a hired or market vehicle must have a hire record (lorry hire challan) linked to its lorry receipts, holding the owner or broker, vehicle, agreed hire, advance paid at loading and how it was paid, balance payable, where and on what condition the balance is due (by default on return of the proof of delivery), and any deduction for shortage, damage or late delivery with its reason. The balance is a payable to the owner from loading. Paying the balance before proof of delivery is recorded is a check at level warn. Paying more than the agreed hire less advances and deductions is a check at level ask for a reason. Tax deduction and the cash limit are tested on each payment (SEC-TRN-R-036 to SEC-TRN-R-039). A report must show, per lorry receipt, freight billed, hire agreed and the margin, and list hire balances due by owner and by broker. | Design decision: for an agency without its own trucks the hire balance is the main payable and the margin per receipt is the business |

### Claims, detention and accessorial charges

| Id | Requirement | Basis |
|---|---|---|
| SEC-TRN-R-042 | Detention, halting, loading and unloading charges must be separate lines carrying the start and end times or the basis, linked to the consignment. | Design decision: customers dispute detention without time evidence. |
| SEC-TRN-R-043 | A shortage or damage claim must be recorded against the consignment, capped by default at the declared value and the carrier liability rule in the pack, with a claim above the cap checked at level warn [decision SWEEP-SEC3-60]. An expected insurance recovery is booked as a separate asset, not above the claim, only when receipt is virtually certain. Offsetting it against freight is a check at level ask for a reason. [decision SWEEP-SEC3-11] | `S-TRN-029`, `S-TRN-059` |
| SEC-TRN-R-044 | Overload penalty payments must post to a penalties account that is not deductible by default and must be linked to vehicle and trip. | `S-TRN-037`, `S-TRN-058`; Design decision: the deductibility flag needs CA confirmation. |

### Courier, warehousing, forwarding and passenger

| Id | Requirement | Basis |
|---|---|---|
| SEC-TRN-R-045 | [India] Courier and local delivery sales must use the courier rate parameter (18%) and not the GTA treatments; delivery through an e-commerce operator by an unregistered supplier, or for goods supplied through one, must use its own parameter (5% without input credit from 1 November 2026). | `S-TRN-014`, `S-TRN-015` |
| SEC-TRN-R-046 | [India] Storage lines for agricultural produce, for cereals, pulses, fruits and vegetables and, from the parameter date, for seeds for sowing must be marked exempt, with goods class captured on the storage receipt. | `S-TRN-043`, `S-TRN-044` |
| SEC-TRN-R-047 | [India] A pure agent payment may be excluded from taxable value only when the authorisation is on record, the amount is separately shown on the invoice and the own service is billed; otherwise the system includes it in value by default. A person may override the computed figure with a reason, as the [tax engine](/core/tax-engine/#stored-once-never-recomputed) allows. [decision SWEEP-SEC3-4] | `S-TRN-022` |
| SEC-TRN-R-048 | [India] Place of supply for freight within India must use the registered recipient location, else the handover point; with a party outside India it must use the recipient location, else the supplier location. | `01-368`, `S-TRN-020` |
| SEC-TRN-R-049 | [India] Outbound international freight must be treated as taxable by default unless a current exemption parameter says otherwise. A person may override the computed figure with a reason, as the [tax engine](/core/tax-engine/#stored-once-never-recomputed) allows. [decision SWEEP-SEC3-4] | `S-TRN-021` |
| SEC-TRN-R-050 | A customs broker file must keep each job with its records for at least five years. | `S-TRN-030` |
| SEC-TRN-R-051 | [India] Passenger fares must resolve air-conditioned or not, contract or stage carriage and tour or hire before applying exempt, 5% or 18% treatment. | `S-TRN-018`, `S-TRN-017` |
| SEC-TRN-R-052 | [India] Bookings through an e-commerce operator must record whether the operator pays the tax, so the operator-paid sales are not taxed again by the operator of the vehicle. | `S-TRN-019`, `S-TRN-015` |

### Branches, reports and integrations

| Id | Requirement | Basis |
|---|---|---|
| SEC-TRN-R-053 | Each branch and franchise booking office must have its own number series and a freight settlement account showing collections of paid and to-pay freight due to head office. | Design decision: to-pay cash is collected at the destination. |
| SEC-TRN-R-054 | The pack must give pending POD, unbilled delivered trips, to-pay outstanding, driver advance ageing, vehicle profit and route profit reports. | `08-166`, `08-167` |
| SEC-TRN-R-055 | [India] Passenger vehicles up to thirteen seats including the driver must have input credit blocked unless used for a listed taxable use; goods carriages must not be blocked by this rule. The block is the default. A person may override the computed figure with a reason, as the [tax engine](/core/tax-engine/#stored-once-never-recomputed) allows. [decision SWEEP-SEC3-4] | `01-214` |
| SEC-TRN-R-056 | [India] From the effective date in the rule pack, a GTA consignment of goods supplied through an e-commerce operator must not be treated as exempt merely because the recipient is unregistered. | `S-TRN-049` |
| SEC-TRN-R-057 | [India] Electric-vehicle passenger transport and renting must use their own rate parameters, with the 5% or 18% choice held per business. | `S-TRN-050` |
| SEC-TRN-R-058 | [India] For fuel-inclusive passenger vehicle renting to a body corporate, reverse charge must be tested with the parameter rate for the supply date (9% central tax from 1 November 2026) and earlier dates flagged for review. Bills from 22 September 2025 to 31 October 2026 where the supplier charged 18% are listed with a warning, and no second tax is posted without the user. | `S-TRN-051`, `S-LGS-014`, `S-LGS-015` |

## Edge cases and scenarios

1. **Same truck load has rice and cement.** Split lines; rice is exempt freight `S-TRN-007`, cement is not. A single exempt line for the mixed load is not offered by default; entering one needs a reason. [decision SWEEP-SEC3-4]
2. **Consignment worth ₹900 freight.** No small-value exemption `S-TRN-008`; apply the normal treatment.
3. **Unregistered individual books household goods.** Exempt `S-TRN-009`; print a bill of supply.
4. **Agency opted forward charge, customer also books reverse charge.** Warn on the RCM posting against an invoice carrying the forward charge declaration `01-384`; the user may go on. The supply's tax is counted once: going on treats the invoice as reverse charge and replaces the tax charged on it by a new entry, so both are never booked. Any tax already paid to the agency stays as an amount to recover from it. [decision SWEEP-SEC3-61]
5. **Option filed on 5 April.** Warn that it is late for that year unless the new-agency window applies `S-TRN-040`; the option is recorded and the override is listed. [decision SWEEP-SEC3-59]
6. **Owner declares ten vehicles but the master holds eleven hired under the same PAN.** Distinguish vehicles owned by the declarant from vehicles hired in. Eleven hired alone do not disprove the declaration. If eleven are confirmed owned concurrently, flag and default to deduction pending review `S-TRN-032`. Applying it is a check at level warn. [decision SWEEP-SEC3-56]
7. **Cash ₹40,000 to a truck owner in one day.** Warn and offer payment by bank `S-TRN-034`; if the cash is paid, post it with a disallowance flag. [decision SWEEP-SEC3-5]
8. **Vehicle breaks down, goods transhipped.** Update Part B with reason `01-113`; the portal does not generate a second e-way bill `13-330`, and the system says so before sending. [decision SWEEP-SEC3-47]
9. **E-way bill expired nine hours ago.** Warn before sending that the portal will not extend it `01-423`; escalate. Marking it dispatched is a check at level warn. [decision SWEEP-SEC3-47]
10. **To-pay consignee refuses delivery.** Reverse nothing until terms decide; hold goods, start the notice clock `S-TRN-028` and raise return freight as a new line.
11. **Shortage claim exceeds ten times freight.** By default cap under the pack rule `S-TRN-029` and record the excess as disputed, not as an automatic expense. Settling above the cap is a check at level warn. [decision SWEEP-SEC3-60]
12. **Freight credit note after monthly billing.** Credit note against the original bill: Dr Freight income 2,000; Cr Customer 2,000, with tax lines where forward charge applied.
13. **Driver loses ₹3,000 of advance.** Keep it in Driver advance until written off, which is a check at level warn and appears on the owner's daily exception list [decision OPUS-12], replacing the default ask for a reason of [decision SWEEP-SEC3-11] from 28 December 2026; on write-off Dr Loss on cash 3,000, Cr Driver advance 3,000. Wage recovery needs legal review.
14. **FASTag double debit at a plaza.** Second line stays in toll clearing: Dr Toll clearing 2,100; Cr FASTag wallet 2,100; reverse on refund.
15. **Truck moves from hired to owned mid-year.** Ownership is dated; the ten-vehicle count uses the maximum at any time `S-TRN-035`.
16. **Export container freight billed to a foreign customer.** No automatic exemption `S-TRN-021`; apply place of supply `S-TRN-020` and route to export checks. A person may override the treatment with a reason. [decision SWEEP-SEC3-4]

## Not verified and open questions

- Hire of passenger vehicles billed at 18% to a body corporate between 22 September 2025 and 31 October 2026 may still have been under reverse charge on the words of the entry, so such bills are listed for review (needs adviser).
- Whether the carrier's detention, halting and loading charges always follow the freight's tax treatment rests on the composite supply rule and no circular (needs adviser).
- Whether a forwarder's reimbursements can be left out of tax deduction depends on separate billing and proof, which is the default test (needs adviser).
- Whether a particular overload or other penalty can be deducted depends on its nature, and the default is not deductible (needs adviser).
- The official text of the Carriage by Road Rules, 2011 was not opened, so Form 8, Form 5 and the liability cap are editable templates and parameters (needs live access).
- How the e-way bill portal responds at exactly 50 km has to be tested on the portal (needs live access).
- FASTag statement layouts differ by issuer and no published specification was found, so each issuer has its own file map (needs live access).
- State road tax, permit and passenger tax rules are State parameters with no values asserted here (State-specific).

## Verification

Independently checked on 27 December 2026. 48 statutory claims were re-opened: 44 confirmed, 4 corrected, 0 unconfirmed. One claim was added (`S-TRN-052`).

- Courier and local delivery at 18%: from 1 November 2026, specified delivery connected with e-commerce operators is 5% without input credit.
- Contractor deduction at 1% or 2%: applies only where the payer is a designated person.
- Warehousing exemption: now also covers seeds for sowing from 1 November 2026.
- Electric vehicle option: also covers renting for goods.

Reviewed on 28 December 2026: seven claims added (`S-TRN-053` to `S-TRN-059`). The official notifications of November 2026 were read for the vehicle renting and e-invoice changes, and the Income-tax Act, 2025 was opened for the rent and work definitions. The current GSTR-1 form was not opened to confirm table 4B.

## Sources

### Primary

- [CGST Act, 2017, India Code](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)
- [ICAI AS 29](https://resource.cdn.icai.org/273as29new.pdf)
- [Notification 13/2017, consolidated to August 2024](https://d23z1tp9il9etb.cloudfront.net/download/gstlaw/NOTIFICATION%20NO.%2013_2017-CENTRAL%20TAX%20(RATE)1724408472.pdf)
- [Notification 15/2025-Central Tax (Rate), 17 Sep 2025 (copy of CBIC text)](https://cdn.taxo.online/wp-content/uploads/2025/09/15-2025-CTR-eng.pdf)
- [Notification 6/2023-Central Tax (Rate)](https://gstcouncil.gov.in/sites/default/files/2024-05/06-2023-ctr-eng.pdf)
- [Notification 13/2017-Central Tax (Rate), consolidated to 1 April 2019](https://gstcouncil.gov.in/sites/default/files/2024-02/13-reverse_charge-cgst-01.04.2019-revised.pdf)
- [Notification 12/2017-Central Tax (Rate), consolidated to 1 April 2019](https://gstcouncil.gov.in/sites/default/files/2024-02/12-exemption_cgst-01.04.2019-revised.pdf)
- [Notification 4/2022-Central Tax (Rate)](https://gstcouncil.gov.in/sites/default/files/2024-05/04_2022-ctr-eng_1.pdf)
- [CBIC Circular 177/09/2022-TRU](https://cbic-gst.gov.in/pdf/cir-177-08-2022-cgst.pdf)
- [Press release on the 56th GST Council meeting](https://gstcouncil.gov.in/sites/default/files/2025-09/press_release_press_information_bureau_0.pdf)
- [Notification 16/2023-Central Tax (Rate)](https://gstcouncil.gov.in/sites/default/files/2024-05/16-2023-ctr-eng.pdf)
- [CBIC Circular 203/15/2023-GST](https://gstcouncil.gov.in/sites/default/files/2024-06/circular-no-203-15-2023.pdf)
- [Carriage by Road Act, 2007 (copy)](https://prsindia.org/files/bills_acts/acts_parliament/2007/the-carriage-by-road-act-2007.pdf)
- [Income-tax Act, 2025 as amended by Finance Act, 2026 (departmental booklet, hosted copy)](https://a2ztaxcorp.net/wp-content/uploads/2026/04/IT_Act_2025_with_index.pdf)
- [Income-tax Rules, 2026 (notified, 20 March 2026)](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)
- [Notification 9/2025-Central Tax (Rate), 17 Sep 2025 (gazette copy)](https://a2ztaxcorp.net/wp-content/uploads/2025/09/CBIC-N-No.-9-2025-Central-Tax-Rate.pdf)

### Product documentation

- [Report on e-way bill changes put on hold, 2026](https://busy.in/business-updates/e-way-bill-changes-2026-gstn-puts-august-updates-on-hold/)
- [Trip sheet utility page](https://fleetsetu.com/utilities/trip-sheet-generator)
- [Transport management software page](https://sunrisesoftware.in/transport-management-software/)

### Secondary

- [Advisory note on the 57th GST Council notifications and circulars (November 2026)](https://www.dhruvaadvisors.com/wp-content/uploads/2026/11/57th-GST-Council-Meeting.pdf)
- [CBIC FAQs on the 56th Council decisions (reproduced)](https://taxguru.in/goods-and-service-tax/faqs-decisions-56th-gst-council-meeting.html)
- [CGST rule 54 (reproduction)](https://gst.taxbykk.com/gst-library/centre-gst-law/cgst-bare-rules/rule-54/)
- [Report on Notification 9/2026-Central Tax (Rate)](https://taxguru.in/goods-and-service-tax/gst-notification-no-09-2026-revises-commerce-operator-liability-delivery-services-1-november-2026.html)
- [Article: export freight exemption not extended](https://taxguru.in/goods-and-service-tax/export-freight-gst-exemption-withdrawn-exporter-hire-foreign-shipping-line.html)
- [CGST rule 33 (reproduction)](https://gst.taxbykk.com/gst-library/centre-gst-law/cgst-bare-rules/rule-33/)
- [CGST rule 138 (reproduction)](https://gst.taxbykk.com/gst-library/centre-gst-law/cgst-bare-rules/rule-138/)
- [Explainer: Carriage by Road Rules, 2011](https://taxguru.in/corporate-law/carriage-road-rules-2011-a-gist.html)
- [Customs Brokers Licensing Regulations, 2018 (copy)](https://advocatetanmoy.com/wp-content/uploads/2024/01/Customs-Brokers-Licensing-Regulations-2018.pdf)
- [Motor Vehicles (Amendment) Act, 2019, section 194 changes (reproduction)](https://www.aaptaxlaw.com/motor-vehicles-act-2019/section-194-194a-194b-194c-194d-194e-194f-of-motor-vehicles-amendment-act-2019.html)
- [Report on Notification 5/2023-Central Tax (Rate)](https://taxguru.in/goods-and-service-tax/time-limit-opt-charge-mechanism-transporters-extended.html)
- [Explainer: e-invoicing exempt classes](https://www.indiafilings.com/learn/gst-e-invoicing-recent-amendment)
