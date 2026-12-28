---
title: "Jewellery"
description: "Sector pack for gold, silver and diamond retailers, bullion dealers, manufacturers and karigar job workers: weight-and-purity billing, metal accounts, old gold, schemes, hallmarking and compliance."
sidebar:
  order: 12
---

[pack] SEC-JWL requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. See [operation owners](#what-the-pack-contains) for [module: inventory], [module: manufacturing], [module: point of sale]. Apply the [layer map](/product/layer-map/) across channels.

Law is stated as on 27 December 2026. Every statutory figure is a rule-pack parameter with an effective date. Amounts and metal rates in the examples are illustrations, not market rates.

Terms used on this page:

- **Purity** or **fineness**: the share of precious metal, in carats or parts per thousand. 22 carat is 916.
- **Fine weight**: gross metal weight multiplied by fineness; the common unit for comparing lots.
- **Gross, stone and net weight**: the whole article, the stones in it, and the metal alone.
- **Making charge**: the labour charge for an article. **Wastage** (VA): extra metal value charged to the customer, or metal lost in manufacture.
- **Karigar**: artisan who makes or repairs jewellery, usually from the jeweller's metal.
- **HUID**: hallmark unique identification number on a hallmarked article.

## Who this covers

| Sub-type | Typical size and structure | Books and accountant |
|---|---|---|
| Neighbourhood gold and silver shop | Single outlet, proprietor or family partnership | Owner or a munim keeps books; accountant monthly (Common practice, not sourced) |
| Showroom chain | Several outlets, company or LLP, some franchised | In-house accounts team; auditor yearly (Common practice, not sourced) |
| Diamond and gemstone retailer | Single or chain; certificate-led stock | Accountant monthly (Common practice, not sourced) |
| Bullion dealer and wholesaler | Few staff, very high value, low margin | Daily position in grams and rupees |
| Manufacturer | Workshop with own staff and outside karigars | Metal account reconciled daily or weekly |
| Karigar or job worker | Individual or small unit; often below registration limits | Simple cash and metal book |

Franchise and multi-outlet patterns are in [Organisation patterns](/multi-entity/patterns/).

## How money moves

~~~mermaid
flowchart LR
  R["Daily metal rate"] --> B["Bill by weight, purity, making"]
  C["Customer advance or scheme"] --> B
  O["Old gold received"] --> B
  B --> T["Cash, UPI, card, bank"]
  O --> RF["Refiner or karigar"]
  RF --> ST["Metal stock in grams and rupees"]
  BU["Bullion supplier or gold loan"] --> ST
  ST --> K["Issue to karigar"]
  K --> FG["Tagged finished jewellery"]
  FG --> B
  T --> M["Month end: GST, TDS, metal tally"]
~~~

| Finance event | Source document | How often | Who |
|---|---|---|---|
| Set the day's rate per fineness | Rate sheet | Daily, sometimes more | Owner or manager |
| Sale | Tax invoice | Many a day | Counter staff |
| Old gold purchase or exchange | Purchase voucher with weighment and purity test | Daily | Counter staff, appraiser |
| Advance or rate booking | Receipt voucher | Daily | Cashier |
| Scheme instalment | Receipt | Monthly per member | Cashier |
| Metal issue to and receipt from karigar | Issue and receipt challan | Daily | Stock keeper |
| Bullion purchase or gold loan drawal | Supplier invoice, lender advice | Weekly | Owner |
| Stock count by weight and tag | Count sheet | Daily for counters, periodic for all (Common practice, not sourced) | Staff |
| GST returns, TDS, anti-money-laundering report | Return and report | Monthly | Accountant |

The trade association publishes indicative per-gram rates by fineness that exclude GST and making charges `S-JWL-051`. A shop's selling rate is its own decision; the platform stores it, it does not fetch and apply a market rate without approval.

## Masters and documents

### Masters beyond the core

| Master | Added fields |
|---|---|
| Item design | Metal, fineness, HSN, making basis (per gram, per piece, percentage), wastage percentage, stone allowed |
| Tag (one physical piece or lot) | Tag number, gross, stone and net weight, fineness, fine weight, stone details and certificate number, HUID, hallmarking charge, karigar, cost, location, status |
| Metal | Metal, fineness grade, fine-weight factor, unit (gram, carat) |
| Daily rate | Metal, fineness, sale rate, old-gold buying rate, effective date and time, approver |
| Customer | PAN or Form 97 reference, identity document for due diligence, address and State, politically exposed flag, scheme memberships |
| Karigar | Registration status, PAN, resident or not, TDS category, permitted loss percentage by work type, metal balance |
| Bullion supplier and lender | Fixed or unfixed pricing terms, loan limit, due date |
| Branch | BIS registration number, hallmarking district flag, state e-way bill rule |

A karigar ledger in current products carries both metal and cash, and records gross weight, touch, melting, net weight, pieces, labour and wastage on receipt `S-JWL-052`.

### Documents and print fields

| Document | Issued or received | Fields that must print or be kept |
|---|---|---|
| Tax invoice | Issued | Core GST fields and HSN digits by turnover (`01-029`); description of each article, net metal weight, purity in carat and fineness, hallmarking charge for hallmarked articles `S-JWL-040`; HUID optional `S-JWL-041`; PAN or Form 97 reference above the limit `S-JWL-021`, `S-JWL-023` |
| Bill of supply | Issued by composition dealers | Core fields (`01-065`) |
| Old gold purchase voucher | Issued to the seller | Seller identity, gross weight, stones removed, tested fineness, fine weight, rate, amount, mode of settlement (Design decision: evidences a purchase that has no supplier invoice) |
| Receipt voucher for advance | Issued | Amount, booked rate and weight if fixed, expiry, refund terms (Design decision: the rate promise must be provable) |
| Scheme passbook or statement | Issued | Instalments, dates, maturity date, bonus terms |
| Delivery challan to karigar | Issued | Serial challan with parties, HSN, weight, value (`01-068`) |
| Karigar receipt | Kept | Weights, fineness, scrap returned, loss, labour |
| Credit note | Issued | Original invoice reference and reason (`01-069`) |
| Sales return or buyback voucher | Issued | Tag, weights, deduction applied, settlement |

## Accounting treatment

### Chart-of-accounts overlay

The library already has Bullion, Finished jewellery, Stock at job worker, Jewellery sales, Job work fees and Job work charges (see [Chart of accounts](/core/chart-of-accounts/)). Add:

| Account | Under |
|---|---|
| Old gold and scrap stock | Inventories |
| Diamonds and stones stock | Inventories |
| Metal loss recoverable from karigars | Other current assets |
| Customer advances, rate fixed | Other current liabilities |
| Customer advances, rate open | Other current liabilities |
| Gold savings scheme liability | Other current liabilities |
| Scheme bonus expense | Other expenses |
| Gold metal loan | Borrowings |
| Metal price gain or loss | Other income or other expenses |
| Making charges income | Revenue from operations |
| Stone sales | Revenue from operations |
| Metal refining charges | Other expenses |

Metal held for customers (repairs, orders with the customer's own gold) is not the shop's stock. It is kept in a memorandum register in grams, with no journal.

### Stock, valuation and revenue

- Stock is held twice: grams by fineness, and rupees. A movement in one never silently derives the other.
- For income tax, inventory is the lower of actual cost and net realisable value under the notified standards, with taxes that brought the goods to their place and condition `S-JWL-034`. Under AS 2 the basis is lower of cost and net realisable value (`04-052`), with first-in-first-out or weighted average where specific identification does not apply (`04-054`). Tagged pieces use specific identification (Design decision: each tag is a distinct item). Last-in-first-out is offered with a warning that it is not accepted for statutory books; the statutory statements are marked. [decision SWEEP-SEC5-34]
- Revenue is recognised on delivery of the article. An advance, even with a fixed rate, is a liability. No GST is due on an advance for goods by a regular taxpayer (`01-043`).
- Dimensions: branch, counter, metal, fineness, karigar, salesperson, scheme.

### Worked journals

Rates used: jewellery and metal 3% `S-JWL-001` and job work 5% `S-JWL-005`, split equally into CGST and SGST for a sale within the State.

**J1. Sale of a 22 carat necklace.** Net 20 g at ₹10,000; wastage ₹16,000; making ₹16,000; stones ₹8,000.

| Account | Debit | Credit |
|---|---:|---:|
| Trade receivable, customer | ₹2,47,200 | |
| Jewellery sales (metal and wastage) | | ₹2,16,000 |
| Making charges income | | ₹16,000 |
| Stone sales | | ₹8,000 |
| Output CGST | | ₹3,600 |
| Output SGST | | ₹3,600 |

The amount exceeds the PAN limit, so PAN or Form 97 is asked for when the invoice is posted. Posting without it warns and raises an exception. [decision SWEEP-SEC5-45]

**J2. Exchange: old gold against J1, balance by UPI.** The old gold is a separate purchase. It does not reduce the taxable value of the new article: the valuation rule taxes goods given partly in exchange at their full open market value `S-JWL-061`.

| Account | Debit | Credit |
|---|---:|---:|
| Old gold and scrap stock | ₹1,00,000 | |
| UPI clearing | ₹1,47,200 | |
| Trade receivable, customer | | ₹2,47,200 |

**J3. Old gold bought outright.** Paid by bank because cash above the limit is not deductible `S-JWL-027`, `S-JWL-028`.

| Account | Debit | Credit |
|---|---:|---:|
| Old gold and scrap stock | ₹95,000 | |
| Bank | | ₹95,000 |

**J4. Rate booking.** Advance received at booking.

| Account | Debit | Credit |
|---|---:|---:|
| Bank | ₹1,00,000 | |
| Customer advances, rate fixed | | ₹1,00,000 |

**J5. Delivery of the booked article** (taxable ₹1,50,000).

| Account | Debit | Credit |
|---|---:|---:|
| Customer advances, rate fixed | ₹1,00,000 | |
| Card clearing | ₹54,500 | |
| Jewellery sales | | ₹1,50,000 |
| Output CGST | | ₹2,250 |
| Output SGST | | ₹2,250 |

**J6. Savings scheme.** Eleven instalments of ₹5,000 are each posted Dr Bank, Cr Scheme liability. At maturity the jeweller adds a ₹5,000 bonus:

| Account | Debit | Credit |
|---|---:|---:|
| Scheme bonus expense | ₹5,000 | |
| Gold savings scheme liability | | ₹5,000 |

Where a scheme runs across a balance sheet date, the bonus earned up to that date is accrued then and not left to maturity.

**J7. Redemption** against a taxable value of ₹60,000.

| Account | Debit | Credit |
|---|---:|---:|
| Gold savings scheme liability | ₹60,000 | |
| Cash | ₹1,800 | |
| Jewellery sales | | ₹60,000 |
| Output CGST | | ₹900 |
| Output SGST | | ₹900 |

Treating the bonus as a payment keeps GST on the full value. Showing it as an invoice discount would lower the taxable value; which is right depends on the scheme terms, so the accountant decides it once per scheme (see "Not verified and open questions").

**J8. Issue of 100 g fine gold to a karigar**, cost ₹9,000 a gram.

| Account | Debit | Credit |
|---|---:|---:|
| Stock at job worker | ₹9,00,000 | |
| Bullion | | ₹9,00,000 |

**J9. Receipt from the karigar.** Ornaments contain 97 g fine, 1 g comes back as scrap, 1.5 g is allowed loss and 0.5 g is excess loss charged to the karigar. Labour ₹40,000 with GST ₹2,000; tax deducted at 1% of labour for an individual above the threshold `S-JWL-031`.

| Account | Debit | Credit |
|---|---:|---:|
| Finished jewellery (97 g, 1.5 g normal loss and labour) | ₹9,26,500 | |
| Old gold and scrap stock | ₹9,000 | |
| Metal loss recoverable from karigar | ₹4,500 | |
| Input CGST | ₹1,000 | |
| Input SGST | ₹1,000 | |
| Stock at job worker | | ₹9,00,000 |
| Karigar payable | | ₹41,600 |
| TDS payable | | ₹400 |

**J10. Refining.** Old gold costing ₹19,00,000 goes to a refiner and returns as bar; charge ₹2,000 plus 5% GST.

| Account | Debit | Credit |
|---|---:|---:|
| Bullion | ₹19,02,000 | |
| Input CGST | ₹50 | |
| Input SGST | ₹50 | |
| Old gold and scrap stock | | ₹19,00,000 |
| Refiner payable | | ₹2,100 |

**J11. Gold metal loan with price open.** 1,000 g drawn at ₹9,000; rate ₹9,200 at month end.

| Account | Debit | Credit |
|---|---:|---:|
| Bullion | ₹90,00,000 | |
| Gold metal loan | | ₹90,00,000 |
| Metal price gain or loss | ₹2,00,000 | |
| Gold metal loan | | ₹2,00,000 |

Totals: debit ₹92,00,000, credit ₹92,00,000. GST charged by the lender is booked from its invoice.

**J12. Price fixed and 400 g repaid** at ₹9,200 with GST at 3% on the lender's invoice.

| Account | Debit | Credit |
|---|---:|---:|
| Gold metal loan | ₹36,80,000 | |
| Input CGST | ₹55,200 | |
| Input SGST | ₹55,200 | |
| Bank | | ₹37,90,400 |

**J13. Resale of a second-hand ornament as it is, under the margin scheme.** Bought for ₹40,000, sold for ₹46,000 plus tax on the ₹6,000 margin `S-JWL-012`.

| Account | Debit | Credit |
|---|---:|---:|
| Cash | ₹46,180 | |
| Jewellery sales | | ₹46,000 |
| Output CGST | | ₹90 |
| Output SGST | | ₹90 |

**J14. Year-end write-down** where net realisable value of a diamond lot is ₹50,000 below cost.

| Account | Debit | Credit |
|---|---:|---:|
| Stock write-down | ₹50,000 | |
| NRV allowance | | ₹50,000 |

## GST

### Classification and rates

Rates are read from parameter `gst.rate` by HSN and date. On 27 December 2026:

| Supply | HSN | Rate |
|---|---|---|
| Gold, silver, platinum, jewellery, goldsmiths' wares, coin | 7106 to 7115, 7118 | 3% `S-JWL-001` |
| Pearls, stone and pearl articles, imitation jewellery | 7101, 7116, 7117 | 3% `S-JWL-002` |
| Cut and polished diamonds, including worked synthetic (lab-grown) diamonds | 7102, 7104 | 1.5% `S-JWL-003` |
| Rough diamonds; unmounted precious and semi-precious stones; synthetic stones other than diamonds; unworked synthetic diamonds | 7102, 7103, 7104 | 0.25% `S-JWL-004` |
| Job work on Chapter 71 goods other than diamonds | SAC 9988 | 5% `S-JWL-005` |
| Job work on diamonds | SAC 9988 | 1.5% `S-JWL-006` |
| Making or repair on gold owned by an unregistered customer | SAC 9988 | 18% `S-JWL-060`, because job work means work on goods of a registered person `S-LGS-033` |

A making charge on a sale of jewellery is not billed at the job work rate. The State FAQ says the jewellery rate applies to the whole transaction value whether or not making is shown separately `S-JWL-007`, also recorded in earlier research (`12-030`). The FAQ is a 2017 State copy. The September 2025 rate entry for job work covers only work on another person's goods `S-LGS-032`, so making on the jeweller's own gold stays in the price at 3%. The same FAQ says a registered job worker charges GST on the job charges only `S-JWL-008`.

A stone or diamond sold loose takes its own rate; the same stone set in an ornament is part of the jewellery (Common practice, not sourced).

### Registration, composition and job workers

- The higher goods-only registration threshold and its exclusions are parameters (`01-004`).
- A jeweller within the composition limit may opt for composition (`01-012`, `01-014`). The composition dealer issues a bill of supply, collects no tax and takes no input credit (`01-065`).
- A job worker making inter-State supplies of work on jewellery does not get the small job-worker exemption from registration `S-JWL-014`.

### Old gold, reverse charge and margin scheme

- Old gold sold by an individual is not a supply in the course of business, so the jeweller pays no reverse charge `S-JWL-009`.
- The 2017 FAQ took a different view for an unregistered person selling in the course of business `S-JWL-010`. Section 9(4) has since been applied to notified classes, such as real estate promoters `S-JWL-011`. [core] The tax engine must therefore treat this as a review case, not post reverse charge automatically.
- A dealer who resells second-hand goods as they are, or after minor processing that keeps their nature, may pay tax on the margin if no input credit was taken; a negative margin is ignored `S-JWL-012`. Matching purchases from unregistered sellers are exempt from reverse charge `S-JWL-013`. Gold that is melted and made into a new ornament is outside this description, so the new ornament is taxed on its full value.

### Special documents and movement

- E-invoicing applies to business-to-business supplies above the notified turnover (`07-130`, parameter `gst.einvoice_threshold`). Retail counter sales are not reported.
- Chapter 71 goods other than imitation jewellery are outside the mandatory e-way bill, and the optional facility to raise one was withdrawn `S-JWL-015`. The annexure to rule 138 confirms the exclusion `S-LGS-101`.
- A State may require Part A of an e-way bill for movement of gold and precious stones within the State, above a value it notifies that is not below ₹2 lakh, including purchases from unregistered persons `S-JWL-016`; Part B is not needed `S-JWL-017`.
- Kerala does so for consignments of ₹10 lakh and above `S-JWL-018`. A counter sale ending at the shop is excluded, while job work and hallmarking movements are covered `S-JWL-019`.
- Andhra Pradesh does so from 21 November 2026 for consignments above ₹10 lakh; a counter sale the buyer carries away is excluded `S-JWL-059`. The threshold wording differs from Kerala (above, not at or above).
- Job work otherwise moves on a delivery challan (`01-068`). Inputs must return or be supplied within the statutory period (`01-195`), and ITC-04 is filed at the frequency set by turnover (`01-193`, `01-194`). The general inter-State job work e-way bill rule (`01-112`) is subject to the Chapter 71 exclusion above.

### Place of supply

For goods sold to an unregistered person, the place of supply is the address recorded on the invoice; a State name is enough. With no address it is the supplier's location `S-JWL-020`. Jewellery bills often carry a customer address for PAN and due diligence. If that address is in another State, the statute points to integrated tax even for a counter sale. The pack must show this to the cashier before posting. The buyer's State is written on the invoice only when the buyer gives it, since the State name alone moves the place of supply `S-LGS-065`.

### Input credit

Input credit is blocked on goods given as gifts or free samples, and on goods lost, stolen or destroyed (`01-217`). Festival gift coins and stolen stock must therefore raise a reversal review.

### Returns

- GSTR-1: registered buyers invoice by invoice; large inter-State consumer invoices above the notified value (`01-151`); other consumer sales summarised by State and rate; HSN summary from the masters (`01-031`); document series including credit notes.
- GSTR-3B: outward tax by rate; reverse charge where it applies; input credit net of blocked items.
- Credit notes reduce tax only within the statutory time limit (`01-070`).

## Income tax and other levies

| Matter | Rule | Parameter and current value |
|---|---|---|
| PAN on sale or purchase of goods | Quote PAN above the limit per transaction `S-JWL-021`; otherwise Form 97 for persons other than companies and firms `S-JWL-022`, `S-LIT-028` | `pan.goods_sale_threshold`: above ₹2,00,000 |
| Records and statement | Record PAN or Form 97 against the transaction `S-JWL-023`; covered audit cases file Form 98 and retain Form 97 `S-JWL-024` | six years |
| Cash receipt limit | No receipt of the limit or more from a person in a day, per transaction or per event `S-JWL-025` (old section 269ST, `11-093`); penalty up to the sum `S-JWL-026` | `cash.receipt_limit`: ₹2,00,000 |
| Cash payment | Not deductible above the limit per person per day `S-JWL-027` (old section 40A(3)); old gold is not among the exceptions `S-JWL-028` | `cash.payment_limit`: ₹10,000 |
| Accepted electronic modes | Cards, UPI, bank transfers and others (`02-324`) | list |
| Tax collected at source | 1% above ₹10 lakh applies to motor vehicles and notified goods `S-JWL-029`. The list notified in April 2025 includes collectibles such as coins and does not name jewellery or bullion `S-JWL-030`. No new list under the 2025 Act was found; the old one continues where it is not inconsistent `S-LIT-002`. Gold coins sold by weight are outside by default, with a check at level warn above ₹10 lakh, because no official text says whether they are collectibles. The base is `tcs.base`, amount payable including GST by default; that point is unsettled law `S-LIT-007` | `tcs.notified_goods` |
| Tax deducted on labour | Karigar and hallmarking contracts, where the jeweller is a designated person `S-JWL-031` (old section 194C) | 1% or 2%; ₹30,000 or ₹1,00,000 |
| Tax deducted on bullion bought | Large buyers deduct on purchases above the limit `S-JWL-032` (old section 194Q) | 0.1% above ₹50,00,000; buyer turnover above ₹10 crore |
| Presumptive income | Small resident businesses may declare deemed profit `S-JWL-033` | 6% or 8%; ₹2 crore or ₹3 crore |
| Annual reporting of cash sales | Audit cases report large cash receipts (`02-144`) | above ₹2,00,000 |

The general collection of tax on sale of goods ended from April 2025 (see `02-147`). Professional tax, labour welfare fund and shop registrations follow the State and are handled by the payroll pack. Customs duty on imported gold is part of the cost of imported stock. The amount comes from the bill of entry, and no fixed rate is loaded.

## Licences, registers and regulators

### Hallmarking (Bureau of Indian Standards)

- Mandatory gold hallmarking is by district. The sixth phase of March 2026 covered 380 districts and six carats, with 9 carat voluntary `S-JWL-046`. The Fourth Amendment order of 2 November 2026 took the list to 398 districts from 3 November 2026 `S-JWL-047`. The district list is parameter `hallmark.districts`.
- Exemptions include annual turnover up to ₹40 lakh `S-JWL-042` and articles under two grams `S-JWL-043`. They also cover export articles to a buyer's specification, Kundan, Polki and Jadau jewellery, bullion, gold thread, unfinished articles, gold watches and fountain pens, and certain exhibition, transit, industrial and medical articles `S-JWL-057`.
- The bill states description, net weight, purity and hallmarking charges `S-JWL-040`. Printing the HUID is voluntary `S-JWL-041`.
- Shortfall in purity is compensated at twice the difference `S-JWL-044`.
- Jeweller registration carries no fee `S-JWL-045`; applications go through the National Single Window System (`08-121`).
- Silver hallmarking with HUID is voluntary `S-JWL-048`.

### Anti-money-laundering

A dealer who engages in cash transactions of ₹10 lakh or more with a customer, in one or linked transactions, is a reporting entity and registers with the Financial Intelligence Unit `S-JWL-035`. Cash paid by the dealer counts too, for example on buying old jewellery `S-JWL-058`. Such a dealer:

- reports cash transactions above ₹10 lakh, and linked series adding above it in a month, by the 15th of the next month `S-JWL-036`;
- reports suspicious transactions, attempted ones included, within seven working days `S-JWL-037`;
- keeps records for five years `S-JWL-038`;
- verifies identity for walk-in transactions of ₹50,000 or more `S-JWL-039`.

The cash receipt limit under income tax is far lower than the reporting threshold. A lawful business should rarely receive that much in cash from one customer, but cash payments for old gold can reach it, and a series of linked transactions must be detected.

### Schemes and advances

- A company's advance for goods is not a deposit if appropriated within 365 days `S-JWL-049`.
- The ban on unregulated deposit schemes excludes advances for goods that are repayable if the goods are not supplied `S-JWL-050`.
- The pack must therefore set the scheme tenure limit and redemption in goods as the defaults, and make a longer tenure or a cash redemption with return a check at level ask for a reason by default. The screen states in plain words the consequence in law. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC5-44] Firms and proprietors need legal review of their scheme terms. Until then a firm's scheme starts from the same defaults: tenure under 365 days, redemption in goods, and a check at level warn on a bonus payable in cash.

### Gold metal loans

Nominated banks lend gold to jewellers. The December 2025 amendments, effective 1 April 2026 `S-JWL-056`, cap repayment at 270 days for jewellers who are not exporters, while an exporter's tenor follows the Foreign Trade Policy `S-JWL-054`; non-manufacturers borrow only to outsource manufacture, and the raw metal is not to be sold or exported `S-JWL-055`.

## Branches, chains and franchises

- Each State registration keeps its own series and stock. Stock sent between registrations of one company is a supply (`01-008`, `01-048`); between outlets under one registration it is a movement in grams and tags only. See [Organisation patterns](/multi-entity/patterns/).
- Rates may be set centrally. A branch override asks for a reason; approval is an option the entity may set. [decision SWEEP-SEC5-35]
- Scheme enrolment at one outlet and redemption at another moves the liability between branches.
- Old gold collected at outlets and sent to a central melting unit needs a transfer voucher by weight and tested fineness.
- Franchise outlets owned by others book their own sales and pay royalty or margin to the brand; see [Organisation patterns](/multi-entity/patterns/).

## Reports owners and accountants expect

| Report | Question it answers | How often |
|---|---|---|
| Metal stock by fineness (gross, net, fine grams) | Do the grams tally with the books? | Daily |
| Metal position (stock plus karigar plus loans less customer commitments) | Am I exposed to a price move? | Daily |
| Tag stock and ageing | Which pieces are not moving? | Weekly |
| Karigar ledger in grams and rupees | Who holds my metal and what is the loss? | Weekly |
| Old gold register | What came in, at what purity, and where did it go? | Daily |
| Day book by tender, with cash limit exceptions | Is cash within the law? | Daily |
| Scheme maturity and liability | What must I deliver and by when? | Weekly |
| Rate-booked orders | What rate have I promised? | Daily |
| Gold loan due dates and unfixed quantity | What must I fix or repay? | Daily |
| Cash transaction and PAN/Form 97 register | What must I report? | Monthly |
| Margin by metal, making and stones | Where does profit come from? | Monthly |
| Purity recovery from melting and refining | Is testing at the counter right? | Per lot |

## Pain points and tools in use today

- Current products sell karigar ledgers, scheme modules and old gold purchase at billing as separate features `S-JWL-052`, `S-JWL-053` (`08-105`). Keeping their grams and rupees in step with accounts is the gap this pack closes.
- General accounting tools used with a separate billing package leave the metal account outside the books (Common practice, not sourced).
- Auditor judgement on 28 December 2026, not researched: the daily tag and weight tally is done on paper and a missing piece is found late (SEC-JWL-R-053), and bullion bought with the rate unfixed leaves the owner unsure of the net metal position (SEC-JWL-R-054).

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| Metal and purity masters, fine-weight arithmetic | [core] [module: inventory] · sector configuration | Field definitions | Day one |
| Daily rate master with optional approval | [core] · sector configuration | Field definitions | Day one |
| Weight-based billing | [core] [module: point of sale] · sector configuration | Document template, account bindings | Day one |
| Tag-level stock | [module: inventory] · sector configuration | Field definitions | Day one |
| Old gold purchase and exchange | [core] · sector configuration | Document template, account bindings, register | Day one |
| Advances and rate booking | [core] · sector configuration | Account bindings, register | Day one |
| Savings schemes | [core] · sector configuration | Document template, register, report | Next |
| Karigar metal accounts | [module: manufacturing] · sector configuration | Register, account bindings | Next |
| Margin scheme | [core] · India statutory pack, sector configuration | Rule-pack parameter | Next |
| PAN, cash limits, AML registers | [core] · India statutory pack, sector configuration | Validation, report | Day one |
| Hallmarking fields and district flag | [core] · India statutory pack, sector configuration | Field definitions, parameter | Day one |
| State e-way bill for gold | [core] · India statutory pack, State content, sector configuration | Rule-pack parameter, file map | Next |
| Gold metal loan | [core] · sector configuration | Account bindings, report | Later |
| Scale and tag printer integration | [core] [module: inventory] · sector configuration | File map | Next |
| Agent skills: daily metal tally, karigar loss review, AML draft | [core] · sector configuration | Job template | Later |

## Requirements

Checks on this page follow the [flexibility principle](/product/flexibility-principle/). Each names its level, and the entity may raise any of them for itself. An override is recorded (who, when, what the check said and any reason given) and shown on the exception list.

### Metal masters, weights and rates

| Id | Requirement | Basis |
|---|---|---|
| SEC-JWL-R-001 | Each metal item carries metal, fineness and unit. A metal item without fineness is kept as a draft with an exception. A movement of it records gross and net weight, with fine weight marked "not determined" until fineness is set; no fineness is assumed. [decision SWEEP-SEC5-36] | Design decision: fine weight cannot be computed without it |
| SEC-JWL-R-002 | Weights must be stored in grams to 3 decimals and carats to 2 decimals; net weight equals gross less stone weight, and input whose three figures disagree is returned for correction. [decision SWEEP-SEC5-37] | Design decision: jewellery scales and certificates work at this precision |
| SEC-JWL-R-003 | Fine weight must equal net weight multiplied by the fineness factor, computed to 3 decimals, half up, and stored on each movement so that a later factor change does not alter history. | Design decision: reproducible metal accounts |
| SEC-JWL-R-004 | A daily rate must be held per metal, fineness, branch and effective time, with sale and old-gold rates separate. Using a rate that is not yet approved is at level ask for a reason; approval before use is an option the entity may set. [decision SWEEP-SEC5-35] | `S-JWL-051`; Design decision: the shop sets its own rate |
| SEC-JWL-R-005 | A bill with no rate for its business date uses the latest earlier rate, marked provisional, with an exception. If there has never been a rate, the user enters one with a reason, and an unattended bill is kept as a draft with an exception. The bill prints the rate used per fineness. [decision SWEEP-SEC5-38] | Design decision: a stale rate must be visible |
| SEC-JWL-R-006 | A change to a rate must not alter posted bills; an override on one bill needs a permission and a reason. | Design decision: audit trail |

### Billing

| Id | Requirement | Basis |
|---|---|---|
| SEC-JWL-R-007 | A line must be priced as net metal weight at the rate, plus wastage, plus making, plus stones and other charges, each shown separately; money rounds to 2 decimals per line. | Design decision: owners analyse margin by component |
| SEC-JWL-R-008 | By default making charges and wastage on a sale of jewellery take the jewellery tax rate, not the job work rate. Choosing another rate is a check at level warn. [decision SWEEP-SEC5-25] | `S-JWL-007` [India] |
| SEC-JWL-R-009 | Tax rates come by default from parameter gst.rate by HSN and date. A permitted user may change one by hand; the change is a check at level warn that shows the effect on tax. [decision SWEEP-SEC5-25] | `S-JWL-001`, `S-JWL-002`, `S-JWL-003`, `S-JWL-004` [India] |
| SEC-JWL-R-010 | A hallmarked article must print description, net metal weight, purity in carat and fineness and the hallmarking charge. | `S-JWL-040` [India] |
| SEC-JWL-R-011 | HUID must be stored on the tag and printed on the bill when the tenant switches it on. | `S-JWL-041` [India] |
| SEC-JWL-R-012 | In a hallmarking district, selling a gold article that needs hallmarking and has no HUID is a check at level warn that shows what the law forbids, unless an exemption listed in parameter hallmark.exemptions is recorded on the tag or branch. [decision SWEEP-SEC5-39] | `S-JWL-042`, `S-JWL-043`, `S-JWL-046`, `S-JWL-047`, `S-JWL-057` [India]; Design decision: warn and show the law |
| SEC-JWL-R-013 | A sale tag is sold only once: the same tag is not posted as sold again unless a return or reversal has brought it back into stock. [decision SWEEP-SEC5-40] | Design decision: one piece, one sale |
| SEC-JWL-R-014 | The bill must show the old gold settlement as a separate tender and by default does not net it off the taxable value. Netting it off by hand is a check at level warn. [decision SWEEP-SEC5-25] | `S-JWL-009`; Design decision: the purchase and the sale are separate transactions |

### Old gold and margin goods

| Id | Requirement | Basis |
|---|---|---|
| SEC-JWL-R-015 | An old gold voucher must record seller identity, gross weight, deductions, tested fineness, fine weight, rate and value. | Design decision: there is no supplier invoice |
| SEC-JWL-R-016 | By default no reverse charge is posted on old gold bought from an individual not selling in a business. Posting it is a check at level warn. [decision SWEEP-SEC5-25] | `S-JWL-009` [India] |
| SEC-JWL-R-017 | Old gold from a seller flagged as being in business posts with no automatic reverse charge, and an exception asks for tax review. [decision SWEEP-SEC5-41] | `S-JWL-010`, `S-JWL-011` [India]; Design decision: the position has moved since the FAQ |
| SEC-JWL-R-018 | Margin-scheme valuation is offered by default only for a piece tagged as second-hand, unmelted and with no input credit taken; using it for any other piece is a check at level warn. A negative margin gives zero tax and no set-off. [decision SWEEP-SEC5-42] | `S-JWL-012` [India] |
| SEC-JWL-R-019 | A piece sent for melting loses its default margin-scheme eligibility; applying the scheme to it is a check at level warn. [decision SWEEP-SEC5-42] | `S-JWL-012` [India] |

### Advances, rate booking and schemes

| Id | Requirement | Basis |
|---|---|---|
| SEC-JWL-R-020 | An advance must be held as a liability with the customer, amount and, if fixed, the weight, fineness and rate promised. No GST is posted on it for a regular taxpayer. | `01-043` [India] |
| SEC-JWL-R-021 | The order register must show rate-fixed weight and money separately from rate-open money. | Design decision: price exposure differs |
| SEC-JWL-R-022 | A booked rate applies by default only to the booked weight, and excess weight is priced at the rate on delivery. Using the booked rate on the excess is a check at level warn. [decision SWEEP-SEC5-43] | Design decision: common dispute point, made explicit |
| SEC-JWL-R-023 | A scheme must define instalment, number of instalments, maturity, bonus and whether it accumulates money or grams, and the version a member joined must be frozen. | `S-JWL-053`; Design decision: terms must not move |
| SEC-JWL-R-024 | For a company, a scheme whose tenure would exceed the statutory appropriation period from any instalment date is a check at level ask for a reason by default. The screen states in plain words the consequence in law. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC5-44] | `S-JWL-049` [India] |
| SEC-JWL-R-025 | Scheme balances are by default redeemed against goods. A cash payout with any return above the money paid is a check at level ask for a reason by default. The screen states in plain words what the law says about such a payout. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. A refund of principal asks for a reason; approval is an option the entity may set. [decision SWEEP-SEC5-44] [decision SWEEP-SEC5-35] | `S-JWL-050` [India]; Design decision: conservative pending legal review |
| SEC-JWL-R-026 | A scheme instalment in cash must count towards the cash receipt limit for that person and transaction. When a member's cash instalments reach ₹20,000 in total, a check at level warn suggests a banking mode, because it is not settled whether instalments are deposits. | `S-JWL-025` [India]; Design decision: aggregate across the scheme |

