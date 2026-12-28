---
title: "Exporters of goods"
description: "Sector pack for manufacturer exporters, merchant exporters and small courier and e-commerce exporters: shipping bills, GST refunds, FEMA realisation, incentives, foreign currency and export finance."
sidebar:
  order: 17
---

[pack] SEC-EXP requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. See [operation owners](#what-the-pack-contains) for [module: trade]. Apply the [layer map](/product/layer-map/) across channels.

Law is stated as on 28 December 2026. Every statutory figure is a rule-pack parameter with an effective date. Amounts and exchange rates in the examples are illustrations.

Terms used on this page:

- **Shipping bill**: the customs declaration for goods leaving India. A courier or post export uses its own form.
- **LUT**: letter of undertaking, which lets an exporter ship without charging integrated tax (IGST).
- **AD bank**: authorised dealer bank that handles the foreign exchange.
- **EDPMS**: the RBI system that holds each shipping bill open until payment is accounted for.
- **e-BRC**: electronic bank realisation certificate.
- **IEC**: importer-exporter code, needed to import or export (`12-001`).
- **FOB** and **CIF**: price terms under which the seller's price stops at loading (FOB) or includes insurance and freight to the destination port (CIF).

[Build guide and acceptance scenarios](/sectors/deep-dives/exporters-of-goods/)

## Who this covers

| Sub-type | Typical structure | Who keeps books, accountant visits |
|---|---|---|
| Manufacturer exporter | Own factory or job workers; some domestic sales | In-house accountant; CA for refunds and audit (Common practice, not sourced) |
| Merchant exporter | Buys finished goods and exports; few staff | Accountant monthly; customs broker per shipment (Common practice, not sourced) |
| Small courier exporter | Proprietor shipping parcels | Owner; accountant monthly (Common practice, not sourced) |
| E-commerce seller shipping abroad | Own web store or a marketplace | Owner or agency; see [E-commerce and D2C sellers](/sectors/ecommerce-and-d2c-sellers/) |
| Supplier to exporters | Sells to merchant exporters, SEZ units or deemed-export buyers | As any manufacturer |

Courier export consignments no longer carry a value cap: CBIC decided on this on 31 March 2026 `S-EXP-032`.

## How money moves

~~~mermaid
flowchart LR
  O["Export order or proforma"] --> A["Advance or letter of credit"]
  A --> P["Pre-shipment finance and production"]
  P --> I["Export invoice in foreign currency"]
  I --> S["Shipping bill and transport document"]
  S --> G["GSTR-1 Table 6A and refund"]
  S --> E["EDPMS entry at AD bank"]
  I --> R["Inward remittance"]
  R --> E
  R --> B["e-BRC evidence"]
  S --> B
  S --> N["Drawback and RoDTEP"]
  R --> F["Exchange difference and loan repayment"]
~~~

| Finance event | Source document | How often | Who |
|---|---|---|---|
| Receive advance | Bank inward remittance advice | Per order | Accountant |
| Draw pre-shipment credit | Bank sanction and order | Per order or running | Owner |
| Ship | Invoice, packing list, shipping bill, bill of lading or airway bill | Per shipment | Dispatch, customs broker |
| Negotiate or collect documents | Bank bill lodgement | Per shipment | Accountant |
| Receive payment | Remittance advice, e-BRC | Per shipment | Accountant |
| File GSTR-1 and GSTR-3B | Returns | Monthly or quarterly | Accountant |
| Claim refund | RFD-01 (credit route) or the shipping bill (IGST route) | Monthly (Common practice, not sourced) | Accountant |
| Claim drawback and RoDTEP | Shipping bill declaration, scrip ledger | Per shipment | Customs broker |
| Track export obligations | Authorisation records | Monthly | Accountant |
| Restate balances | Closing rates | Each balance sheet date | Accountant |

## Masters and documents

### Masters beyond the core

| Master | Added fields |
|---|---|
| Entity | IEC, IEC last confirmation date, AD code and bank per port, LUT reference and financial year, registration-cum-membership certificate, MSME status |
| Item | HSN or tariff item, drawback tariff item, RoDTEP eligibility, standard input-output norm reference, unit for customs |
| Overseas party | Country, currency, Incoterm, payment terms, group company link, ECGC buyer limit |
| Supplier (merchant exporter) | Concessional-rate eligibility, invoice 90-day clock |
| Authorisation | Type (advance, EPCG), number, date, duty saved, export obligation in value and quantity, due dates |
| Order or shipment | Incoterm, port, ship-to country, mode (sea, air, courier, post), tax route (LUT or IGST), realisation due date |

### Documents and print fields

| Document | Issued or received | Fields |
|---|---|---|
| Export invoice | Issued | Core fields, the export endorsement stating LUT or payment of IGST (`01-294`), currency, exchange rate used, Incoterm, port, country of destination, HSN by turnover (`01-029`) |
| Proforma invoice | Issued | No tax or ledger effect |
| Packing list | Issued | Cartons, weights, marks (Common practice, not sourced) |
| e-invoice | Issued where applicable | Supply type EXPWP or EXPWOP (`01-410`), unregistered recipient marker (`13-106`) |
| E-way bill | For road movement to the port | Port address as ship-to (`13-227`); generated with or after the invoice reference (`01-416`) |
| Shipping bill | Received from customs | Number, date, port, invoice references, FOB value, scheme codes |
| Transport document and insurance | Received | Number, date; on-board date drives realisation due date |
| Remittance advice and separate self-certified e-BRC record `D-EXP-005` | Received or generated | Amount, currency, rate, charges, shipping bill linked `S-EXP-030` |

For e-invoice-covered suppliers, export invoices are within e-invoicing; the turnover threshold is in `07-130`. The retail payment QR code rule does not extend to exports (`01-090`).

## Accounting treatment

### Chart-of-accounts overlay

| Account | Under |
|---|---|
| Overseas trade receivables, by currency | Trade receivables |
| Advances from overseas customers | Other current liabilities |
| GST refund receivable (IGST route), GST refund receivable (credit route) | Other current assets |
| Drawback receivable, RoDTEP scrip and receivable | Other current assets |
| Refund repaid for non-realisation (recoverable) | Other current assets |
| Forward premium receivable or payable | Other current assets or liabilities |
| Packing credit and post-shipment finance | Short-term borrowings |
| Export sales, goods | Revenue from operations |
| Export incentives | Other operating revenue |
| Freight and insurance recovered | Revenue from operations |
| Exchange gain or loss, realised and unrealised | Other income or other expenses |
| Export freight, insurance, clearing and agent commission | Selling expenses |
| ECGC premium | Insurance |

### Rates, timing and valuation

- Books use the exchange rate on the transaction date `S-EXP-038`. GST value of goods uses the customs-notified rate for the date of time of supply `S-EXP-003`. The two differ, so the invoice stores both.
- Foreign currency monetary balances are restated at the closing rate on each balance sheet date `S-EXP-039`. An advance to be settled by delivering goods is not an amount receivable or payable in money `S-EXP-044`; keep it at the receipt rate (Design decision: follows from that definition).
- A forward held to fix the rupee amount of a booked receivable: amortise the inception premium or discount and take exchange differences to profit or loss `S-EXP-040`. Forwards on firm commitments or forecast sales fall outside that treatment `S-EXP-041`; [core] the document service records them off the ledger and asks for the entity's hedge policy.
- Revenue follows transfer of significant risks and rewards (`04-058`). The Incoterm and transport document are evidence; the pack sets the recognition event per Incoterm and the accountant confirms it.
- Stock shipped but not yet sold stays in inventory, at the lower of cost and net realisable value (`04-052`).
- Export incentives are recognised when collection is reasonably certain `S-EXP-042`. Where the incentive scheme has ended or its rate is unknown, nothing accrues by itself; a user may enter an accrual by hand with a reason. [decision SWEEP-SEC1-14]
- Dimensions: shipment, order, overseas buyer, currency, port, authorisation.

### Worked journals

**J1. Advance of USD 2,000 received at ₹84.** No GST arises on an advance for goods by a regular taxpayer (`01-043`).

| Account | Debit | Credit |
|---|---:|---:|
| Bank | ₹1,68,000 | |
| Advances from overseas customers | | ₹1,68,000 |

**J2. Shipment of USD 10,000 FOB under LUT, transaction rate ₹85.** The advance is applied at its own rate; the balance USD 8,000 is booked at ₹85.

| Account | Debit | Credit |
|---|---:|---:|
| Overseas receivable | ₹6,80,000 | |
| Advances from overseas customers | ₹1,68,000 | |
| Export sales | | ₹8,48,000 |

**J3. A CIF sale of USD 11,000, of which USD 1,000 is freight and insurance, rate ₹85.**

| Account | Debit | Credit |
|---|---:|---:|
| Overseas receivable | ₹9,35,000 | |
| Export sales | | ₹8,50,000 |
| Freight and insurance recovered | | ₹85,000 |

**J4. Freight ₹60,000 by sea and insurance ₹20,000 for that shipment.** The tax shown is 5% on the vessel freight and 18% on the insurance, ₹3,000 and ₹3,600. The amounts are illustrative and the supplier's invoice decides. The exemption for export freight ended on 30 September 2022 `S-TRN-021`.

| Account | Debit | Credit |
|---|---:|---:|
| Export freight and insurance | ₹80,000 | |
| Input IGST | ₹6,600 | |
| Trade payable, forwarder | | ₹86,600 |

**J5. Balance of J2 received: USD 8,000 at ₹86.20, bank charges ₹1,200.**

| Account | Debit | Credit |
|---|---:|---:|
| Bank | ₹6,88,400 | |
| Bank charges | ₹1,200 | |
| Overseas receivable | | ₹6,80,000 |
| Exchange gain, realised | | ₹9,600 |

**J6. Year end: USD 5,000 receivable booked at ₹85, closing rate ₹84.40.**

| Account | Debit | Credit |
|---|---:|---:|
| Exchange loss, unrealised | ₹3,000 | |
| Overseas receivable | | ₹3,000 |

**J7. Forward sale of USD 10,000 for three months; spot ₹85, forward ₹85.60.** One month's share of the ₹6,000 premium.

| Account | Debit | Credit |
|---|---:|---:|
| Forward premium receivable | ₹2,000 | |
| Forward premium income | | ₹2,000 |

**J8. Export on payment of IGST: value ₹8,50,000 at an illustrative 18%.** The buyer is not charged.

| Account | Debit | Credit |
|---|---:|---:|
| GST refund receivable, IGST route | ₹1,53,000 | |
| Output IGST | | ₹1,53,000 |

**J9. Refund of accumulated credit of ₹90,000 applied for under LUT, with no integrated tax credit balance** `S-EXP-046`.

| Account | Debit | Credit |
|---|---:|---:|
| GST refund receivable, credit route | ₹90,000 | |
| Input CGST | | ₹45,000 |
| Input SGST | | ₹45,000 |

**J10. Provisional refund of 90% received** (`01-302`).

| Account | Debit | Credit |
|---|---:|---:|
| Bank | ₹81,000 | |
| GST refund receivable, credit route | | ₹81,000 |

**J11. Drawback ₹12,000 and RoDTEP ₹6,800 accrued on a shipment of 2026.** For RoDTEP the let export order date, the day customs clears the goods for export, decides eligibility and rate `S-LGS-049`. Drawback takes the dated drawback schedule.

| Account | Debit | Credit |
|---|---:|---:|
| Drawback receivable | ₹12,000 | |
| RoDTEP scrip receivable | ₹6,800 | |
| Export incentives | | ₹18,800 |

**J12. RoDTEP e-scrip used against basic customs duty on an import** `S-EXP-025`. Basic customs duty is part of the cost of the import.

| Account | Debit | Credit |
|---|---:|---:|
| Inventory, imported material (duty) | ₹6,800 | |
| RoDTEP scrip receivable | | ₹6,800 |

**J13. Merchant exporter buys goods of ₹5,00,000 at 0.1% IGST** `S-EXP-009`.

| Account | Debit | Credit |
|---|---:|---:|
| Inventory | ₹5,00,000 | |
| Input IGST | ₹500 | |
| Trade payable | | ₹5,00,500 |

**J14. Packing credit of ₹5,00,000 repaid after 90 days with interest ₹12,000; subvention of 2.75% on eligible credit** `S-EXP-035`. Subvention is ₹5,00,000 x 2.75% x 90/365, rounded to ₹3,390.

| Account | Debit | Credit |
|---|---:|---:|
| Packing credit | ₹5,00,000 | |
| Interest expense | ₹8,610 | |
| Subvention receivable | ₹3,390 | |
| Bank | | ₹5,12,000 |

Where the bank nets the subvention, the bank line is ₹5,08,610 and no receivable arises.

**J15. Proceeds not realised and not written off: refund of ₹90,000 repaid with ₹1,500 interest** `S-EXP-004`.

| Account | Debit | Credit |
|---|---:|---:|
| Refund repaid for non-realisation (recoverable) | ₹90,000 | |
| Interest expense | ₹1,500 | |
| Bank | | ₹91,500 |

**J16. Overseas agent commission of USD 500 at ₹85, reverse charge at an illustrative 18%** `S-EXP-033` (`11-028`). An e-invoice-covered exporter also reports the self-invoice from 1 January 2027 `S-EXP-048`.

| Account | Debit | Credit |
|---|---:|---:|
| Export agent commission | ₹42,500 | |
| Payable to agent | | ₹42,500 |
| Reverse charge pending | ₹7,650 | |
| IGST payable under reverse charge | | ₹7,650 |

For J16 use `J040` and `J041`. On evidenced payment use `J042`, then move the supported share to input credit under `J043` and denied amounts to cost under `J044`.

## GST

### Two routes

An export of goods is zero-rated. The exporter picks a route per shipment.

| Point | Under LUT or bond | On payment of IGST |
|---|---|---|
| Condition | RFD-11 before export `S-EXP-001`; the LUT is for a financial year (`01-406`) | Goods not in the restricted table `S-EXP-007` |
| Refund | Accumulated input credit, on RFD-01 (`01-293`) | IGST paid; the shipping bill is the application `S-EXP-005` |
| Cash effect | No tax paid on output | Tax paid, then refunded |
| Conditions to watch | Export within three months of invoice, else tax and interest within fifteen days `S-EXP-002`; a default suspends the facility (`01-407`) | Shipping bill and GSTR-1 must agree (`01-295`) |

Rule 96(10), which closed the IGST route to users of certain concessional procurement schemes, was omitted by notification from 8 October 2024. CBIC Circular 264/10/2026 of 26 October 2026 now treats the omission as effective from 23 October 2017 for pending proceedings `S-EXP-006`. [core] The tax engine must not apply the restriction when recomputing an open period; concluded cases need accountant review. The circular treats rules 89(4A) and 89(4B) the same way `S-LGS-041`.

### Refund of accumulated credit

- The ordinary ceiling is zero-rated turnover times net input tax credit divided by adjusted total turnover (`01-392`). From 1 November 2026 the cap of 1.5 times domestic like-goods value is omitted from the goods turnover wording (`01-304`), and this is read to apply to every application filed from that date, whatever its period `S-EXP-047`.
- From the same date the refund is debited from integrated tax credit first, then from central and State tax equally `S-EXP-046`.
- Apply within two years of the relevant date; for goods by sea or air it starts from departure (`01-300`).
- Orders are ordinarily due within 60 days; the ₹1,000 floor has an exception for export goods with tax paid (`01-301`, `01-302`).
- Goods subject to export duty get neither refund route (`01-391`).
- Capital goods credit enters the computation for availment from 1 April 2027 (`01-316`); it is not available for this year's claims.

### Reconciliation: shipping bill, GSTR-1 and customs

GSTR-1 Table 6A carries each export invoice with shipping bill number, date and port, and GSTR-3B shows zero-rated supply in 3.1(b) (`01-388`). Customs matches the two. Show an invoice summary over the line allocations in SEC-EXP-R-010. Track registration, manifest, return version, transmission, validation, scroll, receipt and any hold independently. A filer saw different validation results by month while still awaiting a scroll `D-EXP-001`. At warn, compare both records and offer a linked amendment on the side with the error. The customs record is the outside fact, so where the shipping bill cannot be changed the amendment is to GSTR-1 (Design decision).

### Special supplies

| Supply | Treatment |
|---|---|
| Sale to a merchant exporter | Concessional 0.1% `S-EXP-009`; export within 90 days of the supplier's invoice `S-EXP-010`; the supplier tracks shipping bill proof and, from 1 December 2026, files it with its own refund claim `S-EXP-050` |
| Deemed exports (for example to an export oriented unit) | Tax is charged; not under LUT (`11-041`, `11-050`); Table 6C (`11-044`); refund by supplier or recipient `S-EXP-008` |
| SEZ unit or developer | Zero-rated for authorised operations (`01-390`); Table 6B (`11-044`) |
| Overseas agent commission | Intermediary place of supply follows the recipient from 30 March 2026 `S-EXP-033`; a supplier abroad and recipient in India is an import of service for reverse charge (`11-028`) |
| Freight and insurance charged to the buyer | Part of the value of the supply `S-EXP-043` |
| Freight and insurance bought for the export | Taxed since the export freight exemption ended on 30 September 2022 `S-TRN-021`. Rate parameters default to 5% for transport by vessel and 18% for air and insurance; the supplier's invoice is what gets posted, and a different rate is noted at inform |
| Tax paid under a LUT default, money or goods later in order | No refund step is written in rule 96A `S-LGS-036`. Keep the tax as a recoverable claim under review, not as income, and prompt a refund application on receipt. The accountant confirms the claim |
| E-way bill | As for other goods for road movement to the port (`13-227`) |

## Income tax and other levies

| Topic | Rule | Basis |
|---|---|---|
| Is overseas agent commission taxable in India? | It is taxed here if the agent has a business connection in India or is paid for managerial, technical or consultancy work `S-EXP-057`. The pack proposes "not chargeable" when the agent record says all work is outside India with no establishment here, and warns if the scope includes market research or advice. The facts decide, so keep the agreement and let the accountant confirm | Default setting, not settled law |
| Remittance to a non-resident (commission, services) | Form 145, with an accountant's Form 146 where the rules require it (above ₹5 lakh for taxable payments without an officer's certificate). A short list of remittances needs no Form 145 when not chargeable `S-LIT-026`; agent commission is not read as being on it | `02-335`, `11-114`, `11-118` |
| Purchase of goods from a resident | Tax at 0.1% above ₹50 lakh per seller, buyer turnover above ₹10 crore | `02-043` |
| Cash receipts | The core cash-receipt restriction applies (section 186, old section 269ST) | `11-093` |
| Tax audit | Section 63 thresholds | `02-366` |
| Export incentives | Cash assistance, drawback and similar incentives are business income | Design decision: post to revenue so the tax computation picks them up; section text not captured as a claim |

