---
title: "Sector pain points: what hurts, and how well the packs answer it"
description: "A senior-model review of all 35 sector packs: 465 pain points in the user's own terms, the ten themes that repeat across sectors, how well the requirements answer them, and what that means for what to build first."
sidebar:
  order: 20
---

A sector pack is only worth building if it removes something that hurts. This page looks at the 35 [sector packs](/sectors/) from the user's side: what an owner, an accountant or a person at the counter in India would actually complain about, whether the pack's requirements answer it, and what repeats across sectors often enough to be built once in the core.

## How this was made, and how far to trust it

- **Who did it.** On 28 December 2026 the most capable model available read every sector page in full, in five independent runs of seven packs each. Until then the packs had been researched, written, verified and revised by cheaper models.
- **Two jobs.** Each run audited its packs for wrong accounting, wrong or inconsistent tax logic, weakened firm points, leftover rigidity and vague requirements, and fixed what it found on the page. It then listed each sector's pain points in the user's terms, ranked them from 1 (would make this user switch software) to 4, and named the requirements that answer each.
- **Evidence.** Of 465 pain points, 269 point to a sourced claim on the sector page and 196 are the reviewing model's own judgement of how such a business runs. The second kind is informed opinion, not research. **No owner, accountant or counter clerk was interviewed for any of this.** Treat the ranking as a hypothesis to test with ten real users per sector, not as a finding.
- **Themes.** The ten themes below are the orchestrating model's reading of the top-ranked pains. The counts come from keyword matching, where a pain is counted under the first theme it matches and 44 of the 249 top-ranked pains matched none. They show relative weight, not exact size.
- **Answer quality** is the reviewing model's opinion of the page it had just corrected. Nothing has been built or tested.

## The numbers

| | Count |
|---|---|
| Sector packs reviewed | 35 |
| Pain points recorded | 465 |
| Ranked 1 or 2 (would switch, or close to it) | 249 |
| Of those, judged fully answered by the pack | 166 |
| Of those, answered only in part | 83 |
| Audit findings | 169 (6 high, 94 medium, 69 low) |
| Findings fixed on the page | 146 |

Who feels the pain: owners in 205 cases, accountants in 211, counter staff in 32. When: monthly 194, daily 83, weekly 91, year-end 60, on a notice 37.

## Ten themes that repeat across sectors

| Theme | Top-ranked pains matched | Sectors | Fully answered | Partly |
|---|---|---|---|---|
| Cash leaks where it is collected | 41 | 25 | 24 | 17 |
| Tax surprises found late | 28 | 20 | 25 | 3 |
| The same thing is typed twice | 25 | 18 | 15 | 10 |
| Nobody knows bill by bill who owes what | 21 | 18 | 14 | 7 |
| Money arrives as a lump sum and cannot be tied back | 24 | 16 | 18 | 6 |
| Credits owed by suppliers and principals arrive late and unexplained | 23 | 14 | 13 | 10 |
| Paying before being paid | 16 | 14 | 7 | 9 |
| Stock is somewhere else, or the book and the shelf disagree | 19 | 13 | 15 | 4 |
| Profit is not known until it is too late | 6 | 5 | 4 | 2 |
| Someone outside demands proof the books cannot produce | 2 | 2 | 2 | 0 |

### Cash leaks where it is collected

- *Retail counters and chains:* The till is short at night and nobody can say whether it was wrong change, a voided bill or a refund with no bill.
- *Hotels and lodging:* Rooms are sold for cash and never entered, or a charge is voided after the guest pays.
- *Education, coaching and charitable trusts:* Fees paid at the counter in cash do not all reach the bank: receipts are cancelled, back-dated or a concession is written in afterwards.
- *Petrol pumps and fuel stations:* Each shift, the cash handed in does not match the nozzle readings and the attendant blames the meter.

**What it means for the product.** The first thing an owner wants from software is to stop losing cash they cannot see. The answer is not a lock on the counter but a trail: every void, discount, cancellation and refund after money was taken is recorded with who and why, every collector, driver and site supervisor has a running account that must come back to zero, and the owner gets one short daily list of what does not add up. This is the flexibility principle doing real work: nothing is refused, everything is seen.

### Tax surprises found late

