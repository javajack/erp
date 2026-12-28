---
title: "Scrap, metal and recycling traders"
description: "Sector pack for scrap dealers and aggregators, metal traders, e-waste, plastic and battery recyclers, and rolling mills that buy scrap."
sidebar:
  order: 30
---

[pack] SEC-SCR requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. See [operation owners](#what-the-pack-contains) for [module: inventory], [module: manufacturing]. Apply the [layer map](/product/layer-map/) across channels.

This page specifies the scrap and recycling sector pack. A sector pack is configuration on the shared finance core: it never changes the kernel. The law is stated as on 28 December 2026. Statutory numbers are rule-pack parameters; the values shown are the current ones with their claim ids.

GST on this trade changed on 1 November 2026. Reverse charge, registration and tax deduction at source now reach used cooking oil, plastic, tyre and electronic waste as well as metal scrap (`S-SCR-001`, `S-SCR-002`, `S-SCR-003`). Every rule that reads these must be dated.

Terms used on this page:

| Term | Meaning |
|---|---|
| Lot | One load bought or sold, with its own weighment and grade |
| Gross, tare, net | Loaded vehicle weight, empty vehicle weight and the difference |
| Payable weight | Net weight less agreed deductions for moisture, dirt and attachments |
| Grade | The agreed quality class that decides the rate |
| Segregation | Sorting a mixed lot into grades |
| RCM | Reverse charge: the buyer, not the seller, pays the GST |
| GST TDS | GST deducted at source by the buyer under section 51 |
| TCS | Income-tax collected at source by the seller |
| EPR | Extended producer responsibility: a producer's duty to have waste recycled, met partly by buying certificates from recyclers |

## Who this covers

The sizes and staffing below are common practice, not sourced. They are design assumptions for templates.

| Sub-type | Typical structure | Who keeps the books | Accountant visits | What is different |
|---|---|---|---|---|
| Scrap dealer (kabadi) | One yard, owner-run | Owner or a clerk | Monthly | Many small cash purchases from unregistered people |
| Aggregator | Yard with weighbridge, several buyers and suppliers | In-house clerk and outside accountant | Weekly | Grading, advances to suppliers, daily rates |
| Metal trader | Office and godown, often bill-to and ship-to sales | Accountant | Weekly to monthly | High value, thin margin, credit risk, price movement |
| E-waste or battery recycler | Registered plant | Accountant and compliance person | Weekly | Portal returns, EPR certificates, material balance |
| Plastic recycler | Plant | Accountant | Monthly | Category-wise processed quantity, EPR certificates |
| Rolling mill or furnace | Factory buying scrap | Accounts team | Continuous | Large inward volume, yield and melting loss, job work |

## How money moves

~~~mermaid
flowchart TD
  R["Daily rate set by grade"] --> W["Weigh in and weigh out"]
  W --> G["Grade and deduct"]
  G --> P["Purchase voucher or supplier bill"]
  P --> X["Reverse charge or TDS worked out"]
  X --> Y["Pay by bank, adjust advance"]
  P --> S["Segregate and process"]
  S --> D["Sale, e-invoice, e-way bill"]
  D --> C["Buyer weight and grade confirmed"]
  C --> N["Credit or debit note, collection"]
  N --> M["Month end: GSTR-7, GSTR-1, GSTR-3B, TCS, EPR"]
~~~

| Finance event | Source document | How often | Who does it |
|---|---|---|---|
| Purchase from an unregistered seller | Weighment slip, purchase voucher, self-invoice, payment voucher | Many times a day | Yard clerk, accountant |
| Purchase from a registered seller | Supplier invoice, weighment slip, e-way bill | Daily | Clerk |
| Advance to a supplier | Payment voucher | Daily | Owner |
| Segregation or processing | Segregation or production sheet | Daily | Yard supervisor |
| Sale | Tax invoice, e-way bill, weighment slip | Daily | Office |
| Buyer's weight or grade claim | Buyer's slip, credit or debit note | Within days of delivery | Office |
| GST TDS deducted by us | Deduction entry, GSTR-7 | Monthly | Accountant |
| TCS on scrap sales | Invoice line, quarterly statement | Each sale and quarterly | Accountant |
| Supplier compliance check | GSTR-2B, IMS, portal status | Before payment and monthly | Accountant |
| EPR certificate sale or purchase | Portal record and invoice | Periodic | Compliance person |

## Masters and documents

### Extra master fields

| Master | Fields the pack adds |
|---|---|
| Item | Grade; HSN; metal or material family; unit (kg or tonne); standard moisture and contamination deductions; "scrap for income-tax" flag; waste category for EPR; rate source |
| Supplier | Registered or not; GSTIN and status with date checked; PAN; bank account; identity reference; usual vehicle numbers; advance balance; block or watch flag |
| Customer | GSTIN and status; TCS declaration on file with date; PAN; weight tolerance; grade dispute terms; credit limit |
| Vehicle | Registration number; stored tare with date; transporter |
| Weighbridge | Own or third party; capacity; verification certificate number and valid-to date |
| Rate card | Grade, date, time, buy rate, sell rate, location, who set it |
| Plant (recyclers) | Portal registration numbers and categories; installed capacity |

Stored tare speeds up repeat weighing but goes stale, so each use records the tare's date. A scrap-yard product describes calculating gross, tare and net on the ticket from the scale (`S-SCR-025`).

### Documents and what must print

| Document | When | Must print |
|---|---|---|
| Weighment slip | Every inward and outward load | Slip number, date and time, vehicle, party, gross, tare, net, weighbridge, operator |
| Purchase voucher | Every purchase, for the seller's copy | Lot, grade, net and payable weight, deductions with reason, rate, amount |
| Self-invoice | Reverse charge on an unregistered supply (`S-SCR-013`) | Rule 46 particulars including the reverse charge flag (`01-064`), within the parameter period (`S-SCR-015`) |
| Payment voucher | Paying a reverse charge supplier (`S-SCR-014`) | Supplier, amount, tax, reference to the self-invoice |
| Tax invoice | Outward supply | Rule 46 particulars (`01-064`), TCS shown separately from GST |
| Bill of supply | Composition taxpayer | Rule 49 particulars (`01-066`) |
| Credit or debit note | Weight, grade or price change after invoice | Link to the original invoice (`01-069`) |
| E-way bill | Movement above the threshold (`S-SCR-016`) | Portal number; vehicle |
| Buyer declaration (Form 127) | Buyer uses scrap in manufacture (`S-SCR-023`) | Held on file, forwarded by the seller |

The e-way bill value includes the tax on the document (`S-SCR-017`). Validity runs at one day for every 200 km or part (`13-235`).

## Accounting treatment

### Chart-of-accounts overlay

The pack starts from the trading chart in [chart of accounts](/core/chart-of-accounts/) and adds or enables the following.

| Account | Core group | Note |
|---|---|---|
| Scrap stock by family, unsorted stock, sorted grade stock | Inventories | Unsorted is cleared by segregation |
| Supplier advances | Other current assets | Aged by supplier |
| Buyer weight and grade claims pending | Clearing | Holds a claim until a note is agreed |
| GST reverse charge payable, by component | Liabilities | Paid in cash (`01-232`) |
| GST TDS payable (as deductor) | Liabilities | Cleared by GSTR-7 payment |
| GST TDS recoverable (as supplier) | Other current assets | Moves to the electronic cash ledger once the deductor files |
| TCS payable (as seller) and TCS receivable (as buyer) | Liabilities; assets | Kept apart from GST |
| Input credit held back or reversed | Other current assets | Reclaimable only: rule 37A, supplier default, disputes. Credit lost for good goes to the loss or cost account |
| Process loss and abnormal loss | Expenses | Two accounts, never one |
| Weighbridge charges and income | Expenses; income | |
| EPR certificate income; EPR certificate cost | Income; expenses | |
| Environmental compensation | Expenses | Kept out of EPR cost |

### Stock valuation and revenue timing

- Stock is carried at the lower of cost and net realisable value (`04-052`), by first-in first-out or weighted average where lots are interchangeable (`04-054`). Falling rates make the month-end write-down a real entry, not a formality.
- A mixed lot's cost is shared across sorted grades. Design default: in proportion to the sale value of each grade at the day's rate. The entity may choose weight instead.
- Normal process loss is absorbed into the good output. Abnormal loss is an expense. By default input credit stays on normal loss, because the blocking words name goods lost, stolen, destroyed or written off (`S-LGS-106`) and not loss inherent in the process; credit on abnormal loss is reversed. The accountant can change this setting. The normal percentage is set per grade and plant.
- Design default: revenue is recorded on dispatch at the invoiced weight, and a buyer's later weight or grade claim adjusts it. An entity selling on the buyer's weighment may instead hold the sale at delivery challan until the buyer confirms.

Dimensions: yard, weighbridge, grade, lot, vehicle and, for recyclers, waste category.

### Worked journals

The figures are illustrative. GST at 18% is the current rate for metal, plastic and electronic scrap (`S-SCR-018`).

**J1. Iron scrap ₹1,00,000 from an unregistered person in the same State, reverse charge.**

| Account | Debit | Credit |
|---|---|---|
| Unsorted scrap stock | ₹1,00,000 | |
| Supplier | | ₹1,00,000 |
| Input CGST (reverse charge) | ₹9,000 | |
| Input SGST (reverse charge) | ₹9,000 | |
| CGST reverse charge payable | | ₹9,000 |
| SGST reverse charge payable | | ₹9,000 |

**J2. Purchase of ₹5,00,000 scrap from a registered seller, same State, contract above the TDS threshold. The seller charges TCS at 2% (`04-365`, `02-268`).** TCS is computed here on ₹5,90,000, the amount including GST. The law is not settled. Section 394(1) speaks of the amount payable by the buyer (`S-LIT-007`), so the parameter `it.tcs.scrap_base` defaults to including GST. Many practitioners leave GST out, which would make the TCS ₹10,000; the setting allows that with a warning.

| Account | Debit | Credit |
|---|---|---|
| Unsorted scrap stock | ₹5,00,000 | |
| Input CGST | ₹45,000 | |
| Input SGST | ₹45,000 | |
| TCS receivable | ₹11,800 | |
| Supplier | | ₹6,01,800 |

**J3. Payment of J2 with GST TDS of 2% on ₹5,00,000 (`S-SCR-007`, `S-SCR-009`).**

| Account | Debit | Credit |
|---|---|---|
| Supplier | ₹6,01,800 | |
| CGST TDS payable | | ₹5,000 |
| SGST TDS payable | | ₹5,000 |
| Bank | | ₹5,91,800 |

**J4. The same sale in the seller's books, then receipt.**

| Account | Debit | Credit |
|---|---|---|
| Customer | ₹6,01,800 | |
| Sales of scrap | | ₹5,00,000 |
| Output CGST | | ₹45,000 |
| Output SGST | | ₹45,000 |
| TCS payable | | ₹11,800 |
| Bank | ₹5,91,800 | |
| GST TDS recoverable | ₹10,000 | |
| Customer | | ₹6,01,800 |

**J5. Weight shortage. 10,000 kg billed at ₹35, 9,850 kg received, supplier issues a credit note for 150 kg.**

| Account | Debit | Credit |
|---|---|---|
| Supplier | ₹6,195 | |
| Scrap stock | | ₹5,250 |
| Input CGST | | ₹472.50 |
| Input SGST | | ₹472.50 |

**J6. Segregation of a 10,000 kg mixed lot costing ₹2,00,000.** Output is 4,000 kg heavy melting steel (day rate ₹22), 5,000 kg cast iron (₹18), 700 kg aluminium (₹150) and 300 kg normal loss. Cost is shared by sale value.

| Account | Debit | Credit |
|---|---|---|
| Stock, heavy melting steel | ₹62,190.81 | |
| Stock, cast iron | ₹63,604.24 | |
| Stock, aluminium | ₹74,204.95 | |
| Unsorted scrap stock | | ₹2,00,000 |

**J7. Fire destroys sorted stock costing ₹10,000; input credit is reversed (`S-SCR-043`). The tax moves from credit to loss and is held only once.**

| Account | Debit | Credit |
|---|---|---|
| Abnormal loss | ₹11,800 | |
| Scrap stock | | ₹10,000 |
| Input CGST | | ₹900 |
| Input SGST | | ₹900 |

**J8. Final price fixed after dispatch. 20,000 kg was invoiced at ₹40; the agreed final rate is ₹41. Debit note with GST and TCS.** TCS is 2% of ₹23,600, on the same default base as J2.

| Account | Debit | Credit |
|---|---|---|
| Customer | ₹24,072 | |
| Sales of scrap | | ₹20,000 |
| Output CGST | | ₹1,800 |
| Output SGST | | ₹1,800 |
| TCS payable | | ₹472 |

**J9. Rule 37A reversal of ₹90,000 credit on a supplier who has not filed (`S-SCR-021`).**

| Account | Debit | Credit |
|---|---|---|
| Input credit held back (reclaimable) | ₹90,000 | |
| Input CGST | | ₹45,000 |
| Input SGST | | ₹45,000 |

**J10. Payment of the GST TDS deducted in J3.**

| Account | Debit | Credit |
|---|---|---|
| CGST TDS payable | ₹5,000 | |
| SGST TDS payable | ₹5,000 | |
| Bank | | ₹10,000 |

**J11. A recycler sells EPR certificates for ₹50,000 plus GST, same State.** No circular fixing the classification or rate was found. The parameter defaults to 18%, with a prompt to have the accountant confirm it.

| Account | Debit | Credit |
|---|---|---|
| Producer (customer) | ₹59,000 | |
| EPR certificate income | | ₹50,000 |
| Output CGST | | ₹4,500 |
| Output SGST | | ₹4,500 |

**J12. Advance of ₹2,00,000 to a supplier by bank transfer.**

| Account | Debit | Credit |
|---|---|---|
| Supplier advances | ₹2,00,000 | |
| Bank | | ₹2,00,000 |

## GST

### Rates and classification

| Goods | Heading | Rate on 27 Dec 2026 |
|---|---|---|
| Iron and steel scrap | 7204 | 18% (`S-SCR-018`) |
| Copper, nickel, aluminium, lead, zinc, tin scrap | 7404, 7503, 7602, 7802, 7902, 8002 | 18% (`S-SCR-018`) |
| Plastic scrap | 3915 | 18% (`S-SCR-018`) |
| Electrical and electronic waste | 8549 | 18% (`S-SCR-018`) |
| Rubber waste and scrap | 4004 00 00 | 5% (`S-SCR-019`) |
| Recovered paper; glass cullet | 4707; 7001 | 5% (`S-SCR-019`) |
| Used cooking oil (heading of the reverse charge and deduction lists) | 1518 | 5% (`S-SCR-042`) |

Rubber that has been turned into powder or granules has a separate 18% entry under heading 4004 in the same chart, so the item description decides, not the heading alone (`S-SCR-019`).

The rate comes from parameter `gst.rate` by HSN and date. Secondary publications disagree on plastic and electronic scrap; the values above are from a State tax department's consolidated chart.

### Reverse charge

| Goods supplied by an unregistered person to a registered person | From |
|---|---|
| Metal scrap, Chapters 72 to 81 | 10 October 2024 (`S-SCR-004`) |
| Plastic waste (3915), tyre waste (4004), electronic waste (8549), used cooking oil (1518) | 1 November 2026 (`S-SCR-003`) |

- The buyer pays the tax even when the seller is below the registration threshold (`S-SCR-005`).
- The buyer issues the invoice (`S-SCR-013`) within 30 days of receipt (`S-SCR-015`) and a payment voucher on payment (`S-SCR-014`).
- Reverse charge tax is paid in cash, not from credit (`01-232`).
- For credit time limits, the financial year of the self-invoice is used (`01-338`). Late self-invoicing can attract interest and penalty (`01-338`).
- A person liable under reverse charge must register (`S-SCR-012`).

### Registration and composition

Suppliers of the five waste categories cannot use the exemption for persons who make only reverse charge supplies (`S-SCR-002`, `S-LGS-010`). For a reverse charge purchase the credit time limit runs from the year in which the buyer issues the self-invoice (`S-LGS-075`), which is due within thirty days of receipt (`S-LGS-060`). A composition taxpayer cannot collect tax or take credit, and is barred from inter-State outward supply (`01-015`).

### Tax deducted at source under section 51

| Point | Rule |
|---|---|
| Who deducts | A registered buyer receiving the five categories from a registered supplier (`S-SCR-001`); metal scrap since 10 October 2024 (`01-183`) |
| Threshold | Value under one contract above ₹2,50,000 (`S-SCR-006`, `S-LGS-009`). A contract with a stated value above that is covered from the start. For a running order with no stated total, the pack deducts from the bill that crosses the limit and warns about earlier bills; neither the Act nor a circular says whether earlier payments are caught up |
| Older contracts | For the goods added on 1 November 2026 the pack deducts on payments and credits from that date even if the contract is older, as no saving was found (`S-LGS-007`). A default for the accountant to confirm |
| Rate | 1% CGST and 1% SGST (`S-SCR-007`); 2% IGST between States |
| Base | Value without GST and cess (`S-SCR-009`) |
| Exception | Supplier and place of supply both in a State other than the buyer's State of registration (`S-SCR-008`) |
| Deposit | By the 10th of the next month (`S-SCR-010`) |
| Return | GSTR-7 by the 10th (`S-SCR-011`) |
| Registration | Compulsory for a deductor (`S-SCR-012`) |
| Credit | The supplier claims it in the electronic cash ledger once it appears in the deductor's return (`01-187`) |

A GSTR-7A layout change is notified from 1 January 2027 (`01-312`).

### Input credit risk and supplier checks

This is the largest tax risk in the trade.

- Credit is not available unless the supplier has actually paid the tax. The Supreme Court upheld this in July 2026 in a case brought by scrap traders (`S-SCR-022`).
- If a supplier reported the invoice in GSTR-1 but has not filed GSTR-3B by 30 September after the year, the credit is reversed by 30 November, failing which it is payable with interest. It may be taken again after he files (`S-SCR-021`).
- An officer may block credit where he has reason to believe it is fraudulent or ineligible (`11-099`), for example where the supplier is found not to exist at the declared place (`11-100`).
- Unpaid supplier invoices older than 180 days lead to reversal, with re-availment on payment; reverse charge supplies are excluded (`01-225`).
- Where monthly taxable supply passes ₹50 lakh, at least 1% of output tax is paid in cash unless an exception applies (`S-SCR-020`, `01-237`).
- GSTR-2B and the invoice management system are reconciled with the books before filing (`08-249`, `13-303`).

### E-invoice and e-way bill

E-invoicing applies to business supplies above the turnover parameter, ₹5 crore on this date (`07-130`). From 1 January 2027 a taxpayer covered by e-invoicing must also report to the portal the self-invoice for a reverse charge purchase from an unregistered person, and for import of services (`S-SCR-038`, `07-161`). This matters in scrap, where such purchases are frequent. An e-way bill is needed where the consignment value, including tax and leaving out exempt goods on a mixed invoice (`S-SCR-017`), is above ₹50,000, including an inward supply from an unregistered person, where the buyer generates it (`S-SCR-016`). States may set other limits for movement within the State. Delhi needs none up to ₹1,00,000 within Delhi (`S-LGS-062`); every other State runs at ₹50,000 until its own text is loaded in the State table.

### Place of supply traps

- Bill-to and ship-to sales are normal: billing party and delivery place are recorded separately on the e-way bill (`01-417`).
- The section 51 exception turns on three States: supplier, place of supply and buyer's registration (`S-SCR-008`). It is computed, not typed.

### Returns

| Return | Effect |
|---|---|
| GSTR-1 | B2B outward supplies invoice-wise; credit and debit notes linked to originals |
| GSTR-3B | Reverse charge liability and the matching credit; reversals and reclaims shown separately |
| GSTR-7 | Each deduction by supplier |

The 57th Council has also recommended return changes and amendments to the Act. Which return changes have since been notified was not checked. The amending Bill passed Lok Sabha on 24 December 2026 (`S-SCR-037`) and Parliament approved it on 28 December 2026. Assent was not found, so it is not yet law; the central Act changes are proposed from 1 April 2027 (`S-LGS-058`).

## Income tax and other levies

| Matter | Current rule | Old provision |
|---|---|---|
| TCS on sale of scrap | Seller collects 2% from 1 April 2026 (`04-365`, `02-268`) | 206C(1) |
| Meaning of scrap | Waste and scrap from manufacture or mechanical working that is not usable as such (`02-288`) | |
| Buyer who manufactures | Declaration instead of TCS, not for trading (`02-085`, `S-SCR-023`) | 206C(1A), Form 27C |
| TCS statement | Form 143, medium confidence (`02-091`) | 27EQ |
| Purchase TDS | 0.1% above ₹50 lakh by a buyer with turnover above ₹10 crore; skipped where the transaction is already subject to collection or deduction (`02-043`) | 194Q |
| No valid PAN | TCS at the higher of twice the rate or 5%, capped at 20% (`02-113`) | 206AA, 206CC |
| Cash expense | Payments above ₹10,000 per person per day outside banking modes are disallowed; ₹35,000 for goods carriage operators (`02-139`) | 40A(3) |
| Cash receipt | ₹2 lakh or more from a person in a day, a transaction or an occasion must be by account-payee instrument or electronic mode (`02-137`) | 269ST |
| Loans and deposits | ₹20,000 and above by banking modes (`02-138`) | 269SS, 269T |
| Tax audit | Turnover above ₹1 crore, raised to ₹10 crore when cash is within 5% both ways (`02-130`) | 44AB |

Whether a pure trader, who did not generate the scrap, must collect TCS is not settled. Tribunals conflict, and the definition speaks of waste from manufacture or mechanical working without saying whose (`S-LIT-008`). The pack defaults to collecting. A trader may record the contrary position with a reason and is warned of the exposure. An individual or Hindu undivided family collects only if turnover exceeded ₹1 crore in the preceding year (`S-SCR-045`).

Professional tax, trade licences, market or entry levies and pollution consent fees are State matters and were not researched.

## Licences, registers and regulators

| Activity | What changes the software |
|---|---|
| E-waste | Registration on the portal; no dealing with unregistered entities in the chain (`S-SCR-027`); recycler returns quarterly and annual by the end of the following month (`S-SCR-028`); certificates valid two years (`S-SCR-029`) within a price band (`S-SCR-030`) |
| Battery waste | Recycler quarterly returns by the end of the month after the quarter (`S-SCR-032`); category-wise certificates carrying GST data, limited by installed capacity (`S-SCR-033`) |
| Plastic waste | Processor registration and annual category-wise return by 30 April (`S-SCR-031`); 2026 amendment details not verified |
| Non-ferrous metal scrap | From 1 April 2026: portal registration, half-yearly and annual returns, tradable certificates (`S-SCR-034`); covers aluminium, copper and zinc (`S-SCR-035`). The definition of collection agent is wide enough to reach a dealer who collects such scrap; whether every ordinary trader is caught is open, so the pack warns and does not block. Collection agents, recyclers and others covered must register before carrying on business, and registered ones must not deal with unregistered covered entities (`S-SCR-040`). Half-yearly return by 31 October, annual by 30 June (`S-SCR-041`). An importer of the scrap counts as a producer (`S-SCR-040`) |
| Weighbridge | Verification certificate with a valid-to date. Re-verification period from parameter `lm.reverify_months`, currently 12 months for this class, and again after repair or re-installation (`S-SCR-036`) |
| GST | Separate registration as deductor (`S-SCR-012`, `S-SCR-024`) |

## Branches, chains and franchises

Common forms are several yards under one registration, yards in different States, and collection agents who buy for the dealer. Franchising is rare (common practice, not sourced).

- Yards in one State under one GSTIN: stock moves on a delivery challan (`01-068`); margin is a yard dimension.
- Yards in different States: each registration has its own books for tax, and movements between them are supplies even without payment (`S-SCR-044`). See [multi-entity patterns](/multi-entity/patterns/).
- A collection agent buying on the dealer's behalf holds the dealer's money. The advance stays the dealer's asset until a purchase voucher and weighment accept the material.

## Reports owners and accountants expect

| Report | Question it answers | How often |
|---|---|---|
| Daily stock and rate position | What do I hold by grade and what is it worth today? | Daily |
| Lot margin | Did this lot make money after loss and freight? | Daily |
| Weighment register | Does every load have a voucher or invoice? | Daily |
| Weight difference by party and vehicle | Who is short, and how often? | Weekly |
| Yield and loss by grade | Is loss within norm? | Weekly |
| Supplier advance ageing | Whose money is stuck? | Weekly |
| Reverse charge register | Is each inward supply self-invoiced and paid? | Monthly |
| Section 51 register | Contract value, deduction, deposit and GSTR-7 | Monthly |
| Supplier compliance exposure | Credit at risk by supplier status | Before payment and monthly |
| TCS register and declarations | Collected, deposited, declarations held | Monthly and quarterly |
| Cash limit exceptions | Which payments or receipts crossed a limit? | Daily |
| EPR quantity and certificate ledger | Processed, certificates generated, sold, balance, expiry | Monthly and quarterly |

## Pain points and tools in use today

- Supplier default and fake invoicing put the buyer's credit at risk even where the buyer paid tax to the supplier (`S-SCR-022`).
- Scrap-yard products handle weighment, grading and deductions on a ticket (`S-SCR-025`, `S-SCR-026`).
- TallyPrime documents GST TDS on metal scrap as a separate registration, a journal entry and a filtered report (`S-SCR-024`).
- Daily rates move; the paper rate list and the billed rate drift apart (common practice, not sourced).

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| Scrap chart accounts | [core] · sector configuration | Chart overlay | Day one |
| Grade, supplier, vehicle and weighbridge fields | [core] · sector configuration | Field definitions | Day one |
| Weighment slip and weighbridge feed | [core] [module: inventory] · sector configuration | Document template, file map | Day one |
| Daily rate card | [core] · sector configuration | Register | Day one |
| Reverse charge, self-invoice, payment voucher | [core] · India statutory pack | Account bindings, rule-pack parameter | Day one |
| GST TDS both sides and GSTR-7 | [core] · India statutory pack, sector configuration | Account bindings, register | Day one |
| TCS and declarations | [core] · India statutory pack, sector configuration | Account bindings, register | Day one |
| Supplier compliance checks and IMS matching | [core] | Report, job template | Day one |
| Segregation and yield | [module: inventory] [module: manufacturing] | Account bindings, report | Next |
| Buyer claim handling | [core] · sector configuration | Register, account bindings | Next |
| EPR quantity and certificate ledger | [core] · India statutory pack, sector configuration | Register, report | Next |
| Portal return preparation for waste rules | [core] · India statutory pack, sector configuration | Report | Later |
| Weighbridge capture from scale hardware | [module: inventory] · sector configuration | File map | Next |

## Requirements

"Must" marks a requirement. Parameters live in [rule packs](/adaptability/rule-packs/). Each check names its level under the [flexibility principle](/product/flexibility-principle/); the entity may raise it. When a user, API caller or agent goes on past a check, the override is recorded and shown on the exception list.

### Weighment and lots

| Id | Requirement | Basis |
|---|---|---|
| SEC-SCR-R-001 | Each inward and outward load must have a weighment record with gross, tare, net, time, vehicle, weighbridge and operator. Net must be computed, not typed. A manual weight is flagged as manual. | `S-SCR-025` |
| SEC-SCR-R-002 | Payable weight must be kept apart from net weight, with each deduction stored by type, quantity or percentage, and reason. Weights keep three decimals in tonnes (one kg). | `S-SCR-026`; Design decision: a dispute is settled from the deductions |
| SEC-SCR-R-003 | Where the gap between the supplier's document weight and our net exceeds `scrap.weight_tolerance`, the system must warn and offer to hold the difference as a claim. | Design decision: tolerance is commercial |
| SEC-SCR-R-004 | A weighment with no purchase, sale or transfer by day close must appear on the exception list; the same weighment must never be posted twice. | Design decision: firm point, an event is counted once |
| SEC-SCR-R-005 | Using a stored tare older than `scrap.tare_age_days` must warn. | Design decision: stale tare changes the payable amount |
| SEC-SCR-R-006 | A weighbridge past its re-verification date (`lm.reverify_months`), or repaired or re-installed since, must raise a warn check on each slip that states that the rules require re-verification before it is used in a transaction. The load is still recorded. [India] | `S-SCR-036` |
| SEC-SCR-R-007 | Grade may be changed after weighment only by a new grading entry that keeps the earlier one. | Design decision: firm point, correction by new entry |

### Rates and pricing

| Id | Requirement | Basis |
|---|---|---|
| SEC-SCR-R-008 | Buy and sell rates must be held by grade, location and effective time, and each document must store the rate used and its source. | Design decision: rates move within a day |
| SEC-SCR-R-009 | A rate on a document outside `scrap.rate_band` around the card must ask for a reason. | Design decision: owner control without blocking |
| SEC-SCR-R-010 | A provisional price must be markable; fixing the final price must create a linked debit or credit note with GST and TCS on the difference. [India] | `01-069` |
| SEC-SCR-R-059 | The system must hold open purchase and sale contracts by grade with quantity, rate (fixed or provisional) and delivery date, and reduce each as loads are weighed against it. The daily position report must show, by grade: stock in hand at cost and at today's rate, quantity bought but not yet received, quantity sold at a fixed rate but not yet dispatched, and the net uncovered quantity with its gain or loss at today's rate. A fixed-rate sale contract that takes the uncovered quantity of a grade below zero is a check at level inform. | Design decision: margin is made or lost on the open position, which the owner otherwise carries in his head; common practice, not sourced |
| SEC-SCR-R-011 | A missing day rate must not stop a purchase: the voucher takes the last rate, marked provisional, with an exception. | Design decision: rule F6 |

### Purchases from unregistered sellers

| Id | Requirement | Basis |
|---|---|---|
| SEC-SCR-R-012 | The reverse charge test must use supplier registration status, buyer registration, HSN and date of supply, from `gst.rcm.goods`. [India] | `S-SCR-003`, `S-SCR-004` |
| SEC-SCR-R-013 | For each reverse charge inward supply the system must create the self-invoice with its own series and, on payment, the payment voucher. [India] | `S-SCR-013`, `S-SCR-014` |
| SEC-SCR-R-014 | A self-invoice not issued within `gst.rcm.self_invoice_days` of receipt must warn and state the interest and penalty exposure. [India] | `S-SCR-015`, `01-338` |
| SEC-SCR-R-015 | Reverse charge liability must post by component and be proposed for payment from cash, not from credit. Changing the proposal to use credit is a check at level warn that says the law requires cash and the portal will not accept the set-off. [India] | `01-232` |
| SEC-SCR-R-016 | A supplier without a stated registration status must be treated as unregistered for the computation, marked for confirmation. | Design decision: rule F6, tax is not missed |
| SEC-SCR-R-060 | An advance to a supplier or collection agent must record what it is for (expected grade, quantity or value, and date) where known, and be adjusted against the purchase vouchers of that party in date order by default. The advance ageing must show, per party, the advance outstanding, the days since the last delivery and the value delivered since the advance. A further advance to a party whose earlier advance is older than `scrap.advance_age_days` with no delivery is a check at level warn. | Design decision: advances that are never delivered against are the trade's commonest bad debt; common practice, not sourced |
| SEC-SCR-R-017 | The seller's identity reference and bank details must be capturable on the first purchase, with access limited by role. A missing item is a warn check. | Design decision: traceability of cash-heavy buying; access rights are firm |

### GST deduction at source

| Id | Requirement | Basis |
|---|---|---|
| SEC-SCR-R-018 | The system must track value by contract (order, agreement or, where none, invoice) and apply deduction when the value passes `gst.tds.contract_threshold`. A stated value above the limit is covered from the first bill; a running order is covered from the bill that crosses, with a warning listing earlier bills, unless the adviser's setting catches them up. [India] | `S-SCR-006`, `S-LGS-009`; Design decision: catch-up treatment is an entity setting |
| SEC-SCR-R-019 | Deduction must be computed on value excluding GST and cess, at `gst.tds.rate`, split by the place of supply. [India] | `S-SCR-007`, `S-SCR-009` |
| SEC-SCR-R-020 | The three-State exception must be computed and shown with the reason for no deduction. [India] | `S-SCR-008` |
| SEC-SCR-R-021 | A payment to a covered supplier without the due deduction must warn, showing the amount and the deposit date. [India] | `S-SCR-001`, `S-SCR-010` |
| SEC-SCR-R-022 | A GSTR-7 working must list every deduction by supplier GSTIN and tie to the liability account, and be due from `gst.tds.return_due_day`. [India] | `S-SCR-011` |
| SEC-SCR-R-023 | As supplier, the system must hold expected deductions as recoverable and move them to the cash ledger only on the portal record. [India] | `01-187` |
| SEC-SCR-R-024 | An entity that buys covered goods with no deductor registration recorded must see an exception that names the registration needed. [India] | `S-SCR-012` |

### TCS, purchase TDS and cash limits

| Id | Requirement | Basis |
|---|---|---|
| SEC-SCR-R-025 | TCS must be computed at `it.tcs.scrap_rate` by date on items flagged as scrap for income-tax, on the base in `it.tcs.scrap_base`, which defaults to the amount including GST. Changing the base, or switching collection off for a trader, is a check at level warn that says the law is not settled. [India] | `04-365`, `02-268`, `02-288`, `S-LIT-007`, `S-LIT-008` |
| SEC-SCR-R-026 | A valid buyer declaration (resident buyer, use in manufacture, processing or power, not trading) must suppress TCS, be dated and held, and appear on the forwarding list due by `it.tcs.declaration_forward_day`. Where TCS is suppressed, the purchase TDS test of R-027 must be run again for that buyer. [India] | `02-085`, `S-SCR-023` |
| SEC-SCR-R-027 | A line must not carry both purchase TDS and TCS on the same value; the system must choose by `02-043` and show the choice. [India] | `02-043` |
| SEC-SCR-R-028 | For a buyer without a valid PAN the tax engine must compute TCS at the higher rate in `it.tcs.no_pan_rule`, and the missing PAN must raise a warn check. [India] | `02-113` |
| SEC-SCR-R-029 | A cash or non-qualifying payment that takes a payee's day total above `it.cash.expense_limit` must ask for a reason and mark the amount for disallowance review. [India] | `02-139` |
| SEC-SCR-R-030 | A cash receipt that reaches `it.cash.receipt_limit` by day, transaction or occasion must warn and name the penalty provision. [India] | `02-137` |
| SEC-SCR-R-031 | Splitting a payment across vouchers, yards or users must not reset the day total for a payee identified by PAN or party record. | `02-139` |

### Supplier and credit risk

| Id | Requirement | Basis |
|---|---|---|
| SEC-SCR-R-032 | Before payment the system must show the supplier's registration status with the date checked. A cancelled or suspended status asks for a reason. A status the portal has not returned shows as not checked. [India] | `S-SCR-022`; Design decision: firm point, outside answers are not invented |
| SEC-SCR-R-033 | A bill absent from GSTR-2B must be held as credit not yet available, with an optional hold on the tax part of the payment. [India] | `S-SCR-022`, `08-249` |
| SEC-SCR-R-034 | The system must run the rule 37A list after `gst.itc.r37a_cutoff`, post reversals on approval and track reclaim. [India] | `S-SCR-021` |
| SEC-SCR-R-035 | The 180-day unpaid list must exclude reverse charge supplies. [India] | `01-225` |
| SEC-SCR-R-036 | Where the cash-payment restriction (`gst.r86b`) applies to a month, the proposed set-off must not use credit beyond the limit unless an exception is recorded, and the 3B working must show the minimum cash amount and the exception claimed. [India] | `S-SCR-020`, `01-237` |
| SEC-SCR-R-037 | A credit block notified on the portal must be recorded against the ledger balance so that available credit is not overstated. [India] | `11-099` |
| SEC-SCR-R-038 | Every inward lot must be traceable to weighment, vehicle, e-way bill where one exists, and bank payment, and export as one evidence bundle. | Design decision: proof of receipt of goods |

### Stock, processing and loss

| Id | Requirement | Basis |
|---|---|---|
| SEC-SCR-R-039 | A segregation entry must consume an input lot and produce graded lots and loss; input weight must equal output plus loss. | Design decision: material balance |
| SEC-SCR-R-040 | Cost must be shared by the chosen basis; the shares must add to the input cost exactly, with the rounding difference on the largest share. | Design decision: firm point, the journal balances |
| SEC-SCR-R-041 | Loss above `scrap.normal_loss_pct` must be proposed as abnormal loss with an input credit reversal working for review. No reversal is proposed on loss within the norm. [India] | `S-LGS-106`; Design decision: reversal on lost or destroyed goods needs the accountant's judgement |
| SEC-SCR-R-042 | Month-end valuation must compute stock at the lower of cost and net realisable value by grade from the rate card and propose the write-down; closing without it must ask for a reason. | `04-052` |

### Sales and documents

| Id | Requirement | Basis |
|---|---|---|
| SEC-SCR-R-043 | A tax invoice must show TCS as a separate line after tax and print the reverse charge flag where it applies. [India] | `01-064` |
| SEC-SCR-R-044 | When consignment value including tax exceeds `ewb.threshold`, an e-way bill must be prepared before movement; for an unregistered inward supply the buyer's side prepares it. [India] | `S-SCR-016`, `S-SCR-017` |
| SEC-SCR-R-045 | Dispatch without a required e-way bill or e-invoice must warn that the movement or document is not compliant; the number comes only from the portal. [India] | `S-SCR-016`, `07-130` |
| SEC-SCR-R-056 | For a buyer covered by e-invoicing, a reverse charge self-invoice dated on or after 1 January 2027 must be sent for an invoice reference number; until the portal returns one it shows as pending on the exception list, and the number is never invented. [India] | `S-SCR-038`, `07-161` |
| SEC-SCR-R-046 | A buyer's weight or grade claim must be recorded against the invoice and settled by a linked note or rejected with a reason. | `01-069` |
| SEC-SCR-R-047 | A buyer's rejection of our credit note on the portal must raise an exception showing the tax effect. [India] | `01-259`; Design decision: a rejected note changes our tax liability |

### Recyclers

| Id | Requirement | Basis |
|---|---|---|
| SEC-SCR-R-048 | A quantity ledger by waste category must record inward, processed, output and residue in tonnes, tied to invoices with HSN and GSTIN. [India] | `S-SCR-028`, `S-SCR-032` |
| SEC-SCR-R-049 | Purchase from or sale to a party without the required portal registration must warn and name the rule. [India] | `S-SCR-027` |
| SEC-SCR-R-050 | Processed quantity above installed capacity must warn that no certificate can be generated for the excess. [India] | `S-SCR-033` |
| SEC-SCR-R-051 | Certificates must be held in units by category and year with expiry; quantity and status come only from the portal or an import of it. [India] | `S-SCR-029`; Design decision: firm point, outside answers are not invented |
| SEC-SCR-R-052 | Return due dates must be calendar obligations from `epr.return_due` per waste stream, with any notified extension held as a dated entry. [India] | `S-SCR-028`, `S-SCR-031`, `S-SCR-032`, `S-SCR-041` |
| SEC-SCR-R-053 | A certificate price entered outside the notified band must warn that the rules require the exchange price to be within it. [India] | `S-SCR-030` |
| SEC-SCR-R-057 | For non-ferrous metal scrap, an entity that collects, recycles, refurbishes or imports it with no portal registration recorded, or a registered entity dealing with an unregistered covered party, must warn and name the rule. [India] | `S-SCR-040` |

### Set-up and agents

| Id | Requirement | Basis |
|---|---|---|
| SEC-SCR-R-054 | Every dated change in this trade must be a rule-pack entry, so that a document dated 31 October 2026 and one dated 1 November 2026 compute differently. [India] | `S-SCR-001`, `S-SCR-003` |
| SEC-SCR-R-058 | An event must be counted once: one supply carries either forward charge or reverse charge; a contract value bears GST TDS once, including in catch-up; one rupee of input credit is in one state (available, held back, reversed to cost) so that rules 37, 37A, a credit block and a loss reversal cannot reverse it twice; a buyer claim reduces stock or the supplier balance once, whether settled by note or write-off; tax already refunded by note is not also left claimable. | Design decision: firm point, an event is counted once |
| SEC-SCR-R-055 | An agent may prepare vouchers from weighment slips and match notes, and must leave supplier master changes and payments for a person to approve. | Design decision: separation of duties |

## Edge cases and scenarios

| No. | Situation | Treatment |
|---|---|---|
| 1 | Plastic scrap bought from an unregistered person on 31 October 2026, paid on 5 November | Receipt on 31 October fixes the time of supply (`S-SCR-039`), which is before the entry starts (`S-SCR-003`). The default is no reverse charge under it; record the receipt evidence and let the accountant confirm |
| 2 | One contract of ₹4,00,000 delivered in four loads of ₹1,00,000 | Contract value passes ₹2,50,000 (`S-SCR-006`); deduct. The test is on the contract, not the bill, and each load bears the deduction once |
| 3 | Supplier in State A, goods delivered in State A, buyer registered in State B | No deduction (`S-SCR-008`); show the reason |
| 4 | An unregistered seller of metal scrap crosses the registration threshold and registers mid-month | Supplies before the effective date stay under reverse charge; after it, his invoice carries tax and deduction applies |
| 5 | Buyer weighs 150 kg less and the supplier refuses a credit note | Keep the bill; put the value in claims pending; the owner writes it off (J7 form) with the credit reversal the accountant decides |
| 6 | ₹18,000 paid in cash to one person on one day in two vouchers | Both save; second asks for a reason; ₹18,000 goes to the disallowance review list (`02-139`) |
| 7 | Sale return of scrap after the month, after the rate has fallen | Credit note at the original invoice rate, linked (`01-069`); stock returns at original cost and the month-end write-down handles the fall |
| 8 | Supplier's registration is cancelled after we paid | Keep the books unchanged; raise exposure with invoices, weighments and bank proof; reversal only by a new entry on the accountant's decision |
| 9 | Supplier files GSTR-3B after we reversed under rule 37A | Reclaim in a later period and clear the held-back account (`S-SCR-021`) |
| 10 | Buyer gives the manufacturing declaration after TCS was already billed | Do not edit the invoice. Issue a note or adjustment as the accountant decides; record the declaration date |
| 11 | Recycler's certificate expires unsold | No journal unless a cost was capitalised; show the lost quantity |
| 12 | Vehicle carries two sellers' material on one weighment | Split into two lots with apportioned weights and a note; the weighment is counted once |
| 13 | Weighbridge software sends the same slip twice after a network fault | The second is recognised by bridge and slip number and not posted |
| 14 | Rates entered in tonnes on one voucher and kg on another | A warn check compares against the rate card and shows the converted rate |
| 15 | Composition dealer is offered an inter-State sale | Warn that the scheme does not allow it (`01-015`); the user decides |

## Not verified and open questions

- Whether the TCS base for scrap includes GST is not settled, and the pack defaults to including it (unsettled law).
- Whether a trader who did not generate the scrap must collect TCS is not settled, and the pack defaults to collecting (unsettled law).
- Whether GST deduction reaches back to payments made before a running order crossed ₹2,50,000, and how contracts older than 1 November 2026 are treated, is not stated in any text found (needs adviser).
- Whether an ordinary non-ferrous trader is a "collection agent" that must register is open on the wide definition (needs adviser).
- The GST classification and rate for a sale of EPR certificates has no circular behind it, and the default is 18% (needs adviser).
- Keeping input credit on normal melting or segregation loss is a reading of the Act, not a circular (needs adviser).
- Return dates for 2025-26 under the plastic, battery and other waste rules were extended more than once according to secondary reports, so each date must be checked on the central portal (needs live access).
- The 2026 plastic waste amendments and the non-ferrous conversion factors were not read in an official text and are loaded as dated values (needs live access).
- Weighbridge enforcement practice, State e-way bill limits other than Delhi's and State levies are State parameters (State-specific).

## Verification

Checked on 27 December 2026 by a second reviewer. 36 statutory claims were re-opened: 33 confirmed, 3 corrected, none left unconfirmed. Claims S-SCR-040 to S-SCR-044 were added. Two-digit claims from earlier research were not re-opened.

Corrections that changed a figure or status:

- GSTR-7 due-date rule: effective 1 November 2024, not 8 October 2024 (`S-SCR-011`).
- E-waste certificate price band: effective 8 March 2024, not 1 March 2024 (`S-SCR-030`).
- CGST (Amendment) Bill, 2026: passed Lok Sabha on 24 December 2026, not merely introduced (`S-SCR-037`).

Reviewed on 28 December 2026: J2, J3, J4 and J8 were recomputed with TCS on the amount including GST, and J11 now carries GST. The official notifications of 27 October 2026 were read for the five waste categories, so the earlier reliance on third-party copies is closed. One claim was added (`S-SCR-045`). Import duty on scrap is taken from the bill of entry, not from a rate on this page.

## Sources

The claims file beside this page's research notes holds each link, locator and quotation. Claims with two-digit prefixes come from the earlier research files.

### Primary

- [Notification 07/2026-Central Tax, hosted copy](https://www.caalley.com/gst26/cgst-notification-07.pdf)
- [Notification 06/2026-Central Tax, hosted copy](https://caalley.com/gst26/cgst-notification-06.pdf)
- [Notification 04/2026-Central Tax (Rate), hosted copy](https://caalley.com/gst26/cgst-rate-notification-04.pdf)
- [57th GST Council recommendations](https://gstcouncil.gov.in/sites/default/files/2026-10/press_release.pdf)
- [Notification 25/2024-Central Tax](https://gstcouncil.gov.in/sites/default/files/2024-10/ct-25-2024.pdf) and [06/2024-Central Tax (Rate)](https://gstcouncil.gov.in/sites/default/files/2024-10/ctr-06-2024.pdf)
- [CGST Act as amended to August 2021](https://cbic-gst.gov.in/pdf/CGST-Act-Updated-31082021.pdf)
- [CGST Rules, 2017, 2020 compilation](https://cbic-gst.gov.in/pdf/01072020_CGST-Rules-2017-Part-A-Rules.pdf)
- [Notification 20/2024-Central Tax](https://gstcouncil.gov.in/sites/default/files/2024-10/ct-20-2024.pdf) and [94/2020-Central Tax](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-94-central-tax-english-2020.pdf)
- [Consolidated GST rate chart, West Bengal](https://comtax.wb.gov.in/GST/GST_PPU/CONSOLIDATED%20GST%20RATE%20CHART%20OF%20GOODS_20260416.pdf)
- [Form 127 user manual](https://www.incometax.gov.in/iec/foportal/newformpage/forms/form127-UM?mobile-app=1)
- [E-Waste (Management) Rules, 2022](https://andamannicobar.gov.in/admin-pannel/pressupload/1780374771_The%20E-Waste(Management)%20Rules-2022.pdf) and [2024 amendment](https://tnpcb.gov.in/owems/pdf/regulations/EwasteRules2022_AmendMar24.pdf)
- [Plastic packaging EPR guidelines, 2022](https://tnpcb.gov.in/owems/pdf/regulations/4th%20Amendment%20(EPR%20guidelines)%20Feb%202022.pdf)
- [Battery Waste Management Rules, 2022](https://thc.nic.in/Central%20Governmental%20Rules/Battery%20Waste%20Management%20Rules,%202022.pdf)
- [Hazardous and Other Wastes Amendment Rules, 2025](https://moef.gov.in/storage/tender/1751520898.pdf)
- [Notification 26/2022-Central Tax](https://gstcouncil.gov.in/sites/default/files/2024-05/ct26-2022.pdf)

### Product documentation

- [TallyHelp: GST TDS on metal scrap](https://help.tallysolutions.com/?p=172850)
- [RaftLabs: scrap yard software](https://www.raftlabs.com/services/scrap-yard-management)
- [ECOSIRE: scrap recycling add-on](https://ecosire.com/apps/erpnext/erpnext-scrap-recycling)

### Secondary

- [Taxmann on rule 37A](https://www.taxmann.com/post/blog/analysis-understanding-rule-37a-and-gstn-advisory/)
- [CAclubindia on the Supreme Court order](https://www.caclubindia.com/judiciary/supreme-court-affirms-the-constitutional-validity-of-section-16-2-c-of-the-cgst-act-no-itc-to-the-recipient-unless-the-supplier-actually-deposits-tax-to-the-government-6047.asp)
- [SCC Times on non-ferrous EPR](https://www.scconline.com/blog/post/2025/07/04/hazardous-waste-management-rules-epr-amendment-2025/) and [Down To Earth](https://www.downtoearth.org.in/waste/indias-new-epr-framework-for-non-ferrous-metals-strong-foundation-modest-ambition)
- [Legal Metrology (General) Rules, rule 27, Indian Kanoon copy](https://indiankanoon.org/doc/67045693/)
- [ICAI GST newsletter, July 2026](https://d348t3gez84jj8.cloudfront.net/download/pdf26/Legal%20Updates%20July%202026.pdf)
- [TaxGst.in on the GST amendment Bills](https://taxgst.in/gst-amendment-bills-passed-lok-sabha-2026/)
- [PRS summary of the CGST (Amendment) Bill, 2026](https://prsindia.org/files/bills_acts/bills_parliament/2026/Summary_CGST_(A)_Bill_2026.pdf)