### Identity, cash and reporting

| Id | Requirement | Basis |
|---|---|---|
| SEC-JWL-R-027 | A bill or purchase above the PAN limit without a verified PAN or a Form 97 declaration is a check at level warn that shows what the law expects. It can post and stays on the exception list until captured. The limit and the persons who may use Form 97 come from parameters. [decision SWEEP-SEC5-45] | `S-JWL-021`, `S-JWL-022`, `S-JWL-023` [India] |
| SEC-JWL-R-028 | The test of the PAN limit must use the value of the transaction including tax, before netting old gold. | `S-JWL-062`; Design decision: the rule tests the value of the transaction and does not mention tax, so tax is included as the careful reading |
| SEC-JWL-R-029 | A cash receipt that would reach the cash receipt limit from one person in a day, for one transaction or for linked bills of one event, is a check at level warn that shows the consequence in law. [decision SWEEP-SEC5-16] | `S-JWL-025` [India] |
| SEC-JWL-R-030 | Cash receipts must be totalled across branches and across persons linked by PAN or mobile number. [decision SWEEP-SEC5-16] | `S-JWL-025`, `S-JWL-026`; Design decision: splitting across counters is still counted |
| SEC-JWL-R-031 | A cash payment for old gold above the cash payment limit per person per day is a check at level warn that says the cost is not deductible. The entity may require an owner to approve it. [decision SWEEP-SEC5-16] | `S-JWL-027`, `S-JWL-028` [India] |
| SEC-JWL-R-032 | A cash transaction register must count cash received from and paid to each customer, flag those reaching the anti-money-laundering cash threshold, single or linked, and produce the monthly report draft by the due date. | `S-JWL-035`, `S-JWL-036`, `S-JWL-058` [India] |
| SEC-JWL-R-033 | Walk-in identity capture is expected from the due-diligence limit. A transaction without it is a check at level warn and stays on the exception list until captured. [decision SWEEP-SEC5-46] | `S-JWL-039` [India] |
| SEC-JWL-R-034 | A user must be able to raise a suspicion note visible only to the principal officer, with a seven-working-day clock; it must never print or show to the customer. | `S-JWL-037` [India]; Design decision: confidentiality |
| SEC-JWL-R-035 | Identity and transaction records must be retained for at least the statutory period and excluded from deletion requests during it. [decision SWEEP-SEC5-9] | `S-JWL-038` [India] |

