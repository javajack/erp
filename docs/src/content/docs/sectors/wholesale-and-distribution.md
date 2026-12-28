---
title: "Wholesale trade and distribution"
description: "Sector pack for distributors, stockists, C&F and super-stockists, general traders, importers, agency houses and commission agents."
sidebar:
  order: 2
---

[pack] SEC-WHL requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. See [operation owners](#what-the-pack-contains) for [module: trade], [module: inventory]. Apply the [layer map](/product/layer-map/) across channels.

This page specifies the wholesale and distribution sector pack. A sector pack is configuration on the shared finance core and optional modules: it never changes the kernel. The law is stated as on 27 December 2026. Statutory numbers are rule-pack parameters; current values are shown with their claim ids.

[Open the build-ready deep dive](/sectors/deep-dives/wholesale-and-distribution/) for layer ownership, flows, operation contracts and acceptance tests.

Terms used on this page:

| Term | Meaning |
|---|---|
| Principal company | The manufacturer or brand owner whose goods the distributor sells |
| Beat | A salesman's planned route of outlets for a day |
| Van sales | Selling and billing from a loaded vehicle on the route |
| Claim | An amount the distributor asks the principal company to reimburse: scheme, damage, expiry or rate difference |
| PDC | Post-dated cheque |
| Bill-wise | Tracking receipts and dues against each invoice, not only a party balance |
| C&F agent | Carrying and forwarding agent who stores and despatches goods for a principal |
| Del credere agent | An agent who also guarantees that buyers will pay |
| Landed cost | Price of goods plus duties and costs needed to bring them to the godown |

## Who this covers

Sizes and staffing are common practice, not sourced. They are design assumptions.

| Sub-type | Structure | Who keeps the books | Accountant visits | What is different |
|---|---|---|---|---|
| FMCG or consumer-goods distributor | One or a few godowns, salesmen, delivery vans | In-house accountant | Weekly to monthly | Beats, schemes, claims, many small credit invoices |
| Super-stockist | Sells to smaller distributors over a region | In-house team | Monthly | Large bills, turnover discounts |
| C&F agent | Holds principal's goods, despatches on its orders | In-house | Monthly | Goods owned by the principal; income is a fee |
| General trader or wholesaler | Own-account buying and selling | Accountant or outside firm | Monthly | Margin on price movement, bill-wise credit |
| Importer | Buys abroad, sells in India | Accountant with a customs broker | Monthly | Bill of entry, foreign currency, landed cost |
| Agency house or commission agent | Sells for others for commission | Owner or accountant | Monthly | Money held for principals; mandi trades follow state rules |

## How money moves

~~~mermaid
flowchart TD
  P["Order on principal or supplier"] --> R["Goods received, landed cost booked"]
  R --> O["Salesman books orders by beat"]
  O --> I["Invoice and load out"]
  I --> D["Delivery and collection"]
  D --> K["Cash, UPI, cheque, post-dated cheque"]
  K --> S["Day close: van settlement and deposit"]
  S --> M["Month end: claims, credit notes, ageing, GST"]
  M --> P
~~~

| Finance event | Source document | How often | Who |
|---|---|---|---|
| Purchase from principal | Supplier invoice, e-way bill | Daily to weekly | Godown and accountant |
| Sales order on route | Order in salesman's app | Daily | Salesman |
| Sale and dispatch | Tax invoice, e-way bill, delivery challan | Daily | Billing clerk |
| Van settlement: load, sold, returned, money | Trip sheet (`S-WHL-036`) | Daily | Salesman and cashier |
| Collection against bills | Receipt, cheque, UPI reference | Daily | Salesman and accountant |
| Cheque deposit, clearing, bounce | Deposit slip, bank return memo | Daily | Accountant |
| Scheme, damage and rate claims | Claim sheet, principal's credit note | Weekly to monthly | Accountant |
| Customer credit notes | Credit note under GST or financial credit note | Weekly to monthly | Accountant |
| Import | Supplier invoice, bill of entry, remittance | Per shipment | Accountant and broker |
| Commission and agency statements | Sale statement to principal | Weekly to monthly | Accountant |

## Masters and documents

### Extra master fields

| Master | Fields the pack adds |
|---|---|
| Item | Units and conversions (piece, box, case); MRP and batch; HSN; principal company; returnable or crate flag; tariff item and duty profile for imports |
| Customer | Price class; beat and visit day; salesman; credit limit, days and bill count limit; cheque bounce history; GSTIN and ship-to addresses |
| Principal or supplier | Claim types and time limits; rate list versions; del credere or agency terms; Udyam number, class and activity (manufacturer, service or trader) |
| Salesman and vehicle | Beats; cash limit; van godown code |
| Scheme | Funded by (principal or own); type; period; eligibility; discount on invoice or later |
| Claim | Scheme reference, evidence, amount claimed, approved, accrued, settled, ageing |
| Shipment (import) | Bill of entry number and date, port, exchange rate, duties by type, freight and insurance |

### Documents and print fields

| Document | When | Must print or capture |
|---|---|---|
| Tax invoice | Every taxable sale | Rule 46 particulars (`01-064`), ship-to where different, invoice discount so that it is excluded from value (`01-047`) |
| Delivery challan | Van load for sale before invoice, job work, other non-supply movement | Serial of up to sixteen characters, three copies (`S-WHL-012`); supply invoice after delivery (`S-WHL-011`) |
| E-way bill and consolidated e-way bill | Movement above the value parameter | One per consignment (`01-110`); consolidated EWB-02 for several (`S-WHL-013`) |
| Credit and debit notes | Returns, price changes, post-sale discounts | Link to original invoices (`01-069`) |
| Trip sheet | Van route | Opening load, invoices, returns, cash, cheques, closing load |
| Wholesale package label | Where the business packs cases itself | Rule 24 declarations (`S-WHL-029`); importer name on imported packages (`S-WHL-030`) |
| Claim sheet | To principal | Scheme reference, invoice list, quantities, value, tax treatment |
| Agent's sale statement | Agency sales | Gross sales, expenses, commission, tax, net payable to principal |

## Accounting treatment

### Chart-of-accounts overlay

The pack uses the Trading and wholesale overlay in [chart of accounts](/core/chart-of-accounts/) (trading stock, inbound freight, rebates, goods in transit) and adds or enables the following.

| Account | Core group | Note |
|---|---|---|
| Trade debtors, bill-wise | Receivables | Open items |
| Cheques in collection | Liquidity or clearing | From deposit date to clearance |
| Post-dated cheques held | Memorandum register | By default not in the books until the cheque date [decision SWEEP-SEC4-42] |
| Supplier claims receivable, by claim type | Other current assets | Aged |
| Scheme and claim income | Purchases, contra, or other operating income | Policy setting |
| Discounts allowed | Income, contra | Cash and turnover discount |
| Van stock | Inventories by location | Same ledger, location dimension |
| Stock held for principals | Memorandum quantity only | Not an asset of the agent |
| Principal settlement payable | Payables | Money collected for principals |
| Customs duty and clearing | Inventory cost, clearing | Cleared to stock from the bill of entry |
| Exchange difference | Other income or expense | Imports |
| Input credit reversed, reclaimable | Other current assets | 180-day and similar reversals |
| Commission income | Income | Agency |
| Interest on overdue bills | Other income | |

### Stock and revenue norms

- Purchase cost includes non-recoverable duties and taxes and freight inwards, and deducts trade discounts and rebates (`S-WHL-018`). Recoverable IGST is not cost.
- Stock is at the lower of cost and net realisable value (`04-052`).
- An agent that does not control goods before transfer books only its commission; a principal books gross sales (`S-WHL-019`, `05-115`).
- Goods with a consignee that the consignor still controls are not sold (`S-WHL-020`). Goods sent on approval are invoiced on acceptance, or at six months at the latest (`S-WHL-009`).

### Dimensions

Godown, vehicle, beat, salesman, principal company, product category, scheme.

### Worked journals

Amounts are illustrations. Sales are intra-state at 5% unless stated. Duty, commission and interest figures are examples, not parameters.

**J1. Purchase from the principal.**

| Account | Debit | Credit |
|---|---|---|
| Trading stock | ₹10,00,000 | |
| Input CGST | ₹25,000 | |
| Input SGST | ₹25,000 | |
| Principal payable | | ₹10,50,000 |
| **Total** | **₹10,50,000** | **₹10,50,000** |

**J2. Purchase withholding.** The distributor's prior-year turnover exceeds ₹10 crore. Purchases from this principal pass ₹50 lakh and the current credit has ₹10,00,000 above it, excluding GST (`02-043`, `11-081`).

| Account | Debit | Credit |
|---|---|---|
| Principal payable | ₹1,000 | |
| TDS payable (purchase of goods) | | ₹1,000 |

**J3. Sale on credit to a retailer** after trade discount shown on the invoice.

| Account | Debit | Credit |
|---|---|---|
| Customer | ₹2,10,000 | |
| Sales | | ₹2,00,000 |
| Output CGST | | ₹5,000 |
| Output SGST | | ₹5,000 |
| **Total** | **₹2,10,000** | **₹2,10,000** |

**J4. Cost of that sale.**

| Account | Debit | Credit |
|---|---|---|
| Cost of goods sold | ₹1,80,000 | |
| Trading stock | | ₹1,80,000 |

**J5. Cash discount of 2% given later, on the GST route.** Assume the customer availed and reversed all attributable input credit (`S-WHL-001`).

| Account | Debit | Credit |
|---|---|---|
| Discounts allowed | ₹4,000 | |
| Output CGST | ₹100 | |
| Output SGST | ₹100 | |
| Customer | | ₹4,200 |
| **Total** | **₹4,200** | **₹4,200** |

On the financial route the tax stays unchanged: Dr Discounts allowed ₹4,200, Cr Customer ₹4,200.

**J6. Turnover discount at year end** as a financial credit note of ₹25,000.

| Account | Debit | Credit |
|---|---|---|
| Discounts allowed | ₹25,000 | |
| Customer | | ₹25,000 |

**J7. Scheme claim accrued and settled.** The distributor gave ₹30,000 of principal-funded discount. The principal settles by a financial credit note. Raising a claim tracks it by default, with no journal. This example assumes an evidenced accrual under the [claim policy](/core/documents/#principal-and-supplier-claims) and a recovery of a selling discount. Dated note, 28 December 2026: the first version posted the claim on raising it, Dr Supplier claims receivable 30,000, Cr Scheme claim income 30,000. An entity may still map the credit to an income account [decision OPUS-5].

| Event and account | Debit | Credit |
|---|---|---|
| Accrue: Supplier claims receivable | ₹30,000 | |
| Accrue: Scheme recovery against discounts | | ₹30,000 |
| Settle: Principal payable | ₹30,000 | |
| Settle: Supplier claims receivable | | ₹30,000 |
| **Total** | **₹60,000** | **₹60,000** |

**J8. Damaged goods returned to the principal** against its GST credit note.

| Account | Debit | Credit |
|---|---|---|
| Principal payable | ₹21,000 | |
| Trading stock | | ₹20,000 |
| Input CGST | | ₹500 |
| Input SGST | | ₹500 |
| **Total** | **₹21,000** | **₹21,000** |

**J9. Cheque received, dated today, then bounced.** The bank charges ₹500. A dishonour penalty recovered from the customer carries no GST (`S-LGS-070`); post it to other income or against bank charges.

| Event and account | Debit | Credit |
|---|---|---|
| Deposit: Cheques in collection | ₹2,05,800 | |
| Deposit: Customer | | ₹2,05,800 |
| Bounce: Customer | ₹2,05,800 | |
| Bounce: Cheques in collection | | ₹2,05,800 |
| Charge: Bank charges | ₹500 | |
| Charge: Bank | | ₹500 |
| **Total** | **₹4,12,100** | **₹4,12,100** |

**J10. Interest on an overdue bill received,** ₹1,575 inclusive of tax on 5% goods (`S-WHL-007`, `11-051`).

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹1,575 | |
| Interest on overdue bills | | ₹1,500 |
| Output CGST | | ₹37.50 |
| Output SGST | | ₹37.50 |
| **Total** | **₹1,575** | **₹1,575** |

**J11. Import.** Assessable value ₹10,00,000; basic duty assumed 10%; surcharge 10% of duty; IGST 18% on ₹11,10,000. The product loads no duty rate: the amounts come from the bill of entry.

| Account | Debit | Credit |
|---|---|---|
| Trading stock (goods) | ₹10,00,000 | |
| Trading stock (basic duty and surcharge) | ₹1,10,000 | |
| Input IGST | ₹1,99,800 | |
| Foreign supplier payable | | ₹10,00,000 |
| Customs duty clearing | | ₹3,09,800 |
| **Total** | **₹13,09,800** | **₹13,09,800** |

**J12. Paying the foreign supplier** at a weaker rupee.

| Account | Debit | Credit |
|---|---|---|
| Foreign supplier payable | ₹10,00,000 | |
| Exchange difference | ₹12,000 | |
| Bank | | ₹10,12,000 |
| **Total** | **₹10,12,000** | **₹10,12,000** |

**J13. Commission earned by an agent** selling in the principal's name: ₹50,000 plus 18%, tax deducted at 2% (`02-025`).

| Account | Debit | Credit |
|---|---|---|
| Principal | ₹58,000 | |
| TDS receivable | ₹1,000 | |
| Commission income | | ₹50,000 |
| Output CGST | | ₹4,500 |
| Output SGST | | ₹4,500 |
| **Total** | **₹59,000** | **₹59,000** |

**J14. Commission agent in farm produce** collects ₹1,03,000 from a buyer, owes the farmer ₹1,00,000 and keeps ₹3,000 commission, exempt (`S-WHL-023`).

| Account | Debit | Credit |
|---|---|---|
| Buyer | ₹1,03,000 | |
| Principal settlement payable (farmer) | | ₹1,00,000 |
| Commission income | | ₹3,000 |
| **Total** | **₹1,03,000** | **₹1,03,000** |

**J15. Van route day close.** Sales ₹1,00,000 plus 5%; cash ₹84,000, UPI ₹21,000.

| Account | Debit | Credit |
|---|---|---|
| Salesman cash | ₹84,000 | |
| UPI clearing | ₹21,000 | |
| Sales | | ₹1,00,000 |
| Output CGST | | ₹2,500 |
| Output SGST | | ₹2,500 |
| **Total** | **₹1,05,000** | **₹1,05,000** |

**J16. Purchase bill unpaid for more than 180 days,** ₹52,500 including 5% (`S-WHL-008`). Interest is posted separately.

| Account | Debit | Credit |
|---|---|---|
| Input credit reversed, reclaimable | ₹2,500 | |
| Input CGST | | ₹1,250 |
| Input SGST | | ₹1,250 |
| **Total** | **₹2,500** | **₹2,500** |

**J17. Bad debt written off.** The books lose ₹21,000; output tax is not reduced by this entry, because non-payment is not one of the grounds for a tax credit note (`01-069`).

| Account | Debit | Credit |
|---|---|---|
| Bad debts | ₹21,000 | |
| Customer | | ₹21,000 |

## GST

### Rates, registration and documents

Goods rates come from parameter `gst.rate` by HSN and date; a distributor's lines follow the goods, so the pack adds no rate table. Composition is possible only within its ceiling (`01-012`) and bars inter-state outward supply (`S-WHL-041`); most distributors with inter-state buyers will be regular taxpayers. See [retail](/sectors/retail-counter-and-chains/) for the composition rules.

| Topic | Rule |
|---|---|
| E-invoice | Turnover above ₹5 crore (`07-130`, `01-076`); turnover of ₹10 crore and above reports within 30 days (`01-103`) |
| E-way bill | Above ₹50,000 consignment value including tax and excluding exempt value (`01-110`, `01-111`); one day per 200 km or part (`01-116`) (`S-LGS-100`); not on documents older than 180 days (`S-WHL-033`) |
| Cash payment of output tax | Where monthly taxable supply exceeds ₹50 lakh, at most 99% of output tax from the credit ledger, subject to exceptions (`S-WHL-014`) |
| Pan masala and specified tobacco | From 1 February 2026 valued at retail sale price less tax; certain non-manufacturers have relief from the credit-ledger restriction where the supplier paid on that basis (`S-WHL-044`) |

### Discounts, credit notes and claims

- A discount recorded on the invoice is excluded from value (`01-047`).
- From 1 November 2026 a later discount reduces tax only where the supplier issues a credit note and the recipient reverses the attributable credit it availed (`S-WHL-001`, `S-WHL-002`). The earlier conditions of a prior agreement and invoice-wise linkage are gone (`S-LGS-001`, `S-LGS-004`). The amendment has no transition rule for supplies made before that date. By default a note follows the rule in force on its own date, and a check at level warn flags an earlier supply that had no prior agreement.
- Test reversal of the attributable credit actually availed by a registered recipient (`S-WHL-003`, `S-WHL-004`).
- Recipients act on credit notes in the Invoice Management System: accept, reject or keep pending, and inaction counts as acceptance at statement generation (`01-158`, `01-259`, `01-261`). Acceptance alone does not show how much was reversed, because the recipient may declare a nil or partial reduction where it availed less. The same guidance leaves the supplier's reduction in place on acceptance and adds it back on rejection. See [GSTN's IMS FAQ](https://tutorial.gst.gov.in/downloads/news/creative_faq_on_gstr9_for_24_25_dt_15_oct_25_v6_final.pdf#page=4) `D-WHL-010`.
- A tax-adjusting credit note must be declared by 30 November after the year of supply, or with the annual return if earlier (`01-070`).
- A financial credit note with no tax leaves credit untouched on the discount itself (`01-341`).
- Where a payment from the principal is for a defined promotional service, it is a taxable service and not a discount (`S-WHL-005`).
- A claim for free samples or expired goods still carries the credit block; the GST Council's recommendation to remove it is not yet law (`S-WHL-006`). Parliament approved a Bill on 28 December 2026, to apply from 1 April 2027; assent was not found (`S-LGS-058`).

### Expired and damaged goods

A registered retailer or wholesaler may return expired goods either as a fresh supply or against the supplier's credit note (`S-WHL-015`, `S-WHL-016`). The circular speaks of medicines and says it may also apply to goods returned for other reasons (`S-LGS-071`), so both routes are offered for all goods. A party who destroys returned goods reverses credit (`04-388`).

### Agency and consignment

| Arrangement | GST effect |
|---|---|
| Goods sent to an agent who invoices in its own name | Supply from principal to agent even without consideration (`S-WHL-010`, `11-054`), valued as in `11-112` and `11-113` |
| Agent invoices in principal's name | Not covered by that entry (`11-055`) |
| Del credere agent | Same invoice-name test (`S-WHL-021`); where it is an agent, its credit interest forms part of value (`S-WHL-022`) |
| Commission agent for farm produce | Service exempt (`S-WHL-023`) only for agricultural produce: produce not processed beyond what a cultivator usually does (`S-WHL-045`). An agent dealing only in wholly exempt supplies need not register (`S-LGS-025`). Reverse charge on specified produce needs review |

### Interest and time of supply

Interest, late fee or penalty for delayed payment forms part of value (`S-WHL-007`); it is taxed when received (`11-051`).

### Imports and reverse charge

IGST on imports is charged with customs duty under the Customs Tariff Act (`S-WHL-024`, `11-039`). The bill of entry is the credit document (`11-031`). Road freight is a reverse charge item for the payer in the notified cases (`11-104`).

### Credit restrictions

- Unpaid supplier after 180 days: reverse with interest (`S-WHL-008`).
- Supplier reported but did not file GSTR-3B by 30 September following: reverse by 30 November (`01-227`).
- Goods lost, stolen, destroyed, written off or given free: blocked (`04-388`).

### Returns

| Books fact | GSTR-1 | GSTR-3B |
|---|---|---|
| Sales to registered buyers | Table 4 | Outward |
| Credit and debit notes | Table 9B (`11-043`) | Outward, net |
| HSN summary and document series | Tables 12 and 13 (`01-031`, `01-258`) | None |
| Imports | None | Import credit row (`01-152`) |
| Reversals | None | 4(B) (`01-154`) |

Due dates and quarterly filing are as for any regular taxpayer (`01-140`, `01-144`, `01-016`).

## Income tax and other levies

| Topic | Rule on 27 December 2026 |
|---|---|
| Purchase of goods (old 194Q) | Section 393: buyer with prior-year turnover above ₹10 crore deducts 0.1% on purchases above ₹50 lakh from a resident seller (`02-043`); GST shown separately is excluded on credit (`11-081`), not on advance (`11-082`) (`S-LIT-005`); refunded returns adjust against later purchases (`11-110`) |
| Sale of goods collection (old 206C(1H)) | Ceased from 1 April 2025 (`02-263`) |
| Scrap, coal, lignite, iron ore, liquor, tendu, forest produce | Collection at source under section 394 at 2% (`02-080`); buyer's manufacturing declaration removes it where the law allows (`02-085`) |
| Benefits to dealers (old 194R) | 10% where value exceeds ₹20,000 (`02-045`). Sales and cash discounts and rebates are excluded (`S-WHL-031`); trips, gifts, free samples and cash or kind incentives are not (`S-WHL-032`) |
| Commission (old 194H) | 2% above ₹20,000 (`02-025`) |
| Transporters (old 194C) | 1% or 2% above the thresholds (`02-038`), with the small goods-carrier declaration test (`02-049`) |
| Cash | No receipt of ₹2 lakh or more (`02-137`); cash expense above ₹10,000 per payee per day disallowed, ₹35,000 for goods carriage (`02-139`) |
| Presumptive and audit | Section 58 and section 63 limits (`02-126`, `02-130`) |
| Micro and small suppliers | Pay within the agreed date, at most 45 days (`02-214`); late amounts are deductible only when paid (`02-218`, `02-219`) (`S-LIT-015`); interest is three times the bank rate compounded monthly (`02-215`) and not deductible (`02-217`). The 2026 amendment to the MSMED Act did not change the payment limit or interest (`S-WHL-043`) |

**Who the 45-day rule protects.** Retail and wholesale traders may register on Udyam, but their benefits are limited to priority sector lending (`S-WHL-017`). Whether that also takes a trader's bills outside the delayed-payment claim and the income-tax disallowance is unsettled law: no court or tax department text decides it. The pack's default leaves out a supplier registered only for trade, with a check at level warn, and the entity may include it. A micro or small manufacturer or service provider is covered. A supplier with both kinds of activity is treated as covered by default when any manufacturing or service activity is registered, and the activity can be set for each item group. The supplier's activity is therefore a master field.

Mandi or market fees, professional tax and similar levies are state law and are content for the state packs. A mandi fee is held by State, market and commodity with rate, payer and due date.

## Licences, registers and regulators

| Item | Software effect |
|---|---|
| GST stock account and edit log | Item-wise receipts, supplies, losses and balance (`S-WHL-037`); all edits logged (`S-WHL-038`); retention 72 months (`S-WHL-039`) |
| Legal Metrology | Wholesale package and importer declarations (`S-WHL-029`, `S-WHL-030`) |
| Importer exporter code | Required for imports, subject to exemptions (`12-001`) |
| FEMA import payments | No fixed period from 1 October 2026; track the contract due date (`S-WHL-026`) |
| Cheque dishonour | Dated register of presentation, memo, notice and complaint windows (`S-WHL-027`, `S-WHL-028`) |
| Food, drug and other product licences | Store number and expiry; food bands as in [retail](/sectors/retail-counter-and-chains/) |
| Market committee licence | State content; store number and fee head |

## Branches, chains and franchises

See [organisation patterns](/multi-entity/patterns/).

| Arrangement | Money treatment |
|---|---|
| Several godowns, one registration | Stock transfers on delivery challan |
| Godowns in several states | Taxable transfers between distinct persons (`01-048`) |
| C&F for a principal | Stock stays in the principal's books unless the contract moves control; the C&F bills fees |
| Own-account distributor under territory rights | Ordinary purchase and sale; deposits are liabilities |
| Agency house with several principals | Separate settlement account and statement per principal |

## Reports

| Report | Question | How often |
|---|---|---|
| Bill-wise ageing by salesman and beat | Who should be visited for money? | Daily |
| Credit limit exceptions | Which orders went past a limit, or wait because the entity set stop? [decision SWEEP-SEC4-30] | Daily |
| Trip settlement | Does load equal sales plus returns plus stock? | Each trip |
| PDC and cheque register | What matures, what bounced? | Daily |
| Claim ageing by principal | What has not been paid back? | Weekly |
| Unmatched credit notes in IMS | Which notes are pending or rejected? | Weekly |
| Scheme pass-through | Was principal money fully passed and claimed? | Monthly |
| Margin by principal and outlet | Which lines earn after schemes? | Monthly |
| MSME payable ageing | What must be paid to avoid disallowance? | Weekly |
| 180-day and unfiled-supplier credit watch | Which credit is at risk? | Monthly |
| Landed cost by shipment | What did this import cost? | Per shipment |
| Principal statement | What do we owe the principal? | Weekly or monthly |

## Pain points and tools in use

- Distribution software advertises beat plans, van loading sheets and trip reconciliation (`S-WHL-036`), schemes and collection tracking (`08-083`, `08-084`) and returns with claims and credit notes (`08-085`).
- Accounting packages already offer credit limits (`S-WHL-034`) and post-dated cheque vouchers (`S-WHL-035`).
- A reported difficulty is that bank reconciliation still takes time after a feed import (`07-036`). This page does not rank products.
- One wholesaler describes successive part-payments before a new order (`D-WHL-001`). Another distributor describes unsettled stock and dealer debt at exit (`D-WHL-003`).
- Hypotheses for field tests on 28 December 2026: distributors re-key into their books what they already billed in the principal's system (SEC-WHL-R-052), and cannot see the return each agency earns on the money locked in it (SEC-WHL-R-053).

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| Trading and distribution accounts | [core] · sector configuration | Chart overlay | Day one |
| Price lists by customer class, invoice discounts, schemes | [core] [module: trade] · sector configuration | Field definitions, account bindings | Day one |
| Beats, salesman orders, van stock and trip settlement | [core] [module: trade] [module: inventory] · sector configuration | Sector route formats and registers | Day one |
| Credit limits, bill-wise collection, cheques | [core] | Account bindings, register | Day one |
| Claims on principals | [core] · sector configuration | Sector terms, evidence template and report | Day one |
| Credit note routes and IMS tracking | [core] · India statutory pack | Rule-pack parameter, file map | Day one |
| E-invoice and e-way bill, consolidated | [core] · India statutory pack | File map | Day one |
| Purchase TDS and other withholding | [core] · India statutory pack | Rule-pack parameter | Day one |
| MSME payment watch | [core] [module: trade] · India statutory pack | Report | Day one |
| Import landed cost and foreign currency | [module: trade] [module: inventory] | Account bindings, document template | Next |
| Agency and consignment | [core] [module: trade] · sector configuration | Sector chart and statement templates | Next |
| Overdue interest | [core] · sector configuration | Sector terms template | Next |
| Agent skills: draft claims, chase dues, match credit notes | [core] · sector configuration | Job template | Next |
| Mandi trades | [core] · State content | Register, document template | Later |

Module detail is in [selling, buying and pricing](/modules/trade/), [inventory](/modules/inventory/) and [external sub-ledgers](/core/external-subledgers/).

## Requirements

"Must" marks a requirement. Parameters live in [rule packs](/adaptability/rule-packs/). Business checks default to warn unless specified. Checks protecting outside interests ask for a reason. The entity may raise or lower the levels. When a user, API caller or agent goes on past a check, the override is recorded and shown on the exception list, under the [flexibility principle](/product/flexibility-principle/).

### Pricing, orders and schemes

| Id | Requirement | Basis |
|---|---|---|
| SEC-WHL-R-001 | Price lists must be versioned by customer class, item, unit and effective date, and a bill must record which version priced each line. | Design decision: disputes and claims need the price used |
| SEC-WHL-R-002 | Unit conversions (piece, box, case) must be exact; stock is held in the base unit and a fraction of a piece on an item that does not allow it is a check at level warn. [decision SWEEP-SEC4-43] | Design decision: stock must reconcile |
| SEC-WHL-R-003 | A scheme must record who funds it, its dates, eligibility and whether it is given on the invoice or later. | `08-084` |
| SEC-WHL-R-004 | Invoice discounts must reduce taxable value and print on the invoice. [India] | `01-047` |
| SEC-WHL-R-005 | A free quantity given under a scheme must be tagged to the scheme, so it can be claimed and tested for credit treatment. [India] | `S-WHL-040`, `04-388` |
| SEC-WHL-R-006 | An order that breaks the credit limit, overdue days or open bill count is a check at level warn. [decision SWEEP-SEC4-30] | `S-WHL-034` |
| SEC-WHL-R-007 | Orders captured offline must post once, with the salesman, beat, time and price version kept. | `S-WHL-036` |

### Van sales, dispatch and e-way bills

| Id | Requirement | Basis |
|---|---|---|
| SEC-WHL-R-008 | A van load must move stock to a vehicle location with a delivery challan when no invoice exists at removal, and every sale from it must raise an invoice. [India] | `S-WHL-011`, `S-WHL-012` |
| SEC-WHL-R-009 | Closing a trip while opening load is not equal to invoiced, returned, damaged and closing quantities is a check at level ask for a reason [decision SWEEP-SEC4-18]. A shortage posts to the salesman with a reason; the entity may set ask for approval. [decision SWEEP-SEC4-1] From 28 December 2026: the default level is warn and the trip appears on the owner's daily exception list [decision OPUS-12]. Cash not yet handed over stays in the collector's custody, and a confirmed shortage posts once as a shortage. It is charged to the salesman only on evidence and with a reason [decision OPUS-5] | `S-WHL-036` |
| SEC-WHL-R-010 | Van invoices of a covered taxpayer must obtain the invoice reference number. One without it warns, posts and stays at e-invoice status pending with an exception until the portal gives the number. [India] [decision SWEEP-SEC4-9] | `07-130` |
| SEC-WHL-R-011 | The system must test each consignment against `ewb.value_threshold` by state and movement type, using tax-inclusive value less exempt value. [India] | `01-110`, `01-111` |
| SEC-WHL-R-012 | A vehicle with several consignments must be able to produce a consolidated e-way bill listing each number; invoices must never be merged to make one. [India] | `S-WHL-013` |
| SEC-WHL-R-013 | Validity must be computed from distance and `ewb.km_per_day` and shown on the trip; for a document older than `ewb.document_age_days` the user is warned before sending that the portal will not accept it; the document stays in the books. [decision SWEEP-SEC4-44] [India] | `01-116`, `S-WHL-033` |
| SEC-WHL-R-014 | Goods sent on approval must be tracked and invoiced by `approval.max_months` at the latest. [India] | `S-WHL-009` |

### Collections, cheques and interest

| Id | Requirement | Basis |
|---|---|---|
| SEC-WHL-R-015 | Every receipt must be allocated to bills or held as an unallocated advance; automatic allocation is oldest first and reversible. | `08-083` |
| SEC-WHL-R-016 | A post-dated cheque must be registered without reducing the debt and by default post on or after its date; posting it earlier is a check at level warn. [decision SWEEP-SEC4-42] | `S-WHL-035` |
| SEC-WHL-R-017 | A bounced cheque must reopen exactly the bills it settled, with their original dates for ageing. | Design decision: ageing must not reset |
| SEC-WHL-R-018 | The dishonour register must compute presentation validity, notice date and payment window from parameters and raise tasks; it must not send a legal notice itself. [India] | `S-WHL-027`, `S-WHL-028` |
| SEC-WHL-R-019 | Overdue interest must be computed only where terms are recorded, shown as proposed, and taxed only when received. [India] | `S-WHL-007`, `11-051` |
| SEC-WHL-R-020 | Cash received against one person, transaction or occasion at or above `it.cash_receipt_limit` must raise a check at level warn that shows the bar. [India] [decision SWEEP-SEC4-5] | `02-137` |
| SEC-WHL-R-021 | Salesman cash in hand has a limit, and going over it is a check at level warn. It is reconciled at day close; starting the next trip unreconciled is a check at level warn and appears on the owner's daily exception list [decision OPUS-12]. From 28 December 2026 this replaces the level ask for a reason of [decision SWEEP-SEC4-45]. | Design decision: cash custody |

### Credit notes, discounts and claims

| Id | Requirement | Basis |
|---|---|---|
| SEC-WHL-R-022 | Every credit note must be classed as tax or financial at creation; a financial note must carry no tax lines. [India] | `S-WHL-001`, `01-341` |
| SEC-WHL-R-023 | For a tax credit note to a registered buyer, output tax reduction stays provisional by default until the buyer accepts the note in IMS, or other evidence shows that the credit it availed was reversed or that it availed none, and taking it earlier is a check at level warn that says the law does not allow the reduction until the buyer has reversed the credit it availed (`S-WHL-003`) [decision SWEEP-SEC4-29]. Acceptance does not tell the supplier how much the buyer reversed, so evidence of the amount is kept when it is supplied (`D-WHL-010`). Rejection restores only relief already taken and flags the bill. [India] | `S-WHL-003`, `01-158`, `D-WHL-010` |
| SEC-WHL-R-024 | A tax credit note past `gst.cn_cutoff` is offered as a financial note by default; going on with a tax note is a check at level warn, with the consequence shown before anything is sent. [India] [decision SWEEP-SEC4-15] | `01-070` |
| SEC-WHL-R-025 | The discount rule must be chosen by the credit note date; notes for supplies made before 1 November 2026 follow the present rule by default and are flagged at level warn, with the accountant's choice recorded. [India] | `S-WHL-002`, `S-LGS-003`, `S-LGS-004` |
| SEC-WHL-R-026 | Incoming tax credit notes must be matched to IMS records and the reversal quantum recorded as full, partial or nil with a remark. [India] | `01-261` |
| SEC-WHL-R-027 | A claim must hold evidence (invoices, quantities, photos of damage), amount claimed, approved and settled; writing off a difference after settlement asks for a reason (level: ask for a reason); the entity may set ask for approval. [decision SWEEP-SEC4-1] The system must show when an invoice line is already on another claim for the same scheme, and claiming it again is a check at level ask for a reason. | `08-085` |
| SEC-WHL-R-028 | A claim window from the principal's terms must raise a task before it lapses. | `08-085` |
| SEC-WHL-R-029 | A payment for a defined promotional service must be invoiced as a supply, not netted as discount. [India] | `S-WHL-005` |
| SEC-WHL-R-030 | Expired-goods returns must offer the two routes and record which was used; destruction must post the credit reversal. [India] | `S-WHL-015`, `S-WHL-016`, `04-388` |

### Purchases, imports and credit protection

| Id | Requirement | Basis |
|---|---|---|
| SEC-WHL-R-031 | Purchase withholding must test prior-year turnover and the per-seller threshold, apply on the earlier of credit or payment, and skip transactions covered by another deduction or collection. [India] | `02-043`, `11-081`, `11-082` |
| SEC-WHL-R-032 | A refunded purchase return must adjust withholding against the next purchase; a replacement must not. [India] | `11-110`, `11-111` |
| SEC-WHL-R-033 | Each supplier must carry Udyam class and activity with verification date; the credit-period watch (`msme.max_credit_days`) must by default apply to micro and small manufacturers and service providers, and to a mixed supplier with any such activity registered. A supplier registered only for trade is left out by default, with a check at level warn that says the law is unsettled, and the entity may include it. A mixed supplier is flagged and may be set by item group. [India] | `S-WHL-017`, `02-214`, `02-212` |
| SEC-WHL-R-034 | The year-end working must list unpaid covered amounts, their disallowance and interest, separately from principal. [India] | `02-216`, `02-219`, `02-220` |
| SEC-WHL-R-035 | Bills unpaid after `itc.payment_days` must produce a proposed credit reversal with interest, and re-availment on payment. [India] | `S-WHL-008` |
| SEC-WHL-R-036 | Credit on invoices of suppliers who have not filed by the cut-off must be listed for reversal. [India] | `01-227` |
| SEC-WHL-R-037 | An import shipment must take bill of entry values by duty type; recoverable IGST goes to credit and other duties, surcharge, freight and insurance to stock cost. [India] | `S-WHL-018`, `S-WHL-025`, `11-031` |
| SEC-WHL-R-038 | Landed cost must be spread over lines by a chosen basis and may be added later with a traceable stock revaluation; cost already sold goes to cost of goods sold. | Design decision: late charges are normal |
| SEC-WHL-R-039 | Customs exchange rate and bank settlement rate must be stored separately, with the difference posted to exchange difference. [India] | `11-006`, `S-WHL-024` |
| SEC-WHL-R-040 | Each foreign payable must carry its contract due date and remittance reference. [India] | `S-WHL-026` |
| SEC-WHL-R-041 | The return working must apply the output-tax payment restriction of `gst.itc_use_cap` when its conditions are met. [India] | `S-WHL-014` |

### Agency, consignment and compliance

| Id | Requirement | Basis |
|---|---|---|
| SEC-WHL-R-042 | Each agency contract must state whose name the invoice carries and whether goods are controlled; the system must derive supply, revenue and stock treatment from it. [India] | `11-054`, `11-055`, `S-WHL-019` |
| SEC-WHL-R-043 | Principal's goods held by an agent must be tracked in quantity without value in the agent's books. | `S-WHL-020` |
| SEC-WHL-R-044 | A sale statement to the principal must reconcile gross sales, expenses, commission, tax and net money for the period. | Design decision: it is the settlement document |
| SEC-WHL-R-045 | Money collected for a principal must sit in a liability and never in income. | `S-WHL-019` |
| SEC-WHL-R-046 | Where a del credere agent is a Schedule I agent, buyer interest must be added to the value of its supply. [India] | `S-WHL-022` |
| SEC-WHL-R-047 | Benefits to dealers other than discounts and rebates must accumulate per recipient and deduct tax above the threshold before release; releasing without the deduction is a check at level warn. [decision SWEEP-SEC4-46] [India] | `02-045`, `S-WHL-031`, `S-WHL-032` |
| SEC-WHL-R-048 | Scrap and other listed goods sales collect at source by default unless a valid declaration is on file; billing such a sale without the collection is a check at level warn that shows the liability. [India] | `02-080`, `02-085` |
| SEC-WHL-R-049 | The sale-of-goods collection that ceased must not be applied to any bill dated on or after `tcs.sale_of_goods.end_date`. [India] | `02-263` |
| SEC-WHL-R-050 | Repacked or imported packages must print the required declarations from item and party masters. [India] | `S-WHL-029`, `S-WHL-030` |
| SEC-WHL-R-051 | Posted bills, notes and trip sheets must be reversed, never deleted, and every edit logged. [India] | `S-WHL-038` |
| SEC-WHL-R-052 | Bills, purchases, credit notes and claim statements exported from a principal's distributor management system must be importable by file, keyed by source account, issuer, type, year, series and durable document identity with the printed number for lookup, so that the distributor does not key them twice. The same document must post once (firm point: an event is counted once). A line whose item, customer or tax does not map is kept with an exception and does not stop the rest of the file. | Design hypothesis for businesses that use a principal system |
| SEC-WHL-R-053 | A report by principal must show the money locked in that agency (stock, retailer dues and claims receivable, less the principal's payable) against the margin earned after schemes, claims written off and discounts, for a chosen period. | Design decision: auditor judgement, not researched; a distributor keeps or drops an agency on its return on money locked |

## Edge cases and scenarios

The levels named here are defaults. The entity may raise or lower them.

| No. | Situation | Treatment |
|---|---|---|
| 1 | Retailer returns expired biscuits after month end, batch expired, value ₹525 including 5% | Credit note: Dr Sales returns 500, Dr Output CGST 12.50, Dr Output SGST 12.50, Cr Customer 525. Destroyed stock: write off cost and reverse credit |
| 2 | Customer rejects the tax credit note in IMS | Restore output tax: Dr Customer 4,200, Cr Discounts allowed 4,000, Cr Output CGST 100, Cr Output SGST 100; or convert to a financial note |
| 2, follow-up of 28 December 2026 | The same rejection, where the commercial concession stands [decision OPUS-5] | Only the tax relief is reversed: Dr Discounts allowed 200, Cr Output CGST 100, Cr Output SGST 100. The discount itself stays. If the relief was only proposed, flag it and post no tax entry. The full entry in the row above applies only when the whole credit is cancelled |
| 3 | Discount agreed for March supplies, credit note issued in December after the year end | Past the cut-off: financial note by default; a tax note is a check at level warn [decision SWEEP-SEC4-15] |
| 4 | Credit note issued in November 2026 for an October 2026 supply | The law has no transition rule. By default the rule in force on the note date applies, with a check at level warn, and the accountant's choice is recorded |
| 5 | Vehicle carries 30 invoices each below ₹50,000 but together above it | E-way obligation depends on each consignment value and the state rule. A rule in the current text asks the transporter to raise a bill for an inter-State load above ₹50,000 in total (`S-LGS-102`), but the 2018 commencement left it out (`S-WHL-042`) and no later commencement notification was found. So the total alone raises a check at level warn, and the user may generate the bills |
| 6 | Van sells more of an item than was loaded | Warn and let the invoice through; the van stock shows negative on the exception list until the load-out is corrected [decision SWEEP-SEC4-7] |
| 7 | Cheque bounces after goods were supplied again on the freed limit | Reopen bills and keep later bills; further orders get the credit check at level warn [decision SWEEP-SEC4-30] |
| 8 | Customer offers ₹2,50,000 cash for old bills | If one transaction or one day, warn that the receipt is barred and offer bank modes; if the user goes on, it posts and shows on the exception list [decision SWEEP-SEC4-5] |
| 9 | Principal short-pays an accrued claim of ₹30,000 by ₹4,000 | Dr Principal payable 26,000, Cr Claims receivable 26,000; the 4,000 stays until disputed or written off: Dr Claims written off 4,000, Cr Claims receivable 4,000 |
| 10 | Import shipment damaged in transit before receipt | Do not stock the lost part; record the insurance claim; review credit on lost goods |
| 11 | Freight bill for an import arrives after half the goods are sold | Half to stock, half to cost of goods sold |
| 12 | Trader supplier with Udyam certificate, unpaid 90 days | Left out of the 45-day disallowance by default, with a check at level warn that the point is unsettled; if the entity includes traders, the amount is listed. The 180-day credit rule applies later in either case |
| 13 | Goods on approval not returned after six months | Raise the invoice at the six-month date |
| 14 | Salesman collects but does not deposit | The trip may close with a reason (level: ask for a reason); Dr Salesman advance, Cr Salesman cash; approval if the entity sets it [decision SWEEP-SEC4-18] |
| 14, follow-up of 28 December 2026 | The same case, now [decision OPUS-5] | The trip closes at level warn and appears on the owner's daily exception list [decision OPUS-12]. The cash stays in the salesman's custody until a handover or a shortage is confirmed. For a confirmed shortage, Dr Shortage, Cr Salesman cash. If recovery is decided on evidence, Dr Staff receivable, Cr Shortage, with a reason |
| 15 | Purchase return refunded after tax was deducted on purchase | Adjust deduction against the next purchase from that seller |

## Not verified and open questions

- How a discount credited after 1 November 2026 on an earlier supply is treated has no transition rule; the default follows the rule on the date of the note and warns. (needs adviser)
- Whether the transporter's duty to raise a bill on the total load is in force is not clear, because the text exists but no commencement notification was found; the pack only warns. (needs adviser)
- E-way bill limits and van movement rules within a State are dated State settings; Delhi is loaded as an example at ₹1 lakh (`S-LGS-062`), and an unloaded State uses ₹50,000. (State-specific)
- Mandi fee, licence, market committee forms and who pays reverse charge on specific produce are loaded by State, market and commodity, and a missing row raises a warning. (State-specific)
- Whether a supplier registered only as a trader is outside the late payment rules is not decided; the default leaves it out with a warning. (unsettled law)
- How a supplier with both trading and manufacturing activity is treated has no official text; the default treats it as covered. (needs adviser)
## Verification

Checked on 27 December 2026. 33 statutory claims were re-opened: 32 confirmed, 1 corrected, 0 unconfirmed. Product and practice claims were not counted. Two claims were added (`S-WHL-043`, `S-WHL-044`).

- Rule 138(7), the transporter's e-way bill on total value in a conveyance, was not brought into force (`S-WHL-042`); edge case 5 was reversed. Follow-up of 28 December 2026: the current official text shows the rule and no commencement notification was found, so edge case 5 now says its force is unclear and only warns.
- Retail-sale-price valuation of pan masala and tobacco, and the related rule 86B relief, were missing (`S-WHL-044`).

On 28 December 2026 the open points were taken up again. Rules 55, 86B and 138 were read in the current CBIC text, and the farm produce entry and Circular 73/47/2018 in the official copies (`S-WHL-046`); the points this page uses from them stand. CBDT Circular 12/2022 on dealer benefits was read only in summaries. Customs duty rates are taken from the bill of entry and are not loaded.

## Sources

Claim ids with exact locators are in the research claims files. Claims numbered 01 to 13 come from the earlier research.

### Primary

- [CGST Act, as on 1 November 2026](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)
- [CGST Rules, 2017, Part A](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)
- [Circular 72/46/2018-GST, copy](https://d23z1tp9il9etb.cloudfront.net/download/gstlaw/50_46_2018_cgst_cirlr.pdf)
- [MSME Office Memorandum on traders, 2 July 2021](https://udyamregistration.gov.in/docs/OM_regarding_inclusion_of_Traders02072021.pdf)
- [Notification No. 15/2018-Central Tax](https://gstcouncil.gov.in/sites/default/files/2024-05/notification-15-2018-central_tax-english.pdf)
- [Notification No. 12/2017-Central Tax (Rate), updated copy](https://gstcouncil.gov.in/sites/default/files/2024-02/12-exemption_cgst-01.04.2019-revised.pdf)
- [Recommendations of the 57th GST Council](https://gstcouncil.gov.in/sites/default/files/2026-10/press_release.pdf)
- [AS 2 Valuation of Inventories](https://resource.cdn.icai.org/69232asb55316-as2.pdf)
- [Ind AS 115](https://resource.cdn.icai.org/94042indas2025-26-115.pdf)

### Product documentation

- [TallyPrime credit limits](https://help.tallysolutions.com/docs/te9rel64/Advanced_Features/Advanced_Accounting_Features/Setting_Credit_Limits.htm)
- [TallyPrime post-dated cheques](https://help.tallysolutions.com/post-dated-cheque-managment-tally/)
- [InventoryPlus distribution billing](https://inventoryplus.in/distribution/fmcg-wholesale-billing-software/)

### Secondary

- [Del credere agent circular summary](https://taxguru.in/goods-and-service-tax/scope-principal-agent-relationship-context-del-credere-agent.html)
- [Commission on agricultural produce](https://taxguru.in/goods-and-service-tax/gst-commission-sale-purchase-agriculture-produce.html)
- [Customs Tariff Act section 3](https://lawx.in/acts/section/108/966/8358)
- [MSMED (Amendment) Act, 2026 note](https://vinodkothari.com/2026/10/strengthening-msme-ecosystem-msmed-amendment-bill/)
- [Rules 31D and 86B amendment, 2025](https://a2ztaxcorp.net/government-notifies-cgst-fifth-amendment-rules-2025-inserts-rule-31d-on-retail-sale-price-based-valuation-and-adds-new-clause-f-in-rule-86b-effective-from-1st-february-2026/)
- [Social welfare surcharge](https://taxguru.in/custom-duty/social-welfare-charges-customs.html)
- [FEMA 2026 trade regulations](https://taxguru.in/rbi/fema-export-import-regulations-2026-key-1-october.html)
- [Section 138 notice and timelines](https://www.scconline.com/blog/post/2025/11/15/section-138-ni-act-cheque-bounce-notice/)
- [Note on section 138 proceedings](https://cdnbbsr.s3waas.gov.in/s3ec0369f268fb2ba1068615b3219c6e8f/uploads/2024/09/2024092355.pdf)
- [Packaged Commodities Rules consolidation](https://www.khaitanco.com/sites/default/files/2026-03/Legal%20Metrology%20(Packaged%20Commodities)%20Rules%202011.pdf)
- [CBDT Circular 12/2022 summary](https://www.taxheal.com/cbdt-circular-no-12-of-2022.html)
- [E-way bill validations from 2025](https://taxguru.in/corporate-law/e-way-bill-updates-key-validations-effective-january-2025.html)
