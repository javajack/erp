---
title: "Agricultural and commodity trade"
description: "Sector pack for mandi commission agents, produce traders, mills, producer organisations, dairies, cold storages and farm input dealers."
sidebar:
  order: 14
---

[pack] SEC-AGR requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. See [operation owners](#what-the-pack-contains) for [module: inventory], [module: manufacturing]. Apply the [layer map](/product/layer-map/) across channels.

This page specifies configuration over the core books; the [posting engine](/core/posting-engine/) does not change. Law is as at 27 December 2026. Rates and limits are [rule-pack parameters](/adaptability/rule-packs/).

Terms used here. A commission agent (arhtiya) sells a farmer's produce for a commission. A mandi is a regulated market yard. SNF means solids-not-fat in milk. FPO means farmer producer organisation. RCM (reverse charge) means the buyer pays the GST.

## Who this covers

| Sub-type | Typical structure | Who keeps books | Accountant visits |
|---|---|---|---|
| Commission agent | Family firm at a mandi shop | Munim (clerk) and owner | Monthly, daily in harvest |
| Grain, pulses, spice or cotton merchant | Proprietor or firm with godowns | Accountant | Weekly |
| Rice, dal or oil mill | Firm or company with stock and job work | Accounts team | Resident or weekly |
| FPO or co-operative | Members, board, procurement centres | Clerk and accountant | Monthly and at audit |
| Dairy and milk collection centre | Society or private collector | Centre operator | Each payment cycle |
| Cold storage or warehouse | Single site, many depositors | Site clerk | Weekly |
| Fertiliser, seed and pesticide dealer | Shop with licences | Owner | Monthly |

Common practice, not sourced: structures and visit patterns differ by region and season.

## How money moves

~~~mermaid
flowchart TD
  A["Arrival and gate entry"] --> B["Weighment and quality check"]
  B --> C["Auction or agreed rate"]
  C --> D["Buyer bill and seller voucher"]
  D --> E["Market fee and charges"]
  E --> F["Settle farmer less advances"]
  F --> G["Collect from buyer"]
  G --> H["Returns, deductions and audit"]
~~~

| Finance event | Source document | How often | Who |
|---|---|---|---|
| Arrival and weighment | Gate slip, weighment slip | Daily | Clerk |
| Auction sale | Buyer bill (Form I in Haryana) and sale voucher (Form J) `S-AGR-018` | Daily | Commission agent |
| Own purchase | Purchase voucher, self-invoice under RCM | Daily | Trader |
| Advance to farmer | Advance voucher | Seasonal | Owner |
| Milk collection | Collection slip | Twice a day, common practice | Collector |
| Milk payment | Payment sheet | Daily to ten-day `S-AGR-038` | Society |
| Market fee | Fee receipt, daily return `S-AGR-019` | Daily or weekly | Clerk |
| Input sale | Cash memo, PoS entry | Daily | Dealer |
| Pledge loan | Warehouse receipt | As needed | Owner and lender |

## Masters and documents

| Master | Extra fields |
|---|---|
| Party | Farmer or dealer class, village, land or grower reference, bank account, registration, advance limit, agricultural-income declaration |
| Item | HSN, produce or processed, seed flag, pack size, grade, shrinkage norm |
| Lot | Owner, arrival date, weights, quality, location, pledge |
| Market and licence | Mandi, licence numbers, fee rates, form numbers |
| Milk rate chart | Effective date, fat and SNF rates or grid |
| Warehouse | Registration, chambers, capacity, season rates |

| Document | Fields to keep or print |
|---|---|
| Sale voucher to seller | Commodity, buyer, weight, rate, incidental charges, bonus, net amount, signature `S-AGR-018` |
| Commission agent bill to buyer | Commodity, weight, rate, total, market charges, commission, labour `S-AGR-018` |
| Self-invoice and payment voucher | Supplier, serial, date, amount, rate, tax `S-AGR-043`, `01-058` |
| Fertiliser cash or credit memo | Form M `S-AGR-031` |
| Warehouse receipt | Depositor, goods, quantity, endorsement `S-AGR-037` |

Haryana forms are given as a worked State example. Other States use their own forms and rates; load them only from a verified State pack.

## Accounting treatment

See [chart of accounts](/core/chart-of-accounts/).

### Chart overlay

| Core group | Added accounts |
|---|---|
| Current assets | Buyer receivable, farmer advances, produce stock by owner, goods pledged, shortage and dryage control |
| Liabilities | Principal (farmer) payable, market fee payable, labour and palledari payable, pledge loan, member milk payable, deductions and tax payable |
| Income | Commission income, trading sales, storage income, job work income, interest on advances, input sales |
| Expense | Purchases, shortage and dryage, market charges, weighment and labour, electricity for storage |

Dimensions: lot, season, crop, market, centre, member, godown or chamber.

### Valuation and revenue

Agency lots are not stock of the agent `04-052`. Own produce is valued under the book policy using weighted average by grade or lot; write down to net realisable value. Dryage and moisture loss change quantity and cost and ask for a reason (level: ask for a reason); the entity may set ask for approval. [decision SWEEP-SEC4-1] Agency commission is earned when the auction sale is made; storage rent accrues over time. Common practice, not sourced: pledged stock remains in the owner's books.

### Worked journals

Rates and charges below are illustrative.

**J1. Auction sale for a farmer.** Produce ₹2,00,000; buyer bears commission ₹5,000, market fee ₹4,000 and labour ₹500; farmer bears cleaning ₹1,000.

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Buyer | 2,09,500 | |
| Farmer payable | | 2,00,000 |
| Commission income | | 5,000 |
| Market fee payable | | 4,000 |
| Labour payable | | 500 |
| Farmer payable | 1,000 | |
| Labour payable | | 1,000 |

**J2. Advance given earlier, then settlement with interest ₹3,000.**

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Farmer advance | 50,000 | |
| Bank | | 50,000 |
| Farmer payable | 1,99,000 | |
| Farmer advance | | 50,000 |
| Interest income | | 3,000 |
| Bank | | 1,46,000 |

**J3. Market fee remitted.**

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Market fee payable | 4,000 | |
| Bank | | 4,000 |

**J4. Own purchase with quality deduction.** 100 quintal at ₹2,400; 2 quintal moisture (₹4,800) and bag charge ₹200 are deducted. Paid by bank, since the amount exceeds the cash receipt bar for the farmer `S-AGR-026`. The bag charge is netted into purchases here; an entity that keeps bag recoveries apart maps that deduction to its own account [decision OPUS-20].

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Purchases | 2,35,000 | |
| Farmer payable | | 2,35,000 |
| Farmer payable | 2,35,000 | |
| Bank | | 2,35,000 |

**J5. Raw cotton bought from an agriculturist, RCM at 5%** `S-AGR-008`, `S-AGR-012`.

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Purchases | 10,00,000 | |
| Farmer payable | | 10,00,000 |
| Input CGST (RCM) | 25,000 | |
| Input SGST (RCM) | 25,000 | |
| CGST payable (RCM) | | 25,000 |
| SGST payable (RCM) | | 25,000 |

**J6. Deduction on purchase of goods.** Earlier purchases from a dealer already ₹50,00,000; a further ₹10,00,000 bears 0.1% `S-AGR-021`.

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Purchases | 10,00,000 | |
| Supplier | | 9,99,000 |
| Tax deducted payable | | 1,000 |

**J7. Sale of 25 kg labelled rice packs** `S-AGR-003`, `S-AGR-007`.

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Customer | 1,05,000 | |
| Sales | | 1,00,000 |
| Output CGST | | 2,500 |
| Output SGST | | 2,500 |

**J8. Milk cycle.** 300 litres at 4.5% fat and 8.5% SNF: 13.5 kg fat at ₹450 and 25.5 kg SNF at ₹250 give ₹12,450. Feed ₹2,000 and advance ₹1,000 are deducted.

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Milk purchases | 12,450 | |
| Member payable | | 12,450 |
| Member payable | 3,000 | |
| Cattle feed sales | | 2,000 |
| Member advance | | 1,000 |
| Member payable | 9,450 | |
| Bank | | 9,450 |

**J9. Cold storage rent on potatoes (exempt).**

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Depositor | 30,000 | |
| Storage income | | 30,000 |

**J10. Fertiliser sold at the counter; subsidy stays with the company** `S-AGR-033`.

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Cash | 10,500 | |
| Fertiliser sales | | 10,000 |
| Output CGST | | 250 |
| Output SGST | | 250 |

**J11. Pledge loan against a warehouse receipt, then interest.**

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Bank | 7,00,000 | |
| Pledge loan | | 7,00,000 |
| Interest expense | 7,000 | |
| Pledge loan | | 7,000 |

**J12. Dryage found at stock count.**

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Shortage and dryage | 4,800 | |
| Produce stock | | 4,800 |

**J13. Buyer returns ₹10,000 of produce on quality; commission of ₹250 is reversed.** Market fee stays payable until the State rule allows adjustment.

| Account | Dr ₹ | Cr ₹ |
|---|---|---|
| Farmer payable | 10,000 | |
| Commission income | 250 | |
| Buyer | | 10,250 |

## GST

| Supply | Treatment | Source |
|---|---|---|
| Fresh and pasteurised milk, UHT milk | Exempt | `S-AGR-001` |
| Loose cereals; packs above 25 kg or 25 litre | Exempt | `S-AGR-002`, `S-AGR-004` |
| Pre-packaged and labelled cereals up to 25 kg | 5% | `S-AGR-003`, `S-AGR-007` |
| Seed of seed quality (chapters 7, 9, 10 and 12) | Exempt | `S-AGR-005` |
| Loose organic manure | Exempt | `S-AGR-006` |
| Registered seaweed bio-stimulants (from 1 November 2026) | 5% | `S-AGR-047`, `S-AGR-049` |
| Cotton | 5% | `S-AGR-008` |
| Fertilisers (3102 to 3104, with exceptions) | 5% | `S-AGR-009` |
| Bio-pesticides / other pesticides | 5% / 18% | `S-AGR-010` |
| Commission agent and market committee services for produce | Exempt | `S-AGR-015`, `S-AGR-016` |
| Interest on advances | Exempt | `S-AGR-017` |
| Storage and warehousing of agricultural produce | Exempt | `S-AGR-044` |
| Storage of seeds meant for sowing (from 1 November 2026) | Exempt | `S-AGR-045`, `S-AGR-049` |
| Job work on food products that belong to a registered person | 5% on job charges | `S-AGR-042`, `S-LGS-032` |
| The same work for an unregistered owner, such as grinding a farmer's wheat | 18%: it is not job work as the Act defines it | `S-LGS-033` |
| Milling for the Central or State Government or a local authority, for public distribution | Exempt where goods are not above 25% of the composite value, otherwise 5% | `S-LGS-034` |
| Milling for a State corporation or other government entity | 5%; such buyers are outside the exemption from 1 January 2022 | `S-LGS-110`, `S-LGS-032` |

### Reverse charge

Unshelled cashew, tendu leaves and tobacco leaves from an agriculturist `S-AGR-011`, and raw cotton `S-AGR-012`, are taxed in the registered buyer's hands. Keep the self-invoice within 30 days `01-059` and pay the tax in cash; credit follows the normal rules.

From 1 January 2027 covered taxpayers must e-invoice these self-invoices `S-AGR-046`, `S-LGS-005`. From 1 November 2026 scrap of used cooking oil, plastics, tyres and e-waste bought from unregistered persons is also under reverse charge `S-AGR-048`, `S-LGS-011`.

### Commission agents and registration

Whoever issues the buyer invoice matters: an agent who bills in its own name is a Schedule I agent `S-AGR-013`. Selling exempt produce for an agriculturist does not by itself force registration `S-AGR-014`. For a person who makes only exempt supplies, whether a reverse charge purchase forces registration is unsettled: the exemption from registration for wholly exempt suppliers `S-LGS-025` is not overridden in words by the compulsory rule for reverse charge `S-LGS-026`, and published views differ. A trader with taxable sales tests its turnover and reverse charge as usual.

### Credit, documents and returns

Credit is apportioned between exempt and taxable turnover (`01-228`). Edible oil refunds of inverted-duty credit are barred `S-AGR-041`. Exempt lines go on a bill of supply. In returns, exempt and nil supplies are shown separately from taxable ones and reverse charge inward supplies in GSTR-3B table 3.1(d) `01-239`. Nil rated produce, such as loose grain, fresh vegetables, fresh milk and seed, moves without an e-way bill, except de-oiled cake; cotton, fertiliser and packs taxed at 5% follow the ordinary rule `S-DFP-060`.

A trader or dairy may opt for composition with preceding-year turnover up to ₹1.5 crore, or ₹75 lakh in the listed States (`01-012`). The central rate is 0.5%, on taxable turnover for a trader and on turnover for a manufacturer, with a matching State levy (`01-014`). Reverse charge stays payable.

## Income tax and other levies

| Matter | Rule | Old section | Source |
|---|---|---|---|
| Purchase of goods above ₹50 lakh from a seller, buyer turnover over ₹10 crore | 0.1% under section 393(1) | 194Q `02-043` | `S-AGR-021`, `S-AGR-022` |
| Commission or brokerage | 2% above ₹20,000 under section 393(1) | 194H `02-010` | `S-AGR-023` |
| Cash withdrawal | 2% above ₹1 crore (₹3 crore co-operative) under section 393(3) | 194N `02-073` | `S-AGR-024` |
| Cash expense to a cultivator or producer | Exception to the ₹10,000 limit, Rules 2026 rule 26(1)(e) | rule 6DD, now rule 26 `02-140` | `S-AGR-025` |
| Cash receipt of ₹2,00,000 or more | Barred, section 186 | 269ST `02-137` | `S-AGR-026` |
| Cash loans or deposits of ₹20,000 or more | Barred, except where both sides have agricultural income and neither has taxable income, section 185 | 269SS `02-138` | `S-AGR-027` |
| Turnover of kachha arahtia | Gross commission only | Circular 452 | `S-AGR-028` |

Whose sale it is when goods come through a commission agent is not covered by any official text on the purchase deduction. By default the purchase counts against the agent, and the user may name the farmer as seller with a reason (SEC-AGR-R-019). Farm produce has no exemption; a seller exempt as a whole person is outside, one with only part of the income exempt is not `S-DFP-065`.

Whether the cash withdrawal deduction falls on the whole amount or on the excess over the limit is unsettled `S-LIT-009`, `S-LIT-010`; the books follow the bank's certificate. An older notification freed commission agents and traders in regulated markets from this deduction for payments to farmers. It continues only where consistent with the new Act `S-LIT-002`, and a bank may ask for fresh authority, so the pack gives a checklist of the certificate the bank wants and assumes no exemption.

A co-operative society may deduct profits on listed activities, such as marketing members' produce, unless it has opted for a concessional rate `S-DFP-017`, `S-DFP-055`. A producer company has no such deduction and is taxed as a company `S-DFP-016`. The [dairies and producer companies pack](/sectors/dairies-farmer-producer-companies-and-agro-mills/) holds the working. Market fee, development cess and labour welfare levies are State parameters. Professional tax varies by State.

## Licences, registers and regulators

| Item | Software effect | Source |
|---|---|---|
| Market licence and returns (State) | Licence number on vouchers; Form M return in Haryana | `S-AGR-019` |
| Market fee payment | Due date and receipt register | `S-AGR-020` |
| Fertiliser authorisation and records | A sale with no authorisation on file is a check at level warn that shows the consequence, and the entity may raise it; memo, stock board, Form N [decision SWEEP-SEC4-2] | `S-AGR-029` to `S-AGR-032` |
| Fertiliser authorisation period | Five years from issue in a consolidated reproduction; the older official print shows three. The printed expiry is final | `S-LGS-050` |
| Seed dealer licence period | Three years from issue; the printed expiry is final | `S-AGI-030` |
| Weights and measures | Weights and beam scales every 24 months; other measures, including a weighbridge, every 12 | `S-RET-031`, `S-SCR-036` |
| Seed dealer display | Daily stock and price list | `S-AGR-034` |
| Insecticide digital registers | Insecticide-wise digital registers; monthly returns by makers and importers | `S-AGR-035` |
| Warehouse registration | Needed for negotiable receipts | `S-AGR-036` |

FSSAI licences follow the food packs. Spice and cotton registrations and State cold-storage licences are held in the licence register with their printed expiry.

## Branches, chains and franchises

Procurement centres and collection points record arrivals and pay through the head office or by cash float. Each owes a stock and cash account. Use [multi-entity patterns](/multi-entity/patterns/). A separate society or union is its own entity; milk sent to a union is a sale or a transfer by the terms agreed, never a silent stock move.

## Reports

| Report | Question it answers | How often |
|---|---|---|
| Principal payable ageing | Which farmers are unpaid | Daily |
| Buyer outstanding | Who owes the market | Daily |
| Farmer advance ageing | Which advances are overdue | Weekly |
| Lot stock by owner | What is ours, theirs or pledged | Daily |
| Market fee payable | What is due and when | Weekly |
| Shrinkage by lot | Where weight is lost | Monthly |
| Milk quality and payment | Fat and SNF by member | Each cycle |
| Licence expiry | What lapses soon | Weekly |

## Pain points and tools in use today

Haryana's government forms show that dealers keep hand-numbered sale vouchers and daily returns `S-AGR-018`, `S-AGR-019`. Dairies keep passbooks and society registers `S-AGR-038`. Common practice, not sourced: mandi firms keep a separate farmer khata and reconcile it at season end.

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| Ledgers, documents, tax | [core] | Configuration | Day one |
| Agency accounting and settlement | [core] · sector configuration | Account bindings and voucher templates | Day one |
| Lot, weighment and deductions | [module: inventory] · sector configuration | Extensions and register | Day one |
| Farmer advances and interest | [core] · sector configuration | Statement and parameters | Day one |
| RCM and cash-limit checks | [core] · India statutory pack, sector configuration | Parameters | Day one |
| State market fee and forms | [core] · State content | Parameters and templates | Next |
| Milk collection and rate chart | [core] · sector configuration | Register and File map | Next |
| Storage billing and warehouse receipts | [core] [module: inventory] · sector configuration | Register | Next |
| Input dealer registers and PoS | [core] · sector configuration | Registers and File map | Next |
| Mill job work and yield | [module: manufacturing] · sector configuration | BOM and registers | Later |
| Agent skill for settlement and reminders | [core] · sector configuration | Job template | Later |

See [pack architecture](/compliance/pack-architecture/) and [external sub-ledgers](/core/external-subledgers/).

## Requirements

Checks named here are at the default level and the entity may raise them. When a user, API caller or agent goes on past a check, the override is recorded and shown on the exception list, under the [flexibility principle](/product/flexibility-principle/). Checks that protect a patient, a client's money, a lender or a donor are at ask for a reason by default.

### Masters and lots

| Id | Requirement | Basis |
|---|---|---|
| SEC-AGR-R-001 | A party master must mark each supplier as farmer or agriculturist, registered dealer, unregistered non-farmer, member of a society or principal for agency, with the evidence held. | `S-AGR-011`, `S-AGR-014`, `S-AGR-025`; Design decision: one flag decides tax, cash and deduction treatment. |
| SEC-AGR-R-002 | An item master must hold HSN, produce or processed status, seed quality flag, pre-packaged and labelled flag, pack size and unit conversions (quintal, bag, kilogram, litre). | `S-AGR-003`, `S-AGR-005`, `S-AGR-016` |
| SEC-AGR-R-003 | Every arrival must create a lot with principal or owner, gate entry, gross, tare and net weight, moisture and quality readings, and each deduction with its basis. | Design decision: disputes are settled from the weighment record. |
| SEC-AGR-R-004 | Ownership of each lot (own, agency, stored for others, pledged) must be recorded; agency and stored lots must never enter own stock value. | `S-AGR-013`, `S-AGR-037`; `04-052` |
| SEC-AGR-R-005 | [India] A licence register must hold market, dealer, commission agent, fertiliser, seed, insecticide and warehouse licence numbers with validity and premises, and print the number on documents that need it. | `S-AGR-029`, `S-AGR-036` |

### Commission-agent (sale on behalf) accounting

| Id | Requirement | Basis |
|---|---|---|
| SEC-AGR-R-006 | An agency sale must post gross produce value to the principal payable and only commission and agent charges to income. Moving any other amount from a principal payable to the agent's income, or writing a principal payable back, is a check at level ask for a reason by default. The screen states in plain words that the money belongs to the farmer until it is paid. The reason, the user and the time are recorded and shown on the exception list, and the entity may raise the check to ask for approval or stop. | `S-AGR-013`, `S-AGR-028` |
| SEC-AGR-R-007 | The system must produce the buyer bill and the seller sale voucher from one auction record, with State-specific form numbers as rule-pack data (Haryana Forms I and J). | `S-AGR-018` |
| SEC-AGR-R-008 | [India] For a principal who is an agriculturist and whose produce is exempt, the system must not treat the commission agent as compulsorily registrable on the agency alone; it must flag review when reverse charge applies. For an unregistered business with only exempt supplies the default is not to post reverse charge, to show the year's amount at stake at level warn, and to ask once for the adviser's decision and keep it. | `S-AGR-014`, `S-LGS-025`, `S-LGS-026` |
| SEC-AGR-R-009 | [India] Where the agent invoices the buyer in its own name for a taxable supply of a taxable principal, the system must route it as a Schedule I agency supply and tell the user that registration is required (level warn). The invoice still posts. [decision SWEEP-SEC4-3] | `S-AGR-013`, `S-AGR-014` |
| SEC-AGR-R-010 | [India] Market fee and other market levies must be rule-pack parameters by State, market and commodity, with who bears them. A market-yard sale with no rate on file is still billed: it takes the latest earlier rate marked provisional or, where there is none, carries no fee line and is marked "market fee undetermined". An exception asks for the rate, and a person may enter the fee by hand with a reason. [decision SWEEP-SEC4-4] | Design decision: rates vary by State and were not verified beyond the form and due-date rule in `S-AGR-018`, `S-AGR-020`. |
| SEC-AGR-R-011 | [India] Market fee payable must have a due date from the State parameter (seven days in Haryana) and a payment register. | `S-AGR-020` |
| SEC-AGR-R-012 | The system must export the daily dealer return of purchases and sales with fee status (Haryana Form M). | `S-AGR-019` |
| SEC-AGR-R-013 | A settlement to a principal must net advances, interest, charges and prior payments and show each on the statement. | `S-AGR-018` |
| SEC-AGR-R-045 | Interest on farmer advances must be worked out per farmer on the daily balance, from the date of each advance to the date of each recovery, at a rate held per party or season with an effective date (monthly or yearly rate, simple by default). The working must print as a statement the farmer can read, with each advance, each sale adjusted and the days counted. Interest posts at settlement or at period end as the entity chooses, and changing or waiving the computed figure is allowed with a reason. Any State limit on the rate is rule-pack data and a rate above it is a check at level warn. | `S-AGR-017`; Design decision: the farmer account is settled once a season and the interest working is where disputes start. State moneylending limits were not verified. |
| SEC-AGR-R-046 | Each buyer must have credit days and a credit limit by market custom. The system must show, daily, what is due from each buyer against what has been paid out to farmers for those sales, and work out interest on a buyer's overdue balance at the agreed rate as a proposed debit note. A sale to a buyer over the limit or with overdue bills is a check at level warn. | Design decision: the agent pays the farmer at once and carries the buyer's credit, so buyer delay is the agent's largest cost |

### Purchases, payments and cash limits

| Id | Requirement | Basis |
|---|---|---|
| SEC-AGR-R-014 | [India] A purchase of unshelled cashew, tendu leaves, tobacco leaves or raw cotton from an agriculturist by a registered person must post reverse charge and create the required self-invoice. | `S-AGR-011`, `S-AGR-012`, `01-058` |
| SEC-AGR-R-015 | [India] A self-invoice must be dated within `gst.selfinvoice_days` (30) of receipt, and a payment voucher issued on payment. | `01-059`, `01-058`, `S-AGR-043` |
| SEC-AGR-R-016 | [India] A cash payment above ₹10,000 in a day passes without a warning when the payee is the cultivator, grower or producer of listed produce or another listed exception applies, and the evidence is kept. Otherwise it is a check at level warn that shows the expense will be disallowed; a missing piece of evidence goes on the exception list. [decision SWEEP-SEC4-5] | `S-AGR-025` |
| SEC-AGR-R-017 | [India] Cash receipt of ₹2,00,000 or more from one person in a day, for one transaction or event, must raise a check at level warn at entry that shows the Act bars the receipt, including receipts by a farmer on a sale recorded by the agent. A receipt the user goes on to record posts and stays on the exception list. [decision SWEEP-SEC4-5] | `S-AGR-026` |
| SEC-AGR-R-018 | [India] A cash loan or deposit of ₹20,000 or more must raise a check at level warn that shows the bar, unless the recorded agricultural-income exception applies to both sides. [decision SWEEP-SEC4-5] | `S-AGR-027` |
| SEC-AGR-R-019 | [India] Purchases from one seller above ₹50 lakh in a tax year must deduct 0.1% on the excess when the buyer turnover parameter (₹10 crore) is met; advances and credit must both count. The base leaves out GST shown separately when deducted at credit, and is the whole amount on an advance. A purchase through a commission agent counts against the agent by default; the farmer may be named as seller with a reason. | `S-AGR-021`, `S-AGR-022`, `S-LIT-005` |
| SEC-AGR-R-020 | [India] Commission paid by a specified person must test 2% deduction above ₹20,000 a year. | `S-AGR-023` |
| SEC-AGR-R-021 | [India] Cash withdrawals must be tracked against the bank-side limit (₹1 crore; ₹3 crore for a co-operative society) and the deduction posted as tax credit at the amount the bank deducted. An estimate shows both readings, whole amount and excess. | `S-AGR-024`, `S-LIT-009`, `S-LIT-010` |

### GST

| Id | Requirement | Basis |
|---|---|---|
| SEC-AGR-R-022 | [India] [core] The tax engine must take produce rates from rule-pack parameters keyed by HSN and packaging state. | `S-AGR-001`, `S-AGR-002`, `S-AGR-007`, `S-AGR-008` |
| SEC-AGR-R-023 | [India] Loose cereals must be exempt, pre-packaged and labelled packs up to 25 kg or 25 litre must be taxed (5%), and packs above 25 kg or 25 litre must be exempt. | `S-AGR-002`, `S-AGR-003`, `S-AGR-004`, `S-AGR-007` |
| SEC-AGR-R-024 | [India] Seed must be exempt only when flagged as seed quality for sowing; the same commodity sold as grain must follow grain rules. | `S-AGR-005` |
| SEC-AGR-R-025 | [India] Fertilisers, bio-pesticides and other pesticides must use separate rate parameters (5%, 5%, 18%). | `S-AGR-009`, `S-AGR-010` |
| SEC-AGR-R-026 | [India] Commission-agent, market committee, loading, packing and storage services for agricultural produce must be exempt only when the item meets the produce definition; processed goods must be sent for review. | `S-AGR-015`, `S-AGR-016` |
| SEC-AGR-R-027 | [India] Interest on advances must be shown separately and treated as exempt interest. | `S-AGR-017` |
| SEC-AGR-R-028 | [India] Job work on food products (milling) must charge tax on the job charge, not on the owner grain value. The parameter rate follows the owner: 5% for a registered owner, 18% for an unregistered one. A government milling contract must record the contracting party and the share of goods, which decide between exempt and 5%. | `S-AGR-042`, `S-LGS-033`, `S-LGS-034`, `S-LGS-110` |
| SEC-AGR-R-029 | [India] Input credit must be apportioned between exempt and taxable supplies, and a refund working must leave out inverted-duty credit for edible oils by default and say that the refund is barred; adding it is a check at level warn, and the user is told before anything is sent. [decision SWEEP-SEC4-6] | `S-AGR-041`; Design decision: apportionment uses the core reversal method. |
| SEC-AGR-R-030 | [India] Exempt-only dealers must print a bill of supply; mixed dealers must print the correct document per line. | Design decision: core document rules decide the form. |

### Milk, storage and inputs

| Id | Requirement | Basis |
|---|---|---|
| SEC-AGR-R-031 | Milk collection must capture member, shift, quantity, fat and SNF, and price by the rate chart effective on that date. | `S-AGR-039`, `S-AGR-040` |
| SEC-AGR-R-032 | A payment cycle of one day, a week or ten days must produce one settlement per member, netting feed, advances and other deductions. | `S-AGR-038` |
| SEC-AGR-R-033 | Storage rent must compute from lot, weight or packages, period and season rate. A release above the lot balance is a check at level warn, and the negative balance shows on the exception list. [decision SWEEP-SEC4-7] | Design decision: the check shows over-delivery. |
| SEC-AGR-R-034 | [India] Fertiliser sales must record the PoS transaction id, buyer and quantity, and must not post subsidy as dealer income. | `S-AGR-033` |
| SEC-AGR-R-035 | [India] The fertiliser stock register, memo (Form M), record (Form N) and daily stock and price board must be producible for any date. | `S-AGR-030`, `S-AGR-031`, `S-AGR-032` |
| SEC-AGR-R-036 | [India] Seed stock and price lists must print daily. | `S-AGR-034` |
| SEC-AGR-R-037 | [India] Insecticide stock and sales registers must be insecticide-wise and digital, with batch and expiry. | `S-AGR-035`; Design decision: batch and expiry support recalls. |
| SEC-AGR-R-038 | [India] A warehouse receipt must record depositor, goods, quantity, grade and endorsement or pledge. Releasing pledged quantity with no lender release on record is a check at level ask for a reason by default. The screen states in plain words that the lender has not released the goods. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. The system never records a lender release that was not given. [decision SWEEP-SEC4-8] | `S-AGR-036`, `S-AGR-037` |

### Reports and integrations

| Id | Requirement | Basis |
|---|---|---|
| SEC-AGR-R-039 | The pack must give arrivals, lot stock by owner, principal payable ageing, farmer advance ageing, market fee payable and licence expiry reports. | Design decision: daily control of agency money. |
| SEC-AGR-R-040 | Weighbridge, milk analyser, PoS and market platform data must import through adapters with a source reference and no double posting. | Design decision: follows the external sub-ledger pattern. |
| SEC-AGR-R-041 | Commission turnover for audit tests must be shown separately from principal sales. | `S-AGR-028` |
| SEC-AGR-R-042 | Every agency settlement and reversal must keep the original auction record and reason. | Design decision: corrections are by new entries. |
| SEC-AGR-R-043 | [India] Seed storage must be exempt from the effective date of the rule, using the seed flag on the lot. | `S-AGR-045` |
| SEC-AGR-R-044 | [India] From 1 January 2027, reverse charge self-invoices of covered taxpayers must be sent for e-invoicing. A purchase with no reference number still posts: the self-invoice stays at e-invoice status pending with an exception, and the user is warned. The reference number comes only from the portal. [decision SWEEP-SEC4-9] | `S-AGR-046`; Design decision: the exception list shows unreported invoices. |

## Edge cases and scenarios

The levels named here are defaults; the entity may raise them.

1. **A buyer pays a farmer ₹2,50,000 in cash on a sale recorded by the agent.** Warn that the Act bars the receipt `S-AGR-026`; if the user goes on, it posts and shows on the exception list. [decision SWEEP-SEC4-5]
2. **Farmer asks for ₹15,000 cash for his own wheat.** Allow with producer evidence `S-AGR-025`; record who received it.
3. **Cash to a middleman who is not the grower, ₹15,000.** The producer exception does not apply; warn that the expense will be disallowed and offer payment by bank. [decision SWEEP-SEC4-5]
4. **Rice in 26 kg bags.** Exempt `S-AGR-003`; 25 kg labelled bags are taxed. The tax engine rates each by pack; applying one rate to both is a check at level warn. [decision SWEEP-SEC4-6]
5. **Wheat sold as seed without seed flag.** Treat as grain by default; applying the seed exemption without the flag is a check at level warn `S-AGR-005`. [decision SWEEP-SEC4-6]
6. **Raw cotton bought from a registered trader.** No reverse charge; post the trader's invoice `S-AGR-012`.
7. **Commission agent takes possession and bills in own name for a taxable trader.** Flag registration `S-AGR-013`, `S-AGR-014`.
8. **Moisture dispute after settlement.** Do not edit; post Dr Farmer advance 2,000, Cr Purchases 2,000 with a signed note, or waive with a reason (level: ask for a reason; the entity may set ask for approval). [decision SWEEP-SEC4-1]
9. **Milk fat reading changed after payment.** Reprice from the chart; post the difference Dr Member payable, Cr Milk purchases, and recover next cycle.
10. **Pledged bags requested for release.** Releasing them is a check at level ask for a reason by default, and the screen states that the lender has not released the bags `S-AGR-037`. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC4-8]
11. **Fertiliser sale recorded in books but failed on PoS.** The invoice stands in the books with an exception. It is not treated or reported as a subsidised sale until the PoS confirms it `S-AGR-033`. [decision SWEEP-SEC4-10]
12. **Seller reaches ₹50 lakh mid-invoice.** Deduct only on the excess `S-AGR-021`.
13. **Buyer defaults on a mandi sale.** The farmer payable stays; charge bad debt to the agent only if the agent guaranteed it: Dr Bad debts 10,000, Cr Buyer 10,000.
14. **Cold store rents space for processed frozen food.** By default do not apply the produce exemption, and flag for review `S-AGR-016`; applying it is a check at level warn. [decision SWEEP-SEC4-6]