- *Education, coaching and charitable trusts:* The trust learns in March that it has not applied 85% of its income.
- *Exporters of goods:* My IGST refund is stuck because the invoice in GSTR-1 and the shipping bill do not match and I find out weeks later.
- *IT, software and SaaS companies:* Cloud, design and developer tools from abroad are paid by card every month and nobody raises the reverse charge or the self-invoice, until the auditor adds up a year of it.
- *Services and professional firms:* Clients deduct tax from every payment but the credit does not show in the annual tax statement, or shows in the wrong year or under the wrong section, and the firm finds out at return time.

**What it means for the product.** These are the packs' strongest area: 25 of the 28 top pains matched here were judged fully answered. The pattern users describe is always the same, a problem that existed for months and surfaced at year end or in a notice. The product answer is a standing exception list that ages: tax deducted that has not appeared in the credit statement, reverse charge not raised on a foreign card payment, a job-work challan near its limit, a trust behind on the 85% test in December instead of March.

### The same thing is typed twice

- *Retail counters and chains:* A 100-line distributor bill has to be typed in item by item, with MRP and batch, before the goods can be sold.
- *Education, coaching and charitable trusts:* The fee software says one thing and the books another, and dues per student are rebuilt by hand each term.
- *Manpower, security and facility-service agencies:* Attendance at site, payroll and the client bill are kept in three places and never agree; the client cuts the bill for vacant posts.
- *Wholesale trade and distribution:* Every bill is made in the principal company's distributor system and then keyed again into our own books.

