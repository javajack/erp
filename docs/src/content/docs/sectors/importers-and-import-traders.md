---
title: "Importers and traders of imported goods"
description: "Sector pack for trading firms and small manufacturers that import goods: customs, landed cost, import payments, GST on imports and tax on foreign payments."
sidebar:
  order: 31
---

[pack] SEC-IMP requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. See [operation owners](#what-the-pack-contains) for [module: trade], [module: inventory]. Apply the [layer map](/product/layer-map/) across channels.

This page specifies the import sector pack. See the [build-ready deep dive](/sectors/deep-dives/importers-and-import-traders/). The pack configures the shared finance core and optional modules. The law is stated as on 27 December 2026. Statutory numbers are rule-pack parameters; the values shown are the current ones with their claim ids. Customs duty rates depend on the tariff line and on notifications, so the dated [core] [rule pack](/adaptability/rule-packs/) holds them as data, the tax engine reads them [decision OPUS-17] and this page states none as a general rate, except where marked.

Terms used on this page:

| Term | Meaning |
|---|---|
| IEC | Importer-exporter code issued by DGFT |
| BoE | Bill of entry, the declaration filed with customs for imported goods |
| AV | Assessable value, the value on which customs duty is worked out |
| BCD, SWS | Basic customs duty; social welfare surcharge |
| ADD | Anti-dumping duty |
| IGST | Integrated GST, charged on imports along with customs duty |
| Landed cost | Price plus every cost needed to bring goods to the godown, other than recoverable tax |
| AD bank | Authorised dealer bank that handles foreign exchange |
| IDPMS | The system in which banks track import payments against bills of entry |
| GIT | Goods in transit: owned but not yet received |
| High sea sale | Sale after shipment from a foreign port and before customs clearance |
| RCM | Reverse charge: the recipient pays the GST |

## Who this covers

The sizes and staffing are design assumptions for templates, not sourced facts.

| Sub-type | Typical structure | Who keeps the books | Accountant visits | What is different |
|---|---|---|---|---|
| Small import trader | Proprietor or private company, one godown | One accountant | Weekly to monthly | Few large shipments, customs broker does the filing |
| Multi-line trader | Several product lines and suppliers | Accounts team | Continuous | Many open shipments, foreign payables, advances |
| Importing manufacturer | Factory using imported inputs or machines | Accounts team | Continuous | Cost flows into production; export schemes |
| Merchant using high sea or bonded sales | Trades without clearing all goods | Accountant | Monthly | Sales that carry no GST at the time of sale |
| E-commerce or retail importer | Imports own-label packaged goods | Accountant and compliance person | Weekly | Label, registration and waste-producer duties |

## How money moves

~~~mermaid
flowchart TD
  O["Purchase order and proforma"] --> A["Advance through AD bank"]
  O --> S["Shipment: invoice, packing list, bill of lading or airway bill"]
  A --> S
  S --> B["Bill of entry filed"]
  B --> D["Duty and IGST paid"]
  D --> C["Clearance, or deposit in warehouse"]
  C --> G["Goods received and landed cost closed"]
  S --> H["High sea or in-bond sale"]
  G --> P["Balance paid through same bank, exchange difference"]
  P --> M["Month end: GSTR-2B and IMS, GSTR-3B, TDS, open shipments, restatement"]
~~~

| Finance event | Source document | How often | Who does it |
|---|---|---|---|
| Order and advance to supplier | Proforma invoice, bank remittance advice | Per order | Owner, accountant |
| Shipment and passing of title | Commercial invoice, bill of lading or airway bill | Per shipment | Accountant |
| Customs filing and duty | Bill of entry, duty challan | Per shipment | Customs broker, accountant |
| Freight, insurance, clearing | Forwarder, insurer and broker bills | Per shipment | Accountant |
| Goods receipt | Goods receipt note, e-way bill | Per shipment | Store |
| Payment of balance | Bank advice, remittance form | On due date | Accountant |
| Import of services | Foreign invoice, self-invoice, Form 145 | Occasional to monthly | Accountant |
| Credit matching | GSTR-2B, IMS | Monthly | Accountant |
| Bank import closure | IDPMS statement from the bank | Monthly | Accountant |
| Month-end restatement | Open foreign currency balances | Monthly or yearly | Accountant |

## Masters and documents

### Extra master fields

| Master | Fields the pack adds |
|---|---|
| Entity | IEC and date of last annual update; AD bank per order; deferred payment approval; scheme authorisations |
| Item | Customs tariff code and GST HSN; duty, surcharge, ADD and safeguard rule references; country of origin; quality order and licence flag; packaged-goods label flag; EPR category |
| Foreign supplier | Country; currency; related party flag; tax residency and permanent establishment declaration; payment terms; advance balance; remittance purpose code |
| Customs broker, forwarder, insurer | GSTIN; whether charges are billed as pure agent |
| Shipment (new) | Order, supplier, mode, port, Incoterm, dates of shipment and arrival, BoE number and date, exchange rates, costs, warehouse status, bank reference |
| Warehouse | Bonded or own; deposit order date |

### Documents and statutory print fields

| Document | Purpose | Fields that matter |
|---|---|---|
| Bill of entry | Assessment of duty; document for input credit (`11-031`) | Number, date, port, GSTIN, AV, each duty, IGST, exchange rate |
| Duty payment challan | Proof of payment | Challan number, date, amount by head |
| Commercial invoice and transport document | Title, value, FEMA evidence | Currency, Incoterm, BL or AWB number and date |
| Self-invoice for imported services | Reverse charge (`11-026`) | Rule 46 particulars (`01-064`), within the parameter period (`01-059`) |
| E-way bill | Movement from port | Carries the BoE copy, with its number and date in Part A (`S-IMP-033`) |
| Form 145, Form 146 | Remittance information and accountant certificate (`02-335`) | Part, remittee, amount, tax |
| High sea sale agreement and endorsed BL | Sale before clearance | Parties, BL number, price |
| Warehouse (into-bond and ex-bond) bill of entry | Deferred clearance | Deposit order date, quantity |

## Accounting treatment

### Chart-of-accounts overlay

The pack starts from the trading chart in [chart of accounts](/core/chart-of-accounts/).

| Account | Core group | Note |
|---|---|---|
| Goods in transit, imported (by shipment) | Inventories | Carries cost until receipt |
| Goods in customs warehouse | Inventories | Duty not yet paid |
| Supplier advances, foreign currency | Other current assets | Kept at the rate paid |
| Foreign suppliers | Trade payables | Held in currency and rupees |
| Customs duty payable | Liabilities | Cleared by challan |
| Input IGST on imports; IGST on reverse charge | Current assets | Kept apart for GSTR-3B |
| GST reverse charge payable | Liabilities | Paid in cash (`01-232`) |
| TDS payable on foreign payments | Liabilities | |
| Exchange gain; exchange loss | Income; expenses | Realised and unrealised kept apart |
| Demurrage, detention, late charges, interest on duty | Expenses | Not stock cost by default |
| Duty saved under export schemes | Contingent liability register | Payable if the obligation fails |

### Stock valuation and revenue timing

- Cost of purchase includes duties and taxes that cannot be recovered (`12-008`), inward freight and other directly attributable expenditure (`S-IMP-051`). So BCD, SWS, ADD, safeguard duty, freight, insurance and clearing charges go into stock. IGST that is creditable does not.
- IGST that is not creditable, for example for an unregistered or composition importer (`01-015`), is part of cost.
- Abnormal wastage, storage not needed for production and selling costs stay out of stock (`S-IMP-051`). Design default: demurrage, detention, late presentation charges and interest are expensed.
- Stock is at the lower of cost and net realisable value (`04-052`), by first-in first-out or weighted average (`04-054`).
- A foreign currency purchase is first recorded at the rate on the transaction date (`S-IMP-048`). Stock keeps that cost; unpaid payables move with the closing rate (`S-IMP-049`), and the difference goes to profit and loss (`S-IMP-050`).
- Design default: an advance for goods is a non-monetary item, so it is not restated, and the goods take the advance rate for the advance portion.
- The books rate and the customs rate are two fields. Customs uses the notified rate on the date the BoE is presented (`S-IMP-009`). GST uses the notified customs rate at the time of supply for taxable goods (`11-006`).
- Design default: ownership passes into stock on the event set by the Incoterm and contract, and high sea sales are revenue on transfer of title.

Dimensions: shipment, supplier, port, currency, product line and warehouse.

### Worked journals

The rates and figures are illustrative. BCD at 10% and IGST at 18% are examples only. The tax on service bills is taken as billed.

The shipment: goods of USD 10,000. An advance of USD 3,000 is paid at ₹90. Title passes at ₹91. The customs notified rate is ₹92. AV is goods ₹9,20,000 plus freight ₹70,000 plus insurance ₹10,000, that is ₹10,00,000. BCD is ₹1,00,000, SWS 10% of it is ₹10,000, and IGST is 18% of ₹11,10,000, that is ₹1,99,800.

**J1. Advance of USD 3,000 at ₹90.**

| Account | Debit | Credit |
|---|---|---|
| Supplier advances, foreign currency | ₹2,70,000 | |
| Bank | | ₹2,70,000 |

**J2. Title passes: advance portion at its own rate, balance USD 7,000 at ₹91.**

| Account | Debit | Credit |
|---|---|---|
| Goods in transit, imported | ₹9,07,000 | |
| Supplier advances, foreign currency | | ₹2,70,000 |
| Foreign suppliers | | ₹6,37,000 |

**J3. Bill of entry assessed.**

| Account | Debit | Credit |
|---|---|---|
| Goods in transit, imported (BCD and SWS) | ₹1,10,000 | |
| Input IGST on imports | ₹1,99,800 | |
| Customs duty payable | | ₹3,09,800 |

**J4. Duty paid.**

| Account | Debit | Credit |
|---|---|---|
| Customs duty payable | ₹3,09,800 | |
| Bank | | ₹3,09,800 |

**J5. Forwarder bill: freight ₹70,000, insurance ₹10,000, tax as billed ₹5,300.**

| Account | Debit | Credit |
|---|---|---|
| Goods in transit, imported | ₹80,000 | |
| Input GST | ₹5,300 | |
| Freight forwarder | | ₹85,300 |

**J6. Customs broker: agency fee ₹8,000 with tax ₹1,440, and port charges of ₹15,000 recovered as pure agent.**

| Account | Debit | Credit |
|---|---|---|
| Goods in transit, imported | ₹23,000 | |
| Input GST | ₹1,440 | |
| Customs broker | | ₹24,440 |

Where a port or shipping line bills us by name and the broker only pays it for us, the charge and its tax are booked from that bill, and the tax is our input credit. The broker's debit note for it carries no tax.

**J7. Goods received in the godown; the shipment cost closes.**

| Account | Debit | Credit |
|---|---|---|
| Stock of imported goods | ₹11,20,000 | |
| Goods in transit, imported | | ₹11,20,000 |

**J8. Balance USD 7,000 paid at ₹93.**

| Account | Debit | Credit |
|---|---|---|
| Foreign suppliers | ₹6,37,000 | |
| Exchange loss, realised | ₹14,000 | |
| Bank | | ₹6,51,000 |

**J9. Another open payable of USD 5,000 booked at ₹91, restated at a closing rate of ₹92.50.**

| Account | Debit | Credit |
|---|---|---|
| Exchange loss, unrealised | ₹7,500 | |
| Foreign suppliers | | ₹7,500 |

**J10. Imported consulting service of ₹1,00,000 with reverse charge IGST at an illustrative 18%.**

| Account | Debit | Credit |
|---|---|---|
| Professional fees | ₹1,00,000 | |
| Pending IGST on reverse charge | ₹18,000 | |
| Foreign service supplier | | ₹1,00,000 |
| GST reverse charge payable | | ₹18,000 |

**J11. Reverse charge paid through the GST cash ledger.**

| Account | Debit | Credit |
|---|---|---|
| GST cash balance | ₹18,000 | |
| Bank | | ₹18,000 |
| GST reverse charge payable | ₹18,000 | |
| GST cash balance | | ₹18,000 |

Once eligible, debit input IGST and credit pending IGST ₹18,000 under `J043`. These worked example numbers are local. See the [posting catalogue](/core/posting-rule-catalogue/) for `J041`, `J051` and `J042`.

**J12. Same service paid after tax deducted at an illustrative 10%.**

| Account | Debit | Credit |
|---|---|---|
| Foreign service supplier | ₹1,00,000 | |
| TDS payable on foreign payments | | ₹10,000 |
| Bank | | ₹90,000 |

**J13. Instead of clearing, the whole shipment (cost ₹9,07,000 before duty) is sold on the high seas for ₹12,00,000. No GST is charged by us.**

| Account | Debit | Credit |
|---|---|---|
| Customer | ₹12,00,000 | |
| High sea sales | | ₹12,00,000 |
| Cost of goods sold | ₹9,07,000 | |
| Goods in transit, imported | | ₹9,07,000 |

J13 is an alternative to J3 to J7, not an addition. Freight and insurance already billed to the seller would also move to cost of goods sold.

## GST

### Imports of goods

| Point | Rule |
|---|---|
| Levy | IGST is levied under section 3 of the Customs Tariff Act (`11-038`), at the time customs duties are levied (`11-039`) |
| Rate | That of a like article supplied in India, capped at 40% (`S-IMP-015`); parameter `gst.rate` by HSN and date |
| Value | Customs value plus customs duty and additions to it, without IGST or compensation cess (`S-IMP-016`) |
| Warehoused goods sold before clearance | Higher of that value and the price of the last sale (`S-IMP-017`) |
| Input credit document | The bill of entry (`11-031`); paid through customs, not on a supplier invoice |
| Portal | Imports of goods appear in GSTR-2B from customs data; in IMS there is no reject option and inaction means deemed acceptance (`S-IMP-032`, `13-303`). Acceptance and Pending are usual choices. The portal excludes Pending for a downward value amendment after acceptance and corresponding 3B filing, and for the previous GSTIN's reversal after a GSTIN change (`D-IMP-005`). Warn before sending and preserve the books |

### Sales that are not supplies

- A sale of warehoused goods before clearance for home consumption is neither a supply of goods nor of services (`S-IMP-024`).
- So is a sale by endorsing documents of title after shipment from a foreign port and before clearance (`S-IMP-025`). Both rules apply from 1 July 2017.
- IGST on high sea sales is collected once, at clearance, and each seller's value addition is part of the value taxed (`S-IMP-027`). The last buyer files the BoE and needs the chain of sale documents.
- For input credit reversal, such warehoused-goods sales count as exempt supply only for duty free shops at airport arrival terminals (`S-IMP-026`). An ordinary importer therefore does not reverse credit for a bonded sale on this ground.

### Imports of services and freight

- A service from a supplier outside India to a recipient in India is taxed under reverse charge (`11-026`, `S-IMP-031`). The tax is paid in cash (`01-232`), a self-invoice is raised within the parameter period (`01-059`), and the credit is shown in GSTR-3B table 4(A)(2) (`01-403`).
- From 1 January 2027 a taxpayer covered by e-invoicing (turnover above the parameter, ₹5 crore, `07-130`) must also report self-invoices for imported services to the invoice portal (`S-IMP-034`, `07-161`).
- From 30 March 2026, commission and other intermediary services bought from an agent abroad, such as a foreign buying agent, are also imports of service under reverse charge (`S-IMP-062`). Before that date they were not.
- The separate reverse charge on ocean freight for bringing goods into India was removed from 1 October 2023 (`S-IMP-028`), and the special place of supply rule for goods transport was omitted from the same date (`S-IMP-029`, `S-IMP-030`).
- What remains is freight that we ourselves buy from a foreign carrier. It now follows the general place of supply rule. Design default: put it to the accountant as a possible reverse charge item and record the decision; the treatment by contract type is open (see below).
- Customs broker and forwarding services from an Indian supplier are supporting transport services at 18% (`S-LGS-076`). Carriage by sea is at 5% and by air at 18%.
- Freight and insurance inside the AV bear IGST at import in any case.

### Other points

| Point | Treatment |
|---|---|
| Composition | A composition taxpayer cannot take credit (`01-015`), so IGST at import is a cost. Whether a composition dealer may import and resell at all was not researched |
| Exemptions | Exemptions from customs duty and IGST are notification-specific; [core] the document service stores notification references on the BoE line |
| Restrictions and reversals | Ordinary conditions apply: the 180-day rule covers unpaid invoices and excludes reverse charge (`01-225`). It speaks of value and tax payable to the supplier (`S-LGS-120`), but import IGST is paid at customs, and no circular settles the point. Default: no automatic reversal for a BoE; show the overdue foreign payable as information |
| Pure agent | Charges a broker pays on our behalf stay out of his taxable value only when every condition is met (`11-034`, `11-035`, `11-036`, `11-037`) |
| GSTR-1 | High sea and bonded sales carry no tax and no e-invoice. No official text was found that names a return line. Setting `imp.outside_supply.return_line`, default outside the outward return; the filer may change it |
| GSTR-3B | Import IGST credit, reverse charge liability and credit are shown separately |

POS trap: the port of import does not decide our own onward supply. The later domestic sale follows the ordinary place of supply rules.

## Income tax and other levies

### Customs duty

| Point | Current rule |
|---|---|
| When to file the BoE | Up to 30 days before arrival (`S-IMP-002`). No later than the day before arrival at a seaport, an inland container depot or an air freight station, or the day of arrival at an airport or a land customs station (`S-IMP-064`). Sea cargo consigned from Bangladesh, Maldives, Myanmar, Pakistan or Sri Lanka has until the day of arrival (`S-LGS-046`, `S-IMP-003`). Holidays count. The country of consignment decides, not a transhipment port. Corrected on 28 December 2026: this row gave inland depots the later deadline, following a public notice whose table differs from the regulation. The regulation decides |
| Late filing | Parameter `imp.boe.late_charge`: ₹5,000 a day for the first three days of default and ₹10,000 a day after; capped at the duty payable, or at ₹50,000 where no duty is payable; the officer may waive (`S-IMP-004`, `S-LGS-047`). The charge is a cost, not duty, and carries no input credit |
| Payment | Self-assessed duty on the date of presentation; officer-assessed within one day excluding holidays (`S-IMP-005`, `S-LGS-044`) |
| Goods left uncleared | Goods not cleared within 30 days of unloading may be sold after notice (`S-LGS-045`). Alert before that day |
| Interest | 15% simple a year, on late payment and on duty short paid (`S-LGS-043`, `S-LGS-042`), a notified rate within the statutory 10% to 36% (`S-IMP-006`). On late payment it runs from the day after the due date. Parameter `imp.duty_interest` |
| Deferred payment | Notified classes only: authorised economic operators, authorised public undertakings and, from 1 March 2026 to 31 March 2028, approved Eligible Manufacturer Importers (`S-IMP-007`). From 1 March 2026 duty for a month is due on the 1st of the next month, and March duty by 31 March (`S-IMP-063`, `S-LGS-048`) |
| Value | Transaction value with prescribed additions (`S-IMP-008`, `S-IMP-010`) |
| Missing freight or insurance | 20% and 1.125% of FOB (`S-IMP-011`, `S-IMP-012`); air freight capped at 20% of FOB (`S-IMP-013`) |
| Rate date | Date of presentation of the BoE; for warehoused goods, the BoE for home consumption. A BoE filed before entry inwards or arrival counts as presented on that date (`S-IMP-014`). The exchange rate stays that of the actual presentation date (`S-IMP-009`) |
| SWS | 10% of the customs duties it is charged on (mainly BCD), leaving out anti-dumping, safeguard and countervailing duty; exemptions by notification (`S-IMP-018`) |
| Trade remedy duties | ADD up to the dumping margin (`S-IMP-019`); safeguard measures by notification (`S-IMP-020`). The duty posted is the one assessed on the BoE. A dated rate table is only for estimates, and warns when it is older than the latest notification loaded |
| Compensation cess | Nil. It ended on 21 September 2025 for all goods except tobacco and pan masala, and on 31 January 2026 for those (`S-LGS-066`). Older documents keep the rate of their date |

The calculation order is AV, then BCD, then SWS, then any anti-dumping, safeguard or countervailing duty, then IGST on the total.

### Warehousing and schemes

| Route | Outline |
|---|---|
| Customs warehouse | One year for ordinary goods, extendable (`S-IMP-021`); interest after 90 days (`S-IMP-022`) |
| Manufacture in bond | Allowed with permission (`S-IMP-023`) |
| Advance Authorisation | Duty free inputs for export products, with actual user and export obligation conditions (`S-IMP-057`) |
| EPCG | Capital goods at zero customs duty against an export obligation of six times the duty saved in six years (`S-IMP-058`) |

Export-side handling is in [exporters of goods](/sectors/exporters-of-goods/).

### Tax on payments abroad

| Point | Rule |
|---|---|
| What is taxed | A sum paid to a non-resident that is chargeable in India is subject to TDS at the rates in force under section 393(2) of the Income-tax Act, 2025 (old section 195) (`02-068`). Without a valid PAN a higher rate can apply (`02-113`), subject to the reliefs in the rules |
| Goods | Not chargeable where the sale is completed outside India and the supplier has no business connection here (`S-IMP-065`). Default: not chargeable, purpose code S0101 for an advance or S0102 for an invoice. Ask once per supplier whether it has a branch or agent in India. Installation, training or another service in the price is split out and decided on its own. The 0.1% row for purchase of goods applies only to resident sellers. [core] The document service records the decision and reason |
| Treaty rate | Needs the supplier's residence certificate and Form No. 41, both covering the tax year (`S-LIT-025`). Without them the system warns and uses the domestic rate |
| Form 145 | Filed before each covered remittance (`S-IMP-044`): Part A up to ₹5 lakh of chargeable payments in the tax year; Part B with an officer's certificate or Part C with Form 146 above that; Part D when not chargeable (`S-IMP-045`, `11-115`) |
| No information needed | Listed non-chargeable items, including specified import advances and invoice settlements (`S-IMP-046`). The list has 33 purpose codes and is loaded as pack data; software, royalty, commission and consultancy codes are not in it (`S-LIT-026`) |
| Exchange differences | Income or loss under section 43 (old 43AA), subject to section 42 (`S-IMP-047`) |
| Imported fixed asset | For tax only, the exchange variation on a payment for the asset, or on a foreign currency loan taken for it, adjusts its actual cost when the payment is made (`S-IMP-067`). Keep it in the tax depreciation block, apart from the books |

## Licences, registers and regulators

| Regulator or rule | What changes the software |
|---|---|
| DGFT | IEC is needed to import, subject to exemptions (`12-001`); update it every April to June or it is deactivated (`S-IMP-001`) |
| RBI and AD bank | 2026 regulations from 1 October 2026 (`S-IMP-035`, `08-113`); transactions already begun stay under the earlier framework (`08-114`) |
| BIS | Quality control orders apply to imports. The transitional exemption of February 2026 has run out for every order it listed (`S-IMP-056`) |
| Legal metrology | Importer's name and address and the country of origin on retail packages (`S-IMP-052`, `S-IMP-053`); registration (`S-IMP-054`) |
| Related supplier | Imports from a related seller may go to a Special Valuation Branch and stay provisionally assessed meanwhile. No extra duty deposit is taken, but failure to give information within 60 days brings a 5% security for up to three months (`S-IMP-066`). Mark the BoE provisional and keep the shipment on the exception list until final |
| Plastic EPR | Customs verifies the importer's EPR registration for plastic packaging and related imports (`S-IMP-055`) |
| Non-ferrous metal EPR | An importer of aluminium, copper or zinc scrap or used products, or a seller of imported products of these metals under own or original brand, must register as a producer (`S-IMP-061`) |

### Import payment rules

| Point | Rule |
|---|---|
| Time to pay | Within the period in the contract; the bank follows up (`S-IMP-036`) |
| Advance | Same bank for advance and later payments, unless both banks are told of a change (`S-IMP-037`); bank may require a standby letter of credit or guarantee above its thresholds (`S-IMP-038`) |
| Interest on delay | Not above the trade credit cost ceiling (`S-IMP-039`) |
| Gold and silver | No advance (`S-IMP-040`) |
| Goods not received | Bring the advance back. If it is not brought back in time, or the bank's entry stays open, later advances need a standby letter of credit or guarantee (`S-IMP-041`) |
| Small imports | Up to ₹10 lakh the bank may close on the importer's declaration (`S-IMP-042`) |
| Set-off | With bank permission, within the export realisation period (`S-IMP-043`) |

## Branches, chains and franchises

One IEC serves the legal entity (design assumption, not verified), while GST registration is per State. A shipment cleared under one GSTIN and sold from another moves between them as a supply: see [multi-entity patterns](/multi-entity/patterns/). The BoE must carry the GSTIN that will take the credit; a wrong GSTIN is corrected through customs, and IMS then moves the credit (`S-IMP-032`). Franchising is not a usual feature of import trading (common practice, not sourced).

## Reports owners and accountants expect

| Report | Question it answers | How often |
|---|---|---|
| Open shipment tracker | Where is each shipment and what is still to be billed? | Daily |
| Landed cost by shipment and item | What did this item really cost? | Per shipment |
| Duty due and BoE filing calendar | What must be filed or paid before arrival? | Daily |
| Foreign payables and advances ageing in currency and rupees | What falls due against contract dates? | Weekly |
| IDPMS matching | Which bills of entry are not closed by payment? | Monthly |
| Exchange gain and loss, realised and unrealised | What did currency do to profit? | Monthly |
| Import IGST: BoE against GSTR-2B | Which credit is missing or pending? | Monthly |
| Warehouse ageing | Which goods pass 90 days or the period? | Weekly |
| Scheme obligation | Duty saved, obligation met, time left | Monthly |
| Foreign remittance register | Form, part, tax, certificate for each payment | Monthly |

## Pain points and tools in use today

- A trader asks how to value goods after expensing charges (`D-IMP-002`). Test late bills without assuming a typical delay.
- Portal credit for imports must be checked against the books (`08-249`), and bills of entry now sit in IMS (`01-161`).
- A courier sample importer reports an open bank case after clearance (`D-IMP-004`).
- Zoho describes cross-bill allocation (`D-IMP-008`). Opsetu advertises late corrections (`D-IMP-007`).

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| Import chart accounts | [core] · sector configuration | Chart overlay | Day one |
| Shipment register and fields | [core] · sector configuration | Register, field definitions | Day one |
| Bill of entry capture and duty calculation | [core] · India statutory pack, sector configuration | Template, dated tables | Day one |
| Landed cost apportionment | [module: trade] [module: inventory] · sector configuration | Pack allocation defaults | Day one |
| Foreign currency ledgers and restatement | [core] | Account bindings | Day one |
| Reverse charge on imported services | [core] · India statutory pack | Account bindings, rule-pack parameter | Day one |
| Payment and bank closure tracking | [core] · sector configuration | Register, report | Next |
| Foreign remittance tax and forms | [core] · India statutory pack, sector configuration | Register, report | Next |
| Warehouse, high sea and bonded sales | [core] [module: trade] [module: inventory] · sector configuration | Pack Document template and tax templates | Next |
| Scheme obligation ledger | [core] · sector configuration | Register | Later |
| Compliance flags: BIS, labels, EPR | [core] · India statutory pack, sector configuration | Master flags, checks | Next |
| Bill of entry and bank statement import | [core] · sector configuration | File map | Next |
| Document reading for shipment papers | [core] · sector configuration | Job template | Later |

## Requirements

"Must" marks a requirement. Parameters live in [rule packs](/adaptability/rule-packs/). Each check names its level under the [flexibility principle](/product/flexibility-principle/); the entity may raise it. When a user, API caller or agent goes on past a check, the override is recorded and shown on the exception list.

### Shipments and documents

| Id | Requirement | Basis |
|---|---|---|
| SEC-IMP-R-001 | Each import must be a shipment record linking order, invoice, transport document, bill of entry, costs, goods receipts and payments. | Design decision: every later figure is worked out per shipment |
| SEC-IMP-R-002 | Where the entity has no IEC on record the system must warn that one is needed to import; where the annual update is not recorded after June it must warn that the code is liable to be deactivated. [India] | `12-001`, `S-IMP-001` |
| SEC-IMP-R-003 | A bill of entry must be stored with number, date, port, GSTIN, exchange rate, AV and each duty and tax per line. [India] | `11-031`, `S-IMP-009` |
| SEC-IMP-R-004 | The filing due date must be derived from arrival date, mode, station and country of consignment, and a shipment near or past it must appear on the calendar with a warn check. An inland container depot uses the day before arrival. [India] | `S-IMP-064`, `S-LGS-046`, `S-IMP-004` |
| SEC-IMP-R-005 | A bill of entry already recorded with the same number, date and port must not post again; the second copy attaches to the first. | Design decision: firm point, an event is counted once |
| SEC-IMP-R-006 | A bill of entry whose GSTIN is not one of the entity's registrations must still be recorded, with its IGST held in a holding account and listed as an exception. | Design decision: missing set-up never stops an event |

### Duty calculation

| Id | Requirement | Basis |
|---|---|---|
| SEC-IMP-R-007 | Duty must be computed in the order AV, BCD, SWS, trade remedy duties, IGST, from dated rule-pack parameters per tariff line, taking the rate date from `S-IMP-014` (advance filing included). [India] | `S-IMP-016`, `S-IMP-018` |
| SEC-IMP-R-008 | The computed figures must be compared with the bill of entry; the bill of entry figures are posted and a difference beyond `imp.duty_tolerance` must warn. | Design decision: firm point, an outside system's answer is not invented |
| SEC-IMP-R-009 | SWS must not be computed on anti-dumping, safeguard or countervailing duty. [India] | `S-IMP-018` |
| SEC-IMP-R-010 | AV must add transport, handling and insurance to the place of importation, and use the fallback percentages from parameters only when the actual cost is not ascertainable. [India] | `S-IMP-010`, `S-IMP-011`, `S-IMP-012`, `S-IMP-013` |
| SEC-IMP-R-011 | The customs exchange rate and the books exchange rate must be separate fields. | `S-IMP-009`, `S-IMP-048` |
| SEC-IMP-R-012 | A reassessment or refund must be a new linked entry that adjusts cost or expense and IGST, never an edit of the posted bill of entry. | Design decision: firm point, correction by new entry |
| SEC-IMP-R-013 | Selecting deferred payment without evidence of approval must warn and show the ordinary deadline for the assessment type. Keep the selection and list the missing evidence. Evidenced deferral is due monthly. Overdue duty shows interest at `imp.duty_interest`. [India] | `S-IMP-005`, `S-IMP-007`, `S-LGS-048`, `S-LGS-043` |

### Landed cost and stock

| Id | Requirement | Basis |
|---|---|---|
| SEC-IMP-R-014 | Creditable IGST must not be added to stock cost; non-creditable IGST must be. [India] | `12-008`, `01-015` |
| SEC-IMP-R-015 | BCD, SWS, trade remedy duties, freight, insurance and clearing charges must be apportioned to items by a chosen basis (value, weight, volume or quantity), stored with the shipment. | `S-IMP-051`; Design decision: basis depends on the goods |
| SEC-IMP-R-016 | Demurrage, detention, late charges and interest must default to expense; capitalising them must ask for a reason. | `S-IMP-051`; Design decision: entity may have a case for including them |
| SEC-IMP-R-017 | A cost arriving after goods are sold must be split between stock on hand and cost of sales, and shown to the accountant. | Design decision: keeps margin and stock right |
| SEC-IMP-R-018 | Where goods are received before all bills arrive, an estimated landed cost may be used; the bill, when it comes, must replace the estimate and never add to it. | Design decision: trade cannot wait for the last bill |
| SEC-IMP-R-019 | A shipment open beyond `imp.shipment_open_days` without receipt must appear on the exception list. | Design decision: catches lost or unrecorded goods |
| SEC-IMP-R-020 | Short, damaged or excess receipts must be recorded against the shipment with the claim or loss account chosen. | Design decision: separates insurance claim from cost |
| SEC-IMP-R-056 | A customs broker must have a running account: advances given, duty and third-party charges paid on our behalf, and the broker's own fee. Each reimbursement must cite the third party's bill or the duty challan, and the system must list reimbursements with no supporting document. Duty the broker paid is matched to the bill of entry and is not booked twice. | `11-034`; Design decision: brokers send one debit note that mixes all three |

### Foreign currency and payments

| Id | Requirement | Basis |
|---|---|---|
| SEC-IMP-R-021 | Each foreign payable and advance must be held in currency and rupees with the rate of each movement. | `S-IMP-048` |
| SEC-IMP-R-022 | Unpaid monetary balances must be restated at the closing rate at period end, with realised and unrealised differences kept apart; advances for goods are not restated by default. | `S-IMP-049`, `S-IMP-050`; Design decision: advances are non-monetary |
| SEC-IMP-R-023 | An unpaid import past the contract date must raise a warn check showing that the bank will follow up and may need a reasoned extension. [India] | `S-IMP-036` |
| SEC-IMP-R-024 | An advance followed by payment through a different AD bank must warn and state that both banks are to be informed. A payment through a cross-border payment aggregator above ₹25 lakh must warn and suggest a bank wire. [India] | `S-IMP-037`, `S-LIT-049` |
| SEC-IMP-R-025 | An advance with no goods by the contract date must ask for a reason and show the repatriation duty and its effect on later advances. [India] | `S-IMP-041` |
| SEC-IMP-R-026 | An advance for gold or silver imports must raise a warn check stating that the regulations permit no advance. [India] | `S-IMP-040` |
| SEC-IMP-R-027 | Payment status per bill of entry must be shown, and matched to the bank's IDPMS statement; the closure status comes only from the bank. Each outward remittance, advance included, must be mapped to the bill or bills of entry it pays. A bill of entry with no remittance mapped, and an advance with no bill of entry, beyond parameter periods must appear on the exception list with the documents the bank still needs. [India] | `S-IMP-036`, `S-IMP-042` |
| SEC-IMP-R-028 | A set-off or third party payment must record the bank's permission reference; without it the entry posts with a warn check. | `S-IMP-043`; Design decision: the bank decides, the books record |
| SEC-IMP-R-055 | A letter of credit register must hold number, bank, amount, currency, expiry, margin deposit, the shipment it covers and the due date of each usance bill. Opening and amendment charges are expensed by default; adding them to shipment cost asks for a reason. When the bank pays the supplier and finances the importer, by buyer's credit or a similar loan, the payable moves from the supplier to a bank borrowing by a linked entry, so that the supplier is not shown as unpaid and the liability is counted once. Its interest accrues as finance cost. | Design decision: many trade imports are paid under bank credit |
| SEC-IMP-R-057 | An exposure report must show open payables and committed orders by currency and due date against forward contracts booked. A forward contract register holds bank, amount, rate, maturity and the payable it covers. Its accounting entries are proposed for the accountant and are not posted by the system on its own. | Design decision: the entity's hedging policy and accounting framework decide the entries |

### GST

| Id | Requirement | Basis |
|---|---|---|
| SEC-IMP-R-029 | Import IGST credit must be taken from the bill of entry, and matched to GSTR-2B and IMS before filing. [India] | `11-031`, `S-IMP-032`, `08-249` |
| SEC-IMP-R-030 | Claiming IGST for a bill of entry that is not in GSTR-2B must warn and show the difference. | `S-IMP-032`; Design decision: a portal delay need not stop a correct claim |
| SEC-IMP-R-031 | An invoice for an imported service must create the reverse charge liability, the self-invoice and a pending credit in the same event, with release on payment and eligibility. [India] | `S-IMP-031`, `01-059`, `01-403` |
| SEC-IMP-R-032 | A self-invoice not raised within `gst.rcm.self_invoice_days` must warn. [India] | `01-059` |
| SEC-IMP-R-033 | For a taxpayer covered by e-invoicing, a self-invoice for imported services dated on or after 1 January 2027 must be sent for a reference number; until received it shows as pending. The number is never invented. [India] | `S-IMP-034`, `07-161` |
| SEC-IMP-R-034 | Ocean freight must not attract the removed serial 10 reverse charge on goods imports from 1 October 2023; freight billed by a foreign carrier must be put to the accountant with the decision recorded. Until decided, the bill posts and shows as an open question. [India] | `S-IMP-028`; Design decision: treatment by contract is open |
| SEC-IMP-R-035 | A high sea or in-bond sale must be marked as not a supply, carry no GST from the seller, and keep the chain of agreements and transport document. [India] | `S-IMP-024`, `S-IMP-025`, `S-IMP-027` |
| SEC-IMP-R-036 | Marking a sale as high sea or in-bond when it is dated after clearance for home consumption must warn that it is an ordinary domestic supply, and the tax engine must compute tax on it as such; the mark does not remove the tax. [India] | `S-IMP-025` |
| SEC-IMP-R-037 | An e-way bill for movement from the port must carry the bill of entry number and date. [India] | `S-IMP-033` |
| SEC-IMP-R-053 | A service from a foreign intermediary dated on or after 30 March 2026 must be treated by the tax engine as an import of service under reverse charge. [India] | `S-IMP-062` |

### Tax on foreign payments

| Id | Requirement | Basis |
|---|---|---|
| SEC-IMP-R-038 | Each remittance to a non-resident must record a chargeability decision, its reason and who took it. A payment for goods defaults to not chargeable; the supplier master asks once about a branch or agent in India, and a yes sends the payment to the accountant. | `02-068`, `S-IMP-065`; Design decision: the reason is needed at audit |
| SEC-IMP-R-039 | Where no decision is recorded, the payment must warn and offer to ask the accountant; a missing decision never prevents recording a payment already made. | Design decision: missing set-up never stops an event |
| SEC-IMP-R-040 | The system must work out which part of Form 145, or none, applies from chargeability, the year's aggregate, any officer certificate and the listed exceptions. [India] | `S-IMP-045`, `S-IMP-046` |
| SEC-IMP-R-041 | A remittance prepared without the needed Form 145 or Form 146 acknowledgement must warn; acknowledgement numbers come only from the portal. [India] | `S-IMP-044`, `02-335` |
| SEC-IMP-R-042 | Tax not deducted on a chargeable sum must ask for a reason and show the exposure. [India] | `02-068`; Design decision: the deduction protects tax due from a person outside the business |

### Warehousing and schemes

| Id | Requirement | Basis |
|---|---|---|
| SEC-IMP-R-043 | Goods in a customs warehouse must be held apart from free stock, with deposit order date and quantity. [India] | `S-IMP-021` |
| SEC-IMP-R-044 | Days in warehouse past `imp.warehouse.interest_free_days` must show accruing interest, and nearing the warehousing period must warn. [India] | `S-IMP-021`, `S-IMP-022` |
| SEC-IMP-R-045 | Clearance from warehouse must use the rate of duty on the date of the home consumption bill of entry. [India] | `S-IMP-014` |
| SEC-IMP-R-046 | Each scheme authorisation must hold duty saved, obligation, fulfilment and expiry, and warn when the pace of exports will not meet it. [India] | `S-IMP-057`, `S-IMP-058` |
| SEC-IMP-R-047 | Inputs imported duty free under an actual user condition must be marked as not transferable, even after the export obligation is met; a domestic sale of them must warn of this and ask for approval. [India] | `S-IMP-057` |

### Compliance flags and reporting

| Id | Requirement | Basis |
|---|---|---|
| SEC-IMP-R-048 | An item flagged as covered by a quality control order must warn at order entry, if no licence reference is held for the supplier, that the goods may not be imported without it; no transitional exemption is assumed unless a dated rule-pack entry gives one. [India] | `S-IMP-056`; Design decision: licence check before shipment is cheapest |
| SEC-IMP-R-049 | A retail packaged import must carry importer and origin details in the label data before dispatch, else warn. [India] | `S-IMP-052`, `S-IMP-053` |
| SEC-IMP-R-050 | A plastic packaging import without an EPR registration on record must warn before the order and before filing. [India] | `S-IMP-055` |
| SEC-IMP-R-051 | All rates, thresholds and dates in this page must be dated rule-pack parameters, and a past document must compute on the rule of its own date. | Design decision: law changed several times in the period |
| SEC-IMP-R-054 | An event must be counted once: each advance rupee is applied to one shipment or refunded; the IGST of one bill of entry is claimed once, including after amendment or release from the holding account; a reassessment posts only the difference; an amount set off against an export receivable is not also paid; an insurance claim amount is not also in stock cost or loss. | Design decision: firm point, an event is counted once |
| SEC-IMP-R-052 | An agent may read shipment papers and draft entries, but posting follows the same checks and approvals as a user, and the draft cites the source document. | Design decision: firm point, access rights and separation of duties |

## Edge cases and scenarios

| No. | Situation | Treatment |
|---|---|---|
| 1 | Ship arrives after a rate change announced while it was at sea, with the BoE filed in advance | The BoE counts as presented at entry inwards or arrival, so the new rate applies (`S-IMP-014`); keep both dates and compute on the rule date |
| 2 | BoE filed in advance, then reassessed upward | Post the difference as a new entry to cost or expense and IGST; show interest apart |
| 3 | Goods sold before the forwarder's bill arrives | Use the estimate, then split the true-up between stock and cost of sales |
| 4 | Part shipments against one advance | Allocate the advance rate across shipments in order; the balance stays in advances |
| 5 | Supplier never ships and refunds part of the advance | Record the refund at its rate, the difference as exchange gain or loss, and follow the repatriation rule (`S-IMP-041`) |
| 6 | Container held; demurrage and detention charged | Expense by default; keep the reason |
| 7 | Goods damaged in transit, insurer pays part | Claim receivable for the insured part; the rest is a loss. Input credit on goods lost or destroyed is blocked (`04-388`), so the IGST on the destroyed part is reversed and follows the goods into the claim or the loss. How this applies to goods lost before clearance was not researched |
| 8 | High sea sale at a price below cost | Post the loss; the IGST at clearance is the buyer's (`S-IMP-027`) |
| 9 | Warehoused goods sold in bond to a trader who clears later | Not our supply (`S-IMP-024`); the buyer pays IGST on the higher value (`S-IMP-017`) |
| 10 | Import of services from a related foreign company with no invoice | A service from a related person abroad in the course of business is a supply even without payment (`S-IMP-060`); raise it to the accountant. Valuation was not researched |
| 11 | BoE shows an old GSTIN after a change of registration | Hold the IGST, seek amendment in customs, follow IMS (`S-IMP-032`) |
| 12 | The supplier asks for payment to its group company in another country | A third party payment is allowed if the bank is satisfied it is genuine (`S-IMP-059`). Record the reference; closure comes from the bank |
| 13 | Goods re-exported after payment of duty | Keep the BoE link; drawback is outside this page |
| 14 | Transaction begun before 1 October 2026 and paid after | Follow the earlier foreign exchange framework (`08-114`) |
| 15 | Customs raises value because the price looks low | Post duty on the assessed value; books keep the actual purchase price plus the extra duty |
| 16 | Supplier's invoice in one currency, paid in another | Record the invoice currency; the cross rate difference is an exchange difference |

## Not verified and open questions

- The current text of section 15 of the Customs Act on the rate date could not be confirmed, because the official page shows another section, so the posted duty is always the one on the bill of entry (needs live access).
- Which quality control orders cover which tariff lines, and the licensing steps for foreign makers, are held as an item flag that only warns (needs live access).
- Whether freight bought directly from a foreign carrier is an imported service in India under each type of contract is put to the accountant case by case (needs adviser).
- No official text was found that names the outward return line for high sea and bonded sales, so the line is a setting that defaults to outside the return (needs adviser).
- Whether the 180-day payment condition reaches a foreign supplier of goods is not settled by the law or any circular, so nothing is reversed on its own (unsettled law).
- The transfer pricing effect of buying from a related foreign company, beyond the customs review described above, is decided outside the system (needs adviser).
- EPR duties of importers of electronic goods, batteries and tyres are reported by secondary sources to include registration as a producer, but the rule texts were not opened, so an item flag warns (needs live access).

## Verification

Checked on 27 December 2026 by a second reviewer. 54 statutory claims were re-opened: 44 confirmed, 10 corrected, none left unconfirmed. Claims S-IMP-061 to S-IMP-063 were added. Two-digit claims from earlier research were not re-opened.

Corrections that changed a figure or rule:

- Late presentation charges: ₹5,000 a day for three days then ₹10,000, with a ₹50,000 cap where no duty is payable; the ₹25,000 cap came from a rescinded standing order (`S-IMP-004`).
- Eligible Manufacturer Importer deferral: from 1 March 2026 (`S-IMP-007`).
- Advance bill of entry: the rate date is entry inwards or arrival (`S-IMP-014`).
- Social welfare surcharge also leaves out countervailing duty (`S-IMP-018`).
- High sea and bonded sales are outside supply from 1 July 2017, not 1 February 2019 (`S-IMP-024`, `S-IMP-025`).
- Change of bank after an advance is allowed if both are told (`S-IMP-037`).
- A standby letter of credit for later advances follows only if the earlier advance is not repatriated in time or its entry stays open (`S-IMP-041`).
- The quality control order transitional exemption has lapsed (`S-IMP-056`).
- Import of services from a related person: the rule covers any person, not only a taxable person (`S-IMP-060`).

Further check on 28 December 2026:

- Bill of entry at an inland container depot: due the day before arrival, not the arrival day (`S-IMP-064`).
- Customs interest: 15% simple a year (`S-LGS-043`).
- Sections 46, 47 and 48 of the Customs Act were read in the official text amended to the Finance Act, 2026 (`S-LGS-045`, `S-LGS-044`). The Tariff Act and the other customs sections cited here were read in consolidated copies that stop around 2018.
- Payment for goods and section 42 were read in the Income-tax Act, 2025 (`S-IMP-065`, `S-IMP-067`).
- AS 11 was read from a secondary reproduction. Ind AS 21 was not read.
- Several texts of the Income Tax Department, CBIC and the e-gazette were read as hosted copies because the official sites did not open.

## Sources

The claims file beside this page's research notes holds each link, locator and quotation. Claims with two-digit prefixes come from the earlier research files.

### Primary

- [Bengaluru Customs Public Notice 12/2021 (communicates CBIC Circular 08/2021-Customs)](https://bangalorecustoms.gov.in/wp-content/uploads/2023/12/air_pn_12_2021.pdf)
- [Nhava Sheva Public Notice 85/2018 on the 2018 bill of entry regulations (hosted copy)](https://cfsai.in/wp-content/uploads/2023/03/PN_085.pdf)
- [Bengaluru Customs Public Notice 03/2026](https://bangalorecustoms.gov.in/wp-content/uploads/2026/02/bcc_pn_03_2026.pdf)
- [DGFT Trade Notice 01/2021-22 on IEC updation (hosted copy)](https://fieo.org/eximupdates2021/uploads/editor/gj/s40p8g91hldx.pdf)
- [Finance Act, 2018, section 110 (Indian Kanoon copy)](https://indiankanoon.org/doc/20129988/)
- [Hazardous and Other Wastes Amendment Rules, 2025](https://moef.gov.in/storage/tender/1751520898.pdf)
- [Customs Act, 1962 (consolidated copy hosted by a High Court; amendments only up to about 2018)](https://thc.nic.in/Central%20Governmental%20Acts/Customs%20Act%201962.pdf)
- [Notification 91/2017-Customs (N.T.), amending the Customs Valuation Rules, 2007 (hosted copy of the gazette)](https://leatherindia.org/wp-content/uploads/2017/10/csnt91-2017.pdf)
- [Customs Tariff Act, 1975 (consolidated copy hosted by a High Court)](https://thc.nic.in/Central%20Governmental%20Acts/Customs%20Tariff%20Act,%201975.pdf)
- [CGST Act, 2017 (CBIC compilation up to 31 August 2021)](https://cbic-gst.gov.in/pdf/CGST-Act-Updated-31082021.pdf)
- [Notification 38/2023-Central Tax](https://gstcouncil.gov.in/sites/default/files/2024-05/gst-ct-38-2023.pdf)
- [Notification 13/2023-Integrated Tax (Rate) (hosted copy)](https://www.cggst.com/uploads/document/1753880634-132023-integrated-tax-rate.pdf)
- [Finance Act, 2023 (GST Council copy)](https://www.gstcouncil.gov.in/sites/default/files/2024-04/finance_act_of_2023.pdf)
- [Notification 28/2023-Central Tax](https://www.gstcouncil.gov.in/sites/default/files/2024-05/gst-ct-28-2023.pdf)
- [Notification 10/2017-Integrated Tax (Rate), as amended to 1 April 2019](https://gstcouncil.gov.in/sites/default/files/2024-02/10-reverse_charge-igst-01.04.2019.pdf)
- [CGST Rules, 2017, Part A (CBIC compilation, July 2020)](https://cbic-gst.gov.in/pdf/01072020_CGST-Rules-2017-Part-A-Rules.pdf)
- [Notification 04/2026-Central Tax, G.S.R. 918(E) (third-party-hosted gazette copy)](https://caalley.com/gst26/cgst-notification-04.pdf)
- [RBI: Foreign Exchange Management (Export and Import of Goods and Services) Regulations, 2026](https://www.rbi.org.in/Scripts/NotificationUser.aspx?Id=13277)
- [Income tax portal user manual for Form 145](https://www.incometax.gov.in/iec/foportal/newformpage/forms/form145-UM?mobile-app=1)
- [Accounting Standard 2 (ICAI access portal)](https://indasaccess.icai.org/Volume-III/AS/asb.html?a=105)
- [Legal Metrology (Packaged Commodities) Rules, 2011, consolidated (law firm hosted copy)](https://www.khaitanco.com/sites/default/files/2026-03/Legal%20Metrology%20%28Packaged%20Commodities%29%20Rules%202011.pdf)
- [S.O. 775(E) dated 12 February 2026 (BIS site)](https://www.bis.gov.in/wp-content/uploads/2026/02/Goods-Articles-Exemption-Order-against-Import-Order.pdf)
- [Foreign Trade Policy 2023, Chapter 4, revised 2026](https://content.dgft.gov.in/Website/Chapter_4_Revised_FTP_2026.pdf)
- [Foreign Trade Policy 2023, Chapter 5](https://content.dgft.gov.in/Website/Chapter_5_Revised_FTP_v1.2.2.pdf)

### Product documentation

- [Cashflo summary of the GSTN advisory on imports in IMS](https://www.cashflo.io/magazine/gstn-advisory-import-of-goods-section-in-invoice-management-system-ims)

### Secondary

- [ICAI journal: Union Budget 2026 amendments in customs law](https://cajournal.icai.org/article-details/union-budget-2026-transformative-amendments-in-customs-law)
- [Taxmann: customs duty calculation](https://www.taxmann.com/post/blog/customs-duty-calculation)
- [A2Z Taxcorp on the omission of section 13(8)(b)](https://a2ztaxcorp.net/a-new-era-for-place-of-supply-of-intermediary-services-exports-vs-imports-of-services-w-e-f-march-30-2026/)
- [Council for Leather Exports circular reproducing CBEC Circular 33/2017-Customs](https://leatherindia.org/leviability-of-igst-on-high-sea-sales-of-imported-goods-and-point-of-collection-thereof/)
- [TaxGuru article on Form 145 and Rule 220](https://taxguru.in/?p=1090040)
- [AAP Tax Law note on section 43 of the Income-tax Act, 2025](https://www.aaptaxlaw.com/income-tax-act-2025/section-43-income-tax-act-2025-taxation-foreign-exchange-fluctuation.html)
- [AS 11 as reproduced on TaxGuru](https://taxguru.in/chartered-accountant/as-11-effects-changes-foreign-exchange-rates.html)
- [TaxGuru report on Instruction 15/2026-Customs](https://taxguru.in/custom-duty/year-epr-registration-valid-plastic-import-clearance-cbic.html)