### Metal stock and karigars

| Id | Requirement | Basis |
|---|---|---|
| SEC-JWL-R-036 | Every metal movement must record grams gross, net and fine as well as value; stock reports must tie to the ledger by both. | `04-052`; Design decision: two measures |
| SEC-JWL-R-037 | Issue to a karigar must raise a numbered challan and move value to stock at job worker without any sale. | `01-068`, `01-195` [India] |
| SEC-JWL-R-038 | A karigar receipt must account for the issued fine weight as articles, scrap, unused metal, allowed loss and excess loss. Posting one that does not add up is at level ask for a reason; the difference is held as unaccounted metal, its value on the unassigned postings account, with an exception. [decision SWEEP-SEC5-47] | `S-JWL-052`; Design decision: no unexplained grams |
| SEC-JWL-R-039 | Allowed loss must be capitalised into the finished goods; excess loss must go to a recoverable account or to abnormal waste. Charging it to waste asks for a reason; approval is an option the entity may set. [decision SWEEP-SEC5-32] | `04-231`; Design decision: matches AS 2 treatment of abnormal loss |
| SEC-JWL-R-040 | Customer-owned metal must be held in a memorandum register in grams and excluded from stock value. | Design decision: not the jeweller’s asset |
| SEC-JWL-R-041 | Job work must be tracked against the statutory return period with alerts before expiry, and ITC-04 data must be produced at the entity’s frequency. | `01-195`, `01-193` [India] |
| SEC-JWL-R-042 | Karigar payments must apply contractor tax deduction by payee type, single-payment and yearly aggregate limits, only where the tenant is flagged as a designated person for that deduction. | `S-JWL-031` [India] |
| SEC-JWL-R-043 | Job work bills from karigars must carry the job work rate, separate for diamonds and other goods. When the shop itself works on a customer's gold, the default rate follows the owner's registration: job work rate for a registered owner, 18% for an unregistered one. | `S-JWL-005`, `S-JWL-006`, `S-JWL-060`, `S-LGS-033` [India] |