## Not verified and open questions

- Market fee, cess and commission rates are loaded by State, market and commodity; Haryana supplies only the form and due-date example (State-specific).
- Who the seller is for the 0.1% purchase deduction when goods come through a commission agent, and whether the older market-yard relief from cash withdrawal tax still works, need confirming (needs adviser).
- Spice and cotton registrations and State cold-storage licences are entered from the licence itself (State-specific).
- Fertiliser subsidy claim steps beyond sale capture, and control order amendments after the State copy used, were not read in an official text (needs live access).
- Limits on interest and registration of commission agents under State moneylending laws are State parameters (State-specific).
- Whether a reverse charge purchase forces registration on a person who makes only exempt supplies is not decided by the text of the Act or a binding ruling (unsettled law).

## Verification

Independently checked on 27 December 2026. 44 statutory claims were re-opened: 42 confirmed, 2 corrected, 0 unconfirmed. No claim was added. No figure changed. The seed storage and seaweed entries of 1 November 2026 were read in an item-wise guide, not in the notification itself.

- Seed exemption: the entries cover seed-quality goods of chapters 7, 9, 10 and 12, not every heading.
- Agricultural produce: processing must keep the essential characteristics and only make the goods marketable for the primary market.
- Page wording: the bar in section 185 is on loans and deposits, not trade advances.

