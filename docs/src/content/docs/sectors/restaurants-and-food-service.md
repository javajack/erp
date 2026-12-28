---
title: "Restaurants and food service"
description: "What the platform must do for restaurants, quick-service chains, cafes, sweet shops, bakeries, cloud kitchens, caterers, canteens and bars in India."
sidebar:
  order: 5
---

[pack] SEC-RST requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. See [operation owners](#what-the-pack-contains) for [module: trade], [module: inventory], [module: manufacturing], [module: point of sale]. Apply the [layer map](/product/layer-map/) across channels.

This sector pack sits on the finance core. It adds account bindings, master fields, document templates, parameter references, registers and reports. It does not change the kernel. The law is stated as at 27 December 2026. Points that could not be confirmed are listed under [Not verified and open questions](#not-verified-and-open-questions).

Terms used on this page:

| Term | Meaning |
|---|---|
| Outlet | One place where food is prepared, served or sold |
| KOT | Kitchen order ticket: the slip or screen entry that tells the kitchen what to make |
| Aggregator | An app that takes food orders and collects money for many restaurants; in GST law an electronic commerce operator (ECO) |
| Specified premises | A hotel premises that meets the test in the GST section; it changes the rate on food served there |
| Restaurant service | Supply of food or drink by a restaurant, mess or canteen, eaten there or taken away (`S-RST-009`) |
| Recipe | The list of ingredients and quantities for one portion or batch of a menu item |

[Build guide and acceptance scenarios](/sectors/deep-dives/restaurants-and-food-service/)

## Who this covers

The size and staffing columns are common practice, not sourced.

| Sub-type | Typical structure | Who keeps the books | Accountant visits |
|---|---|---|---|
| Dine-in restaurant | Single outlet or a few | Cashier closes the day; owner or a clerk books | Monthly, for returns |
| Quick-service chain | Company outlets, often with franchisees | Central accounts team | Continuous |
| Cafe | Single outlet or small chain | Owner | Monthly |
| Sweet shop and bakery | Counter sales, own production, sometimes a dine-in section | Owner or family member, clerk | Monthly |
| Cloud kitchen | No dining area; several brands from one kitchen; aggregator-led | Founder or a small team | Monthly |
| Caterer | Event-based, advances, hired labour | Owner | Around events and return dates |
| Canteen operator | Contract with an employer or institution | Contractor's clerk | Monthly |
| Bar, or restaurant with a bar | Separate liquor licence, stock and tax | Cashier, bar store keeper, clerk | Monthly, plus excise returns |

A cloud kitchen's supply of cooked food is restaurant service (`S-RST-010`). Chain and franchise structures follow [organisation patterns](/multi-entity/patterns/).

## How money moves

~~~mermaid
flowchart TD
  O["Order: table, counter, app or event booking"] --> K[KOT]
  K --> P[Kitchen makes the food]
  P --> B[Bill]
  B --> T["Cash, UPI, card"]
  B --> A[Aggregator collects]
  B --> C[Credit customer]
  T --> D[Day close]
  A --> S["Payout statement"]
  D --> R[Bank reconciliation]
  S --> R
  C --> R
  P --> I[Stock consumption and wastage]
  I --> M["Month end: stock count, food cost, returns"]
  R --> M
~~~

| Finance event | Source document | How often | Who does it |
|---|---|---|---|
| Sales and collections | Bills, day-close (shift) report | Each shift or day | Cashier |
| Platform orders | Order list, payout statement | Orders daily; payout on the contract cycle | Manager, accountant |
| Banquet or catering advance | Booking form, receipt voucher | As booked | Manager |
| Ingredient purchases | Supplier invoice, goods receipt, cash memo | Daily | Store keeper |
| Kitchen issue, production, wastage | Indent, production note, wastage log | Daily | Chef, store keeper |
| Outlet transfers from central kitchen | Delivery challan or tax invoice | Daily | Central kitchen |
| Till expenses | Petty cash voucher | Daily | Cashier |
| Wages and tips payout | Payroll register, tip sheet | Monthly; tips daily or weekly | Accounts |
| Franchise royalty | Sales statement, royalty invoice | Monthly or quarterly | Franchisor |
| Rent, power, fuel | Invoices | Monthly | Accounts |

A food-platform case shows one restaurant receiving weekly payouts and reconciling two platforms (`08-171`, `08-172`). The cycle is set by each contract.

## Masters and documents

### Fields beyond the core

| Master | Field | Why |
|---|---|---|
| Premises | State, GSTIN, specified-premises status by financial year with the declaration reference, FSSAI number and category, liquor licence | Rate and print rules |
| Menu item | Supply type (restaurant service, goods, liquor), HSN or SAC, tax class by channel, recipe, veg or non-veg mark, allergens, calories | Tax, costing, menu display |
| Ingredient | Purchase and recipe units with conversion, yield percentage, shelf life | Food cost |
| Recipe | Version, effective date, portion yield, sub-recipes | Costing and variance |
| Table and channel | Table, area, dine-in, takeaway, own delivery, each aggregator, event | Reporting and tax |
| Aggregator contract | Operator GSTIN, commission and fee rules, payout cycle, dispute window | Settlement matching |
| Tender | Cash, each UPI and card acquirer, wallet, credit customer, aggregator | Clearing accounts |
| Event booking | Date, venue, head count, menu, rate per plate, advance schedule, cancellation terms | Advances and billing |
| Franchise contract | Royalty base, rate, exclusions, fees, marketing fund | Royalty engine |
| Employee or contractor | Tip-pool share | Tip payout |

A calorie value per serving is required on menus of food service establishments with a central FSSAI licence or ten or more outlets (`S-RST-053`).

### Documents and what they must print

| Document | When | Fields |
|---|---|---|
| KOT | On order | Not a tax document. Number, table or order, time, items, station |
| Tax invoice | Taxable supply by a regular taxpayer | Supplier name, address, GSTIN; serial of up to sixteen characters; date; HSN or SAC; description; value; rate and tax; recipient details where required (`S-RST-021`); FSSAI number (`S-RST-050`) |
| Daily consolidated invoice | Bills under ₹200 to unregistered buyers who do not ask | One per day (`S-RST-020`) |
| Bill of supply | Composition supplier | Heading "composition taxable person, not eligible to collect tax on supplies" (`S-RST-019`) |
| Liquor bill or separate section | Sale of liquor | State VAT details as the state requires; no GST (`S-RST-013`) |
| Receipt and refund voucher | Advance, and advance returned without supply | `S-RST-022` |
| Credit note | Excess value or tax after invoice | `S-RST-024` |
| Delivery challan | Movement that is not a supply | `S-RST-029` |
| Aggregator invoice to diner | Restaurant service through an app outside specified premises | Issued by the operator, not the restaurant (`S-RST-034`) |

A sweet shop must show a best-before date on the tray or container of loose sweets; the manufacturing date is voluntary (`S-RST-052`).

## Accounting treatment

### Chart overlay

| Core group | Accounts to add |
|---|---|
| Revenue from operations | Food sales dine-in; takeaway; own delivery; aggregator sales (by operator); banquet and catering; goods counter sales (sweets, bakery, packaged); liquor sales; franchise royalty; franchise fees |
| Other income | Cancellation and forfeiture income; scrap and used-oil sales |
| Current assets | Food stock; beverage stock; liquor stock; packaging stock; clearing per tender; aggregator receivable; TDS receivable; TCS receivable |
| Current liabilities | Customer advances (banquet); tips payable; GST outputs; state VAT on liquor; reverse-charge payable; royalty and marketing fund payables |
| Cost of materials consumed | Food cost; beverage cost; liquor cost; packaging |
| Other expenses | Aggregator commission; aggregator advertising; non-creditable GST; wastage; staff meals; gas and fuel; royalty; composition tax |

The core chart already lists a restaurant overlay; see [chart of accounts](/core/chart-of-accounts/).

### Valuation and timing

- Value stock at the lower of cost and net realisable value, with cost worked out by the entity's chosen formula (first-in first-out or weighted average). Input GST that cannot be credited is part of the cost.
- Recognise food sales when served or delivered. An advance stays a liability until the event.
- Recognise aggregator sales at the gross order value, with commission as expense, where the restaurant is the seller. A discount the restaurant funds reduces the sale and is not an expense. A discount the operator funds does not reduce the restaurant's sale. See the principal or agent setting in [organisation patterns](/multi-entity/patterns/).
- Dimensions: outlet, channel, brand (cloud kitchens), kitchen or bar, event. Cost centres: kitchen, bar, service, delivery, central kitchen.

### Worked journals

Amounts are illustrations. Rates are read from the parameters in the GST section.

**J1. Day close, outlet outside specified premises.** Food ₹1,00,000; a voluntary card tip of ₹1,500 is held for staff.

| Account | Debit | Credit |
|---|---|---|
| Cash | ₹40,000 | |
| UPI clearing | ₹35,000 | |
| Card clearing | ₹31,500 | |
| Food sales | | ₹1,00,000 |
| Output CGST | | ₹2,500 |
| Output SGST | | ₹2,500 |
| Tips payable | | ₹1,500 |

**J2. Aggregator orders, operator pays the GST.** Order value ₹50,000 before tax. The restaurant books no output tax.

| Account | Debit | Credit |
|---|---|---|
| Aggregator receivable | ₹50,000 | |
| Aggregator food sales | | ₹50,000 |

**J3. Payout for J2.** Commission ₹11,000 and advertising ₹1,000, GST on both ₹2,160 (not creditable for this outlet), tax deducted at 0.1% on gross ₹50.

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹35,790 | |
| Commission | ₹11,000 | |
| Advertising | ₹1,000 | |
| Non-creditable GST | ₹2,160 | |
| TDS receivable | ₹50 | |
| Aggregator receivable | | ₹50,000 |

**J4. Banquet advance** of ₹52,500 including tax.

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹52,500 | |
| Customer advances | | ₹50,000 |
| Output CGST | | ₹1,250 |
| Output SGST | | ₹1,250 |

**J5. Event invoice** of ₹2,00,000 plus tax, adjusting J4.

| Account | Debit | Credit |
|---|---|---|
| Customer advances | ₹50,000 | |
| Trade receivable | ₹1,57,500 | |
| Banquet and catering sales | | ₹2,00,000 |
| Output CGST | | ₹3,750 |
| Output SGST | | ₹3,750 |

**J6. Alternative to J5: the booking in J4 is cancelled.** ₹10,500 is forfeited including tax and ₹42,000 is refunded.

| Account | Debit | Credit |
|---|---|---|
| Customer advances | ₹50,000 | |
| Output CGST | ₹1,250 | |
| Output SGST | ₹1,250 | |
| Bank | | ₹42,000 |
| Cancellation income | | ₹10,000 |
| Output CGST | | ₹250 |
| Output SGST | | ₹250 |

**J7. Bar table.** Food ₹2,000 and liquor ₹3,000, with state VAT shown at an illustrative 10%.

| Account | Debit | Credit |
|---|---|---|
| Card clearing | ₹5,400 | |
| Food sales | | ₹2,000 |
| Output CGST | | ₹50 |
| Output SGST | | ₹50 |
| Liquor sales | | ₹3,000 |
| State VAT on liquor | | ₹300 |

**J8. Liquor bought for the bar** with tax collected at source.

| Account | Debit | Credit |
|---|---|---|
| Liquor stock | ₹1,00,000 | |
| TCS receivable | ₹2,000 | |
| Trade payable | | ₹1,02,000 |

**J9. Ingredients bought by an outlet with no input credit** (₹40,000 plus ₹2,000 GST).

| Account | Debit | Credit |
|---|---|---|
| Food stock | ₹42,000 | |
| Trade payable | | ₹42,000 |

**J10. Day's consumption by recipe, wastage and staff meals.**

| Account | Debit | Credit |
|---|---|---|
| Food cost | ₹30,000 | |
| Wastage | ₹1,200 | |
| Staff meals | ₹800 | |
| Food stock | | ₹32,000 |

**J11. Spoiled stock at an outlet that had taken input credit** (stock ₹1,000, credit ₹50).

| Account | Debit | Credit |
|---|---|---|
| Wastage | ₹1,050 | |
| Food stock | | ₹1,000 |
| Input tax credit | | ₹50 |

**J12. Composition restaurant,** turnover ₹3,00,000. The tax is the restaurant's own cost.

| Account | Debit | Credit |
|---|---|---|
| Cash | ₹3,00,000 | |
| Food sales | | ₹3,00,000 |
| Composition tax | ₹15,000 | |
| Composition tax payable | | ₹15,000 |

**J13. Central kitchen sends a gravy base to an outlet under another GSTIN in another state.** Cost and separately determined taxable value both ₹20,000 in this example. IGST at an illustrative 5% is denied to the recipient. This combines dispatch and receipt under `J115` to `J118` with branch balancing.

| Books | Account | Debit | Credit |
|---|---|---|---|
| Kitchen registration | Inter-branch receivable | ₹21,000 | |
| Kitchen registration | Food stock | | ₹20,000 |
| Kitchen registration | Output IGST | | ₹1,000 |
| Outlet registration | Food stock | ₹21,000 | |
| Outlet registration | Inter-branch payable | | ₹21,000 |

**J14. Franchise royalty in the franchisee's books.** Base ₹10,00,000, royalty 6% (contract), GST ₹10,800, tax deducted ₹6,000.

| Account | Debit | Credit |
|---|---|---|
| Royalty expense (includes non-creditable GST) | ₹70,800 | |
| TDS payable | | ₹6,000 |
| Franchisor payable | | ₹64,800 |

**J15. Bill corrected after a complaint.** ₹500 of food plus tax refunded in cash by credit note.

| Account | Debit | Credit |
|---|---|---|
| Sales returns | ₹500 | |
| Output CGST | ₹12.50 | |
| Output SGST | ₹12.50 | |
| Cash | | ₹525 |

## GST

### Rates and classification

| Supply | Parameter | Value on 27 December 2026 | Basis |
|---|---|---|---|
| Restaurant service outside specified premises | `gst.restaurant.rate.standard` | 5%, no input tax credit | `01-034` |
| Restaurant service at specified premises | `gst.restaurant.rate.specified` | 18%, with credit | `01-034`, `01-275` |
| Outdoor catering | `gst.catering.rate` | Follows specified premises: 5% with credit only on catering bought from another caterer, or 18% | `S-RST-004`, `S-RST-008`, `S-LGS-021` |
| Composition restaurant | `gst.composition.rate.food_service` | 2.5% central, with an equal state share, on turnover | `01-014` |
| Sweetmeats, namkeens sold as goods | `gst.rate` by HSN and date | 5% | `S-RST-039` |
| Pastry, cakes, biscuits, ice cream sold as goods | `gst.rate` | 5% | `S-RST-040` |
| Sweetened aerated and caffeinated drinks sold as goods | `gst.rate` | 40% | `S-RST-041` |
| Indian breads, pizza bread, packaged paneer | `gst.rate` | Nil | `S-RST-042` |
| Alcoholic liquor for human consumption | `state.liquor.*` | Outside GST | `S-RST-013` |
| Permitting use of brand (franchise) | `gst.rate` by SAC | 18% on the published entry; classify each contract | `01-276` |

The goods rates above apply to goods sales. A drink served as part of a restaurant meal follows the restaurant rate on the reading in `S-RST-043`.

### Specified premises

A premises is specified for a financial year if any accommodation unit there had a value above ₹7,500 a day in the preceding year, or a declaration makes it so (`S-RST-001`). The declaration window is 1 January to 31 March, per premises, for the next year (`S-RST-002`). A stand-alone restaurant cannot opt in (`S-RST-003`): from 1 April 2025 premises means a place from where hotel accommodation is or will be supplied (`S-LGS-118`). Status belongs to the premises and the year, not to a bill or a guest.

### Goods or service

Food served or taken away from a restaurant is restaurant service (`S-RST-009`); food supplied as part of a service is a service, but liquor is excluded from that rule (`S-RST-012`). A parlour selling ready-made ice cream without cooking sells goods (`S-RST-011`); the circular also states an 18% rate, which the September 2025 goods schedule has since replaced (`S-RST-040`). For a sweet shop with a restaurant, one appellate advance ruling treats sales through the restaurant as restaurant service and counter sales as goods, with separate records (`S-RST-043`). It binds only the applicant, so [core] the document service keeps the channel on each line and lets the accountant set the position.

### Composition

The ceiling is ₹1.5 crore of preceding-year turnover, or ₹75 lakh in the listed states (`01-012`; parameter `gst.composition.threshold`). A composition supplier collects no tax, takes no credit, makes no inter-State outward supply, and all registrations under the PAN must opt together (`S-RST-018`). A business selling liquor cannot opt (`S-RST-017`). Selling restaurant service through an app does not by its words end composition, because the bar is tied to an operator that must collect tax at source (`S-LGS-121`) and the operator pays the tax on restaurant service itself; the annual composition return has a place for such sales (`01-359`). Packaged goods sold through the app do bring that collection in, and can end the option. Payment statement CMP-08 is due on the 18th after each quarter (`01-169`) and the annual GSTR-4 by 30 June (`01-170`).

### Aggregators and section 9(5)

| Question | Answer | Basis |
|---|---|---|
| Who pays on restaurant service through an app? | The operator, except at specified premises | `S-RST-032`, `S-RST-033` |
| Who invoices the diner? | The operator | `S-RST-034` |
| Does the sale count in the restaurant's turnover? | Yes | `S-RST-035` |
| Is tax collected at source under section 52? | Not on these lines; yes on other supplies through the app | `01-202`, `S-RST-036` |
| How does the restaurant report it? | GSTR-1 Table 14(b), flowing to GSTR-3B 3.1.1(ii) | `S-RST-037` |
| Can the operator use credit to pay it? | No, cash only | `01-202` |

The 2021 circular's older reporting places (GSTR-1 Table 8, GSTR-3B 3.1(c)) were given only for the time being (`S-RST-059`); use the tables above. The section 52 collection rate is `gst.tcs.rate`, 0.5% in total since July 2024 (`01-189`, `01-190`).

Delivery: from 1 November 2026 the operator's section 9(5) entry covers delivery services, other than post and courier, by suppliers not liable to register (`01-281`), and the notified rate is 5% without credit (`S-RST-038`). This concerns the delivery supplier and operator, not the restaurant's food.

### Input tax credit

- An outlet taxed without credit must not take credit on goods or services used only for that supply, and must reverse the share of common credit (`S-RST-005`).
- Exception from 1 November 2026: credit of restaurant service bought from another restaurant outside specified premises (`S-RST-006`, `01-279`), and of outdoor catering bought from another caterer up to central tax of 2.5% (`S-RST-007`). The cap is measured on the value of the input, with an equal cap for State tax or 5% for integrated tax (`S-LGS-021`). The restaurant line carries no cap.
- An outlet with credit: food and catering purchases stay blocked unless used for the same category of outward supply (`S-RST-015`). Reverse credit on goods lost, destroyed, written off, gifted or given as samples (`S-RST-016`). Parliament approved bills on 28 December 2026 that carry the GST Council's proposals to narrow these blocks, with a proposed start of 1 April 2027 (`S-LGS-058`). Assent was not found, so the present rule stays until a start date is loaded.
- Liquor is non-taxable, therefore an exempt supply for apportioning common credit (`S-RST-014`).

### Reverse charge, exemptions, documents and place of supply

- Rent of non-residential property from an unregistered landlord entered reverse charge in October 2024 (`01-073`); composition recipients were later removed (`01-269`). For a no-credit outlet the tax is a cost.
- Restaurant and catering place of supply is where the service is actually performed (`01-040`). A Karnataka caterer serving an event in Goa must test registration there, not bill IGST by habit.
- E-invoice: applies to covered business-to-business invoices once turnover in any year from 2017-18 crosses ₹5 crore (`01-084`, `01-076`; parameter `gst.einvoice.threshold`). Counter bills to consumers are outside.
- E-way bill: goods movement above ₹50,000 needs one, including transfers (`01-110`; parameter `gst.ewb.threshold`). State limits can differ.
- HSN digits on invoices: four up to ₹5 crore turnover, six above (`01-029`).

### Advances and time of supply

An advance for a service is taxable when received (`S-RST-023`), and needs a receipt voucher (`S-RST-022`). Advances for goods by non-composition suppliers are not taxed on receipt (`01-043`), so a sweet-box order differs from a banquet booking. A forfeited amount is taxed as the principal supply would be (`S-RST-025`). Credit notes must be declared by 30 November after the year of supply or the annual return date, if earlier (`S-RST-024`).

### Central kitchens

Movement within one GSTIN is not a sale: use a challan (`S-RST-029`). Movement to another GSTIN of the same PAN is a supply without consideration (`S-RST-027`). Value it at open market value; the shortcut of taking the invoice value applies only where the recipient has full credit, which a no-credit outlet does not (`S-RST-028`).

### Returns

| Flow | GSTR-1 | GSTR-3B |
|---|---|---|
| Own taxable sales | Tables 4, 5 or 7; HSN summary split into business and consumer (`01-031`) | 3.1(a) |
| Operator-paid restaurant lines only | 14(b) net of notes | 3.1.1(ii) `S-RST-037` |
| Restaurant-liable app lines | Ordinary supply tables plus 14(a) summary where the operator collects under section 52. Amend summaries in the corresponding 14A part `D-RST-007` | Ordinary liability once |
| Nil-rated goods | Table 8 | 3.1(c) |
| Liquor | Non-GST column of Table 8 | 3.1(e) |
| Advances | Advance tables, then adjustment | 3.1(a) |

The mapping of the standard tables is in `01-388`. Businesses up to ₹5 crore may opt for quarterly returns with monthly payment (`01-016`).

## Income tax and other levies

The Income-tax Act, 2025 applies from 1 April 2026. Old section numbers are in brackets.

| Matter | Rule | Parameter and basis |
|---|---|---|
| Deducted by the aggregator | Section 393(1), table item 8(v) (old 194O): 0.1% of gross; nil for an individual or HUF with PAN or Aadhaar and gross up to ₹5 lakh. Gross leaves out GST shown separately when tax is deducted at credit. The restaurant makes no second deduction on commission the operator keeps from the same sale. Advertising or another service bought under its own contract is tested by itself | `it.tds.eco`; `02-046`, `S-LIT-006` |
| Rent paid | Item 2(ii) (old 194I): 10% on building, 2% on plant; above ₹50,000 a month | `02-027` |
| Royalty and professional fees | Item 6(iii) (old 194J): 10% on other royalties and professional fees, above ₹50,000, worked without GST where the bill shows it separately | `02-040`, `S-LIT-004`, `S-LIT-002` |
| Contractors, including labour supply | Item 6(i) (old 194C): 1% individual or HUF, 2% others; ₹30,000 single or ₹1,00,000 a year | `03-221` |
| Who must deduct | All except individuals and HUFs, who join if prior-year business exceeds ₹1 crore or profession ₹50 lakh | `02-021` |
| Collected on liquor bought | Section 394(1) (old 206C): 2% from 1 April 2026; retail purchases for personal use and clubs are excluded from "buyer" | `it.tcs.liquor`; `02-080`, `02-266`, `02-079` |
| Presumptive tax | Section 58: resident individual, HUF or firm other than LLP, turnover up to ₹2 crore, or ₹3 crore with cash receipts up to 5%; 6% on qualifying non-cash receipts and 8% on the rest | `02-126` |
| Tax audit | Section 63: business above ₹1 crore, or ₹10 crore where cash receipts and payments are each up to 5% | `02-130` |
| PAN for cash payment to a hotel or restaurant | Cash above ₹1,00,000 against a bill or bills at one time needs PAN, or Form 97 without one | `it.pan.cash.hospitality`; `S-RST-060` |
| Cash receipts | Section 186 (old 269ST): ₹2,00,000 or more per person per day, transaction or event needs banking or notified electronic mode | `it.cash.receipt.limit`; `02-137` |
| Cash expenses | Section 36: over ₹10,000 per payee per day by non-qualifying mode is disallowed | `02-139` |

A wedding catering bill is one "event": the cash test adds receipts across days (`02-137`).

Tips that customers give and the employer passes on are not salary for withholding (`S-RST-047`). This was decided under the 1961 Act.

State levies: liquor VAT and excise differ by state. Maharashtra raised VAT on permit-room liquor to 10% (reported, `S-RST-054`); treat every state value as a pack entry that must be verified. Professional tax and welfare fund belong to the payroll module.

## Licences, registers and regulators

| Item | What changes in the software | Basis |
|---|---|---|
| FSSAI category | Registration up to ₹1.5 crore turnover; State licence up to ₹50 crore; Central above. Existing businesses get time to move to their new band. Warn when turnover crosses a band | `S-RST-048` |
| Validity | Perpetual for licences issued from 1 April 2026; a yearly fee is still due, and guides report that the licence is treated as suspended while it is unpaid | `S-RST-049`, `S-DFP-062` |
| Number on bills | 14-digit number on invoices and receipts | `S-RST-050` |
| Used cooking oil | Daily record where frying oil exceeds 50 litres a day | `S-RST-051` |
| Loose sweets | Best-before date | `S-RST-052` |
| Menu display | Calories for central-licence or ten-outlet businesses | `S-RST-053` |
| Bar registers | Kept by state as rule-pack content; contents for current state rules are not verified | See Not verified |
| Stock account | Receipts, supplies, losses, gifts, wastage; not required of composition dealers | `S-RST-030` |
| Retention | 72 months from the annual return due date | `S-RST-031` |

### Service charge

A restaurant must not add a service charge by default, collect it under another name, or add it to the bill and charge GST on it (`S-RST-044`). The CCPA has fined restaurants and ordered a billing-software change (`S-RST-045`). Industry appeals are pending with no interim relief (`S-RST-046`).

## Branches, chains and franchises

| Arrangement | Money flow | Accounting |
|---|---|---|
| Company outlets in one state | One registration, many outlets | Outlet dimension; transfers on challan |
| Outlets in several states | A registration per state | Transfers are supplies (J13) |
| Franchisee-owned and operated | Franchisee sells; pays royalty and fees, buys supplies | Franchisee books sales; franchisor books royalty (J14) |
| Company outlet run by another | Depends on who the principal is | Principal or agent setting per contract |
| Cloud kitchen with several brands | One entity, one or more aggregator accounts per brand | Brand dimension; payout split by brand |

See [organisation patterns](/multi-entity/patterns/) for the royalty engine. Reports of network sales must not add a franchisee's sales to the franchisor's own revenue. Common-owner software may show franchisee sales without computing royalty (`08-168`), so [core] the [royalty engine](/multi-entity/patterns/) computes it from the contract.

## Reports

| Report | Question it answers | How often |
|---|---|---|
| Day-close | Do bills, tenders and cash agree? | Daily |
| Payout reconciliation | Which orders are unpaid or wrongly charged? | Each payout |
| Food cost: recipe against actual | Where is stock leaking? | Weekly and monthly |
| Wastage, voids and complimentary | Who allowed it and why? [decision SWEEP-SEC2-41] | Daily, monthly |
| Item and channel margin | Which dishes and channels earn after commission? | Monthly |
| Outlet profit and loss | Which outlet earns? | Monthly |
| Tips register | Were tips received and paid out? | Weekly |
| Event ledger | Advances held and events unbilled | Weekly |
| Liquor stock register | Opening, receipts, sales, closing by brand | Daily |
| GST split by supply type | Do books match returns? | Monthly or quarterly |
| Royalty statement | Base, rate, amount by franchisee | Per contract |
| Compliance calendar | What is due? | Always |

## Pain points and tools in use today

| Pain point or tool | Note | Basis |
|---|---|---|
| Reconciliation | Petpooja advertises it in Operations Manager. A reviewer describes manually entering delayed app orders | `D-RST-008`, `D-RST-004` |
| Point of sale with recipes | Recipes deduct stock automatically, as the vendor describes it | `S-RST-056` |
| KOT and billing | Separate KOT and bill printing by station | `S-RST-057` |
| Accounting link | A vendor advertises syncing point-of-sale sales to accounts | `08-081`, `08-082` |
| Central kitchen | Quantities can follow outlet needs | `15-065` |
| Payout checking | Order count, gross, commission, GST and deduction checked per settlement within dispute windows | `S-RST-058` |
| Stale guidance | The same guide still shows 1% deduction; the current rate is 0.1% | `02-046` |

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| Restaurant chart | [core] · sector configuration | Chart overlay | Day one |
| Premises status and rate choice | [core] · India statutory pack, sector configuration | Field definitions, rule-pack parameter | Day one |
| Bills and KOT | [module: point of sale] | Document template | Day one |
| Day-close posting | [core] [module: point of sale] | Per bill by default in the module, optional shift summary | Day one |
| Aggregator settlement and 9(5) split | [core] · India statutory pack, sector configuration | Account bindings, report, file map | Day one |
| FSSAI, composition and best-before print fields | [core] · India statutory pack, sector configuration | Document template | Day one |
| Recipes, consumption, wastage | [module: inventory] [module: manufacturing] | Field definitions, report | Next |
| Banquet bookings and vouchers | [core] [module: trade] · sector configuration | Sector fields and templates | Next |
| Liquor stock and state VAT | [core] [module: inventory] · State content, sector configuration | Register, parameter | Next |
| Central kitchen transfers | [module: inventory] | Account bindings, document template | Next |
| Franchise royalty | [core] | Account bindings, report | Next |
| Menu calorie and allergen data | [core] · sector configuration | Field definitions | Later |
| Payout-matching agent | [core] · sector configuration | Sector file maps and dispute template | Next |
| Food-cost variance agent | [core] [module: inventory] · sector configuration | Sector report and tolerances | Later |

## Requirements

Checks on this page follow the [flexibility principle](/product/flexibility-principle/). Each names its level, and the entity may raise any of them for itself. An override is recorded (who, when, what the check said and any reason given) and shown on the exception list.

### Premises, items and rates

| Id | Requirement | Basis |
|---|---|---|
| SEC-RST-R-001 | The system must hold specified-premises status per premises and financial year, with the basis (room value or declaration) and reference. [India] | `S-RST-001`, `S-RST-002` |
| SEC-RST-R-002 | It must warn from 1 January to 31 March that next year's status is open to declaration, and a declaration recorded for a stand-alone restaurant is a check at level warn that shows what the law does not allow. [India] [decision SWEEP-SEC2-42] | `S-RST-002`, `S-RST-003` |
| SEC-RST-R-003 | It must take every rate from a dated parameter keyed by supply type, HSN or SAC, premises status and business date, never from the menu item alone. | Design decision: rates change by date and premises |
| SEC-RST-R-004 | A change of premises status must apply from 1 April and must not recompute posted bills. [India] | `S-RST-001`; Design decision: posted entries are never edited |
| SEC-RST-R-005 | Each menu item must be marked restaurant service, goods or liquor, with an override by channel that records who set it. [India] | `S-RST-009`, `S-RST-012`, `S-RST-013` |
| SEC-RST-R-006 | For a business with both a restaurant and a sweet counter, the system must keep separate sales series or channel tags and separate input records. [India] | `S-RST-043` |
| SEC-RST-R-007 | A GST rate applied to an item marked as alcoholic liquor is a check at level warn. [India] [decision SWEEP-SEC2-43] | `S-RST-013` |

### Orders and billing

| Id | Requirement | Basis |
|---|---|---|
| SEC-RST-R-008 | Every billed line should trace to an order, and billing one without an order is a check at level warn. A cancelled or changed KOT line must keep user, time and reason. [decision SWEEP-SEC2-63] | Design decision: control against unbilled food |
| SEC-RST-R-009 | The system must report KOT lines not billed at day close. Closing the shift with them is a check at level warn and appears on the owner's daily exception list; approval is an option the entity may set [decision OPUS-12]. From 28 December 2026 this replaces the default level ask for a reason of [decision SWEEP-SEC2-44]. | Design decision: same control |
| SEC-RST-R-010 | It must support split, merge and table transfer without losing the KOT trail. | Design decision: ordinary table service |
| SEC-RST-R-011 | It must compute tax on each rate group of the bill and round each tax component to the paisa; any whole-rupee bill rounding goes to the round-off account. | Design decision: core posting convention |
| SEC-RST-R-012 | Invoice and bill-of-supply numbers must be unique within a financial year and at most sixteen characters, with a series per outlet or till. [India] | `S-RST-021` |
| SEC-RST-R-013 | It must print the FSSAI number on every invoice, receipt, cash memo and bill. If no number is set for a food premises, the document still prints without it, with a warning and an exception. [India] [decision SWEEP-SEC2-45] | `S-RST-050`; Design decision: the exception gets the number set |
| SEC-RST-R-014 | A composition outlet must print a bill of supply headed with the required words and show no tax by default; charging tax is a check at level warn. [India] [decision SWEEP-SEC2-39] | `S-RST-018`, `S-RST-019` |
| SEC-RST-R-067 | A composition outlet that sells packaged goods, not restaurant service, through an app that collects tax at source must see a check at level warn that the composition option may end; the sale still posts. [India] | `S-LGS-121` |
| SEC-RST-R-015 | Where small unregistered sales are not individually invoiced, it must raise one consolidated invoice per day. [India] | `S-RST-020` |
| SEC-RST-R-016 | It must add no service charge by default. A configuration that adds one automatically is a check at level warn that shows what the consumer protection rule forbids. [India] [decision SWEEP-SEC2-46] | `S-RST-044` |
| SEC-RST-R-017 | A tip given voluntarily must be recorded outside the bill value as a payable to staff, with a payout register; it must not be posted to income. By default it carries no GST, a reading marked for the adviser. | `S-RST-047`; Design decision: it is not the restaurant's money |
| SEC-RST-R-018 | A complimentary item or void is a check at level warn and appears on the owner's daily exception list [decision OPUS-12], with approval an option the entity may set, and must still consume recipe stock if the food was made. From 28 December 2026 the level replaces the default ask for a reason of [decision SWEEP-SEC2-41]. | Design decision: food cost control |
| SEC-RST-R-065 | A bill cancelled or reduced after it was printed or settled, a discount above the limit set for the user's role, a change of tender after settlement and a reprint of a settled bill are each a check at level warn, with approval an option the entity may set [decision OPUS-12]. From 28 December 2026 this replaces the default level ask for a reason. A printed or settled bill is corrected by a credit note or a reversing entry and keeps its number; it is never deleted. The day-close report must list these events by user with count and value, and the owner can receive the list each day. | Design decision: retain the trail of cash and later changes. No theft rate verified |
| SEC-RST-R-066 | Cash paid out of the till (a market purchase, a supplier paid at the door, a staff advance, a refund) must be entered as a payout voucher with payee, purpose and amount, and an optional photo of the cash memo. A missing bill or an unregistered supplier does not stop the entry. The payout reduces the cash expected at day close, posts to the account chosen or to the unassigned postings account, and counts toward the per-payee daily limit in SEC-RST-R-055. Payouts with no supporting document are listed for review. | Design decision: show how each documented cash outflow affects the count. Frequency unverified |

### Aggregators and settlements

| Id | Requirement | Basis |
|---|---|---|
| SEC-RST-R-019 | For each app order the system must decide who pays the GST from premises status and supply type on the order date. [India] | `S-RST-032`, `S-RST-033` |
| SEC-RST-R-020 | Where the operator pays, it must post the sale without output tax and by default prints an order slip, not a tax invoice, for the diner. Issuing a second tax invoice for the same order is a check at level warn that says the operator has already invoiced it. [India] | `S-RST-034` |
| SEC-RST-R-021 | Where the premises is specified, app orders must carry output tax in the restaurant's books. [India] | `S-RST-033` |
| SEC-RST-R-022 | An order with restaurant food and other goods must be split, with tax and collection at source handled per line. [India] | `S-RST-036` |
| SEC-RST-R-023 | Sales on which the operator pays must count towards aggregate turnover. [India] | `S-RST-035` |
| SEC-RST-R-024 | It must report them in GSTR-1 Table 14(b) and GSTR-3B 3.1.1(ii), by operator GSTIN. [India] | `S-RST-037` |
| SEC-RST-R-025 | A payout import must match by order identifier. A statement whose lines do not add to the net amount is kept unposted with the difference shown. A user may post it with the difference on the unassigned postings account, with a reason; an API caller may ask for the same. A corrected statement can be loaded at any time. A feed message whose parts do not add up to its own control totals is kept as evidence and is not posted until it is corrected, by a new version from the source or by a person's correction, as for every [feed](/core/external-subledgers/#the-contract) [decision OPUS-15]. Corrections to posted shares are linked adjustments. [decision SWEEP-SEC2-47] | Design decision: control totals, as in [external sub-ledgers](/core/external-subledgers/) |
| SEC-RST-R-026 | It must show commission, advertising, penalties, GST on fees, tax deducted and tax collected as separate lines. | `S-RST-058` |
| SEC-RST-R-027 | It must check tax deducted against the dated `it.tds.eco` rate and raise an exception for a difference above one rupee. | `02-046`; Design decision: tolerance is a setting |
| SEC-RST-R-028 | It must age unsettled orders against the contract payout cycle and warn before the dispute window closes. | `08-172`, `S-RST-058` |
| SEC-RST-R-029 | Re-importing the same statement must not post twice. An app order that reaches the books both through the point of sale day close and through the operator's order list or payout statement must post one sale, identified by the operator's order identifier; the second arrival links to the first. | Design decision: idempotency; an event is counted once |
| SEC-RST-R-064 | Each app order must hold the menu value, the discount funded by the restaurant, the discount funded by the operator, and the packing and delivery charges as separate amounts. The sale posts net of the restaurant-funded discount only. The payout match (SEC-RST-R-025) must show, per order, the discount the operator charged to the restaurant against the campaign the restaurant agreed to, and raise an exception for a difference above the tolerance in SEC-RST-R-027. | Design decision: a seller-funded discount is a reduction of the sale, and funding disputes are a test case. Owners also report ad disputes `D-RST-001` and `D-RST-002` |

### Input tax credit

| Id | Requirement | Basis |
|---|---|---|
| SEC-RST-R-030 | For an outlet taxed without credit, purchase GST must be added to cost by default. [India] | `S-RST-005` |
| SEC-RST-R-031 | From 1 November 2026 it must allow credit on a bill marked as same-line restaurant service from a premises that is not specified, and on same-line outdoor catering up to the capped central tax and equal state share. [India] | `S-RST-006`, `S-RST-007`, `01-279`; `S-LGS-021`; the capped amount is the lower of the tax charged and 2.5% of the input value for central tax, with an equal State cap or 5% for integrated tax |
| SEC-RST-R-032 | Where one registration has supplies with and without credit, it must apportion common credit each tax period. [India] | `S-RST-005`, `S-RST-014` |
| SEC-RST-R-033 | It must reverse credit already taken on stock destroyed, spoiled, written off or given free. [India] | `S-RST-016` |
| SEC-RST-R-034 | It must add reverse-charge liability on rent from an unregistered landlord, except for composition outlets. [India] | `01-073`, `01-269` |

### Advances, events and canteens

| Id | Requirement | Basis |
|---|---|---|
| SEC-RST-R-035 | A booking advance for a service must produce a receipt voucher and tax on the receipt date. [India] | `S-RST-022`, `S-RST-023` |
| SEC-RST-R-036 | A goods-only advance order of a non-composition outlet must not be taxed on receipt. [India] | `01-043` |
| SEC-RST-R-037 | The final invoice must list and adjust each advance so tax is not paid twice. | `S-RST-023` |
| SEC-RST-R-038 | A refund without supply must produce a refund voucher; a forfeited amount must be taxed as the event would have been. [India] | `S-RST-022`, `S-RST-025` |
| SEC-RST-R-039 | Place of supply for catering must be the place of performance, with a warning where it is in a state with no registration. [India] | `01-040` |
| SEC-RST-R-040 | A canteen contract must bill the client per head or per meal from attendance counts, and keep client-supplied stock out of own stock. | Design decision: common contract form, not sourced |

### Stock, recipes and kitchens

| Id | Requirement | Basis |
|---|---|---|
| SEC-RST-R-041 | A recipe must be versioned and dated; consumption must use the version in force on the sale date. | Design decision: reproducible food cost |
| SEC-RST-R-042 | Consumption must post from sales or production notes, and a count difference must post to a variance account with a reason. | `S-RST-056` |
| SEC-RST-R-043 | Wastage and staff meals must be separate entries with their own accounts. | `S-RST-030` |
| SEC-RST-R-044 | Stock records of a regular taxpayer must show opening, receipts, supplies, losses, gifts and wastage. [India] | `S-RST-030` |
| SEC-RST-R-045 | Staff meals given under the employment contract must not create a GST supply; any recovery from pay must be flagged for review. [India] | `S-RST-026` |
| SEC-RST-R-046 | A transfer within one GSTIN must issue a delivery challan and post no revenue. [India] | `S-RST-029` |
| SEC-RST-R-047 | A transfer to another GSTIN must issue a tax invoice at a valuation-rule value, and must not default to cost where the recipient lacks full credit; choosing cost there is a check at level warn. [India] [decision SWEEP-SEC2-48] | `S-RST-027`, `S-RST-028` |
| SEC-RST-R-048 | Where consignment value crosses `gst.ewb.threshold`, moving goods without an e-way bill is a check at level warn, and the user is told before dispatch. No e-way bill number is ever made up. [India] [decision SWEEP-SEC2-49] | `01-110`, `01-111` |

### Liquor

| Id | Requirement | Basis |
|---|---|---|
| SEC-RST-R-049 | Liquor stock, sales and tax must be held apart from GST supplies, with state VAT from a state parameter. [India] | `S-RST-013`, `S-RST-054` |
| SEC-RST-R-050 | It must keep opening, receipt, sale, breakage and closing quantity by brand and pack size, with the extra entries (such as bottle opening) set by a per-state register parameter. [India] | Design decision: liquor registers vary by state and current rules were not verified |
| SEC-RST-R-051 | It must record tax collected on liquor purchases as a tax credit and match it to the annual credit statement. [India] | `02-080`, `02-266` |
| SEC-RST-R-052 | Electing composition while any liquor item is active is a check at level warn that shows what the law does not allow. [India] [decision SWEEP-SEC2-50] | `S-RST-017` |

### Compliance and reporting

| Id | Requirement | Basis |
|---|---|---|
| SEC-RST-R-053 | It must track turnover against composition, FSSAI, e-invoice and audit thresholds and warn before each is crossed. [India] | `01-012`, `S-RST-048`, `01-084`, `02-130` |
| SEC-RST-R-054 | A cash receipt that takes one person, day or event to `it.cash.receipt.limit` or above, counting earlier receipts, is a check at level warn that shows the consequence in law. [India] [decision SWEEP-SEC2-1] | `02-137` |
| SEC-RST-R-055 | It must flag a cash payment to one payee in one day above the expense limit. [India] | `02-139` |
| SEC-RST-R-056 | It must show calories, veg or non-veg mark and allergens on menu output where the business is covered. [India] | `S-RST-053` |
| SEC-RST-R-057 | It must print or label a best-before date for loose sweets on tray labels. [India] | `S-RST-052` |
| SEC-RST-R-058 | It must keep a used-oil record where daily frying oil exceeds the parameter `fssai.uco.litres_per_day`. [India] | `S-RST-051` |
| SEC-RST-R-059 | It must retain books for at least the statutory period. [India] | `S-RST-031` |

### Franchise

| Id | Requirement | Basis |
|---|---|---|
| SEC-RST-R-060 | Royalty must be computed from a dated contract on its defined base, and a late refund must adjust the affected statement. | Design decision: see [organisation patterns](/multi-entity/patterns/) |
| SEC-RST-R-061 | The royalty invoice must carry GST, and the franchisee's entry must deduct tax where it is a deductor, on the royalty without separately shown GST. [India] | `01-276`, `02-040`, `02-021`, `S-LIT-004` |
| SEC-RST-R-062 | Network sales reports must keep franchisee sales apart from the franchisor's revenue. | Design decision: the franchisee is the seller |
| SEC-RST-R-063 | Closing a cash receipt above the parameter `it.pan.cash.hospitality` without the payer's PAN or a Form 97 declaration is a check at level warn; the receipt stays on the exception list until captured. [India] [decision SWEEP-SEC2-2] | `S-RST-060` |

## Edge cases and scenarios

The entity may raise any check named below. Overrides are recorded as described under Requirements.

| # | Situation | Treatment |
|---|---|---|
| 1 | A diner disputes a dish after the day is closed | Credit note against the original invoice and refund (J15). Never edit the bill. |
| 2 | An app cancels an order after the food was made | Reverse the J2 sale if no payment is due; move the recipe cost to wastage. If the operator pays compensation, book it as other income and send its GST treatment for review. |
| 3 | A refund appears in a later month's payout | Post a sales return in the month of the refund, linked to the order; report net in Table 14(b) or 14A(b) as the portal allows. |
| 4 | A hotel restaurant's room value crossed ₹7,500 once last year | The premises is specified for this whole year: 18% with credit, and app orders are taxed by the restaurant (`S-RST-001`, `S-RST-033`). |
| 5 | A stand-alone restaurant wants 18% to recover credit | Warn that the law does not allow it (`S-RST-003`). [decision SWEEP-SEC2-42] |
| 6 | A composition cafe adds a beer licence in June | Warn on the liquor item that the cafe must first leave composition, from a date before the first sale (`S-RST-017`). [decision SWEEP-SEC2-50] |
| 7 | A composition restaurant crosses the ceiling mid-year | Composition lapses that day (`01-012`; CGST section 10(3)). Switch the series to tax invoices and flag opening-stock credit for review. |
| 8 | A banquet of ₹3,00,000 is paid partly as ₹2,10,000 cash across two days | Warn on cash that takes the event to the limit and ask for a banking mode (`02-137`). [decision SWEEP-SEC2-1] |
| 9 | A booking advance is received in March and the event is in May | Tax in March with a receipt voucher; adjust on the May invoice (`S-RST-023`). |
| 10 | A customer cancels and the whole advance is refunded | Refund voucher and reversal of the advance entry and tax: Dr Customer advances ₹50,000, Dr CGST ₹1,250, Dr SGST ₹1,250; Cr Bank ₹52,500. |
| 11 | A sweet shop takes an advance for 200 boxes for a wedding | Goods: no tax on receipt for a non-composition seller (`01-043`). If the order includes catering service, treat as a service advance. |
| 12 | A central kitchen sends food to an outlet in another state at cost | Warn: the law values it under the distinct-persons rule, not at cost (`S-RST-028`). [decision SWEEP-SEC2-48] |
| 13 | An outlet buys 5% restaurant service from another cloud kitchen to fill an order | From 1 November 2026 the credit is allowed if the supplier is not at specified premises (`S-RST-006`); before that date, add the tax to cost. |
| 14 | A franchisee restates last month's sales after royalty was billed | Recompute the statement; raise a credit or debit note; correct the tax deducted in the next payment. |
| 15 | A tray of sweets passes its best-before date | Selling it is a check at level ask for a reason [decision SWEEP-SEC2-12]; the normal route is to write off to wastage, reverse any credit taken (J11; `S-RST-016`, `S-RST-052`). |
| 16 | A guest insists the printed bill's service charge be removed | It must not have been added (`S-RST-044`). If an old setting added it, refund it, reverse its posting and tax by credit note, and fix the setting. |
| 17 | A till is short by ₹300 | Post to cash short or over with the cashier's name; do not reduce sales. |

## Not verified and open questions

| Item | Status |
|---|---|
| Voluntary tips | No official text read says that a voluntary tip passed to staff is outside the value of the meal, so R-017 keeps it out as a reading (needs adviser). |
| State VAT rates and excise licences | Every State value is loaded in the State overlay and shown as not loaded until then (State-specific). |
| Loose-sweet dating and calorie display | Later FSSAI amendments to these two rules were not read (needs live access). |
| Bar registers | The register format of each State, including the rules under the Andhra Pradesh 2025-28 bar policy, is a State parameter (State-specific). |
| Service charge appeal | The industry appeals admitted on 19 November 2026 are pending with no interim relief (`S-RST-046`), so the present ban is applied and may change (unsettled law). |

## Verification

Checked on 27 December 2026 by a second reviewer. 55 statutory claims were re-opened: 53 confirmed, 1 corrected, 1 unconfirmed. One claim was added (`S-RST-060`). Several confirmations rest on secondary copies, as marked in the claims file. On 28 December 2026 the credit rule in notification 06/2026 was matched to a reading of the official repository (`S-LGS-021`); the 18% catering rate still rests on a tax portal's copy of the official questions and answers. Recipe, canteen and sub-type practice on this page is common practice and carries no claim.

Corrections and additions:

- Delivery services through an e-commerce operator (`S-RST-038`): 5% without credit is notified from 1 November 2026, not only recommended.
- Andhra Pradesh bar registers (`S-RST-055`): unconfirmed, because a 2025-28 bar policy has replaced the period of the 2022 rules.
- Added: PAN or Form 97 for cash above ₹1,00,000 paid to a hotel or restaurant.

## Sources

### Primary

- [Notification No. 05/2025-Central Tax (Rate)](https://gstcouncil.gov.in/sites/default/files/2025-01/ctr05-2025.pdf)
- [56th GST Council press release](https://gstcouncil.gov.in/sites/default/files/2025-09/press_release_press_information_bureau.pdf)
- [Consolidated rate notification 11/2017 (UTGST), GST Council](https://gstcouncil.gov.in/sites/default/files/2024-02/consolidated_notification_ugst_11.pdf)
- [CBIC Circular 164/20/2021-GST](https://www.compassindia.com/wp-content/uploads/2021/10/Circular-No.-164_2021_GST.pdf)
- [Central Goods and Services Tax Act, 2017 (consolidated copy, Maharashtra GST department)](https://mahagst.gov.in/public/uploads/mvatservices/1760513164CGST_Act.pdf)
- [Central Goods and Services Tax Rules, 2017, Part A (CBIC)](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)
- [CBIC Circular 178/10/2022-GST](https://www.gstcouncil.gov.in/sites/default/files/2024-06/cir-178-08-2022-cgst.pdf)
- [CBIC Circular 172/04/2022-GST](https://gstcouncil.gov.in/sites/default/files/2024-06/cir-172-04-2022-cgst.pdf)
- [CBIC Circular 167/23/2021-GST](https://www.gstcouncil.gov.in/sites/default/files/2024-06/circular-167-2021-gst.pdf)
- [GSTN advisory on GSTR-1 Tables 14 and 15](https://tutorial.gst.gov.in/downloads/news/updated_advisory_new_table1415_cr23892_sj_10.01.2024.pdf)
- [57th GST Council press release](https://gstcouncil.gov.in/sites/default/files/2026-10/press_release_0.pdf)
- [Notification No. 9/2025-Integrated Tax (Rate), ICAI updated copy](https://courier.cbic.gov.in/ECCS/advisory/2025/NOTIFICATION%20NO.%209_2025-INTEGRATED%20TAX%20(RATE%29%20-1759486719.pdf)
- [PIB release 2213227: Mandatory levy of service charge violates consumer law (CCPA)](https://consumeraffairs.gov.in/public/upload/admin/cmsfiles/pressRelease/Mandatory_Levy_of_Service_Charge_by_Restaurants_Violates_Consumer_Law_CCPApress_release.pdf)
- [FSSAI FAQs on the Licensing and Registration Amendment Regulations, 2026](https://fssai.gov.in/upload/advisories/2026/03/69c6a23234827order_27032026.pdf)
- [RUCO booklet (FSSAI, Eat Right India)](https://eatrightindia.gov.in/ruco/file/ruco_booklet.pdf)
- [Notification 14/2019-Central Tax](https://www.gstcouncil.gov.in/sites/default/files/2024-05/notfctn-14-central-tax-english-2019.pdf)
- [Notification 84/2020-Central Tax](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-84-central-tax-english-2020.pdf)
- [Notification 78/2020-Central Tax](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-78-central-tax-english-2020.pdf)
- [GSTN advisory on HSN Table 12](https://tutorial.gst.gov.in/downloads/news/updated_advisory_hsn_table12_25042025.pdf)
- [CBIC FAQ on restaurant service at specified premises (Karnataka GST)](https://gst.karnataka.gov.in/latestupdates/GSTFAQ28325.pdf)
- [Integrated GST Act, 2017 (Maharashtra GST copy)](https://mahagst.gov.in/public/uploads/mvatservices/1760350876IGST_Act.pdf)
- [Notification 66/2017-Central Tax](https://www.gstcouncil.gov.in/sites/default/files/2024-05/notfctn-66-central-tax-english.pdf)
- [Notification 09/2024-Central Tax (Rate)](https://gstcouncil.gov.in/sites/default/files/2024-10/ctr-09-2024.pdf)
- [Notification 70/2020-Central Tax](https://gstcouncil.gov.in/sites/default/files/2024-05/notfctn-70-central-tax-english-2020.pdf)
- [Notification 10/2023-Central Tax](https://gstcouncil.gov.in/sites/default/files/2024-05/10ct_eng.pdf)
- [Notification 12/2024-Central Tax](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-12-2024-11072024.pdf)
- [Notification 52/2018-Central Tax](https://www.gstcouncil.gov.in/sites/default/files/2024-05/notfctn-52-central-tax-english-new.pdf)
- [Notification 15/2024-Central Tax](https://gstcouncil.gov.in/sites/default/files/2024-09/central-tax-15-2024-11072024.pdf)
- [GST Council newsletter, January 2025](https://gstcouncil.gov.in/sites/default/files/2025-02/january_2025_newsletter.pdf)
- [CBIC GST rate schedule for goods and services](https://cbic-gst.gov.in/hindi/gst-goods-services-rates.html)
- [Gazette: Notification 06/2026-Integrated Tax (Rate)](https://egazette.gov.in/WriteReadData/2026/277456.pdf)
- [Notification 09/2026-Central Tax (Rate)](https://gst.karnataka.gov.in/Documents/NOTIFICATIONS/CTR0931126.pdf)
- [GSTN user manual for GSTR-3B](https://tutorial.gst.gov.in/userguide/returns/GSTR3B.htm)
- [Income-tax Act, 2025, as amended by the Finance Act, 2026](https://www.incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf)
- [Income-tax Act, 2025 (Gazette)](https://egazette.gov.in/WriteReadData/2025/265620.pdf?v=20261126184718)
- [Finance Act, 2026 (Gazette)](https://egazette.gov.in/WriteReadData/2026/271439.pdf)
- [Income-tax Rules, 2026](https://www.incometax.gov.in/iec/foportal/sites/default/files/2026-03/En-Notified-IT-Rules-2026-20-03-2026.pdf)

### Product documentation

- [Petpooja restaurant inventory management](https://www.petpooja.com/poss/restaurant-inventory-management-software)
- [Petpooja QSR billing](https://www.petpooja.com/QSR-billing-PoS)
- [GoFrugal restaurant accounting software](https://www.gofrugal.com/restaurant/accounting-software/)
- [F&Bos restaurant franchise management](https://fandbos.com/restaurant-franchise-management-software)
- [UrbanPiper reconciliation case study](https://www.urbanpiper.com/case-study/the-pizza-bakery-reconciliation-tool)
- [GoFrugal restaurant inventory management](https://www.gofrugal.com/restaurant/inventory-management/)

### Secondary

- [Notification 06/2026-Central Tax (Rate), copy hosted by CA Alley](https://www.caalley.com/gst26/cgst-rate-notification-06.pdf)
- [FAQs on restaurant service supplied at specified premises (reproduced by TaxGuru)](https://taxguru.in/goods-and-service-tax/faqs-restaurant-service-supplied-specified-premises.html)
- [Notification 06/2026-Central Tax (Rate): summary with extracts (ecomca)](https://ecomca.in/updates/gst/gst-notification-06-2026-central-tax-rate/)
- [Decoding GST on dining bills (TaxGuru)](https://taxguru.in/goods-and-service-tax/decoding-gst-dinning-bills-01st-november-2026.html)
- [Notification No. 17/2021-Central Tax (Rate) (reproduced by TaxGuru)](https://taxguru.in/goods-and-service-tax/notification-no-17-2021-central-tax-rate-dated-18-11-2021.html)
- [Latest amendments for hotels and restaurants (TaxGuru)](https://taxguru.in/goods-and-service-tax/latest-amendments-hotel-industry-restaurants.html)
- [Sale of sweets, namkeens through restaurant (TaxGuru, AAAR Uttarakhand, Kundan Mishthan Bhandar)](https://taxguru.in/goods-and-service-tax/gst-sale-sweets-namkeens-cold-drinks-edible-items-restaurant.html)
- [LiveLaw: appeals admitted, no interim relief](https://www.livelaw.in/high-court/delhi-high-court/delhi-high-court-admits-restaurants-appeals-against-ban-on-mandatory-service-charge-grants-no-interim-relief-559090)
- [ITC Limited v. CIT, Supreme Court (itatonline report)](https://itatonline.org/archives/itc-limited-vs-cit-supreme-court-s-15-17-192-concept-of-salary-explained-held-that-as-tips-are-paid-to-employees-of-the-assessee-from-an-outsider-on-a-voluntary-basis-and-the-employees-ha/)
- [FSSAI mandates licence number on bills (Food Safety Works)](https://foodsafetyworks.com/news/fssai-mandates-mentioning-of-license-registration-number-on-bills/)
- [Display best before date on loose sweets (Complinity, FSSAI order of 25 September 2020)](https://complinity.com/legal-update/display-best-before-date-in-case-of-non-packaged-loose-sweets-by-food-business-operators-from-1st-october-2020-2493/)
- [Labelling and display guide (GFI India)](https://gfi-india.org/wp-content/uploads/2024/08/Labelling-and-display.pdf)
- [Maharashtra raises VAT on permit room liquor (TaxScan)](https://www.taxscan.in/maharashtra-govt-raises-vat-on-liquor-in-permit-rooms-by-5-prices-go-up/335224)
- [Andhra Pradesh bar licence rules, 2022 (LegitQuest copy)](https://www.legitquest.com/act/andhra-pradesh-excise-lease-of-right-of-selling-by-bar-grant-and-conditions-of-licence-rules-2022/c510)
- [Reconciling Swiggy and Zomato payouts (MenuHelper)](https://www.menuhelper.in/blog/reconciling-swiggy-zomato-payouts-2026)