### Movement, returns and accounting

| Id | Requirement | Basis |
|---|---|---|
| SEC-JWL-R-044 | No e-way bill is raised for Chapter 71 goods except imitation jewellery, unless the State rule for intra-State gold movement applies. A user who asks for one is told before sending that the portal does not offer it; the movement goes ahead. [decision SWEEP-SEC5-48] | `S-JWL-015`, `S-JWL-016`, `S-JWL-059` [India] |
| SEC-JWL-R-045 | The State parameter ewb.gold must hold the threshold, excluded movements and effective date; Part A only is produced. | `S-JWL-017`, `S-JWL-018`, `S-JWL-019`, `S-JWL-059` [India] |
| SEC-JWL-R-046 | An address in another State on a consumer bill must raise a place-of-supply prompt before posting and print the resulting tax. | `S-JWL-020` [India] |
| SEC-JWL-R-047 | Gift, free sample, theft and destruction entries must raise an input credit reversal review. | `01-217` [India] |
| SEC-JWL-R-048 | A sales return reverses the original tax within the credit note time limit. After it, the refund is by default posted without tax reduction; a tax-reducing note is a check at level warn that shows the consequence before sending. [decision SWEEP-SEC5-24] | `01-070` [India] |
| SEC-JWL-R-049 | A buyback of an earlier sale without a return right is by default posted as a purchase of old gold, not a sales return. Posting it as a return is a check at level warn. [decision SWEEP-SEC5-25] | `S-JWL-009`; Design decision: different tax and stock effect |
| SEC-JWL-R-050 | Year-end stock value must be lower of cost and net realisable value by tag or lot, with the write-down posted as a separate reversible entry. | `S-JWL-034`, `04-052` |
| SEC-JWL-R-051 | Gold metal loans must be held in grams and rupees and revalued at each period end. A tenor beyond the parameter for the borrower type (domestic or exporter) is a check at level warn. [decision SWEEP-SEC5-49] | `S-JWL-054`; Design decision: exposure is in metal |
| SEC-JWL-R-052 | The GML register must show permitted use of the drawn metal. | `S-JWL-055` [India] |
| SEC-JWL-R-053 | A counter or branch count must be taken by scanning tags, with the weight read from the scale where one is connected. The count must list missing tags, tags found that are not in that stock and weight differences beyond a tolerance the entity sets. Each difference stays on the exception list until it is explained; a write-off follows edge case 11. | Design decision: auditor judgement, not researched; the daily tally is the main guard against theft |
| SEC-JWL-R-054 | Bullion taken from a supplier with the rate not yet fixed must be held in grams with a provisional value. By default the invoice is expected on delivery at that provisional value, and a debit or credit note follows when the rate is fixed. Fixing the rate, in whole or in part, posts the difference by the entity's policy, to the cost of that lot while it is in stock or to metal price gain or loss, and leaves the unfixed grams open. The metal position report must add own stock, metal with karigars, unfixed purchases, metal loans and rate-fixed customer orders into one net figure in fine grams. | Design decision: auditor judgement, not researched; unfixed buying is common and the exposure is in metal |

