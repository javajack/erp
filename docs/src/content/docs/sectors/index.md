---
title: "Sector packs: overview"
description: "What a sector pack is, the thirty-five packs researched so far, how they were checked and where they stop."
sidebar:
  order: 0
---

A business does not buy a ledger. It buys something that already knows how a pharmacy, a restaurant or a transport firm works. A sector pack is that knowledge, delivered as configuration on top of the [finance core](/start/overview/) and the [modules](/modules/module-contract/). The core and the modules are the same for everyone; the pack is what makes the product fit one kind of business on the first day.

## The three layers

~~~mermaid
flowchart TB
  SP["Sector pack: chart overlay, master fields, document templates, account bindings, tolerances, registers, report templates, file maps, job settings"]
  M["Modules: inventory, selling and buying, point of sale, manufacturing, payroll and HR, assets and projects"]
  C["Finance core: ledgers, posting engine, tax engine, documents, open items, banking, close, reports, India compliance"]
  SP --> M
  SP --> C
  M --> C
~~~

[pack] Use the [layer map](/product/layer-map/) and [MOD-CTR-R-023](/modules/module-contract/). A pack configures published capabilities. [core] Dated statutory content lives in the rule packs, and the posting engine owns posting behaviour. Each optional module owns its operational facts.

| Artefact | What it is | Example |
|---|---|---|
| Chart overlay | Accounts added under the core groups | Aggregator receivable for a restaurant |
| Master extension | Field definitions on existing [core] or module masters | Drug schedule label on an inventory item |
| Document template | A layout with the statutory fields the sector must print | Drug licence numbers on a pharma invoice |
| Account binding | Choose roles on an existing [core] rule | Marketplace payout with commission and tax deducted |
| Rule-pack parameter | A reference to a dated [core] statutory value | The room-tariff boundary for hotel GST |
| Register | A record the law or a regulator requires | Schedule H1 register |
| Report | A report the owner or accountant expects | Trip profit by vehicle |
| File map | Columns for a [core] adapter | Aggregator settlement statement import |
| Job template | Parameters for an existing [core] or module job | Match a payout to its orders |

## Ranked deep dives