## Licences, registers and regulators

| Matter | What the software does | Basis |
|---|---|---|
| IEC | Print and validate; remind from April to June to confirm; warn on new export documents if de-activated [decision SWEEP-SEC1-15] | `S-EXP-031` |
| LUT | One per financial year; warn on a LUT-route invoice without a current reference and offer the IGST route [decision SWEEP-SEC1-16] | `S-EXP-001` (`01-406`) |
| Authorisation registers | Imports, consumption, exports and obligation balance per authorisation | `S-EXP-027` |
| Export register | Shipping bill to remittance to e-BRC, with EDPMS status | `S-EXP-030` `S-EXP-016` |
| GST refund register | Claim, amount, stage, interest, repayment | `S-EXP-004` `S-EXP-045` |
| Retention | Core retention rules; authorisation records until closure by the authority (Design decision) | |

### Foreign exchange (FEMA)

The 2026 regulations apply from 1 October 2026 `S-EXP-011` and the 2026 Directions replace the older export Master Direction `S-EXP-023`.

| Matter | Rule | Basis |
|---|---|---|
| Export declaration | Deemed filed with the shipping bill at EDI ports | `S-EXP-012` |
| Realisation period | Nine months from shipment, or from sale out of an overseas warehouse | `S-EXP-013` `S-LGS-037` |
| Rupee invoicing or settlement | Twelve months; either one is enough, so a foreign currency invoice settled in rupees qualifies | `S-EXP-014` `S-LGS-037` |
| Extension | By the AD bank on reasons | `S-EXP-015` |
| Small entries | Up to ₹10 lakh per shipping bill, closure on the exporter's declaration, quarterly if preferred | `S-EXP-016` |
| Short realisation | AD bank may allow reduction; up to ₹10 lakh on declaration | `S-EXP-017` |
| Set-off with import payables | With the same overseas party or group, with AD permission, within the realisation period | `S-EXP-018` |
| Third-party receipt | With AD permission | `S-EXP-019` |
| Advance | Same AD bank for advance and proceeds, unless both are told. No fixed shipment period was seen in the 2026 text, so hold the contract shipment date and the limit the bank gives; one year is not built in | `S-EXP-020` |
| Caution list | An exporter listed on 30 September 2026 stays under the old order until removed; store the status and its date | `S-LGS-040` |
| Payment aggregator | At most ₹25 lakh per transaction; warn above it and suggest a bank wire | `S-LIT-049` |
| Long overdue | More than one year past due: further exports only against full advance or irrevocable letter of credit | `S-EXP-021` |
| Merchanting trade | Six months between outward and inward legs | `S-EXP-022` |