## Edge cases and scenarios

| # | Situation | Correct treatment |
|---|---|---|
| 1 | Customer pays ₹1,50,000 cash today and ₹80,000 cash tomorrow on one bill | Warn on the second receipt: one transaction cannot reach the limit `S-JWL-025`. Offer bank; if the user goes on, the receipt saves [decision SWEEP-SEC5-16] |
| 2 | Wedding family buys on three bills in three days, all cash, each below the limit | Treat as one event when flagged; warn on the receipt that reaches the limit `S-JWL-025` [decision SWEEP-SEC5-16] |
| 3 | Sale of ₹2,47,200 settled mostly by old gold | PAN or Form 97 still required (J1), because the limit is on the value of the transaction `S-JWL-062`; the exchange does not reduce it |
| 4 | Customer refuses PAN and Form 97 | Warn that the law requires one `S-JWL-021`; the bill can post and stays on the exception list until captured [decision SWEEP-SEC5-45] |
| 5 | Rate was booked at ₹10,000 and the market fell | Bill at the booked rate unless the order says otherwise. Any concession is a discount on the invoice, at level warn, and appears on the owner's daily exception list [decision OPUS-12]; approval is an option the entity may set. From 28 December 2026 the level replaces the ask for a reason of [decision SWEEP-SEC5-35] |
| 6 | Booking cancelled and advance refunded less a charge | Dr Customer advances, Cr Bank and Cr Cancellation income; by default no GST on a sum kept only as a penalty for backing out, following the circular on forfeited earnest money `S-LGS-070`, with a check at level warn. A charge for something done for the customer is taxed |
| 7 | Sale return in a later month within the credit note limit | Credit note: Dr Sales returns ₹50,000, Dr Output CGST ₹750, Dr Output SGST ₹750, Cr Customer ₹51,500. Tag returns to stock at its old cost |
| 8 | Same return after the statutory limit | Dr Sales returns ₹51,500, Cr Customer ₹51,500; no tax adjustment (`01-070`) |
| 9 | Karigar returns articles heavier than issued after adding own alloy | Fine weight is compared, not gross; alloy added is recorded. Karigar's own gold, if any, is bought on a separate line |
| 10 | Karigar loss exceeds the permitted percentage | Excess goes to recoverable or abnormal waste; input credit review for lost goods (`01-217`) |
| 11 | Tag missing at stock count | Hold as suspected theft; on write-off, which is a check at level warn and appears on the owner's daily exception list [decision OPUS-12] (approval is an option), Dr Loss, Cr Finished jewellery at cost, with input credit reversal review. From 28 December 2026 the level replaces the ask for a reason of [decision SWEEP-SEC5-32] |
| 12 | Old gold tests lower at the refiner than at the counter | Post the shortfall to purity variance; do not restate the seller's voucher |
| 13 | Jeweller receives a customer's own gold to make bangles | Memorandum register only. Where the owner of the gold is a registered person, bill the making as job work at the job work rate `S-JWL-005`. Where the owner is an unregistered customer, the work is not job work as the Act defines it `S-LGS-033`, and it takes the rate for work on another person's goods, 18% and not 5% `S-JWL-060`. [core] The tax engine takes the rate from gst.rate by service class and the owner's registration status. Choosing 5% for an unregistered owner is a check at level warn |
| 14 | Company scheme member stops paying at month seven | Balance stays a liability; apply by the redemption date or refund; forfeiting without terms and review is a check at level ask for a reason by default `S-JWL-049`; the screen states in plain words that no terms and review are recorded for the forfeiture. The reason, the user and the time are recorded and shown on the exception list. The entity may raise the check to ask for approval or stop. [decision SWEEP-SEC5-44] |
| 15 | Silver article sold without HUID | Allowed, silver hallmarking is voluntary `S-JWL-048` |
| 16 | District is added to mandatory hallmarking with old stock on the shelf | On the effective date list every unmarked tag in that branch; selling one before it is marked or exempt warns [decision SWEEP-SEC5-39] |
| 17 | Kerala branch sends ₹12,00,000 of jewellery for hallmarking | Part A e-way bill plus delivery challan `S-JWL-018`, `S-JWL-019` |
| 18 | Gold loan rate rises after drawal but before fixing | Period-end loss (J11); reverses if the rate falls |

