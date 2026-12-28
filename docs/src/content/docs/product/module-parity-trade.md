---
title: "Competitor parity: inventory, trade and point of sale"
description: "How our inventory, selling, buying and point-of-sale specifications compare with features that earlier research documented in other products."
sidebar:
  order: 5
---

[module: trade] Orders and pricing. [module: inventory] Stock operations. [module: manufacturing] Production. [module: point of sale] Checkout. [core] Use the [layer map](/product/layer-map/) for shared financial effects.

## How to read this page

This page lists features that earlier research documented in competing products for inventory, selling and buying, and point of sale, and says where our specifications cover each one. Earlier competitor work compared only the finance core.

It rests only on four research files and their checked claims: inventory products (ids starting 15), competitors (06), pain points (07) and GST integration field issues (13). Nothing was looked up again and no product was installed or tested. Most claims come from vendor help, product and pricing pages, so they show published or advertised scope, not how well a feature works or which plan includes it. A product missing from a row was not documented for it; that does not mean it lacks the feature.

Requirement ids point to these pages: INV in the [inventory core](/domain-specs/inventory-core/), STK in [inventory documents](/domain-specs/inventory-documents/), TRD in [trade cycles](/domain-specs/trade-cycles/), GST in [GST on transactions](/domain-specs/gst-transactions/), MFG in [manufacturing](/domain-specs/manufacturing/), MOD on the [module pages](/modules/inventory/), and SEC in the [sector packs](/sectors/). A requirement that exists only in a sector pack is shown as that pack's requirement.

Verdicts:

- **Covered**: a requirement or page states the behaviour. This says nothing about whether it has been built.
- **Partly covered**: some of it is specified; the row says what is missing.
- **Not covered**: nothing was found in the specifications searched.
- **Deliberately different**: our pages choose another design or leave it out of scope.

Importance is judged from the number of products documented for the feature in these claims. Table stakes means four or more. Differentiator means two or three, or a larger number that are mostly specialist products. Niche means one product or one trade. Because the research was not a feature-by-feature survey, these ratings are estimates.

The coverage check searched the specifications by term and read the matching requirements. It did not read every requirement, so a "Not covered" verdict should be confirmed before work is planned on it.

## Summary

82 features were found.

| Verdict | Features | Table stakes | Differentiator | Niche |
|---|---|---|---|---|
| Covered | 58 | 19 | 19 | 20 |
| Partly covered | 13 | 3 | 7 | 3 |
| Not covered | 6 | 1 | 2 | 3 |
| Deliberately different | 5 | 0 | 2 | 3 |
| Total | 82 | 23 | 30 | 29 |