[pack] The [priority study](/evidence/sector-priorities/#full-ranking) ranks pilot opportunities; the order was corrected on 28 December 2026 [decision OPUS-19]. Each guide links its operational steps to the shared specification.

1. [Wholesale trade and distribution](/sectors/deep-dives/wholesale-and-distribution/)
2. [E-commerce and direct-to-consumer sellers](/sectors/deep-dives/ecommerce-and-d2c-sellers/)
3. [Exporters of goods](/sectors/deep-dives/exporters-of-goods/)
4. [Restaurants and food service](/sectors/deep-dives/restaurants-and-food-service/)
5. [Construction, contractors and real estate](/sectors/deep-dives/construction-and-real-estate/)
6. [Importers and traders of imported goods](/sectors/deep-dives/importers-and-import-traders/)
7. [Manufacturing and job work](/sectors/deep-dives/manufacturing-and-job-work/)
8. [Textile and garment trade](/sectors/deep-dives/textile-and-garment-trade/)
9. [Government contractors and suppliers](/sectors/deep-dives/government-contractors-and-suppliers/)
10. [Transport and logistics](/sectors/deep-dives/transport-and-logistics/)

## The packs

| Pack | Who it covers | Requirements | Sourced claims | From primary sources | Re-checked | Corrected |
|---|---|---:|---:|---:|---:|---:|
| [Retail counters and chains](/sectors/retail-counter-and-chains/) | Kirana and general stores, supermarkets, apparel, footwear, electronics; single shops, chains and franchises | 61 | 46 | 32 | 39 | 1 |
| [Wholesale trade and distribution](/sectors/wholesale-and-distribution/) | FMCG distributors and stockists, traders and importers, agency houses and commission agents | 53 | 44 | 26 | 33 | 1 |
| [Pharmacies and pharma distribution](/sectors/pharmacy-and-pharma-distribution/) | Retail chemists, pharmacy chains, hospital pharmacies, stockists and distributors | 61 | 58 | 47 | 53 | 3 |
| [Clinics, hospitals and diagnostics](/sectors/clinics-hospitals-and-diagnostics/) | Clinics, nursing homes, small hospitals, diagnostic labs, dental and eye-care chains | 57 | 45 | 22 | 37 | 1 |
| [Restaurants and food service](/sectors/restaurants-and-food-service/) | Restaurants, quick-service chains, cafes, bakeries and sweet shops, cloud kitchens, caterers, bars | 66 | 60 | 42 | 55 | 1 |
| [Hotels and lodging](/sectors/hotels-and-lodging/) | Hotels and lodges, resorts, serviced apartments, homestays, banquet halls, franchised and managed hotels | 64 | 61 | 36 | 52 | 3 |
| [Manufacturing and job work](/sectors/manufacturing-and-job-work/) | Small and mid-size factories, principals who send goods for job work, and job workers | 52 | 38 | 20 | 37 | 1 |
| [Construction, contractors and real estate](/sectors/construction-and-real-estate/) | Works contractors, sub-contractors, interior firms, developers and builders, government contractors | 50 | 48 | 31 | 45 | 0 |
| [Services and professional firms](/sectors/services-and-professional-firms/) | IT and software services, agencies, consultants, CA and law firms, staffing firms, freelancers | 55 | 37 | 15 | 31 | 2 |
| [E-commerce and direct-to-consumer sellers](/sectors/ecommerce-and-d2c-sellers/) | Marketplace sellers, own-website brands, social-commerce and quick-commerce suppliers | 47 | 25 | 2 | 15 | 2 |
| [Education, coaching and charitable trusts](/sectors/education-and-trusts/) | Schools and colleges run by trusts, coaching institutes, training centres, charitable trusts and NGOs | 53 | 57 | 4 | 42 | 2 |
| [Jewellery](/sectors/jewellery/) | Jewellery retailers and chains, bullion dealers, manufacturers and artisan job work | 54 | 59 | 41 | 56 | 4 |
| [Transport and logistics](/sectors/transport-and-logistics/) | Goods transport agencies, fleet owners, couriers, freight forwarders, warehousing, passenger transport | 59 | 52 | 32 | 49 | 4 |
| [Agricultural and commodity trade](/sectors/agri-and-commodity-trade/) | Mandi commission agents and traders, mills, farmer producer organisations, dairies, cold storages, input dealers | 46 | 48 | 34 | 44 | 2 |
| [Automobile dealers and workshops](/sectors/automobile-dealers-and-workshops/) | Vehicle dealers and sub-dealers, used-vehicle dealers, workshops, spare-parts and tyre dealers | 46 | 42 | 16 | 40 | 2 |
| [Petrol pumps and fuel stations](/sectors/petrol-pumps-and-fuel-stations/) | Dealer-run fuel outlets of the oil companies, CNG and auto-LPG stations, with lubricants and a store | 61 | 51 | 30 | 43 | 2 |
| [Exporters of goods](/sectors/exporters-of-goods/) | Manufacturer and merchant exporters, including small exporters through courier and e-commerce | 52 | 50 | 29 | 42 | 3 |
| [Salons, gyms and membership businesses](/sectors/salons-gyms-and-membership-businesses/) | Salons and spas, gyms and studios, co-working and other prepaid-package and membership businesses | 59 | 55 | 44 | 46 | 2 |
| [Travel agents and tour operators](/sectors/travel-agents-and-tour-operators/) | Air-ticketing agents, tour operators, hotel and holiday booking agents, visa and forex facilitation | 47 | 44 | 36 | 39 | 1 |
| [Housing societies, resident associations and clubs](/sectors/housing-societies-and-clubs/) | Co-operative housing societies, apartment and resident associations, members clubs | 46 | 48 | 22 | 46 | 2 |
| [Real-estate brokers and channel partners](/sectors/real-estate-brokers/) | Property brokers, developer channel partners, resale, leasing and rental agents | 56 | 49 | 29 | 36 | 1 |
| [Insurance and financial-product agents](/sectors/insurance-and-financial-product-agents/) | Insurance agents and brokers, mutual fund distributors, loan agents, stock-broker authorised persons | 49 | 49 | 29 | 36 | 4 |
| [Chit funds and nidhi companies](/sectors/chit-funds-and-nidhi-companies/) | Registered chit fund companies and nidhi companies | 47 | 91 | 80 | 81 | 1 |
| [Textile and garment trade](/sectors/textile-and-garment-trade/) | Fabric, saree and garment wholesalers and brands, textile agents, processing job workers | 55 | 68 | 50 | 53 | 2 |
| [Printing and packaging](/sectors/printing-and-packaging/) | Commercial printers, packaging converters, signage printers, book publishers and printers | 54 | 82 | 68 | 57 | 3 |
| [Manpower, security and facility-service agencies](/sectors/manpower-security-and-facility-agencies/) | Staffing and contract-labour suppliers, security agencies, housekeeping and facility-management firms | 58 | 67 | 58 | 59 | 3 |
| [Electronics, mobile and appliance retail](/sectors/electronics-mobile-and-appliance-retail/) | Mobile phone shops, consumer electronics and appliance dealers, computer and accessory shops, single stores and small chains | 51 | 36 | 31 | 29 | 4 |
| [Hardware, paint, tiles and building-material dealers](/sectors/hardware-paint-and-building-material-dealers/) | Hardware stores, paint dealers, cement and steel dealers, tiles, sanitaryware, plywood and electrical-goods dealers | 47 | 55 | 42 | 51 | 6 |
| [Agri-input dealers](/sectors/agri-input-dealers/) | Retailers and wholesalers of fertiliser, seeds, pesticides and farm equipment, including co-operative outlets | 47 | 63 | 48 | 58 | 7 |
| [Scrap, metal and recycling traders](/sectors/scrap-metal-and-recycling-traders/) | Scrap dealers and aggregators, metal traders, e-waste and plastic recyclers, and rolling mills that buy scrap | 60 | 44 | 38 | 36 | 3 |
| [Importers and traders of imported goods](/sectors/importers-and-import-traders/) | Trading firms and small manufacturers that import goods | 57 | 63 | 53 | 54 | 10 |
| [Government contractors and suppliers](/sectors/government-contractors-and-suppliers/) | Small contractors and suppliers to government departments, local bodies and public sector undertakings, including sellers on the government e-marketplace | 52 | 61 | 50 | 55 | 4 |
| [IT, software and SaaS companies](/sectors/it-software-and-saas-companies/) | Software services firms, SaaS product companies, IT-enabled services and small outsourcing units, selling in India and abroad | 50 | 42 | 26 | 37 | 2 |
| [Charities, NGOs and religious trusts](/sectors/charities-ngos-and-religious-trusts/) | Public charitable trusts, societies and section 8 companies other than educational institutions, and religious trusts and temples | 60 | 75 | 9 | 75 | 13 |
| [Dairies, farmer producer companies and agro-processing mills](/sectors/dairies-farmer-producer-companies-and-agro-mills/) | Milk collection centres and small dairies, farmer producer companies and co-operatives, and rice, flour, dal and oil mills | 52 | 58 | 37 | 51 | 3 |
| **Total** | | **1,884** | **1,871** | **1,209** | **1,612** | **105** |

Each page has the same fifteen sections: who it covers, how money moves, masters and documents, accounting treatment with worked journals, GST, income tax and other levies, licences and registers, branches and franchises, reports, pain points, what the pack contains, requirements, edge cases, what was not verified, and sources. Requirement ids have the form SEC-RET-R-001. Claim ids have the form S-RET-001 and resolve to a line in research/sectors/ in the repository, with the source that was opened.

## How the packs were made and checked

1. **Research and writing.** An AI agent researched each sector on the web on 27 December 2026 and wrote the page. It was told to write nothing statutory from memory, to open every source it relied on, to prefer notifications, circulars, Acts and regulator pages, and to state statutory numbers as dated rule-pack parameters. It also reused checked claims from the earlier research (ids such as 08-184).
2. **Independent verification.** A second AI agent that had not written the page re-opened the source of every statutory claim, looked for a primary source where the author had used a secondary one, and corrected the page. Across the thirty-five packs it re-checked 1,612 claims: 1,504 confirmed, 105 corrected and 3 left unconfirmed. It also added rules the first author had missed. Each page ends with a Verification section listing what changed.
3. **Checks by the orchestrating model.** A script checked that every cited claim exists and that requirement ids are unique. The orchestrating model added up the fifteen worked journals of one pack by hand and looked up two of the newly added claims independently. For the ten packs added later on 27 December 2026 it added up the ten chit fund journals, checked the fuel price build-up arithmetic and looked up two claims independently; one lookup found a longer realisation period for rupee-invoiced exports that the exporters page did not have, now listed there as not verified. For the ten packs added in the third batch (27 and 28 December 2026) a script added up all 128 worked journals and found every one in balance, and the orchestrating model looked up two claims independently: the tax deduction on metal scrap was confirmed against the notification, and the five-year validity of a fertiliser authorisation could not be confirmed, which the agri-input page now says.
4. **Senior review.** On 28 December 2026 the most capable model available read all thirty-five pages in full, in five independent runs. It recorded 169 findings (6 high, 94 medium, 69 low) and fixed 146 on the pages; most were daily events the pack had no requirement for, not errors. It also listed 465 pain points in the user's terms and mapped each to the requirements that answer it. The result is on [Sector pain points](/evidence/sector-pain-points/).

## Limits

- **AI wrote these pages and AI checked them.** No chartered accountant, tax practitioner or person who works in these sectors has reviewed them. The verification agent confirmed far more than it corrected; that may mean the first drafts were good, or that the check was lenient.
- **Many confirmations rest on secondary sources.** Of 1,871 claims, 1,209 cite a primary source. The charities, education, e-commerce and housing-society packs lean most on secondary sources; in the charities pack only 9 of 75 claims cite a primary source, because the income-tax and foreign-contribution sites refused automated reading.
- **The law is as read on 27 December 2026.** Several pages rely on changes made in late 2026 and on Bills not yet enacted; each says so. Statutory values must be loaded into rule packs from the notified text, not from these pages.
- **State rules are mostly not researched.** State excise, market fees, professional tax, road tax, shop and establishment rules and State e-way bill limits are named as parameters with few values.
- **Every page lists what could not be confirmed** under "Not verified and open questions". Read that section before building from a page.
- **Competitor comparison is deliberately left out.** The pages name tools in use only for context.

## Sectors not yet researched

Every sector this page listed as pending on 27 December 2026 now has a pack above, except four: cinemas and entertainment; mining, quarrying and brick kilns; liquor trade under State excise; and non-bank lenders and microfinance.

Sectors still without a pack. This list is the author's own, not the result of research into demand.

- **Trade:** liquor trade under State excise; timber and plywood dealers; LPG distributors; books, stationery and publishers; furniture and home furnishing made to order; optical, surgical and medical-device distributors.
- **Agri and food processing:** cold storage and warehousing; poultry, fisheries and meat processing; bakeries, sweets and packaged-food makers; tea, coffee and spice estates and traders.
- **Manufacturing and extraction:** mining, quarrying, stone crushers and brick kilns; handloom, handicraft and artisan units; leather and footwear; chemicals, plastics and foundries; pharma contract manufacturing.
- **Contracting:** electrical, solar and works contractors to private clients.
- **Services:** advertising, media, event and wedding agencies; coaching centres and edtech; banquet halls, caterers and decorators; cinemas, amusement and gaming zones; telecom, cable, internet and recharge franchisees and banking correspondents; courier and logistics franchisees; taxi fleets, car rental and cab-aggregator partners; customs brokers, freight forwarders and clearing agents; coworking, hostels and rental-property owners; repair, service-centre and maintenance-contract businesses; freelancers, creators and influencers.
- **Structures and finance:** franchise networks (franchisor and franchisee); funded startups (investor reporting, employee stock options); co-operative credit societies; non-bank lenders, microfinance and gold-loan shops.