## Not verified and open questions

- Whether a gold coin above ₹10 lakh is a "collectible" for collection of tax at source has no official answer; coins sold by weight are outside by default with a warning. (needs adviser)
- Whether tax collected at source is worked on the amount with or without GST is not decided; the default includes GST and the setting can be changed. (unsettled law)
- The current list of hallmarking districts and the voluntary status of 9 carat come from reports and must be checked against the Gazette order and the bureau's site; both are dated data. (needs live access)
- Which States besides Kerala and Andhra Pradesh require a gold e-way bill within the State is held as a dated State setting with value and source. (State-specific)
- Whether a scheme bonus is a discount or a payment depends on the scheme terms; the default is a payment, which keeps GST on the full value. (needs adviser)
- Whether cash scheme instalments are loans or deposits is not settled by any ruling found; the pack warns at ₹20,000 of total cash. (needs adviser)
- Whether a firm's or proprietor's scheme falls within the unregulated deposit ban depends on its terms; the careful defaults above apply until a lawyer has reviewed them. (needs adviser)
- When GST falls due on bullion delivered with the rate unfixed rests on a 2017 FAQ; the default is an invoice on delivery at a provisional value, adjusted by note. (needs adviser)
- Purity of old gold and allowed karigar loss are trade settings with no statutory figure, entered by each shop. (needs user research)
## Verification

