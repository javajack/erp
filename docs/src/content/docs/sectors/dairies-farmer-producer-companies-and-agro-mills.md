---
title: "Dairies, farmer producer companies and agro-processing mills"
description: "Sector pack for milk collection centres and small dairies, farmer producer companies and co-operatives, and rice, flour, dal and oil mills."
sidebar:
  order: 35
---

[pack] SEC-DFP requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. See [operation owners](#what-the-pack-contains) for [module: trade], [module: inventory], [module: manufacturing]. Apply the [layer map](/product/layer-map/) across channels.

This page specifies the sector pack for the first stage of farm produce: collecting it, pooling it and processing it. A sector pack is configuration on the shared finance core: it never changes the kernel. The law is stated as on 27 December 2026. Statutory numbers are rule-pack parameters; the values shown are the current ones with their claim ids. Trading in produce as a commission agent is covered by the [agriculture and commodity trade pack](/sectors/agri-and-commodity-trade/).

Terms used on this page:

| Term | Meaning |
|---|---|
| Pourer or member | A farmer who brings milk or produce to the society or company |
| Fat and SNF | Butterfat and solids-not-fat, the two measured parts of milk that decide its price |
| Rate chart | The table that gives a price for each fat and SNF reading |
| Payment cycle | The days of collection paid together |
| Union | The federal co-operative or dairy that buys from village societies |
| Producer company (FPC) | A company of producers under Chapter XXIA of the Companies Act, 2013 |
| Patronage | A member's use of the company's services `S-DFP-007`, `S-DFP-009` |
| Out-turn ratio | Rice obtained as a percentage of paddy milled |
| Custom milling | Milling paddy owned by a government agency for a charge |
| NWR or e-NWR | A negotiable warehouse receipt, on paper or electronic |

## Who this covers

The sizes and staffing below are common practice, not sourced. They are design assumptions for templates.

| Sub-type | Typical structure | Who keeps the books | Accountant visits | What is different |
|---|---|---|---|---|
| Village milk collection centre or society | One point, two shifts a day | Secretary or tester | Monthly | Many small payables, deductions, cash |
| Small private dairy | Collection routes, chiller, packing | In-house accountant | Weekly to monthly | Own brand, mixed GST, spoilage |
| Farmer producer company | Members, collection or input points | Chief executive and accountant | Monthly | Share capital, patronage, internal audit |
| Co-operative society | Elected committee | Secretary | Monthly | Year-end bonus, tax deduction |
| Rice mill | One or more units | Accountant | Weekly | Own and government paddy kept apart |
| Flour or dal mill | One unit, job work and own sales | Owner or accountant | Monthly | Packed and loose goods taxed differently |
| Oil mill | Crushing unit | Accountant | Monthly | Oil and cake yields |

## How money moves

~~~mermaid
flowchart TD
  C["Collection or arrival at gate"] --> T["Weigh and test"]
  T --> R["Price from rate chart or market"]
  R --> P["Payable to farmer"]
  P --> D["Deductions for feed, advance, shares"]
  D --> B["Pay by bank each cycle"]
  R --> S["Stock, chilling or storage"]
  S --> M["Process into products and by-products"]
  M --> O["Sell or deliver to agency"]
  O --> Y["Month and year end: losses, stock, bonus, returns"]
~~~

| Finance event | Source document | How often | Who does it |
|---|---|---|---|
| Milk received and tested | Collection slip `S-DFP-003` | Twice a day | Tester |
| Farmer payment | Cycle statement, bank advice | Daily, weekly or ten-daily `S-DFP-001` | Secretary |
| Input supplied to member | Issue slip or bill | As needed | Store keeper |
| Dispatch to union or chiller | Dispatch note with quantity and fat | Each shift | Secretary |
| Union payment | Bank advice `S-DFP-002` | Weekly or ten-daily | Union |
| Paddy, wheat, pulses or seed arrival | Gate pass, weighment, market form | Daily in season | Mill |
| Custom milled delivery | Acceptance note and weight memo | Per lot | Mill and agency |
| Pledge loan drawn and repaid | Warehouse receipt, loan statement | Seasonal | Accountant |
| Patronage bonus and limited return | Board and general meeting resolutions | Yearly | Company |

## Masters and documents

### Masters

| Master | Fields beyond the core | Why |
|---|---|---|
| Member or farmer | Code, village, society, bank account, PAN if any, shares held, nominee, active-member status, cultivator or producer declaration | Payment, cash exception, shares `S-DFP-011`, `S-DFP-021` |
| Milk rate chart | Milk type, fat and SNF rates or grid, effective date and shift | Pricing `S-DFP-002` |
| Collection point and route | Chiller, vehicle, distance, loss tolerance | Loss control |
| Item | Unit, HSN, pre-packaged and labelled flag, net quantity, brand, by-product flag | GST `S-DFP-028` |
| Stock lot | Owner (own, agency, job-work customer), season, grade, moisture, warehouse receipt number | Custody and pledge |
| Milling recipe | Input, expected outputs and yields, tolerance | Yield variance |
| Government contract | Agency, season, out-turn ratio, charge, security, delivery schedule | Custom milling `S-DFP-037`, `S-DFP-040` |
| Licences | FSSAI registration or licence, market licence, warehouse registration | Printing and tasks |

### Documents

| Document | Direction | Must show | Basis |
|---|---|---|---|
| Milk collection slip | Issued | Date, shift, milk type, member number, weight, fat, rate, amount | `S-DFP-003` |
| Payment cycle statement | Issued | Collections, deductions, net paid, balance | `S-DFP-001` |
| Member pass book | Issued and kept | Entries of supply and payment | `S-DFP-001` |
| Purchase note or payment voucher | Issued | Supplier, quantity, rate, amount; tax fields where reverse charge applies | `S-DFP-053` |
| Bill of supply | Issued | Exempt milk, loose grain and exempt feed | `01-065`, `01-066` |
| Tax invoice | Issued | Packed goods and job work, with tax | `S-DFP-024`, `S-DFP-027`, `S-DFP-032` |
| Agency acceptance note and weight memo | Received | Lot, quantity, quality | Common practice, not sourced |
| Warehouse receipt | Received | Goods, depositor, negotiability | `S-DFP-049`, `S-DFP-050` |
| Share certificate | Issued | Member, shares, value | `S-DFP-010` |

## Accounting treatment

### Chart-of-accounts overlay

| Account | Core group | Use |
|---|---|---|
| Member milk and produce payable (control) | Current liability | One balance per member |
| Withheld price payable | Current liability | Price held back `S-DFP-007` |
| Patronage bonus payable; limited return payable | Current liability | Declared amounts |
| Member advances and input receivable | Current asset | Recoveries from cycles |
| Share capital of members | Equity | Equity shares only `S-DFP-010` |
| General reserve | Equity | Required each year `S-DFP-013` |
| Market fee and cess payable | Current liability | By market committee |
| Commission payable | Current liability | Arhtiya and society agents |
| Milk, grain, seed; finished goods; by-products | Inventory | Separate item groups |
| Agency stock held in custody (memo quantity) | Off the value books | Not the mill's asset |
| Agency security and levy deposit | Asset | Custom milling `S-DFP-042` |
| Transit and chilling loss; driage and moisture loss | Expense | Normal and abnormal apart |
| Pledge loan against receipts | Liability | Seasonal working capital |
| Milling charges; job work income | Income | Split by GST treatment |
| By-product recovered or sold | Income or cost reduction | Method chosen per entity |

### Valuation, timing and dimensions

- Milk is booked when accepted at the collection point, at the rate chart in force for that shift. Common practice, not sourced.
- A producer company may pay an initial value and settle the withheld price later `S-DFP-007`. The withheld part is a liability from the start when the Board has fixed it as part of the price.
- Joint products and by-products: the default is to carry by-products at net realisable value and give the rest of the batch cost to the main product. Relative sales value is the other method offered. Design decision: it must be chosen once and applied consistently.
- Agency paddy and job-work goods are quantity records only. They are never the mill's stock value.
- Normal driage and chilling loss are absorbed into product cost; loss above tolerance is expensed. Common practice, not sourced.
- Dimensions: collection point, route, shift, season, product, lot owner.

### Worked entries

Rates, quantities and prices are illustrations.

**1. Ten-day milk purchase: 1,000 kg with 40 kg fat at ₹350 and 85 kg SNF at ₹230**

| Account | Debit | Credit |
|---|---|---|
| Milk purchase or stock | ₹33,550 | |
| Member milk payable | | ₹33,550 |

**2. Exempt cattle feed issued to members** `S-DFP-031`

| Account | Debit | Credit |
|---|---|---|
| Member input receivable | ₹4,500 | |
| Cattle feed sales, exempt | | ₹4,500 |

**3. Cycle payment with feed, advance and share recovery**

| Account | Debit | Credit |
|---|---|---|
| Member milk payable | ₹33,550 | |
| Member input receivable | | ₹4,500 |
| Member advance | | ₹2,000 |
| Share application money | | ₹500 |
| Bank | | ₹26,550 |

**4. Chilling and transport shortage above tolerance, 10 kg at average cost**

| Account | Debit | Credit |
|---|---|---|
| Abnormal transit and chilling loss | ₹335.50 | |
| Milk stock | | ₹335.50 |

**5. Packed ghee sold within the State, taxable value ₹10,000 at 5%** `S-DFP-024`

| Account | Debit | Credit |
|---|---|---|
| Customer | ₹10,500 | |
| Ghee sales | | ₹10,000 |
| Output CGST | | ₹250 |
| Output SGST | | ₹250 |

**6. Producer company purchase of ₹10,00,000 with ₹1,00,000 withheld** `S-DFP-007`

| Account | Debit | Credit |
|---|---|---|
| Produce purchase | ₹10,00,000 | |
| Member produce payable | | ₹9,00,000 |
| Withheld price payable | | ₹1,00,000 |

**7. Patronage bonus of ₹80,000 declared, ₹50,000 paid in cash and ₹30,000 allotted as shares** `S-DFP-009`

| Account | Debit | Credit |
|---|---|---|
| Surplus appropriated | ₹80,000 | |
| Patronage bonus payable | | ₹80,000 |
| Patronage bonus payable | ₹80,000 | |
| Bank | | ₹50,000 |
| Share capital of members | | ₹30,000 |

**8. Mill buys 100 quintals of paddy through a market: price ₹2,40,000, market charges illustrative ₹14,400, commission ₹5,061**

| Account | Debit | Credit |
|---|---|---|
| Paddy stock | ₹2,59,461 | |
| Farmer payable | | ₹2,40,000 |
| Market fee and cess payable | | ₹14,400 |
| Commission payable | | ₹5,061 |

**9. That paddy milled with conversion cost ₹8,000; by-products at net realisable value**

| Account | Debit | Credit |
|---|---|---|
| Rice stock | ₹2,43,461 | |
| Broken rice stock | ₹10,000 | |
| Rice bran stock | ₹12,000 | |
| Husk stock | ₹2,000 | |
| Paddy stock | | ₹2,59,461 |
| Conversion cost applied | | ₹8,000 |

**10. Custom milling charge of ₹12,600 inclusive of 5% tax** `S-DFP-032`, `S-DFP-039`

| Account | Debit | Credit |
|---|---|---|
| Agency receivable | ₹12,600 | |
| Milling charges | | ₹12,000 |
| Output CGST | | ₹300 |
| Output SGST | | ₹300 |

**11. Pledge loan of ₹7,00,000 against a warehouse receipt, a month's interest ₹7,000, then repaid**

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹7,00,000 | |
| Pledge loan | | ₹7,00,000 |
| Interest expense | ₹7,000 | |
| Interest payable | | ₹7,000 |
| Pledge loan | ₹7,00,000 | |
| Interest payable | ₹7,000 | |
| Bank | | ₹7,07,000 |

**12. Society withdraws ₹10,00,000 in cash after crossing its limit; the bank deducts 2%** `S-DFP-019`

| Account | Debit | Credit |
|---|---|---|
| Cash | ₹9,80,000 | |
| Tax deducted receivable | ₹20,000 | |
| Bank | | ₹10,00,000 |

**13. Mill's purchases from one resident supplier reach ₹80,00,000; 0.1% on the ₹30,00,000 above the threshold** `S-DFP-020`

| Account | Debit | Credit |
|---|---|---|
| Supplier payable | ₹3,000 | |
| Tax deducted payable | | ₹3,000 |

**14. Limited return of ₹3,00,000 declared; ₹2,50,000 to individuals, none above ₹10,000 and all by bank, and ₹50,000 to a producer institution with 10% deducted** `S-DFP-008`, `02-041`

| Account | Debit | Credit |
|---|---|---|
| Surplus appropriated | ₹3,00,000 | |
| Limited return payable | | ₹3,00,000 |
| Limited return payable | ₹3,00,000 | |
| Bank | | ₹2,95,000 |
| Tax deducted payable | | ₹5,000 |

## GST

### Rates as parameters

| Goods or service | Position on 27 Dec 2026 | Basis |
|---|---|---|
| Fresh, pasteurised and UHT milk; paneer and chena; loose curd, lassi, buttermilk | Exempt | `S-DFP-023` |
| Pre-packed curd, lassi, buttermilk; yoghurt, cream; condensed milk and powder; butter, ghee; cheese | 5% | `S-DFP-024` |
| Ice cream, sweetmeats, milk beverages | 5% | `S-DFP-025` |
| Loose wheat, rice, other cereals, flours, pulses | Exempt | `S-DFP-026` |
| The same pre-packaged and labelled | 5% | `S-DFP-027` |
| Edible vegetable oils | 5% | `S-DFP-029` |
| Rice bran, other bran, listed oil cakes | 5% | `S-DFP-030` |
| Cattle and poultry feed, wheat bran, de-oiled cake (not rice bran), de-oiled rice bran, cottonseed cake, pulse husk | Exempt | `S-DFP-031` |
| Job work on food products that belong to a registered person | 5% | `S-DFP-032`, `S-LGS-032` |
| Milling, grinding or other processing of goods that belong to an unregistered person, such as a household's wheat | 18%, because it is not job work as the Act defines it | `S-LGS-033` |

All rates come from `gst.rate` by HSN and date. Pre-packaged and labelled means a retail pack of not more than 25 kg or 25 litre that needs legal metrology declarations `S-DFP-028`, so the same rice can be exempt in one bag size and taxable in another.

### Services and special cases

- Services of a market committee or a commission agent for agricultural produce, and loading, packing and storage of it, are exempt `S-DFP-035`. Produce processed so that its essential character changes, such as paddy milled into rice, is no longer agricultural produce for this entry.
- Milling paddy into rice on job work is taxed on the processing charge `S-DFP-033`. The 5% rate needs a registered owner of the paddy; for an unregistered owner the charge takes the 18% rate for processing another person's goods `S-LGS-033`. Milling for a State government's public distribution is exempt only where goods are at most 25% of the value; otherwise 5%, including where the recipient is registered only to deduct tax `S-DFP-034`.
- A government agency that deducts GST tax at source is handled by the core: see `01-182`, `01-268`.
- A supplier of only exempt goods, and an agriculturist for produce from cultivation, are relieved of registration `01-408`. A mill or dairy that also sells taxable goods tests its aggregate turnover, exempt sales included, against `gst.registration_threshold`: ₹40 lakh for a supplier of goods only, with exclusions that include ice cream makers and listed States `S-DFP-057`.
- Reverse charge self-invoices from unregistered suppliers must be reported for e-invoicing from 1 January 2027 where aggregate turnover in any year from 2017-18 is above ₹5 crore `S-DFP-036`.
- By-products the miller keeps: whether their value is added to the milling charge is unsettled. One High Court held that broken rice, bran and husk kept under a State agency contract were compensation for a yield shortfall, not consideration `S-DFP-059`; where a contract makes them part of the miller's reward, an adviser may read them as consideration other than money. `gst.milling_byproduct_value` on the contract decides, and journal 10 leaves them out.
- E-way bills: loose milk, grain and other nil rated goods need none, except de-oiled cake; packed goods taxed at 5% follow the ordinary rule `S-DFP-060`.
- Input credit: a unit with exempt milk or loose grain and taxable goods must apportion common credit and reverse the exempt share `S-DFP-058`. The tax engine applies `gst.itc_reversal`.
- GSTR-1 and GSTR-3B: exempt supplies are reported apart from taxable supplies. Common practice, not sourced.

## Income tax and other levies

| Topic | Position | Basis |
|---|---|---|
| Primary co-operative supplying members' milk, oilseeds, feed, fruit or vegetables to a federation, government or government company | Whole of those profits deducted, unless a concessional rate is opted | `S-DFP-017`, `S-DFP-055` |
| Co-operative marketing members' produce or processing it without power | Whole of those profits deducted, unless a concessional rate is opted | `S-DFP-018`, `S-DFP-055` |
| Co-operative opting for the concessional rate | No deduction under section 149, apart from a limited dividend deduction | `S-DFP-055` |
| Producer company | The old section 80PA deduction has ended and has no counterpart in the 2025 Act; tax as a company | `S-DFP-016` |
| Cash to a cultivator, grower or producer for farm, dairy or similar produce | Not disallowed above ₹10,000 a day | `S-DFP-021` |
| Receipts of ₹2,00,000 or more from a person in a day, a transaction or an event | Prohibited except by account payee cheque or draft, bank electronic clearing or a prescribed electronic mode; this binds a farmer paid in cash too | `S-DFP-022` |
| Cash withdrawals from a bank, co-operative bank or post office | 2% once the year's total is above ₹3 crore for a co-operative society, ₹1 crore for others. The 2025 Act speaks of the entire amount and the department's older guidance of the excess, so which applies is unsettled; the bank deducts and the books follow its certificate | `S-DFP-019`, `S-LIT-009`, `S-LIT-010` |
| Purchase of goods by a buyer above ₹10 crore turnover | 0.1% on the sum above ₹50 lakh from one resident seller, unless another deduction or collection provision applies. The text has no exemption for farm produce. A circular under the old Act leaves out a seller who is exempt as a whole person, not one with only part of the income exempt | `S-DFP-020`, `S-DFP-065` |
| Limited return paid by a producer company | A dividend of a domestic company: 10% is deducted, except for an individual paid other than in cash whose total for the year is not above ₹10,000 | `S-DFP-008`, `02-041` |
| Interest paid to members | No deduction by a co-operative society that is not a co-operative bank. A producer company is a company, so the ordinary row applies above ₹10,000 a year | `S-DFP-063`, `02-037` |
| Company or mill that also grows its raw material | The market value of its own produce is deducted from business income, and cultivation costs are not deducted again | `S-DFP-061` |
| Contract work such as transport | Under section 393 (old 194C) | `02-038` |

The co-operative deduction is a tax computation, not a posting rule. It applies to the listed societies only, not to a producer company that is a company.

### State levies

Market fee, rural development fee and commission vary by State and commodity `S-DFP-045`. Punjab's custom milling policy counts them in the agency's paddy cost `S-DFP-044`. The arhtiya commission on procurement was revised from the 2026-27 rabi season to ₹50.61 a quintal for paddy and ₹50.75 for wheat in Punjab and Haryana; this is from a news report and should be confirmed `S-DFP-046`. All are parameters with State, market, commodity and date.

## Licences, registers and regulators

| Item | What the software does | Basis |
|---|---|---|
| FSSAI registration or licence | Stores number; tests turnover: up to ₹1.5 crore registration, to ₹50 crore State, above that Central. Validity is perpetual, subject to inspection. A yearly fee is still due, and guides report that the licence is treated as suspended while it is unpaid | `S-DFP-047`, `S-DFP-056`, `S-DFP-062` |
| Milk producers outside co-operatives and milk vendors | Flag that registration is expected | `S-DFP-048` |
| Producer company books and internal audit | Sales, purchases, material and labour use; internal audit by a chartered accountant | `S-DFP-012` |
| Reserve, donations, member loans | Reserve each year; donations by special resolution, capped at 3% of last year's net profit, none political; loan tenors | `S-DFP-013`, `S-DFP-014`, `S-DFP-015` |
| Multi-State co-operative society | Yearly transfers: at least 25% of net profit to reserve, at least 10% to a reserve for unforeseen losses, 1% to the education fund. State societies follow their State law | `S-DFP-064` |
| Custom milling stock | Online stock registers, separate stacks, physical verification | `S-DFP-041` |
| Custom milling money | Security, levy deposit, 12% interest on undelivered paddy value from 1 November 2026, settlement within 15 days of full delivery, else possible 3% penal interest | `S-DFP-038`, `S-DFP-042` |
| Warehouse receipts | Only a registered warehouse issues negotiable receipts; endorsement passes the goods | `S-DFP-049`, `S-DFP-050` |
| Market committee forms | Punjab millers file the L-form online under the State market law | `S-DFP-054` |

Universal supply of fortified rice under the central scheme was temporarily discontinued on 27 February 2026, and later instructions bind millers `S-DFP-043`.

## Branches, chains and franchises

Collection centres, chillers and units of one company or society are branches of one entity: one book, with cost centres per point and shift. A village society selling to a union is a separate entity; the union sees a supplier and the society sees a customer. A producer company buying from members is not their agent unless the contract says so. Franchise or leased mills are separate entities or cost centres according to who bears the stock risk. See [multi-entity patterns](/multi-entity/patterns/).

## Reports owners and accountants expect

| Report | Question it answers | How often |
|---|---|---|
| Shift collection summary | How much milk, at what fat and SNF? | Each shift |
| Member cycle statement and bank file | Who is paid what? | Each cycle |
| Fat and SNF balance | Bought against dispatched against accepted | Daily |
| Loss by route and chiller | Where is milk lost? | Weekly |
| Recoveries pending | Which feed and advances are not yet recovered? | Each cycle |
| Margin per litre or per quintal | Is processing profitable? | Monthly |
| Yield and out-turn | Actual against norm by lot | Per lot |
| Agency account | Paddy received, rice delivered, due, security, charges | Weekly in season |
| Pledged stock and drawing power | What can still be borrowed? | Weekly |
| Patronage register | Each member's supply for bonus and active status | Yearly |
| Market fee statement | Fee by market and commodity | Monthly |

## Pain points and tools in use today

A procurement manual describes collection slips and fat testing recorded in registers each shift `S-DFP-003`, `S-DFP-004`. Societies also supply feed and veterinary inputs to members `S-DFP-006` and pay a year-end dividend and bonus `S-DFP-005`. Common practice, not sourced: small centres use a milk analyser with a slip printer and a spreadsheet for deductions, and mills keep agency and own stock in separate notebooks. A competitor comparison is a later exercise.

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| Member sub-ledger and cycle payment | [core] · sector configuration | Field definitions, account bindings | Day one |
| Fat and SNF rate chart pricing | [core] [module: trade] · sector configuration | rule-pack parameter, account bindings | Day one |
| Analyser and weighbridge feed | [core] · sector configuration | File map | Next |
| Deductions and recoveries | [core] · sector configuration | Account bindings, report | Day one |
| Packed or loose tax test | [core] · India statutory pack, sector configuration | rule-pack parameter | Day one |
| Milling batch with by-products | [module: manufacturing] · sector configuration | Account bindings, report | Day one |
| Third-party stock in custody | [module: inventory] | register | Day one |
| Custom milling contract account | [core] · sector configuration | register, report | Next |
| Share, patronage and reserve registers | [core] · sector configuration | register, document template | Next |
| Market fee and commission | [core] · State content, sector configuration | rule-pack parameter, report | Next |
| Pledge loan and drawing power | [core] · sector configuration | report | Next |
| Season-end close agent | [core] | Job template | Later |

## Requirements

"Must" marks a requirement. Parameters live in [rule packs](/adaptability/rule-packs/). Each check has a level; the default is warn unless stated, and the entity may raise it. A check that protects a farmer's money is at level ask for a reason. When a user, API caller or agent goes on past a check, the override is recorded and shown on the exception list, under the [flexibility principle](/product/flexibility-principle/).

### Collection and pricing

| Id | Requirement | Basis |
|---|---|---|
| SEC-DFP-R-001 | Each collection must record member, date, shift, milk type, weight or volume with unit, fat, SNF or lactometer reading, rate and amount. | `S-DFP-003`, `S-DFP-004` |
| SEC-DFP-R-002 | The amount must be kg fat times fat rate plus kg SNF times SNF rate, or the grid value of the chart; unrounded values are held and the line rounds to paise, the cycle total to the entity's rounding rule. | `S-DFP-052`, `S-DFP-002` |
| SEC-DFP-R-003 | Rate charts must be effective-dated by date and shift; a change never reprices posted collections without an explicit repricing entry. | Design decision: posted history is corrected by new entries |
| SEC-DFP-R-004 | A missing rate, SNF reading or member must not stop collection: the quantity is recorded, priced at a provisional rate and raised as an exception. | Design decision: rule F6 |
| SEC-DFP-R-005 | A manual override of an analyser reading must keep both values and is a check at level ask for a reason. | `S-DFP-004` |
| SEC-DFP-R-006 | A retest must be a linked correction with both results visible to the member. | `S-DFP-004` |
| SEC-DFP-R-007 | A session file from an analyser must post once; a re-sent file must not create a second collection. | Design decision: an event is counted once |
| SEC-DFP-R-008 | Litre to kilogram conversion must use a stated density parameter and show it on the slip. | Design decision: one basis for quantity |

### Farmer payments and deductions

| Id | Requirement | Basis |
|---|---|---|
| SEC-DFP-R-009 | Payment cycles of one, seven, ten or any number of days must be configurable per point. | `S-DFP-001` |
| SEC-DFP-R-010 | The cycle statement must list every collection, deduction, opening and closing balance, and be given to the member. | `S-DFP-001` |
| SEC-DFP-R-011 | A deduction above the cycle earnings must carry forward, not create a negative payment. Each recovery links to the advance or issue it clears and is counted once; an amount beyond the open balance is held as the member's credit, not applied again. | Design decision: protects the member |
| SEC-DFP-R-012 | A deduction with no member authority or agreement on file is a check at level ask for a reason. | Design decision: protects farmer money (rule F10) |
| SEC-DFP-R-013 | A payment not made by the cycle's due date must show as overdue with age. | `S-DFP-001` |
| SEC-DFP-R-014 | A change of a member's bank account needs a second person's approval. | Design decision: separation of duties stays firm |
| SEC-DFP-R-015 | A payment to a person in a day above `expense.cash_limit` outside specified banking or online modes must record the produce basis for the exception where the payee is the producer; otherwise it is a check at level warn that states the expense is disallowed. A cash payment reaching `cash.receipt_limit` is a check at level ask for a reason stating that the payee may not receive it. [India] | `S-DFP-021`, `S-DFP-022` |
| SEC-DFP-R-016 | A receipt by cash or other mode outside `cash.receipt_modes` reaching `cash.receipt_limit` (₹2,00,000) from a person in a day, a transaction or an event is a check at level ask for a reason that states the prohibition. [India] | `S-DFP-022` |

### Losses and stock

| Id | Requirement | Basis |
|---|---|---|
| SEC-DFP-R-017 | Each dispatch must record quantity and fat at source and at receipt, with the difference in quantity, fat and SNF. The union's or buyer's payment advice must be matched dispatch by dispatch: the quantity, fat, SNF and rate it accepted against what was sent, and each deduction by type (inputs supplied, quality cut, fund contribution, other). A dispatch with no advice after the buyer's cycle, and an advice line with no dispatch, are exceptions. | `S-DFP-004` |
| SEC-DFP-R-018 | Loss within `dairy.loss_tolerance` goes to cost; above it, to a loss account with a reason. | Design decision: exposes leakage |
| SEC-DFP-R-019 | Rejected or sour milk must be recorded with stage and who bears it; before acceptance it creates no payable. | Design decision: event follows acceptance |
| SEC-DFP-R-020 | Stock of different owners must be separate quantities; agency and job-work stock carry no value in the mill's books. | `S-DFP-041` |
| SEC-DFP-R-021 | Each milling batch must compare actual yield of every output with the recipe norm and show the variance. | `S-DFP-037`, `S-DFP-038` |
| SEC-DFP-R-022 | The by-product method must be set per entity and applied to the whole financial year; a change is a check at level ask for approval. | Design decision: comparable results |

### Custom milling

| Id | Requirement | Basis |
|---|---|---|
| SEC-DFP-R-052 | A dairy that sells packed milk and products on routes must settle each route each day: quantity loaded by item, quantity sold on cash and on credit by retailer, returns and leaked packs against the allowance in `dairy.route_leak_allowance`, cash and digital money handed in, and crates out and back. Returned or leaked quantity above the allowance, and cash short of sales, post to a route difference account in the salesman's name, are a check at level warn and appear on the owner's daily exception list [decision OPUS-12]. From 28 December 2026 this replaces the default level ask for a reason. A route not settled by the next day's loading is an exception. | Design decision: a small dairy's daily cash and spoilage loss sits on the routes; common practice, not sourced |
| SEC-DFP-R-023 | A contract must hold season, agency, out-turn ratio by rice type, charge, securities and delivery schedule as parameters. [India] | `S-DFP-037`, `S-DFP-039`, `S-DFP-040`, `S-DFP-042` |
| SEC-DFP-R-024 | The system must show rice due against paddy received and the schedule, and warn before a date is missed. The agency account must also show what the agency owes the mill by type (milling charge, transport, bags and packing, other claims) with the bill, its date and its age, and match each agency payment advice to those bills with every deduction typed. A deduction is held as a claim until accepted or written off with a reason. [India] | `S-DFP-037`, `S-DFP-040` |
| SEC-DFP-R-025 | Delivery below the minimum out-turn must raise a check at level warn showing the shortfall quantity. [India] | `S-DFP-037` |
| SEC-DFP-R-026 | Milling charges stated as tax inclusive must back out tax so that the total equals the agreed charge. [India] | `S-DFP-039` |
| SEC-DFP-R-027 | Security and levy deposits must be assets with their release conditions, and interest on default must be computed from `milling.default_interest`, its start date and any `milling.penal_interest`. [India] | `S-DFP-042` |
| SEC-DFP-R-028 | Use of agency stock for another delivery or sale must raise a check at level ask for a reason. [India] | `S-DFP-041` |
| SEC-DFP-R-029 | By-products retained must enter stock at the chosen valuation and the output must be traceable to the contract. [India] | `S-DFP-038` |

### Tax and levies

| Id | Requirement | Basis |
|---|---|---|
| SEC-DFP-R-030 | The tax class of packed food must come from HSN, pre-packaged flag and net quantity on the date, per line. [India] | `S-DFP-023`, `S-DFP-026`, `S-DFP-027`, `S-DFP-028` |
| SEC-DFP-R-031 | A missing pack quantity or flag must not stop billing: the line takes the taxable class as provisional and raises an exception. [India] | Design decision: rule F6 |
| SEC-DFP-R-032 | Exempt and taxable supplies must be separable for credit reversal. [India] | `S-DFP-031` |
| SEC-DFP-R-033 | Milling for public distribution must compute the goods share against `gst.composite_goods_share` (25%) and record it. [India] | `S-DFP-034` |
| SEC-DFP-R-034 | Market fee, cess and commission must be computed from State, market, commodity and date parameters, with a register for return. [India] | `S-DFP-044`, `S-DFP-045` |
| SEC-DFP-R-035 | Tax on purchases above `tds.purchase_threshold` must be computed per seller on the excess, for a buyer above the turnover test, not where another deduction or collection provision applies, and once on each rupee: an amount deducted on an advance is not deducted again when billed. The limit is counted per seller. By default a purchase through a commission agent counts against the agent, and the user may name the farmer as seller with a reason. A farmer is counted like any other seller unless the user marks the seller as exempt as a whole person, with a declaration on file and a reason; farm income alone being exempt is shown as a point for the adviser. [India] | `S-DFP-020`, `S-DFP-065`, `S-LIT-005` |
| SEC-DFP-R-036 | Cash withdrawals must be totalled per year against `tds.cash_withdrawal_threshold`; the bank's deduction is recorded as received, never assumed. An estimate shows two figures, on the whole amount and on the excess over the limit, both marked unsettled. [India] | `S-DFP-019`, `S-LIT-009`, `S-LIT-010` |
| SEC-DFP-R-053 | The rate on a milling or processing charge must come from the registration of the owner of the goods on the date: a registered owner takes the job-work rate, an unregistered owner the rate for processing another person's goods. An agency registered only to deduct tax counts as registered. A line at 5% for an unregistered owner is a check at level warn. [India] | `S-LGS-032`, `S-LGS-033`, `S-LGS-034` |
| SEC-DFP-R-054 | A milling contract must record why the miller keeps the by-products: as part of the reward, as compensation for a yield shortfall, or not stated. `gst.milling_byproduct_value` adds their open market value to the taxable value by default only for the first; for the other two the value is recorded and shown at level inform. The user may change the setting with a reason, and the page states that the point is unsettled. [India] | `S-DFP-059` |
| SEC-DFP-R-037 | Self-invoices for reverse charge purchases must be sent for e-invoicing where the entity is within `einvoice.threshold` from the effective date. [India] | `S-DFP-036` |

### Members, shares and year end

| Id | Requirement | Basis |
|---|---|---|
| SEC-DFP-R-038 | A producer company share register must hold holding, patronage, nominee, producer and active status; shares are equity only; a member who ceases to be a primary producer is flagged for surrender after notice and hearing. [India] | `S-DFP-010`, `S-DFP-011` |
| SEC-DFP-R-039 | A share transfer other than to an active member, at par and with prior Board approval, or to a nominee on death, must raise a check at level ask for a reason that states the law does not permit it. [India] | `S-DFP-011` |
| SEC-DFP-R-040 | Withheld price must be a separate liability per member with its Board decision, and is part of the purchase cost of the year the produce was bought. [India] | `S-DFP-007` |
| SEC-DFP-R-041 | Patronage bonus must be allocated in proportion to each member's patronage from posted records, with the rounding difference stated. A co-operative society's year-end bonus or price difference uses the same allocation. The society chooses, as its bye-laws and auditor direct, whether it posts as an additional purchase price of the year or as an appropriation of surplus; the default is appropriation, and the choice is applied to the whole year. The tax computation lists the bonus as a point for the adviser, because the Act does not say whether it is an expense or a share of profit. [India] | `S-DFP-009` |
| SEC-DFP-R-042 | Limited return must be computed on share capital at the rate in the articles; a higher rate is a check at level ask for a reason. Tax is deducted as on a dividend, with the individual limit tested per member for the year. [India] | `S-DFP-008`, `02-041` |
| SEC-DFP-R-043 | The year-end checklist must show the general reserve transfer, donation cap with its special resolution and loan tenors; a political contribution is a check at level ask for a reason that states it is prohibited. [India] | `S-DFP-013`, `S-DFP-014`, `S-DFP-015` |
| SEC-DFP-R-044 | The co-operative deduction must be a computation report with eligible activity tagging; it must not be offered to a producer company, and it shows nil where the society has opted for a concessional rate. The same profit is deducted only once across the activity heads. Where the entity processes produce it grew, the report shows the market value of that produce as a deduction and leaves out its cultivation costs. [India] | `S-DFP-016`, `S-DFP-017`, `S-DFP-018`, `S-DFP-055` |

### Finance, licences and feeds

| Id | Requirement | Basis |
|---|---|---|
| SEC-DFP-R-045 | A pledge loan must link to receipt numbers, lots and margin; release of pledged stock without lender release is a check at level ask for a reason. | `S-DFP-050` |
| SEC-DFP-R-046 | Priority-sector caps may be shown as information on a proposed loan; they are not the bank's sanction. [India] | `S-DFP-051` |
| SEC-DFP-R-047 | The FSSAI category must be tested against turnover each year and a task raised on a change of band. [India] | `S-DFP-047` |
| SEC-DFP-R-048 | Licence and registration numbers must print where the entity configures; a missing, suspended or cancelled one raises a warning, not a stop. FSSAI entries carry no renewal date but raise a yearly fee task from `fssai.annual_fee`; an unpaid fee is a check at level warn that the licence may be treated as suspended. [India] | `S-DFP-047`, `S-DFP-048`, `S-DFP-056`, `S-DFP-062` |
| SEC-DFP-R-049 | Analyser, weighbridge and bank payment feeds must post through the core feed contract with control totals. | Design decision: one path for external data |
| SEC-DFP-R-050 | A bank payment file is not payment: members show as paid only on the bank's acknowledgement (firm rule 4). | Design decision: an outside answer is not invented |
| SEC-DFP-R-051 | A failed or returned payment must reinstate the member payable by a new entry. | Design decision: posted history is corrected by new entries |

## Edge cases and scenarios

| No. | Situation | Treatment |
|---|---|---|
| 1 | Analyser fails for a shift | Record quantity and keep the sample; price provisionally; reprice by a linked entry after testing. |
| 2 | Milk accepted at society, found sour at chiller | Post the union's rejection; the society bears it unless the contract passes it to members; recovery from a member is a check at level ask for a reason. |
| 3 | Fat at chiller lower than sum of member readings | Report fat shortage by route; post abnormal loss above tolerance; do not alter member entries. |
| 4 | Member dies with a balance and shares | Hold the balance; pay the nominee after approval; transfer shares to the nominee, or surrender if not a producer `S-DFP-011`. |
| 5 | Deductions exceed earnings for three cycles | Carry the balance; show ageing; no negative payment. |
| 6 | Rate chart revised backwards after payment | Post a price difference per member in the next cycle; a recovery needs a reason. |
| 7 | Same rice sold in 25 kg and 30 kg packs | The 25 kg labelled pack is taxed; the 30 kg pack falls outside the definition `S-DFP-028`. |
| 8 | Loose curd sold from a can, and cups of the same curd | Loose is exempt, pre-packed is 5% `S-DFP-023`, `S-DFP-024`. |
| 9 | Custom milled rice rejected for quality after delivery | Quality cut becomes the miller's recovery; record a debit against the charge; replacement is a new lot. |
| 10 | Out-turn above the minimum | The excess belongs to the agency; deliver it, without claiming it as mill stock `S-DFP-038`. |
| 11 | Paddy in mill lost to fire | Agency stock: post a liability to the agency at acquisition cost when established, with insurance claim apart. Own stock: loss and credit reversal review. |
| 12 | Price of pledged grain falls | Show drawing power shortfall; a margin payment posts as repayment. |
| 13 | Payment to a farmer in cash on a bank holiday | Record with producer basis; the law's exception applies to produce bought from producers `S-DFP-021`. At ₹2,00,000 or more, warn that the farmer may not receive it in cash `S-DFP-022`. |
| 14 | Society crosses the cash withdrawal limit mid-year | Record the bank's deduction as tax credit; do not compute a different figure `S-DFP-019`. |
| 15 | Member sells to the company and also buys feed, both above limits | Compute purchase tax on gross purchases from the member; do not net the feed recovery. The sale of feed is a separate supply. |
| 16 | Patronage bonus declared after a member left | Keep the payable to the former member; patronage is of the year it relates to. |

## Not verified and open questions

- Whether a farmer whose only income is exempt farm income counts as a seller exempt as a whole person, and who the seller is when produce comes through a commission agent, is not covered by any official text for the 0.1% purchase tax (needs adviser).
- Whether the 2% cash withdrawal tax falls on the whole amount or on the excess over the limit is not settled between the 2025 Act and the department's guidance (unsettled law).
- Whether a producer company's patronage bonus is a deductible expense or a share of profit, and how the member is taxed on it, is not stated in the Act (needs adviser).
- The yearly FSSAI fee for a State licence and its due date differ between published guides, so `fssai.annual_fee` is filled from the authority's portal (needs live access).
- The Punjab driage allowance is a dated parameter of the season's policy (State-specific).
- Custom milling policy was read for Punjab only, and other States' policies and flour and dal milling contracts are entered as contract parameters (State-specific).
- Milling charge rates and the current fortified rice instructions are entered per season and State (State-specific).
- Market fee and rural development fee percentages are loaded by State, market and commodity, and none is shown as loaded until entered (State-specific).
- FSSAI product standards, pollution consents, factory licensing and State metrology fees are tasks in the State overlay (State-specific).
- Whether by-products a miller keeps are part of the taxable value rests on contract terms and one High Court ruling read in a reproduction (unsettled law).
- Audit, reserves and bonus rules of State co-operative societies follow each State's Act and are loaded as parameters (State-specific).

## Verification

Independently checked on 27 December 2026. All 47 statutory claims were re-opened: 44 confirmed, 3 corrected, 0 unconfirmed. Four claims were added (`S-DFP-055` to `S-DFP-058`). Several confirmations rest on third-party copies and news reports.

Corrections that change a figure or condition:

- `S-DFP-015`: donations need a special resolution and political contributions are barred.
- `S-DFP-020`: purchase tax does not apply where another deduction or collection provision does.
- `S-DFP-042`: default interest runs from 1 November 2026, with a possible further 3%.

Also corrected on the page: the registration statement for mills and dairies with taxable goods.

## Sources

Primary:

- [Companies Act, 2013 (India Code)](https://indiacode.gov.in/server/api/core/bitstreams/95902c38-5947-4457-a431-5062e234cab0/content)
- [Punjab Custom Milling Policy Kharif 2026-27, copy](https://avantiscdnprodstorage.blob.core.windows.net/legalupdatedocs/59514/Punjab-Custom-Milling-Policy-for-Kharif-2026-27-Sep152026.pdf)
- [Notification 9/2025-CT(R)](https://a2ztaxcorp.net/wp-content/uploads/2025/09/CBIC-N-No.-9-2025-Central-Tax-Rate.pdf), [10/2025](https://cdn.taxo.online/wp-content/uploads/2025/09/NN-10-2025_CT_R.pdf), [15/2025](https://cdn.taxo.online/wp-content/uploads/2025/09/15-2025-CTR-eng.pdf)
- [Circular 19/19/2017-GST](https://cbic-gst.gov.in/pdf/circularno-19-cgst.pdf), [Circular 153/09/2021-GST](https://cbic-gst.gov.in/pdf/Circular_Refund_153.pdf)
- [Warehousing (Development and Regulation) Act, 2007](https://bombayhighcourt.gov.in/bhc/libweb/legislation/actc/2007.37.pdf)
- [RBI priority sector lending directions, 2025](https://www.rbi.org.in/scripts/FS_Notification.aspx?Id=12799&fn=2754&Mode=0)
- [CGST Rules](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)
- [FSSAI order on turnover thresholds](https://fssai.gov.in/docs/whatsnew/advisories-orders/69b4054bb6cd6Order%20dated%2013thMarch2026_Revised%20Turnover%20threshold.pdf)

Secondary and product:

- [Income-tax Act, 2025, third-party copy](https://a2ztaxcorp.net/wp-content/uploads/2026/04/IT_Act_2025_with_index.pdf), [Rule 26](https://taxcode.in/rule-26-of-income-tax-rules-2026-cases-and-circumstances-in-which-a-payment-or-aggregate-of-payments-exceeding-ten-thousand-rupees-may-be-made-to-a-person-in-a-day-otherwise-than-by-specified/), [Notification 10/2019-CT](https://gstzen.in/a/central-tax-notification-102019-to-give-exemption-from-registration-for-any-person-engaged-in-exclusive-supply-of-goods-and-whose-aggregate-turnover-in-the-financial-year-does-not-exceed-rs-40-lakhs.html), [section 80PA](https://indiacode.ecourtsindia.com/income-tax-act/section/80PA/)
- [NDDB procurement manual](https://www.nddb.coop/sites/default/files/NDDB-Procurement-Manual.pdf)
- [Notification 12/2017-CT(R), consolidated](https://gstindiapathway.com/admin/uploads/1253698413S-11-N-12-2017-CT%20(Rate).pdf), [57th Council note](https://www.dhruvaadvisors.com/wp-content/uploads/2026/11/57th-GST-Council-Meeting.pdf)
- [Mandi fees by State](https://www.mandigrow.com/blog/mandi-market-fee-cess-by-state-india), [procurement commission news](https://www.angelone.in/news/economy/centre-approves-revised-commission-rates-for-wheat-and-paddy-procurement-from-2026-27-season), [FSSAI advisory news](https://newsonair.gov.in/fssai-directs-milk-producers-and-vendors-to-obtain-mandatory-registration-or-licence/)
