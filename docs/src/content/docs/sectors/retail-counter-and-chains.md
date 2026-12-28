---
title: "Retail counters and chains"
description: "Sector pack for kirana stores, supermarkets, apparel, footwear, electronics, mobile, stationery and gift shops, as single counters, owned chains or franchises."
sidebar:
  order: 1
---

[pack] SEC-RET requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. See [operation owners](#what-the-pack-contains) for [module: trade], [module: inventory], [module: point of sale]. Apply the [layer map](/product/layer-map/) across channels.

This page specifies the retail sector pack. A sector pack is configuration on the shared finance core: it never changes the kernel. The law is stated as on 27 December 2026. Statutory numbers are rule-pack parameters; the values shown are the current ones with their claim ids.

Terms used on this page:

| Term | Meaning |
|---|---|
| Counter or till | One billing point with its own cash drawer |
| Shift | One cashier's session on a counter, from opening float to closing count |
| Tender | A way of paying: cash, UPI, card, voucher, credit |
| Udhaar | Goods given on credit to a known customer and collected later |
| MRP | Maximum retail price marked on a packaged commodity |
| MDR | Merchant discount rate: the fee the acquirer deducts from a card or UPI receipt |
| Breakage | The value of vouchers or points that are never redeemed |
| Shrinkage | Stock shown by the books but not found on count |

## Who this covers

The sizes and staffing below are common practice, not sourced. They are design assumptions for templates.

| Sub-type | Typical structure | Who keeps the books | Accountant visits | What is different |
|---|---|---|---|---|
| Kirana and general store | One counter, owner-run | Owner or family member | Monthly or quarterly | Loose goods, udhaar, composition scheme common |
| Supermarket | One to many stores, several counters | In-house accountant | Weekly to monthly | Barcodes, scales, schemes, loyalty, shrinkage |
| Apparel and footwear | Single shop or chain | Accountant or outside firm | Monthly | Rate depends on sale value per piece or pair; sizes, colours, exchanges, season stock |
| Electronics and mobile | Shop, chain or brand franchise | Accountant | Weekly to monthly | Serial or IMEI tracking, high ticket values, exchange of old goods, brand claims |
| Stationery and gift | One or two counters | Owner | Quarterly | Mix of nil-rated and taxed goods, seasonal peaks |
| Owned chain | Head office, stores, sometimes a warehouse | Head office team | Continuous | Stock transfers, store-wise profit, central purchase |
| Franchised chain | Brand owner and separate franchisee businesses | Each keeps its own books | Varies | Royalty, fees and supplies between separate entities |

## How money moves

~~~mermaid
flowchart TD
  O["Open shift with float"] --> B["Bill at counter"]
  B --> T["Cash, UPI, card, voucher, credit"]
  T --> C["Close shift and count"]
  C --> S["Daily sales summary posted"]
  S --> D["Cash deposited and settlements matched"]
  P["Purchase from distributor"] --> R["Goods received and bill booked"]
  R --> B
  S --> M["Month end: count stock, claims, GST returns"]
  D --> M
~~~

| Finance event | Source document | How often | Who does it |
|---|---|---|---|
| Counter sale | Tax invoice, bill of supply or invoice-cum-bill of supply | Every sale | Cashier |
| Sale return or exchange | Credit note and new invoice | Daily | Cashier; approval if the entity sets it [decision SWEEP-SEC4-1] |
| Shift close | Counter-wise cash count against expected tender totals (`S-RET-041`) | Each shift | Cashier and supervisor |
| Cash deposit | Deposit slip | Daily or a few times a week | Manager |
| UPI and card settlement | Acquirer or aggregator settlement report | Daily | Accountant or agent |
| Udhaar collection | Receipt | Daily | Cashier or owner |
| Distributor purchase | Supplier invoice, scheme free goods | Several times a week | Store keeper, accountant |
| Supplier scheme, damage and rate claims | Claim sheet and supplier credit note (`08-085`) | Weekly to monthly | Accountant |
| Store transfer | Delivery challan or tax invoice | As needed | Warehouse or store |
| Stock count | Count sheet and adjustment | Rolling or periodic | Store staff; approval by the owner if the entity sets it [decision SWEEP-SEC4-1] |
| Royalty and franchise dues | Royalty statement | Monthly | Franchisor and franchisee |
| GST returns | Books | Monthly or quarterly | Accountant |

## Masters and documents

### Extra master fields

| Master | Fields the pack adds |
|---|---|
| Item | Barcodes (several per item); MRP by batch or purchase lot; price is tax-inclusive or not; HSN; rate rule (flat, or by sale value per piece or pair); unit and weighed-item flag with scale look-up code; variant (size, colour); serial or IMEI tracking flag; batch and expiry flag; retail-sale-price valuation flag; loyalty eligibility; non-returnable flag |
| Customer | Mobile number; credit allowed, limit and days; loyalty account; consent record for messages; GSTIN for business buyers |
| Distributor | Scheme terms; claim contact; return window; micro or small status (see [wholesale](/sectors/wholesale-and-distribution/)) |
| Store | GST registration covering it; FSSAI number; counters; default cash float; franchise or owned |
| Counter | Invoice series; tender accounts; scale and printer settings |
| Tender | Clearing account; acquirer; expected settlement days; fee rule |
| Scheme | Type, qualifying items, dates, free quantity or discount, who bears it |

### Documents and what must print

| Document | When | Must print |
|---|---|---|
| Tax invoice | Taxable supply by a regular taxpayer | Rule 46 particulars (`01-064`), a serial of at most sixteen characters unique for the year (`S-RET-014`), HSN digits by turnover (`S-RET-016`), buyer details at or above the parameter value (`S-RET-013`) |
| Bill of supply | Exempt goods, or composition taxpayer | Rule 49 particulars (`01-066`); for composition the declaration at the top (`S-RET-010`) |
| Invoice-cum-bill of supply | Taxed and exempt goods on one bill to an unregistered buyer | `11-002` |
| Daily consolidated invoice | Small supplies for which no invoice was given | `S-RET-015` |
| Credit note | Return, price reduction or excess tax | Link to the original invoice or invoices (`01-069`) |
| Receipt voucher | Advance for an order | `01-066`, `01-065` |
| Delivery challan | Movement that is not a supply, such as a transfer within one registration | `01-068` |
| Gift voucher | Sale of a voucher | Value, validity, terms. It is not a tax invoice |
| Shift report | Shift close | Counter, cashier, float, sales by tender, paid-outs, counted cash, difference |

Food sellers must also print the FSSAI number on bills (`S-RET-032`). The maximum retail price is a ceiling: a bill that charges more for a packaged item raises a check at level ask for a reason that shows the breach (`S-RET-028`), because the ceiling protects the buyer; the entity may raise it. [decision SWEEP-SEC4-22]

## Accounting treatment

### Chart-of-accounts overlay

The pack enables the Retail chain overlay described in [chart of accounts](/core/chart-of-accounts/) (till by outlet, cash in transit, card and UPI clearing, returns) and adds or enables the following.

| Account | Core group | Note |
|---|---|---|
| Till cash, one per counter | Liquidity | Specialises the main till role |
| Cash in transit | Clearing | Cash sent to bank, not yet credited |
| UPI clearing and card clearing, one per acquirer | Clearing | Must return to zero on matching |
| Trading stock | Inventories | Perpetual from the stock module or feed, or periodic |
| Gift voucher liability | Liabilities | Enables the voucher liability role |
| Loyalty points liability | Liabilities | New |
| Customer advances | Liabilities | Enables the existing role |
| Sales by tax class | Income | One account with tax class as a dimension is also allowed |
| Sales returns | Income, contra | |
| Voucher and points breakage | Other income | New |
| Payment acceptance fees | Expenses | MDR and aggregator fees |
| Cash short and over | Expenses | New, by cashier |
| Shrinkage, damage and expiry loss | Expenses | Enables stock write-down and expiry loss roles |
| Supplier rebates and scheme income | Purchases, contra | Enables vendor rebates |
| Supplier claims receivable | Other current assets | New, aged separately |
| Composition levy expense and payable | Expenses, liabilities | Composition taxpayers only |
| Royalty expense or royalty income | Expenses, income | Franchise only |

### Stock and revenue norms

- Stock is carried at the lower of cost and net realisable value, using first-in first-out or weighted average where items are interchangeable (`04-052`, `04-054`).
- The retail method, selling price less the normal margin, may be used for convenience where its result approximates cost (`15-129`). The entity chooses it per category.
- Revenue on a counter sale is recognised when the goods are handed over. An advance is a liability until then (`08-187`).
- Where Ind AS applies, award points that give a material right take a share of the sale price (`S-RET-037`), and expected breakage is recognised in line with redemptions (`S-RET-038`). Treatment for businesses on the older Accounting Standards is a policy choice to be confirmed by the accountant.
- Selling prices include tax. The tax inside an inclusive price is backed out as inclusive value × rate ÷ (100 + sum of rates) (`11-005`).

### Dimensions and cost centres

Store, counter, shift, cashier, salesperson, product category and channel. Every income, stock and tender line carries the store; a line without one takes the entity's default, else is left blank, with an exception. [decision SWEEP-SEC4-23]

### Worked journals

Amounts are illustrations. The stores below are regular taxpayers with intra-state supply unless stated. Fee and royalty percentages are examples, not parameters.

**J1. Day's sales summary.** Taxable value ₹40,000 at 5%, ₹20,000 at 18%, exempt ₹5,000. Tenders: cash ₹30,600, UPI ₹25,000, card ₹10,000, udhaar ₹5,000.

| Account | Debit | Credit |
|---|---|---|
| Till cash | ₹30,600 | |
| UPI clearing | ₹25,000 | |
| Card clearing | ₹10,000 | |
| Customer (udhaar) | ₹5,000 | |
| Sales 5% | | ₹40,000 |
| Sales 18% | | ₹20,000 |
| Sales exempt | | ₹5,000 |
| Output CGST | | ₹2,800 |
| Output SGST | | ₹2,800 |
| **Total** | **₹70,600** | **₹70,600** |

**J2. Cost of the day's sales** from the stock feed.

| Account | Debit | Credit |
|---|---|---|
| Cost of goods sold | ₹52,000 | |
| Trading stock | | ₹52,000 |

**J3. Card settlement.** Fee at 0.90% of ₹10,000 with 18% tax on the fee as billed by the acquirer.

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹9,893.80 | |
| Payment acceptance fees | ₹90.00 | |
| Input CGST | ₹8.10 | |
| Input SGST | ₹8.10 | |
| Card clearing | | ₹10,000.00 |
| **Total** | **₹10,000.00** | **₹10,000.00** |

**J4. Shift close.** Expected cash ₹30,600, counted ₹30,450. ₹28,450 goes to the bank and ₹2,000 stays as float.

| Account | Debit | Credit |
|---|---|---|
| Cash short and over | ₹150 | |
| Cash in transit | ₹28,450 | |
| Till cash | | ₹28,600 |
| **Total** | **₹28,600** | **₹28,600** |

**J5. Gift voucher sold, later used.** A ₹2,000 voucher, supply not yet known, then used on goods of ₹2,360 including 18%.

| Event and account | Debit | Credit |
|---|---|---|
| Sale: Till cash | ₹2,000 | |
| Sale: Gift voucher liability | | ₹2,000 |
| Use: Gift voucher liability | ₹2,000 | |
| Use: Till cash | ₹360 | |
| Use: Sales 18% | | ₹2,000 |
| Use: Output CGST | | ₹180 |
| Use: Output SGST | | ₹180 |
| **Total** | **₹4,360** | **₹4,360** |

**J6. Voucher lapses unused** (₹500). No tax, because nothing is supplied (`11-059`).

| Account | Debit | Credit |
|---|---|---|
| Gift voucher liability | ₹500 | |
| Voucher breakage income | | ₹500 |

**J7. Sale that earns points (Ind AS example).** Invoice ₹11,800 including 18%; points have a stand-alone value of ₹200. The allocation to points is ₹10,000 × 200 ÷ 10,200 = ₹196.08. Tax is charged on the invoice value.

| Account | Debit | Credit |
|---|---|---|
| Till cash | ₹11,800.00 | |
| Sales 18% | | ₹9,803.92 |
| Loyalty points liability | | ₹196.08 |
| Output CGST | | ₹900.00 |
| Output SGST | | ₹900.00 |
| **Total** | **₹11,800.00** | **₹11,800.00** |

When the points are used, ₹196.08 moves from the liability to sales. On the redemption bill, points the shop itself bears are shown by default as a discount on the invoice, which lowers the taxable value (`S-RET-047`). Points paid for by someone else, such as a bank or a mall, are a tender and do not lower it. No circular on own points was found, so the choice is a setting for the accountant.

**J8. Return of goods** sold for ₹1,180 including 18%, cost ₹750, refunded in cash.

| Account | Debit | Credit |
|---|---|---|
| Sales returns | ₹1,000 | |
| Output CGST | ₹90 | |
| Output SGST | ₹90 | |
| Trading stock | ₹750 | |
| Till cash | | ₹1,180 |
| Cost of goods sold | | ₹750 |
| **Total** | **₹1,930** | **₹1,930** |

**J9. Distributor purchase with 10 free on 100.** 100 units billed at ₹50 and 10 free, 5%. The 110 units carry ₹5,000 of cost.

| Account | Debit | Credit |
|---|---|---|
| Trading stock | ₹5,000 | |
| Input CGST | ₹125 | |
| Input SGST | ₹125 | |
| Distributor payable | | ₹5,250 |
| **Total** | **₹5,250** | **₹5,250** |

**J10. Year-end incentive as a financial credit note** (no tax) of ₹1,000. No input credit reversal arises from such a note (`01-341`).

| Account | Debit | Credit |
|---|---|---|
| Distributor payable | ₹1,000 | |
| Supplier rebates | | ₹1,000 |

**J11. Post-sale discount as a GST credit note** of ₹500 plus 5%. The supplier can reduce its tax only when the recipient reverses the credit (`S-RET-024`).

| Account | Debit | Credit |
|---|---|---|
| Distributor payable | ₹525 | |
| Supplier rebates | | ₹500 |
| Input CGST | | ₹12.50 |
| Input SGST | | ₹12.50 |
| **Total** | **₹525** | **₹525** |

**J12. Udhaar collected** by UPI.

| Account | Debit | Credit |
|---|---|---|
| UPI clearing | ₹5,000 | |
| Customer (udhaar) | | ₹5,000 |

**J13. Shrinkage found on count.** Cost ₹3,000 of 18% goods; the input credit is reversed (`04-388`).

| Account | Debit | Credit |
|---|---|---|
| Shrinkage loss | ₹3,540 | |
| Trading stock | | ₹3,000 |
| Input CGST (reversal) | | ₹270 |
| Input SGST (reversal) | | ₹270 |
| **Total** | **₹3,540** | **₹3,540** |

**J14. Transfer to a store under another state's registration.** Stock at cost ₹80,000, tax invoice value ₹1,00,000 at 18%. One legal entity, so no sale or purchase appears.

| Account (store dimension) | Debit | Credit |
|---|---|---|
| Trading stock, receiving store | ₹80,000 | |
| Input IGST, receiving registration | ₹18,000 | |
| Trading stock, sending store | | ₹80,000 |
| Output IGST, sending registration | | ₹18,000 |
| **Total** | **₹98,000** | **₹98,000** |

Where branches keep balancing accounts, the engine adds inter-branch lines as in [organisation patterns](/multi-entity/patterns/).

**J15. Composition tax for a quarter** on ₹12,00,000 of taxable turnover at 1%.

| Account | Debit | Credit |
|---|---|---|
| Composition levy expense | ₹12,000 | |
| Composition levy payable | | ₹12,000 |

**J16. Franchisee books royalty** of ₹80,000 plus 18%, with tax deducted at 10% on the value without GST (`02-040`, `11-064`).

| Account | Debit | Credit |
|---|---|---|
| Royalty expense | ₹80,000 | |
| Input CGST | ₹7,200 | |
| Input SGST | ₹7,200 | |
| TDS payable | | ₹8,000 |
| Franchisor payable | | ₹86,400 |
| **Total** | **₹94,400** | **₹94,400** |

## GST

### Rates

Rates come from parameter `gst.rate` by HSN, sale value and date. Values on 27 December 2026 for goods a retailer commonly sells:

| Goods | Rate | Claim |
|---|---|---|
| Apparel up to ₹2,500 per piece | 5% | `S-RET-001` |
| Apparel above ₹2,500 per piece | 18% | `S-RET-003` |
| Footwear up to ₹2,500 per pair | 5% | `S-RET-002` |
| Footwear above ₹2,500 per pair | 18% | `S-RET-044` |
| Mobile phones (heading 8517) | 18% | `S-RET-004` |
| Televisions, air-conditioners, dishwashers | 18% | `S-RET-005` |
| Hair oil, shampoo, soap bars, toothpaste | 5% | `S-RET-007` |
| UHT milk; packed and labelled paneer | Nil | `S-RET-008` |
| Exercise books, notebooks, pencils, sharpeners, erasers | Nil | `S-RET-006` |

The list is not the rate master. The pack loads the full schedules and never infers a rate from a category name. For apparel and footwear the rate is decided line by line from the sale value of one piece or pair, after discounts shown on the invoice (discounts recorded on the invoice are outside value, `01-047` (`S-RET-047`), so the threshold is tested after them). No official text says how to split one price for a set. The pack asks for piece prices, and without them treats a true set as one article, with a check at level warn.

Pan masala and specified tobacco goods are valued at the retail sale price less tax from 1 February 2026 (`S-RET-009`). [core] The tax engine treats their rate and valuation as separate parameters.

### Registration type

| Point | Rule |
|---|---|
| Composition ceiling | ₹1.5 crore of preceding-year turnover; ₹75 lakh in the listed states (`01-012`) |
| Composition rate for traders | 1% in total on turnover of taxable supplies (`S-RET-011`, `01-014`) |
| No tax collection and no input credit | `01-015` |
| No inter-state outward supply | `S-RET-012` |
| Returns | Quarterly CMP-08 by the 18th of the next month (`01-169`); annual GSTR-4 by 30 June (`01-170`) |

### Documents and e-invoice

| Point | Rule |
|---|---|
| E-invoice | Turnover above ₹5 crore in any year from 2017-18 (`07-130`, `01-076`); business-to-business and exports, not consumer sales (`13-410`) |
| Self-invoices on the portal | From 1 January 2027 for reverse-charge purchases from unregistered persons and import of services (`S-RET-039`) |
| 30-day reporting limit | Turnover of ₹10 crore and above (`01-103`) |
| Dynamic QR code on consumer invoices | Turnover above ₹500 crore (`01-086`); the code carries the payment details (`01-090`) |
| E-way bill | Goods movement above ₹50,000, including transfers (`01-110`). State thresholds and exemptions are dated parameters. Delhi, for example, asks for none up to ₹1 lakh within Delhi, or on an invoiced sale to an unregistered end consumer (`S-LGS-062`) |

### Reverse charge, exemptions and credit

- A retailer meets reverse charge on notified services such as road freight (`11-104`), and on rent of shop or other non-residential property taken from an unregistered person (`01-073`); composition taxpayers are excluded from the rent entry (`01-269`). The tax engine decides it; the pack adds nothing.
- Credit is blocked for goods lost, stolen, destroyed, written off, or given as gifts or free samples (`04-388`). Free samples given without consideration are not a supply (`11-008`).
- A buy-one-get-one offer is two goods for one price, and the supplier keeps the credit (`S-RET-026`).
- The GST Council has recommended relaxing the block for free samples and expired goods (`S-RET-040`). A Bill covering expired goods destroyed where a law requires it passed the Lok Sabha on 24 December 2026 (`S-RET-046`). Parliament approved it on 28 December 2026, to apply from 1 April 2027 (`S-LGS-058`). Assent was not found; keep the block until a commenced provision exists.

### Vouchers, schemes and discounts

- A pre-paid instrument recognised by the RBI used as a voucher is money; the voucher itself is not a supply (`S-RET-036`). The underlying goods are taxed (`11-056`).
- The old separate time-of-supply rule for vouchers was removed from 1 October 2025 (`S-RET-021`) (`S-LGS-064`).
- A discount recorded on the invoice is outside value. For a later discount, from 1 November 2026 the supplier needs a credit note and the recipient must reverse the credit (`S-RET-024`, `S-RET-025`) (`S-LGS-001`, `S-LGS-004`). The amendment has no transition rule for supplies made before that date. By default a note dated from 1 November 2026 follows the present rule, and a check at level warn flags an older supply that had no prior agreement.

### Place of supply and counter sales

A counter sale where goods are handed over in the store is normally intra-state. Goods shipped to a consumer in another state are inter-state, and large consumer invoices above ₹1 lakh are reported one by one (`01-151`). Ship-to address therefore decides the tax type on delivered sales.

### Effect on GSTR-1 and GSTR-3B

| Books fact | GSTR-1 | GSTR-3B |
|---|---|---|
| Consumer sales, intra-state and smaller inter-state | Table 7, consolidated by rate, net of returns (`13-282`) | Outward taxable supplies |
| Large inter-state consumer invoices | Table 5 (`11-042`) | Outward; inter-state unregistered in 3.2, which is filled from GSTR-1 and not editable (`07-156`) |
| Sales to registered buyers and their credit notes | Table 4 and 9B (`11-043`) | Outward |
| HSN summary, split B2B and B2C | Table 12 (`01-031`) | None |
| Document series used and cancelled | Table 13 (`01-258`) | None |
| Purchases from composition suppliers and exempt goods | None | Section 5 (`11-126`) |
| Shrinkage, gifts, samples | None | Reversal in 4(B)(1) (`01-154`) |

Ordinary due dates: GSTR-1 on the 11th, or the 13th after the quarter (`01-140`); GSTR-3B on the 20th, or the 22nd or 24th after the quarter by state (`01-144`). Quarterly filing with monthly payment is open up to ₹5 crore (`01-016`).

## Income tax and other levies

| Topic | Rule on 27 December 2026 |
|---|---|
| Presumptive business income | Section 58 (old 44AD, with 44ADA and 44AE in the same table) (`S-RET-049`): resident individual, HUF or firm other than an LLP, turnover up to ₹2 crore, or ₹3 crore where cash receipts are within 5%; 6% on qualifying bank and online receipts, 8% on the rest (`02-126`). Exclusions apply |
| Tax audit | Section 63 (old 44AB): business turnover above ₹1 crore, or ₹10 crore where cash receipts and payments are each within 5% (`02-130`, `02-366`) |
| Cash received | Section 186 (old 269ST): no receipt of ₹2 lakh or more in cash from one person in a day, for one transaction or for one occasion (`02-137`, `11-093`) |
| Cash paid for expenses | Payments above ₹10,000 per payee per day by non-qualifying modes are disallowed; ₹35,000 for goods carriage operators (`02-139`) |
| Electronic payment facility | Business turnover above ₹50 crore must offer prescribed electronic modes (`02-279`) |
| Collection at source on luxury goods | Section 394 (old 206C(1F)): 1% where consideration for a motor vehicle or notified goods exceeds ₹10 lakh (`02-081`). The list notified in April 2025 includes wrist watches, handbags, shoes, sportswear and home theatre systems (`02-296`). No new list under the 2025 Act was found, and the old one continues where it is not inconsistent (`S-LIT-002`). Whether the base includes GST is unsettled law; `tcs.base` includes it by default, with a check at level warn (`S-LIT-007`) |
| PAN on large sales | Rule 159: PAN is quoted on a sale above ₹2,00,000 per transaction, or Form 97 by a person without PAN who is not a company or firm (`S-LIT-028`) |
| Royalty paid by a franchisee | Section 393 (old 194J): 10% above ₹50,000 in the year, subject to who must deduct (`02-040`, `02-021`) |
| Commission paid | Section 393 (old 194H): 2% above ₹20,000 (`02-025`) |
| Shop rent paid | Section 393 (old 194I): 10% on land or building, 2% on machinery and equipment, where rent exceeds ₹50,000 a month, subject to who must deduct (`02-027`) |

State levies such as professional tax, shop registration fees and local trade licences are handled by the state content of the India pack and are not specified here.

## Licences, registers and regulators

| Item | What the software does |
|---|---|
| FSSAI registration or licence for food sellers | Stores number, category, status and fee-paid-up period, and prints the number (`S-RET-032`) (`S-RST-050`). Licences and registrations issued from 1 April 2026 do not expire and need no renewal, though fees are still paid (`S-RET-045`). For a licence issued earlier the date printed on it is kept and reminded. Bands from 1 April 2026: registration up to ₹1.5 crore, state licence up to ₹50 crore, central above (`08-204`, `08-205`, `08-206`, `08-207`) |
| Weighing scales | Register of scales with last and next verification date. Beam scales and counter machines 24 months; other weights and measures 12 months (`S-RET-031`) |
| Packaged goods price | MRP ceiling checked at level ask for a reason, and revised lower price after a tax cut checked at level warn (the entity may raise either) [decision SWEEP-SEC4-22]; no alteration of MRP (`S-RET-028`, `S-RET-029`, `S-RET-030`). A shop that packs loose goods into its own packets is a packer: its label carries name and address, commodity, net quantity, price and date (`S-RET-048`) |
| GST stock account | Opening, receipt, supply, loss, gift and balance, except composition taxpayers (`S-RET-017`) |
| Edit log | Every edit and deletion in electronic records (`S-RET-018`) |
| Retention | 72 months from the annual return due date under GST (`S-RET-019`) |
| Composition signboard | Declaration at every place of business (`S-RET-010`) |

## Branches, chains and franchises

See [organisation patterns](/multi-entity/patterns/), patterns 1, 2, 13, 14 and 18.

| Arrangement | Money treatment |
|---|---|
| Stores of one entity, one registration | Stores are branch tags. Transfers are stock moves with a delivery challan, no tax |
| Stores in several registrations | Transfers are taxable supplies between distinct persons (`01-048`) with valuation as in rule 28 (`S-RET-020`) |
| Franchisee-owned, franchisee-run | Franchisee books its own sales. Franchisor books supplies, fees and royalty. Royalty follows the agreed base (`08-168`, `08-197`) |
| Company-owned, franchisee-run | Who books the sale depends on who is principal under the contract. The franchisee then earns a commission |
| Franchisee-owned, company-run | The company earns a management fee |
| Joining fee and deposits | Refundable deposits are liabilities. A joining fee is released only as the promised obligations are met |

GST on franchise fees and royalty is charged on the franchisor's invoice; the intellectual property entry shows 18%, but classification of a particular agreement needs review (`01-276`, `12-031`).

## Reports

| Report | Question it answers | How often |
|---|---|---|
| Shift and day close | Is any till short? | Each shift |
| Tender reconciliation | Which UPI or card money has not reached the bank? | Daily |
| Store-wise sales and margin (`08-079`) | Which store and category earn? | Daily, monthly |
| Udhaar ageing and collection | Who owes, how long? | Weekly |
| Supplier claim ageing | Which schemes and damage claims are unpaid? | Weekly |
| Shrinkage by store and category | Where is stock disappearing? | Monthly |
| Negative margin and below-cost bills | Which bills lost money, and who approved? | Daily |
| Price above MRP exceptions | Was anything billed above MRP? | Daily |
| Non-moving and near-expiry stock | What must be returned or cleared? | Weekly |
| Voucher and points liability | What is still owed to customers? | Monthly |
| GST summary and return working (`08-080`) | What is payable? | Monthly |
| Franchise royalty statement | What is due on the agreed base? | Monthly |

## Pain points and tools in use

- Unreliable connectivity can stop billing (`07-055`). This is a reported difficulty, not a measured rate.
- Users report retyping long invoices (`07-049`) and want e-way bills inside the billing flow (`07-016`).
- Retail products in use offer till-wise reports (`08-079`), franchise and owned outlets (`08-197`), multi-mode counter payment (`S-RET-042`) and scale labels (`S-RET-043`). This page does not compare them.

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| Retail chart and tender clearing accounts | [core] · sector configuration | Chart overlay | Day one |
| Counter billing, shifts, returns | [core] [module: point of sale] | Field definitions, document template | Day one |
| External point-of-sale summary | [core] | File map (daily sales summary feed) | Day one |
| Inclusive price, value-slab rate, MRP ceiling | [core] · India statutory pack, sector configuration | Rule-pack parameter | Day one |
| Invoice, bill of supply, composition prints, FSSAI print | [core] · India statutory pack, sector configuration | Document template | Day one |
| UPI and card settlement matching | [core] | File map, report | Day one |
| Udhaar ledger and reminders | [core] | Report, job template | Day one |
| Distributor schemes, free goods, claims | [core] [module: trade] · sector configuration | Account bindings, register | Day one |
| Barcode and scale barcode | [module: inventory] | Field definitions, file map | Day one |
| Stock count and shrinkage with credit reversal | [core] [module: inventory] · India statutory pack | Account bindings | Day one |
| Gift vouchers and loyalty | [core] [module: trade] · sector configuration | Account bindings, register | Next |
| Store transfers across registrations | [core] [module: inventory] · India statutory pack | Account bindings, document template | Next |
| Scale verification and licence reminders | [core] · sector configuration | Register | Next |
| Franchise royalty | [core] · sector configuration | Account bindings, report | Later |
| Agent skills: close the day, chase udhaar, raise supplier claims | [core] · sector configuration | Job template | Next |

Related module detail is in [selling, buying and pricing](/domain-specs/trade-cycles/), [inventory](/domain-specs/inventory-core/) and [external sub-ledgers](/core/external-subledgers/).

## Requirements

"Must" marks a requirement. Parameters live in [rule packs](/adaptability/rule-packs/). Checks named here are at the default level and the entity may raise them. When a user, API caller or agent goes on past a check, the override is recorded and shown on the exception list, under the [flexibility principle](/product/flexibility-principle/).

### Billing and tax at the counter

| Id | Requirement | Basis |
|---|---|---|
| SEC-RET-R-001 | A price list must state whether prices include tax. For an inclusive price the system must back out each tax component by the inclusive formula and keep the bill total equal to the price charged. [India] | `11-005` |
| SEC-RET-R-002 | The rate must come from `gst.rate` by HSN, date and, where the schedule requires, sale value per piece or pair. A change of value across the threshold on one line must change only that line. [India] | `S-RET-001`, `S-RET-002`, `S-RET-003`, `S-RET-044` |
| SEC-RET-R-003 | Billing a packaged item above its MRP must raise a check at level ask for a reason, because the ceiling protects the buyer. The check names the item, batch MRP and attempted price and shows the breach. Where the pack in hand shows a higher MRP than the master, the cashier may give that as the reason in one step, and the new MRP is added to the batch for review. [India] [decision SWEEP-SEC4-22] | `S-RET-028` |
| SEC-RET-R-004 | Where a tax reduction has lowered a price, the system must offer the revised price for stock of any packing month, and a higher price is a check at level warn. [India] [decision SWEEP-SEC4-22] | `S-RET-029` |
| SEC-RET-R-005 | The same item at two MRPs must be sold at the MRP of the batch or lot picked. A scanned barcode matching several MRPs must ask the cashier. | `S-RET-030` |
| SEC-RET-R-006 | A tax invoice must ask for the buyer's name, address, delivery address and State when the taxable value is at least `invoice.b2c_details_min`, and on request below it. A missing detail is a check at level warn; the bill goes through with an exception. [India] [decision SWEEP-SEC4-24] | `S-RET-013` |
| SEC-RET-R-007 | Invoice numbers are unique per registration and financial year, with a series per counter allowed; two documents never share a number. A series longer than `invoice.serial_max_length` is a check at level warn that says the law allows a serial of at most sixteen characters (`S-RET-014`), so a number in that series does not meet the rule. Offline counters must receive reserved series so that no number repeats. [India] [decision SWEEP-SEC4-25] | `S-RET-014` |
| SEC-RET-R-008 | A supply below `invoice.small_value_limit` to an unregistered buyer who asks for no invoice may be billed without one, and the system must then produce one consolidated invoice per counter at day close. [India] | `S-RET-015` |
| SEC-RET-R-009 | HSN digits printed must follow turnover: the `hsn.digits` value for the turnover band, with the consumer-invoice relaxation as a setting. [India] | `S-RET-016` |
| SEC-RET-R-010 | A composition registration must issue bills of supply carrying the declaration and charge no tax by default; charging tax, or an inter-state sale, is a check at level warn that shows the consequence for the scheme. [India] [decision SWEEP-SEC4-14] | `S-RET-010`, `01-015`, `S-RET-012` |
| SEC-RET-R-011 | Taxed and exempt lines for an unregistered buyer must print on one invoice-cum-bill of supply. [India] | `11-002` |
| SEC-RET-R-012 | A food store's bills must print the FSSAI number; a missing number is a check at level warn with a clear message, and the bill still prints, with an exception. [India] [decision SWEEP-SEC4-2] | `S-RET-032` |
| SEC-RET-R-013 | E-invoice must be required for business buyers when turnover passes `einvoice.threshold`, and never requested for consumer bills. A bill for a covered buyer with no reference number warns that it is not yet a valid e-invoice; it posts, stays at e-invoice status pending with an exception, and the cashier may instead hold the sale as pending. The reference number comes only from the portal. [India] [decision SWEEP-SEC4-9] | `07-130`, `13-410` |
| SEC-RET-R-014 | A dynamic payment QR must be available as a parameter for taxpayers above `qr.b2c_threshold`. [India] | `01-086`, `01-090` |
| SEC-RET-R-015 | Retail-sale-price valued goods must compute tax from the declared price even when sold below it, and the bill must show the price charged. [India] | `S-RET-009` |
| SEC-RET-R-016 | Billing must work with no network and post each bill once after reconnection, keyed by store, counter and number. | `07-055` |

### Tenders, shifts and settlement

| Id | Requirement | Basis |
|---|---|---|
| SEC-RET-R-017 | A bill may split across tenders. Where the tender total is short of the bill total after round-off, the rest posts as owed by the customer, or to the walk-in customer account with an exception; an excess is given as change or held as a customer advance. [decision SWEEP-SEC4-26] | `S-RET-042` |
| SEC-RET-R-018 | Each counter must open a shift with a float and close it with counted cash by denomination; one shift per counter is open at a time by default. Opening a second is a check at level warn: each bill still belongs to one shift, each shift records only the float it adds, so no cash is counted twice, and where two shifts share a drawer the screen says that the drawer is counted once and a person records whose any difference is, with a reason. [decision SWEEP-SEC4-27] | Design decision: accountability for differences |
| SEC-RET-R-019 | The difference between counted and expected cash must post to cash short and over with cashier and any reason given; above a set limit the default level is warn and it appears on the owner's daily exception list [decision OPUS-12]; the entity may set ask for a reason or ask for approval. Where approval is set, the approver is not the cashier whose drawer it is. From 28 December 2026 the level replaces the default ask for a reason of [decision SWEEP-SEC4-1]. | `S-RET-041` |
| SEC-RET-R-020 | Money paid out from the till must be recorded as an expense or advance with a voucher; closing the shift with a payout not yet recorded is a check at level warn and appears on the owner's daily exception list [decision OPUS-12]. From 28 December 2026 this replaces the default level ask for a reason of [decision SWEEP-SEC4-18]. | `S-RET-041` |
| SEC-RET-R-021 | A cash receipt that would take one person's cash for a day, a transaction or an occasion to the limit in `it.cash_receipt_limit` or more must raise a check at level warn that shows the bar. The test counts split bills together where the customer is identified. [India] [decision SWEEP-SEC4-5] | `02-137` |
| SEC-RET-R-022 | Each UPI and card receipt must carry the provider reference and remain in clearing until matched to a settlement line. A missing reference is a check at level warn. [decision SWEEP-SEC4-28] | Design decision: deposit must never book a second sale |
| SEC-RET-R-023 | Settlement matching must book fees and tax on fees from the provider's invoice and leave short or unmatched items in an exception queue. | `08-096` |
| SEC-RET-R-024 | The system must not add a surcharge for debit card payment by itself. A user who adds one sees a check at level warn that states the RBI advice. [India] | `S-RET-034` |
| SEC-RET-R-025 | Debit card fee checks must use `mdr.debit.cap` by merchant turnover and acceptance type; a UPI fee rule must stay off until a dated parameter switches it on, and a UPI fee found on a settlement before that raises an exception. [India] | `S-RET-033`, `S-RET-035` |
| SEC-RET-R-056 | Where UPI is taken on a static QR code or soundbox with no reference per bill, the day's UPI tender total per counter must be compared with the bank or provider credits for that day. A difference stays in UPI clearing as one open item per day, with the credits listed beside the bills, and a credit is never booked as a second sale. | Design decision: small shops take UPI on one static code, so bills cannot be matched one by one |
| SEC-RET-R-057 | A sale financed by a consumer finance company must use a tender per financier with its own clearing account. The loan amount stays in clearing until the financier's payment advice is matched, the down payment follows its own tender, and the dealer's subvention or processing charge and the tax on it are booked from the financier's document and not netted against sales. | Design decision: financed sales of durables and phones settle net and late |
| SEC-RET-R-061 | A daily report must list, by cashier, bills voided, lines removed before payment, price overrides, manual discounts, no-bill refunds and drawer opens without a sale, with counts and value against the store average. | `S-RET-018`; Design decision: these are the common routes of till leakage |

### Returns, exchanges and credit

| Id | Requirement | Basis |
|---|---|---|
| SEC-RET-R-026 | A return must reference the original bill where found and use its rate and price. A return without a bill asks for a reason (level: ask for a reason); the entity may limit the refund to a voucher or set ask for approval. Where approval is set, the approver is not the person who raised the refund. [decision SWEEP-SEC4-1] | `01-069` |
| SEC-RET-R-027 | After the date set by `gst.cn_cutoff` the refund is given by default as a credit note without tax; a tax-reducing note is a check at level warn, with the consequence shown before anything is sent. [India] [decision SWEEP-SEC4-15] | `01-070` |
| SEC-RET-R-028 | For a registered buyer, the output tax reduction stays provisional by default until the buyer's reversal is evidenced; taking it earlier is a check at level warn that says the law does not allow the reduction until the buyer has reversed the credit it availed (`S-RET-023`). [India] [decision SWEEP-SEC4-29] | `S-RET-023` |
| SEC-RET-R-029 | An exchange must post as a return and a new sale, netting only the money. | Design decision: rates and HSN differ between the two goods |
| SEC-RET-R-030 | Udhaar must be an open item on the customer, with limit and overdue checks at level warn [decision SWEEP-SEC4-30], and receipts allocated to chosen bills or oldest first. | Design decision: open-item core |
| SEC-RET-R-058 | A customer's udhaar statement must be shareable as a link or message showing bills, receipts and balance. A reminder must check the balance again at the moment it is sent, so that a customer who has paid is not chased, and needs the customer's recorded consent for messages. | `07-043` |

### Schemes, vouchers and loyalty

| Id | Requirement | Basis |
|---|---|---|
| SEC-RET-R-031 | Schemes must be dated rules (item, quantity, value, buyer group) applied before tax, with the discount printed on the bill. | `01-047` |
| SEC-RET-R-032 | Free goods in a buy-X-get-Y offer must reduce stock at cost and carry no credit reversal; goods given away with no purchase must be flagged as gift and reverse credit. [India] | `S-RET-026`, `04-388` |
| SEC-RET-R-033 | A voucher sale must create a liability and no tax; redemption must tax the goods supplied. The same redemption is never counted twice, enforced by the database. A redemption beyond the balance is a check at level warn, and the negative balance shows on the exception list. [decision SWEEP-SEC4-31] | `11-056`, `S-RET-036` |
| SEC-RET-R-034 | Lapsed voucher value moves to income on a dated policy, with no tax; moving it with no dated policy is a check at level warn. [decision SWEEP-SEC4-32] | `11-059` |
| SEC-RET-R-035 | Loyalty accounting must be a setting: allocate at sale (Ind AS) or account at redemption, with the policy named on the statements. | `S-RET-037`, `S-RET-038` |

### Purchases, stock and claims

| Id | Requirement | Basis |
|---|---|---|
| SEC-RET-R-036 | A purchase line must take billed and free quantity; cost must spread over total units received. | Design decision: cost per unit must reflect free goods |
| SEC-RET-R-037 | Claims on suppliers (scheme, damage, expiry, rate difference) must be registered with evidence, aged, and closed against a credit note, replacement or write-off; closing without one is a check at level warn. [decision SWEEP-SEC4-33] | `08-085` |
| SEC-RET-R-038 | A supplier discount after supply must record whether it arrived as a tax credit note or a financial credit note; only the former reverses input credit. [India] | `S-RET-024`, `01-341` |
| SEC-RET-R-039 | A scale barcode must be decoded by a configurable layout (prefix, look-up code, weight or price). Where the decoded item is not weighed, the counter warns and asks the cashier to confirm the item and quantity. [decision SWEEP-SEC4-34] | `S-RET-043` |
| SEC-RET-R-040 | A stock count must freeze the book quantity at a time, accept sales after that time without distorting variance, and warn on a difference before posting, which then appears on the owner's daily exception list [decision OPUS-12]; the entity may set ask for a reason or ask for approval. From 28 December 2026 the level replaces the default ask for a reason of [decision SWEEP-SEC4-1]. | Design decision: sales continue during a count |
| SEC-RET-R-041 | Posting shrinkage, damage, expiry or gift write-off must compute the input credit reversal from the purchase tax of those goods and feed the return. [India] | `04-388`, `01-154` |
| SEC-RET-R-042 | The stock register must give opening, receipt, supply, loss, gift and closing by item for regular taxpayers. [India] | `S-RET-017` |
| SEC-RET-R-043 | Serialised goods must be sold, returned and exchanged by serial or IMEI; a serial not in stock at that store is a check at level warn, and it is marked "not yet received" and shows as an exception. A serial already on a posted sale with no return since is not recorded as sold a second time: that unit is counted once, the line goes through with its serial left to be confirmed, and an exception asks for the return or the right serial. [decision SWEEP-SEC4-7] | `15-050` |
| SEC-RET-R-059 | A distributor's bill must be capturable without retyping: from the supplier's e-invoice data, the purchase lines in GSTR-2B, a spreadsheet, or a photo read by an agent. Each line maps to an item by barcode, supplier item code, or HSN and MRP. An unmapped line goes to a holding item with an exception and does not stop the receipt. The captured lines must add up to the bill total before posting; a difference is a check at level warn. | `07-049` |
| SEC-RET-R-060 | A supplier credit note must be matched to the claim or claims and to the purchase bills it covers. Where the note names no bills, the system proposes that supplier's open claims by scheme, period and amount, and the unmatched part stays open on the claim ageing. A price drop announced by a brand must create a claim for the stock on hand at the drop date, with the quantity or serials counted. | `08-085`; Design decision: credit notes arrive late and without bill references |

### Stores, franchise and compliance

| Id | Requirement | Basis |
|---|---|---|
| SEC-RET-R-044 | A transfer between stores of one registration must issue a delivery challan; between registrations it must issue a tax invoice with rule 28 value. [India] | `01-068`, `S-RET-020`, `01-048` |
| SEC-RET-R-045 | An e-way bill prompt must apply when consignment value passes the state's parameter, including transfers. [India] | `01-110` |
| SEC-RET-R-046 | Stock in transit must be visible as such until the receiving store accepts; shortages raise a variance at that step. | Design decision: responsibility for loss |
| SEC-RET-R-047 | A royalty statement must compute from a versioned contract base (gross or net of GST, returns, discounts) and keep the sales it used. | `08-168` |
| SEC-RET-R-048 | Royalty and commission postings must apply withholding on the value without separately shown GST, using dated sections, rates and thresholds. [India] | `02-040`, `02-025`, `11-064` |
| SEC-RET-R-049 | A sale of notified goods or a motor vehicle above `tcs.luxury_min` must compute collection at source and capture the buyer's PAN. [India] | `02-081`, `02-296` |
| SEC-RET-R-050 | [core] The tax engine must warn when composition turnover nears `composition.ceiling` and when e-invoice, QR, HSN-digit or quarterly-filing limits are approached. [India] | `01-012`, `S-RET-016`, `01-016` |
| SEC-RET-R-051 | A scale past its verification date, or a food licence that is suspended, cancelled or has an unpaid fee, must raise a task; it must not block billing. [India] | `S-RET-031`, `S-RET-032`, `S-RET-045` |
| SEC-RET-R-052 | Every edit, void and deletion of a bill must be logged with user and time; a posted bill is reversed, never removed. [India] | `S-RET-018` |
| SEC-RET-R-053 | A voided or cancelled bill must keep its number and appear in the document summary. [India] | `01-258` |
| SEC-RET-R-054 | Records must be retained for `gst.retention_months` from the annual return due date, longer where a proceeding is open. [India] | `S-RET-019` |
| SEC-RET-R-055 | From the date in `einvoice.self_invoice_from`, covered taxpayers' reverse-charge self-invoices must be routed to the e-invoice portal. [India] | `S-RET-039` |

## Edge cases and scenarios

The levels named here are defaults; the entity may raise them.

| No. | Situation | Treatment |
|---|---|---|
| 1 | Customer returns, after month end, a packet whose batch has since expired. Price ₹525 including 5%, cost ₹400 | Credit note at the original rate: Dr Sales returns 500, Dr Output CGST 12.50, Dr Output SGST 12.50, Cr Cash 525. Dr Trading stock (expired bin) 400, Cr Cost of goods sold 400. Write-off: Dr Expiry loss 420, Cr Trading stock 400, Cr Input CGST 10, Cr Input SGST 10. The return goes into the current period's GSTR-1 |
| 2 | Return in December of a sale made in March of the previous financial year | Time limit passed (`01-070`): no tax reduction. Refund ₹1,180: Dr Sales returns 1,180, Cr Cash 1,180. The goods go back to stock at cost as in J8 |
| 3 | Shirt tagged ₹2,800, discounted on the bill to ₹2,400 | The sale value is after the discount recorded on the invoice, so the 5% slab applies (`S-RET-047`). A discount given later does not change the slab of the posted bill by itself |
| 4 | Old stock carries the higher pre-cut MRP | Offer the reduced price (`S-RET-029`); charging the old price is a check at level warn [decision SWEEP-SEC4-22] |
| 5 | Cashier tries to take ₹2,50,000 cash for a television | Warn that the receipt is barred (`02-137`) and offer other modes; if the user goes on, it posts and shows on the exception list [decision SWEEP-SEC4-5] |
| 6 | UPI shows success at the counter but no settlement arrives | Item stays in UPI clearing, ages into the exception queue. No reversal of the sale until the provider confirms failure; then Dr Customer, Cr UPI clearing |
| 7 | Customer pays twice by UPI for one bill | Second receipt: Dr UPI clearing, Cr Customer advances. Refund later reverses it |
| 8 | Voucher of ₹2,000 used for a ₹1,500 purchase, no cash back | ₹1,500 redeemed with tax on the goods; ₹500 stays as liability |
| 9 | Offline counter and online store sell the last piece | Both bills post; negative stock is flagged for count. No bill is silently deleted |
| 10 | Count finds 5 extra pieces of an item | Reverse the earlier write-off where there is evidence; reversing it without evidence is a check at level warn. The default without evidence is Dr Trading stock, Cr stock gain, with no input credit taken [decision SWEEP-SEC4-35] |
| 11 | Distributor's credit note arrives for a discount on goods already sold | J10 or J11 by type. Margin of the earlier period is not restated; post in the current open period |
| 12 | Composition shop crosses the ceiling mid-year | Warn before the limit. From the date it lapses (`01-015`), new bills are tax invoices; earlier bills of supply stay |
| 13 | Exchange of an old phone against a new one | Record the old phone as a purchase from the customer and the new phone as a sale at full value; net the money. Tax treatment of resale of used goods follows the margin scheme where its conditions are met (`11-020`, `11-021`) |
| 14 | Store transfer received short by two units | Receiving store accepts the actual count; Dr Loss in transit, Cr stock in transit; reverse credit on the lost goods |
| 15 | Bill cancelled after e-invoice | Cancel on the portal within its window (`01-206`), else issue a credit note |

## Not verified and open questions

- How a bill settled with the shop's own loyalty points shows tax, and how points are accounted for outside Ind AS, has no specific official text; the default is an invoice discount borne by the shop. (needs adviser)
- How to split one price for a set of garments when the slab depends on the price of a piece is not stated; the pack asks for piece prices and warns without them. (needs adviser)
- How a discount credited after 1 November 2026 on an earlier supply is treated has no transition rule; the default follows the rule on the date of the note and warns. (needs adviser)
- Whether tax collected at source on notified goods is worked on the price with or without GST is not decided; the default includes GST. (unsettled law)
- State e-way bill limits, shop registration, trade licence and professional tax are dated State settings, and a State without a loaded text shows as not loaded. (State-specific)
- Scale verification periods and the packaged commodity rules come from published consolidations and need a check against the Gazette before reminders are switched on. (needs live access)
- Whether a food licence issued before 1 April 2026 becomes perpetual without a step on the portal is not stated in the FAQ; the printed date is kept until the portal shows otherwise. (needs live access)
- The date and rate of any UPI merchant fee are not fixed, so the fee rule stays off until a dated official notice is loaded. (needs live access)
## Verification

Checked on 27 December 2026. 39 statutory claims were re-opened: 38 confirmed, 1 corrected, 0 unconfirmed. Product and practice claims were not counted. Two claims were added (`S-RET-045`, `S-RET-046`).

No claim figure changed. The following were corrected or added.

- RBI advises, rather than directs in mandatory words, that debit card fees are not passed to customers (`S-RET-034`).
- FSSAI licences issued from 1 April 2026 no longer expire (`S-RET-045`).
- Reverse charge on shop rent from an unregistered person, and tax deduction on rent, were missing.

On 28 December 2026 the open points were taken up again. Rules 5, 7, 28, 46 and 56 were read in the current CBIC text and the points this page uses from them stand. The voucher change, section 58 and rule 159 were read in official text.

## Sources

Claim ids with their exact locators are in the research claims files. Claims numbered 01 to 15 come from the earlier research.

### Primary

- [CGST Act, as on 1 November 2026](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)
- [CGST Rules, 2017, Part A](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)
- [Notification 9/2025-Central Tax (Rate), copy](https://d23z1tp9il9etb.cloudfront.net/download/gstlaw/NOTIFICATION%20NO.%209_2025-CENTRAL%20TAX%20(RATE)1759486688.pdf)
- [56th GST Council press release](https://gstcouncil.gov.in/sites/default/files/2025-09/press_release_press_information_bureau_0.pdf)
- [Circular 92/11/2019-GST](https://gstcouncil.gov.in/sites/default/files/2024-06/circular-cgst-92.pdf)
- [Circular 243/37/2024-GST](https://gstcouncil.gov.in/sites/default/files/2025-01/circular-no-243-2024.pdf)
- [RBI card transaction directions, 2026](https://www.rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=13760)
- [Income-tax Act, 2025 gazette](https://egazette.gov.in/WriteReadData/2025/265620.pdf)
- [Ind AS 115](https://resource.cdn.icai.org/94042indas2025-26-115.pdf)
- [Recommendations of the 57th GST Council](https://gstcouncil.gov.in/sites/default/files/2026-10/press_release.pdf)
- [FSSAI FAQs on the licensing amendment, 2026](https://www.fssai.gov.in/upload/advisories/2026/03/69c6a23234827order_27032026.pdf)

### Product documentation

- [GoFrugal cash hand over](https://community.gofrugal.com/portal/en/kb/gofrugalserveeasy/general/reports/reports-faq/articles/cash-hand-over-day-end-process)
- [TallyPrime point of sale](https://help.tallysolutions.com/point-of-sale-tally/)
- [LithosPOS scale barcodes](https://help.lithospos.com/docs/settings/barcode-scale-label-scale)

### Secondary

- [Legal Metrology (Packaged Commodities) Rules, consolidation](https://www.khaitanco.com/sites/default/files/2026-03/Legal%20Metrology%20(Packaged%20Commodities)%20Rules%202011.pdf)
- [Legal Metrology (General) Rules, consolidation](https://indiacode.ecourtsindia.com/rules/legal-metrology-general-rules-2011-with-amendments-c8332935/)
- [FSSAI order on bill printing, report](https://www.scconline.com/blog/post/2021/06/11/fssai-issues-order-for-mandating-the-mention-of-fssai-license-registration-no-on-the-receipts-and-invoices-by-food-businesses/)
- [Composition scheme guide](https://www.incorpx.io/blog/gst-composition-scheme-benefits-limits)
- [PRS summary of the CGST (Amendment) Bill, 2026](https://prsindia.org/files/bills_acts/bills_parliament/2026/Summary_CGST_(A)_Bill_2026.pdf)
- [UPI fee framework deferred](https://telanganatoday.com/centre-postpones-revised-mdr-framework-for-upi-payments)
- [Circular 251/08/2025 summary](https://taxcode.in/circular-no-251-08-2025-gst-dated-12-09-2025/)
- [57th GST Council report](https://taxguru.in/goods-and-service-tax/57th-gst-council-meeting-key-reforms-registration-itc-refunds-enforcement.html)
