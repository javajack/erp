---
title: "Sector packs: overview"
description: "What a sector pack is, the twenty-five packs researched so far, how they were checked and where they stop."
sidebar:
  order: 0
---

A business does not buy a ledger. It buys something that already knows how a pharmacy, a restaurant or a transport firm works. A sector pack is that knowledge, delivered as configuration on top of the [finance core](/start/overview/) and the [modules](/modules/module-contract/). The core and the modules are the same for everyone; the pack is what makes the product fit one kind of business on the first day.

## The three layers

~~~mermaid
flowchart TB
  SP["Sector pack: chart overlay, master fields, document templates, posting rules, rule-pack parameters, registers, reports, integrations, agent skills"]
  M["Modules: inventory, selling and buying, point of sale, manufacturing, payroll and HR, assets and projects"]
  C["Finance core: ledgers, posting engine, tax engine, documents, open items, banking, close, reports, India compliance"]
  SP --> M
  SP --> C
  M --> C
~~~

A pack never changes the kernel. It may contain only these kinds of artefact:

| Artefact | What it is | Example |
|---|---|---|
| Chart overlay | Accounts added under the core groups | Aggregator receivable for a restaurant |
| Master extension | Extra fields on item, party or other masters | Batch, expiry and drug schedule on a pharmacy item |
| Document template | A layout with the statutory fields the sector must print | Drug licence numbers on a pharma invoice |
| Posting rule | How a sector event becomes ledger entries | Marketplace payout with commission and tax deducted |
| Rule-pack parameter | A dated statutory value | The room-tariff boundary for hotel GST |
| Register | A record the law or a regulator requires | Schedule H1 register |
| Report | A report the owner or accountant expects | Trip profit by vehicle |
| Integration | A feed or connector | Aggregator settlement statement import |
| Agent skill | A task a built-in agent can do in the sector | Match a payout to its orders |

## The packs

| Pack | Who it covers | Requirements | Sourced claims | From primary sources | Re-checked | Corrected |
|---|---|---:|---:|---:|---:|---:|
| [Retail counters and chains](/sectors/retail-counter-and-chains/) | Kirana and general stores, supermarkets, apparel, footwear, electronics; single shops, chains and franchises | 55 | 46 | 32 | 39 | 1 |
| [Wholesale trade and distribution](/sectors/wholesale-and-distribution/) | FMCG distributors and stockists, traders and importers, agency houses and commission agents | 51 | 44 | 26 | 33 | 1 |
| [Pharmacies and pharma distribution](/sectors/pharmacy-and-pharma-distribution/) | Retail chemists, pharmacy chains, hospital pharmacies, stockists and distributors | 59 | 58 | 47 | 53 | 3 |
| [Clinics, hospitals and diagnostics](/sectors/clinics-hospitals-and-diagnostics/) | Clinics, nursing homes, small hospitals, diagnostic labs, dental and eye-care chains | 55 | 45 | 22 | 37 | 1 |
| [Restaurants and food service](/sectors/restaurants-and-food-service/) | Restaurants, quick-service chains, cafes, bakeries and sweet shops, cloud kitchens, caterers, bars | 63 | 60 | 42 | 55 | 1 |
| [Hotels and lodging](/sectors/hotels-and-lodging/) | Hotels and lodges, resorts, serviced apartments, homestays, banquet halls, franchised and managed hotels | 62 | 61 | 36 | 52 | 3 |
| [Manufacturing and job work](/sectors/manufacturing-and-job-work/) | Small and mid-size factories, principals who send goods for job work, and job workers | 50 | 38 | 20 | 37 | 1 |
| [Construction, contractors and real estate](/sectors/construction-and-real-estate/) | Works contractors, sub-contractors, interior firms, developers and builders, government contractors | 47 | 48 | 31 | 45 | 0 |
| [Services and professional firms](/sectors/services-and-professional-firms/) | IT and software services, agencies, consultants, CA and law firms, staffing firms, freelancers | 53 | 37 | 15 | 31 | 2 |
| [E-commerce and direct-to-consumer sellers](/sectors/ecommerce-and-d2c-sellers/) | Marketplace sellers, own-website brands, social-commerce and quick-commerce suppliers | 46 | 25 | 2 | 15 | 2 |
| [Education, coaching and charitable trusts](/sectors/education-and-trusts/) | Schools and colleges run by trusts, coaching institutes, training centres, charitable trusts and NGOs | 50 | 57 | 4 | 42 | 2 |
| [Jewellery](/sectors/jewellery/) | Jewellery retailers and chains, bullion dealers, manufacturers and artisan job work | 52 | 59 | 41 | 56 | 4 |
| [Transport and logistics](/sectors/transport-and-logistics/) | Goods transport agencies, fleet owners, couriers, freight forwarders, warehousing, passenger transport | 58 | 52 | 32 | 49 | 4 |
| [Agricultural and commodity trade](/sectors/agri-and-commodity-trade/) | Mandi commission agents and traders, mills, farmer producer organisations, dairies, cold storages, input dealers | 44 | 48 | 34 | 44 | 2 |
| [Automobile dealers and workshops](/sectors/automobile-dealers-and-workshops/) | Vehicle dealers and sub-dealers, used-vehicle dealers, workshops, spare-parts and tyre dealers | 42 | 42 | 16 | 40 | 2 |
| [Petrol pumps and fuel stations](/sectors/petrol-pumps-and-fuel-stations/) | Dealer-run fuel outlets of the oil companies, CNG and auto-LPG stations, with lubricants and a store | 59 | 51 | 30 | 43 | 2 |
| [Exporters of goods](/sectors/exporters-of-goods/) | Manufacturer and merchant exporters, including small exporters through courier and e-commerce | 50 | 50 | 29 | 42 | 3 |
| [Salons, gyms and membership businesses](/sectors/salons-gyms-and-membership-businesses/) | Salons and spas, gyms and studios, co-working and other prepaid-package and membership businesses | 58 | 55 | 44 | 46 | 2 |
| [Travel agents and tour operators](/sectors/travel-agents-and-tour-operators/) | Air-ticketing agents, tour operators, hotel and holiday booking agents, visa and forex facilitation | 45 | 44 | 36 | 39 | 1 |
| [Housing societies, resident associations and clubs](/sectors/housing-societies-and-clubs/) | Co-operative housing societies, apartment and resident associations, members clubs | 44 | 48 | 22 | 46 | 2 |
| [Real-estate brokers and channel partners](/sectors/real-estate-brokers/) | Property brokers, developer channel partners, resale, leasing and rental agents | 54 | 49 | 29 | 36 | 1 |
| [Insurance and financial-product agents](/sectors/insurance-and-financial-product-agents/) | Insurance agents and brokers, mutual fund distributors, loan agents, stock-broker authorised persons | 48 | 49 | 29 | 36 | 4 |
| [Chit funds and nidhi companies](/sectors/chit-funds-and-nidhi-companies/) | Registered chit fund companies and nidhi companies | 45 | 91 | 80 | 81 | 1 |
| [Textile and garment trade](/sectors/textile-and-garment-trade/) | Fabric, saree and garment wholesalers and brands, textile agents, processing job workers | 54 | 68 | 50 | 53 | 2 |
| [Printing and packaging](/sectors/printing-and-packaging/) | Commercial printers, packaging converters, signage printers, book publishers and printers | 53 | 82 | 68 | 57 | 3 |
| **Total** | | **1,297** | **1,307** | **817** | **1,107** | **50** |