**What it means for the product.** The purchase bill is the largest single typing job in Indian trade, and the second set of books (the principal's distributor system, the government fertiliser machine, the fee or hotel software) is the next. This is where an AI-first, API-first product has its clearest edge: read the supplier's e-invoice or a photo into a draft purchase with batch, expiry, price and scheme; take the other system's export as the source instead of asking for a second entry; and show the differences, not the data.

### Nobody knows bill by bill who owes what

- *Wholesale trade and distribution:* Retailers pay part of a bill, in cash to the salesman, and we do not know bill by bill who owes what on each beat.
- *Services and professional firms:* Clients pay late and short, and the firm chases the gross invoice amount when part of the gap is tax deducted, so old invoices stay open for small unexplained differences.
- *Agri-input dealers:* Most sales in sowing season are on credit until harvest, and the dealer's only record is a notebook the farmer disputes when the crop is sold.
- *Housing societies, resident associations and clubs:* Members pay by bank transfer without the flat number, and the treasurer spends evenings guessing who paid; receipts go out late and interest is charged to people who paid on time.

**What it means for the product.** Bill-by-bill dues is the feature Tally users already rely on, so parity is the floor. What users add on top is the way they chase: by salesman and beat, by broker and town, by site, by farmer and season. Deductions the customer makes without asking (tax, rate difference, old returns) must be classified at receipt so the unexplained remainder is small and visible.

### Money arrives as a lump sum and cannot be tied back

- *Hotels and lodging:* Online travel agents pay out net of commission, GST collected at source and income tax, and the payout cannot be tied to stays.
- *Insurance and financial-product agents:* Each principal sends its commission statement in a different format and I cannot tell if I was paid for everything I sold.
- *Electronics, mobile and appliance retail:* Finance companies pay for financed sales days later, net of charges, and some delivery orders are never paid.
- *Government contractors and suppliers:* The department credits a lump sum with no advice and I cannot tell what was deducted or why it is short.

**What it means for the product.** Marketplaces, travel portals, insurers, finance companies, card and UPI acquirers, government departments and principals all pay net and in bulk. The product needs one settlement-matching engine, not one per sector: import the payer's statement, tie each line to a document, post the fees, tax deducted and short payment to their own accounts, and leave what is unexplained on a list with an age. Each sector pack then only supplies the statement format and the names of the deductions.

### Credits owed by suppliers and principals arrive late and unexplained

- *Retail counters and chains:* The distributor's scheme or rate-difference credit note arrives two months late and nobody knows which bills or claims it covers.
- *Wholesale trade and distribution:* Scheme, damage and rate-difference claims on the principal sit unpaid for months and nobody knows which are approved, short-paid or lapsed.
- *Exporters of goods:* The buyer has paid, but the shipping bill still shows unrealised at the bank because nobody tagged the remittance to it.
- *Electronics, mobile and appliance retail:* My margin is in brand schemes paid later, and I do not know which claims are paid, short or lapsed.

**What it means for the product.** For dealers and distributors the margin is the scheme. The product should treat a claim on a principal as a document with a life: raised, acknowledged, approved, received as a credit note, short or lapsed, with the purchase bills it relates to. Accruing expected scheme income and reversing it when the note arrives (once, not twice) is the accounting half; the ageing list the owner takes to the company salesman is the half they will pay for.

### Paying before being paid

- *Petrol pumps and fuel stations:* Transporters take diesel on credit slips; slips get lost, statements go late and the customer disputes the total.
- *Real-estate brokers and channel partners:* GST is paid from the broker's pocket on invoices that the developer settles three to six months later.
- *Manpower, security and facility-service agencies:* Wages must be paid by the 7th but clients pay after 45 to 90 days, so the agency borrows to run payroll.
- *Government contractors and suppliers:* I pay GST on a bill the month I raise it and the department pays me four months later.

**What it means for the product.** This is the theme the packs answer worst (9 of 16 only partly), and software cannot fix it, only show it. What it can do: a cash calendar that puts wages, GST and supplier dates against expected receipts; cost of credit per customer; and a route to invoice discounting where the buyer is on a receivables platform. Being honest that this is visibility and not a cure is better than promising more.

### Stock is somewhere else, or the book and the shelf disagree

- *Manpower, security and facility-service agencies:* The client will not release payment until it gets wage registers, PF and ESI challans and the licence for that site and month.
- *Manufacturing and job work:* Book stock never matches the floor, so year-end stock is whatever the auditor and I agree on.
- *Jewellery:* I give gold to karigars and argue every month over how much they hold and how much loss is fair.
- *Textile and garment trade:* Grey fabric lies at several mills for weeks, comes back short, and the mill bill arrives later, so the trader does not know what is where or what the finished lot cost.

**What it means for the product.** Goods at a job worker, a karigar, a processing mill or in a tank are still the owner's stock and the usual place for loss. The inventory module already carries location and third-party stock; the packs add the sector's unit (grams and purity, metres, litres by dip) and the allowed loss. The gap users feel is the reconciliation statement they can put in front of the other party.

### Profit is not known until it is too late

- *Importers and traders of imported goods:* The true cost of an item is not known until the last freight or clearing bill arrives, so goods are priced on a guess.
- *Manufacturing and job work:* I do not know what one piece really costs me; the price I quote is a guess.
- *Construction, contractors and real estate:* The owner cannot say whether a running job is making money until it is finished, because cost to complete is never updated and work done is not compared with cost booked.

**What it means for the product.** Few pains matched this by keyword, but it sits behind many others. Job, site, route, vehicle and product margin all need cost to arrive on time, which loops back to site cash, late supplier bills and landed cost. Dimensions in the core make the report possible; the discipline of capturing cost early is what makes it true.

### Someone outside demands proof the books cannot produce

- *Importers and traders of imported goods:* The bank keeps chasing for bills of entry not matched to payments, and for advances with no import shown.

**What it means for the product.** Clients who will not pay without wage registers and challans, funders who each want their own report, banks chasing bills of entry. These are document packs assembled from data already in the books, and a natural job for an agent: build the pack, say what is missing.

## What this says about what to build first

This section is the orchestrating model's reasoning from the themes above. It is an argument, not a measurement.

1. **The wedge is not accounting.** Almost none of the top-ranked pains is about the ledger. Users assume the ledger works. They would switch for the things around it: cash they cannot see, settlements they cannot tie back, credits they cannot chase, bills they have to type. Correct books are the entry ticket; these are the reasons to move.
2. **Four engines cover most of it.** A settlement-matching engine, a claims-on-principal tracker, a control trail for cash and field staff, and document capture for purchase bills between them touch the largest themes above. Each is general: the sector pack supplies formats, names and tolerances. That argues for building them in the core or the modules once, and keeping packs thin.
3. **Owners and accountants want different products.** Owners' pains are daily and about loss and visibility. Accountants' pains are monthly and about reconciliation and filing. The owner decides the purchase and the accountant decides whether it stays. A phone-sized daily exception list for the owner and a month-end reconciliation workbench for the accountant are two faces of the same data.
4. **This is where an AI-first product is different in kind.** Reading a supplier bill into a draft, matching a payout file to documents, explaining a short payment, assembling a compliance pack for a client and chasing a claim are all tasks an agent can do through the same API a person uses. A desktop product built around fast keyboard entry speeds up typing; an agent can remove much of it.
5. **Flexibility is a selling point only with the trail.** The cash theme shows why "never block the user" and "the owner can see everything" belong together. A product that refuses a void sends the counter back to paper. A product that allows it and tells the owner by evening is the one the owner wants.
6. **Be honest about working capital.** Paying before being paid is the pain the packs answer worst, and software cannot cure it. Visibility, cost of credit per customer and a route to receivables financing are the truthful offer.
7. **Statutory compliance is necessary and does not differentiate.** It is the best-answered theme and every competitor claims it. What users describe is not missing features but late discovery, so the differentiator is the ageing exception list, not another return format.

## The sharpest pain in each sector

"Top pains answered" counts the sector's pains ranked 1 or 2 that the reviewer judged fully answered.

| Sector | The pain ranked first | Who | Top pains answered |
|---|---|---|---|
| [Agri-input dealers](/sectors/agri-input-dealers/) | Most sales in sowing season are on credit until harvest, and the dealer's only record is a notebook the farmer disputes when the crop is sold. | owner | 4 of 6 |
| [Agricultural and commodity trade](/sectors/agri-and-commodity-trade/) | Each farmer takes advances through the season and settles at harvest, and the interest working is done by hand in the khata, so every settlement is an argument. | owner | 4 of 7 |
| [Automobile dealers and workshops](/sectors/automobile-dealers-and-workshops/) | The manufacturer scheme credit note arrives months later as one lump and nobody knows which chassis or which scheme it covers, so unpaid schemes are never chased. | accountant | 7 of 8 |
| [Charities, NGOs and religious trusts](/sectors/charities-ngos-and-religious-trusts/) | Each funder wants its own spend report by budget line, and the accountant builds them from cost centres and spreadsheets because the books cannot hold funds and grants properly. | accountant | 9 of 11 |
| [Chit funds and nidhi companies](/sectors/chit-funds-and-nidhi-companies/) | Collectors take daily and monthly instalments in cash at the subscriber's door, and some of it is handed in late, short or never, with the subscriber holding a handwritten receipt. | owner | 1 of 6 |
| [Clinics, hospitals and diagnostics](/sectors/clinics-hospitals-and-diagnostics/) | The TPA pays a lump sum weeks later for many claims, short of what was billed, and nobody ties each deduction to a bill, so the claims receivable sits overstated for years. | accountant | 5 of 7 |
| [Construction, contractors and real estate](/sectors/construction-and-real-estate/) | The department or client pays an RA bill short with no breakup, and nobody knows how much was retention, income tax, GST TDS, cess, penalty or simply withheld. | accountant | 3 of 9 |
| [Dairies, farmer producer companies and agro-processing mills](/sectors/dairies-farmer-producer-companies-and-agro-mills/) | Every ten days I work out each farmer bill from two shifts a day of weight, fat and SNF, less feed, advances and loan instalments, and one mistake sends the farmer to the rival centre. | accountant | 6 of 8 |
| [E-commerce and direct-to-consumer sellers](/sectors/ecommerce-and-d2c-sellers/) | The marketplace pays a lump sum every few days and I cannot tell which orders it covers or whether commission, weight-slab shipping and fixed fees were charged at the right rate. | accountant | 6 of 7 |
| [Education, coaching and charitable trusts](/sectors/education-and-trusts/) | Fees paid at the counter in cash do not all reach the bank: receipts are cancelled, back-dated or a concession is written in afterwards. | owner | 6 of 7 |
| [Electronics, mobile and appliance retail](/sectors/electronics-mobile-and-appliance-retail/) | My margin is in brand schemes paid later, and I do not know which claims are paid, short or lapsed. | owner | 4 of 7 |
| [Exporters of goods](/sectors/exporters-of-goods/) | My IGST refund is stuck because the invoice in GSTR-1 and the shipping bill do not match and I find out weeks later. | accountant | 2 of 6 |
| [Government contractors and suppliers](/sectors/government-contractors-and-suppliers/) | The department credits a lump sum with no advice and I cannot tell what was deducted or why it is short. | accountant | 4 of 7 |
| [Hardware, paint, tiles and building-material dealers](/sectors/hardware-paint-and-building-material-dealers/) | A contractor runs four sites on one account, pays lump sums "on account", and at the end of a job nobody agrees what is still owed for that site. | owner | 4 of 5 |
| [Hotels and lodging](/sectors/hotels-and-lodging/) | Online travel agents pay out net of commission, GST collected at source and income tax, and the payout cannot be tied to stays. | accountant | 4 of 5 |
| [Housing societies, resident associations and clubs](/sectors/housing-societies-and-clubs/) | Members pay by bank transfer without the flat number, and the treasurer spends evenings guessing who paid; receipts go out late and interest is charged to people who paid on time. | accountant | 4 of 5 |
| [Importers and traders of imported goods](/sectors/importers-and-import-traders/) | The true cost of an item is not known until the last freight or clearing bill arrives, so goods are priced on a guess. | owner | 5 of 7 |
| [Insurance and financial-product agents](/sectors/insurance-and-financial-product-agents/) | Each principal sends its commission statement in a different format and I cannot tell if I was paid for everything I sold. | owner | 5 of 6 |
| [IT, software and SaaS companies](/sectors/it-software-and-saas-companies/) | Cloud, design and developer tools from abroad are paid by card every month and nobody raises the reverse charge or the self-invoice, until the auditor adds up a year of it. | accountant | 4 of 7 |
| [Jewellery](/sectors/jewellery/) | Grams in the billing software and rupees in the accounts are two separate books and never tally. | owner | 4 of 7 |
| [Manpower, security and facility-service agencies](/sectors/manpower-security-and-facility-agencies/) | Wages must be paid by the 7th but clients pay after 45 to 90 days, so the agency borrows to run payroll. | owner | 7 of 9 |
| [Manufacturing and job work](/sectors/manufacturing-and-job-work/) | Material sent to job workers is tracked on paper challans; nobody knows what is lying where, and lapsed challans are found at year end. | owner | 2 of 7 |
| [Petrol pumps and fuel stations](/sectors/petrol-pumps-and-fuel-stations/) | Each shift, the cash handed in does not match the nozzle readings and the attendant blames the meter. | owner | 6 of 7 |
| [Pharmacies and pharma distribution](/sectors/pharmacy-and-pharma-distribution/) | Every day the chemist types 30 to 60 line stockist bills into the system by hand, with batch, expiry, MRP, free quantity and scheme on each line, and a wrong batch or MRP surfaces weeks later at the counter or at expiry return. | counter staff | 3 of 7 |
| [Printing and packaging](/sectors/printing-and-packaging/) | I learn a job lost money only after it is delivered, because paper, plates, outside work and wastage are never added up against the quote. | owner | 6 of 7 |
| [Real-estate brokers and channel partners](/sectors/real-estate-brokers/) | Nobody knows, deal by deal, what brokerage is earned, sanctioned, invoiced and actually received from each developer. | owner | 6 of 7 |
| [Restaurants and food service](/sectors/restaurants-and-food-service/) | The weekly aggregator payout is far below the order total and nobody can say how much went to commission, ads, discounts the app charged to us, cancellations and penalties. | owner | 4 of 5 |
| [Retail counters and chains](/sectors/retail-counter-and-chains/) | The till is short at night and nobody can say whether it was wrong change, a voided bill or a refund with no bill. | owner | 4 of 8 |
| [Salons, gyms and membership businesses](/sectors/salons-gyms-and-membership-businesses/) | Stylists and trainers serve a client and take cash without a bill, or mark a package session used when the client never came. | owner | 3 of 6 |
| [Scrap, metal and recycling traders](/sectors/scrap-metal-and-recycling-traders/) | A supplier I paid in full, tax included, turns out to be a non-filer or a fake firm, and the department reverses my credit and attaches my bank account. | owner | 7 of 8 |
| [Services and professional firms](/sectors/services-and-professional-firms/) | Clients deduct tax from every payment but the credit does not show in the annual tax statement, or shows in the wrong year or under the wrong section, and the firm finds out at return time. | accountant | 6 of 8 |
| [Textile and garment trade](/sectors/textile-and-garment-trade/) | Bills stay unpaid for 90 to 180 days and the owner needs the dues bill by bill, by broker and by town, to know whom to chase and through whom. | owner | 6 of 7 |
| [Transport and logistics](/sectors/transport-and-logistics/) | The signed POD comes back weeks late or not at all, the customer will not accept the freight bill without it, and delivered trips sit unbilled. | accountant | 5 of 8 |
| [Travel agents and tour operators](/sectors/travel-agents-and-tour-operators/) | Every BSP cycle the agency ticks hundreds of tickets, refunds and memos in the BSP report against its own sales by hand, and finds unbilled tickets weeks later. | accountant | 5 of 8 |
| [Wholesale trade and distribution](/sectors/wholesale-and-distribution/) | Every bill is made in the principal company's distributor system and then keyed again into our own books. | accountant | 5 of 9 |

## Top-ranked pains still answered only in part

These are pains ranked 1 where the reviewer saw something still missing after its own corrections.

| Sector | Pain | What is still missing |
|---|---|---|
| Retail counters and chains | A 100-line distributor bill has to be typed in item by item, with MRP and batch, before the goods can be sold. | Depends on the supplier sending e-invoice data or a readable bill; item mapping for the first bills is still manual |
| Hotels and lodging | Rooms are sold for cash and never entered, or a charge is voided after the guest pays. | Depends on a housekeeping or key-card occupancy source independent of the front desk |
| Education, coaching and charitable trusts | The fee software says one thing and the books another, and dues per student are rebuilt by hand each term. | Depends on the fee software giving a clean day feed; a native fee module is day one in the pack table but its dues report has no requirement id |
| Real-estate brokers and channel partners | GST is paid from the broker's pocket on invoices that the developer settles three to six months later. | The law cannot be changed; the pack now shows the tax carried and allows a pro forma, but cannot delay the tax |
| Manpower, security and facility-service agencies | Wages must be paid by the 7th but clients pay after 45 to 90 days, so the agency borrows to run payroll. | Visibility and interest claims only; no invoice-financing or collection workflow beyond reminders |
| Wholesale trade and distribution | Every bill is made in the principal company's distributor system and then keyed again into our own books. | Formats differ by principal; no live link to any principal system is specified, only file import |
| Manufacturing and job work | I do not know what one piece really costs me; the price I quote is a guess. | Labour and piece-rate wages reach cost only through overhead; no quoted-cost against actual-cost comparison per order |
| Manufacturing and job work | Book stock never matches the floor, so year-end stock is whatever the auditor and I agree on. | No cycle-count requirement on this page; production entries posted late still leave negative stock |
| Jewellery | The counter tally of pieces and weight is done on paper each night and a missing piece is noticed days later. | Scale and tag-reader integration is only "next" |
| Exporters of goods | The buyer has paid, but the shipping bill still shows unrealised at the bank because nobody tagged the remittance to it. | No bank or EDPMS feed is verified; status comes from files the bank chooses to give |
| Insurance and financial-product agents | Every month I must raise a GST invoice on each mutual fund company before its cut-off or I do not get the GST on top. | Upload to the registrar portal stays manual |
| Government contractors and suppliers | I pay GST on a bill the month I raise it and the department pays me four months later. | No cash forecast; invoice timing against certification is left to the user |
| Pharmacies and pharma distribution | Every day the chemist types 30 to 60 line stockist bills into the system by hand, with batch, expiry, MRP, free quantity and scheme on each line, and a wrong batch or MRP surfaces weeks later at the counter or at expiry return. | R-060 was added in this audit; the pack table still lists supplier invoice import as Next, and no supplier file formats are named |
| Construction, contractors and real estate | Cash is sent to the site as a lump and the supervisor's vouchers arrive weeks later, half without bills, so site cost is late and some of the cash is never accounted for. | R-048 was added in this audit; no mobile entry flow for the site cashier is specified |
| Transport and logistics | An agency using market trucks pays 80 to 90% of the hire at loading and the balance on POD, and cannot say per lorry receipt what is still owed to which owner or broker or what margin the load made. | R-059 was added in this audit; broker commission and the owner-versus-broker payee split are not detailed |
| Salons, gyms and membership businesses | Stylists and trainers serve a client and take cash without a bill, or mark a package session used when the client never came. | R-059 was added in this audit; it depends on appointments or check-ins being recorded, and that feed is marked Later |
| Chit funds and nidhi companies | Collectors take daily and monthly instalments in cash at the subscriber's door, and some of it is handed in late, short or never, with the subscriber holding a handwritten receipt. | R-046 was added in this audit; the collection app itself is marked Next |
| Chit funds and nidhi companies | A subscriber who has taken the prize stops paying, and the foreman must still pay every later winner in full from his own pocket. | No surety or guarantor record with their own exposure across chits, and no ageing of prized defaulters separate from non-prized |
| IT, software and SaaS companies | Foreign money arrives through the bank, a gateway or a payout service as lump sums net of fees, and matching each to its invoice and getting the bank certificate for each takes days every month. | No requirement to import bank certificates or remittance advices and attach them to the invoice automatically |
| Agricultural and commodity trade | In harvest weeks the shop writes hundreds of sale vouchers and buyer bills a day by hand, then the same figures again for the market fee return. | Forms exist only as a Haryana example; other States need their own verified pack, and nothing sets a speed target for entry in season |
| Travel agents and tour operators | The agency pays BSP and portals within days but corporate customers pay after 45 to 60 days, and the owner cannot see which customer is eating the working capital. | Credit limit is a warn; there is no view of dues falling to BSP this cycle against collections expected, and no corporate statement by traveller or cost centre |
| Agri-input dealers | Every fertiliser sale is punched on the government machine and again in the shop books, the two stocks drift apart, and an inspector can suspend the licence on the difference. | Daily three-way match is there, but PoS figures are typed in by hand until the file import (priority Later) |
| Housing societies, resident associations and clubs | A few flats have not paid for years, the interest working is a spreadsheet nobody trusts, and the recovery case fails because we cannot show the notices and a correct statement. | Added SEC-SOC-R-046; the statutory recovery stages of each State were not researched |

## What the audit found

The same runs audited the packs before listing pain points. They recorded 169 findings and fixed 146 on the pages; the rest are recorded as open questions on the page concerned, mostly tax points the reviewer doubted and could not settle.

| Kind of finding | Count |
|---|---|
| Accounting treatment or journal | 29 |
| Tax logic | 40 |
| A firm point weakened | 13 |
| Still rigid, or a protective check too weak | 22 |
| Too vague to build from | 28 |
| Missing capability and other | 37 |

The six findings rated high, all fixed:

| Sector | Where | What was wrong | Now |
|---|---|---|---|
| Education, coaching and charitable trusts | SEC-EDU-R-023 | A donation with no identity number was marked anonymous, which would put named donors into the 30% anonymous-donation working | Anonymous only when name and address are missing; a missing identity number is a warn and blocks only the donor statement line |
| Insurance and financial-product agents | Journal 7 | Unregistered distributor shown receiving 84,746 (1,00,000 divided by 1.18) with TDS 1,695, as if GST were carved out of the commission. The page says rates are exclusive of GST and the base is paid to all | Journal now Bank 98,000, TDS 2,000, Trail 1,00,000 with a line tying it to journal 5 |
| Transport and logistics | SEC-TRN-R-059 | No requirement for hired or market vehicle hire: advance at loading, balance on POD, deductions and margin per lorry receipt. Only the tax deduction on hire was specified | SEC-TRN-R-059 added (lorry hire challan, balance payable, checks on early or excess payment, margin report) |
| Chit funds and nidhi companies | SEC-CHT-R-046 | No requirement on collectors' cash and field receipts, though collection is the daily event and the collection app is only "Next" | SEC-CHT-R-046 added: system-issued receipt, collector cash-in-hand, hand-in ageing, cancelled receipt list |
| Clinics, hospitals and diagnostics | SEC-HLT-R-056 (new) | No control on bill discounts, or on cancelling or crediting a bill after cash was received; only refunds were checked | New requirement: ask for a reason with authoriser, optional second-user approval, daily report by user next to cash collected |
| Charities, NGOs and religious trusts | SEC-NGO-R-059 (new) | Every line carried one fund, so a shared cost could not be split, and nothing stopped one voucher being reported in full to two funders | New requirement: split and allocation rules, and a voucher is never reported to funders for more than its amount |

No run found an arithmetic error in a worked journal. The largest group of findings is not error but omission: a daily event in the business that the pack had no requirement for, such as hire of market trucks, collectors' cash, or a discount given after cash was taken. Cheaper models had checked what the pages said; they had not asked what the pages left out.

## Limits

- **No user was asked.** Every pain point is either drawn from a source cited on the sector page or is a model's judgement. The first is second-hand and the second is opinion.
- **One reviewer per pack.** No second senior run cross-checked the first, and the reviewers opened few source documents. Rules dated after mid-2026 were taken as the pages state them.
- **Some new rules rest on the reviewer's own knowledge.** Where a run added a tax rule from its own knowledge, the page marks it so.
- **Counts by theme are approximate,** for the reasons given at the top.
- **The records are in the repository:** `research/sectors/pain-F1.jsonl` to `pain-F5.jsonl` and `research/sectors/fable-audit-F1.jsonl` to `fable-audit-F5.jsonl`.
