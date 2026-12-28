---
title: "Textile and garment trade"
description: "Sector pack for fabric, saree and dress-material wholesalers, garment traders and brands, textile brokers and agents, and dyeing, printing and embroidery job workers."
sidebar:
  order: 24
---

[pack] SEC-TEX requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. See [operation owners](#what-the-pack-contains) for [module: trade], [module: inventory], [module: manufacturing]. Apply the [layer map](/product/layer-map/) across channels.

This page specifies the textile and garment trade sector pack. See the [build-ready deep dive](/sectors/deep-dives/textile-and-garment-trade/). The pack configures the shared finance core and optional modules. The law is stated as on 27 December 2026. Statutory numbers are rule-pack parameters; current values are shown with their claim ids.

Terms used on this page:

| Term | Meaning |
|---|---|
| Than, taka | A continuous length of woven fabric as it comes off the loom or process |
| Bale | A packed bundle of thans or pieces, usually moved as one parcel |
| Lot | A quantity bought or processed together, kept apart for shade, quality and cost |
| Grey fabric | Woven or knitted fabric before bleaching, dyeing or printing |
| Mill or process house | A job worker that dyes, prints or finishes fabric |
| Adatiya | A commission agent who buys or sells for a trader, often for an outstation buyer |
| Dalal | A broker who brings buyer and seller together for brokerage |
| LR or bilty | The transporter's lorry receipt |
| Takada | Follow-up for payment |
| Chukti | Settlement of a party's bills |
| SOR | Sale or return: goods the buyer may send back if unsold |
| Made-ups | Stitched textile articles other than apparel, such as bed linen |

## Who this covers

Sizes, staffing and visit frequency are common practice, not sourced. They are design assumptions.

| Sub-type | Structure | Who keeps the books | Accountant visits | What is different |
|---|---|---|---|---|
| Fabric, saree or dress-material wholesaler | One or two shops and a godown in a cloth market; often several family firms | Munim or in-house clerk | Weekly to monthly | Bales, long credit, brokers, returns, outstation buyers |
| Grey or finished fabric trader who gets processing done | Office and godown; goods lie at mills | In-house accountant | Monthly | Job work challans, shrinkage, lot cost |
| Garment trader or distributor | Godown, salesmen, retail customers | Accountant | Monthly | Size and colour matrix, value slabs, schemes |
| Garment brand | Own stores, franchise stores, large retailers, marketplaces | In-house team | Daily | SOR, season closing, price tags |
| Adatiya, dalal or agency | Small office | Owner or part-time accountant | Monthly to quarterly | Commission income; may or may not invoice goods |
| Processing job worker: dyeing, printing, embroidery | Unit or process house; many principals | Accountant | Monthly | Other people's goods, service invoices, loss norms |

A retail cloth or garment shop also needs the [retail pack](/sectors/retail-counter-and-chains/). A unit that stitches its own garments also needs the [manufacturing pack](/sectors/manufacturing-and-job-work/).

## How money moves

~~~mermaid
flowchart TD
  A["Order from buyer or through broker"] --> B["Buy grey or finished fabric"]
  B --> C["Send to mill on job work challan"]
  C --> D["Receive finished lot with shortage"]
  D --> E["Pack bales, invoice, hand to transporter"]
  B --> E
  E --> F["Goods on approval or SOR"]
  F --> G["Invoice accepted pieces, take back the rest"]
  E --> H["Collect over weeks or months"]
  G --> H
  H --> I["Cash discount, interest, deductions, returns"]
  I --> J["Month end: brokerage, ageing, GST, MSME check"]
  J --> A
~~~

| Finance event | Source document | How often | Who |
|---|---|---|---|
| Purchase of grey or finished goods | Supplier invoice, LR, e-way bill | Daily | Godown and accountant |
| Issue to process house | Delivery challan | Daily | Godown |
| Receipt from process house | Mill challan and job work bill | Daily to weekly | Godown and accountant |
| Sale and dispatch | Tax invoice, packing slip, LR, e-way bill | Daily | Billing clerk |
| Goods on approval or SOR | Delivery challan; invoice on acceptance | As needed | Salesman and billing clerk |
| Collection | Cheque, bank transfer, UPI, cash | Daily | Munim or accountant |
| Cash discount, interest, quality deduction | Party's settlement note; credit or debit note | At settlement | Owner approves |
| Goods return | Buyer's return challan or return invoice; credit note | Weekly, heavier after season | Godown and accountant |
| Brokerage and adat | Broker statement | Monthly to half-yearly | Accountant |
| Supplier payment and MSME check | Payment voucher, ageing | Weekly | Owner and accountant |

## Masters and documents

### Extra master fields

| Master | Fields the pack adds |
|---|---|
| Item | Fibre and construction (cotton, silk, man-made; woven or knitted); form (yarn, fabric, apparel, made-up); HSN; quality name; design number; colour; size set; pieces per set; cut length; unit (metre, piece, kilogram, set); loose or pre-labelled garment |
| Lot and bale | Lot number, bale number, than or piece lengths, grade, supplier lot, process route, landed and process cost |
| Customer | Station and transport; broker; credit days; cash discount table by days; interest rate after due date; SOR terms; GSTIN and ship-to addresses |
| Supplier and job worker | Udyam number, class (micro, small, medium) and activity (manufacturer, service or trader); written credit days; GST registration; e-way exemption area |
| Broker and agent | Role (broker, adatiya invoicing in own name, adatiya invoicing in principal's name, del credere); commission basis; when earned (billing or collection); PAN |
| Process | Operation, rate per metre, piece or kilogram, allowed shrinkage or loss percentage by quality |

Stock keeping by size, colour and design is a normal feature of apparel products (`15-069`, `15-070`). Garment distribution products also bill by carton, set and theme (`S-TEX-065`). Fabric arrives in lots, bales or takas that are recorded one by one (`S-TEX-063`).

### Documents and print fields

| Document | When | Must print or capture |
|---|---|---|
| Tax invoice | Every taxable sale | Rule 46 particulars (`01-064`); HSN with at least 4 or 6 digits by turnover (`01-029`); ship-to where different; on-invoice discount shown |
| E-invoice | Covered suppliers, business and export supplies | IRN and QR; turnover above the threshold (`S-TEX-052`); 30-day reporting limit for larger taxpayers (`01-103`); from 1 January 2027 also self-invoices under reverse charge from unregistered suppliers and for imported services (`S-TEX-068`) |
| Delivery challan | Job work, approval, other non-sale movement | Serial of up to sixteen characters, three copies, rule 55 particulars (`S-TEX-020`) |
| Job work challan | Principal to processor | Issued by the principal (`S-TEX-019`); lot, quality, quantity, value, process |
| E-way bill | Movement above the threshold or covered by a special rule | `S-TEX-025`, `S-TEX-026`, `S-TEX-027` |
| Packing slip | Each bale | Bale number, pieces, lengths, design and colour; common practice, not sourced |
| Credit and debit note | Returns, rate difference, discount | Link to original invoices; say whether it carries GST or is financial only (`S-TEX-033`) |
| Loose garment label | Garments sold loose for inspection | Name and address of maker or brand owner (with origin if imported), consumer care email and phone, size with cm or m, MRP (`S-TEX-051`) |
| Broker statement | Periodic | Invoice-wise sales, collections, returns, brokerage, tax deducted |

## Accounting treatment

### Chart-of-accounts overlay

The pack uses the Trading and wholesale overlay in [chart of accounts](/core/chart-of-accounts/) and, for processors, the Job work overlay. It adds or enables the following.

| Account | Core group | Note |
|---|---|---|
| Trade receivables, bill-wise and broker-tagged | Receivables | Open items |
| Stock at process houses | Inventories | By job worker and lot; a location, not a sale |
| Stock sent on approval or SOR | Inventories | By customer; stays owned stock |
| Principals' goods held for processing | Memorandum quantity only | Not an asset of the job worker |
| Grey, finished, garments, packing stock | Inventories | By lot |
| Process charges absorbed into lot cost | Inventories, through a clearing account | Cleared when the lot is received |
| Abnormal process loss and shortage | Expenses | Above the loss norm |
| Shortage and quality claims on processors | Other current assets | Aged |
| Brokerage and adat | Expenses | With broker dimension |
| Commission income | Income | Broker or agent books |
| Cash discount allowed and received | Contra income; contra purchases or other income | Policy setting |
| Interest on overdue bills | Other income | Taxable as part of the goods' value |
| Deductions under dispute | Receivables, sub-status | Not written off until approved |
| Sales returns | Income, contra | By reason and season |
| Input credit reversed for non-payment | Other current assets | Reclaimed on payment |
| Reverse charge tax payable | Duties and taxes | Cotton, silk yarn, freight |
| Customer advances | Other current liabilities | Against orders |

### Valuation and revenue timing

- Value stock by lot. Cost of a processed lot is grey cost plus process charges, freight and other conversion cost, less nothing for normal shrinkage: the remaining metres carry the whole cost. One product records waste per lot on receipt and recalculates the lot rate (`S-TEX-064`).
- Unsold and slow season stock is written down to net realisable value through the core inventory rules. See [inventory](/domain-specs/).
- Revenue on goods sent on approval is recognised when the buyer accepts, not when the goods leave. SOR revenue timing depends on the contract; [core] the document service records the terms and the accountant sets the policy. Design decision: GST timing (`S-TEX-022`) and book revenue can differ.
- A job worker recognises only its processing charge. The principal's goods never enter the worker's stock value.

### Dimensions

| Dimension | Used for |
|---|---|
| Lot | Cost, margin, shrinkage |
| Design, colour, size | Sell-through and returns |
| Broker | Brokerage and collection follow-up |
| Station (buyer's town) and transport | Dispatch and recovery |
| Season | Year-on-year and clearance |
| Process house | Pending goods, loss, charges |

### Worked journals

Amounts are illustrations. Rates come from the rule pack.

**1. Wholesale saree sale on credit, intra-State, with 5% on-invoice discount.** 20 sarees at ₹5,000. Sarees are fabric, so the value slab for apparel does not apply (`S-TEX-012`, `S-TEX-002`).

| Account | Debit | Credit |
|---|---|---|
| Trade receivable | ₹99,750 | |
| Sales (net of invoice discount) | | ₹95,000 |
| CGST payable | | ₹2,375 |
| SGST payable | | ₹2,375 |

**2. Brokerage on that sale.** 2% of ₹95,000, broker registered and intra-State, broker's yearly total already above the deduction threshold. Tax is deducted at 2% on the fee excluding GST (`02-025`); GST on the service is 18% (`S-TEX-046`).

| Account | Debit | Credit |
|---|---|---|
| Brokerage | ₹1,900 | |
| Input CGST | ₹171 | |
| Input SGST | ₹171 | |
| Tax deducted at source payable | | ₹38 |
| Broker payable | | ₹2,204 |

The same event in the broker's books:

| Account | Debit | Credit |
|---|---|---|
| Receivable from trader | ₹2,204 | |
| Tax deducted at source receivable | ₹38 | |
| Commission income | | ₹1,900 |
| CGST payable | | ₹171 |
| SGST payable | | ₹171 |

**3. Settlement with 3% cash discount given by financial credit note.** The discount does not touch GST (`S-TEX-033`).

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹96,757.50 | |
| Cash discount allowed | ₹2,992.50 | |
| Trade receivable | | ₹99,750 |

**4. Interest of ₹2,100 received on a late bill, tax inclusive.** Interest is part of the value of the goods and becomes taxable when received (`S-TEX-030`, `S-TEX-031`).

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹2,100 | |
| Interest on overdue bills | | ₹2,000 |
| CGST payable | | ₹50 |
| SGST payable | | ₹50 |

**5. Approval: 10 garments of ₹3,000 sent inter-State, 6 accepted.** In perpetual books, debit stock on approval and credit trading stock at cost (`J164`). There is no revenue or tax at dispatch. On acceptance the invoice is raised at the above-threshold apparel rate (`S-TEX-006`, `S-TEX-023`, `S-TEX-024`). Reverse `J164` at cost for the 4 returned pieces. Charge the 6 sold pieces to cost of sales from stock on approval (`J150`). The table shows only the sales invoice.

| Account | Debit | Credit |
|---|---|---|
| Trade receivable | ₹21,240 | |
| Sales | | ₹18,000 |
| IGST payable | | ₹3,240 |

**6. Process house bill.** 10,000 metres of grey costing ₹4,00,000 were sent on challan. The mill bills ₹12 a metre. Job work on textiles is 5% (`S-TEX-013`); deduction at 2% for a non-individual contractor (`02-038`).

| Account | Debit | Credit |
|---|---|---|
| Process charges clearing | ₹1,20,000 | |
| Input CGST | ₹3,000 | |
| Input SGST | ₹3,000 | |
| Tax deducted at source payable | | ₹2,400 |
| Job worker payable | | ₹1,23,600 |

**7. Receipt of the lot.** 9,500 metres return. The norm allows 400 metres of loss, so 100 metres are abnormal. Total cost ₹5,20,000 over 9,600 expected metres gives ₹54.1667 a metre.

| Account | Debit | Credit |
|---|---|---|
| Finished fabric stock, 9,500 m | ₹5,14,583.33 | |
| Abnormal process loss, 100 m | ₹5,416.67 | |
| Stock at process house | | ₹4,00,000 |
| Process charges clearing | | ₹1,20,000 |

The input credit on the abnormal part is flagged for review against the blocked-credit rule for goods lost (`S-TEX-035`).

**8. Unsold goods returned within the credit note time limit.** Value ₹20,000 plus 5% GST; cost ₹15,000. The buyer has reversed its input credit.

| Account | Debit | Credit |
|---|---|---|
| Sales returns | ₹20,000 | |
| CGST payable | ₹500 | |
| SGST payable | ₹500 | |
| Trade receivable | | ₹21,000 |
| Finished stock | ₹15,000 | |
| Cost of goods sold | | ₹15,000 |

**9. The same return after the time limit, buyer given full credit.** The tax cannot be taken back (`S-TEX-034`).

| Account | Debit | Credit |
|---|---|---|
| Sales returns | ₹20,000 | |
| GST not recoverable on late return | ₹1,000 | |
| Trade receivable | | ₹21,000 |

Where the pieces come back, stock is received at cost as in journal 8 (Dr Finished stock, Cr Cost of goods sold).

**10. Purchase of grey unpaid for 180 days.** Taxable ₹2,00,000, GST ₹10,000 (`S-TEX-029`, `01-225`). Interest is computed separately.

| Account | Debit | Credit |
|---|---|---|
| Input credit reversed, reclaimable | ₹10,000 | |
| Input tax credit ledger | | ₹10,000 |

**11. Silk yarn bought from its manufacturer under reverse charge.** Value ₹1,00,000, 5% (`S-TEX-037`), intra-State.

| Account | Debit | Credit |
|---|---|---|
| Yarn stock | ₹1,00,000 | |
| Pending CGST (reverse charge) | ₹2,500 | |
| Pending SGST (reverse charge) | ₹2,500 | |
| Supplier payable | | ₹1,00,000 |
| Reverse charge CGST payable | | ₹2,500 |
| Reverse charge SGST payable | | ₹2,500 |

Follow the [posting catalogue](/core/posting-rule-catalogue/) for payment (`J051`, `J042`) and move the pending credit to eligible input only when paid and eligible (`J043`).

**12. Advance against an order.** No GST on an advance for goods for a regular taxpayer covered by `01-043`.

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹50,000 | |
| Customer advance | | ₹50,000 |

## GST

### Classification and rates

| Goods or service | Current value | Parameter | Basis |
|---|---|---|---|
| Cotton yarn other than khadi; man-made yarns | 5% | gst.rate by HSN and date | `S-TEX-001`, `S-TEX-003` |
| Woven fabrics of cotton, silk, wool, man-made | 5%, any value | gst.rate | `S-TEX-002` |
| Sarees, embroidered or not | Rate of the fabric | gst.rate | `S-TEX-012` |
| Fabric cut and packed as dress material | Fabric, 5% | gst.rate | `S-TEX-010` |
| Apparel, up to the per-piece value | 5% up to ₹2,500 | gst.apparel.value_slab | `S-TEX-004`, `S-TEX-005` |
| Apparel above it | 18% | gst.apparel.value_slab | `S-TEX-006` |
| Other made-ups and sets | 5% up to ₹2,500 a piece, else 18% | gst.madeup.value_slab | `S-TEX-007` |
| Khadi yarn; khadi fabric through KVIC outlets; Gandhi topi | Nil | gst.rate | `S-TEX-009` |
| Job work on textiles of chapters 50 to 63 | 5% | gst.jobwork.textile_rate | `S-TEX-013` |
| Job work with no specific rate | 18% | gst.jobwork.residual_rate | `S-TEX-014` |
| Processing goods of an unregistered owner | 18% | gst.jobwork.residual_rate | `S-TEX-069`, `S-LGS-033` |
| Broker or commission agent in wholesale goods | 18% | gst.rate by service code | `S-TEX-046`; the November 2026 rate changes leave it alone, `S-LGS-021` |

The revised goods rates apply from 22 September 2025 (`S-TEX-008`). The value slab is tested per piece on each line, after any discount recorded on the invoice (`S-TEX-070`), so one invoice can carry both rates. No official text says how to split one price for a set of different garments; the pack asks for piece prices and warns without them. An older state FAQ treated dress sets as apparel-like articles under heading 6307 (`S-TEX-011`); a later central circular treats cut fabric as fabric (`S-TEX-010`). The pack follows the circular for cut fabric and asks for a reviewed classification for stitched or made-up sets. Billing does not wait for the review. [decision SWEEP-SEC3-39]

### Composition, registration and exemptions

- A trader may elect composition only within the turnover ceiling, ₹1.5 crore in most States (`01-012`). Composition bars inter-State outward supply, tax collection and input credit (`01-015`). Most wholesalers with outstation buyers therefore cannot use it. A processor supplying services has a separate scheme at 6% up to ₹50 lakh turnover, also without inter-State supply (`S-LGS-103`).
- An agent who supplies on behalf of another taxable person must register whatever its turnover (`S-TEX-045`). A broker who only negotiates supplies its own service.

### Reverse charge

| Inward supply | Condition | Basis |
|---|---|---|
| Silk yarn | From a person who makes it from raw silk or cocoons, to a registered person | `S-TEX-037` |
| Raw cotton | From an agriculturist to a registered person | `S-TEX-038`, `S-LGS-097` |
| Road freight | Goods transport agency that has not opted to pay the tax itself | `S-TEX-039`, `S-TEX-040` |

### Input credit

- Pay suppliers within 180 days of invoice or reverse the credit with interest; re-take it on payment (`S-TEX-029`, `01-225`). Long cloth-market credit makes this a routine event.
- Free samples, gifts, and goods lost, destroyed or written off carry no credit (`S-TEX-035`).
- A financial credit note from a supplier does not require the buyer to reverse credit (`S-TEX-033`, `01-341`).

### Inverted duty and refund

Inverted duty means the tax rate on inputs is higher than on outputs. Accumulated credit can then be refunded (`S-TEX-041`), under the formula of rule 89(5) (`01-305`), with a provisional 90% for eligible claims (`01-302`). A rate change over time on the same goods gives no refund (`S-TEX-042`). The old bar on listed fabrics was lifted for supplies from 1 August 2018. No later bar on cloth or garments in general was found, so a claim is allowed by default and the item is tested against the dated list of barred goods, with a check at level warn. From 1 November 2026 the formula also counts credit on input services availed on or after that date, and capital goods credit follows from 1 April 2027 (`01-305`, `01-316`). After the man-made chain moved to 5%, [core] the tax engine must not assume inversion: it computes it from actual inward and outward rates.

### Documents, place of supply and movement

- Goods on approval must be invoiced at acceptance or six months from removal, whichever is earlier (`S-TEX-022`). They move on a challan with an e-way bill where applicable (`S-TEX-023`). A salesman who carries goods into another State and sells there makes an inter-State supply (`S-TEX-024`).
- The e-way threshold is ₹50,000 as a general rule (`S-TEX-025`), but inter-State job work movement needs a bill at any value (`S-TEX-026`, `01-112`). States vary the intra-State rule: Gujarat exempts intra-State job work movement of hank, yarn, fabric and garments (`S-TEX-028`); West Bengal applies ₹50,000 from 1 June 2026, with job work exemptions (`01-285`). A bill is valid one day for each 200 km or part (`S-LGS-100`).
- An e-way bill cannot be raised on a base document older than 180 days (`01-125`). This matters when approval or job work challans are old.
- Bill-to and ship-to differ often, for instance when a mill sends finished goods straight to the buyer. A principal may supply from the job worker's premises only if it has declared them as its own additional place of business or a statutory exception applies; the system checks the registration at level warn, and the user may go on [decision SWEEP-SEC3-30]. The statutory exceptions include a registered job worker (`S-TEX-067`).

### Job work

Job work is work on goods of another registered person (`S-TEX-015`). Inputs must return or be supplied within one year and capital goods within three, unless the Commissioner extends the period by up to one and two more years (`S-TEX-016`), else they are treated as supplied on the day they left (`S-TEX-017`). The principal keeps the accounts (`S-TEX-018`) and reports challans in ITC-04, half-yearly above ₹5 crore turnover and yearly otherwise (`01-193`, `01-194`).

### Agents

| Arrangement | GST effect | Basis |
|---|---|---|
| Broker brings the parties; principal invoices | Only the brokerage is the broker's supply | `S-TEX-044`, `S-TEX-046` |
| Agent invoices buyers in its own name | Principal to agent movement is itself a supply | `S-TEX-043`, `S-TEX-044` |
| Agent invoices in the principal's name | Not a supply between principal and agent | `S-TEX-044` |

### Discounts, returns and returns filing

- Discount shown on the invoice reduces value. A later discount reduces value only with a GST credit note and the buyer's reversal of credit (`S-TEX-032`) (`S-LGS-001`). The rule applies from 1 November 2026 (`S-LGS-004`) and has no transition rule, so an older supply with no prior agreement raises a check at level warn. Otherwise issue a financial credit note (`S-TEX-033`).
- GST credit notes must be declared by 30 November after the financial year, or the annual return if earlier (`S-TEX-034`, `01-070`).
- GSTR-1 carries the HSN summary split between business and consumer sales (`01-031`) and the table of documents issued (`01-258`). Challans for job work and approval are counted there by series by default; no value is reported in that table. Credit notes reduce outward tax; reverse charge and credit reversals go to GSTR-3B.
- A transfer between two registrations of the same business is a supply even without money (`S-TEX-066`).

## Income tax and other levies

| Event | Rule today | Basis |
|---|---|---|
| Brokerage and commission paid | Section 393 (old 194H): 2% above ₹20,000 a year | `02-025`, `02-010` |
| Job work charges paid | Section 393 (old 194C): 1% to individual or HUF, 2% to others; above ₹30,000 a bill or ₹1,00,000 a year | `02-038`, `02-010` |
| Goods made with the supplier's own material | Not "work" for deduction | `S-TEX-050` |
| Purchases of goods by a large buyer | 0.1% above ₹50 lakh per seller where buyer's prior turnover exceeds ₹10 crore (old 194Q) | `02-043` |
| Sale of goods | The former general collection at source, 206C(1H), has ceased | `02-263` |
| Trade gifts and benefits to dealers | Section 393 (old 194R): 10% above ₹20,000 | `02-045`, `02-016` |
| Presumptive taxation | Section 58: resident individual, HUF or non-LLP firm up to ₹2 crore, or ₹3 crore with little cash; agency and commission business excluded | `02-126` |
| Tax audit | Section 63: business above ₹1 crore, or ₹10 crore where cash is within 5% | `02-130` |
| Cash received | Section 186: ₹2 lakh or more barred by person and day, transaction or occasion | `02-137` |
| Cash paid | Section 36(4): above ₹10,000 to a person in a day is disallowed | `02-139` |
| Late payment to micro or small supplier | Section 37(2)(g) (old 43B(h)): deduction only in the year of actual payment; the return-date relief does not apply | `02-219`, `02-218`, `S-LIT-015` |

Parameters: tds.rate and tds.threshold by section and payee type; cash.receipt_limit; cash.payment_limit.

### The 45-day rule in the cloth market

- A buyer must pay a micro or small supplier by the written agreed date, at most 45 days from acceptance; without agreement, before the appointed day (`02-214`). Late payment carries compound interest at three times the bank rate (`02-215`), and audited buyers disclose it (`02-216`).
- Retail and wholesale traders may register on Udyam, but their benefits are limited to priority sector lending (`S-TEX-047`). Whether that takes a trader's bill outside the income-tax disallowance is unsettled law: no court or tax department text decides it. The pack's default leaves out a supplier registered only for trade, with a check at level warn, and the entity may include it. A weaver's, processor's or embroiderer's bill is covered by default, and so is a supplier with any manufacturing or service activity on its registration.
- The 2026 amendment to the MSME Act, largely in force from 15 October 2026 (`S-TEX-049`), with section 12 from 15 December 2026 and sections 8 to 10 not yet in force (`S-LIT-038`), adds compulsory TReDS settlement for central public sector enterprises, not for private traders (`S-TEX-048`).
- Credit of up to 180 days was customary (`S-TEX-053`, `S-TEX-054`). Reported responses to the tax rule include deferred orders (`S-TEX-055`), halted grey purchases near year end (`S-TEX-056`) and shorter written terms (`S-TEX-057`).

No sector-specific central levy on textile trading was identified. State professional tax and local licences follow the core payroll and compliance packs.

## Licences, registers and regulators

| Register or licence | What the software keeps | Basis |
|---|---|---|
| Job work account | Challan-wise sent, received, loss, pending and age, per job worker | `S-TEX-018`, `S-TEX-019` |
| Approval and SOR register | Challan, party, pieces, accepted, returned, pending, six-month date | `S-TEX-022` |
| Delivery challan series | Unbroken serial, cancellations | `S-TEX-020` |
| Lot and bale register | Traceability from purchase to sale | Design decision: needed for shade complaints and returns |
| Udyam register of suppliers | Number, class, activity, verification date | `S-TEX-047`, `02-212` |
| Agent details | Identity and tax numbers of brokers and agents, as a trade body asks in Surat | `S-TEX-059` |
| Label data | For loose garments | `S-TEX-051` |

Stock records, retention periods and audit requirements follow the core compliance pack.

## Branches, chains and franchises

The forms below are common practice, not sourced, except where a claim is cited. See [multi-entity patterns](/multi-entity/patterns/).

| Arrangement | Money and tax treatment |
|---|---|
| Godown or branch in another State | Separate registration; transfers are taxable supplies between distinct persons (`S-TEX-066`) |
| Several family firms in one market | Separate books and registrations; inter-firm sales invoiced and reconciled; no netting without a journal in each |
| Franchise store buying outright | Ordinary sale; schemes and returns by contract |
| Franchise store on SOR | Challan to the store; invoice on the store's sale report or at the six-month limit (`S-TEX-022`), if the contract is sale on approval |
| Agent-run store invoicing in the brand's name | Brand's sale; agent earns commission (`S-TEX-044`) |
| Agent-run store invoicing in its own name | Transfer to the agent is a supply (`S-TEX-043`) |
| Large-format retailer | Sale or SOR with deductions for discounts, damage and display; reconcile each deduction to a claim (`08-083`, `08-085`) |

## Reports owners and accountants expect

| Report | Question it answers | How often |
|---|---|---|
| Bill-wise outstanding by party, broker and station | Whom to chase and through whom | Daily |
| Interest and cash discount working | What is due if paid today | On demand |
| Goods at process houses | What is pending, how old, how much loss | Weekly |
| Process loss by mill and quality | Which mill exceeds the norm | Monthly |
| Approval and SOR pending | What must be invoiced or returned | Weekly |
| 180-day payable watch | Which credit will reverse | Weekly |
| MSME dues by due date | What becomes disallowed and accrues interest | Weekly; year end |
| Lot, design and colour margin | What sells and what is stuck | Monthly |
| Returns by reason, party and season | Where profit leaks | Monthly |
| Broker performance and brokerage payable | What each broker brings and costs | Monthly |
| Tax deducted and reverse charge | What to deposit and declare | Monthly |
| GSTR-2B reconciliation | Which purchase credit is missing | Monthly |

One cloth wholesale product already offers interest, takada and chukti handling (`S-TEX-060`), bale and lorry receipt handling (`S-TEX-061`) and broker-wise outstanding (`S-TEX-062`).

## Pain points and tools in use today

Context only; not a product comparison.

- Long credit and arbitrary deductions at settlement: a Surat association resolved to cap credit at 60 days and refuse such deductions (`S-TEX-058`).
- A Surat federation seeks agent details (`S-TEX-059`). Its reported complaints include overdue bills and late returns (`D-TEX-002`).
- The 45-day rule disturbed order patterns (`S-TEX-055`, `S-TEX-056`).
- Trade products seen: Vastralaya NG (`S-TEX-060`), Logic ERP for mill and garment distribution (`S-TEX-064`, `S-TEX-065`).

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| Lot, bale, than, design, colour, size | [module: inventory] · sector configuration | Field definitions | Day one |
| Value-slab and fabric classification rules | [core] · India statutory pack, sector configuration | Rule-pack parameter | Day one |
| Bill-wise dues, broker tag, cash discount and interest | [core] · sector configuration | Account bindings, field definitions, report | Day one |
| Job work challans, loss norms, lot costing | [module: inventory] [module: manufacturing] · sector configuration | Document template, register, account bindings | Day one |
| Approval and SOR tracking | [module: trade] [module: inventory] · sector configuration | Register, document template | Day one |
| Sales returns by season | [module: trade] · sector configuration | Account bindings, report | Day one |
| MSME and 180-day watch | [core] · India statutory pack, sector configuration | Report, rule-pack parameter | Day one |
| Brokerage accrual and statements | [core] [module: trade] · sector configuration | Pack terms and report | Next |
| Accounts overlay | [core] · sector configuration | Chart overlay | Day one |
| E-way and e-invoice | [core] · India statutory pack | File map | Day one |
| Transporter lorry receipt tracking | [core] [module: trade] · sector configuration | Register | Next |
| Collection follow-up and reconciliation agent | [core] · sector configuration | Job template | Next |
| Franchise and large-retailer SOR reconciliation | [module: trade] · sector configuration | Report, file map | Later |
| TReDS connection | [core] · sector configuration | File map | Later |

## Requirements

Checks on this page follow the [flexibility principle](/product/flexibility-principle/). The levels are off, inform, warn, ask for a reason, ask for approval and stop. The product sets none to stop, and the entity may raise any check. Each override is recorded (who, when, what the check said, the reason) and shown on the exception list.

### Classification and pricing

| Id | Requirement | Basis |
|---|---|---|
| SEC-TEX-R-001 | [India] The system must find the GST rate from HSN, form of goods, taxable value per piece and date of supply, never from a number typed into an item. A person may override the computed figure with a reason, as the [tax engine](/core/tax-engine/#stored-once-never-recomputed) allows. [decision SWEEP-SEC3-4] | `S-TEX-002`, `S-TEX-008` |
| SEC-TEX-R-002 | [India] For apparel and made-ups it must test each line's unit value after on-invoice discount against gst.apparel.value_slab or gst.madeup.value_slab; a value equal to the slab takes the lower rate. | `S-TEX-004`, `S-TEX-006`, `S-TEX-007`; Design decision: unit value after discount |
| SEC-TEX-R-003 | [India] It must not apply a value slab to fabric, sarees or cut dress material classified as fabric. | `S-TEX-002`, `S-TEX-010`, `S-TEX-012` |
| SEC-TEX-R-004 | [India] A stitched or multi-piece set should carry a reviewed classification before first sale. An unreviewed set is billed at the rate found from its HSN, marked "classification not reviewed", and an exception asks for the review. [decision SWEEP-SEC3-39] | `S-TEX-011`, `S-TEX-010` |
| SEC-TEX-R-005 | [India] Sales before and after a rate change must use the rate for their own time of supply; stored documents must not be recomputed. | `S-TEX-008` |

### Stock by lot and piece

| Id | Requirement | Basis |
|---|---|---|
| SEC-TEX-R-006 | Items must support design, colour, size set and unit conversions between metre, piece, set and kilogram with a stated factor per quality. | `15-069`; Design decision: mills and buyers use different units |
| SEC-TEX-R-007 | Stock must be traceable by lot and bale, with each than's length, from purchase through process to sale and return. | `S-TEX-063` |
| SEC-TEX-R-008 | A bale invoice must be buildable from the packing slip, and a quantity that differs from the sum of piece lengths to two decimals must be a check at level warn. [decision SWEEP-SEC3-40] | Design decision: prevents short-billing |
| SEC-TEX-R-009 | Matrix entry must allow one line per size and colour combination and print a size-wise summary. | `S-TEX-065` |
| SEC-TEX-R-010 | A return must be matched to the original lot or bale where known; an unmatched return must be received into a separate status at a provisional value, the item's current value at that location, with an exception until it is reviewed. [decision SWEEP-SEC3-41] | `08-083`; Design decision |

### Credit, discount, interest and deductions

| Id | Requirement | Basis |
|---|---|---|
| SEC-TEX-R-011 | Each sale must keep its agreed credit days, cash discount table and interest rate as they stood at billing. | Design decision: later master changes must not alter old bills |
| SEC-TEX-R-012 | A receipt must be applied bill-wise and must show cash discount eligibility and interest due for that date before posting; the user accepts or waives each. A receipt with no choice still posts, books neither discount nor interest, and is listed for a choice. [decision SWEEP-SEC3-42] | `S-TEX-060` |
| SEC-TEX-R-013 | [India] A post-supply discount must default to a financial credit note with no tax effect; issuing a tax credit note without evidence that the buyer reversed credit must be a check at level warn that shows the statutory consequence. [decision SWEEP-SEC3-43] | `S-TEX-032`, `S-TEX-033` |
| SEC-TEX-R-014 | [India] Interest or penalty received for delayed payment must be taxed at the rate of the underlying goods on the date of receipt, computed tax-inclusive when the terms say so. | `S-TEX-030`, `S-TEX-031` |
| SEC-TEX-R-015 | A deduction taken by a buyer must stay as a disputed open item against the bill until accepted or rejected; it must never be netted off silently. | `S-TEX-058`, `08-085` |
| SEC-TEX-R-016 | Credit limit and overdue checks must run when a challan or invoice is raised, at level warn. [decision SWEEP-SEC3-44] | Design decision: controls exposure on long credit |
| SEC-TEX-R-055 | A new customer or agent record must hold who introduced the party (broker or agent), the station, and the result and date of a GSTIN look-up where one was made. The status and registration date come only from the portal and are never made up. A challan or invoice to a party with no introducer, a cancelled or suspended GSTIN, or a registration newer than an entity-set age is a check at level warn, and such parties show on a list with their open exposure until someone reviews them. | `S-TEX-059`; Design decision: outstation buyers who take goods on credit and disappear are a known loss in cloth markets |

### Approval and sale or return

| Id | Requirement | Basis |
|---|---|---|
| SEC-TEX-R-017 | [India] An approval dispatch must create a challan and move stock to a party-wise approval location without posting revenue or tax. | `S-TEX-021`, `S-TEX-023` |
| SEC-TEX-R-018 | [India] Each approval line must carry a last invoice date of removal date plus gst.approval.invoice_months (six on 27 Dec 2026) and warn before it. | `S-TEX-022` |
| SEC-TEX-R-019 | [India] On that date, unreturned pieces must be queued for invoicing; the last invoice date does not move. An invoice dated after it is a check at level warn that shows the statutory consequence. [decision SWEEP-SEC3-45] | `S-TEX-022` |
| SEC-TEX-R-020 | [India] A sale made by a travelling salesman outside the home State must be invoiced with integrated tax and place of supply taken from where the goods are delivered. | `S-TEX-024` |

### Job work: principal

| Id | Requirement | Basis |
|---|---|---|
| SEC-TEX-R-021 | [India] Issue to a processor uses a numbered challan of the principal with lot, quality, quantity, value and HSN. A missing challan or field is a check at level warn: the movement posts, the challan is kept as a draft for completion and an exception lists it. [decision SWEEP-SEC3-27] | `S-TEX-019`, `S-TEX-020` |
| SEC-TEX-R-022 | [India] It must track each challan line's return date against gst.jobwork.return_months, plus any recorded extension order, and, on expiry without return, prepare the deemed supply dated at dispatch for approval. [decision SWEEP-SEC3-29] | `S-TEX-016`, `S-TEX-017` |
| SEC-TEX-R-023 | Each process must carry a loss norm; loss within the norm must be absorbed into lot cost and by default loss above it is posted to abnormal loss with a claim option. The user may reclassify any loss with a reason. [decision SWEEP-SEC3-31] | `S-TEX-064`; Design decision |
| SEC-TEX-R-024 | Lot cost must include grey cost, process bills and freight; a later process bill must adjust stock still held and cost of sales for stock sold. | Design decision: mill bills arrive after receipt |
| SEC-TEX-R-025 | [India] Movement from one process house to another must keep the original dispatch date for the time limit; goods sent straight from a supplier to a processor count from the processor's receipt. | `S-TEX-016`, `05-093` |
| SEC-TEX-R-026 | [India] It must produce ITC-04 data for gst.itc04.period from the challan register. | `01-193`, `01-194` |

### Job work: processor

| Id | Requirement | Basis |
|---|---|---|
| SEC-TEX-R-027 | Principals' goods must be held as quantity only, with no stock value in the processor's books. | `S-TEX-015`, `S-TEX-018` |
| SEC-TEX-R-028 | [India] The processing invoice must use the textile job work rate only where the goods belong to a registered principal; in other cases the invoice is raised at `gst.jobwork.residual_rate` as a provisional rate, marked for rate review, with an exception. [decision SWEEP-SEC3-46] Added on 28 December 2026: the residual rate for an unregistered owner's goods is confirmed at 18%, so the review checks only who owns the goods. | `S-TEX-013`, `S-TEX-015`, `S-TEX-069`, `S-LGS-033` |
| SEC-TEX-R-029 | The processor must bill from returned quantity or issued quantity as the contract says, and show shrinkage on the challan back. | Design decision: trade contracts differ |

### E-way bill and movement

| Id | Requirement | Basis |
|---|---|---|
| SEC-TEX-R-030 | [India] The e-way check must use supplier State, route, movement reason, goods and value: ewb.threshold, job work override and State exemptions. | `S-TEX-025`, `S-TEX-026`, `S-TEX-028` |
| SEC-TEX-R-031 | [India] It must prepare e-way data from challans as well as invoices. | `S-TEX-027`, `S-TEX-023` |
| SEC-TEX-R-032 | [India] The portal does not take an e-way bill on a base document older than ewb.max_document_age (180 days). The system must warn before sending; the document still stands in the books. [decision SWEEP-SEC3-47] | `01-125` |

### Brokers and agents

| Id | Requirement | Basis |
|---|---|---|
| SEC-TEX-R-033 | Each agent must have one declared role that decides whose invoice is raised and whether principal-agent movement is a supply. | `S-TEX-043`, `S-TEX-044` |
| SEC-TEX-R-034 | [India] Setting up an agent who supplies for others without a GSTIN must be a check at level warn that shows the registration duty; the record is saved and listed. [decision SWEEP-SEC3-48] | `S-TEX-045` |
| SEC-TEX-R-035 | Report brokerage by invoice line at billing or collection as agreed, reversing on returns where agreed. Post accruals when enabled under `J225` [decision TRD-4]. | `08-193`, `08-194` |
| SEC-TEX-R-036 | [India] Tax must be deducted on brokerage when the payee's yearly total crosses tds.threshold, excluding separately shown GST from the base. | `02-025`; Design decision: base excludes GST as usual practice, reviewer confirms |

### Returns

| Id | Requirement | Basis |
|---|---|---|
| SEC-TEX-R-037 | [India] A sales return must choose between the seller's credit note and the buyer's return invoice; the two must never both be booked. [decision SWEEP-SEC3-49] | `S-TEX-036`; `S-LGS-071`: the circular on expired medicines says it may also apply to goods returned for other reasons |
| SEC-TEX-R-038 | [India] After the gst.creditnote.cutoff the system must by default issue a financial credit note and show any tax left as a cost. Choosing a tax credit note is a check at level warn that shows the tax cannot be taken back. [decision SWEEP-SEC3-26] | `S-TEX-034` |
| SEC-TEX-R-039 | Returned stock must be graded (fresh, soiled, seconds) before it rejoins saleable stock. Moving or selling it ungraded is a check at level warn. [decision SWEEP-SEC3-50] | Design decision: protects valuation |

### Payables and compliance watch

| Id | Requirement | Basis |
|---|---|---|
| SEC-TEX-R-040 | [India] For each unpaid taxable purchase it must warn before gst.itc.payment_days and prepare reversal of the unpaid share, with re-credit on payment. | `S-TEX-029`, `01-225` |
| SEC-TEX-R-041 | [India] MSME coverage must by default need Udyam class micro or small and a manufacturing or service activity, with the check date stored. A supplier registered only for trade is left out by default with a check at level warn that says the law is unsettled, and the entity may include it for one supplier or for all. | `S-TEX-047`, `02-219` |
| SEC-TEX-R-042 | [India] The due date for a covered bill must be the earlier of the written date and acceptance plus msme.max_payment_days (45); longer terms stay in the master as typed, the date for this rule is still capped, and the difference is flagged. [decision SWEEP-SEC3-51] | `02-214` |
| SEC-TEX-R-043 | [India] At year end it must list covered amounts unpaid beyond the due date, with interest computed separately from principal. | `02-215`, `02-216`, `02-219` |
| SEC-TEX-R-044 | [India] A cash receipt that would reach cash.receipt_limit by person and day, by bill or by occasion must be a check at level warn that shows the statutory bar and its consequence. Cash already received is still recorded. [decision SWEEP-SEC3-5] | `02-137` |
| SEC-TEX-R-045 | [India] Cash payments above cash.payment_limit to one payee in a day must be flagged as disallowable. | `02-139` |
| SEC-TEX-R-046 | [India] Reverse charge must be raised for silk yarn, raw cotton and agency freight from the supplier's type, with the self-invoice where required, queued for an invoice reference number for covered persons once the rule is in force. | `S-TEX-037`, `S-TEX-038`, `S-TEX-039`, `S-TEX-068` |
| SEC-TEX-R-047 | [India] Samples, gifts, lost and written-off goods must prompt a credit reversal computation. | `S-TEX-035` |
| SEC-TEX-R-048 | [India] Inverted duty refund must be computed from actual inward and outward rates, with credit classes included by the date they were availed, and offered where inputs carry the higher rate. Elsewhere the working shows no inversion, and preparing a claim is a check at level warn that shows the statutory consequence. [decision SWEEP-SEC3-52] | `S-TEX-041`, `S-TEX-042`, `01-305`, `01-316` |

### Documents, stores and reports

| Id | Requirement | Basis |
|---|---|---|
| SEC-TEX-R-049 | [India] Invoices must print HSN digits by turnover band and, for covered suppliers, carry IRN and QR before dispatch. Dispatching without them is a check at level warn that shows the consequence; the system never makes up an IRN. [decision SWEEP-SEC3-53] | `01-029`, `S-TEX-052` |
| SEC-TEX-R-050 | [India] Labels for loose garments must carry name and address of maker or brand owner (with origin if imported), consumer care email and phone, size with cm or m, and MRP. | `S-TEX-051` |
| SEC-TEX-R-051 | A store or large-retailer sale report must import without duplicating earlier periods and must drive invoicing of SOR pieces. | `08-081`; Design decision |
| SEC-TEX-R-052 | Outstanding reports must group by party, broker, station and age, and tie to the control account. | `S-TEX-062` |
| SEC-TEX-R-053 | A transporter lorry receipt number and date must attach to each dispatch and print on reminders. | `S-TEX-061` |
| SEC-TEX-R-054 | [India] Transfers between registrations must raise a tax invoice; movement within one registration must not. | `S-TEX-066` |

## Edge cases and scenarios

| No. | Situation | Treatment |
|---|---|---|
| 1 | A kurta priced ₹2,800 is billed with a ₹400 on-invoice discount | Unit value ₹2,400: lower apparel rate (`S-TEX-004`). A discount given later would not change the slab retrospectively |
| 2 | One invoice has shirts at ₹1,800 and ₹3,200 | Two rates on two lines (`S-TEX-005`, `S-TEX-006`) |
| 3 | A ₹9,000 silk saree | Fabric rate, no value slab (`S-TEX-012`) |
| 4 | Goods on approval are still with the buyer when six months end | Invoice dated within the limit (journal as in 5); the limit does not move (`S-TEX-022`). A later invoice date is a check at level warn [decision SWEEP-SEC3-45] |
| 5 | The buyer returns approval pieces after that invoice | It is now a sales return: credit note as in journal 8 |
| 6 | Grey sent to a dyer is not back after one year | Deemed supply dated at dispatch with tax and interest; Dr receivable from job worker or tax expense, Cr output tax, for reviewer approval (`S-TEX-017`) |
| 7 | Mill returns 8% short against a 4% norm | Absorb 4%, post the rest to abnormal loss, raise a claim: Dr claim receivable, Cr abnormal loss, only when the mill accepts |
| 8 | A buyer pays after 150 days and deducts 5% as discount | Keep as disputed; a write-off is a check at level ask for a reason (the entity may require the owner's approval); then Dr cash discount allowed, Cr receivable; no tax change (`S-TEX-033`) [decision SWEEP-SEC3-11] |
| 9 | Unsold stock comes back in the following December | Past the cut-off: financial credit note as journal 9 (`S-TEX-034`), or a reviewed return invoice by the buyer |
| 10 | A composition retailer returns cloth | Return on a bill of supply or our credit note; no input credit on its bill of supply (`S-TEX-036`, `01-015`) |
| 11 | Purchase disputed for quality and unpaid at 180 days | Reverse the unpaid share's credit (journal 10); reclaim on payment (`S-TEX-029`) |
| 12 | A wholesaler with a Udyam number presses for payment in 45 days | Registered only for trade: left out by default, with a check at level warn that the point is unsettled and shows the basis (`S-TEX-047`). If the entity includes the supplier, the 45-day date and the year-end list apply to it |
| 13 | An embroiderer, a micro service enterprise, is paid on day 70 | Covered: interest accrues; if unpaid at year end the deduction moves to the payment year (`02-215`, `02-219`) |
| 14 | A dalal asks to receive ₹2,50,000 in cash from a buyer for one bill | Warn that the law bars the receipt (`02-137`) and offer another mode. Cash already taken is recorded and listed [decision SWEEP-SEC3-5] |
| 15 | Finished fabric goes from the mill straight to the buyer | Sale invoice with ship-from the mill; warn if the mill is neither registered nor declared as the seller's place, unless a notified exception applies [decision SWEEP-SEC3-30] |
| 16 | Salesman's parcel worth ₹35,000 goes to another State for job work | E-way bill required despite the value (`S-TEX-026`) |

## Not verified and open questions

- Whether challans for approval and job work must be counted in the return's table of documents issued was not confirmed from an official page; the default counts them by series. (needs adviser)
- E-way bill limits within a State and textile exemptions, including any change to Gujarat's 2018 notification, are dated State settings, and an unloaded State uses ₹50,000. (State-specific)
- How to split one price for a set of different garments when the slab depends on the price of a piece is not stated; the pack asks for piece prices and warns without them. (needs adviser)
- Whether an item appears in the current list of goods barred from the inverted duty refund must be checked against the dated table before a claim is filed. (needs adviser)
- Whether a supplier registered only as a trader falls within the late payment disallowance is not decided; the default leaves it out with a warning. (unsettled law)
- How a discount credited after 1 November 2026 on an earlier supply is treated has no transition rule; the default follows the rule on the date of the note and warns. (needs adviser)
- Customary dhara (discount by days) and adat percentages have no reliable source and are typed in by each firm. (needs user research)
## Verification

Checked on 27 December 2026: 53 statutory claims re-opened; 51 confirmed, 2 corrected, 0 unconfirmed. One claim added (`S-TEX-068`).

- `S-TEX-016`: the one and three year job work periods can be extended by up to one and two years.
- `S-TEX-051`: loose garment labels need name and address, sizes in cm or m, and the same details on e-commerce listings.
- Also added from the core claims: input services count in inverted duty refunds from 1 November 2026, and West Bengal's e-way threshold is ₹50,000 from 1 June 2026.

On 28 December 2026 the open points were taken up again. The September 2025 and November 2026 service entries, the raw cotton entry, the current e-way bill rule and the commencement order for the MSME amendment were read in official text. The Council's 2026 proposals on blocked credit are in a Bill that Parliament approved on 28 December 2026, to apply from 1 April 2027; assent was not found (`S-LGS-058`), so they are not applied.

## Sources

### Primary

- [Central Goods and Services Tax Act, 2017, as on 1 November 2026](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)
- [CGST Rules, 2017, consolidated to September 2021](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)
- [Notification 9/2025-Central Tax (Rate)](https://d23z1tp9il9etb.cloudfront.net/download/gstlaw/NOTIFICATION%20NO.%209_2025-CENTRAL%20TAX%20(RATE)1759486688.pdf)
- [Notification 10/2025-Central Tax (Rate)](https://cdn.taxo.online/wp-content/uploads/2025/09/NN-10-2025_CT_R.pdf)
- [Notification 15/2025-Central Tax (Rate)](https://bcasonline.org/wp-content/uploads/2025/09/No.15-2025-Central-Tax-Rate.pdf)
- [FAQs on the 56th GST Council](https://gstcouncil.gov.in/sites/default/files/2025-09/faq.pdf)
- [Circular 10/10/2017-GST on goods on approval](https://gstcouncil.gov.in/sites/default/files/2024-06/circularno-10-gst.pdf)
- [Circular 13/13/2017-GST on unstitched suits](https://gstcouncil.gov.in/sites/default/files/2024-06/circularno-13-gst.pdf)
- [Circular 57/31/2018-GST on principal and agent](https://cbic-gst.gov.in/pdf/Circular_57-31_Principal_Agent.pdf)
- [Circular 72/46/2018-GST on return of expired goods](https://cbic-gst.gov.in/pdf/Circular-72-46-EXPIRED-DRUGS.pdf)
- [West Bengal circular matching Circular 251/08/2025-GST](https://comtax.wb.gov.in/GST/GST_Trade_Circulars/WBGST_TC_12_2025_20250922.pdf)
- [Notification 4/2017-Central Tax (Rate)](https://gstcouncil.gov.in/sites/default/files/2024-05/download_6.pdf)
- [Maharashtra Notification 4/2017, updated](https://www.mahagst.gov.in/public/uploads/mvatservices/1768905942Notification%20No.%204%20of%202017%20State%20Tax%20(Rate)%20Updated%20upto%2029-01-2024%20(1).pdf)
- [Notification 11/2017-Central Tax (Rate)](https://gstcouncil.gov.in/sites/default/files/2024-02/11-rate_notification-cgst-01.04.2019.pdf)
- [Notification 13/2017-Central Tax (Rate)](https://gstcouncil.gov.in/sites/default/files/2024-02/13-reverse_charge-cgst-01.04.2019-revised.pdf)
- [Notification 10/2023-Central Tax](https://gstcouncil.gov.in/sites/default/files/2024-05/10ct_eng.pdf)
- [MSME memorandum on traders, 2021](https://udyamregistration.gov.in/docs/OM_regarding_inclusion_of_Traders02072021.pdf)
- [PIB note on the MSMED amendment](https://static.pib.gov.in/WriteReadData/specificdocs/documents/2026/aug/doc2026811951101.pdf)
- [Income-tax Act, 2025, copy](https://assets.studycafe.in/uploads/2026/04/Income-Tax-Act-2025.pdf)
- [West Bengal FAQ on textiles](https://comtax.wb.gov.in/GST/GST_FAQ/FAQ%20on%20Textiles.pdf)

### Product documentation

- [Vastralaya NG](https://platform.softwareone.com/product/vastralaya-ng/PCP-7175-9678)
- [Logic ERP: mill dyeing process](https://kb.logicerp.com/logic-erp-installation-configuration-and-troubleshooting-solutions/faqs/production/mill-dyeing-process-from-grey-fabric-to-finished-fabric)
- [Logic ERP: textile distribution](https://www.logicerp.com/Distribution/Textile-Distribution-Software)

### Secondary

- [Dhruva Advisors on the 57th GST Council notifications](https://www.dhruvaadvisors.com/wp-content/uploads/2026/11/57th-GST-Council-Meeting.pdf)
- [CGST rule 138](https://gst.taxbykk.com/gst-library/centre-gst-law/cgst-bare-rules/rule-138/)
- [Gujarat e-way notification explained](https://taxguru.in/goods-and-service-tax/e-way-bill-required-intra-city-movement-goods-gujarat.html)
- [MSMED amendment commencement](https://teamleaseregtech.com/updates/article/60351/ministry-of-msme-commencement-of-provisions-of-the-msmed-amendment-act/)
- [Legal Metrology (Packaged Commodities) Rules, consolidated](https://www.khaitanco.com/sites/default/files/2026-03/Legal%20Metrology%20(Packaged%20Commodities)%20Rules%202011.pdf)
- [Apparel Resources, 5 February 2024](https://apparelresources.com/?p=274984)
- [Apparel Resources, 26 February 2024](https://apparelresources.com/?p=276271)
- [Apparel Resources, 18 February 2026](https://apparelresources.com/business-news/manufacturing/surat-textile-bodies-flag-payment-delays-credit-strain)
- [DeshGujarat, 31 January 2025](https://deshgujarat.com/2025/01/31/surat-textile-mills-to-shut-two-days-a-week-due-to-45-day-msme-payment-rule/)
- [KNN India on FOSTTA](https://knnindia.co.in/news/newsdetails/sectors//fostta-mandates-agent-details-to-curb-textile-trade-frauds-fisme-calls-for-public-database)
- [Surat textile market explainer](https://www.taxaj.com/learn/surat-textile-market-credit-sales-brokers-tax/)