The period in force is chosen by shipment date; older shipments keep the rule that applied to them until the bank confirms otherwise. The 2026 regulations save things done before the change `S-LGS-039`, and banks may handle earlier transactions `S-LGS-038`, but neither text says in terms how an old due date runs. The old due date is therefore the default and the nine-month date is shown as an early reminder (Design decision; confirm with the bank).

### Export incentives and schemes

| Scheme | What the software needs | Status on 28 December 2026 |
|---|---|---|
| Duty drawback | Tariff item, rate and cap by date; claim on the shipping bill; recovery if not realised `S-EXP-026` | Operating; rate schedule is a parameter |
| RoDTEP | Eligibility, rate, cap, scrip ledger `S-EXP-025` | Notified only up to 31 December 2026 `S-EXP-024`; no later notification was found |
| RoSCTL (apparel and made-ups) | Eligibility, rate, cap, scrip ledger | Extended only up to 31 December 2026 `S-EXP-049` |
| Advance authorisation | Duty-free inputs register, value addition of at least 15% `S-EXP-028`, obligation within 18 months `S-EXP-027` | Operating |
| EPCG | Duty saved, six times obligation in six years `S-EXP-051`; half by the end of year four and the rest in years five and six `S-EXP-052`; extension of up to two years on a fee, with no longer period named for MSMEs `S-EXP-053` | Operating |
| Interest subvention (MSME) | 2.75% on listed tariff lines `S-EXP-035`, ₹50 lakh a year ceiling `S-EXP-036` | Notified January 2026 |

