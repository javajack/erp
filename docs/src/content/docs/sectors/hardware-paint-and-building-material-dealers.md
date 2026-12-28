---
title: "Hardware, paint, tiles and building-material dealers"
description: "Sector pack for hardware, paint, cement, steel, tile, sanitaryware, plywood and electrical-goods dealers who sell at the counter and on running credit to sites."
sidebar:
  order: 28
---

[pack] SEC-HBM requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. See [operation owners](#what-the-pack-contains) for [module: trade], [module: inventory]. Apply the [layer map](/product/layer-map/) across channels.

This page specifies the sector pack for building-material dealers. A sector pack is configuration on the shared finance core: it never changes the kernel. The law is stated as on 28 December 2026. Statutory numbers are rule-pack parameters; the values shown are the current ones with their claim ids. It follows the [flexibility principle](/product/flexibility-principle/).

Terms used on this page:

| Term | Meaning |
|---|---|
| Contractor | A customer who buys for building work, usually on credit, for one or more sites |
| Site | A delivery address for which the contractor wants a separate account |
| Base | Untinted paint to which colourant is added to make a shade |
| Colourant | The concentrated pigment loaded in the canisters of a tinting machine |
| Turnover discount (TOD) | A discount or incentive worked out on a period's purchases, settled after supply |
| Cut piece | A usable remainder of a sheet, length or coil after part of it is sold |
| Shade lot | The production batch of a tile, which fixes its exact shade |
| GTA | Goods transport agency, a road transporter that issues a consignment note |

## Who this covers

The sizes and staffing below are common practice, not sourced. They are design assumptions for templates.

| Sub-type | Typical structure | Who keeps the books | Accountant visits | What is different |
|---|---|---|---|---|
| Hardware store | One shop and a godown | Owner and a billing clerk | Monthly | Thousands of small items, pieces, kg, metres |
| Paint dealer | One or two shops with a tinting machine | Owner or clerk | Monthly | Tinting, company schemes, painters |
| Cement and steel dealer | Yard or depot-linked, few staff | Accountant | Weekly to monthly | Heavy low-value loads, freight, direct-to-site delivery |
| Tile and sanitaryware showroom | Showroom and godown | Accountant | Weekly to monthly | Boxes and area, shade lots, breakage, quotations |
| Plywood, timber and laminate dealer | Shop and godown | Owner or accountant | Monthly | Sheets and area, cut pieces, timber measures |
| Electrical-goods dealer | Shop, sometimes brand distributor | Accountant | Monthly | Coils and metres, serials, warranty |
| Multi-branch dealer | Several shops, one central godown | In-house accounts team | Continuous | Transfers, branch profit, central purchase |

## How money moves

~~~mermaid
flowchart TD
  Q["Quotation or order"] --> C["Delivery challan or invoice"]
  P["Purchase from company or distributor"] --> G["Goods received in godown"]
  G --> C
  C --> S["Sale to counter or site account"]
  S --> R["Receipts: cash, UPI, cheque, credit"]
  R --> A["Site-wise follow-up of dues"]
  S --> M["Month end: scheme claims, stock count, returns"]
  G --> M
  M --> T["Year end: turnover discounts and reconciliations"]
~~~

| Finance event | Source document | How often | Who does it |
|---|---|---|---|
| Counter sale | Tax invoice or bill of supply | Every sale | Billing clerk |
| Credit sale to a site | Challan, then invoice | Daily | Clerk; owner for limit overrides if the entity sets it |
| Tinting job | Bill line with shade and formula | Daily | Tinting operator |
| Direct delivery from company to site | Company invoice and dealer invoice | As ordered | Accountant |
| Freight and unloading | Consignment note, labour voucher | Per load | Godown staff |
| Contractor receipt | Receipt, with site allocation | Daily | Cashier or owner |
| Turnover discount from company | Credit note or scheme statement | Monthly, quarterly, yearly | Accountant |
| Turnover discount to customers | Credit note | Monthly to yearly | Accountant |
| Breakage and cut-piece entry | Stock adjustment with reason | Daily | Godown staff |
| Supplier payment | Bank advice, cheque | Weekly | Accountant |
| GST returns | Books | Monthly or quarterly | Accountant |

## Masters and documents

### Extra master fields

| Master | Fields the pack adds |
|---|---|
| Item | HSN and rate by date; stock unit (standard); trade units with conversion (box to square metre, sheet to square metre, length to kg); coverage per box; shade lot flag; base or colourant flag; tint price rule; serial and warranty flag; MRP where packed; breakage allowance; cut-piece flag |
| Customer | Type (counter, contractor, builder, sub-dealer, painter or mason); GSTIN; credit limit and days; interest terms; sites |
| Site | Name, delivery address and State, contact, billing GSTIN, contractor, open and closed status |
| Supplier or company | Scheme terms, claim dates, credit-note expectation, Udyam status of micro or small suppliers, direct-delivery flag |
| Transporter | GSTIN, whether it charges tax itself (forward) or leaves it to the recipient, vehicle numbers |
| Godown | Address, GST registration covering it, loading rate card |

### Documents and what must print

| Document | When | Must print |
|---|---|---|
| Tax invoice | Taxable sale | Rule 46 particulars including HSN, quantity and unit, tax by component and delivery address where it differs (`01-064`); HSN digits by turnover (`01-029`) |
| Delivery challan | Goods leaving before the invoice, or not a supply | Serial of at most sixteen characters, date, HSN, quantity, value (`01-068`) |
| Credit note | Return or price reduction | Link to original invoices (`01-069`) |
| Quotation and proforma | Before sale | Units, rate, freight and unloading terms, validity. Not a tax document |
| Site statement | On demand | Opening balance, supplies, receipts, returns, balance, ageing, by site |
| E-way bill | Movement above the threshold | Issued by the portal; [core] the document service stores the number and validity |

Prices and quantities on quotations and cash memos must, in law, be in standard units. The law bars quoting a price or issuing an invoice or cash memo in non-standard units, except for exports (`S-HBM-028`); a first breach can now be met with an improvement notice, while repeat breaches still attract action (`S-HBM-029`). Square foot and running foot are everyday trade units, so the pack prints the standard unit, can show the trade equivalent beside it, and raises a check at level warn when a document would carry only a non-standard unit.

## Accounting treatment

### Chart-of-accounts overlay

| Account | Core group | Note |
|---|---|---|
| Stock: trading goods, by category | Inventories | Cement, steel, paint base, colourant, tiles, sheets, hardware |
| Stock: cut pieces and offcuts | Inventories | Separate valuation |
| Contractor receivables | Trade receivables | Site as a dimension, not an account per site |
| Scheme claims receivable | Other current assets | Aged by company and scheme |
| Customer advances | Liabilities | Against orders |
| Freight inward | Cost of purchases | Added to stock cost |
| Freight and unloading recovered | Income | Shown apart from goods sales |
| Freight outward and loading labour | Expenses | By vehicle and site |
| Reverse-charge tax payable on freight and scrap | Liabilities | |
| Tax collected at source payable (timber, scrap) | Liabilities | |
| Tax deducted under GST (metal scrap) | Assets and liabilities | As deductee and deductor |
| Turnover discount received | Cost of purchases, contra | |
| Turnover discount allowed | Sales, contra | |
| Breakage and damage loss | Expenses | By reason and godown |
| Tinting charges | Income | Only where shown separately on the bill |
| Delayed payment interest | Other income | |

### Stock and revenue norms

- Stock cost includes freight inward and unrecoverable taxes, and deducts trade discounts and rebates (AS 2, to be confirmed by the accountant for the entity's framework). Stock is carried at the lower of cost and net realisable value (`04-052`, `04-054`).
- Revenue is recognised when control passes: at the counter, or on delivery to the site. An invoice raised ahead of delivery, or a challan not yet invoiced, shows on an exception list.
- A direct delivery from the company to the site is a purchase and a sale in the dealer's books on the same date, with no godown stock movement.
- A turnover discount earned but not yet credited is accrued where its terms are met and it can be measured; otherwise it is recorded on receipt. The choice is an entity setting.
- The stock unit is the standard unit. Trade units convert to it through the item master, and the conversion used is kept on each line.

### Dimensions and cost centres

Branch, godown, site, contractor, salesperson, vehicle, product category and company scheme. A line without one takes the entity default, else stays blank with an exception.

### Worked journals

Amounts are illustrations. Supplies are intra-State and at 18% unless stated.

**J1. Cement sold to a contractor's site with freight and unloading.** Cement ₹80,000, freight charged ₹4,000, unloading charged ₹1,000. The dealer treats freight and unloading as part of the supply of cement (`S-HBM-014`, `S-HBM-013`).

| Account | Debit | Credit |
|---|---|---|
| Contractor receivable (site A) | ₹1,00,300 | |
| Sales, cement | | ₹80,000 |
| Freight recovered | | ₹4,000 |
| Unloading recovered | | ₹1,000 |
| Output CGST | | ₹7,650 |
| Output SGST | | ₹7,650 |
| **Total** | **₹1,00,300** | **₹1,00,300** |

**J2. Purchase of steel with freight paid to a GTA under reverse charge.** Steel ₹2,00,000 plus tax; freight ₹5,000 with reverse-charge tax at 5% (`S-HBM-053`). Credit for the reverse-charge tax is assumed eligible.

| Account | Debit | Credit |
|---|---|---|
| Stock, steel (including freight) | ₹2,05,000 | |
| Input CGST | ₹18,125 | |
| Input SGST | ₹18,125 | |
| Supplier | | ₹2,36,000 |
| Transporter | | ₹5,000 |
| Reverse-charge CGST payable | | ₹125 |
| Reverse-charge SGST payable | | ₹125 |
| **Total** | **₹2,41,250** | **₹2,41,250** |

**J3. Company turnover discount by tax credit note** of ₹10,000 plus tax. The dealer reverses the input tax credit (`S-HBM-017`).

| Account | Debit | Credit |
|---|---|---|
| Supplier | ₹11,800 | |
| Turnover discount received | | ₹10,000 |
| Input CGST | | ₹900 |
| Input SGST | | ₹900 |
| **Total** | **₹11,800** | **₹11,800** |

**J4. Company incentive by financial credit note** of ₹10,000, with no tax. No input credit changes (`S-HBM-018`).

| Account | Debit | Credit |
|---|---|---|
| Supplier | ₹10,000 | |
| Turnover discount received | | ₹10,000 |

**J5. Year-end discount to a contractor** of ₹5,000 plus tax, by tax credit note, after the contractor confirms reversal of credit.

| Account | Debit | Credit |
|---|---|---|
| Turnover discount allowed | ₹5,000 | |
| Output CGST | ₹450 | |
| Output SGST | ₹450 | |
| Contractor receivable | | ₹5,900 |
| **Total** | **₹5,900** | **₹5,900** |

**J6. Tinted paint sold at the counter.** Base ₹3,000 and tinting ₹200, one line rate of 18%.

| Account | Debit | Credit |
|---|---|---|
| Cash | ₹3,776 | |
| Sales, paint | | ₹3,000 |
| Tinting charges | | ₹200 |
| Output CGST | | ₹288 |
| Output SGST | | ₹288 |
| **Total** | **₹3,776** | **₹3,776** |

The stock entry for the same bill moves base ₹2,100 and colourant drawn ₹90 to cost:

| Account | Debit | Credit |
|---|---|---|
| Cost of goods sold | ₹2,190 | |
| Stock, paint base | | ₹2,100 |
| Stock, colourant | | ₹90 |
| **Total** | **₹2,190** | **₹2,190** |

**J7. Tiles broken in the godown.** Cost ₹1,200 with input credit of ₹216 to reverse (`01-217`).

| Account | Debit | Credit |
|---|---|---|
| Breakage and damage loss | ₹1,416 | |
| Stock, tiles | | ₹1,200 |
| Input CGST | | ₹108 |
| Input SGST | | ₹108 |
| **Total** | **₹1,416** | **₹1,416** |

**J8. Sale of timber with tax collected at source** at 2% (`S-HBM-030`). Value ₹1,00,000, GST 18% assumed. The buyer does not also deduct tax on this purchase (`S-HBM-051`). The base for collection defaults to the amount debited including GST. The Act speaks of the amount payable by the buyer (`S-LIT-007`), but whether GST belongs in it is not settled, so the base is a setting that warns when changed.

| Account | Debit | Credit |
|---|---|---|
| Customer | ₹1,20,360 | |
| Sales, timber | | ₹1,00,000 |
| Output CGST | | ₹9,000 |
| Output SGST | | ₹9,000 |
| Tax collected at source payable | | ₹2,360 |
| **Total** | **₹1,20,360** | **₹1,20,360** |

**J9. Return of steel from a site** before the credit-note time limit: ₹20,000 plus tax.

| Account | Debit | Credit |
|---|---|---|
| Sales returns | ₹20,000 | |
| Output CGST | ₹1,800 | |
| Output SGST | ₹1,800 | |
| Contractor receivable (site A) | | ₹23,600 |
| **Total** | **₹23,600** | **₹23,600** |

**J10. Interest charged for late payment** of ₹1,180 including tax, recognised when received (`S-HBM-015`, `S-HBM-016`).

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹1,180 | |
| Delayed payment interest | | ₹1,000 |
| Output CGST | | ₹90 |
| Output SGST | | ₹90 |
| **Total** | **₹1,180** | **₹1,180** |

**J11. Contractor advance** of ₹50,000 by cheque, later set off against a bill of ₹59,000.

| Event and account | Debit | Credit |
|---|---|---|
| Receipt: Bank | ₹50,000 | |
| Receipt: Customer advances | | ₹50,000 |
| Set-off: Customer advances | ₹50,000 | |
| Set-off: Contractor receivable | | ₹50,000 |
| **Total** | **₹1,00,000** | **₹1,00,000** |

## GST

### Rates

The rate comes from parameter `gst.rate` by HSN and date. Values in force on and after 22 September 2025. That is the date from which the source states each value, not proof that every rate changed on that day; where the earlier rate was read, the row shows it [decision OPUS-20]:

| Goods | HSN | Rate | Claim |
|---|---|---|---|
| Cement | 2523 | 18% (earlier 28%) | `S-HBM-001`, `S-HBM-002` |
| Iron and steel flats, bars, rods, sections, wire | 7208 to 7217 | 18% | `S-HBM-003` |
| Paints and varnishes | 3208 to 3210 | 18% | `S-HBM-004` |
| Putty, mastics, surfacing preparations | 3214 | 18% | `S-HBM-005` |
| Ceramic tiles | 6907 | 18% | `S-HBM-006` |
| Ceramic sanitaryware | 6910 | 18% | `S-HBM-007` |
| Plastic sanitaryware | 3922 | 18% | `S-HBM-008` |
| Plywood and veneered panels | 4412 | 18% | `S-HBM-009` |
| Marble, travertine and granite other than blocks | 2515, 2516 | 18% | `S-HBM-010` |
| Marble, travertine and granite blocks | 2515, 2516 | 5% | `S-HBM-011` |
| Sand lime bricks | 68 | 5% | `S-HBM-012` |
| Building, fly ash and siliceous-earth bricks; earthen or roofing tiles | 6815, 6901, 6904, 6905 | 12% | `S-HBM-054`, `S-LGS-031` |
| Power driven water pumps and their parts | 8413 | 18% (12% until 21 September 2025); hand pumps stay in the 5% schedule | `S-LGS-030` |

Bricks and roofing tiles also have a lower-rate option of 6% without input tax credit. The pack holds it as a setting per registration, off by default, that asks for the declaration on file before it is used. Any heading not in this table, such as sand, aggregates, glass, pipes, wires, adhesives or hand tools, has no built-in rate: the item cannot take a guessed rate, and the pack asks for the rate table entry for its HSN.

### Supply, value and special points

- Goods with tinting, cutting, loading or delivery charged by the dealer: [core] the tax engine treats them as one composite supply of the goods (`S-HBM-013`) with all such charges in value (`S-HBM-014`). Charges billed to the customer's own transporter or labourer by that person are not the dealer's supply. By default tinting, cutting to size and simple bending leave the same product, heading and trader status, because manufacture means a new product with a distinct name, character and use. The pack warns when a job changes the item's heading, as fabrication into frames can. This is a default for the accountant to confirm.
- Composition: a dealer within the ceiling may opt (₹1.5 crore, ₹75 lakh in listed States, `01-012`), pays 0.5% central tax on taxable turnover plus the State's share (`01-014`), collects no tax and takes no credit, and may not sell inter-State (`01-015`). Dealers selling to builders often stay regular because contractors want credit.
- Reverse charge: freight from a GTA that has not charged tax itself is paid by the recipient if it is a registered person, factory, society, body corporate, partnership firm or casual taxable person (`S-HBM-026`), at 5% (`S-HBM-053`). Metal scrap bought from an unregistered person is also under reverse charge (`01-381`).
- GST tax deducted on metal scrap: registered buyers of metal scrap (Chapters 72 to 81) from registered suppliers deduct under section 51 (`S-HBM-021`), at 1% central tax plus State tax where the contract value exceeds ₹2,50,000, and not where the supplier and the place of supply are in a State other than that of the buyer's registration (`S-HBM-020`, `S-LGS-009`). From 1 November 2026 the list also covers plastic, tyre and electronic scrap and used cooking oil (`S-LGS-007`). From the same date scrap suppliers lose the registration exemption meant for reverse-charge-only supplies (`S-HBM-022`).
- Input tax credit: none on goods lost, destroyed, written off or given free (`01-217`). Credit taken on broken stock is reversed when it is written off, and only once.
- E-invoice: applies once turnover in any year from 2017-18 exceeded `einvoice.turnover` ₹5 crore (`S-HBM-027`), including reverse-charge self-invoices from 1 January 2027 (`01-309`).

### E-way bill for heavy, low-value loads

Cement, steel, tiles and sand travel in loads that cross `ewb.threshold` of ₹50,000 quickly (`01-110`); a State may set its own intra-State value. Delhi's is ₹1,00,000 (`S-LGS-062`); other States run at ₹50,000 until their own text is loaded. Validity is one day up to 200 km and one more for each further 200 km or part (`S-HBM-023`, `S-LGS-100`; the engine takes the distance per day from `ewb.km_per_day`). Exempt goods named under rule 138(14)(e) need none (`S-HBM-024`).

### Place of supply traps

A company that delivers straight to the site on the dealer's direction makes a bill-to ship-to supply: the dealer is deemed to receive the goods at its own principal place of business (`S-HBM-025`). The dealer's sale to the contractor is then decided by where delivery ends. For a buyer who is not registered, the place of supply is the address recorded on the invoice (the delivery address where it differs from the billing address), and the dealer's own location if no address or State is recorded (`S-HBM-052`). A contractor registered in one State with a site in another needs a check on the billing GSTIN, the delivery address and the tax type before the bill is saved.

### Schemes and credit notes

| Kind | Tax effect | Where reported |
|---|---|---|
| Discount on the invoice | Lower taxable value | GSTR-1 as invoiced |
| Discount after supply with tax credit note | Value falls if the recipient reverses credit; no reduction if a registered recipient has not reversed it or, for others, if the tax has been passed on (`S-HBM-017`, `S-LGS-002`). No text says what evidence is enough. The pack records the buyer's acceptance of the note on the portal or a written confirmation, and for an unregistered buyer the refund or credit given. The older accountant's certificate route has been withdrawn and is not asked for; no prior agreement needed from 1 November 2026 (`S-HBM-048`) | GSTR-1 credit notes; GSTR-3B liability net |
| Financial credit note | No change to value or tax (`S-HBM-018`) | Books only |
| Payment for promotion work named in an agreement with a defined consideration | A service by the dealer (`S-HBM-019`) | Dealer's invoice |
| Maker agrees a special price with the end customer and credits the dealer | The credit is part of the consideration for the dealer's sale to that customer (`S-HBM-055`) | Dealer's invoice and GSTR-1 |

A tax credit note must be declared by the earlier of 30 November after the supply year and the annual return (`01-070`). Gifts, trips and other benefits from a company are not discounts: tax at source on benefits is 10% where the value crosses ₹20,000 (`02-045`), and [core] the posting engine records them as benefit income with the tax credit.

### Returns

GSTR-1 carries invoices, credit notes, the HSN summary and the document summary. GSTR-3B carries outward tax net of credit notes, reverse-charge tax as a liability paid in cash and claimed as credit where eligible, and credit reversals. Deductors of GST tax file their monthly return (`01-186`).

## Income tax and other levies

| Levy | Provision | Parameter and value |
|---|---|---|
| Collection at source on timber and forest produce | Section 394, row 3 (old 206C(1)) | `tcs.timber` 2% (`S-HBM-030`). Tax collected in a month is paid within seven days of the month end, or by 30 April for March (`S-LIT-027`) |
| Collection at source on scrap | Section 394, row 4 | `tcs.scrap` 2% (`S-HBM-031`); scrap means unusable waste from manufacture or mechanical working (`S-HBM-032`, `S-LIT-008`). A reusable offcut is ordinary stock; only a cutting that is definitely not usable is scrap. The user picks at the item |
| Buyer declaration for manufacture | Section 394(2) | No collection (`S-HBM-033`); copy to the department by the 7th of the next month (`S-HBM-034`) |
| Retail buyer for own use | Section 394(3) | No collection on a retail sale of timber or scrap bought for the buyer's personal consumption, nor from government and the other buyers the law excludes. Added in audit from the tax department's explainer on section 394; not in the claims file |
| Who must collect | Section 402 | Individual or HUF only above `tcs.seller_turnover` ₹1 crore (`S-HBM-035`) |
| No PAN | Section 397 | Higher of twice the rate or 5%, up to 20% (`S-HBM-036`) |
| Deduction on purchase of goods | Section 393 (old 194Q) | 0.1% above ₹50 lakh from a seller, buyer turnover above ₹10 crore (`02-043`, `S-HBM-042`); not where tax is collected or deducted under another provision (`S-HBM-051`) |
| Commission to masons, brokers, agents | Section 393 (old 194H) | 2% above ₹20,000 (`02-025`) |
| Contract labour for loading | Section 393 (old 194C) | 1% or 2% above ₹30,000 single or ₹1,00,000 in a year (`03-221`) |
| Cash received | Section 186 (old 269ST) | ₹2,00,000 or more barred (`S-HBM-040`) |
| Cash paid as expense | Section 36(4) | Above ₹10,000 a day not deductible; ₹35,000 for goods carriages (`S-HBM-039`) |
| Presumptive taxation | Section 58 | Turnover up to ₹2 crore, or ₹3 crore with cash receipts within 5%; 6% and 8% (`S-HBM-041`) |
| Payments to micro and small suppliers | Section 37(2)(g) (old 43B(h)) | Allowed only on payment if beyond the MSMED limit (`S-HBM-038`, `S-LIT-015`). Whether a supplier registered only as a trader is inside this rule is not settled: the pack leaves such suppliers out by default, warns, and lets the entity include them |

The 45-day rule works like this. A buyer must pay a micro or small supplier by the agreed date, at most 45 days from acceptance, or within 15 days if nothing is agreed (`02-213`, `02-214`). Dealers buy from small makers of pipes, fittings, putty and hardware, so the pack ages those bills against this date. In the other direction, retail and wholesale traders may register on Udyam, but their benefits are restricted to priority sector lending (`S-HBM-043`), so the pack does not compute MSMED interest on a dealer's own trading receivables unless the accountant switches it on. The 2026 amendment, in force in stages from 15 October 2026 (`S-LIT-038`), did not change the time limit, interest or disclosure sections.

Motor vehicles above ₹10 lakh carry 1% collection (`S-HBM-037`), relevant only when the dealer sells a vehicle. Professional tax, shop registration, trade licences and any local cess on construction material are State matters not verified here.

## Licences, registers and regulators

| Matter | What changes the software |
|---|---|
| GST records and retention | Stock accounts including goods lost, destroyed or given free (`S-HBM-049`); retention parameter `gst.retention_months`, now 72 months from the annual return due date, extended to one year after final disposal of any related appeal, proceeding or investigation (`S-HBM-050`) |
| Legal metrology | Standard units on documents (`S-HBM-028`); weighbridge and weighing scale verification dates as reminders |
| Timber and forest produce | Sawmill, timber-depot and transit-pass rules are State law: keep licence and permit number fields; rules not verified |
| Explosive or flammable stock (thinners, solvents) | Licence fields with expiry; thresholds not verified |
| Shop and trade licences | Licence number and expiry reminder |
| BIS marks on cement, steel and others | Record supplier licence mark on purchase where the dealer wants it; orders not verified |

## Branches, chains and franchises

Branches under one GST registration move stock on a delivery challan (`01-068`); a branch with another registration issues a tax invoice (`05-119`). A central godown supplying shops, or a company-franchised paint or tile showroom, settles through inter-branch accounts or the franchise agreement; company-owned display and consignment stock is kept apart from own stock. See [multi-entity patterns](/multi-entity/patterns/).

## Reports owners and accountants expect

| Report | Question it answers | How often |
|---|---|---|
| Site-wise outstanding with ageing | Who owes what, for which site | Daily |
| Credit limit exceptions | Which sales went past the limit, and why | Daily |
| Challans not invoiced | What left without a bill | Daily |
| Stock by unit and shade lot | What can be promised today | Daily |
| Scheme target and claim tracker | How far from the next slab; what the company owes | Weekly |
| Breakage and cut-piece register | What was lost or left over | Weekly |
| Tinting variance | Do canister readings match formula draws | Weekly |
| Freight recovered against freight paid | Are we losing on delivery | Monthly |
| Margin by category and site after discounts | Where money is made | Monthly |
| Micro and small supplier due list | What must be paid within the limit | Weekly |
| Tax collected and deducted | What to deposit and report | Monthly |

## Pain points and tools in use today

- Tile dealers bill in boxes and area on one bill and need coverage per box on each item (`S-HBM-044`).
- Paint dealers track bases by pack size and reconcile colourant drawn by formula with canister readings (`S-HBM-045`).
- Hardware billing products offer contractor quotations, site challans and e-way bills from invoices (`S-HBM-046`).
- General ledger tools support alternate and compound units (`S-HBM-047`), but site accounts, scheme accrual and cut pieces are often kept outside them (common practice, not sourced).
- Added in audit as the reviewer's judgement, not researched: contractors dispute deliveries months later because nobody at the site signed for them (SEC-HBM-R-017 now records the receiver), and stock of loose hardware is never right because there is no routine count.

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| Multiple units with standard stock unit | [module: inventory] | Field definitions | Day one |
| Site accounts and site statements | [core] · sector configuration | Field definitions, report | Day one |
| Challan to invoice flow | [core] [module: trade] | Document template, account bindings | Day one |
| Freight and unloading lines | [core] · sector configuration | Account bindings | Day one |
| Scheme credit notes, both directions | [module: trade] | Account bindings, register | Day one |
| E-way bill and e-invoice | [core] · India statutory pack | File map | Day one |
| Tinting desk | [core] · sector configuration | Field definitions, account bindings | Next |
| Breakage, cut pieces, shade lots | [module: inventory] · sector configuration | Register | Next |
| Tax collected and deducted | [core] · India statutory pack | Rule-pack parameter, register | Day one |
| Micro and small supplier ageing | [core] | Report | Day one |
| Legal metrology unit check | [core] · India statutory pack, sector configuration | Rule-pack check | Next |
| Scheme tracking agent | [core] · sector configuration | Job template | Later |
| Tinting machine file import | [core] · sector configuration | File map | Later |

## Requirements

Every check below has a level (off, inform, warn, ask for a reason, ask for approval, stop). The default is warn unless stated, and the entity may raise it. When a user goes past a check, the override is recorded with who, when and why, and is shown on the exception list. Missing set-up never stops an event: it goes to a named holding place with an exception.

### Units, items and stock

| Id | Requirement | Basis |
|---|---|---|
| SEC-HBM-R-001 | Each item must have one standard stock unit and any number of trade units with a dated conversion; the line must keep the conversion used. | Design decision: later changes must not restate old bills |
| SEC-HBM-R-002 | Quantities must be converted to the stock unit to three decimal places, and money rounded to paise on each line, with the difference shown. | Design decision: stable stock totals |
| SEC-HBM-R-003 | A quotation or invoice that would print only a non-standard unit must raise a check that shows the consequence; the template must print the standard unit by default. [India] | `S-HBM-028`, `S-HBM-029` |
| SEC-HBM-R-004 | Tiles must be sellable by box, piece or area, with coverage per box held on the item and part boxes tracked as pieces. | `S-HBM-044` |
| SEC-HBM-R-005 | Where shade lot is on, a sale mixing lots for one site must raise a check. | Design decision: shade mismatch leads to returns |
| SEC-HBM-R-006 | Steel and timber must be sellable by weight, length or volume, with the measured weight or volume kept beside the theoretical one. | Design decision: weighbridge and theoretical weights differ |
| SEC-HBM-R-007 | Cutting a sheet, length or coil must create the sold piece, the remaining cut piece with its own quantity, and any waste, keeping total cost unchanged apart from recorded waste. | `S-LIT-008`; Design decision: offcuts are stock |
| SEC-HBM-R-008 | Breakage must be recorded with godown, reason and stage (transit, godown, delivery) and post the loss together with the reversal of the input credit taken, once only, since the law allows no credit on such goods; deferring the reversal must be at level ask for a reason. [India] | `01-217` |
| SEC-HBM-R-009 | A sale that takes stock below zero must post with a check and an exception for count; it must never be silently held back. | Design decision: flexibility rule F6 |

### Tinting

| Id | Requirement | Basis |
|---|---|---|
| SEC-HBM-R-010 | A tinted line must record base item, shade code, formula, colourant quantities, operator, customer and site. | `S-HBM-045` |
| SEC-HBM-R-011 | The colourant and base must be relieved from stock at the time of billing; a missing formula must send the colourant to a named "colourant to be confirmed" list. | Design decision: rule F6 |
| SEC-HBM-R-012 | A return of a tinted pack must default to non-saleable or clearance stock, and the user may override. | Design decision: a mixed shade cannot be sold as base |
| SEC-HBM-R-013 | A canister reading that differs from the formula-based balance by more than `paint.colourant_tolerance` must appear on the variance report. | `S-HBM-045` |

### Selling, sites and credit

| Id | Requirement | Basis |
|---|---|---|
| SEC-HBM-R-014 | A customer must be able to hold many sites, each with its own balance, ageing, statement and contact, under one ledger account. | Design decision: one party, many jobs |
| SEC-HBM-R-015 | A receipt must be allocatable by site and bill; an unallocated receipt must sit on the party as unallocated with an exception. | Design decision: rule F6 |
| SEC-HBM-R-016 | A credit sale past limit or overdue days must raise a check showing the balance, oldest bill and site; the entity may set approval or stop. | Design decision: flexibility rule F2 |
| SEC-HBM-R-017 | A challan must be convertible to one or many invoices and several challans to one invoice; uninvoiced challans must appear daily. A challan to a site must be able to record who received the goods there (name, phone, time, and a signature or photo taken on a phone), and the site statement must show for each delivery whether a receipt is on record. A challan older than a set number of days (default 7) with no receipt on record is an exception. | `01-068` |
| SEC-HBM-R-018 | Freight, loading and unloading charged by the dealer must be lines of the same invoice, carrying the goods' rate by default, with mixed-rate bills apportioning by taxable value. [India] | `S-HBM-013`, `S-HBM-014` |
| SEC-HBM-R-019 | Interest charged for late payment must be taxed when received, at the rate of the underlying goods by default. [India] | `S-HBM-015`, `S-HBM-016` |
| SEC-HBM-R-020 | A cash receipt that takes one person's day, transaction or event total to `cash.receipt_bar` must raise a check at level ask for a reason that states the law bars the receipt, and offer other modes. [India] | `S-HBM-040` |
| SEC-HBM-R-021 | A return must link to the original invoice line; where the credit-note time limit has passed, the system must offer a financial credit note with no tax change. [India] | `01-069`, `01-070`, `S-HBM-018` |

### Schemes and discounts

| Id | Requirement | Basis |
|---|---|---|
| SEC-HBM-R-022 | A scheme must hold the company or customer, period, qualifying items, slabs, base (value or quantity), and whether it settles by tax or financial credit note. | Design decision: both forms are lawful |
| SEC-HBM-R-023 | A tax credit note received must reduce input credit in the same entry, and the same note seen again in a portal statement must not reduce it a second time; a financial one must not reduce it at all. [India] | `S-HBM-017`, `S-HBM-018` |
| SEC-HBM-R-024 | A tax credit note, for a discount or a return, must record the registered recipient's reversal (acceptance on the portal or a written confirmation), or for others that the tax was not passed on (a refund or credit to that buyer). Without it the tax engine must not reduce output tax; a user who claims the reduction anyway must be asked for a reason and told the law permits none. [India] | `S-HBM-017`, `S-LGS-002` |
| SEC-HBM-R-025 | The note type must be proposed from the scheme and confirmed by the user; the choice and reason must be kept. [India] | `S-HBM-018`, `S-HBM-048` |
| SEC-HBM-R-026 | Earned but not credited discounts must be accruable by scheme, with the basis of the estimate kept and reversed on settlement. | Design decision: period profit |
| SEC-HBM-R-027 | Benefits in kind from companies must be recorded at value, separate from discounts, with tax at source matched to the credit statement. [India] | `02-045` |
| SEC-HBM-R-028 | An amount for promotion work named in an agreement with a defined consideration must be billed as a service by the dealer. [India] | `S-HBM-019` |
| SEC-HBM-R-046 | A maker's special price agreed with an end customer must be recorded on the dealer's sale, and the maker's credit included in that sale's taxable value once, never also booked as a separate discount or service. [India] | `S-HBM-055` |

### Freight, e-way bill and purchases

| Id | Requirement | Basis |
|---|---|---|
| SEC-HBM-R-029 | Each transporter must record whether it charges tax; if not, and the entity is a recipient the law makes liable and the transport is not exempt, the tax engine must post reverse-charge tax on the freight bill, once. [India] | `S-HBM-026`, `S-HBM-053` |
| SEC-HBM-R-030 | Freight inward must be spread into item cost by weight, value or quantity, as the entity chooses, default weight for cement and steel. | Design decision: margin by item |
| SEC-HBM-R-031 | A movement over the e-way threshold without a number must raise a check; an e-way number is stored only as issued by the portal and never made up. [India] | `01-110` |
| SEC-HBM-R-032 | The system must compute e-way validity from distance and warn before it lapses for loads not yet delivered. [India] | `S-HBM-023` |
| SEC-HBM-R-033 | A company-to-site delivery must create a linked purchase and sale with bill-to and ship-to, and no godown movement. [India] | `S-HBM-025` |
| SEC-HBM-R-034 | Place of supply must be derived by the tax engine from delivery and bill-to facts, using the invoice address for unregistered buyers, and a user change must raise a check and be recorded. [India] | `S-HBM-025`, `S-HBM-052` |
| SEC-HBM-R-035 | Unloading and cartage paid in cash above the parameter must be flagged at entry. [India] | `S-HBM-039` |
| SEC-HBM-R-036 | Purchases from micro or small suppliers must carry an acceptance date and a due date under the MSMED limit, with a warning before it passes, and a year-end list of amounts not deductible. [India] | `02-213`, `02-214`, `S-HBM-038` |

### Taxes at source and GST set-up

| Id | Requirement | Basis |
|---|---|---|
| SEC-HBM-R-037 | Timber and scrap sales by a liable seller must compute collection at source on a dated parameter, with PAN capture and the higher rate when PAN is missing. A sale marked as retail for the buyer's personal consumption, or to a buyer type the rule pack lists as excluded, carries no collection by default; the mark is kept on the bill, and the customer type "counter" proposes it. [India] | `S-HBM-030`, `S-HBM-031`, `S-HBM-035`, `S-HBM-036` |
| SEC-HBM-R-038 | A buyer declaration must be attachable with its validity; the pack must list declarations to forward by the deadline. [India] | `S-HBM-033`, `S-HBM-034` |
| SEC-HBM-R-039 | Metal scrap bought or sold must be tagged so that the tax engine applies GST deduction and reverse charge where their conditions are met; leaving either out must be at level ask for a reason. [India] | `S-HBM-020`, `S-HBM-021`, `01-381` |
| SEC-HBM-R-040 | [core] The tax engine must warn when turnover nears the composition, e-invoice, HSN-digit and presumptive limits. [India] | `01-012`, `S-HBM-027`, `01-029`, `S-HBM-041` |
| SEC-HBM-R-041 | A composition dealer's documents must be bills of supply without tax, and an inter-State sale must raise a check showing that the option does not allow it. [India] | `01-015` |
| SEC-HBM-R-047 | A purchase on which the seller collects tax at source, such as timber or scrap, must not also attract deduction on purchase of goods. [India] | `S-HBM-051` |
| SEC-HBM-R-042 | Rates, thresholds and dates must be read from the rule pack by date of supply, never fixed in code. [India] | Design decision: rates changed in September 2025 |

### Audit and records

| Id | Requirement | Basis |
|---|---|---|
| SEC-HBM-R-043 | A posted bill must be corrected by a credit note, debit note or reversal; voided numbers must remain in the document summary. | Design decision: posted history is corrected by a new entry (stays firm) |
| SEC-HBM-R-044 | An offline bill synced twice must be posted once. | Design decision: an event is counted once (stays firm) |
| SEC-HBM-R-045 | A site statement and claim report must be drawable as of any past date from postings. | Design decision: disputes are about past balances |

## Edge cases and scenarios

| No. | Situation | Treatment |
|---|---|---|
| 1 | 10 boxes of tiles returned from site, 2 broken. Sold at ₹900 a box plus tax, cost ₹700 | Credit note for the agreed returned value: Dr Sales returns 9,000, Dr Output CGST 810, Dr Output SGST 810, Cr Contractor 10,620. Dr Stock 5,600 (8 boxes), Dr Breakage loss 1,400, Cr Cost of goods sold 7,000. Credit on the 2 broken boxes: Dr Breakage loss 252, Cr Input CGST 126, Cr Input SGST 126 |
| 2 | Company credit note arrives in December for a supply of the previous financial year | After the time limit the company can give only a financial note: post Dr Supplier, Cr Turnover discount received; no credit reversal (`01-070`, `S-HBM-018`) |
| 3 | Contractor does not confirm reversal of credit for a tax credit note | The note posts without reducing output tax, as the law permits no reduction (`S-HBM-017`). The user may issue it as a financial note, or reduce tax at level ask for a reason with the record kept |
| 4 | Contractor in another State, delivery to a site in the dealer's State | Where the goods go to the contractor's own site, the place of supply is where the movement ends, which is the dealer's State: central and State tax, even though the bill carries the contractor's GSTIN of another State, and the contractor cannot use that State tax as credit at home. The bill-to ship-to rule (`S-HBM-025`) applies only where the goods are delivered to a third person on the buyer's direction. The screen shows both addresses, the tax type and this consequence before saving; a user change is a check and is recorded (SEC-HBM-R-034). The first sentence is the reviewer's reading of IGST section 10(1)(a), added in audit |
| 5 | Payment of ₹2,50,000 in cash for steel | Check at ask for a reason (`S-HBM-040`); the receipt posts if confirmed and shows on the exception list |
| 6 | Same cheque recorded from two counters | Second entry with the same instrument identity is recognised as the same event and not posted twice |
| 7 | Vehicle breaks down and the e-way bill will lapse | Warn before expiry; extension is done on the portal; [core] the document service records the new validity only as returned |
| 8 | Steel billed at theoretical weight, weighbridge shows 1% less | Bill keeps both; a difference beyond tolerance raises a check; the adjustment is a credit note |
| 9 | Tinted shade rejected by the customer | Refund by credit note; pack goes to clearance stock at realisable value, difference to loss |
| 10 | Cement bags harden in the godown in the monsoon. Cost ₹3,000 | Dr Damage loss 3,540, Cr Stock 3,000, Cr Input CGST 270, Cr Input SGST 270 |
| 11 | Dealer's price circular changes between order and delivery | The order keeps its rate; a change raises a check and records who accepted |
| 12 | Sale of timber to a furniture maker who gives a manufacturing declaration | No collection at source; declaration stored and listed for forwarding (`S-HBM-033`) |
| 13 | Mason asks commission on a customer's purchase | Posted as commission expense with tax at source when over the limit (`02-025`); not netted off the customer's bill unless the entity treats it as a discount |
| 14 | Contractor's account is in debit for site A and credit for site B | Both show; a transfer between sites is a journal with the contractor's consent noted |
| 15 | Goods sent for approval to a site and not yet billed at month end | They remain the dealer's stock on a "goods with customer" location; the challan list flags the time limit |

## Not verified and open questions

- Rates for headings not in the table, and the conditions of the 6% option for bricks and roofing tiles, must be loaded from the rate notifications before the item library is shipped (needs live access).
- Whether a particular tinting, cutting or bending job makes a new product is judged on its facts (needs adviser).
- What evidence shows that a buyer reversed credit, or that tax was not passed on to an unregistered buyer, is not stated in any circular found (needs adviser).
- Whether tax collected at source on timber is worked on the amount including GST is not settled, and the pack defaults to including it (unsettled law).
- Whether a supplier registered only as a trader falls under the MSMED payment limit and its income-tax disallowance is not settled, and the pack leaves such suppliers out by default (unsettled law).
- Whether plywood, veneer or sawn wood counts as timber for collection at source turns on the product, and only items the user flags as timber are collected on (needs adviser).
- Quoting only in square feet, and State enforcement of standard units, vary in practice, so the pack prints the standard unit and warns (State-specific).
- State e-way bill limits other than Delhi's, and State timber, shop, explosives and solvent licences, are State parameters (State-specific).
- BIS quality control orders for hardware change often and their start dates were not read in official texts, so they are dated entries (needs live access).

## Verification

Checked on 27 December 2026 by a second reviewer. 46 statutory claims were re-opened: 40 confirmed, 6 corrected, 0 unconfirmed. Five claims were added (`S-HBM-051` to `S-HBM-055`). Some confirmations rest on secondary or older copies; the verification file records which.

Corrections that changed a figure, condition or rule:

- Post-supply discount (`S-HBM-017`): output tax is not reduced where the credit was not reversed or the tax was passed on.
- Post-sale discount as a service (`S-HBM-019`): needs a clearly defined consideration in the agreement.
- GST deduction under section 51 (`S-HBM-020`): none where supplier and place of supply are outside the buyer's State of registration.
- Standard units (`S-HBM-028`, `S-HBM-029`): exports are excluded; the improvement notice covers only a first breach.
- Records retention (`S-HBM-050`): longer where an appeal or investigation is pending.

Reviewed on 28 December 2026: the official section 34, section 51, e-way bill rule and the 2025 rate notifications were read for the points now closed. The changes to blocked input credit are in a Bill that Parliament approved on 28 December 2026 with a proposed date of 1 April 2027; assent was not found and the pack applies none of it (`S-LGS-058`). The Legal Metrology Act was read as enacted, with the 2026 improvement-notice change from a report. The higher rates without a PAN were read in the Act (`S-LIT-013`).

## Sources

Claim ids with exact locators are in the research claims files. Ids such as `01-064` come from the earlier research.

### Primary

- [Notification 14/2025-Central Tax (Rate), official copy](https://taxinformation.cbic.gov.in/api/cbic-notification-msts/download/1010441/ENG)
- [CGST Act, India Code copy](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)
- [CGST Rules, 2017, Part A](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)
- [Notification 9/2025-Central Tax (Rate)](https://a2ztaxcorp.net/wp-content/uploads/2025/09/CBIC-N-No.-9-2025-Central-Tax-Rate.pdf)
- [Circular 209/3/2024-GST](https://gstcouncil.gov.in/sites/default/files/2024-09/circular-no-209-03-2024.pdf)
- [56th GST Council press release](https://gstcouncil.gov.in/sites/default/files/2025-09/press_release_press_information_bureau_0.pdf)
- [Circular 92/11/2019-GST](https://gstcouncil.gov.in/sites/default/files/2024-06/circular-cgst-92.pdf)
- [Notification 13/2017-Central Tax (Rate)](https://gstcouncil.gov.in/sites/default/files/2024-02/13-reverse_charge-cgst-01.04.2019-revised.pdf)
- [Income-tax Act, 2025 copy](https://a2ztaxcorp.net/wp-content/uploads/2026/04/IT_Act_2025_with_index.pdf)
- [Legal Metrology Act, 2009](https://prsindia.org/files/bills_acts/acts_parliament/2009/the-legal-metrology-act,-2009.pdf)
- [Ministry of MSME memorandum on traders](https://udyamregistration.gov.in/docs/OM_regarding_inclusion_of_Traders02072021.pdf)

### Product documentation

- [MaterialBill tile billing](https://materialbill.in/blog/tiles-billing-software)
- [Gully System tinter and base stock](https://www.gullysystem.com/product/paint-dealer-management-software/tinter-and-base-stock)
- [Billman hardware](https://billman.in/industries/hardware)
- [TallyPrime units of measurement](https://help.tallysolutions.com/units-of-measurement/)

### Secondary

- [Notification 14/2025-Central Tax (Rate) summary](https://gst.taxbykk.com/gst-library/centre-gst-law/cgst-notifications-rate/14-2025/)
- [Circular 251/08/2025 text](https://taxcode.in/circular-no-251-08-2025-gst-dated-12-09-2025/)
- [57th GST Council update](https://www.dhruvaadvisors.com/wp-content/uploads/2026/11/57th-GST-Council-Meeting.pdf)
- [Notification 25/2024-Central Tax summary](https://gst.taxbykk.com/gst-library/centre-gst-law/cgst-notifications-general/25-2024/)
- [E-invoice coverage](https://taxguru.in/goods-and-service-tax/gst-invoice-october-2026-rs-5-crore-coverage-30-day-irn-reporting-rule.html)
- [IGST section 10](https://taxguru.in/goods-and-service-tax/section-10-igst-act-2017-place-supply-goods.html/comment-page-1/)
- [Improvement notices under legal metrology](https://www.scconline.com/blog/post/2026/07/01/government-introduces-improvement-notice-mechanism-under-legal-metrology-act/)