## Sources

### Primary

- [Notification 10/2025-Central Tax (Rate), gazette copy](https://cdn.taxo.online/wp-content/uploads/2025/09/NN-10-2025_CT_R.pdf)
- [Notification 9/2025-Central Tax (Rate), 17 Sep 2025 (gazette copy)](https://a2ztaxcorp.net/wp-content/uploads/2025/09/CBIC-N-No.-9-2025-Central-Tax-Rate.pdf)
- [Notification 4/2017-Central Tax (Rate)](https://cbic-gst.gov.in/hindi/pdf/central-tax-rate/Notification-for-reverse-charge-CGST.pdf)
- [Notification 43/2017-Central Tax (Rate)](https://gstcouncil.gov.in/sites/default/files/2024-05/download_68.pdf)
- [CBIC Circular 57/31/2018-GST](https://cbic-gst.gov.in/pdf/Circular_57-31_Principal_Agent.pdf)
- [Corrigendum to Circular 57/31/2018-GST](https://cbic-gst.gov.in/pdf/Corrigendum-Circular-No-57-31-2018-GST.pdf)
- [Notification 12/2017-Central Tax (Rate), consolidated to 1 April 2019](https://gstcouncil.gov.in/sites/default/files/2024-02/12-exemption_cgst-01.04.2019-revised.pdf)
- [Haryana amendment to the Punjab Agricultural Produce Markets (General) Rules, 2016](https://hsamb.org.in/sites/default/files/documents/Notification%20General%20Rule.pdf)
- [Income-tax Act, 2025 as amended by Finance Act, 2026 (departmental booklet, hosted copy)](https://a2ztaxcorp.net/wp-content/uploads/2026/04/IT_Act_2025_with_index.pdf)
- [Income-tax Rules, 2026 (notified, 20 March 2026)](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)
- [Fertiliser (Control) Order, 1985 (State agriculture department copy)](https://odishaagrilicense.nic.in/actsRules/Fertiliser_Control_Order_1985.pdf)
- [Warehousing (Development and Regulation) Act, 2007 (High Court library copy)](https://bombayhighcourt.gov.in/bhc/libweb/legislation/actc/2007.37.pdf)
- [Notification 15/2025-Central Tax (Rate), 17 Sep 2025 (copy of CBIC text)](https://cdn.taxo.online/wp-content/uploads/2025/09/15-2025-CTR-eng.pdf)

### Product documentation

- [Milk rate calculator (fat and SNF)](https://simpledairy.com/free-dairy-tools/fat-snf-milk-rate-calculator)

### Secondary

- [Report on CBIC FAQ on pre-packaged and labelled goods](https://www.livelaw.in/news-updates/central-board-of-indirect-taxes-cbic-gst-central-tax-pre-packaged-and-labelled-goods-204455)
- [Article quoting CBDT Circular 452 on arahtia turnover](https://taxguru.in/income-tax/concept-meaning-turnover-tax-audit.html)
- [NeGD case study: DBT in fertilisers](https://negd.gov.in/wp-content/uploads/2025/09/Case-Study-on-Dbt-in-Fertilizers-Updated-2_compressed.pdf)
- [Seeds (Control) Order, clause 8 (reproduction)](https://indiankanoon.org/doc/95482734/)
- [Insecticides (Amendment) Rules, 2026 (gazette tracker)](https://gazettetracker.com/g/CG-DL-E-20062026-273671)
- [NDDB milk procurement manual](https://www.nddb.coop/sites/default/files/NDDB-Procurement-Manual.pdf)
- [Report on refund bar for edible oils](https://a2ztaxcorp.com/no-refund-of-accumulated-unutilised-itc-on-supply-of-edible-oils-and-coal-to-remove-ids/)
- [CGST rule 52 (reproduction)](https://gst.taxbykk.com/gst-library/centre-gst-law/cgst-bare-rules/rule-52/)
- [Advisory note on the 57th GST Council notifications and circulars (November 2026)](https://www.dhruvaadvisors.com/wp-content/uploads/2026/11/57th-GST-Council-Meeting.pdf)