[core] Warn before accrual and default to tracking RoDTEP or RoSCTL by itself on a shipment whose let export order is dated 1 January 2027 or later until the dated rule confirms continuation. A hand entry is allowed with a reason. [decision SWEEP-SEC1-14] A bill filed in December and cleared in January therefore falls outside the notified period `S-LGS-049`, so the pack warns on every December bill not yet cleared.

- 28 December 2026: the date basis for RoDTEP and RoSCTL is the let export order. It replaced the shipping bill date used here before. What the decision allows has not changed.

### Export finance and insurance

- Pre-shipment (packing) credit is a loan against an order; post-shipment credit finances the bill after shipment. Track each drawal against orders and shipments and repay from the linked proceeds (Common practice, not sourced).
- RBI's enhanced period of up to 450 days ran to 30 June 2026 `S-EXP-034`. The current tenor comes from the bank sanction.
- ECGC policies cover buyer and political risks, not exchange rate movement or quality disputes `S-EXP-037`. Store the buyer limit, declaration due dates and the claim waiting period from the policy.

## Branches, chains and franchises

Exporters rarely run franchises. Multi-location exporters may have several GSTINs, units in special zones and job workers; refunds are computed per GSTIN while IEC and PAN are one. Supplies between a domestic unit and a zone unit are separate documents. An overseas branch or warehouse is a foreign operation, or a stock location with a sale at the later date, and its realisation clock starts from that sale `S-EXP-013`. See [Organisation patterns](/multi-entity/patterns/).

