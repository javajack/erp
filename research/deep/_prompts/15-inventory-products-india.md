CONTEXT
We are writing a verified specification for an AI-first, API- and MCP-driven business platform for Indian SMEs. Scope was widened on 26 December 2026: beyond the accounting and finance core it now covers HR and payroll, inventory management and deep GST integration. Earlier research (ten topics, ledgers 01 to 12 under research/deep/claims/) already covers GST law, direct tax, payroll and labour law, accounting rules, competitors in accounting, pain points in accounting, and platform design; read the relevant earlier ledger first and do not repeat it. Today is 26 December 2026. India first.

YOUR JOB
Deep web research on the topic below, written to files. Nothing may be guessed. The research will be machine-checked (a script fetches each source and searches for each quote) and independently audited.

RULES
1. Every factual claim must come from a page you actually opened in this session. Prefer primary or official sources (government portals, API specifications and sandbox documentation, gazette notifications, official vendor documentation, help centres and pricing pages, the project's own issue tracker). Use secondary sources only when the primary is unreachable, and label them.
2. For every claim record: source URL, a VERBATIM contiguous quote of 15 to 60 words copied exactly from the page text that carries EVERY number, date, name and condition stated in the claim, the effective date where one applies, and your confidence. If one quote cannot carry the whole claim, narrow the claim or split it.
3. If you cannot verify something, write UNVERIFIED and say what you tried. Never fill gaps from memory. If sources conflict, record both and say which is more authoritative and why.
4. Be exhaustive and specific: error codes, field names, limits, tolerances, time windows, version numbers, prices, edge cases. Prefer tables to prose. Long is fine; shallow is not.
5. State what is true as of December 2026 and list separately anything announced to take effect in 2027.
6. Do not copy more than the short quotes. Write findings in your own words.

DELIVERABLES
A. research/deep/15-inventory-products-india.md with sections in order: Summary (15 bullets or fewer) / Findings (organised by the key questions) / the topic-specific tables requested / Conflicts and unknowns / Product requirements derived (each tagged MUST, SHOULD or COULD, citing claim IDs) / Sources.
B. research/deep/claims/15-inventory-products-india.jsonl, one JSON object per line: id ("15-001" style), claim, value, effective_date (YYYY-MM-DD or null), source_url, source_type (primary | official-vendor | secondary | community), quote, confidence (high | medium | low), category. At least 120 of the most important claims; more is better.

SELF-CHECK BEFORE FINISHING
- Confirm the JSONL parses line by line (python3) and every quote is 15 to 60 words.
- Re-open at least 15 randomly chosen claim URLs and confirm each quote is on the page and carries its claim; fix or drop any that do not.
- Put a one-line account of this in checks.notes.

Do not modify anything outside research/deep/15-inventory-products-india.md and research/deep/claims/15-inventory-products-india.jsonl. Reply with ONLY the JSON verdict.

TOPIC
Inventory and stock management as practised by Indian SMEs and as implemented in the software they use: capabilities, India-specific nuances, pain points.

Products: TallyPrime inventory, Marg ERP (pharma and FMCG distribution), BUSY, Vyapar, myBillBook, Zoho Inventory and Zoho Books inventory, Unicommerce, Vinculum, Ginesys, LOGIC ERP, GoFrugal, Swipe, RealBooks, ERPNext stock module, Odoo inventory, plus any other product with strong SME presence you find.

Where to look: official product documentation, help centres, feature and pricing pages, release notes; review sites and Play Store reviews; practitioner forums; official sources where a behaviour depends on a rule (cbic-gst.gov.in, gst.gov.in, ewaybillgst.gov.in, icai.org for AS 2 and Ind AS 2, incometax rules for stock valuation, drug and food regulators for batch and expiry, legal metrology for MRP). Earlier ledgers 01 (GST), 04 (accounting rules), 06 (competitors) and 08 (use cases) hold related facts; cite their claim ids where they apply and add only what is new.

Key questions
- Item master: units and alternate units with conversion, loose and pack units, item groups and categories, variants and matrix items, HSN and tax rate by item with date-effective changes, MRP and multiple price lists, batch, expiry and manufacturing date, serial numbers and IMEI, barcodes, minimum and reorder levels, standard cost.
- Locations: godowns and warehouses, bins and racks, branches, van stock, third-party and job-worker stock, consignment stock, goods in transit.
- Movements: purchase receipt, sales dispatch, sales and purchase returns, stock transfer between locations and between GST registrations, stock journal and adjustment, physical stock count, manufacturing and assembly, kits and bundles, job work out and in with challans and time limits, samples and free goods, schemes and free quantities (for example ten plus one), breakage and expiry returns, damaged and scrap stock.
- Valuation: methods each product supports (FIFO, weighted average, standard, last purchase and so on), what Indian accounting standards and tax rules allow, perpetual versus periodic handling, negative stock behaviour and its effect on valuation, back-dated entries and recalculation, landed cost and additional charges allocation, valuation by batch or serial.
- GST and compliance tie-ins: e-way bill for movements, delivery challans, stock transfers between registrations as taxable supplies, credit reversal on lost, destroyed, written-off and free-issue goods, HSN summary, job-work return ITC-04, composition dealers, stock statements for banks.
- Order and replenishment: sales and purchase orders, backorders and part fulfilment, reservation, reorder suggestions, purchase planning, multi-warehouse allocation.
- Sector specifics: pharmacy (batch and expiry, schedule drugs, substitutes, near-expiry returns to distributor), FMCG distribution (schemes, beats, van sales), retail (barcodes, sizes and colours, MRP changes on old stock), jewellery, electronics (serial and warranty), restaurants (recipes and wastage), manufacturing (bill of materials, work in progress, by-products and scrap).
- Stock reports users rely on: stock summary, ledger, ageing, movement analysis, reorder status, batch and expiry, negative stock, valuation, gross profit by item.
- Integrations and channels: marketplaces, e-commerce, POS, barcode and weighing hardware, mobile stock taking, APIs.
- Pricing and packaging of inventory features.
- Pain points: recurring complaints by product and workflow with quotes (stock mismatch, negative stock, slow recalculation, batch errors, unit conversion errors, multi-godown confusion, barcode issues, sync conflicts); what users praise.

Topic-specific tables (mandatory): (1) feature matrix of at least 80 capabilities across the products with a claim id per filled cell; (2) valuation method matrix by product, with what the standards and tax rules allow; (3) India-specific nuance list of at least 40 items: nuance, who needs it, which products handle it, evidence; (4) pain-point ledger of at least 50 items; (5) table-stakes list and differentiator opportunities.