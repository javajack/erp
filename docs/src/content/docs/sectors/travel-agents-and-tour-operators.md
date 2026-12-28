---
title: "Travel agents and tour operators"
description: "What the platform must do for air-ticketing agents, tour operators, hotel and holiday booking agents, visa and forex facilitators, online travel agents and consolidators in India."
sidebar:
  order: 19
---

[pack] SEC-TRV requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. See [operation owners](#what-the-pack-contains) for [module: trade], [module: assets and projects]. Apply the [layer map](/product/layer-map/) across channels.

This sector pack sits on the finance core. It adds account bindings, master fields, document templates, parameter references, registers and reports. It does not change the kernel. The law is stated as at 28 December 2026. Points that are still open are listed under [Not verified and open questions](#not-verified-and-open-questions).

Terms used on this page:

| Term | Meaning |
|---|---|
| File | One booking or tour, with all its sales, costs, receipts and payments |
| BSP | Billing and Settlement Plan: IATA's system through which accredited agents pay airlines |
| IATA agent | An agent accredited by the International Air Transport Association to issue airline tickets |
| Consolidator | An agent that issues tickets on behalf of smaller sub-agents |
| ADM and ACM | Agency debit memo and credit memo raised by an airline (`S-TRV-036`) |
| PLB | Productivity-linked bonus an airline or supplier pays on volume |
| Pure agent | A supplier who pays a third party for the customer and recovers only the actual amount (`S-TRV-005`, `S-TRV-006`) |
| Basic fare | The part of the air fare on which the airline normally pays commission (`S-TRV-002`) |
| LRS | Liberalised Remittance Scheme: the route for residents to send money abroad |
| TCS | Tax collected at source under income tax |
| ECO | Electronic commerce operator: an app or site through which others sell |

## Who this covers

The size and staffing columns are common practice, not sourced.

| Sub-type | Typical structure | Who keeps the books | Accountant visits |
|---|---|---|---|
| IATA ticketing agent | One or a few offices, corporate clients on credit | In-house accounts team | Continuous |
| Non-IATA or sub-agent | Single office, buys through a consolidator or portal | Owner | Monthly |
| Consolidator | Head office and branches, many sub-agents | Accounts department | Continuous |
| Domestic and outbound tour operator | Owner-managed, seasonal | Accounts clerk | Monthly |
| Inbound tour operator | Foreign clients, foreign currency | Accounts team | Monthly |
| Hotel and holiday booking agent | Small office or home-based | Owner | Monthly or quarterly |
| Visa and forex facilitator | Counter business | Clerk | Monthly |
| Online travel agent | Platform with gateway collections | Finance team | Continuous |

## How money moves

~~~mermaid
flowchart TD
  Q[Enquiry and quote] --> A["Advance from customer"]
  A --> B["Bookings: airline, hotel, transport, visa"]
  B --> S["Supplier deposits, credit and BSP"]
  B --> I["Invoice and service fee"]
  I --> R["Receipts: cash, bank, card, UPI, credit"]
  S --> P["Supplier and BSP payments"]
  I --> X["Cancellation, refund, change"]
  R --> C["File closure and margin"]
  P --> C
  C --> M["Month end: commission, TCS, TDS, GST returns"]
~~~

| Finance event | Source document | How often | Who does it |
|---|---|---|---|
| Ticket sale | Ticket, agent invoice | Many times a day | Counter or consultant |
| BSP settlement | BSP billing report | On the agent's cycle | Accounts |
| Airline commission and bonus | Commission statement, credit memo | Cycle or quarterly | Accounts |
| Debit memo | ADM | As raised | Accounts, ticketing |
| Tour advance | Booking form, receipt voucher | As booked | Consultant |
| Supplier deposit or top-up | Bank advice, supplier statement | Often | Accounts |
| Supplier invoice or voucher | Hotel, transport, land operator bill | Per file | Operations |
| Cancellation and refund | Supplier refund note, credit note | Daily in season | Consultant, accounts |
| Foreign remittance | Bank forex advice, Form A2 | Per payment | Accounts |
| TCS and TDS deposit and statements | Challans, statements | Monthly and quarterly | Accounts |

## Masters and documents

### Fields beyond the core

| Master | Field | Why |
|---|---|---|
| Customer | GSTIN, PAN, residency, foreign-tourist flag, passport reference, credit limit and period, billing type (agent fee, package) | GST, TCS, exemption, credit |
| Supplier | Type (airline, BSP, consolidator, hotel, land operator, portal, visa agency), GSTIN, country, currency, settlement cycle, deposit account | Reverse charge, reconciliation |
| Airline | Numeric and IATA code, commission rule, bonus slabs, GSTIN by State | Ticket accounting |
| Service item | SAC, tax method (deemed value, actual, package, pass-through), agent or principal flag | Tax and revenue |
| File | Destination (domestic, overseas, inbound), travel dates, days in and outside India, travellers, sales and cost lines | Margin, TCS, exemption |
| Ticket | Ticket number, record locator, sector, basic fare, taxes, total, domestic or international, issue and travel date, status | BSP matching |
| Organisation | IATA code, BSP cycle, money changer licence, chosen valuation method by year for forex | Parameters |

### Documents and what must print

| Document | When | Must show |
|---|---|---|
| Agent tax invoice for ticketing | Each sale or periodic for a corporate | Ticket number, traveller, sector, fare as pass-through, taxable value and method, GST |
| Tour package tax invoice | Package sale | For the 5% rate: that it is inclusive of accommodation and transportation and is the gross amount of the tour (`S-TRV-008`) |
| Service fee invoice | Fee separate from fare | SAC, value, GST |
| Pure agent disbursement lines | Visa, government fees | Separately shown actual amounts (`S-TRV-005`) |
| Receipt voucher | Advance (`01-066`) | Amount, rate, tax, place of supply |
| Refund voucher | Advance returned before invoice (`S-TRV-025`) | Receipt reference (`01-067`) |
| Credit note | Cancellation after invoice (`S-TRV-028`) | Original invoice reference |
| Self-invoice | Import of services and other reverse charge | Core fields; e-invoice reporting from 1 January 2027 for covered taxpayers (`01-309`) |
| TCS certificate | Overseas tour package | Due 15 days after the TCS statement due date (`02-103`) |

The airline's own tax invoice carries the fare GST. A corporate that wants credit for that tax needs its GSTIN on the airline booking; the agency must capture it at booking (common practice, not sourced).

## Accounting treatment

### Agent or principal

A business that controls a service before passing it to the customer is a principal and records the gross amount; one that only arranges it records its fee or commission (`S-TRV-039`). Under AS 9, agency revenue is the commission (`04-059`).

| Business line | Pack default | Revenue |
|---|---|---|
| Airline ticket sold as agent | Agent | Commission, bonus, service fee |
| Hotel room booked in the hotel's name | Agent | Commission or fee |
| Tour package sold in own name | Principal | Gross package price |
| Visa fee paid for the customer | Pure agent | Service fee only |
| Rooms or seats bought in advance at own risk and resold | Principal | Gross price |

The default is set per service item and reviewed by the accountant.

Recognise package revenue when the tour is performed, or by stage for long tours (AS 9 service methods, `04-085`). The GST on the advance falls earlier (`S-TRV-024`).

### Chart-of-accounts overlay

| Account | Core group | Use |
|---|---|---|
| Customer advances for bookings | Current liabilities | Net of GST |
| BSP payable control | Current liabilities | Fares collected, net of credits |
| Airline and supplier pass-through | Current liabilities | Amounts held for others |
| Supplier deposits and wallets | Current assets | Prepaid balances by supplier |
| Refunds receivable from suppliers | Current assets | Cancelled, not yet refunded |
| Refunds payable to customers | Current liabilities | Approved, not yet paid |
| TCS payable | Current liabilities | Collected on overseas packages |
| TDS receivable | Current assets | Deducted by airlines and clients |
| Commission, bonus, service fee, cancellation income | Revenue from operations | Each separate |
| Tour package revenue: domestic, outbound, inbound, exempt portion | Revenue from operations | Separate for GST |
| Tour direct costs | Direct expenses | By file |
| ADM expense and recoveries | Direct expenses | Debit memos |
| Foreign exchange gain or loss | Other income or finance cost | Rate differences |
| GST not creditable | Indirect expenses | Lost credit |

Dimensions: file, branch, consultant, sub-agent, airline, destination type. Inventory is not used except for blocked rooms or seats bought at risk, which are tracked as prepayments by file.

### Worked journals

Rates and amounts are examples. Intra-State supply is assumed unless stated.

**1. Domestic ticket on the deemed-value method: fare ₹12,000 with basic fare ₹10,000; agent's value ₹500; GST 18%; airline commission ₹300 with 2% deducted**

| Event and account | Debit | Credit |
|---|---:|---:|
| Sale: Customer | 12,090.00 | |
| Sale: BSP payable | | 12,000.00 |
| Sale: Output CGST | | 45.00 |
| Sale: Output SGST | | 45.00 |
| Commission: BSP payable | 294.00 | |
| Commission: TDS receivable | 6.00 | |
| Commission: Commission income | | 300.00 |

This entry treats the airline's basic commission on the same booking as inside the deemed value. Rule 32(3) values the booking service and does not name commission, and the point is disputed, so it is a setting with a warning. If the entity switches it to taxed at 18%, the commission lines become BSP payable 348, TDS 6, commission income 300, CGST 27 and SGST 27, and journal 2 settles 11,652.

**2. BSP settlement of the same ticket**

| Account | Debit | Credit |
|---|---:|---:|
| BSP payable | 11,706.00 | |
| Bank | | 11,706.00 |

**3. Same sale on actual value: service fee ₹500 and commission ₹300, each with 18% GST**

| Event and account | Debit | Credit |
|---|---:|---:|
| Sale: Customer | 12,590.00 | |
| Sale: BSP payable | | 12,000.00 |
| Sale: Service fee income | | 500.00 |
| Sale: Output CGST | | 45.00 |
| Sale: Output SGST | | 45.00 |
| Commission: BSP payable | 348.00 | |
| Commission: TDS receivable | 6.00 | |
| Commission: Commission income | | 300.00 |
| Commission: Output CGST | | 27.00 |
| Commission: Output SGST | | 27.00 |

**4. Productivity bonus ₹50,000 plus 18% GST received by bank with 2% deducted**

| Account | Debit | Credit |
|---|---:|---:|
| Bank | 58,000.00 | |
| TDS receivable | 1,000.00 | |
| Bonus income | | 50,000.00 |
| Output CGST | | 4,500.00 |
| Output SGST | | 4,500.00 |

**5. Debit memo of ₹1,000 for a fare error**

| Account | Debit | Credit |
|---|---:|---:|
| ADM expense | 1,000.00 | |
| BSP payable | | 1,000.00 |

**6. Domestic package ₹1,00,000 plus 5%: advance ₹31,500, then invoice**

| Event and account | Debit | Credit |
|---|---:|---:|
| Advance: Bank | 31,500.00 | |
| Advance: Customer advances | | 30,000.00 |
| Advance: Output CGST | | 750.00 |
| Advance: Output SGST | | 750.00 |
| Invoice: Customer advances | 30,000.00 | |
| Invoice: Customer | 73,500.00 | |
| Invoice: Tour package revenue | | 1,00,000.00 |
| Invoice: Output CGST | | 1,750.00 |
| Invoice: Output SGST | | 1,750.00 |

Journal 6 credits revenue at invoice, which is right only when the tour is performed in the same period. Where the invoice is raised before travel, the credit goes to tour revenue billed in advance (a liability) and moves to revenue on the travel date, as SEC-TRV-R-046 says.

**7. Hotel deposit ₹50,000; hotel bill ₹40,000 plus 5% GST that is not creditable**

| Event and account | Debit | Credit |
|---|---:|---:|
| Deposit: Supplier deposits | 50,000.00 | |
| Deposit: Bank | | 50,000.00 |
| Bill: Tour direct costs | 42,000.00 | |
| Bill: Supplier deposits | | 42,000.00 |

**8. Outbound package ₹2,00,000 plus 5% to a resident individual, TCS 2% on the amount billed**

| Account | Debit | Credit |
|---|---:|---:|
| Customer | 2,14,200.00 | |
| Tour package revenue: outbound | | 2,00,000.00 |
| Output CGST | | 5,000.00 |
| Output SGST | | 5,000.00 |
| TCS payable | | 4,200.00 |

TCS is worked here on the amount including GST. The Act speaks of the amount payable by the buyer (`S-LIT-007`), but no official text settles whether GST belongs in it. Including GST is the default, held in the same parameter as other collections, and changing it gives a warning.

**9. Foreign hotel bill booked at ₹84,000 and paid at ₹85,000**

| Account | Debit | Credit |
|---|---:|---:|
| Foreign hotel payable | 84,000.00 | |
| Foreign exchange loss | 1,000.00 | |
| Bank | | 85,000.00 |

No GST reverse charge arises: the place of supply is where the hotel is, outside India (`S-TRV-017`, `S-TRV-019`).

**10. Overseas booking-platform charge ₹20,000 under reverse charge, credit not available**

| Account | Debit | Credit |
|---|---:|---:|
| Platform charges | 20,000.00 | |
| GST not creditable | 3,600.00 | |
| Foreign supplier | | 20,000.00 |
| Reverse charge IGST payable | | 3,600.00 |

**11. The domestic package in journal 6 is cancelled after full payment; ₹10,000 plus 5% is retained**

| Event and account | Debit | Credit |
|---|---:|---:|
| Credit note: Tour package revenue | 1,00,000.00 | |
| Credit note: Output CGST | 2,500.00 | |
| Credit note: Output SGST | 2,500.00 | |
| Credit note: Customer | | 1,05,000.00 |
| Charge: Customer | 10,500.00 | |
| Charge: Cancellation income | | 10,000.00 |
| Charge: Output CGST | | 250.00 |
| Charge: Output SGST | | 250.00 |
| Refund: Customer | 94,500.00 | |
| Refund: Bank | | 94,500.00 |

**12. Inbound tour of 5 days (3 in India, 2 in Nepal) sold to a foreign tourist for ₹1,00,000**

| Account | Debit | Credit |
|---|---:|---:|
| Customer | 1,03,000.00 | |
| Tour revenue: inbound taxable | | 60,000.00 |
| Tour revenue: inbound exempt | | 40,000.00 |
| Output CGST | | 1,500.00 |
| Output SGST | | 1,500.00 |

The exempt part is the lower of 40% by days and 50% of the price (`S-TRV-013`).

**13. Visa: government fee ₹8,000 as pure agent and service fee ₹1,000 plus 18%**

| Account | Debit | Credit |
|---|---:|---:|
| Customer | 9,180.00 | |
| Visa fee pass-through | | 8,000.00 |
| Service fee income | | 1,000.00 |
| Output CGST | | 90.00 |
| Output SGST | | 90.00 |

## GST

### Rates and values

| Supply | Parameter and current value | Claim |
|---|---|---|
| Tour operator service | gst.rate = 5%; credit only on input tour operator service | `S-TRV-007` |
| Agent support services (booking, fee, commission, visa help) | gst.rate = 18% | `S-TRV-010` |
| Air travel, economy | gst.rate = 5%, restricted credit (the airline's supply) | `S-TRV-011` |
| Air travel, other classes | gst.rate = 18% with credit from 22 September 2025 | `S-TRV-012` |
| Hotel room up to ₹7,500 a night | gst.rate = 5%; from 1 November 2026 the hotel may take limited credit for the same line of business | `01-273`, `01-278` |
| Hotel room above ₹7,500 | gst.rate = 18% | `01-275` |

The tour operator entry has one rate, 5%, with no input credit except on tour service bought from another tour operator (`S-LGS-027`). It has no second rate. Some guides treat an operator who takes credit as falling in the 18% support service entry, but no notification or circular says so. The pack therefore defaults to 5% without credit and does not list 18% as an ordinary choice. A user may still choose 18% with a reason, after a warning that the entry's text has no such option.

**Air travel agent valuation (rule 32(3)).** The agent may treat the value as 5% of basic fare for domestic bookings and 10% for international ones (`S-TRV-001`). It is an option. Otherwise value is the actual consideration. The [core] [tax registration record](/core/organisation-model/) keeps the method per year and the tax engine applies it consistently [decision OPUS-17]. When the method is chosen, a fee charged to the same passenger is part of the booking service and is shown as included in the deemed value (`S-LGS-077`). Productivity bonuses and incentives from airlines or reservation systems are paid by someone else for something else, so they are taxed separately at 18% by default, with a warning that the point is disputed.

**Money changing.** Value is the margin against the RBI reference rate (`S-TRV-003`), or on option the slab value: 1% up to ₹1 lakh with a ₹250 minimum, then ₹1,000 plus 0.5% up to ₹10 lakh, then ₹5,500 plus 0.1% of the amount above ₹10 lakh, with the value capped at ₹60,000 (`S-TRV-004`). This applies only where the business is itself authorised.

**Pure agent.** Exclude a disbursement only when authorised by the customer, shown separately, additional to own service and recovered at actual, with no title taken (`S-TRV-005`, `S-TRV-006`).

**Package bill.** The 5% rate needs the inclusive-gross bill wording (`S-TRV-008`, `S-LGS-028`). Common credit shared with 18% work is reversed as if the 5% service were exempt (`S-TRV-041`, `S-LGS-018`).

### Place of supply

| Case | Place of supply |
|---|---|
| Tour or agency service to a customer in India | Registered recipient's location; else address on record; else supplier (`S-TRV-015`), including outbound tours |
| Air ticket itself | Registered recipient's location; otherwise where the passenger embarks; if the ticket is for future use and embarkation is unknown, the general rule applies (`S-TRV-021`) |
| Foreign customer, default | Recipient's location (`S-TRV-016`) |
| Foreign tourist on a tour in India | Services needing physical presence are supplied where performed (`S-TRV-018`), so not an export |
| Intermediary for a foreign principal | Recipient's location since 30 March 2026, when the special intermediary rule was omitted (`01-287`, `S-TRV-042`) |
| Foreign hotel paid by an Indian operator | Outside India; not an import of service (`S-TRV-017`, `S-TRV-019`) |

Zero-rating an intermediary service as an export needs every export condition to be met; test each.

### Reverse charge, e-commerce and documents

- Services from a supplier outside India, with place of supply in India, attract reverse charge (`S-TRV-019`, `S-TRV-022`). Booking platforms and software are the usual cases. A foreign land operator's bill for an outbound tour is split by line. Hotel stays and events abroad are supplied where the hotel or event is, so they are outside India (`S-TRV-017`). A booking or arranging fee is supplied at the recipient's location since the intermediary rule was omitted on 30 March 2026 (`S-LGS-057`), so it is an import of service under reverse charge.
- Hotel rooms sold through an ECO are taxed in the operator's hands unless the hotel is liable to register (`S-TRV-040`).
- An ECO collects tax at source under GST from other sellers at 0.5% in total (`01-190`, `01-387`).
- E-invoicing applies above ₹5 crore turnover (`07-130`). From 1 January 2027 covered taxpayers also report self-invoices for import of services (`01-309`).
- A corporate buyer's credit on employees' vacation travel is blocked unless the travel is a legal duty (`S-TRV-027`).

### Returns

| Event | GSTR-1 | GSTR-3B |
|---|---|---|
| Fees, commission, packages | B2B or B2C tables, HSN summary | 3.1(a) (`01-388`) |
| Exempt part of inbound tour | Table 8 | 3.1(c) (`01-388`) |
| Advance without invoice | Table 11A, adjusted in 11B (`11-075`, `11-077`) | 3.1(a) |
| Cancellation | Credit note tables; time limit (`S-TRV-026`) | Reduces 3.1(a) |
| Import of services | Not an outward supply | 3.1(d) and, where allowed, credit (`01-239`) |
| Fare and visa pass-through | Not reported as own supply | Not reported |

## Income tax and other levies

| Matter | Provision | Rule |
|---|---|---|
| Overseas tour package | TCS under section 394 (old 206C(1G)) | 2% with no threshold; includes related travel, lodging and boarding (`02-083`). Paid over within seven days of the month end, or by 30 April for March (`S-LIT-027`) |
| Buyer already deducting tax | Same | No TCS where the buyer liable to deduct has deducted (`02-083`, `02-309`) |
| Exempt buyers | Section 402(6) | Listed public bodies and notified cases (`02-310`) |
| LRS remittance by an individual | TCS by the authorised dealer | Above ₹10 lakh a year: 2% education or medical, 20% other (`02-082`); not again where the tour seller collected (`02-309`) |
| TCS statement and certificate | Form 143 (old 27EQ) | `02-093`, `02-103` |
| Airline commission, bonus | section 393(1), Table 1(ii) (old 194H) | 2% above ₹20,000 (`02-025`), on the value without GST where GST is shown separately (`S-LIT-004`, continued by `S-LIT-002`) |
| Extra amount over net fare | Held to be commission by the Supreme Court in 2022 (`S-TRV-029`) | Airline's duty; record it |
| Sales through a platform | section 393(1), Table 8(v) (old 194O) | 0.1% of gross (`02-046`) |
| Professional fees, contracts | sections per table (old 194J, 194C) | `02-040`, `02-038` |
| Cash | section 186 (old 269ST) | No receipt of ₹2,00,000 or more in cash from a person in a day, per transaction or occasion (`02-137`) |

Remittances: a resident individual's LRS limit is USD 2,50,000 a financial year (`S-TRV-030`), and overseas tour hotel costs fall within it (`S-TRV-031`).

## Licences, registers and regulators

| Item | Effect on software |
|---|---|
| IATA accreditation | Store code and remittance cycle |
| Money changing | No fresh full-fledged money changer applications under the 2026 regulations (`S-TRV-032`); store licence number and expiry; franchisee arrangements must end within two years of the regulations coming into force (`S-TRV-032`), so record the arrangement end date |
| GST records | Keep 72 months from the annual return due date (`S-TRV-043`) |
| Forex documents for tours | Keep the remittance application and traveller PAN with the file |
| Tour operator recognition | Optional schemes; store number for printing (common practice, not sourced) |

### BSP settlement

- The IATA rule for twice-monthly markets: days 1 to 15 are remitted by month end, the rest by the 15th of the next month (`S-TRV-033`).
- Weekly markets remit by the fifth working day or seventh calendar day from June 2026 (`S-TRV-034`).
- Which cycle applies in India was not confirmed from IATA. One source describes weekly (`S-TRV-035`). The cycle and dates are parameters loaded from the agent's BSP calendar.

## Branches, chains and franchises

See [organisation patterns](/multi-entity/patterns/).

| Arrangement | Money terms |
|---|---|
| Branches of one agency | One BSP code or several; inter-branch ticket issue settled internally; separate GSTIN per State |
| Sub-agents of a consolidator | Sub-agent deposit or credit; consolidator bills fare plus fee; commission shared by contract |
| Franchise travel counters | Franchisee sells in own or franchisor name; royalty and commission split; the contract decides who is principal |
| Online agency with hotel or transport partners | Gateway collects; operator pays partners net of commission, with GST and income-tax collections where they apply |

## Reports owners and accountants expect

| Report | Question it answers | How often |
|---|---|---|
| File-wise margin | Did this booking make money | Per file |
| BSP reconciliation | Do tickets, books and BSP agree | Each cycle |
| Unmatched refunds | What is due from airlines and hotels | Weekly |
| Supplier deposit balances | Where is our money lying | Daily |
| Customer outstanding and credit limit | Who must pay | Daily |
| Advances for future travel | What is owed in service | Monthly |
| Commission and bonus accrual against receipt | Has the airline paid | Monthly |
| TCS register by PAN | What was collected and deposited | Monthly |
| ADM and ACM log | Which errors cost money, by consultant | Monthly |
| Forex exposure | Unpaid foreign bills at current rate | Weekly |

## Pain points and tools in use today

- Travel accounting products sell BSP, bank and supplier reconciliation and ticket-linked refunds (`S-TRV-037`), and deposit, credit-limit and package costing tracking (`S-TRV-038`).
- Reconciliation at ticket level, with debit and credit memos, is the daily load (`S-TRV-036`).
- The gap the pack targets is GST method choice, TCS and exemption logic tied to the file. This is common practice, not sourced.

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| Ledger, open items, banking, multi-currency, GST returns | [core] | Standard settings | Day one |
| Quote, order and invoice flow | [core] [module: trade] | Standard settings | Day one |
| File (job) costing | [module: assets and projects] · sector configuration | Field definitions | Day one |
| Accounts overlay | [core] · sector configuration | Chart overlay | Day one |
| Ticket and file records | [core] · sector configuration | Field definitions, register | Day one |
| Deemed-value, pure agent, package and pass-through posting | [core] · India statutory pack, sector configuration | Account bindings | Day one |
| Invoices, vouchers, credit notes | [core] · sector configuration | Document template | Day one |
| Rates, TCS, limits | [core] · India statutory pack, sector configuration | Rule-pack parameter | Day one |
| BSP and supplier statement import and match | [core] · sector configuration | File map | Next |
| GDS or booking engine feed | [core] · sector configuration | File map | Later |
| Refund follow-up agent | [core] · sector configuration | Job template | Later |

## Requirements

Checks on this page follow the [flexibility principle](/product/flexibility-principle/). Each names its level, and the entity may raise any of them for itself. An override is recorded (who, when, what the check said and any reason given) and shown on the exception list.

### Bookings and files

| Id | Requirement | Basis |
|---|---|---|
| SEC-TRV-R-001 | Every sale and cost must belong to a file, except office expenses. One with no file is accepted and raised as an exception until a file is set. [decision SWEEP-SEC2-51] | Design decision: margin and refunds are per booking |
| SEC-TRV-R-002 | A file should record destination type, travel dates, travellers and customer type before invoicing. Invoicing without them is a check at level warn with an exception, and no exemption is assumed from a missing fact. [decision SWEEP-SEC2-52] | `S-TRV-013`, `02-083` |
| SEC-TRV-R-003 [India] | Each service item must carry agent, principal or pure agent status, and posting must follow it. A line for an item with none posts to the unassigned postings account with an exception. [decision SWEEP-SEC2-53] | `S-TRV-039`, `S-TRV-006` |
| SEC-TRV-R-004 | A ticket number is unique per airline and identifies one ticket, so the same ticket is not recorded as sold twice. A reissue, refund or exchange is a linked event on it. [decision SWEEP-SEC2-54] | Design decision: prevents double billing |
| SEC-TRV-R-046 | Package revenue and file costs must be recognised by travel date, not by invoice date. An invoice raised before the tour starts posts to a liability for tour revenue billed in advance, and supplier bills and deposits used for that file sit as prepaid tour costs. Both move to profit and loss on the travel start date, or by stage for a long tour where the entity chooses. Tax follows the invoice and the advance as before. The month-end and year-end report must list files invoiced but not yet travelled, with the revenue and cost held back. Posting package revenue to income before travel by hand is a check at level warn. | `04-085`, `S-TRV-024`; Design decision: tours sold in March and travelled in May otherwise put revenue and cost in different years |
| SEC-TRV-R-005 | Closing a file with unmatched supplier bills, refunds or advances is a check at level ask for a reason; approval is an option the entity may set. [decision SWEEP-SEC2-55] | Design decision: true margin |

### GST determination

| Id | Requirement | Basis |
|---|---|---|
| SEC-TRV-R-006 [India] | The valuation method for air tickets must be a parameter per registration and financial year, printed in the working; mixed use in one year is a check at level ask for a reason, with accountant approval an option the entity may set. [decision SWEEP-SEC2-56] | `S-TRV-001`; design decision on consistency |
| SEC-TRV-R-007 [India] | Deemed value must apply parameter gst.air_agent_deemed_value, by domestic or international booking, to basic fare only, rounded to the paisa per ticket. | `S-TRV-001`, `S-TRV-002` |
| SEC-TRV-R-008 [India] | A refunded or voided ticket must reverse its deemed value by credit note. | `S-TRV-028` |
| SEC-TRV-R-009 [India] | A package invoice at the conditioned tour operator rate must print the inclusive-gross wording. Issuing it without the wording is a check at level warn that shows the effect on the rate. [decision SWEEP-SEC2-57] | `S-TRV-008` |
| SEC-TRV-R-010 [India] | For tour services at the conditioned rate, input credit is not taken by default except on tour operator input services; taking it is a check at level warn. [decision SWEEP-SEC2-5] Choosing 18% with credit for a tour service asks for a reason and shows that the entry has no such option. | `S-TRV-007`, `S-LGS-027` |
| SEC-TRV-R-011 [India] | Common credit must be apportioned treating no-credit-rate and exempt supplies as exempt, with a monthly working. | `S-TRV-041`, `S-TRV-013` |
| SEC-TRV-R-012 [India] | A pure agent line should have a recorded authorisation and supplier proof, print separately and equal cost. Without them it is a check at level warn. Any markup moves it into taxable value. [decision SWEEP-SEC2-58] | `S-TRV-005`, `S-TRV-006` |
| SEC-TRV-R-013 [India] | Inbound exemption must be computed from day counts using the part-day rule, capped at parameter gst.inbound_tour.exemption_cap. | `S-TRV-013`, `S-TRV-014` |
| SEC-TRV-R-014 [India] | Exemption is not applied by default unless the customer is marked a foreign tourist and the tour is partly outside India; applying it otherwise is a check at level warn. [decision SWEEP-SEC2-59] | `S-TRV-013` |
| SEC-TRV-R-015 [India] | Place of supply must be derived from customer registration, address, residency and service type, and shown before posting. | `S-TRV-015`, `S-TRV-016`, `S-TRV-018` |
| SEC-TRV-R-016 [India] | A foreign-supplier bill must be classified by place of supply; hotel abroad must not raise reverse charge; platform and software fees must. A land operator's bill must be split between services tied to places abroad and booking or arranging fees, and the fee must raise reverse charge from 30 March 2026. | `S-TRV-017`, `S-TRV-019`, `S-TRV-022`, `S-LGS-057` |
| SEC-TRV-R-017 [India] | From parameter einvoice.rcm.effective_from, a covered taxpayer's self-invoice for import of services must be sent for e-invoice registration. | `01-309` |
| SEC-TRV-R-018 [India] | Intermediary services must take the place-of-supply rule in force on their time of supply, from dated parameter gst.intermediary.pos_rule. | `01-287`, `S-TRV-042` |
| SEC-TRV-R-019 [India] | Money changing without a recorded licence is a check at level warn that shows what the law requires. The valuation option is kept for the year by default; changing it within the year is also a check at level warn that says the option is taken for the whole financial year. [decision SWEEP-SEC2-60] | `S-TRV-004`, `S-TRV-032` |
| SEC-TRV-R-020 [India] | An advance must raise a receipt voucher and tax; the invoice must adjust it without double tax. | `S-TRV-024`, `11-077` |

### TCS, TDS and remittance

| Id | Requirement | Basis |
|---|---|---|
| SEC-TRV-R-021 [India] | An overseas package must compute TCS from parameters it.tcs.overseas_tour.rate and threshold and show it separately from price and GST. | `02-083` |
| SEC-TRV-R-022 [India] | TCS must not apply to a domestic or inbound file, or where an exempt-buyer or buyer-deducted record exists. | `02-083`, `02-310` |
| SEC-TRV-R-023 [India] | PAN of the buyer is asked for before the first collection for an overseas package. Collecting without it is a check at level warn with an exception. [decision SWEEP-SEC2-2] | `02-083`; design decision for timing |
| SEC-TRV-R-024 [India] | TCS rate must be chosen by the collection date from the rule pack, with collections before the new Act commenced kept under the old law. | `02-007` |
| SEC-TRV-R-025 [India] | A cancellation must show TCS already collected and whether it is returned or left for the buyer to claim; the rule is a reviewed setting. By default a collection not yet deposited is reversed, and one already deposited is shown as the buyer's tax credit until a person decides on a refund. | Design decision: no official rule on refund after deposit was found |
| SEC-TRV-R-026 [India] | The pack must give the data for Form 143 and certificates, reconciled to the TCS payable account. | `02-093`, `02-103` |
| SEC-TRV-R-047 [India] | For a customer who gives a GSTIN, each ticket must record the GSTIN passed to the airline at booking and whether the airline's own tax invoice has been received and sent to the customer. The system must list tickets where it is missing, by airline and customer, and warn at booking when a registered customer's ticket has no GSTIN on it. The airline's invoice is the customer's credit document; the agency does not create it. | `S-TRV-011`, `S-TRV-012`; Design decision: corporate customers hold payment and lose input credit when the airline invoice is missing |
| SEC-TRV-R-027 [India] | Airline TDS must be booked per commission line and matched to the tax credit statement. | `02-025` |
| SEC-TRV-R-028 [India] | A cash receipt at or above parameter it.cash_receipt.limit per person per day, transaction or occasion is a check at level warn that shows the consequence in law. [decision SWEEP-SEC2-1] | `02-137` |
| SEC-TRV-R-029 [India] | Forex remittances must record purpose, traveller PAN and LRS use declared by the traveller. | `S-TRV-030`, `S-TRV-031` |

### BSP, suppliers and refunds

| Id | Requirement | Basis |
|---|---|---|
| SEC-TRV-R-030 | The BSP cycle and due dates must be parameters per IATA code; the software must warn before a due date with the amount. | `S-TRV-033`, `S-TRV-034` |
| SEC-TRV-R-031 | BSP import must match by ticket number and list missing, extra and amount mismatches; nothing posts automatically above a tolerance of ₹1. | `S-TRV-036`; design decision on tolerance |
| SEC-TRV-R-032 | ADM and ACM must be recorded with reason, dispute status, due date and recovery party. | `S-TRV-036` |
| SEC-TRV-R-033 | Supplier deposits must show balance by supplier and currency and warn below a minimum. A portal, consolidator or hotel wallet statement must import and match line by line against bookings, top-ups and refunds, by booking reference or ticket number, and list debits with no booking in the books and refunds promised but not credited. A statement line already matched is not posted again. | `S-TRV-038` |
| SEC-TRV-R-034 | A cancellation must record separately the supplier's charge, the agency's charge and the refund due, each with tax. | `S-TRV-023` |
| SEC-TRV-R-035 [India] | Cancellation and no-show charges must take the principal supply's rate. | `S-TRV-023` |
| SEC-TRV-R-036 [India] | After the credit note time limit the refund reduces no GST by default, and the user must be told first. Reducing it is a check at level warn. [decision SWEEP-SEC2-22] | `S-TRV-026` |
| SEC-TRV-R-037 | Paying a customer refund before the supplier refund is received is a check at level ask for a reason; approval is an option the entity may set. [decision SWEEP-SEC2-7] | Design decision: cash protection |
| SEC-TRV-R-038 | Refunds must go to the original payment mode where possible, with the reference. | Design decision: fraud control |

### Currency, credit and platforms

| Id | Requirement | Basis |
|---|---|---|
| SEC-TRV-R-039 | Foreign currency bills must store currency, rate and INR value; settlement difference posts to exchange gain or loss. | `S-TRV-030`; design decision using core multi-currency |
| SEC-TRV-R-040 | Corporate credit must be limited per customer; a sale above the limit is a check at level warn. [decision SWEEP-SEC2-38] | `S-TRV-038` |
| SEC-TRV-R-041 [India] | A platform operator must compute GST tax collected at source on partner supplies, and income-tax deduction under Table 8(v), from separate parameters. | `01-190`, `02-046` |
| SEC-TRV-R-042 [India] | A platform selling rooms of hotels not liable to register must raise the tax itself. | `S-TRV-040` |
| SEC-TRV-R-043 | Sub-agent accounts must keep deposit, sales, commission share and balance. | Design decision: consolidator working |
| SEC-TRV-R-044 | Passport and visa scans must be kept outside accounting records with restricted access and a deletion date. | Design decision: data minimisation |
| SEC-TRV-R-045 | The reports listed above must trace to files and vouchers. | Design decision: core audit trail |

## Edge cases and scenarios

The entity may raise any check named below. Overrides are recorded as described under Requirements.

| Situation | Correct treatment |
|---|---|
| 1. Ticket voided on the day of issue | Reverse the sale and BSP line; no invoice stands; if invoiced, credit note |
| 2. Airline refunds after the agency's GST credit-note date has passed | Refund the customer the agreed sum; by default no GST reduction (`S-TRV-026`) [decision SWEEP-SEC2-22] |
| 3. No-show on a non-refundable ticket | The forfeited amount takes the fare's rate (`S-TRV-023`); the airline accounts for it |
| 4. ADM raised three months after travel | ADM expense; recover from the customer only under terms, as a new taxable charge for review |
| 5. Customer cancels an overseas tour after TCS was deposited | Refund per terms; TCS already deposited stays shown as the customer's tax credit until a person decides on a refund; do not net it silently |
| 6. One family, several members, each paying part of a foreign package | TCS on each collection; each payer's PAN; no threshold (`02-083`) |
| 7. Corporate employer is the buyer and deducts tax on the package payment | No TCS where deducted (`02-083`); keep proof |
| 8. Inbound tour of 10 days with 8 in Sri Lanka | Days give 80%; exempt is capped at 50% (`S-TRV-013`) |
| 9. Leg outside India of 8 hours | Counts as half a day (`S-TRV-014`) |
| 10. Agency adds a margin on a visa fee | Not a pure agent; whole amount is taxable (`S-TRV-006`) |
| 11. Economy and business tickets on one invoice | Fare tax is the airline's; agent's value by rule 32(3) on each basic fare |
| 12. Supplier collapses with a deposit balance | Write off with a reason (approval if the entity asks for it) [decision SWEEP-SEC2-17]; do not net against customer advances; customers' files stay open |
| 13. Tour straddles 1 April 2026 with advances before and after | Old TCS law for earlier collections, section 394 after (`02-007`) |
| 14. Rupee moves between booking and payment to a foreign hotel | Exchange difference posts to profit and loss; package price is unchanged |
| 15. Cash of ₹2,50,000 offered for a package | Warn and ask for a banking mode (`02-137`) [decision SWEEP-SEC2-1] |

## Not verified and open questions

- Whether a tour operator may charge 18% and take full credit has no notification or circular behind it, so 5% without credit is the default (needs adviser).
- Whether airline commission and system incentives are taxed separately from the rule 32(3) deemed value is disputed, so the treatment is a setting with a warning (needs adviser).
- Whether the TCS base on a tour package includes GST is not settled, and the pack defaults to including it (unsettled law).
- No official rule was found for refunding TCS already deposited on a cancelled tour, so a person decides each case (needs adviser).
- The BSP remittance cycle for India is not published openly, so the cycle and dates are loaded from the agent's own BSP calendar (needs live access).
- Tour operator recognition and State tourism registration are held as optional State parameters (State-specific).

## Verification

Checked on 27 December 2026. 39 statutory claims were re-opened at source: 38 confirmed, 1 corrected, 0 unconfirmed. One claim was added (`S-TRV-044`): the 57th GST Council of 8 October 2026 changed no tour operator or air agent rate.

- `S-TRV-021`: a ticket for future use with unknown embarkation follows the general place-of-supply rule.
- `S-TRV-032`: now also records that money changer franchise arrangements end within two years.
- No rate, threshold or limit figure was found wrong.

Reviewed on 28 December 2026: the official tour operator entry, rule 32 and section 13 of the IGST Act were read. The Union Territory rate consolidation to January 2018 is no longer the only text behind the 5% rate.

## Sources

### Primary

- [Notification amending the tour operator entry, official copy](https://taxinformation.cbic.gov.in/api/cbic-notification-msts/download/1000959/ENG)
- [Integrated GST Act, section 13, official copy](https://taxinformation.cbic.gov.in/content/pdf/tax_repository/gst/acts/2017_IGST_Act/active/chapterv/section13_v1.00.html)
- [57th GST Council recommendations](https://gstcouncil.gov.in/sites/default/files/2026-10/press_release_0.pdf)
- [CGST Act, as on 1 November 2026](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)
- [CGST Act, State department copy](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)
- [Circular 137/07/2020-GST](https://cbic-gst.gov.in/pdf/Circular_Refund_137_7_2020.pdf)
- [Consolidated notification 17/2017 (UT)](https://gstcouncil.gov.in/sites/default/files/2024-02/consolidated_notification_ugst_17.pdf)
- [FEMA Authorised Persons Regulations, 2026](https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13444)

- [CGST Rules, rules 32 and 33](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)
- [Consolidated rate notification 11/2017 (UT)](https://gstcouncil.gov.in/sites/default/files/2024-02/consolidated_notification_ugst_11.pdf)
- [Notification 04/2022-Central Tax (Rate)](https://cbic-gst.gov.in/pdf/central-tax-rate/04_2022-ctr-eng.pdf)
- [IGST Act, 2017](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)
- [Notification 10/2017-Integrated Tax (Rate)](https://cbic-gst.gov.in/hindi/pdf/integrated-tax-rate/Notification10-IGST.pdf)
- [56th GST Council recommendations](https://gstcouncil.gov.in/sites/default/files/2025-09/press_release_press_information_bureau_0.pdf)
- [Circular 178/10/2022-GST](https://www.gstcouncil.gov.in/sites/default/files/2024-06/cir-178-08-2022-cgst.pdf)
- [RBI Master Direction: LRS](https://www.rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=10192)

### Product and industry documentation

- [IATA on BSP remittance rules](https://www.iata.org/contentassets/2e17a392af2549e688bf04aa8065a05b/recent-changes-to-bsp-remittance-rules.pdf)
- [SYSTACC](https://www.systacc.com/industries/travel-agencies/)
- [TRAACS](https://www.traacs.in/travel-agency-back-office-software-use-cases-features/)

### Secondary

- [Singapore Airlines v. CIT, judgment copy](https://indiankanoon.org/doc/133942316/)
- [Ind AS 115, copy](https://webtel.in/Image/INDAS115.pdf)
- [BSP reconciliation in India](https://www.terra-insight.com/insights/iata-bsp-airline-agent-reconciliation-india/)
