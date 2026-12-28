---
title: "Agri-input dealers"
description: "Sector pack for retailers and wholesalers of fertiliser, seeds, pesticides and farm equipment, including co-operative outlets selling to farmers on cash and seasonal credit."
sidebar:
  order: 29
---

[pack] SEC-AGI requirements configure names, fields, tolerances, templates and reports. [core] [Documents](/core/documents/), [posting rules](/core/posting-rule-catalogue/) and [tax](/core/tax-engine/) own the financial steps. Local journal numbers label examples. See [operation owners](#what-the-pack-contains) for [module: trade], [module: inventory]. Apply the [layer map](/product/layer-map/) across channels.

This page specifies the sector pack for agri-input dealers. A sector pack is configuration on the shared finance core: it never changes the kernel. The law is stated as on 27 December 2026. Statutory numbers are rule-pack parameters; the values shown are the current ones with their claim ids. It follows the [flexibility principle](/product/flexibility-principle/).

Terms used on this page:

| Term | Meaning |
|---|---|
| FCO | Fertiliser (Control) Order, 1985, the order that governs fertiliser dealers |
| Authorisation letter | The fertiliser dealer's permission to sell, deemed from the acknowledged intimation |
| PoS device | The government-linked point of sale machine on which subsidised fertiliser sales are recorded |
| DBT | Direct benefit transfer: here, subsidy paid to the fertiliser company after a recorded sale |
| MRP | Maximum retail price, the highest price a packaged product or a price-fixed fertiliser may be sold at |
| Tagging | Making a farmer buy another product as a condition for getting a subsidised fertiliser |
| PACS | Primary agricultural credit society, a village co-operative that may run an input outlet |
| FEFO | First expiry, first out: issuing the batch that expires soonest |

## Who this covers

The sizes and staffing below are common practice, not sourced.

| Sub-type | Typical structure | Who keeps the books | Accountant visits | What is different |
|---|---|---|---|---|
| Village retail dealer | One shop, one godown | Owner | Quarterly or at season end | Farmer credit, registers, PoS |
| Town wholesaler or distributor | Depot and sales staff | Accountant | Weekly to monthly | Sells to retailers, company schemes, separate wholesale books |
| Company-branded or franchise outlet | Single shop under a brand | Owner | Monthly | Brand price lists and schemes |
| Co-operative outlet (PACS or marketing society) | Several counters, society board | Society secretary or clerk | Monthly; audit yearly | Member credit, society accounts |
| Farm equipment dealer | Showroom, service bay | Accountant | Monthly | Serial numbers, warranty, finance and subsidy paperwork |

## How money moves

~~~mermaid
flowchart TD
  B["Company invoice and stock receipt"] --> S["Godown stock by batch"]
  S --> C["Counter sale with cash memo"]
  C --> P["Fertiliser sale recorded on PoS device"]
  C --> K["Farmer cash, UPI or season credit"]
  K --> H["Recovery at harvest"]
  S --> X["Expiry check and return to company"]
  C --> M["Month end: registers, returns, GST"]
  X --> M
  H --> M
  B --> N["Company schemes and credit notes"]
  N --> M
~~~

| Finance event | Source document | How often | Who does it |
|---|---|---|---|
| Stock receipt | Company invoice, challan, lorry receipt | Per load | Godown |
| Retail sale | Cash or credit memo with invoice or bill of supply | Every sale | Counter |
| PoS entry for fertiliser | PoS slip | Every fertiliser sale | Counter |
| Season credit | Credit memo and farmer ledger | Daily in sowing season | Owner |
| Harvest recovery | Receipt | Seasonal | Owner |
| Scheme credit note | Company note | Monthly to yearly | Accountant |
| Expiry return | Return invoice or delivery challan | Monthly | Godown |
| Licence returns | Registers | Monthly | Owner or clerk |
| GST returns | Books | Monthly or quarterly | Accountant |

## Masters and documents

### Extra master fields

| Master | Fields the pack adds |
|---|---|
| Item | Class (fertiliser, seed, pesticide, bio-pesticide, implement, equipment); HSN and rate by date; pack size; company; batch and expiry flag; MRP or price ceiling by date; subsidised flag; crop and season; seed lot and class; serial for equipment |
| Batch or lot | Batch or lot number, manufacture and expiry dates, MRP, supplier invoice, test or recall hold |
| Licence | Kind (fertiliser, seed, insecticide), number, authority, place of business, products covered, issue and expiry dates |
| Farmer | Name, village, mobile, farmer ID if the farmer gives it, land and crop notes, credit limit, season and due date, consent to messages. Aadhaar number and biometrics are not stored |
| Company | Source certificate reference, return window, scheme terms, claim contact, Udyam status of small suppliers |
| Place of business | Each shop and godown with its licences |

### Documents and what must print

| Document | When | Must print |
|---|---|---|
| Cash or credit memo for fertiliser | Each sale | The FCO calls for a memo in Form M (`S-AGI-024`) |
| Seed memo | Each sale | A cash or credit memorandum (`S-AGI-029`) |
| Insecticide bill or memo | Each sale | A bill, cash memo or credit memo in the form any law prescribes (`S-AGI-035`) |
| Tax invoice or bill of supply | Taxable or exempt supply | Rule 46 or 49 particulars (`01-064`, `01-066`); one invoice-cum-bill of supply may serve an unregistered buyer (`11-002`) |
| Delivery challan | Return for credit note, transfer | `01-068` |
| Price and stock board | Each day | Price list and daily stock: opening stock for fertiliser (`S-AGI-025`), opening and closing stock for seeds (`S-AGI-028`), stock held for insecticides (`S-AGI-034`) |

The pack prints licence numbers, batch or lot, expiry date and MRP on memos by default. Which of these each law requires on the memo was not verified beyond the forms named above, so the fields are design defaults.

## Accounting treatment

### Chart-of-accounts overlay

| Account | Core group | Note |
|---|---|---|
| Stock: fertiliser, seed, pesticide, implements, equipment | Inventories | By batch in stock records |
| Stock awaiting return (expired or recalled) | Inventories | Separate, not saleable |
| Farmer receivables | Trade receivables | Season and due date on each item |
| Farmer advances | Liabilities | Seed and fertiliser bookings |
| Company claims receivable | Other current assets | Schemes, returns, price differences |
| Sales by tax class | Income | Exempt, 5% and 18% apart |
| Sales returns | Income, contra | |
| Scheme income and discounts | Cost of purchases, contra | |
| Delayed payment interest | Other income | |
| Expiry and damage loss | Expenses | |
| Input credit not allowable | Expenses | Exempt-supply share |
| Freight inward | Cost of purchases | |
| Reverse-charge tax payable | Liabilities | |

A co-operative outlet adds member-wise receivables and uses the society's own heads; see [chart of accounts](/core/chart-of-accounts/).

### Stock and revenue norms

- Stock is carried by batch at the lower of cost and net realisable value (`04-052`, `04-054`). Expired stock is written down to what the company will actually credit, or to nil.
- Subsidy on fertiliser goes to the company (`S-AGI-015`). The dealer books only the price the farmer pays. The dealer has no subsidy income or receivable for it.
- Revenue is recognised on handing over goods. A booking advance stays a liability (`08-187`).
- A season-credit sale is revenue on the sale date. Recovery risk is shown by ageing by season, not by deferring revenue.

### Dimensions and cost centres

Place of business, godown, licence, season, crop, company, village, salesperson and, for a society, member. A missing value takes the entity default or stays blank with an exception.

### Worked journals

Amounts are illustrations. Prices shown as inclusive are not statutory prices. Supplies are intra-State.

**J1. Cash sale of fertiliser**, inclusive value ₹26,250 at 5% (`S-AGI-001`).

| Account | Debit | Credit |
|---|---|---|
| Cash | ₹26,250 | |
| Sales, fertiliser | | ₹25,000 |
| Output CGST | | ₹625 |
| Output SGST | | ₹625 |
| **Total** | **₹26,250** | **₹26,250** |

**J2. Season-credit memo to a farmer**: seed ₹4,000 (exempt, `S-AGI-007`), pesticide ₹2,000 plus 18% (`S-AGI-006`), drip set ₹10,000 plus 5% (`S-AGI-009`).

| Account | Debit | Credit |
|---|---|---|
| Farmer receivable | ₹16,860 | |
| Sales, seed (exempt) | | ₹4,000 |
| Sales, pesticide | | ₹2,000 |
| Sales, irrigation equipment | | ₹10,000 |
| Output CGST | | ₹430 |
| Output SGST | | ₹430 |
| **Total** | **₹16,860** | **₹16,860** |

**J3. Harvest recovery with late interest.** ₹236 interest is charged on the pesticide part, taxable at its rate when received (`S-AGI-014`, `S-AGI-062`).

| Account | Debit | Credit |
|---|---|---|
| Bank | ₹17,096 | |
| Farmer receivable | | ₹16,860 |
| Delayed payment interest | | ₹200 |
| Output CGST | | ₹18 |
| Output SGST | | ₹18 |
| **Total** | **₹17,096** | **₹17,096** |

**J4. Booking advance** of ₹5,000 for seed, adjusted against a later memo of ₹8,000.

| Event and account | Debit | Credit |
|---|---|---|
| Receipt: Cash | ₹5,000 | |
| Receipt: Farmer advances | | ₹5,000 |
| Sale: Farmer advances | ₹5,000 | |
| Sale: Farmer receivable | ₹3,000 | |
| Sale: Sales, seed | | ₹8,000 |
| **Total** | **₹13,000** | **₹13,000** |

**J5. Purchase of fertiliser with GTA freight under reverse charge.** Goods ₹2,00,000 plus 5%; freight ₹4,000 with reverse-charge tax at 5% (`S-AGI-059`).

| Account | Debit | Credit |
|---|---|---|
| Stock, fertiliser | ₹2,04,000 | |
| Input CGST | ₹5,100 | |
| Input SGST | ₹5,100 | |
| Company payable | | ₹2,10,000 |
| Transporter | | ₹4,000 |
| Reverse-charge CGST payable | | ₹100 |
| Reverse-charge SGST payable | | ₹100 |
| **Total** | **₹2,14,200** | **₹2,14,200** |

**J6. Expired pesticide returned as a fresh supply** at the original value ₹5,000 plus 18% (`S-AGI-050`).

| Account | Debit | Credit |
|---|---|---|
| Company claim receivable | ₹5,900 | |
| Stock awaiting return | | ₹5,000 |
| Output CGST | | ₹450 |
| Output SGST | | ₹450 |
| **Total** | **₹5,900** | **₹5,900** |

**J7. The same goods returned on a challan against the company's credit note** instead, with the dealer reversing its credit (`S-AGI-051`).

| Account | Debit | Credit |
|---|---|---|
| Company claim receivable | ₹5,900 | |
| Stock awaiting return | | ₹5,000 |
| Input CGST | | ₹450 |
| Input SGST | | ₹450 |
| **Total** | **₹5,900** | **₹5,900** |

**J8. Expired stock the company will not take back**, cost ₹3,000, input credit ₹540 reversed (`01-217`).

| Account | Debit | Credit |
|---|---|---|
| Expiry and damage loss | ₹3,540 | |
| Stock awaiting return | | ₹3,000 |
| Input CGST | | ₹270 |
| Input SGST | | ₹270 |
| **Total** | **₹3,540** | **₹3,540** |

**J9. Company discount by tax credit note** of ₹4,000 plus 5%, with the dealer reversing its credit (`S-AGI-058`).

| Account | Debit | Credit |
|---|---|---|
| Company payable | ₹4,200 | |
| Scheme income and discounts | | ₹4,000 |
| Input CGST | | ₹100 |
| Input SGST | | ₹100 |
| **Total** | **₹4,200** | **₹4,200** |

**J10. Company incentive by financial credit note** of ₹12,000, no tax.

| Account | Debit | Credit |
|---|---|---|
| Company payable | ₹12,000 | |
| Scheme income and discounts | | ₹12,000 |

**J11. Share of common input credit for exempt seed sales.** Common credit on rent ₹1,800, exempt share 30% (`S-AGI-049`).

| Account | Debit | Credit |
|---|---|---|
| Input credit not allowable | ₹540 | |
| Input CGST | | ₹270 |
| Input SGST | | ₹270 |
| **Total** | **₹540** | **₹540** |

## GST

### Rates

The rate comes from parameter `gst.rate` by HSN and date, with a packaged-and-labelled condition where the entry has one. Current values from 22 September 2025:

| Goods | Rate | Claim |
|---|---|---|
| Chemical fertilisers, headings 3102 to 3105, for fertiliser use | 5% | `S-AGI-001` |
| Organic fertiliser, pre-packaged and labelled | 5% | `S-AGI-002` |
| Seaweed extract bio-stimulants registered under Schedule VI of the FCO, from 1 November 2026 | 5% | `S-AGI-060` |
| Organic manure, not so packed | Nil | `S-AGI-003` |
| Qualifying micronutrients | 5% | `S-AGI-004` |
| Listed bio-pesticides | 5% | `S-AGI-005` |
| Other insecticides, fungicides, herbicides, growth regulators | 18% | `S-AGI-006` |
| Seeds of seed quality and seeds for sowing | Nil | `S-AGI-007` |
| Manual and animal-drawn implements | Nil | `S-AGI-008` |
| Sprinklers, drip systems, mechanical sprayers | 5% | `S-AGI-009` |
| Tractors | 5% | `S-AGI-010` |
| Tillage, harvesting and threshing machinery | 5% | `S-AGI-011` |
| Hand pumps; power-driven water pumps and their parts | 5%; 18% | `S-AGI-012`, `S-LGS-030` |

A fertiliser heading that is clearly not to be used as fertiliser falls in the 18% schedule (`S-AGI-055`); the item master must carry the use.

### Value, exemption and credit

- Government subsidy linked to price is not part of value; other price-linked subsidies are (`S-AGI-013`).
- Late interest and penalty form part of value (`S-AGI-014`). It follows the item sold on credit: taxed at that rate when received, and not taxed on an exempt seed sale (`S-LGS-063`). Interest on a separate cash loan is exempt (`S-LGS-115`).
- A dealer selling exempt seeds and taxed goods takes credit only for the taxable share (`S-AGI-049`). The monthly apportionment is recalculated for the financial year by the September return following it, with interest on a short reversal from 1 April (`S-AGI-061`).
- A discount after supply lowers the tax only if the recipient reverses the credit, or for an unregistered buyer the tax was not passed on; no prior agreement is needed from 1 November 2026 (`S-AGI-058`). A financial credit note changes no tax. Credit is also lost on goods destroyed, written off or given free (`01-217`).
- Storage or warehousing of seeds for sowing is exempt as a service from 1 November 2026 (`S-AGI-046`).
- Composition: allowed within the ceiling (`01-012`), with 1% in total for traders (`01-014`) and no tax on the memo or input credit (`01-015`).
- Reverse charge: freight from a GTA that has not charged tax itself (`S-AGI-041`), at 5% (`S-AGI-059`). Transport of agricultural produce and organic manure by a GTA is exempt (`S-AGI-040`); chemical fertiliser freight is not in that list.
- E-way bill: none for exempt goods named in rule 138(14)(e) (`S-AGI-042`). The rule still names the list that was replaced on 22 September 2025 (`S-AGI-065`). Default: use the 2025 exempt list, with a note, and warn for goods that became nil only then; taxed goods need one above `ewb.threshold` of ₹50,000 (`01-110`).
- E-invoice: for business-to-business supplies of covered taxpayers above `einvoice.turnover` of ₹5 crore (`S-AGI-056`); retail memos to farmers are outside. See [rule packs](/adaptability/rule-packs/).

### Returns

GSTR-1 carries business invoices, consolidated retail supplies, exempt supplies and credit notes, and the HSN and document summaries. GSTR-3B carries taxed and exempt outward supplies separately, reverse charge, and the credit reversals for exempt use and destroyed stock.

## Income tax and other levies

| Matter | Provision | Value |
|---|---|---|
| Cash from a farmer | Section 186 (old 269ST) | ₹2,00,000 or more in a day, transaction or event is barred (`S-AGI-043`) |
| Cash expense | Section 36(4) | Above ₹10,000 a day to one person not deductible (`S-AGI-044`) |
| Presumptive taxation | Section 58 | Eligibility and rates to be taken from the direct-tax rule pack |
| Deduction on purchase of goods | Section 393 (old 194Q) | 0.1% above ₹50 lakh where the buyer's turnover exceeds ₹10 crore (`02-043`). The base leaves out GST shown separately when tax is deducted at credit, and is the whole amount on an advance (`S-LIT-005`, `S-LIT-002`) |
| Benefits from companies (trips, gifts) | Section 393 (old 194R) | 10% above ₹20,000 (`02-045`) |
| Collection at source on vehicles | Section 394, row 6 | 1% above ₹10 lakh (`S-AGI-045`). The Motor Vehicles Act treats a tractor as a motor vehicle (`S-AGI-064`), but no tax text says so. Default: collect on a tractor sold above ₹10 lakh to a user, with a warning; none on a sale to a dealer for resale |
| Contract labour | Section 393 (old 194C) | `03-221` |

State mandi fee, professional tax and local levies do not normally attach to input sales, but were not checked state by state.

## Licences, registers and regulators

| Law | Licence | Registers and returns the software keeps |
|---|---|---|
| FCO | No wholesale or retail sale without authorisation (`S-AGI-021`), through a memorandum of intimation with a source certificate (`S-AGI-022`); valid five years by default (`S-AGI-023`, `S-LGS-050`), with the date printed on the certificate final. Remind before expiry; a renewal is taken up to one month late on an extra fee | Memo in Form M (`S-AGI-024`); books in Form N where directed; separate retail and wholesale books compulsory where registered for both (`S-AGI-027`); daily stock and price display (`S-AGI-025`) |
| Seeds (Control) Order | Licence per place of business (`S-AGI-032`), valid three years (`S-AGI-030`) | Daily stock and price display (`S-AGI-028`); memo (`S-AGI-029`); monthly return by the 5th (`S-AGI-031`) |
| Insecticides Act and Rules | Licence, displayed on the premises (`S-AGI-033`) | Daily stock and price display (`S-AGI-034`); sales memo (`S-AGI-035`); a monthly return of sales to actual consumers within 15 days of month-end (`S-AGI-063`); from 15 September 2026 insecticide-wise digital records (`S-AGI-036`); date-expired stock segregated and marked (`S-AGI-037`) |

A ceiling price fixed under the FCO may not be exceeded (`S-AGI-026`). The price of a 45 kg bag of neem-coated urea is ₹242, before neem-coating charges and taxes, and of a 40 kg bag of sulphur-coated urea ₹254, before levies and GST, as reported in March 2026 (`S-AGI-018`); DAP is held at ₹1,350 per 50 kg bag for October 2026 to March 2027 (`S-AGI-019`). So a ceiling parameter must say which charges and taxes are added on top. Whether the DAP figure includes tax must be checked before it is loaded. Until the added charges and taxes are recorded, the price check only informs.

Sales of subsidised fertiliser are recorded on the PoS device with Aadhaar authentication of the buyer (`S-AGI-015`). A pilot lets the farmer book by farmer ID and is being phased in (`S-AGI-016`). Dealers have had licences suspended where physical stock did not match the PoS stock (`S-AGI-017`). Maharashtra barred tagging by makers and suppliers in November 2026 (`S-AGI-020`).

GST stock accounts, including goods lost, destroyed or given free, are kept by regular dealers (`S-AGI-053`), and records are retained for `gst.retention_months`, 72 months from the annual return due date, extended to one year after final disposal of any related appeal, proceeding or investigation (`S-AGI-054`).

## Branches, chains and franchises

A dealer with several shops needs a licence record for each place (`S-AGI-032`), stock and registers per place, and stock transfer on a challan within one GST registration (`01-068`). A distributor selling to its own retail shop under one registration keeps the wholesale and retail fertiliser books apart (`S-AGI-027`). Co-operative federations settle with member societies through inter-entity accounts. See [multi-entity patterns](/multi-entity/patterns/).

## Reports owners and accountants expect

| Report | Question it answers | How often |
|---|---|---|
| Daily stock and price board | What must be displayed today | Daily |
| PoS against books against physical stock | Do the three fertiliser figures agree | Daily |
| Batch expiry and recall list | What must stop being sold | Weekly |
| Licence expiry calendar | Which licence needs renewal | Monthly |
| Statutory registers and returns by licence | What goes to the inspector | Monthly |
| Farmer dues by season and village | Who owes what at harvest | Weekly in season |
| Company scheme and return claims | What the company owes | Monthly |
| Margin by company and season | Which lines pay | Season end |
| Exempt and taxable turnover | How much credit to reverse | Monthly |

## Pain points and tools in use today

- Agri-input software offers the soonest-expiring batch first and refuses expired stock at billing (`S-AGI-047`). This pack asks for a reason instead of refusing.
- Dealer apps print licence numbers on bills and keep farmer ledgers with credit limits (`S-AGI-048`).
- The same fertiliser sale is entered on the government device and again in the shop's books, so the two drift (`S-AGI-017`; the double entry is common practice, not sourced).
- Bank crop loans are repaid by crop season (`S-AGI-038`), which is why farmers ask for credit until harvest.

## What the pack contains

| Capability | Operation owner | [pack] Configuration | Priority |
|---|---|---|---|
| Batch, expiry and FEFO | [module: inventory] | Field definitions | Day one |
| Licence register and expiry reminders | [core] · sector configuration | Register | Day one |
| Statutory memos | [core] · sector configuration | Document template | Day one |
| Stock and price board, registers, returns | [core] [module: inventory] · sector configuration | Report | Day one |
| PoS reference capture and three-way stock match | [core] [module: inventory] · sector configuration | Register, report | Day one |
| Season credit and farmer ledger | [core] · sector configuration | Field definitions, report | Day one |
| Price ceiling and tagging checks | [core] · India statutory pack, sector configuration | Rule-pack check | Day one |
| Company schemes and expiry returns | [module: trade] | Account bindings, register | Next |
| Exempt-credit reversal | [core] · India statutory pack | Account bindings | Day one |
| PoS file import and state portal returns | [core] · State content, sector configuration | File map | Later |
| Recovery reminder agent | [core] · sector configuration | Job template | Later |

## Requirements

Every check below has a level (off, inform, warn, ask for a reason, ask for approval, stop). The default is warn unless stated, and the entity may raise it. Checks that protect a farmer's money or safety default to ask for a reason. When a user goes past a check, the override is recorded with who, when and why, and is shown on the exception list. Missing set-up never stops an event: it goes to a named holding place with an exception.

### Licences and set-up

| Id | Requirement | Basis |
|---|---|---|
| SEC-AGI-R-001 | Each place of business must hold its fertiliser, seed and insecticide licences with number, authority, products and expiry date. [India] | `S-AGI-021`, `S-AGI-032`, `S-AGI-033` |
| SEC-AGI-R-002 | Licence validity must come from the certificate, with rule-pack default periods, and reminders must start a set number of days before expiry. [India] | `S-AGI-023`, `S-AGI-030` |
| SEC-AGI-R-003 | A sale of a class for which the place has no current licence must raise a check at level ask for a reason that states the law bars the sale, and show on the exception list. [India] | `S-AGI-021`, `S-AGI-032`, `S-AGI-033` |
| SEC-AGI-R-004 | A purchase from a company whose source certificate is not on the licence record must raise a check. [India] | `S-AGI-022` |
| SEC-AGI-R-005 | Retail and wholesale fertiliser sales must be tagged so that separate books can be drawn. [India] | `S-AGI-027` |

### Items, batches and prices

| Id | Requirement | Basis |
|---|---|---|
| SEC-AGI-R-006 | Seed, fertiliser and pesticide stock must be held by batch or lot with expiry; a receipt without a batch must go to a "batch to be confirmed" list. | Design decision: rule F6 |
| SEC-AGI-R-007 | The counter must offer the earliest-expiring batch first and record a different choice. | `S-AGI-047` |
| SEC-AGI-R-008 | Selling an expired batch must raise a check at level ask for a reason that states it must not be sold to a farmer. [India] | `S-AGI-037` |
| SEC-AGI-R-009 | On expiry, stock must move to a non-saleable location with a not-for-sale label and a register line. [India] | `S-AGI-037` |
| SEC-AGI-R-010 | A price above the MRP or ceiling on the date of sale, compared after adding only the charges and taxes the parameter allows, must raise a check at level ask for a reason that states the law bars the sale at that price. [India] | `S-AGI-026`, `S-AGI-018` |
| SEC-AGI-R-011 | Price ceilings and MRPs must be dated parameters or batch fields, never constants. [India] | `S-AGI-018`, `S-AGI-019` |
| SEC-AGI-R-012 | A bill that adds another product to a subsidised fertiliser through a scheme or bundle rule must raise a check at level ask for a reason; no pack template may make one product conditional on another. [India] | `S-AGI-020` |
| SEC-AGI-R-013 | A company recall or inspector hold on a batch must mark it and list the buyers of that batch. | Design decision: trace to farmers |

### Sales, memos and PoS

| Id | Requirement | Basis |
|---|---|---|
| SEC-AGI-R-014 | Each sale must issue a memo in the form for its product class, numbered in a series per place. [India] | `S-AGI-024`, `S-AGI-029`, `S-AGI-035` |
| SEC-AGI-R-015 | A memo mixing exempt and taxed lines to an unregistered buyer must print as one invoice-cum-bill of supply. [India] | `11-002` |
| SEC-AGI-R-016 | A subsidised fertiliser line must carry the PoS transaction reference as given by the device; if absent, the line goes to a "PoS entry pending" list. The system must never create the reference. [India] | `S-AGI-015` |
| SEC-AGI-R-017 | The system must not store Aadhaar numbers or biometric data; it keeps only the PoS reference and, if given, the farmer ID. [India] | Design decision: the authentication happens on the government device |
| SEC-AGI-R-018 | A daily match must compare opening stock, receipts, sales and closing per fertiliser across books, PoS figures and physical count, with differences as exceptions. [India] | `S-AGI-017` |
| SEC-AGI-R-019 | The dealer must not book any subsidy income or receivable for DBT fertiliser. [India] | `S-AGI-015` |
| SEC-AGI-R-020 | A sale to an unnamed walk-in farmer must be allowed with a placeholder party; regulated classes must prompt for name and village. | Design decision: registers need a buyer, the sale must not wait |
| SEC-AGI-R-021 | Offline memos must sync once each, without duplication. | Design decision: an event is counted once (stays firm) |

### Registers and returns

| Id | Requirement | Basis |
|---|---|---|
| SEC-AGI-R-022 | The daily stock and price board must be printable per product class, with opening stock for fertiliser, opening and closing stock for seeds and the stock held for insecticides. [India] | `S-AGI-025`, `S-AGI-028`, `S-AGI-034` |
| SEC-AGI-R-023 | Insecticide sales and stock registers must be produced insecticide-wise from postings and be exportable digitally. [India] | `S-AGI-036` |
| SEC-AGI-R-024 | The monthly insecticide return of sales to consumers must be ready by the parameter date after month-end and show any memo missing batch details. [India] It is optional until the 2026 rule text is loaded, because reports differ on whether the return still binds dealers. | `S-AGI-063`, `S-AGI-036` |
| SEC-AGI-R-025 | The seed monthly return must be drafted for the parameter due day. [India] | `S-AGI-031` |
| SEC-AGI-R-026 | Where an authority directs Form N or State formats, the register must be mapped as configuration, not code. [India] | `S-AGI-027` |
| SEC-AGI-R-027 | Registers must be drawable for any past date, and a correction must appear as a new dated entry. | Design decision: posted history is corrected by a new entry (stays firm) |

### Credit and recovery

| Id | Requirement | Basis |
|---|---|---|
| SEC-AGI-R-028 | A farmer credit memo must carry season, crop and due date. | `S-AGI-038` |
| SEC-AGI-R-029 | A sale over the farmer's limit or past-season dues must raise a check showing the balance. | Design decision: flexibility rule F2 |
| SEC-AGI-R-030 | Interest must be charged only where terms are recorded for the farmer, must be shown separately on the statement and must be taxed with the underlying goods at the time it is received. Where one memo has lines in more than one tax class, the interest must be split between them in proportion to the unpaid value of each class unless the terms say otherwise, and the working must be kept. A rate or basis not agreed at the sale must raise a check at level ask for a reason. [India] | `S-AGI-014`, `S-AGI-062` |
| SEC-AGI-R-031 | A farmer statement must show every memo, receipt, return and interest line in plain language and be printable in the local language. | Design decision: the farmer must be able to check it |
| SEC-AGI-R-032 | Produce taken in settlement of dues must be recorded as a purchase at a stated rate and weight, set off against the balance. | Design decision: no netting without a document |
| SEC-AGI-R-033 | A cash receipt reaching the `cash.receipt_bar` value must raise a check at level ask for a reason. [India] | `S-AGI-043` |
| SEC-AGI-R-034 | A state money-lending or interest cap, where configured, must be a parameter with a check. [India] | Design decision: state rules not verified |

### Schemes, returns and tax

| Id | Requirement | Basis |
|---|---|---|
| SEC-AGI-R-035 | An expiry return must offer the fresh-supply route and the credit-note route, post the right entry for each and keep the company's acceptance. One lot of returned goods must be settled by one route only. [India] | `S-AGI-050`, `S-AGI-051` |
| SEC-AGI-R-036 | A credit-note route past the time limit must post without tax and say so. [India] | `S-AGI-051`, `01-070` |
| SEC-AGI-R-037 | Stock destroyed or written off must post the loss and the reversal of the credit taken together, once only. [India] | `01-217`, `S-AGI-052` |
| SEC-AGI-R-038 | Company schemes must record slabs, period, products and note type, with accrual and reconciliation to notes received; the accrual must be reversed when the note is booked so the discount is counted once. A company's statement of account must be matchable line by line with the books, listing notes on the statement that are not in the books and claims in the books (scheme, return, price difference, freight) that the company has not credited, with the age of each. | Design decision: period profit |
| SEC-AGI-R-039 | Unsold-season returns must be tracked against each company's return window. | `S-AGI-047` |
| SEC-AGI-R-040 | Item tax must follow HSN, use and packing condition by date; a fertiliser item marked not for fertiliser use must take the other rate. [India] | `S-AGI-001`, `S-AGI-002`, `S-AGI-003` |
| SEC-AGI-R-041 | Common input tax must be apportioned monthly between exempt and taxable turnover and recalculated for the financial year by the parameter date, posting only the difference from what was already reversed, with the working kept. [India] | `S-AGI-049`, `S-AGI-061` |
| SEC-AGI-R-042 | A composition dealer must issue bills of supply without tax, and an inter-State sale must raise a check. [India] | `01-015` |
| SEC-AGI-R-043 | The tax engine must apply reverse charge on freight where the transporter master and the goods carried make the recipient liable; leaving it out must be at level ask for a reason. [India] | `S-AGI-040`, `S-AGI-041`, `S-AGI-059` |
| SEC-AGI-R-044 | Bills from micro or small suppliers must show their MSMED due date and warn before it passes; a trading dealer's own receivables must not attract MSMED interest by default. [India] | `02-213`, `02-214`, `S-AGI-039` |
| SEC-AGI-R-047 | A tax credit note for a discount or return must record the registered recipient's reversal, or that the tax was not passed on; without it output tax must not be reduced, and a user who reduces it anyway must be asked for a reason and told the law permits none. A portal statement showing the same note must not reverse credit twice. [India] | `S-AGI-058` |

### Equipment

| Id | Requirement | Basis |
|---|---|---|
| SEC-AGI-R-045 | Equipment must be tracked by serial, with chassis and engine numbers for tractors, warranty dates and finance or subsidy references. | Design decision: each unit is claimed separately |
| SEC-AGI-R-046 | Where a government subsidy is part of the price, the document must show the price, the subsidy and who pays it, and the tax value must follow the government-subsidy exclusion only after the accountant confirms the case. Where the subsidy is paid to the dealer, that part must post to a receivable from the paying department against the application or sanction number, not to the farmer, and be aged until received. [India] | `S-AGI-013` |

## Edge cases and scenarios

| No. | Situation | Treatment |
|---|---|---|
| 1 | Farmer returns unopened seed worth ₹2,000 after sowing is cancelled | Credit memo: Dr Sales returns 2,000, Cr Farmer 2,000. Lot goes back to saleable stock only after checking expiry and seal |
| 2 | PoS device is down but the farmer needs urea | Check at ask for a reason: the sale should be recorded on the device. If the user goes on, the line sits in "PoS entry pending"; the difference shows daily |
| 3 | PoS shows 40 bags, godown has 0 | Exception. Do not adjust books to the PoS figure. Find unrecorded device entries; a real shortage posts Dr Shortage loss, Cr Stock and Cr Input tax |
| 4 | Company's invoice price of a bag is above the new ceiling price for old stock | Sale above the ceiling raises a check (`S-AGI-026`); price difference claimed from the company as Dr Company claim, Cr Stock only when agreed |
| 5 | Pesticide expired yesterday, farmer insists | Check at ask for a reason stating the legal marking and segregation duty (`S-AGI-037`); if overridden it shows on the exception list |
| 6 | Harvest fails and the owner waives ₹4,000 | Dr Bad debts and waivers 4,000, Cr Farmer 4,000. No GST reduction without a qualifying credit note |
| 7 | Farmer pays ₹2,10,000 cash for a power tiller | Check at ask for a reason (`S-AGI-043`); offer bank modes |
| 8 | Bank pays the dealer for a financed tractor | Receipt from the bank set against the farmer's bill; margin money receipted from the farmer; any balance stays on the farmer |
| 9 | Company gives a free foreign trip for targets | Record the benefit value as income with the tax at source (`02-045`); it is not a discount |
| 10 | Return of expired goods after the credit-note time limit | Company may credit without tax: Dr Company claim, Cr Stock awaiting return at cost; credit reversal still applies if the dealer destroys |
| 11 | Inspector draws a sample and holds a batch | Move the sample as a documented issue (Dr Inspection samples expense, Cr Stock) and record any payment for it; the default proposes a credit reversal where the amount is material, which the accountant may change (`S-LGS-106`; see Not verified); held batch is flagged |
| 12 | Licence renewal applied but not yet granted | Record the application date; the check shows "renewal pending" and warns only |
| 13 | Same farmer buys urea at two counters the same hour | Both post; the daily report flags unusual quantity by buyer. The system does not refuse on quantity |
| 14 | Seed lot found not germinating and many farmers complain | Recall mark; list buyers by lot; claims posted to the company as receivable only on acceptance |
| 15 | Exempt seed and taxed pesticide sold as one kit at one price | A mixed supply takes the highest rate unless composite (`S-AGI-057`); the pack prompts to price the lines separately |

## Not verified and open questions

- Whether the dealer's monthly insecticide return continues under the 2026 rules, its form, and dealer qualification and licence periods were not read in the gazette, so the registers stay on and the return is optional (needs live access).
- Whether credit is reversed on a sample drawn by an inspector is not decided by any text, so a material amount is proposed for reversal (needs adviser).
- Limits on tagging in States other than Maharashtra are loaded per State, and the pack never makes one product conditional on another (State-specific).
- Whether a national order clause bars tagging was not confirmed in an official text, so the check asks for a reason and does not name a national rule (needs live access).
- The printed layouts of Forms M, N and O were not found in the copies read, so the memo and registers are templates the dealer can change (needs live access).
- The seed return is called Form C in the clause and Form D on the form, so its title is a template field (needs live access).
- The traceability portal's duties on dealers, and any new seed law, were not read in official text and are not enforced (needs live access).
- State seed laws are loaded per State (State-specific).
- The amount of neem-coating charges and whether the DAP price includes GST were not found, so the ceiling parameter must record what is added on top (needs live access).
- Quantity limits and the offline procedure for the PoS device and farmer ID were not found, so the system refuses no sale on quantity (needs live access).
- How a government subsidy paid to the dealer for equipment affects the tax value is confirmed case by case (needs adviser).
- Whether a tractor is a motor vehicle for collection at source rests on another Act's definition, so the default collects with a warning (needs adviser).
- Money-lending caps, storage licences and movement controls are State parameters (State-specific).
- The e-way rule names the replaced exempt list, so the 2025 list is used with a note (unsettled law).

## Verification

Checked on 27 December 2026 by a second reviewer. 52 statutory claims were re-opened: 45 confirmed, 7 corrected, 0 unconfirmed. Six claims were added (`S-AGI-058` to `S-AGI-063`). Some confirmations rest on secondary or older copies; the verification file records which.

Corrections that changed a figure, condition or rule:

- Fertiliser authorisation validity (`S-AGI-023`): five years, not three (secondary copy).
- Urea prices (`S-AGI-018`): ₹242 and ₹254 are before taxes, and ₹242 also before coating charges.
- Insecticide returns (`S-AGI-036`): dealers keep digital records; the new monthly e-return is reported for manufacturers and importers.
- Separate retail and wholesale books (`S-AGI-027`): compulsory, not only on direction.
- Expired goods return (`S-AGI-050`, `S-AGI-051`): the circular is about drugs and medicines; tax adjusts only where credit was not taken or was reversed.
- Records retention (`S-AGI-054`): longer where an appeal or investigation is pending.

Further check on 28 December 2026: the 18% rate on power-driven pumps was confirmed in the official notification (`S-LGS-030`). The five-year authorisation rests on a consolidated reproduction that marks the change as an amendment (`S-LGS-050`); an older official print shows three years and the amending order was not found. The 2026 insecticide rules were read only through a summary and a secondary consolidated copy.

## Sources

Claim ids with exact locators are in the research claims files. Ids such as `01-064` come from the earlier research.

### Primary

- [Fertiliser (Control) Order, 1985](https://odishaagrilicense.nic.in/actsRules/Fertiliser_Control_Order_1985.pdf)
- [Seeds (Control) Order, 1983](https://odishaseedsportal.nic.in/assets/seed/Legislations/Seed_Control_Order-1983.pdf)
- [Insecticides Rules, 1971](https://nhsrcindia.org/sites/default/files/2021-05/The%20Insecticides%20rules%201971.pdf)
- [Insecticides (Amendment) Rules, 2006](https://py.gov.in/sites/default/files/insecticidesamt2006.pdf)
- [Notification 9/2025-Central Tax (Rate)](https://a2ztaxcorp.net/wp-content/uploads/2025/09/CBIC-N-No.-9-2025-Central-Tax-Rate.pdf)
- [Notification 10/2025-Central Tax (Rate)](https://cdn.taxo.online/wp-content/uploads/2025/09/NN-10-2025_CT_R.pdf)
- [CGST Act](https://indiacode.gov.in/server/api/core/bitstreams/ab59ae7d-dcb8-40e1-83c5-4e1ccc46821b/content)
- [CGST Rules, Part A](https://cbic-gst.gov.in/pdf/24092021-CGST-Rules-2017-Part-A-Rules.pdf)
- [Circular 72/46/2018-GST](https://d23z1tp9il9etb.cloudfront.net/download/gstlaw/50_46_2018_cgst_cirlr.pdf)
- [Notification 13/2017-Central Tax (Rate)](https://gstcouncil.gov.in/sites/default/files/2024-02/13-reverse_charge-cgst-01.04.2019-revised.pdf)
- [Income-tax Act, 2025](https://a2ztaxcorp.net/wp-content/uploads/2026/04/IT_Act_2025_with_index.pdf)
- [56th GST Council press release](https://gstcouncil.gov.in/sites/default/files/2025-09/press_release_press_information_bureau_0.pdf)
- [RBI Kisan Credit Card Directions, 2026](https://www.rbi.org.in/scripts/BS_ViewMasDirections.aspx?id=13522)
- [NeGD case study on fertiliser DBT](https://negd.gov.in/wp-content/uploads/2025/09/Case-Study-on-Dbt-in-Fertilizers-Updated-2_compressed.pdf)
- [Ministry of MSME memorandum on traders](https://udyamregistration.gov.in/docs/OM_regarding_inclusion_of_Traders02072021.pdf)

### Product documentation

- [ShelfLife Pro agri inputs](https://shelflifepro.in/agri-inputs/)
- [AgroKhata agro dealer billing](https://www.agrokhata.in/agro-dealer-billing-software)

### Secondary

- [FCO, Legitquest copy](https://www.legitquest.com/act/fertiliser-control-order-1985/CAFA)
- [Fertiliser (Inorganic, Organic or Mixed) (Control) Order, Legitquest copy](https://www.legitquest.com/act/fertiliser-inorganic-organic-or-mixed-control-order-1985/10141)
- [G.S.R. 493(E) insecticides report](https://www.global-agriculture.com/crop-protection/indias-digital-first-insecticide-licensing-rules-take-effect-september-15/)
- [2026 insecticides amendment summary](https://aadrikaalaw.com/2026/06/22/the-insecticides-amendment-rules-2026-digitalization-of-licensing-record-keeping-and-compliance-procedures-under-the-insecticides-rules-1971/)
- [Urea price report](https://www.socialnews.xyz/2026/03/20/no-plan-to-hike-urea-prices-clarifies-centre/)
- [Rabi 2026-27 DAP price report](https://www.businessworld.in/article/cabinet-clears-rs-62-370-cr-rabi-fertiliser-subsidy-keeps-dap-at-rs-1-350-633122)
- [iFMS and farmer-ID report](https://ommcomnews.com/india-news/indias-digital-fertiliser-distribution-system-covers-over-14-crore-aadhaar-linked-farmers/)
- [PoS mismatch suspensions](https://www.tribuneindia.com/news/haryana/data-mismatch-licences-of-6-fertiliser-dealers-suspended)
- [Maharashtra tagging report](https://www.global-agriculture.com/india-region/maharashtra-prohibits-linking-subsidised-fertilisers-with-other-input-sales/)
- [GTA exemptions after July 2022](https://taxguru.in/goods-and-service-tax/specifically-exempt-good-transport-agency-services-gst.html)
- [57th GST Council update](https://www.dhruvaadvisors.com/wp-content/uploads/2026/11/57th-GST-Council-Meeting.pdf)