Each page has the same fifteen sections: who it covers, how money moves, masters and documents, accounting treatment with worked journals, GST, income tax and other levies, licences and registers, branches and franchises, reports, pain points, what the pack contains, requirements, edge cases, what was not verified, and sources. Requirement ids have the form SEC-RET-R-001. Claim ids have the form S-RET-001 and resolve to a line in research/sectors/ in the repository, with the source that was opened.

## How the packs were made and checked

1. **Research and writing.** An AI agent researched each sector on the web on 27 December 2026 and wrote the page. It was told to write nothing statutory from memory, to open every source it relied on, to prefer notifications, circulars, Acts and regulator pages, and to state statutory numbers as dated rule-pack parameters. It also reused checked claims from the earlier research (ids such as 08-184).
2. **Independent verification.** A second AI agent that had not written the page re-opened the source of every statutory claim, looked for a primary source where the author had used a secondary one, and corrected the page. Across the twenty-five packs it re-checked 1,107 claims: 1,055 confirmed, 50 corrected and 2 left unconfirmed. It also added rules the first author had missed. Each page ends with a Verification section listing what changed.
3. **Checks by the orchestrating model.** A script checked that every cited claim exists and that requirement ids are unique. The orchestrating model added up the fifteen worked journals of one pack by hand and looked up two of the newly added claims independently. For the ten packs added later on 27 December 2026 it added up the ten chit fund journals, checked the fuel price build-up arithmetic and looked up two claims independently; one lookup found a longer realisation period for rupee-invoiced exports that the exporters page did not have, now listed there as not verified.

## Limits

- **AI wrote these pages and AI checked them.** No chartered accountant, tax practitioner or person who works in these sectors has reviewed them. The verification agent confirmed far more than it corrected; that may mean the first drafts were good, or that the check was lenient.
- **Many confirmations rest on secondary sources.** Of 1,307 claims, 817 cite a primary source. The education, e-commerce and housing-society packs lean most on secondary sources.
- **The law is as read on 27 December 2026.** Several pages rely on changes made in late 2026 and on Bills not yet enacted; each says so. Statutory values must be loaded into rule packs from the notified text, not from these pages.
- **State rules are mostly not researched.** State excise, market fees, professional tax, road tax, shop and establishment rules and State e-way bill limits are named as parameters with few values.
- **Every page lists what could not be confirmed** under "Not verified and open questions". Read that section before building from a page.
- **Competitor comparison is deliberately left out.** The pages name tools in use only for context.

## Sectors not yet researched

The ten sectors this page listed as pending on 27 December 2026 (fuel stations, exporters, membership businesses, travel, housing societies, real-estate brokers, insurance and financial-product agents, chit funds and nidhi companies, textiles, printing and packaging) now have packs above.

Sectors still without a pack. This list is the author's own, not the result of research into demand: manpower, security and facility-service agencies; advertising, media and event agencies; cinemas and entertainment; mining, quarrying and brick kilns; liquor trade under State excise; farmer producer companies and dairies; non-bank lenders and microfinance; charities other than education trusts; telecom, cable and internet franchisees; courier and logistics franchisees.
