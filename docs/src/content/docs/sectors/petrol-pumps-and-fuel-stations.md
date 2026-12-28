---
title: "Petrol pumps and fuel stations"
description: "Sector pack for fuel retail outlets: nozzle and tank stock control, shift settlement, oil company account, State VAT fuel alongside GST goods, CNG and auto LPG, and licence registers."
sidebar:
  order: 16
---

[pack] SEC-PET requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. See [operation owners](#what-the-pack-contains) for [module: trade], [module: inventory], [module: point of sale], [module: payroll and HR]. Apply the [layer map](/product/layer-map/) across channels.

Law is stated as on 27 December 2026. Every statutory figure is a rule-pack parameter with an effective date. Prices, costs and quantities in the worked examples are illustrations, not market figures.

Terms used on this page:

- **OMC**: oil marketing company, the fuel supplier whose brand the outlet carries.
- **MS** (motor spirit, petrol) and **HSD** (high speed diesel).
- **Nozzle**: one delivery point of a dispensing unit. Its **totaliser** counts litres dispensed over its life.
- **Dip**: the depth of fuel in a tank, read with a dip rod or a tank gauge and converted to litres by the tank's calibration chart.
- **RSP**: retail selling price per litre.
- **Non-GST goods**: goods the GST Act covers but does not yet tax. State VAT and central excise apply instead.

## Who this covers

| Sub-type | Typical structure | Who keeps books, accountant visits |
|---|---|---|
| Dealer-owned, dealer-operated outlet | Proprietor or family firm; one outlet, sometimes a few | Manager or cashier daily; accountant monthly (Common practice, not sourced) |
| Company-owned, dealer-operated outlet | Operator runs an OMC site under an agreement; who owns the stock depends on the agreement | As above |
| Dealer group | Several outlets, possibly in different States, one or more PANs | In-house accountant; central view of cash and credit |
| Outlet with CNG | CNG sold for a city gas company or bought and resold, as the contract says `S-PET-022` | Separate shift sheet per gas dispenser |
| Outlet with auto LPG | LPG under GST `S-PET-011` | Same books |
| Outlet with lubricants and convenience store | Counter sales under GST | Same books; see [Retail counter and chains](/sectors/retail-counter-and-chains/) |

## How money moves

~~~mermaid
flowchart LR
  A["Advance to oil company"] --> T["Tank lorry receipt"]
  T --> K["Tank stock"]
  K --> N["Nozzle sales by shift"]
  N --> C["Cash"]
  N --> U["UPI and card clearing"]
  N --> F["Fleet card clearing"]
  N --> R["Credit customer"]
  C --> B["Bank"]
  U --> B
  R --> B
  F --> O["Oil company account"]
  O --> A
  B --> A
  K --> D["Daily dip and density record"]
  N --> M["Month end: VAT, GST, TDS, stock variation"]
~~~

| Finance event | Source document | How often | Who |
|---|---|---|---|
| Pay for a load | Bank advice | Per load; OMCs asked for advance payment from March 2026 `S-PET-048` | Owner |
| Receive a tank lorry | OMC invoice, dip and density record | Per load | Manager |
| Set the day's RSP | OMC price advice | Can change daily `S-PET-015` | Manager |
| Close a shift | Nozzle readings, tender totals, credit slips | Two or three times a day (Common practice, not sourced) | Attendants, cashier |
| Morning stock reading | Dip, water dip, meter readings, density `S-PET-026` `S-PET-027` | Daily | Manager |
| Deposit cash | Deposit slip | Daily | Cashier |
| Settle card, UPI, fleet card | Acquirer and OMC statements | Daily | Accountant |
| Bill credit customers | Statement of slips | Weekly, fortnightly or monthly (Common practice, not sourced) | Accountant |
| Reconcile the OMC account | OMC statement | At least monthly (Common practice, not sourced) | Accountant |
| Sell lubricants and store goods | GST invoice or bill | Daily | Counter |
| Returns and tax payments | VAT return where due, GSTR-1, GSTR-3B, TDS | Monthly | Accountant |

Current pump products work the same way: opening and closing readings per nozzle against tenders `S-PET-049`, dip against book stock `S-PET-051`, and attendant cash settlement with fleet credit ledgers `S-PET-050`.

## Masters and documents

### Masters beyond the core

| Master | Added fields |
|---|---|
| Fuel product | Tax regime (State VAT or GST), unit (litre, kg), HSN, density reference, loss allowance class |
| Tank | Product, capacity, calibration chart with date, gauge source, dead stock |
| Dispensing unit and nozzle | Tank served, totaliser reading, make, serial number, verification certificate number and due date, seal numbers |
| Price | Outlet, product, RSP, effective date and time, source |
| Shift | Start and end, attendants, nozzles allotted, opening float |
| Customer (fleet or credit) | Vehicles, authorised drivers, credit limit, credit days, rate basis (RSP or agreed), statement cycle, PAN, GSTIN |
| Oil company | Customer code, account type, bank-backed credit limit, fleet card programme |
| Outlet | State, ownership model, stock owner, PESO licence numbers and expiry, VAT registration, GSTIN |

### Documents and print fields

| Document | Issued or received | Fields |
|---|---|---|
| OMC fuel invoice | Received | Lorry number, compartments and quantity, dispatch time, seal numbers, density at 15°C `S-PET-023`; VAT shown separately where the OMC shows it |
| Receipt and decantation record | Kept | Dip before and after, water check, density variance `S-PET-024`, shortage signed by dealer and driver `S-PET-025` |
| Fuel sale slip or bill | Issued | Outlet name, VAT registration, date, time, vehicle number, product, litres, rate, amount; further fields as the State VAT law requires (Design decision: State forms differ and were not verified) |
| Credit slip | Issued | As above plus customer, driver signature or one-time code, nozzle and shift |
| GST tax invoice (lubricants, store, auto LPG) | Issued | Core GST fields; HSN digits by turnover (`01-029`) |
| Fleet statement | Issued | Slips, payments, balance, vehicle totals |
| Daily stock register | Kept | Opening dip, receipts, testing quantity, meter sales, closing dip, water dip, variation `S-PET-026` `S-PET-028` |
| Density register | Kept | Morning density and density after each load `S-PET-027` |

## Accounting treatment

### Chart-of-accounts overlay

The library already has Fuel stock under Inventories (see [Chart of accounts](/core/chart-of-accounts/)). Add:

| Account | Under |
|---|---|
| Petrol stock, Diesel stock, CNG stock, Auto LPG stock (children of Fuel stock) | Inventories |
| Lubricant and store stock | Inventories |
| Advance with oil company | Other current assets |
| Shortage claims on transporter or oil company | Other current assets |
| Attendant shortage recoverable | Other current assets |
| Fleet card clearing, UPI clearing, card clearing | Other current assets |
| Fleet and credit customers | Trade receivables |
| Payable to city gas company (CNG collections) | Other current liabilities |
| Customer advances and prepaid fuel | Other current liabilities |
| Sales of petrol, diesel, CNG, auto LPG | Revenue from operations |
| Lubricant and store sales | Revenue from operations |
| CNG commission income | Revenue from operations |
| Fuel handling and evaporation loss | Cost of goods sold |
| Cash over and short | Other expenses |
| Inventory write-down | Cost of goods sold |
| Irrecoverable GST (common credit reversed) | Other expenses |

### Valuation, price changes and revenue

- Stock is kept in litres (or kg) per tank and in rupees per product. Cost includes State VAT that cannot be recovered. Where the State allows credit of purchase VAT, VAT goes to a VAT credit account instead.
- Value at the lower of cost and net realisable value (`04-052`). Use first-in-first-out or weighted average (`04-054`), set per entity; a change of method is allowed and posts a revaluation. [decision SWEEP-SEC1-51]
- A price rise gets no journal. The gain appears as margin when the stock is sold. A price fall needs a write-down only if the new net realisable value is below cost.
- The **price change effect** is a report, not a posting: stock in the tank at the time of change multiplied by the change in RSP.
- Revenue is recognised when fuel is dispensed. Test quantity returned to the tank is not a sale `S-PET-028`.
- The dealer margin is not booked as commission where the dealer buys and resells: sales are gross and cost is the OMC invoice. IndianOil's own build-up shows dealer commission as a part of the retail price, ₹4.47 a litre on average for Delhi petrol from 1 November 2026 `S-PET-017`.
- Dimensions: outlet, product, tank, nozzle, shift, attendant, customer, vehicle.

### Worked journals

Illustration: petrol costs ₹94 a litre including State VAT and sells at ₹100. The State taxes the fuel once, before the dealer.

**J1. Advance to the oil company.**

| Account | Debit | Credit |
|---|---:|---:|
| Advance with oil company | ₹20,00,000 | |
| Bank | | ₹20,00,000 |

**J2. Tank lorry of 12,000 litres invoiced; dip shows 60 litres short.** The claim stays open until the OMC or transporter accepts or rejects it.

| Account | Debit | Credit |
|---|---:|---:|
| Petrol stock (11,940 litres) | ₹11,22,360 | |
| Shortage claims (60 litres) | ₹5,640 | |
| Advance with oil company | | ₹11,28,000 |

**J3. Shift close.** Totaliser movement 3,010 litres, of which 10 litres was test quantity returned to the tank. Sale 3,000 litres. Cash is ₹1,500 short.

| Account | Debit | Credit |
|---|---:|---:|
| Cash | ₹1,20,000 | |
| UPI clearing | ₹90,000 | |
| Card clearing | ₹30,000 | |
| Fleet card clearing | ₹20,000 | |
| Credit customer, transporter | ₹38,500 | |
| Attendant shortage recoverable | ₹1,500 | |
| Sales of petrol | | ₹3,00,000 |

**J4. Cost of the shift's sale.**

| Account | Debit | Credit |
|---|---:|---:|
| Cost of fuel sold | ₹2,82,000 | |
| Petrol stock | | ₹2,82,000 |

**J5. Physical stock is 90 litres below book at the period's dip.**

| Account | Debit | Credit |
|---|---:|---:|
| Fuel handling and evaporation loss | ₹8,460 | |
| Petrol stock | | ₹8,460 |

**J6. RSP falls to ₹93, below cost, with 8,000 litres in the tank.** Selling costs are ignored in this illustration.

| Account | Debit | Credit |
|---|---:|---:|
| Inventory write-down | ₹8,000 | |
| Petrol stock | | ₹8,000 |

**J7. Lubricant sale for cash.** 18% split equally within the State `S-PET-010`.

| Account | Debit | Credit |
|---|---:|---:|
| Cash | ₹2,360 | |
| Lubricant and store sales | | ₹2,000 |
| Output CGST | | ₹180 |
| Output SGST | | ₹180 |

**J8. Common input credit reversal for the month.** Common credit is ₹9,000 CGST and ₹9,000 SGST. Non-GST fuel value, after removing excise and VAT, is ₹96,00,000 of a total turnover of ₹1,00,00,000 `S-PET-008`. 96% is reversed.

| Account | Debit | Credit |
|---|---:|---:|
| Irrecoverable GST | ₹17,280 | |
| Input CGST | | ₹8,640 |
| Input SGST | | ₹8,640 |

**J9. CNG sold as agent: collections for the city gas company.**

| Account | Debit | Credit |
|---|---:|---:|
| UPI clearing | ₹1,00,000 | |
| Payable to city gas company | | ₹1,00,000 |

**J10. CNG commission of ₹4,000, adjusted against the payable.** GST is 18% whether the commission is read as a commission agent's service `S-TEX-046` or as a residual support service `S-PET-013`; only the service code differs with the contract. The company deducts 2% because its commission payments to the dealer are past the yearly threshold (`02-025`).

| Account | Debit | Credit |
|---|---:|---:|
| Payable to city gas company | ₹4,640 | |
| TDS receivable | ₹80 | |
| CNG commission income | | ₹4,000 |
| Output CGST | | ₹360 |
| Output SGST | | ₹360 |

**J11. Fleet card sales credited by the OMC to the dealer account.** The settlement route depends on the programme.

| Account | Debit | Credit |
|---|---:|---:|
| Advance with oil company | ₹20,000 | |
| Fleet card clearing | | ₹20,000 |

**J12. Card settlement with a fee of ₹150 plus GST.** The GST on the fee then enters the common-credit working.

| Account | Debit | Credit |
|---|---:|---:|
| Bank | ₹29,823.00 | |
| Bank and acquirer charges | ₹150.00 | |
| Input CGST | ₹13.50 | |
| Input SGST | ₹13.50 | |
| Card clearing | | ₹30,000.00 |

**J13. Advance for a load after purchases from the OMC have passed ₹50 lakh in the year, by a dealer whose turnover was above ₹10 crore.** Tax at 0.1% applies to the purchase (`02-043`). On an advance it is computed on the whole amount `S-PET-047`.

| Account | Debit | Credit |
|---|---:|---:|
| Advance with oil company | ₹11,28,000 | |
| Bank | | ₹11,26,872 |
| TDS payable | | ₹1,128 |

**J14. Oil company pays ₹20,000 for a named activity, such as a display or promotion the dealer agreed to run, plus GST.** An incentive that only follows the quantity lifted, with no named activity, is a discount on purchases instead and carries no dealer's invoice `S-LGS-091`.

| Account | Debit | Credit |
|---|---:|---:|
| Oil company receivable | ₹23,600 | |
| Other operating income | | ₹20,000 |
| Output CGST | | ₹1,800 |
| Output SGST | | ₹1,800 |

## GST

### What is inside and outside GST

| Goods | Treatment | Basis |
|---|---|---|
| Petrol, diesel, ATF, natural gas, petroleum crude | Outside GST until notified; State VAT and central excise | `S-PET-001` |
| CNG | Compressed natural gas, so outside GST; bears central excise | `S-PET-001` `S-PET-021` |
| Auto LPG | GST 18% (reading of the schedule's exclusion for household and NDEC LPG) | `S-PET-011` |
| Lubricating oils (heading 2710) | GST 18% | `S-PET-010` |
| Lubricating preparations (heading 3403) | GST 18% | `S-PET-012` |
| Convenience store goods | Rate by HSN and date, parameter `gst.rate` | See retail page |
| CNG commission | GST 18% on the commission | `S-TEX-046`, `S-PET-013` |
| Site or premises let for business use, such as a kiosk or tower | GST 18% | `S-MEM-042` |
| Oil company money for an activity the agreement names | GST 18% as a service by the dealer; without a named activity it is a discount | `S-LGS-091`; rate by service code |

### Registration, composition, turnover

- A person supplying only non-GST or exempt goods need not register `S-PET-005`. Once the outlet makes taxable supplies, aggregate turnover decides, and it includes non-GST fuel sales `S-PET-003` `S-PET-002`. The base threshold is in `S-PET-004` and for exclusive goods suppliers in `01-004`.
- Composition is not open to a fuel retailer under either option, because both bar a supplier of goods or services not leviable to GST `S-PET-006` `S-PET-007`.
- Because aggregate turnover includes fuel, a small lubricant business on a large pump can cross the e-invoice threshold, parameter `einvoice.threshold`, ₹5 crore (`07-130`). Its business-to-business taxable invoices then need e-invoicing. The same turnover drives the HSN digit rule (`01-029`).

### Input credit

- GST paid on inputs used only for fuel sales is not creditable. Credit on inputs used only for taxable sales is kept. Common credit (software, rent, professional fees, card fees) is apportioned monthly under the rule 42 method and trued up for the year before the return for the September after the year `S-LGS-099`. Excise and State VAT are excluded from both exempt and total turnover `S-PET-008`. Capital goods follow the parallel capital-goods rule.
- Blocked credits under the core tax engine still apply (`01-214`, `01-217`).

### Documents, movement and returns

- No e-way bill is needed for petrol, diesel, natural gas and the other listed petroleum products `S-PET-009`. Lubricants and store goods follow the normal e-way bill rules.
- Fuel is billed under State VAT, not on a GST document (Design decision: one sale of both fuel and lubricant prints two documents, so each tax regime has its own number series).
- Reverse charge and place of supply have no fuel-specific rule, since fuel is outside GST. Counter sales of lubricants are intra-State; the core engine handles freight and other reverse-charge services.
- GSTR-1 shows fuel as non-GST supply in Table 8, and GSTR-3B shows it in 3.1(e) (`01-388`). Non-GST inward supplies go in GSTR-3B Table 5 (`01-197`). The reversal goes in Table 4(B)(1) (`01-154`).

## Income tax and other levies

| Topic | Rule | Basis |
|---|---|---|
| State VAT on fuel | Parameter `vat.rate` by State, product and date. Delhi petrol 19.40%; Tamil Nadu petrol 13% plus ₹11.52 a litre; Uttar Pradesh petrol 19.36% or ₹14.85 a litre if higher (PPAC, updated 24 December 2026) | `S-PET-018` |
| VAT on dealer commission | Applies in Delhi and some other States; parameter per State | `S-PET-019` |
| VAT returns | State-specific. Maharashtra exempts non-OMC-owned outlets reselling petrol and diesel bought from registered dealers in the State from one return | `S-PET-020` |
| Central excise | Inside the OMC price; revised by notification, for example cut by ₹10 a litre on 27 March 2026. The dealer's software does not compute it | `S-PET-014` |
| Tax on purchase of goods (old section 194Q), now in section 393 | 0.1% on purchases above ₹50 lakh from a seller, where the buyer's prior-year turnover exceeds ₹10 crore | `02-043` |
| VAT in that base | Left out where shown separately and deducted at credit; an advance is taxed on the whole amount. The circular was issued under the old Act and continues under the new one where not inconsistent | `S-PET-047`, `S-LIT-002`, `S-LIT-005` |
| Collection by the OMC on sale of goods (old 206C(1H)) | Ceased from 1 April 2025 | `02-263` |
| Cash receipts (old 269ST) | Section 186: not ₹2,00,000 or more in a day, in one transaction or for one event from one person | `S-PET-045` |
| Cash expenses (old 40A(3)) | Section 36(4): not deductible above ₹10,000 per person per day, ₹35,000 for goods carriage hire | `02-139` |
| Loans and deposits | Sections 185 and 188: banking modes from ₹20,000 | `02-138` |
| Electronic payment facility | Section 187: needed above ₹50 crore turnover | `S-PET-046` |
| Tax audit (old 44AB) | Section 63: ₹1 crore turnover, or ₹10 crore where cash is low. Fuel sales count in turnover, so most outlets are audit cases | `02-366` |
| Presumptive tax (old 44AD) | Section 58: turnover limits apply, and agency and commission business is excluded | `02-126` |
| Audit report | Form 26 from tax year 2026-27 | `02-133` |

Professional tax and labour levies on staff come from the payroll module and State packs.

## Licences, registers and regulators

| Matter | What the software does | Basis |
|---|---|---|
| Petroleum storage and dispensing licence (PESO) | Stores number and the expiry printed on the licence; reminds well before it. A renewal filed at least 30 days before expiry keeps it in force pending decision | `S-PET-037`; validity period not settled, `S-PET-036` |
| CNG dispensing licence (Form G) | Stores expiry; it runs to 30 September, at most ten years | `S-PET-038` |
| Dispensing units (Legal Metrology) | Petrol and diesel dispensers: verification due every 24 months under the central rules. CNG and LPG dispensers are not named in that class, so the pack defaults to the 12 months of the residual class. Certificate and seal numbers per nozzle | `S-PET-039`, `S-SCR-036` |
| Storage tanks (Legal Metrology) | Verification due every 60 months; the calibration chart carries the certificate | `S-RET-031` |
| Government approved test centres | May be recorded as the verifying agency | `S-PET-040` |
| Daily nozzle test and short delivery | Log test results; between 10 and 25 ml per 5 litres, recalibrate within 15 days; beyond the legal limit the guideline stops sales from the nozzle, and the system asks for a reason on any further sale recorded from it and advises taking it out of use [decision SWEEP-SEC1-53] | `S-PET-032` `S-PET-028` |
| Density | Record by 10 AM and after each load; a missing reference density can suspend sales | `S-PET-027` |
| Retention | Daily sales and density registers, pump maintenance, purchase and sales bills: current and previous financial year; inspection records five years; licences. Tax law retention in the core is longer and prevails | `S-PET-033` |
| Supply source | Fuel purchases only from the principal OMC | `S-PET-035` |
| Automation | The outlet must report automation failure to the OMC | `S-PET-034` |
| Temporary supply orders | A June 2026 order capped diesel at 200 litres per vehicle and barred industrial and institutional buyers; it was withdrawn from 1 July 2026. Keep the control as a switchable parameter | `S-PET-041` `S-PET-042` |

## Branches, chains and franchises

- One entity with several outlets keeps one set of books with an outlet dimension. State VAT registration and GSTIN are per State. See [Organisation patterns](/multi-entity/patterns/).
- The OMC relationship is a dealership, not a royalty franchise. Money flows as advance, invoice, claims, fleet card credits and any charges the OMC debits. Every line of the OMC statement must map to one of these or wait for review.
- On company-owned sites the agreement decides who owns stock and whether the operator earns a resale margin or a service fee. The pack asks for this at setup (Design decision: the two give different sales and stock accounts).
- Fuel moved between two outlets of one dealer is a check at level warn, because the guideline bars buying, selling or exchanging with any other dealer or body `S-PET-035`. [decision SWEEP-SEC1-52]

## Reports owners and accountants expect

| Report | Question it answers | How often |
|---|---|---|
| Shift settlement | Does each attendant's money match the nozzles? | Every shift |
| Daily stock and variation by tank | Is fuel missing or gaining? | Daily |
| Loss against allowance | Is variation within the OMC guideline? | Daily, monthly |
| Density register | Was density recorded and within tolerance? | Daily |
| Margin per litre by product | What did each litre earn after losses and fees? | Daily, monthly |
| Price change effect | What did the last revision gain or cost on stock held? | On each change |
| Credit customer ageing and limit use | Who owes how much, and who is over limit? | Daily |
| OMC account reconciliation | Do advances, invoices, claims and card credits agree? | Weekly, monthly |
| Tender clearing ageing | Which card, UPI and fleet amounts have not arrived? | Daily |
| Cash position and deposit | Is the day's cash banked? | Daily |
| Common credit reversal working | What GST credit is reversed and why? | Monthly, yearly |
| VAT summary by State and product | What goes into the State return? | Monthly |
| Licence and verification calendar | What expires next? | Weekly |

## Pain points and tools in use today

- Shift shortages and fleet dues are the recurring questions (`08-163`).
- Vendors pitch reconciliation of nozzle readings, dip and tenders, and credit ledgers `S-PET-049` `S-PET-050` `S-PET-051`. FuelOps and similar shift tools sit beside an accounting package rather than replacing it (`08-163`).
- Payment costs matter on thin margins. A UPI merchant fee of ₹5 on fuel payments above ₹2,000 was published in September 2026 `S-PET-043` but deferred, with no new date, as on 22 December 2026 `S-PET-044`.
- Supply and price shocks in 2026 brought several price steps in May `S-PET-016`, advance payment demands `S-PET-048` and temporary sale restrictions `S-PET-041`.

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| Ledger, open items, banking, GST returns | [core] | Account bindings | Day one |
| Fuel accounts | [core] · sector configuration | Chart overlay | Day one |
| Tank, nozzle, shift, vehicle fields | [core] [module: inventory] [module: point of sale] · sector configuration | Field definitions | Day one |
| Shift settlement | [core] [module: point of sale] · sector configuration | Account bindings, register | Day one |
| Tank stock, dip, density | [module: inventory] · sector configuration | Register, report | Day one |
| Credit and fleet customers | [core] · sector configuration | Field definitions, document template | Day one |
| Lubricant and store sales | [module: trade] [module: point of sale] | Document template | Day one |
| OMC account reconciliation | [core] · sector configuration | File map, report | Day one |
| Rule 42 working | [core] · India statutory pack, sector configuration | Rule-pack parameter, report | Day one |
| State VAT rates and returns | [core] · State content | Rule-pack parameter, report | Day one for chosen States |
| Loss allowance and variation | [core] · sector configuration | Rule-pack parameter, report | Day one |
| Licence and verification calendar | [core] · sector configuration | Register | Next |
| Forecourt automation and tank gauge feed | [core] · sector configuration | File map | Next |
| CNG agency accounting | [core] · sector configuration | Account bindings | Next |
| Payroll for shift staff | [module: payroll and HR] | Account bindings | Next |
| Statement matching and variation explanation | [core] · sector configuration | Job template | Later |

## Requirements

A check on this page is at level warn unless another level is stated; the entity may raise it. An override is recorded (who, when, what the check said and the reason) and shown on the exception list, as the [flexibility principle](/product/flexibility-principle/) requires.

### Setup and masters

| Id | Requirement | Basis |
|---|---|---|
| SEC-PET-R-001 | The system must define each tank with product, capacity and a dated calibration chart, and each nozzle with the one tank it draws from at any time. | Design decision: dip and meter must reconcile per tank. |
| SEC-PET-R-002 | The system must hold the tax regime (State VAT or GST) on every product by effective date. A sale of a product that has none is still recorded, marked "tax undetermined", with an exception. [India] [decision SWEEP-SEC1-54] | `S-PET-001` |
| SEC-PET-R-003 | The system must record per outlet the ownership model, the owner of fuel stock, and for each gas whether it is sold as principal or agent; posting rules must follow these. | `S-PET-022`; Design decision: accounts differ by model. |
| SEC-PET-R-004 | The system must keep RSP by outlet, product, date and time, and price each nozzle sale at the price in force at that moment. | `S-PET-015` |
| SEC-PET-R-005 | A price change inside an open shift asks for a totaliser reading per affected nozzle at the change, or an automation feed that carries it. With neither, the shift can still close: its litres are priced provisionally at the price at shift start and an exception is raised; a later reading is applied by a correcting entry. [decision SWEEP-SEC1-55] | Design decision: litres cannot be split between two rates without it. |

### Shift and sales

| Id | Requirement | Basis |
|---|---|---|
| SEC-PET-R-006 | Litres per nozzle must be closing totaliser minus opening totaliser minus recorded test quantity, to three decimals. An opening reading that differs from the previous closing is a check at level warn. Where it is higher, the gap is listed as unexplained litres. Where it is lower and no continuity event under SEC-PET-R-007 explains it, litres already counted are not counted again: litres run from the previous closing, and where they cannot be worked out that way the nozzle is kept as a draft. [decision SWEEP-SEC1-56] | `S-PET-049` `S-PET-028` |
| SEC-PET-R-007 | A break in totaliser continuity (replacement, reset, rollover, repair) is recorded as a dated event with old final and new initial readings, at level ask for a reason; an approver is an option the entity may set. [decision SWEEP-SEC1-8] With no event, the shift closes with an exception; where a nozzle's litres cannot be worked out, that nozzle is kept as a draft. [decision SWEEP-SEC1-56] | Design decision: otherwise litres can vanish. |
| SEC-PET-R-008 | Closing a shift with tenders, credit slips, expenses paid or cash counted not entered is at level warn and appears on the owner's daily exception list [decision OPUS-12]. The difference must post to attendant shortage or cash over and short, never to sales. From 28 December 2026 the level replaces the default ask for a reason of [decision SWEEP-SEC1-57]. | Design decision: sales follow the meter. |
| SEC-PET-R-009 | Sales value must be computed per price slab as litres times RSP and rounded to the paisa; differences from automation values above a set tolerance must be queued. | Design decision: control total at the boundary. |
| SEC-PET-R-010 | Test quantity must be recorded in the stock register with the tank it was returned to and must not post as a sale. | `S-PET-028` |
| SEC-PET-R-011 | Fuel drawn for the outlet’s own vehicles or generator must post to expense at cost, not to sales, with VAT or GST consequences flagged for review. | Design decision: own use is not a sale. |
| SEC-PET-R-012 | Every closed shift must be immutable; a correction must be a reversal and a new entry. | Design decision: same rule as the core ledger. |

### Tank stock, density and losses

| Id | Requirement | Basis |
|---|---|---|
| SEC-PET-R-013 | The system must record each morning, per tank, product dip, water dip, meter readings and density at 15 degrees Celsius, and flag a density still missing after the parameter `fuel.density.due_time` (10 AM). [India] | `S-PET-026` `S-PET-027` |
| SEC-PET-R-014 | Book stock must be opening plus receipts minus meter sales, adjusted for test quantity and transfers; variation is dip minus book. | `S-PET-026` |
| SEC-PET-R-015 | Water found in a tank must be excluded from product stock and raised as an incident. | `S-PET-026`; Design decision: water is not saleable fuel. |
| SEC-PET-R-016 | Loss allowances must be parameters by product and annual volume slab (`fuel.loss.ms`, `fuel.loss.hsd`), with the guideline values as defaults. [India] | `S-PET-029` `S-PET-030` |
| SEC-PET-R-017 | Variation beyond the parameter `fuel.variation.limit` (4% of tank stock) after allowances must raise an alert naming tank, days and litres. The exact formula must be configurable and shown on the report. | `S-PET-031`; Design decision: the guideline text allows more than one reading. |
| SEC-PET-R-018 | Actual variation posts to the loss or gain account when the dip record is saved, at level warn, and appears on the owner's daily exception list [decision OPUS-12]; approval of the record is an option the entity may set. An allowance must never post as a provision. From 28 December 2026 the level replaces the default ask for a reason of [decision SWEEP-SEC1-8]. | Design decision: the allowance is a tolerance, not a measured loss. |
| SEC-PET-R-019 | A sale that would take book stock negative is a check at level warn. It posts, is valued provisionally and raises an exception naming the tank. [decision SWEEP-SEC1-58] | Design decision: it signals a wrong nozzle mapping or a missed receipt. |

### Loads and the oil company account

| Id | Requirement | Basis |
|---|---|---|
| SEC-PET-R-020 | A receipt must capture lorry number, seals, compartment quantities, dispatch time, invoice density and dips before and after decantation. [India] | `S-PET-023` |
| SEC-PET-R-021 | A density difference above the parameter `fuel.density.tolerance` (±3.0 kg per cubic metre) is a check at level warn. The load posts marked "density not cleared" and raises an exception. [decision SWEEP-SEC1-59] | `S-PET-024` |
| SEC-PET-R-022 | A short load must post stock at the quantity received and a claim for the rest, with both signatures attached. A missing signature is a check at level warn. [decision SWEEP-SEC1-60] | `S-PET-025` |
| SEC-PET-R-023 | A claim closes as accepted (credit on the OMC account or recovery) or rejected (written off to loss, at level ask for a reason, with approval as an option). [decision SWEEP-SEC1-8] | Design decision: open claims must not sit unreviewed. |
| SEC-PET-R-024 | A sale on a nozzle fed by a tank marked as decanting, with no meter readings across the decantation, is a check at level warn; the received quantity is then marked provisional. [decision SWEEP-SEC1-61] | Design decision: the dips before and after must be comparable. |
| SEC-PET-R-025 | The system must import the OMC statement and match each line to an advance, invoice, claim, fleet card credit or charge; unmatched lines must be listed, not auto-posted. | Design decision: the OMC account is a control account. |
| SEC-PET-R-026 | Before an indent is placed the system must show the advance balance, any bank-backed limit and the value of the load at the current price. | `S-PET-048` |

### Credit, fleet and tenders

| Id | Requirement | Basis |
|---|---|---|
| SEC-PET-R-027 | A credit sale must check the customer's limit, overdue days and vehicle authorisation before the slip is accepted. A failed check is at level warn; the entity may raise it to ask for approval. [decision SWEEP-SEC1-62] | `S-PET-050` |
| SEC-PET-R-028 | Each credit slip must be a unique document with shift, nozzle, vehicle, litres and rate; a duplicate slip number within one slip book or series is refused. This stays because two documents cannot share one identity. Two pre-printed books that repeat numbers are recorded as two series. [decision SWEEP-SEC1-63] | Design decision: statements are built from slips. |
| SEC-PET-R-029 | A customer statement must total by vehicle and product and tie to the receivable balance. Statements must be produced on each customer's cycle and be shareable with the slips attached, and a reminder must check the balance again when it is sent. | `S-PET-050` |
| SEC-PET-R-030 | Card, UPI and fleet card amounts must post to separate clearing accounts and clear against a settlement or statement line. Clearing one by a manual entry is a check at level warn. A settlement or statement line that arrives later for an amount already cleared by hand is matched to that entry, so the amount is cleared once. [decision SWEEP-SEC1-64] | Design decision: same rule as the core feed contract. |
| SEC-PET-R-031 | Payment charges must be parameters by tender and date; a fee not yet in force must never be computed. [India] | `S-PET-043` `S-PET-044` |
| SEC-PET-R-032 | Cash receipts that would take one person's receipts to `cash.receipt.limit` (₹2,00,000) in a day, a transaction or an event are a check at level warn that shows what the law requires. [India] [decision SWEEP-SEC1-11] | `S-PET-045` |
| SEC-PET-R-033 | Cash expense entries above `cash.expense.limit` to one person in a day must be flagged as disallowable, with the higher goods-carriage limit applied only to such payees. [India] | `02-139` |
| SEC-PET-R-034 | Prepaid fuel and customer advances must be liabilities until fuel is dispensed. | Design decision: revenue follows delivery. |
| SEC-PET-R-060 | Cash from each closed shift must move to a safe or cash-in-hand account and from there to a deposit, and each deposit must be matched to its bank credit. Cash paid out for expenses or taken by the owner before deposit must be recorded as such. Cash held above a set amount or for more than a set number of days, and a deposit with no bank credit, are checks at level warn. | Design decision: the day's cash is large and passes through several hands |
| SEC-PET-R-061 | A daily summary per outlet must be available to the owner without opening the books: litres and value by product, tender totals, shortage by attendant, tank variation, credit given and collected, cash banked and the oil company balance. An agent may send it on a schedule. | `08-163`; Design decision: owners often run the outlet from a distance |

### Valuation and price changes

| Id | Requirement | Basis |
|---|---|---|
| SEC-PET-R-035 | Fuel must be valued at the lower of cost and net realisable value, by first-in-first-out or weighted average, set per entity. A change of method is allowed and posts a revaluation. [decision SWEEP-SEC1-51] | `04-052` `04-054` |
| SEC-PET-R-036 | On each price change the system must report stock held, old and new RSP and the effect, without posting a journal for a rise. | Design decision: unrealised gains are not booked. |
| SEC-PET-R-037 | When new net realisable value is below cost, the system must propose a write-down, posted at level ask for a reason when a user accepts it; approval by a second person is an option the entity may set. [decision SWEEP-SEC1-8] | `04-052` |

### GST and State VAT

| Id | Requirement | Basis |
|---|---|---|
| SEC-PET-R-038 | Fuel outside GST and goods under GST must use separate number series and document templates, even in one visit. [India] | Design decision: two tax laws govern them. |
| SEC-PET-R-039 | State VAT must come from `vat.rate` by State, product and date, supporting percentage, per-litre, minimum, surcharge and cess components; nothing may be hard-coded. [India] | `S-PET-018` |
| SEC-PET-R-040 | The State pack must declare the VAT model (tax-paid resale or output with credit), whether VAT applies to commission, and which returns are due. Where unknown, the system must ask and not assume; a sale made before the answer is recorded with tax marked undetermined and an exception. [India] [decision SWEEP-SEC1-54] | `S-PET-019` `S-PET-020` |
| SEC-PET-R-041 | Aggregate turnover for GST thresholds must include non-GST fuel sales across all registrations of the PAN. [India] | `S-PET-003` `S-PET-002` |
| SEC-PET-R-042 | Choosing the composition setting for an entity that sells any non-GST fuel is a check at level warn that shows the law does not allow the scheme. [India] [decision SWEEP-SEC1-5] | `S-PET-006` `S-PET-007` |
| SEC-PET-R-043 | Common input credit must be apportioned each month and trued up yearly, with excise and State VAT excluded from exempt and total turnover. Where excise is not separately known the working says so and is marked provisional with an exception; using it in a return is at level ask for a reason. [India] [decision SWEEP-SEC1-65] | `S-PET-008` |
| SEC-PET-R-044 | GSTR-1 and GSTR-3B must carry fuel as non-GST outward and inward supply and the reversal in its own row. [India] | `01-388` `01-197` `01-154` |
| SEC-PET-R-045 | The system must not generate or demand an e-way bill for petroleum products listed in the rule. [India] | `S-PET-009` |

### CNG and auto LPG

| Id | Requirement | Basis |
|---|---|---|
| SEC-PET-R-062 | Money or credit from the oil company other than for fuel must be classed on entry as a discount on purchases, payment for a named activity, or rent. The first reduces purchase cost with no output tax; the other two raise a tax invoice at the rate of the service code. An entry with no class is recorded, marked "tax undetermined" and listed as an exception. [India] | `S-LGS-091`, `S-MEM-042` |
| SEC-PET-R-046 | In agency mode, CNG collections must post to a payable to the gas company and only commission to income. | `S-PET-022` |
| SEC-PET-R-047 | CNG stock and quantity must be kept in kg by dispenser; litres and kg must never be added together. | Design decision: different units. |
| SEC-PET-R-048 | Auto LPG must be taxed under GST at `gst.rate` for its HSN and supply class. [India] | `S-PET-011` |

### Licences and controls

| Id | Requirement | Basis |
|---|---|---|
| SEC-PET-R-049 | The system must hold each licence and verification certificate with expiry and remind at configurable intervals, by default 90, 60 and 30 days. The expiry printed on the document always wins over a period worked out from `licence.validity` or `metrology.reverification`, which are dated parameters by instrument class. | `S-PET-037` `S-PET-039` `S-PET-038` `S-SCR-036` |
| SEC-PET-R-050 | A sale from a nozzle with lapsed verification is a check at level warn that shows the legal consequence. A sale from a nozzle with a tampered seal, or with a delivery test failed beyond the legal limit, is at level ask for a reason, because short delivery harms the customer, and the screen says so. In each case the sale is still counted from the totaliser, and an exception stays until an authorised user clears the nozzle. [India] [decision SWEEP-SEC1-53] | `S-PET-032` |
| SEC-PET-R-051 | Registers required by the guideline must print for any date range and be retained for at least the longer of the guideline period and the core retention period. [India] | `S-PET-033` |
| SEC-PET-R-052 | A supply restriction must be a dated parameter (per-vehicle litre cap, barred customer classes), off by default. When on, it is checked at slip entry at level warn, showing the order. [India] [decision SWEEP-SEC1-66] | `S-PET-041` `S-PET-042` |
| SEC-PET-R-053 | A purchase of MS or HSD from any party other than the principal OMC is a check at level warn that shows the guideline; the user may record the reason. [decision SWEEP-SEC1-52] | `S-PET-035` |
| SEC-PET-R-054 | Tax on purchase of goods must be computed only when the buyer turnover condition is met, on the excess over the threshold, leaving out VAT and excise shown separately when it is deducted at credit, and on the whole amount when it is deducted on an advance. An advance already taxed is not taxed again when the load is billed. [India] | `02-043` `S-PET-047` `S-LIT-002` `S-LIT-005` |

### Automation feed

| Id | Requirement | Basis |
|---|---|---|
| SEC-PET-R-055 | The forecourt feed must accept per transaction or per shift: source key, nozzle, litres, rate, amount, time and totaliser; resends must not duplicate. | `S-PET-034`; Design decision: same rules as [external sub-ledgers](/core/external-subledgers/). |
| SEC-PET-R-056 | Where automation and manual readings both exist, the system must compare them and post from the source declared for that outlet. | Design decision: one source per value stream. |
| SEC-PET-R-057 | A gap in the feed must be shown as a gap; litres must not be estimated. | Design decision: estimates would hide variation. |
| SEC-PET-R-058 | A tank gauge feed must be stored as a dip source with its own timestamp, apart from manual dips. | Design decision: the manual register is still required. |

### Agent skills

| Id | Requirement | Basis |
|---|---|---|
| SEC-PET-R-059 | An agent may draft shift explanations, statement matches and reversal workings, but must not approve a variation, override a limit or clear a nozzle exception. [decision SWEEP-SEC1-53] | Design decision: these carry money and legal responsibility. |

## Edge cases and scenarios

| No. | Situation | Treatment |
|---|---|---|
| 1 | Price changes at 6 AM while the night shift is open | Take readings at the change; price litres in two slabs. Without readings the shift can close with litres priced provisionally and an exception [decision SWEEP-SEC1-55] |
| 2 | Credit customer disputes a slip after the month is closed | Do not edit the slip. The litres were dispensed, so sales follow the meter and are not reduced. Post a dated credit adjustment: Dr Attendant shortage recoverable or loss, Cr customer, at level ask for a reason; approval is an option. Dr Sales of petrol is used only where the dispute is about the rate charged [decision SWEEP-SEC1-8] |
| 3 | Attendant fills 40 litres of diesel in a petrol vehicle | The meter sale stands. Record the drained fuel as contaminated stock outside saleable tanks and the compensation as expense: Dr loss, Cr cash or customer. |
| 4 | Customer drives off without paying | Sales as per meter. Dr Attendant shortage recoverable or loss, Cr the missing tender; do not reduce litres. |
| 5 | UPI succeeds on the customer's phone but never reaches the bank | Stays in UPI clearing and ages. After the dispute window, move to the customer or attendant with evidence. |
| 6 | Nozzle totaliser replaced mid-shift | Record old final and new initial readings; litres are the sum of both segments. |
| 7 | Decantation while the pump keeps selling | Ask for readings at start and end of decantation; received quantity is dip rise plus litres sold in between. Without them, warn and mark the quantity provisional [decision SWEEP-SEC1-61] |
| 8 | Tank dip is higher than book (gain) | Advise checking receipts and nozzle mapping first; posting before the check is warned: Dr Petrol stock, Cr Fuel handling and evaporation loss. Beyond the limit, raise the incident `S-PET-031` [decision SWEEP-SEC1-67] |
| 9 | Transporter wants to pay ₹2,50,000 cash for the month's diesel | Warn before the cash is taken; splitting over days does not help where it is one transaction or one event `S-PET-045` [decision SWEEP-SEC1-11] |
| 10 | Price falls ₹2 and cost is still below the new price | No journal; the price change report shows the lower margin. |
| 11 | OMC rejects the 60 litre shortage claim in J2 | Dr Fuel handling loss ₹5,640, Cr Shortage claims ₹5,640. |
| 12 | Lubricant and fuel billed to a registered transporter together | Two documents: a State VAT fuel bill and a GST invoice; e-invoice the latter if the threshold applies. |
| 13 | A nozzle fails its morning test by 60 ml per 5 litres | Record the test. The guideline stops sales from the nozzle until re-verification; the system asks for a reason on any sale recorded from it and advises taking it out of use. The limit is the legal one `S-PET-032` [decision SWEEP-SEC1-53] |
| 14 | Outlet sold only fuel until now and starts selling lubricants | Compute aggregate turnover including fuel; register before the first taxable supply if over the threshold `S-PET-003`. |
| 15 | A temporary order caps diesel per vehicle | Switch on the dated parameter; a second slip for the same vehicle that day above the cap is warned [decision SWEEP-SEC1-66] |
| 16 | An advance is paid and the load arrives in the next financial year | The advance stays an asset at year end; stock and purchase book on receipt. |
| 17 | CNG dispenser feed reports kg but the gas company's statement differs | Payable follows collections; the difference in quantity is listed for the gas company, not written to the dealer's stock in agency mode. |

## Not verified and open questions

- Whether a retail petroleum licence runs for three years or ten is not settled by an official text, so the expiry printed on the licence is used (needs live access).
- State VAT invoice fields, return forms, due dates and VAT on CNG are loaded for each State and shown as not loaded until then (State-specific).
- The licence period of an auto LPG dispensing station under the pressure vessel rules was not read in a current official text, so the printed expiry is used (needs live access).
- Whether a CNG dispenser falls in the 24-month class or the 12-month residual class is not stated, so the pack uses 12 months as a parameter (needs adviser).
- The June 2026 fuel supply order and its withdrawal were read only in secondary reports, which differ on its first day (needs live access).
- Whether and from when the deferred UPI fuel fee will apply is not announced, so the parameter stays off (needs live access).
- Loss norms specific to ethanol blends were not found, so the variation limit in `fuel.variation.limit` applies to every blend until the oil company gives a figure (needs user research).

## Verification

Checked on 27 December 2026: 43 statutory claims re-opened; 40 confirmed, 2 corrected, 1 unconfirmed.

- `S-PET-006`: the composition bar now reads goods or services (from 1 January 2021); the result for a fuel retailer is unchanged.
- `S-PET-021`: the 2023 biogas excise relief was replaced, not simply withdrawn, from 2 February 2026; CNG remains excisable.
- `S-PET-036` stays unconfirmed: the petroleum licence validity period (three or ten years) is open. The software uses the printed expiry, so no date depends on it. The dealer margin formula was found only on secondary pages, so margin is taken from invoices.

## Sources

Primary

- [CGST Act, 2017 (CBIC consolidated, to 30 September 2020)](https://cbic-gst.gov.in/pdf/CGST-Act-Updated-30092020.pdf)
- [CGST Rules, 2017 (CBIC consolidated, to 1 June 2021)](https://cbic-gst.gov.in/pdf/01062021-CGST-Rules-2017-Part-A-Rules.pdf)
- [Notification 9/2025-Central Tax (Rate), 17 September 2025 (gazette copy)](https://a2ztaxcorp.net/wp-content/uploads/2025/09/CBIC-N-No.-9-2025-Central-Tax-Rate.pdf)
- [PPAC VAT/Sales Tax/GST rates](https://ppac.gov.in/prices/vat-sales-tax-gst-rates)
- [Marketing Discipline Guidelines 2024 (public sector oil marketing companies)](https://iocl.com/uploads/Marketing_Discipline_Guideline_2024_24_10_2024.pdf)
- [Petroleum Rules, 2002 (PESO copy)](https://peso.gov.in/web/sites/default/files/2019-12/PR-2002-English-full.pdf)
- [Income-tax Act, 2025 as amended (hosted copy)](https://a2ztaxcorp.net/wp-content/uploads/2026/04/IT_Act_2025_with_index.pdf)

Product and supplier documentation

- [IndianOil price build-up of petrol at Delhi, 1 November 2026](https://iocl.com/admin/img/UploadedFiles/PriceBuildup/Files/English/33bb8af791c64c60be402e4b264acbc6.pdf)
- [FuelOps](https://www.fuelops.org/)
- [Innoventry petrol pump software](https://innoventrysoftware.com/petrol-pump-management-software)
- [PumpDesk](https://pumpdesk.in/)

Secondary

- [Notification 11/2017-Central Tax (Rate), ICAI compilation](https://d23z1tp9il9etb.cloudfront.net/download/gstlaw/NOTIFICATION%20NO.%2011_2017-CENTRAL%20TAX%20(RATE)1724408331.pdf)
- [ETV Bharat, 27 March 2026](https://www.etvbharat.com/en/bharat/breaking-india-government-cuts-excise-duty-on-petrol-diesel-by-rs-10-amid-west-asia-war-enn26032700945)
- [Governance Now, 12 June 2017](https://www.governancenow.com/news/psu/nationwide-daily-revision-of-petrol-diesel-prices-from-june-16)
- [DriveSpark, 19 May 2026](https://www.drivespark.com/four-wheelers/2026/petrol-diesel-price-hiked-by-90-paise-second-hike-in-4-days-085149.html)
- [TeamLease RegTech note on Maharashtra VAT (Third Amendment) Rules, 2020](https://teamleaseregtech.com/updates/article/11423/maharashtra-value-added-tax-third-amendment-rules-2020/)
- [JurisHour on Notification 02/2026-Central Excise](https://www.jurishour.in/notification/extends-excise-duty-concession-new-entry-cng-cbg-blends/)
- [TaxGuru on Finance Act, 2020 sections in force from 1 January 2021](https://taxguru.in/goods-and-service-tax/gst-govt-notifies-9-sections-finance-act2020-wef-01-01-2021.html)
- [Bar and Bench, 21 July 2026](https://www.barandbench.com/news/litigation/bpcl-hpcl-must-pay-service-tax-on-commission-from-cng-sales-supreme-court)
- [The Gas Cylinders Rules, 2016 (Indian Kanoon copy)](https://indiankanoon.org/doc/195739662/)
- [CliniExperts note on LM (General) Seventh Amendment Rules, 2025](https://cliniexperts.com/regulatory-update/lm-general-7th-amendment-rules-2025/)
- [TeamLease RegTech note on the GATC Amendment Rules, 2026](https://www.teamleaseregtech.com/updates/article/55758/legal-metrology-government-approved-test-centre-amendment-rules-2026/)
- [EnergyWatch, 12 June 2026](https://www.energywatch.in/oil-and-gas/centre-bans-bulk-diesel-buyers-from-retail-pumps-caps-daily-sales-at-200-litres)
- [The Tribune, 30 June 2026](https://www.tribuneindia.com/news/top-headlines/centre-lifts-curbs-on-fuel-sale-from-july-1/)
- [Punekar News, 19 September 2026](https://www.punekarnews.in/upi-fuel-payments-above-rs-2000-to-attract-flat-rs-5-mdr-for-petrol-pumps-npci/)
- [Elets BFSI, 22 December 2026](https://bfsi.eletsonline.com/upi-mdr-framework-deferred-centre/)
- [TaxCorner summary of CBDT Circular 20/2021](https://www.taxcorner.co.in/2021/11/cbdt-clarification-on-tds-tcs-section-194-o-194q-206c-1h.html)
- [Diligentia, 18 March 2026](https://diligentia.net.in/india-fuel-retailers-seek-advance-payments-from-dealers-as-global-price-surges/)