## Reports owners and accountants expect

| Report | Question it answers | How often |
|---|---|---|
| Shipment tracker | Where is each shipment: document, payment, refund, incentive? | Daily |
| Realisation ageing by due date | What must be realised or extended soon? | Weekly |
| LUT export-within-three-months watch | Which invoices lack a shipping bill? | Weekly |
| Shipping bill versus GSTR-1 reconciliation | Which refunds are stuck and why? | Monthly |
| Refund working and ageing | How much is claimable, claimed, received? | Monthly |
| Open foreign currency position and forward cover | What is exposed? | Weekly |
| Shipment profitability | Did the order earn after freight, commission, finance, incentives and exchange? | Per shipment |
| Authorisation obligation status | Are we on course? | Monthly |
| Incentive accrued against received | What is still due? | Monthly |
| Exchange gain or loss | Realised and unrealised by currency | Monthly |

## Pain points and tools in use today

- Refunds stall when the invoice data in GSTR-1 and the shipping bill disagree; [core] [claim review](/core/tax-engine/#evidence-by-tax-share) warns before filing (`01-295`).
- The realisation period moved during 2026: regulations notified in January set fifteen months and a September amendment made it nine `S-EXP-013`.
- RoDTEP has been extended in short steps, so exporters cannot be sure of the rate on future orders `S-EXP-024`.
- General accounting tools cover multi-currency export invoices and GSTR-1 (`06-293`); the [core] [evidence chain](/core/documents/#evidence-and-mandates) links shipments, remittances and refunds (Design decision).
- An exporter reports a closure request after full payment `D-EXP-002`. Missing tagging is one possible cause to investigate (SEC-EXP-R-051). Pooled credits remain a design assumption (SEC-EXP-R-052). Shipzora already advertises tracking across portals `D-EXP-007`.

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| Multi-currency ledger, open items, restatement | [core] | Account bindings | Day one |
| Export accounts | [core] · sector configuration | Chart overlay | Day one |
| IEC, AD code, LUT, shipment fields | [core] · sector configuration | Field definitions | Day one |
| Export invoice, proforma, packing list | [core] [module: trade] · sector configuration | Document template | Day one |
| Shipment tracker and shipping bill register | [core] · sector configuration | Register, report | Day one |
| Table 6A, refund working | [core] · India statutory pack, sector configuration | Rule-pack parameter, report | Day one |
| Realisation and EDPMS tracking | [core] · sector configuration | Register, report | Day one |
| Incentive accrual and scrip ledger | [core] · sector configuration | Account bindings, register | Next |
| Authorisation obligation register | [core] · sector configuration | Register | Next |
| Packing credit and forwards | [core] · sector configuration | Account bindings | Next |
| Bank, ICEGATE and e-BRC imports | [core] · sector configuration | File maps | Next |
| Mismatch diagnosis and claim drafting | [core] · sector configuration | Checklists and templates | Later |

## Requirements

A check on this page is at level warn unless another level is stated; the entity may raise it. An override is recorded (who, when, what the check said and the reason) and shown on the exception list, as the [flexibility principle](/product/flexibility-principle/) requires.

### Masters and documents

| Id | Requirement | Basis |
|---|---|---|
| SEC-EXP-R-001 | The system must hold IEC, AD bank and code per port, and LUT reference with its financial year. An export invoice without a valid IEC is a check at level warn that shows the consequence. [India] [decision SWEEP-SEC1-15] | `12-001` |
| SEC-EXP-R-002 | Every export document must carry one tax route, LUT or payment of IGST, and print the matching endorsement. [India] | `01-294` |
| SEC-EXP-R-003 | A LUT-route invoice dated outside a current LUT is a check at level warn that shows the consequence and offers the IGST route. [India] [decision SWEEP-SEC1-16] | `S-EXP-001` `01-406` |
| SEC-EXP-R-004 | An IGST-route invoice containing a restricted item is a check at level warn; the user is told before sending that a government system may reject the refund. [India] [decision SWEEP-SEC1-17] | `S-EXP-007` |
| SEC-EXP-R-005 | The invoice must store the transaction-date accounting rate and the customs-notified GST rate of exchange separately, each with source and date. | `S-EXP-038` `S-EXP-003` |
| SEC-EXP-R-006 | Charges recovered from the buyer, including freight and insurance, must form part of the GST value and be shown separately from goods value. | `S-EXP-043` |
| SEC-EXP-R-007 | Export e-invoices must use the export supply types and unregistered-recipient marker. [India] | `01-410` `13-106` |
| SEC-EXP-R-008 | A proforma must not post or report. | Design decision: it is not a supply document. |

### Shipment and reconciliation

| Id | Requirement | Basis |
|---|---|---|
| SEC-EXP-R-009 | Each export invoice line must link to a shipment and, once filed, to shipping bill number, date, port and on-board or export date. | `01-388` |
| SEC-EXP-R-010 | One invoice may map to several shipping bills and one shipping bill to several invoices. Quantities above the invoiced quantities are a check at level warn. [decision SWEEP-SEC1-18] | Design decision: part shipments are normal. |
| SEC-EXP-R-011 | Under LUT the system must warn from 60 days after invoice without export evidence and, after the three months or extension, compute tax and interest for payment within fifteen days. [India] | `S-EXP-002` |
| SEC-EXP-R-012 | Before GSTR-1 filing the system must compare invoice number, date, value and IGST with the shipping bill and list every difference. | `01-295` |
| SEC-EXP-R-013 | A correction to a reported export must be an amendment entry with a link to the original; the filed row must not be edited. | Design decision: audit trail. |
| SEC-EXP-R-014 | Courier and postal exports must use their own declaration type, with no value cap applied to courier consignments from 1 April 2026. A postal export uses form PBE-III for e-commerce and PBE-IV otherwise, and the incentive choice is recorded when the form is prepared. [India] | `S-EXP-032` `S-EXP-054` |

### Refunds

| Id | Requirement | Basis |
|---|---|---|
| SEC-EXP-R-015 | The credit-route working must apply the rule formula with turnover and credit taken from posted data, with each excluded item listed. [India] | `01-392` |
| SEC-EXP-R-016 | The working must select formula wording by the dates each change applies from: the claim period, or the filing date of the application where the change applies to applications. | `01-304` `01-316` `S-EXP-047` |
| SEC-EXP-R-017 | The system must track the two-year limit from the relevant date of each shipment. [India] | `01-300` |
| SEC-EXP-R-018 | Applying for a credit-route refund must post the debit of the credit ledger to a refund receivable, by tax head in the order the rule in force prescribes. [India] | `S-EXP-046`; Design decision: the balance is no longer usable. |
| SEC-EXP-R-019 | Provisional, final, rejected and recredited amounts must be recorded separately. | `01-302` |
| SEC-EXP-R-020 | Goods liable to export duty must be left out of both routes in the working by default. A user who adds them back is warned before the claim is sent. [India] [decision SWEEP-SEC1-17] | `01-391` |
| SEC-EXP-R-021 | A refund on shipments not realised within the FEMA period must raise a repayment task due in thirty days, with interest, except to the extent written off by the RBI or the AD bank, and track the re-claim window (parameter `gst.refund.reclaim.months`) if realised later. [India] | `S-EXP-004` `S-EXP-045` |

### Foreign currency and realisation

| Id | Requirement | Basis |
|---|---|---|
| SEC-EXP-R-022 | Each shipping bill must get a realisation due date from shipment date, currency of invoice or settlement and the parameter fema.realisation.months by date. [India] | `S-EXP-013` `S-EXP-014` |
| SEC-EXP-R-023 | Extensions, reductions, set-offs and third-party receipts must be recorded with the bank reference. Closing an entry without one is a check at level warn, and the entry is listed as not confirmed by the bank. [decision SWEEP-SEC1-19] | `S-EXP-015` `S-EXP-017` `S-EXP-018` `S-EXP-019` |
| SEC-EXP-R-024 | The system must flag entries up to the parameter fema.declaration.limit (₹10 lakh) as closable by declaration and prepare the quarterly list. [India] | `S-EXP-016` |
| SEC-EXP-R-025 | When any entry is more than one year past due, a new export order without full advance or irrevocable letter of credit is a check at level warn that shows the restriction; the user may record the bank instruction with it. [India] [decision SWEEP-SEC1-20] | `S-EXP-021` |
| SEC-EXP-R-026 | Receipts must be allocated to invoices in the invoice currency; a difference must post to realised exchange gain or loss. | `S-EXP-038` |
| SEC-EXP-R-027 | Bank charges deducted abroad or in India must be captured separately and must not reduce export sales. | Design decision: realisation and expense are different facts. |
| SEC-EXP-R-028 | At each balance sheet date foreign currency receivables, payables and loans must be restated at the closing rate, with reversal or carry-forward by entity policy. | `S-EXP-039` |
| SEC-EXP-R-029 | Advances for goods must be kept at receipt rate and applied to the invoice at that rate. | `S-EXP-044` |
| SEC-EXP-R-030 | A forward must record notional, rate, spot at inception, maturity and the item covered; premium must be amortised and cancellation gain or loss posted at once. | `S-EXP-040` |
| SEC-EXP-R-031 | Forwards on forecast or firm-commitment sales must be held separately and not posted by the AS 11 rule. | `S-EXP-041` |
| SEC-EXP-R-032 | Merchanting trade must track both legs and warn before six months. [India] | `S-EXP-022` |

### Incentives and authorisations

| Id | Requirement | Basis |
|---|---|---|
| SEC-EXP-R-033 | Incentive accrual must take rate, cap and validity from dated parameters. RoDTEP and RoSCTL read them by let export order date, and a bill filed but not cleared before the scheme's last date raises a warning. With no valid parameter nothing accrues by itself and an exception is raised; a user may enter an accrual by hand with a reason. A hand entry names its shipping bill, and an accrual worked later for that bill takes it into account, so the incentive on a bill is accrued once. [decision SWEEP-SEC1-14] | `S-EXP-024` `S-LGS-049`; Design decision: never guess a rate. |
| SEC-EXP-R-034 | Accrual must be recognised only when collection is reasonably certain, and reversed with a reason if the claim fails. | `S-EXP-042` |
| SEC-EXP-R-035 | A RoDTEP scrip must have its own ledger of generation, use and balance; use must tie to a bill of entry. | `S-EXP-025` |
| SEC-EXP-R-036 | Drawback on unrealised proceeds must raise a repayment review. [India] | `S-EXP-026` |
| SEC-EXP-R-037 | Each authorisation must track duty-free imports, consumption and qualifying exports, with obligation due date and balance. The due date and value addition printed on the authorisation override the general parameter. An EPCG authorisation also has a first-block date at the end of year four, with a warning before it. | `S-EXP-027` `S-EXP-051` `S-EXP-052` |
| SEC-EXP-R-038 | An advance authorisation must show achieved value addition and warn below the parameter (15% unless the product is listed otherwise). [India] | `S-EXP-028` |
| SEC-EXP-R-039 | The system must warn before RoDTEP or another scheme parameter expires. | `S-EXP-024` |

### Special supplies

| Id | Requirement | Basis |
|---|---|---|
| SEC-EXP-R-040 | A concessional merchant supply must carry the notification declaration and start a 90-day clock; missing proof at expiry must raise a differential-tax task. [India] | `S-EXP-010` |
| SEC-EXP-R-041 | Deemed-export invoices must charge tax, go to the deemed-export table and record who will claim the refund. [India] | `11-041` `S-EXP-008` |
| SEC-EXP-R-042 | Treating an SEZ supply as zero-rated with no authorised-operation evidence on record is a check at level warn; an exception asks for the evidence. [India] [decision SWEEP-SEC1-21] | `01-390` |
| SEC-EXP-R-043 | Commission to an overseas agent must be assessed for reverse charge by service date, using the place-of-supply rule in force then. [India] | `S-EXP-033` `11-028` |

### Finance and insurance

| Id | Requirement | Basis |
|---|---|---|
| SEC-EXP-R-044 | Each packing or post-shipment drawal must link to orders or shipments and be liquidated from linked proceeds. | Design decision: banks monitor end use. |
| SEC-EXP-R-045 | Subvention must accrue only on eligible tariff lines and MSME status, capped by the yearly parameter across the IEC. [India] | `S-EXP-035` `S-EXP-036` |
| SEC-EXP-R-046 | ECGC buyer limits and declaration dates must be tracked and a sale above limit must warn. | `S-EXP-037` |

### Controls and agent skills

| Id | Requirement | Basis |
|---|---|---|
| SEC-EXP-R-047 | IEC confirmation must appear on the compliance calendar from 1 April with a due date of 30 June. [India] | `S-EXP-031` |
| SEC-EXP-R-048 | Imports from the bank, customs or e-BRC files must be idempotent. An unmatched line does not post by itself: it is kept with an exception until it is matched or a user posts it to the unassigned postings account. [decision SWEEP-SEC1-22] | Design decision: same rules as external feeds. |
| SEC-EXP-R-049 | An agent may draft refund claims and explain mismatches but must not file, extend a LUT or write off a receivable. | Design decision: these carry legal responsibility. |
| SEC-EXP-R-050 | For an e-invoice-covered entity, a self-invoice for import of services (such as overseas agent commission) dated on or after the parameter effective date must be queued for an invoice reference number. [India] | `S-EXP-048` |
| SEC-EXP-R-051 | Each inward remittance must carry the bank's remittance reference and be allocated to shipping bills. The system must list shipping bills that the books show as realised but the bank's file still shows open in EDPMS, and those open on both, with age, and draft from that list the request to the AD bank to tag remittances to shipping bills. The EDPMS status shown is only what the bank's file or advice says; the system never works it out (firm point: an outside system's answer is not invented). [India] | `S-EXP-030`, `S-EXP-016`; Design decision informed by `D-EXP-002` and `D-EXP-004`. Check the actual bank reason |
| SEC-EXP-R-052 | Drawback and IGST refund credits that reach the bank as one sum for several shipping bills must be matched to shipping bills from the customs scroll or the exporter's own list, clearing each bill's receivable once. An unmatched part stays on an exception, and a shipping bill with no credit after a number of days the entity sets is listed with its last recorded customs status. [India] | `S-EXP-005`, `S-EXP-026`; Design decision: auditor judgement, not researched; credits arrive without the shipping bill named |

## Edge cases and scenarios

| No. | Situation | Treatment |
|---|---|---|
| 1 | Buyer pays USD 9,500 against USD 10,000 (value ₹8,50,000) after a quality claim, rate unchanged | AD bank allows reduction on declaration `S-EXP-017`. Dr Bank ₹8,07,500, Dr Sales allowance ₹42,500, Cr receivable ₹8,50,000. Review refund and incentive repayment on the short part `S-EXP-004` `S-EXP-026`. |
| 2 | Goods return after export | Credit note with original references; record re-import on a bill of entry; list the benefits taken on that shipping bill for repayment. The duty relief and its time limit come from the exemption entry in force, which the customs broker confirms before duty is computed. |
| 3 | Shipment not sailed within three months under LUT | Pay tax and interest within fifteen days unless the Commissioner allows more time `S-EXP-002` `S-EXP-056`; record the order and its new date. Dr IGST paid recoverable, Dr Interest, Cr Bank. |
| 4 | Invoice number on shipping bill differs from GSTR-1 | Warn of a possible hold. Verify the error and prepare a linked correction. Keep the latest actual customs response. No journal. |
| 5 | Courier parcel of ₹15 lakh | Accept; no courier value cap `S-EXP-032`. Refund and incentive follow the declaration type. |
| 6 | Shipped on 28 March, on-board dated 3 April | Recognition follows the Incoterm event and evidence; realisation and refund clocks use the export date. |
| 7 | Advance received, order cancelled and advance cannot be refunded | AD bank may close the advance entry on reasons. Dr Advance, Cr Other income, at level ask for a reason; approval is an option the entity may set [decision SWEEP-SEC1-8] |
| 8 | Buyer's group company pays | Post the receipt. Allocating it to the invoice with no AD permission recorded for third-party receipt `S-EXP-019` is a check at level warn [decision SWEEP-SEC1-23] |
| 9 | Export receivable set off against an import bill | Dr Trade payable, Cr Overseas receivable at booked rates, difference to exchange gain or loss, with AD reference `S-EXP-018`. |
| 10 | Let export order dated 31 December 2026, and another dated 1 January 2027 on a shipping bill filed in December | RoDTEP and RoSCTL accrue by themselves on the first only, unless an extension is loaded `S-EXP-024` `S-EXP-049` `S-LGS-049`; the second raises an exception, and a hand entry needs a reason [decision SWEEP-SEC1-14] |
| 11 | Buyer insolvent, ECGC claim accepted for part | Dr Bank for the claim, Dr Bad debt for the rest, Cr receivable. Check drawback recovery exception `S-EXP-026`. |
| 12 | Proceeds received after refund was repaid | Claim again within three months of realisation, where realisation was within the period the RBI permitted `S-EXP-045`. The rule names no form, so the task holds the evidence and the letter to the officer `S-EXP-055`: Dr Refund receivable, Cr Refund repaid recoverable. |
| 13 | Merchant exporter misses 90 days | The supplier's concessional rate fails `S-EXP-010`; supplier raises a debit note for differential tax, buyer books it. |
| 14 | Forward cancelled because the shipment slips | Gain or loss on cancellation to profit or loss at once `S-EXP-040`. |
| 15 | Domestic sale and export of the same batch | Allocate stock by shipment; only the exported quantity counts toward obligation and incentives. |
| 16 | Sale to an SEZ unit for use outside authorised operations | The pack proposes tax, not zero-rating (`01-390`); a user who zero-rates is warned of the consequence [decision SWEEP-SEC1-21] |

## Not verified and open questions

- No notification carrying RoDTEP or RoSCTL past 31 December 2026 was found on 28 December 2026, and current drawback and RoDTEP rates by tariff item must be loaded from the official schedules (needs live access).
- Whether the old realisation period continues for goods shipped before 1 October 2026 is an inference from the saving words, so the bank should confirm it (needs adviser).
- The live EDPMS and caution-list status of an exporter is known only to the bank, and the pack shows only what the bank reports (needs live access).
- The export credit tenor and interest terms after 30 June 2026, and the status of the RELIEF scheme, were not found in an official text, so the bank sanction supplies them (needs live access).
- The current customs exemption entry, time limit and benefit repayment for returned export goods depend on the case (needs adviser).
- Whether commission to a particular non-resident agent is taxable in India turns on the agency agreement and where the work is done (needs adviser).
- The refund route for tax paid under rule 96A after a late export or late receipt is not written in the rule (needs adviser).

## Verification

Checked on 27 December 2026: 42 statutory claims re-opened; 39 confirmed, 3 corrected, 0 unconfirmed. Six claims added (`S-EXP-045` to `S-EXP-050`).

- `S-EXP-004`: no refund recovery to the extent the RBI or the AD bank has written off realisation.
- `S-EXP-006`: the Rule 96(10) omission now reaches back to 23 October 2017 for pending proceedings, not 8 October 2024.
- `S-EXP-018`: set-off is allowed only within the realisation period or its extension.

Reviewed on 28 December 2026: open questions closed where a source settled them, and seven claims added (`S-EXP-051` to `S-EXP-057`). The merchant exporter and deemed export notifications (40/2017, 41/2017 and 48/2017) and Notification 01/2023 were read through a handbook or a guide, not in their primary text. The freight rates of 5% and 18% rest on secondary reading. The postal claim rests on a consultant note.

## Sources

Primary

- [DGFT Handbook of Procedures 2023, Chapter 5 (EPCG)](https://content.dgft.gov.in/Website/HBP_07_2026_Chapter_05.pdf)
- [Foreign Trade Policy 2023, Chapter 5 (revised)](https://content.dgft.gov.in/Website/Chapter_5_Revised_FTP_v1.2.2.pdf)
- [CBIC Circular on RoDTEP and RoSCTL dates](https://taxinformation.cbic.gov.in/api/cbic-circular-msts/download/1003368/ENG)
- [CGST Rules, 2017 (CBIC consolidated, to 1 June 2021)](https://cbic-gst.gov.in/pdf/01062021-CGST-Rules-2017-Part-A-Rules.pdf)
- [FEMA (Export and Import of Goods and Services) Regulations, 2026 (copy of RBI notification FEMA 23(R)/2026-RB)](https://www.caalley.com/fema26/NRAR23R16012026C1272B8B66944ED5A53741840B973363.pdf)
- [FEMA 23(R) (Amendment) Regulations, 2026, 22 September 2026](https://m.rbi.org.in/Scripts/BS_FemaNotifications.aspx?Id=13714)
- [A.P. (DIR Series) Directions on export and import of goods and services, January 2026 (copy)](https://www.trade.gov.tw/App_Ashx/File.ashx?FileID=FAFE228991DB6AE7)
- [DGFT Notification 41/2026-27, 30 September 2026](https://apeda.gov.in/sites/default/files/dgft_notifications/41_Notification_2026_27.pdf)
- [DGFT Handbook of Procedures 2023, Chapter 4](https://content.dgft.gov.in/Website/HBP_07_2026_Chapter_04.pdf)
- [Foreign Trade Policy 2023, Chapter 4 (revised 2026)](https://content.dgft.gov.in/Website/Chapter_4_Revised_FTP_2026.pdf)
- [DGFT Handbook of Procedures 2023, Chapter 2](https://content.dgft.gov.in/Website/HBP_07_2026_Chapter_02.pdf)
- [DGFT Trade Notice on interest subvention, 2 January 2026](https://content.dgft.gov.in/Website/dgftprod/fcb26df9-f496-4c26-a4b5-0aaa924d1f39/Trade%20Notice-Interest%20Subvention-signed.pdf)
- [ICAI AS 11 (revised 2018)](https://resource.cdn.icai.org/69239asb55316-as11.pdf)
- [ICAI AS 9 Revenue Recognition](https://resource.cdn.icai.org/251as9new.pdf)
- [CGST Act, 2017 (CBIC consolidated, to 30 September 2020)](https://cbic-gst.gov.in/pdf/CGST-Act-Updated-30092020.pdf)

Product and institution documentation

- [ECGC digital brochure, 2026](https://main.ecgc.in/english/wp-content/uploads/2026/07/ECGC_Digital_Brochure-V5.html)

Secondary

- [Dhruva Advisors on the 57th GST Council notifications](https://www.dhruvaadvisors.com/wp-content/uploads/2026/11/57th-GST-Council-Meeting.pdf)
- [GSTSafar on CBIC Circular 264/10/2026-GST](https://gstsafar.com/circular-no-264-10-2026/)
- [Devdiscourse on the RoSCTL extension](https://www.devdiscourse.com/article/headlines/3984745-ministry-of-textiles-extends-rosctl-scheme-till-31-december-2026)
- [ICAI Handbook on Refunds under GST, January 2026](https://d23z1tp9il9etb.cloudfront.net/download/pdf26/Handbook%20on%20Refunds%20under%20GST%20-%20January%20(3rd)%202026%20Edition.pdf)
- [TaxGuru guide to Notifications 40/2017 and 41/2017](https://taxguru.in/goods-and-service-tax/sell-merchant-exporter-gst-guide-notif-40-2017-41-2017.html)
- [TaxGuru, 8 October 2026](https://taxguru.in/dgft/rodtep-rosctl-extended-december-2026-scrip-benefits.html)
- [Drawback Rules, 2017, rule 18 (Indian Kanoon copy)](https://indiankanoon.org/doc/80897166/)
- [CustomsAI EPCG guide, 2026](https://customsai.in/customs/epcg-scheme-guide)
- [Taxscan, 28 May 2026](https://www.taxscan.in/top-stories/reminder-for-importers-exporters-dgft-mandates-annual-iec-updation-to-avoid-deactivation-1446526)
- [TaxGuru, 31 March 2026](https://taxguru.in/custom-duty/cbic-removed-rs-10-lakh-cap-courier-exports.html)
- [Grant Thornton Bharat, 4 April 2026](https://www.grantthornton.in/insights/articles/gst-on-intermediary-services/)
- [ETV Bharat, 31 March 2026](https://www.etvbharat.com/en/business/rbi-extends-export-credit-relief-till-june-30-amid-west-asia-crisis-enn26033105825)