Independently checked on 27 December 2026. 53 statutory claims were re-opened: 49 confirmed, 4 corrected, 0 unconfirmed. Three claims were added (`S-JWL-057` to `S-JWL-059`).

- Hallmarking coverage: 392 districts is now 398 from 3 November 2026.
- Synthetic stones at 0.25%: includes worked synthetic stones other than diamonds, not only unworked ones.
- Contractor deduction at 1% or 2%: applies only where the payer is a designated person.
- Gold metal loan 270 days: does not govern exporters, who follow the Foreign Trade Policy.
- Added: Andhra Pradesh e-way bill for gold above ₹10 lakh from 21 November 2026.

On 28 December 2026 the open points were taken up again. The job-work entry, rule 27, the rule 138 annexure and rule 159 were read in official text, and the 18% rate for work on an unregistered customer's gold was added. The gold metal loan amendments and the Andhra Pradesh notification were read in reproductions only.

## Sources

### Primary

- [Notification 9/2025-Central Tax (Rate)](https://a2ztaxcorp.net/wp-content/uploads/2025/09/CBIC-N-No.-9-2025-Central-Tax-Rate.pdf)
- [Notification 15/2025-Central Tax (Rate)](https://cdn.taxo.online/wp-content/uploads/2025/09/15-2025-CTR-eng.pdf)
- [Income-tax Act, 2025 as amended by Finance Act, 2026](https://a2ztaxcorp.net/wp-content/uploads/2026/04/IT_Act_2025_with_index.pdf)
- [Income-tax Rules, 2026](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)
- [FAQ on Gems and Jewellery under GST](https://comtax.wb.gov.in/GST/GST_FAQ/FAQ_on_Gems_%26_Jewellery_under_GST.pdf)
- [CBIC sectoral FAQ](https://cbic-gst.gov.in/sectoral-faq.html)
- [Margin Scheme in GST](https://gstcouncil.gov.in/sites/default/files/e-version-gst-flyers/margin-scheme-under-gst.pdf)
- [Notification 38/2023-Central Tax](https://gstcouncil.gov.in/sites/default/files/2024-05/gst-ct-38-2023.pdf)
- [Circular 209/3/2024-GST](https://gstcouncil.gov.in/sites/default/files/2024-09/circular-no-209-03-2024.pdf)
- [FIU-IND guidance for dealers](https://fiuindia.gov.in/pdfs/downloads/Guidance_Reporting_Dealers.pdf)
- [AML and CFT guidelines for dealers, 2023](https://www.iima.ac.in/sites/default/files/2023-05/04.05.2023_Guidelines_Dealers%20in%20Precious%20Metals%20and%20Precious%20Stones..pdf)
- [BIS FAQ for jewellers](https://www.bis.gov.in/hallmarking-jewellers/?lang=en)
- [BIS hallmarking district list](https://www.bis.gov.in/wp-content/uploads/2026/03/Hallmarking.pdf)

### Product documentation

- [Karigar management](https://www.auromine.com/karigar-management-software/)
- [Gold savings scheme module](https://www.jsofterp.com/gold-savings-scheme-software-jewellers/)

### Secondary

- [Fourth amendment hallmarking order 2026](https://www.scconline.com/blog/post/2026/11/14/gold-hallmarking-district-list-fourth-amendment-order-2026/)
- [Andhra Pradesh e-way bill for gold](https://a2ztaxcorp.net/andhra-pradesh-makes-e-way-bill-mandatory-for-intra-state-movement-of-gold-precious-stones-and-jewellery-above-%E2%82%B910-lakh-with-effect-from-november-21-2026/)
- [Sixth phase of hallmarking](https://www.newsonair.gov.in/govt-adds-7-more-districts-in-6th-phase-of-mandatory-gold-hallmarking)
- [Silver hallmarking with HUID](https://www.newsonair.gov.in/govt-introduces-digital-hallmarking-system-for-silver-jewellery-with-huid)
- [E-way bill advisory for Chapter 71](https://taxguru.in/goods-and-service-tax/gstn-advisory-e-way-bill-generation-goods-chapter-71.html)
- [Kerala e-way bill for gold](https://www.jurishour.in/gst/kerala-gst-dept-issues-instructions-on-implementation-of-e-way-bill-for-movement-of-gold-and-precious-stones/)
- [Registration thresholds](https://taxguru.in/goods-and-service-tax/threshold-limit-registration-gst.html)
- [Notification 7/2019 summary](https://gst.taxbykk.com/gst-library/centre-gst-law/cgst-notifications-rate/07-2019/)
- [Goods notified for collection at source](https://abcaus.in/income-tax/cbdt-widens-tcs-net-206c-sale-ten-high-priced-goods.html)
- [Deposit rules, rule 2(1)(c)](https://ca2013.com/rule/rule-21c-companies-acceptance-of-deposits-rules2014/)
- [Banning of Unregulated Deposit Schemes Act](https://indiankanoon.org/doc/168523105/)
- [Indicative gold rates](https://www.ibja.co/)
- [Gold metal loan amendments](https://taxguru.in/rbi/rbi-issues-amendments-gold-metal-loan-gmlscheme.html)
- [Gold metal loan effective date](https://www.businesstoday.in/amp/personal-finance/news/story/rbi-expands-gold-metal-loan-access-for-jewellers-tightens-use-and-monitoring-norms-505157-2025-12-05)