[review S5-69] The ten original priorities, including the phone requirement now specified, are detailed under [Gaps to close first](#gaps-to-close-first):

1. Barcode generation and item label printing (table stakes).
2. Billing on a phone (table stakes).
3. Margin report by item, invoice line and party (table stakes).
4. Low-stock and reorder-status list (table stakes).
5. Near-expiry warning and expiry report for every trade (table stakes).
6. Online channel stock publishing and sync state (differentiator).
7. Stock ageing report (differentiator).
8. Movement analysis and slow movers (differentiator).
9. Weighing scale at the counter (differentiator).
10. Rack or shelf position (differentiator).

## Inventory

| Feature | Products that have it (claim ids) | Our specification | Verdict | Importance |
|---|---|---|---|---|
| Alternate and compound units with a conversion factor | TallyPrime (`15-026`, `15-216`), BUSY (`15-166`), Vyapar (`15-205`), Zoho Inventory (`15-102`), ERPNext (`15-001`, `15-002`) | INV-R-015 to INV-R-017 | Covered | Table stakes |
| A different pack size on one voucher (box of 10 entered as 5) | TallyPrime (`15-217`) | INV-R-017: a factor already on the line is kept | Covered | Niche |
| Alternate-unit factor locked once the unit has been used | TallyPrime (`15-028`), BUSY (`15-166`) | INV-R-017 and MOD-INV-R-010. Missing: MOD-INV-R-010 protects the stock unit only; no rule locks or versions an alternate-unit factor after use | Partly covered | Differentiator |
| Quantity decimal limit and rounding control | TallyPrime (`15-027`), BUSY (`15-167`) | Quantity precision setting on [inventory](/modules/inventory/); INV-R-072 | Covered | Differentiator |
| Item groups and a second category axis | TallyPrime (`15-035`) | INV-R-012 (item group and brand); dimensions, INV-R-033 | Covered | Niche |
| Variants by size, colour and design, with stock per variant | BUSY (`15-267`), LOGIC ERP (`15-069`), Swipe (`15-259`) | INV-R-019 to INV-R-025; SEC-TEX-R-009 | Covered | Differentiator |
| HSN, GST rate and cess on the item, with rate history by date | myBillBook (`15-058`), RealBooks (`15-151`), TallyPrime (`15-117`) | [Tax engine](/core/tax-engine/); SEC-RET-R-002, SEC-PHA-R-055 | Covered | Differentiator |
| MRP by batch, and tax worked back from a tax-inclusive MRP | BUSY (`15-267`), Vyapar (`15-050`), Unicommerce (`15-078`), LOGIC ERP (`15-070`), TallyPrime (`15-118`) | SEC-RET-R-003 to SEC-RET-R-005, SEC-PHA-R-005, SEC-PHA-R-017, SEC-PHA-R-018; batch prices in INV-R-038. Defined in the sector packs | Covered | Table stakes |
| Batch tracking with manufacture date, expiry and vendor batch number | TallyPrime (`15-037`), Marg ERP (`15-063`), BUSY (`15-226`), Vyapar (`15-050`), myBillBook (`15-056`), Zoho Inventory (`15-319`), Unicommerce (`15-078`), Ginesys (`15-265`), LOGIC ERP (`15-070`) | INV-R-086 to INV-R-092 | Covered | Table stakes |
| Serial and IMEI tracking | BUSY (`15-267`), Vyapar (`15-052`), myBillBook (`15-221`), Zoho Inventory (`15-106`), Swipe (`15-081`), Ginesys (`15-265`), ERPNext (`15-014`), Odoo (`15-113`) | INV-R-094 to INV-R-105; SEC-RET-R-043 | Covered | Table stakes |
| Warranty and sale history for each unit | myBillBook (`15-221`), Vyapar (`15-055`, date kept in the description) | INV-R-097 | Covered | Differentiator |
| Barcode scanning at entry and in counts | Vyapar (`15-055`), myBillBook (`15-222`), Zoho Inventory (`15-210`), ERPNext (`15-008`) | INV-R-223, TRD-R-265; a barcode already on another item is a check at level ask for a reason, and a scan that matches more than one item asks which; this revises the refusal in INV-R-011 [decision SWEEP-PLT-10] | Covered | Table stakes |
| Barcode generation and label printing | Vyapar (`15-224`), myBillBook (`15-059`, `15-223`), Zoho Inventory (`15-102`), Ginesys (`15-076`), LOGIC ERP (`15-071`, `15-073`) | None found. INV-R-011 stores and validates barcodes; [print templates](/ai/human-experience/) cover documents, not item labels | Not covered | Table stakes |
| Shared GS1 product barcode library | Vyapar (`15-224`) | None found | Not covered | Niche |
| Item master import from a spreadsheet | LOGIC ERP (`15-071`) | HUX-02 on [human experience](/ai/human-experience/) | Covered | Niche |
| Nested godowns and warehouses, stock by location | TallyPrime (`15-034`), BUSY (`15-267`), myBillBook (`15-060`), Swipe (`15-082`), ERPNext (`15-237`) | INV-R-029, INV-R-030 | Covered | Table stakes |
| Rack or shelf location shown at billing and in reports | Marg ERP (`15-045`, `15-122`), Vyapar (`15-051`) | Racks can be child locations (INV-R-029). Missing: a shelf position on the item, shown on the bill line and in the pick view | Partly covered | Differentiator |
| Bin tracking and putaway | Zoho Inventory (`15-101`), Zoho Books (`15-093`), Ginesys (`15-074`) | INV-R-029; putaway STK-R-200 to STK-R-204 | Covered | Differentiator |
| Transfer between shop and godown, including a transit stage | TallyPrime (`15-036`), Vyapar (`15-224`), myBillBook (`15-060`), GoFrugal (`15-067`), Swipe (`15-084`), ERPNext (`15-006`), Odoo (`15-243`, `15-244`) | STK-R-010, STK-R-011, INV-R-031 | Covered | Table stakes |
| Transfer between branches, with tax between different registrations | TallyPrime (`15-231`, `15-232`, `15-275`, `15-276`), Marg Books (`06-149`), SAP Business One (`06-206`) | J115 to J118 on [inventory](/modules/inventory/); SEC-RET-R-044, SEC-PHA-R-052 | Covered | Differentiator |
| Consignment and goods held by or for another party | TallyPrime (`15-227`, `15-228`), Odoo (`15-116`) | Party as owner or holder on [inventory](/modules/inventory/); INV-R-004; SEC-WHL-R-042, SEC-WHL-R-043 (agent side). Missing: one general flow for our own stock consigned to an agent outside the sector packs | Partly covered | Differentiator |
| Physical count with adjustment, and reasons for loss or damage | TallyPrime (`15-229`), Vyapar (`15-054`), Zoho Inventory (`15-210`), Swipe (`15-257`), ERPNext (`15-008`) | STK-R-240 to STK-R-249; J151; SEC-RET-R-040 | Covered | Table stakes |
| Counting on a phone | Zoho Inventory (`15-209`) | Counts are specified (STK-R-240). Missing: a phone counting screen with scan entry | Partly covered | Niche |
| Expired stock blocked from sale, FEFO picking | Unicommerce (`15-079`), Swipe (`15-260`), ERPNext (`15-015`), Odoo (`15-115`) | INV-R-089, INV-R-107; SEC-PHA-R-014. An expired batch on a sale or dispatch is a check at level warn that shows the consequence, and at level ask for a reason for a pharmacy (SEC-PHA-R-014); the entity may raise it. An override is recorded and shown on the exception list [decision SWEEP-PLT-5] | Covered | Table stakes |
| Near-expiry warning and expiry-range stock report | TallyPrime (`15-153`), myBillBook (`15-061`), Swipe (`15-260`), Marg ERP (`15-046`) | SEC-PHA-R-015 and the retail report list on [retail](/sectors/retail-counter-and-chains/). Missing: warning days and an expiry report in the inventory module for other trades | Partly covered | Table stakes |
| Breakage and expiry returns to the supplier, and scrap store | Marg ERP (`15-046`, `15-048`, `15-049`) | INV-R-099; SEC-PHA-R-040, SEC-PHA-R-041, SEC-PHA-R-044; SEC-WHL-R-030 | Covered | Niche |
| Negative stock control | Ginesys (`15-076`), Zoho Books (`15-091`), ERPNext (`15-014`) | INV-R-054 to INV-R-056; offered, as a check at level warn by default; an entity may set stop [decision INV-1] [decision SWEEP-PLT-6] | Covered | Differentiator |
| Reorder level with automatic purchase requests, by warehouse | TallyPrime (`15-119`), ERPNext (`15-239`, `15-240`), Odoo (`15-243`) | INV-R-043, INV-R-044; TRD-R-069 for minimum order quantity | Covered | Differentiator |
| Low-stock or reorder-status list | TallyPrime (`15-120`), Vyapar (`15-051`), myBillBook (`15-057`), Swipe (`15-258`) | INV-R-043 raises requests and INV-R-059 computes projected quantity. Missing: a list of items below level | Partly covered | Table stakes |
| Reorder quantity informed by sales and margin, or a replenishment planner | Marg ERP (`15-047`), Ginesys (`15-077`, through an add-on) | INV-R-043 uses level and projected quantity only. Production planning forecasts are on [manufacturing](/modules/manufacturing/) | Not covered | Differentiator |
| Stock reservation and projected quantity | Ginesys (`15-075`), ERPNext (`15-012`, `15-013`, `15-238`) | STK-R-260 to STK-R-268; INV-R-059 | Covered | Differentiator |
| Kits and composite items with a packing list | Zoho Inventory (`15-095`), Zoho Books (`15-093`), ERPNext (`15-017`, `15-021`) | TRD-R-055, TRD-R-056; STK-R-140, STK-R-141 | Covered | Differentiator |
| Bills of material, more than one per item, with by-products and cost shares | TallyPrime (`15-121`), BUSY (`15-226`), ERPNext (`15-202`, `15-203`) | MFG-R-003, MFG-R-008, MFG-R-016 | Covered | Differentiator |
| Production variance, work in progress and overhead accounts | BUSY (`15-226`), Odoo (`15-187`, `15-188`) | [Manufacturing](/modules/manufacturing/); MFG-R-082, MFG-R-099 | Covered | Differentiator |
| Job work for principal and worker, including closing an incomplete order | TallyPrime (`15-040`, `15-233`, `15-039`) | MFG-R-101 to MFG-R-112; STK-R-431; ITC-04 rows in the sector packs | Covered | Niche |
| Wastage and repacking | TallyPrime (`15-269`) | STK-R-012 to STK-R-014; MFG-R-018 | Covered | Niche |
| Recipes and central kitchen supply | GoFrugal (`15-065`, `15-066`) | SEC-RST-R-041; outlet transfers on [restaurants](/sectors/restaurants-and-food-service/) | Covered | Niche |
| Choice of valuation method, per item | TallyPrime (`15-029`, `15-031`), Marg ERP (`15-150`), BUSY (`15-041`), Vyapar (`15-053`), Zoho (`15-089`, `15-095`), LOGIC ERP (`15-316`), ERPNext (`15-003`), Odoo (`15-110`) | INV-R-060 to INV-R-064; INV-R-014 | Covered | Table stakes |
| Valuation at last purchase rate, last sale rate or a self-entered rate | TallyPrime (`15-029`), BUSY (`15-041`), Marg ERP (`15-150`) | Read INV-R-060 with the [module](/modules/inventory/) including specific identification and the statutory warning on LIFO [review S5-70]. Missing: these bases, even as a report-only view | Not covered | Differentiator |
| Comparing closing stock value across methods | TallyPrime (`15-032`) | None found | Not covered | Niche |
| Landed cost: freight, duty and insurance added to stock | ERPNext (`15-016`, `15-007`) | STK-R-130 to STK-R-132; added-cost events on [selling and buying](/modules/trade/); SEC-WHL-R-038 | Covered | Niche |
| Back-dated entries revalue stock | RealBooks (`15-087`), ERPNext (`15-011`) | [Adjustment entries, not reposting](/modules/module-contract/#back-dated-stock-movements); posted figures are not rewritten | Deliberately different | Differentiator |
| Choice of periodic or perpetual inventory | Odoo (`15-114`) | The entity chooses perpetual accounting (the default) or periodic accounting, and quantities are tracked either way, see [inventory](/modules/inventory/) [decision INV-7] [decision SWEEP-PLT-7] | Covered | Niche |
| Separate physical and accounting stock moved by different documents | Zoho Inventory (`15-096`, `15-097`) | One stock ledger. Unbilled receipts post an accrual, see [selling and buying](/modules/trade/) | Deliberately different | Niche |
| Stock summary and item movement history | TallyPrime (`15-152`), Vyapar (`15-225`), Swipe (`15-261`), ERPNext (`15-237`) | `stock.balance` and `stock.ledger` on [inventory](/modules/inventory/); stock value summary and RPT-R-320 on [books and registers](/reports/books-and-registers/) | Covered | Table stakes |
| Gross profit and margin by item, invoice line and party | TallyPrime (`15-152`), ERPNext (`15-200`), Zoho Inventory (`15-102`), Vyapar (`15-053`, `06-354`) | TRD-R-237 (orders and quotations); gross margin as a measure on [reporting](/workflows/reporting/); store margin in the [retail pack](/sectors/retail-counter-and-chains/). Missing: a defined report of margin on posted sales by item, invoice line and party | Partly covered | Table stakes |
| Stock ageing report | TallyPrime (`15-215`), RealBooks (`15-085`) | Closing snapshots keep ageing layers on [part 3](/domain-specs/inventory-core-3/). [Books and registers](/reports/books-and-registers/) says ageing is in Inventory, but no requirement defining the report was found | Partly covered | Differentiator |
| Movement analysis and slow movers | TallyPrime (`15-033`), LOGIC ERP (`15-070`) | Non-moving stock is listed as a report in the [retail](/sectors/retail-counter-and-chains/) and [pharmacy](/sectors/pharmacy-and-pharma-distribution/) packs. Missing: a definition and a movement analysis across periods | Partly covered | Differentiator |
| Online channel stock and order synchronisation, with repair of failed orders | Zoho (`15-093`, `15-098`), Unicommerce (`15-192`, `15-194`, `15-197`), Vinculum (`15-262`, `15-263`), Ginesys (`15-075`) | Orders arrive by API ([scope](/start/scope-and-non-goals/)); SEC-ECM-R-002, SEC-ECM-R-003. Missing: publishing available stock to channels, listing sync state and retry | Partly covered | Differentiator |
| Stock operations through an API | Zoho Inventory (`15-106` to `15-108`, `15-319`) | Operations table on [inventory](/modules/inventory/) | Covered | Niche |

## Selling and buying

| Feature | Products that have it (claim ids) | Our specification | Verdict | Importance |
|---|---|---|---|---|
| Quotations and estimates converted to orders or invoices | Zoho Books (`06-012`), BUSY (`06-031`), Vyapar (`06-121`), Marg Books (`06-027`), Refrens (`06-050`), TallyPrime (`06-082`) | TRD-R-010 to TRD-R-017 | Covered | Table stakes |
| Sales and purchase orders | Zoho Books (`06-012`), RealBooks (`15-086`), TallyPrime (`06-081`, `06-082`), Swipe (`06-177`) | TRD-R-018 to TRD-R-030, TRD-R-067 to TRD-R-077 | Covered | Table stakes |
| Delivery notes with or without an order, partial quantities, linked to the invoice | TallyPrime (`15-230`), ERPNext (`15-020`) | TRD-R-039 to TRD-R-041, STK-R-150 to STK-R-157 | Covered | Differentiator |
| Receipt with accepted and rejected quantities and a quality check | ERPNext (`15-018`), Unicommerce (`15-264`), Vinculum (`15-262`) | TRD-R-081, STK-R-160 to STK-R-163, STK-R-165 to STK-R-167, STK-R-100 to STK-R-104 | Covered | Differentiator |
| Sales and purchase returns at the original rate, with debit or credit note | ERPNext (`15-234` to `15-236`), TallyPrime (`15-230`, `15-038`), Vinculum (`15-262`) | TRD-R-093 to TRD-R-100; SEC-ECM-R-026, SEC-ECM-R-028 | Covered | Differentiator |
| Price levels by customer class, with date and quantity breaks and group inheritance | TallyPrime (`15-022` to `15-024`) | INV-R-037 to INV-R-039, TRD-R-101 to TRD-R-118; SEC-WHL-R-001 | Covered | Niche |
| Schemes and free quantity, such as one free on ten | Marg ERP (`15-062`), BUSY (`15-168`) | TRD-R-122, TRD-R-124, TRD-R-125; SEC-RET-R-031, SEC-PHA-R-033, SEC-WHL-R-005 | Covered | Differentiator |
| A scheme attached to a particular batch | Marg ERP (`15-063`) | TRD-R-109 scopes rules to items, groups or brands. Missing: batch scope | Partly covered | Niche |
| Purchase order raised from a sales order for unavailable stock, and direct supplier delivery | Zoho Inventory (`15-207`, `15-208`) | TRD-R-042, TRD-R-086 to TRD-R-088 | Covered | Niche |
| Splitting an order across warehouses with automatic warehouse choice | Vinculum (`15-080`) | Pick lists allocate across locations (STK-R-223). Missing: automatic choice of fulfilling warehouse on the order | Partly covered | Niche |
| Outlet indents consolidated into one purchase order | GoFrugal (`15-068`) | STK-R-215, TRD-R-254 | Covered | Niche |
| Central purchase orders for a retail chain | Marg Books (`06-342`) | STK-R-210 to STK-R-215; [selling and buying](/modules/trade/) | Covered | Niche |
| E-invoice generation, cancellation and bulk generation | TallyPrime (`06-131`), Zoho Books (`06-013`), BUSY (`06-031`), Vyapar (`06-120`), myBillBook (`06-129`), Odoo (`06-189`), ERPNext with India Compliance (`06-199`) | GST-R-066 to GST-R-080 on [GST on transactions](/domain-specs/gst-transactions-2/) | Covered | Table stakes |
| E-way bill from the invoice or a stock movement | TallyPrime (`06-080`), Zoho Books (`06-012`), Marg ERP (`06-243`), Vyapar (`06-120`), Swipe (`15-082`), Odoo (`06-189`) | GST-R-082 to GST-R-095, which include delivery notes and stock entries | Covered | Table stakes |
| Invoice and order templates the business can change | TallyPrime (`06-081`) | Print templates on [configuration model](/core/configuration-model/) and [human experience](/ai/human-experience/) | Covered | Niche |
| Sharing invoices by WhatsApp | TallyPrime (`06-077`), Vyapar (`06-121`), Swipe (`06-176`), BUSY (`06-245`), Marg ERP (`06-104`) | INT-10 on [integrations](/platform/integrations/); [sales and receivables](/workflows/sales-and-receivables/) | Covered | Table stakes |
| Reading a supplier bill from a photo or PDF into a purchase entry | TallyPrime (`06-093`), BUSY (`06-250`), myBillBook (`06-154`), Vyapar (`06-122`), Swipe (`06-180`), Refrens (`06-173`), Odoo (`06-193`) | PUR-02 to PUR-04 on [purchases and payables](/workflows/purchases-and-payables/) | Covered | Table stakes |
| Approval of sales and purchase documents | Zoho Books (`06-014`), BUSY (`06-032`) | Core lifecycle, MOD-TRD-R-012 | Covered | Differentiator |
| Branches working on separate offline data that is later merged | BUSY (`06-032`), TallyPrime (`06-390`) | One platform; only counters and capture work offline, see [scale and offline](/platform/multi-tenancy-and-scale/) | Deliberately different | Differentiator |
| Selling from a van, and route or beat collection | GoFrugal (`15-123`, `15-242`) | SEC-WHL-R-007 to SEC-WHL-R-009 | Covered | Niche |
| Marketing messages to customers | myBillBook (`06-128`, `06-361`) | CRM beyond the customer master is out of [scope](/start/scope-and-non-goals/) | Deliberately different | Niche |
| Own online store | myBillBook (`15-222`) | E-commerce storefronts are out of [scope](/start/scope-and-non-goals/); orders arrive by API | Deliberately different | Niche |

## Point of sale

| Feature | Products that have it (claim ids) | Our specification | Verdict | Importance |
|---|---|---|---|---|
| Billing offline with later synchronisation | Vyapar (`06-119`), Marg ERP (`06-106`, offline desktop) | MOD-POS-R-009 to MOD-POS-R-013; SEC-RET-R-016 | Covered | Differentiator |
| Billing on a phone | Vyapar (`06-119`), myBillBook (`06-127`), Zoho Invoice (`06-181`), Marg Books (`06-027`), Swipe (`06-305`) | The [phone counter](/modules/point-of-sale/#phone-counter) (MOD-POS-R-020) is a supported billing device with camera and paired scans, offline bills and shift reconciliation; its [screens](/ai/human-experience/#mobile) are in HUX-03 and HUX-06 [review S5-69] [decision OPUS-4] | Covered | Table stakes |
| Several tenders on one bill, including cash and UPI | Vyapar (`06-123`), myBillBook (`06-346`) | MOD-POS-R-007; SEC-RET-R-017 | Covered | Differentiator |
| UPI QR and payment links on bills | Vyapar (`06-151`), myBillBook (`06-346`), TallyPrime (`06-083`), Khatabook (`06-156`) | SAL-04 on [sales and receivables](/workflows/sales-and-receivables/); electronic tenders on [point of sale](/modules/point-of-sale/) | Covered | Table stakes |
| Customer credit ledger at the counter (udhaar) | Khatabook (`06-156`, `06-269`) | SEC-RET-R-030; credit part of a bill on [point of sale](/modules/point-of-sale/) | Covered | Niche |
| Weighing scale connection and prepacked scale labels | Marg ERP (`15-064`), LOGIC ERP (`15-072`, `15-073`) | SEC-RET-R-039 decodes scale barcodes. Missing: reading a connected scale and printing prepacked labels | Partly covered | Differentiator |
| Cash drawer connection | Marg ERP (`15-064`) | None found beyond the till as an account | Not covered | Niche |
| Loose sale of strips and tablets | Marg ERP (`15-122`) | SEC-PHA-R-016 | Covered | Niche |
| Search by salt composition and substitute | Marg ERP (`15-122`) | SEC-PHA-R-002, SEC-PHA-R-013 | Covered | Niche |
| Drug schedule warnings at billing | GoFrugal (`15-124`) | SEC-PHA-R-001, SEC-PHA-R-011 | Covered | Niche |

## Gaps to close first

The order weighs importance first, then how much of a daily task is blocked. It is a judgement, not a measurement of demand.

1. **Barcode generation and item label printing.** Proposed: the inventory module must generate fresh internal item barcodes. Keep supplied duplicates under the reason check above and disambiguate scans. Print labels [review S5-71] (item, barcode, price or MRP, batch and expiry) from an item, a goods receipt or a selection, on label and plain paper.
2. **Billing on a phone.** Adopted [review S5-69]: the counter must run on a phone with camera or paired-scanner entry, under the same offline, numbering and shift rules as other billing devices.
3. **Margin report by item, invoice line and party.** Proposed: report sales, cost from the stock ledger, gross margin and margin percentage by item, invoice line, party, branch and period, showing cost changes from later adjustments. [review S5-70] Use sales excluding tax less returns and discounts, less cost of the net units sold. Divide margin by net sales only when positive. Flag estimated costs at inform. Under periodic or external costing show the source and bridge provisional cost to actual after close. Do not value a missing cost as zero.
4. **Low-stock and reorder-status list.** Proposed: one report must list items below reorder level by location, with on hand, reserved, on order and suggested quantity, and raise a purchase request proposal from selected lines.
5. **Near-expiry warning and expiry report for every trade.** Proposed: warning days must be settable by item group in the inventory module, shown at billing and picking, with a stock report by expiry date range.
6. **Online channel stock publishing and sync state.** Proposed: for each connected channel the platform must publish available quantity after reservations, show last successful sync and failed orders, and retry without duplicating stock. [review S5-71] Publish absolute available quantity by item, location and channel with a monotone version. Reconcile acknowledgements and republish latest after stale replies. Compare channel orders to reserved and fulfilled lines by source id. Warn on oversell.
7. **Stock ageing report.** Proposed: report quantity and value by age bucket, item and location as at a date, tied to the stock control accounts. [review S5-70] Reconcile movements and count differences by owner, holder and lot. Produce a shareable confirmation with agreed losses, returns, overdue units and disputed quantities. Show goods held for others separately. Bridge timing differences under periodic accounting.
8. **Movement analysis and slow movers.** Proposed: report opening, inward, outward and closing by item and period, with a configurable rule for slow and non-moving stock.
9. **Weighing scale at the counter.** Proposed: a counter must read weight from a connected scale into a weighed item line and print a prepacked label in the configured scale barcode layout.
10. **Rack or shelf position.** Proposed: an item may carry a shelf position per location, shown on the bill line, pick list and count sheet, without creating a separate stock balance.

The other partly covered or uncovered rows above are smaller items: valuation at last purchase rate, last sale rate or a self-entered rate, which could be offered as a comparison report that posts nothing; alternate-unit factors versioned after use with a warning on changes and the original conversion retained [review S5-71]; shared GS1 product barcode library; consignment and goods held by or for another party; counting on a phone; reorder quantity informed by sales and margin, or a replenishment planner; comparing closing stock value across methods; a scheme attached to a particular batch; splitting an order across warehouses with automatic warehouse choice; cash drawer connection.

## What the research does not tell us

- **Counter operations.** The claims say almost nothing about competitors' shift opening and closing, cash counting, counter returns and exchanges, holding a bill, receipt printing, loyalty points or gift vouchers. Our [point of sale](/modules/point-of-sale/) page specifies most of these, but this page cannot say whether that is ahead of, level with or behind others.
- **Buying depth.** Little is documented about competitors' requests for quotation, supplier quotations, supplier scoring, blanket agreements, over-delivery limits or credit control on orders, so those are not compared.
- **Plans and limits.** A feature shown for a product may need a higher plan or an add-on (`15-077`, `15-081`, `15-101`, `15-102`).
- **Quality and use.** The research cannot say how often a feature is used, how reliable it is, or what share of the market each product holds. Reported faults in other products (for example `15-294`, `15-297`) are individual reports.
- **Sector products.** Specialist restaurant, jewellery, garment and petrol-pump billing products are barely represented in these four files. The [sector pages](/sectors/) rest on their own research, which this comparison did not read for competitor features.
- **Hardware.** Printer, scanner, scale and barcode symbology compatibility was not verified.
- **Demand.** Pain points describe individual difficulties, such as unreliable connectivity (`07-055`), counter staff seeing private finance data (`07-068`) and slow entry (`07-048`, `07-049`). They do not rank the gaps above.
