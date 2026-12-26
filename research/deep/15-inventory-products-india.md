# 15 · Inventory and stock management for Indian SMEs
Evidence cut-off **26 December 2026** · India first · [Claim ledger](claims/15-inventory-products-india.jsonl)

## Summary

- **Keep separate balances for goods physically present, owned stock, financial stock and available-to-promise.** A bill and a receipt move different balances in Zoho Inventory. Odoo excludes consignee stock from valuation. ERPNext reservations block competing use. 15-096, 15-097, 15-116, 15-012
- **Record the actual pack conversion on every line.** TallyPrime illustrates both fixed packs and a voucher override. One ERPNext report describes 19 in a field expected to show 760 kg. 15-216, 15-217, 15-294
- **Decide the document route before dispatch.** A godown, another registration and a job worker entail different questions about ownership, supply and transport. 15-036, 15-227, 15-231, 15-232, 01-008, 01-048, 01-068, 01-112
- **Preserve the original stock and tax lineage on returns.** An expired drug can follow a fresh-supply or credit-note route with different destruction reversals. 15-141, 15-144, 15-146, 15-273, 15-274
- **Block expired sale while preserving a controlled return path.** A forum poster reports trouble on both purchase and sales returns. Swipe hides expired batches by default during billing. 15-288, 15-289, 15-260
- **Treat scheme quantity as commercial data.** A ten-plus-one deal alone cannot establish the GST treatment. Check consideration and supply classification. 15-062, 15-134, 15-135, 15-248
- **Separate picking rules from cost formulas.** FEFO can use removal dates while accounting needs its own policy. 15-115, 15-127, 15-129, 04-054
- **Make recalculation observable.** A queued repost and a lagging balance report are distinct complaints. Show the last reconciled event and pending range. 15-179, 15-291
- **Make multi-channel promises atomic.** Unicommerce describes simultaneous demand for the last unit. Ginesys documents bin reservations after order sync. 15-192, 15-075
- **Buyers should price the workflow.** Counts, serial tracking, bin limits and replenishment can sit in upgrade lists or add-ons. 15-077, 15-081, 15-101, 15-102

## Findings

### How to read the evidence

The new ledger contains **331 claims from 191 URLs**. The comparison covers **138 capabilities**, **58 operating nuances** and **107 pain or risk entries**. Of those entries, 53 come from forum posts, issues or a review. The remainder are support cases, documented constraints or case histories.

The IDs beginning with 15 refer to the companion JSONL. Earlier IDs point to existing ledgers in [claims](claims/), used as cross-references for previously researched rules, product plans and lender terms. A product name in the matrix identifies the source context. Quotes support the narrower statement in the ledger. Blank cells mean **UNVERIFIED**. Treat documentation as a published workflow, promotional pages as advertised scope and individual posts as reports about a particular experience. No installed build, subscription, regulatory filing or API credential was tested. International documentation establishes product behaviour only. The sample cannot establish Indian market share, complaint frequency or current defect status.

### What must survive from item setup through checkout?

|Decision|Evidence and operational implication|
|---|---|
|Which unit did the operator see?|ERPNext defines a box conversion and flags the precision problem with integral stock units. TallyPrime rounds beyond four places. Retain entered unit, base unit, conversion and both quantities. 15-001, 15-002, 15-005, 15-027|
|Can a packing mistake be edited away?|TallyPrime locks an assigned alternate unit. BUSY describes a voucher-use lock. Preserve old mappings and correct by version. 15-028, 15-166|
|Is this the same sellable variant?|LOGIC lists size, colour and design. Swipe tracks stock by variant. A Ginesys batch can operate without expiry. Keep variant, batch and serial independent. 15-069, 15-259, 15-265|
|What price applies?|TallyPrime levels distinguish dealer from retail prices, with quantity and date breaks. Group additions appear on the list. Store price selection separately from batch MRP and tax history. 15-022, 15-023, 15-024, 15-050, 15-117|
|What identifies a handset?|Vyapar accepts IMEI and suggests scanning, with warranty date in description. myBillBook advertises unit warranty history. Test retrieval by returned identifier. 15-052, 15-055, 15-221|
|How does the shop capture quantity?|LOGIC connects scales and prints prepacked labels. Marg mentions a weighing machine. Test variable weight alongside fixed packs. 15-072, 15-073, 15-064|

### Where are the goods and who may use them?

|Movement|Documented behaviour|Design decision|
|---|---|---|
|Supplier receipt|Separate accepted and rejected warehouses, then a return at original rate, then a debit note if already billed in the example. 15-018, 15-234, 15-235|Preserve quality state and receipt reference through credit settlement.|
|Customer dispatch|TallyPrime links standalone or ordered delivery to invoice via tracking number. ERPNext permits different quantities and a return delivery or credit path. 15-230, 15-020, 15-236|Keep fulfilment, billing, return and payment status per line.|
|Internal movement|TallyPrime uses stock journals. ERPNext can stage transit. Odoo generates a warehouse delivery and shop receipt. 15-036, 15-006, 15-243, 15-244|Reconcile dispatched, received, rejected and still travelling quantities.|
|Outside custody|TallyPrime tracks goods sent out and accepts third-party receipts. Odoo excludes consigned goods from consignee valuation. 15-227, 15-228, 15-116|Store owner independently of holder and address.|
|Count|Compare the TallyPrime physical voucher with ERPNext barcode counts and Zoho mobile submission. 15-229, 15-008, 15-209, 15-210|Freeze a count baseline and replay intervening movements before approval.|
|Assembly|ERPNext has untracked kit parents with child picking, and separate secondary manufacturing outputs from version 16. 15-017, 15-021, 15-202, 15-203|Distinguish selling a kit from consuming components into a finished SKU.|
|Scrap|TallyPrime distinguishes retained positive wastage from consumed negative wastage. Odoo records WIP costs at posting. 15-269, 15-187|Record whether a residual is saleable, held for disposal or already consumed.|

### How should stock promises, planning and reports reconcile?

- **Reorder** — TallyPrime separates minimum stock from minimum order. ERPNext can raise a material request below threshold and lets variants override inherited levels by warehouse. 15-119, 15-120, 15-239, 15-240
- **Projection** — ERPNext adds actual, planned, requested and ordered stock and subtracts reservations including production, subcontracting and production plans. Show the components beside the suggestion. 15-238
- **Fulfilment** — Vinculum splits and routes orders across warehouses. Zoho Inventory can raise a supplier order from a sales order for unavailable or committed quantities and permits warehouse or direct delivery. 15-080, 15-207, 15-208
- **Exception review** — Start from stock summary, drill to warehouse quantities and values, then review signed quantities, remaining shelf life, movement, ageing and reorder status. 15-225, 15-237, 15-088, 15-153, 15-033, 15-215, 15-057
- **Gross profit** — Compare TallyPrime item profitability to the invoice-line approach in ERPNext. Explain the difference between invoice rows and GL totals with a source-document bridge. 15-152, 15-200, 15-201
- **Borrowing base** — Parameterise due dates and excluded stock per facility. Use the Kotak example in 08-072 and 08-074, with the audit reconciliation context in 02-197. A stock value export alone cannot prove lender eligibility.

### How do GST and sector controls change the transaction?

Use the existing GST ledger for the operative thresholds and exceptions. Treat the product flows below as implementation examples.

|Checkpoint|Routing and source|
|---|---|
|Branch dispatch|Resolve registrations first, including registrations within one State. For business movements between distinct persons apply the supply and valuation tests even with no consideration. Compare TallyPrime's local receipt and dispatch with its different-GSTIN local and interstate examples. 01-008, 01-048, 01-049, 15-231, 15-232, 15-275, 15-276|
|Transport|Test Part A before movement under the general above-₹50,000 rule and its consignment-value definition. Include the interstate job-work override irrespective of value, State exceptions, Part B and separate challan validation. 01-110, 01-111, 01-112, 01-113, 01-285, 01-068|
|Job work|Link principal and worker movements. Track input and capital clocks separately, normally one and three years with exceptions and extensions. Classify ITC-04 returns from original worker, another worker and onward supplies at worker premises, including loss and waste. Use prior-year turnover to choose six-month periods above ₹5 crore or annual otherwise and test the following month's 25th subject to extensions. 04-228, 01-195, 04-280, 01-193, 01-194, 15-147, 15-148, 15-149|
|Loss, write-off, theft or gift|Start with 04-388, 01-217 and 01-154 for blocked credit and return mapping. Test the Schedule I supply exception before deciding on a free sample. For a paid promotional bundle evaluate composite or mixed supply and preserve the offer's credit basis. 15-134, 15-135, 15-248, 15-249|
|Composition and HSN|Use bill of supply and composition eligibility controls, then derive invoice disclosure and return summaries separately. Keep the B2B/B2C split and master selection. 01-015, 01-065, 01-029, 01-031, 06-072, 15-058, 15-151|

#### Pharmacy returns and destruction

|Reason or route|What to preserve|
|---|---|
|Before expiry|Flag short-dated goods, group supplier claims and retain the source lot when moving to a pooled warehouse. 15-046, 15-049, 15-067|
|Expired goods returned as fresh supply|A registered non-composition returner may invoice. A composition returner may issue a bill of supply and pay composition tax without recipient ITC. An unregistered returner can use a commercial document without tax. 15-141, 15-142, 15-143|
|Manufacturer destroys fresh-supply returns|Link reversal to credit actually availed on the return supply. 15-144, 15-274|
|Supplier credit note route|Preserve challan, credit note and returner's ITC evidence. Apply the current adjustment deadline in 01-070. A late commercial note cannot reduce tax under the cited passage. 15-273, 15-218, 15-219, 15-277, 15-145|
|Manufacturer destroys credit-note returns|Trace credit attributable to manufacture. Keep this calculation separate from return-supply ITC. 15-146, 15-273, 15-274|
|Dispensing|Marg advertises substitute search. Apply prescription and no-substitution checks before allowing fulfilment. GoFrugal's warning alone does not prove legal compliance. Retain the separate register and review Schedule X duplicate retention and storage. 15-122, 15-124, 15-140, 15-246, 15-247, 15-268, 15-272|
|Schedule updates|Pregabalin appears as H1 entry 51 in the amendment. The Gazette header reads 20 May 2026 and the commencement text uses “one eighty days”. Flag for the December schedule review. Precise effective day UNVERIFIED. 15-314, 15-315, 15-323|

#### Other operating patterns

|Sector|What to prototype|
|---|---|
|Food and restaurant|Store label date precision, role of best-before versus expiry, storage dependence and exemptions. Connect recipe quantities to kitchen-to-outlet transfers. 15-137, 15-138, 15-139, 15-270, 15-271, 15-278, 15-065, 15-066|
|FMCG|Allocate to a van, associate the beat and collection, compute paid and scheme quantities by master or batch, then return unsold stock. 15-123, 15-242, 15-062, 15-063|
|Apparel and fashion jewellery|Track the chosen size or colour and batch MRP. LOGIC's fashion jewellery listing supports item imports and barcodes. Precious-metal costing remains UNVERIFIED. 15-069, 15-070, 15-071|
|Manufacturing|Test secondary outputs and WIP against scrap over-allocation and fractional partial disassembly. A work order must reconcile converted quantities to the pick and issue. 15-187, 15-188, 15-202, 15-203, 15-173, 15-294, 15-295|

### What can an API client safely automate?

|Zoho Inventory interface|Contract evidence|Proposed client rule|
|---|---|---|
|Stock adjustment|Use `quantity_adjusted` only for `adjustment_type` quantity. `serial_numbers` is an array for serial-tracked lines. Positive adjustments can return `external_batch_number` and `manufacturer_date`. 15-106, 15-107, 15-108|Reject fields that belong to a different action or tracking mode.|
|Batch master|Required `batch_number`, plus `manufacturer_batch_number`, `manufactured_date`, `expiry_date`. Batch Price gates `sales_rate` and `label_rate`. 15-319, 15-320|Map the two manufacturing date spellings explicitly.|
|Requests|100/minute/organisation. Daily Free 1,000, Standard 2,000, Professional 5,000, Premium and Enterprise 10,000. Concurrent Free 5 and paid 10 soft. 15-104, 15-109, 15-211|Use separate counters and a durable queue.|
|Failures|HTTP 429 for plan exhaustion, code 45 example at 1,000, minute example 44 and simultaneous-call example 1070. 15-105, 15-212, 15-213, 15-214|Log the body as well as HTTP status. Recheck idempotency before retry.|
|Marketplace reconciliation|Compare order and sync times. Separate SKU mapping from disabled channels and decimal quantities. 15-098, 15-099, 15-193, 15-194, 15-196|Expose the last acknowledged quantity and timestamp by listing. Never round a fractional pack silently.|

### Pricing and packaging observed in December 2026

Amounts are displayed offers. No assumptions about tax, renewals, discount duration or seat counts beyond the cited terms.

|Offer|Inventory implications|Evidence|
|---|---|---|
|Zoho Inventory Standard|₹999 per organisation/month billed annually, 500 orders/month, 3 users, 2 locations|15-100|
|Premium|₹2,299 on that basis, 3,000 orders/month, 5 users, 4 locations and 500 bins/location. Upgrade list over Standard includes conversion, counting, barcodes, margin, serials and batches.|15-101, 15-102|
|Plus|₹4,999 on that basis, 7,500 orders/month, 10 users, 6 locations, 500 bins/location|15-103|
|Zoho Books India|Professional explicitly offers inventory and purchasing at ₹1,499 per organisation/month billed annually. Advanced list adds warehouses, composite items, tracking, replenishment, channels and up to two Shopify stores. See existing Elite price separately.|15-092, 15-093, 06-010|
|Ginesys|Monthly pre-tax starts on annual commitment. ERP ₹14,000 for two users, POS with ERP ₹21,000 for two counters and two users, standalone Cloud POS ₹16,000 for four counters, OMS ₹5,000. Budget implementation and integrations separately.|15-317, 15-318|
|Vyapar|Free mobile includes stock summary. Retail Pro shows ₹8,999/year with three-year offer, transfer, GS1 library and barcode generation. Check offer conflict below.|15-224, 15-225, 06-354|
|myBillBook|Inventory list includes barcode scanning. Upgrade over Plus lists label printer and unlimited godowns. Reuse existing prices.|15-222, 15-223, 06-127, 06-128, 06-361|
|Swipe|Free/Pro/Jet grid puts barcodes on Pro and Jet and tracked batch, expiry, serial and IMEI on Jet. Multiple warehouses and manufacture use custom terms.|15-081, 15-083|
|BUSY|Compare established licences with multi-unit, batch and production reporting or MRP/parameter lists. Confirm SKU entitlements before purchase.|06-030, 06-031, 06-032, 06-249, 15-226, 15-267|
|Additional comparator|ProfitBooks warehouse allowances by tier are already recorded.|06-046, 06-048, 06-049|

### Announced for 2027

|Effective date|Change|Design consequence|
|---|---|---|
|1 July 2027|E-commerce entities offering imported goods must support a searchable and sortable country-of-origin filter on the product listing. 15-305|Publish structured origin and test search and sort in the channel response.|
|1 July 2027|Food labelling amendment for non-retail containers. Identify non-retail status and carry food name, FSSAI logo and licence, conditional dates and storage, lot/batch/code, maker or packer details and imported origin. Cover every food type and handle the inner-label exception. 15-306 through 15-310, 15-322|Store packaging hierarchy and inspect the evidence available on each layer.|
|1 July 2027|Trace accompanying ingredient, veg/non-veg and net quantity information when absent on label. For transport units that cannot bear a label allow traceable accompanying documents or appropriate alternatives including electronic exchange. 15-306, 15-311, 15-321|Version dispatch documents and retain their association to food lots.|

## Topic-specific tables

### 1. Feature matrix

Each populated product cell gives direct evidence for the named capability or control, including restrictions. For example, a scheme entry proves a quantity workflow only. The matrices do not score feature parity. Empty cells are UNVERIFIED. See the ledger for edition, source context and conditions.

#### Master

| Capability | TallyPrime | Marg ERP | BUSY | Vyapar | myBillBook | Zoho Inventory | Zoho Books | Unicommerce | Vinculum | Ginesys | LOGIC ERP | GoFrugal | Swipe | RealBooks | ERPNext | Odoo |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Parallel units | 15-026 |  | 15-166 | 15-205 |  | 15-102 |  |  |  |  |  |  |  |  | 15-001 |  |
| Pack conversion factor | 15-216 |  |  | 15-205 |  |  |  |  |  |  |  |  |  |  | 15-002 |  |
| Variable pack per voucher | 15-217 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Alternate-unit edit restriction | 15-028 |  | 15-166 |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Decimal precision control or ceiling | 15-027 |  | 15-167 |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Strip and tablet sale |  | 15-122 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Groups and categories | 15-035 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Size or colour attributes |  |  | 15-267 |  |  |  |  |  |  |  | 15-069 |  | 15-259 |  |  |  |
| Separate variant balance |  |  |  |  |  |  |  |  |  |  |  |  | 15-259 |  |  |  |
| Item tax or HSN fields |  |  |  |  | 15-058 |  |  |  |  |  |  |  |  | 15-151 |  |  |
| Cess rate |  |  |  |  |  |  |  |  |  |  |  |  |  | 15-151 |  |  |
| Effective GST history | 15-117 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Tax-inclusive MRP setup | 15-118 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| MRP stock tracking |  |  | 15-267 | 15-050 |  |  |  | 15-078 |  |  | 15-070 |  |  |  |  |  |
| Multiple selling price levels | 15-022 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Date and quantity breaks | 15-023 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| New group members on price list | 15-024 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Batch-dependent label and sale rates |  |  |  |  |  | 15-320 |  |  |  |  |  |  |  |  |  |  |
| Batch tracking | 15-037 | 15-063 | 15-226 | 15-050 | 15-056 | 15-102 | 15-093 | 15-078 |  | 15-265 | 15-070 |  | 15-260 |  | 15-015 |  |
| Manufacture and expiry dates | 15-037 |  | 15-226 |  |  | 15-319 |  | 15-078 |  |  |  |  |  |  |  |  |
| Manufacturer or vendor batch reference |  |  |  |  |  | 15-108 15-319 |  | 15-078 |  |  |  |  |  |  |  |  |
| Serial tracking |  |  | 15-267 | 15-052 | 15-221 | 15-106 | 15-093 |  |  | 15-265 |  |  | 15-081 |  | 15-014 | 15-113 |
| IMEI capture or tracking |  |  |  | 15-052 | 15-221 |  |  |  |  |  |  |  | 15-081 |  |  |  |
| Unit warranty history |  |  |  |  | 15-221 |  |  |  |  |  |  |  |  |  |  |  |
| Serial scan |  |  |  | 15-055 |  | 15-210 |  |  |  |  |  |  |  |  |  |  |
| Item import from spreadsheet |  |  |  |  |  |  |  |  |  |  | 15-071 |  |  |  |  |  |
| Barcode generation or printing |  |  |  | 15-224 | 15-059 | 15-102 |  |  |  | 15-076 | 15-071 |  |  |  |  |  |
| Barcode scanning |  |  |  | 15-055 | 15-222 |  |  |  |  |  |  |  |  |  | 15-008 |  |
| Scale connection |  | 15-064 |  |  |  |  |  |  |  |  | 15-072 |  |  |  |  |  |
| Prepacked label integration |  |  |  |  |  |  |  |  |  |  | 15-073 |  |  |  |  |  |
| GS1 library |  |  |  | 15-224 |  |  |  |  |  |  |  |  |  |  |  |  |

#### Multiple locations

| Capability | TallyPrime | Marg ERP | BUSY | Vyapar | myBillBook | Zoho Inventory | Zoho Books | Unicommerce | Vinculum | Ginesys | LOGIC ERP | GoFrugal | Swipe | RealBooks | ERPNext | Odoo |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Nested godowns | 15-034 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Rack identification |  | 15-045 15-122 |  | 15-051 |  |  |  |  |  |  |  |  |  |  |  |  |
| Stock by godown or warehouse | 15-034 |  | 15-267 |  | 15-060 |  |  |  |  |  |  |  | 15-082 |  | 15-237 |  |
| Bin tracking or integration |  |  |  |  |  | 15-101 | 15-093 |  |  | 15-074 |  |  |  |  |  |  |
| Van stock billing |  |  |  |  |  |  |  |  |  |  |  | 15-123 |  |  |  |  |
| Consignment handling | 15-227 |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 15-116 |
| Third-party inward custody | 15-228 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Rejected stock segregation |  |  |  |  |  |  |  | 15-264 |  |  |  |  |  |  | 15-018 |  |
| Godown transfer | 15-036 |  |  | 15-224 | 15-060 |  |  |  |  |  |  | 15-067 | 15-084 |  | 15-006 | 15-243 |
| Two-step warehouse transit |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 15-006 | 15-244 |
| Matched dispatch and receipt |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 15-243 |
| Branch inward receipt | 15-231 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Local outward note | 15-276 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Registration-sensitive tax | 15-232 15-275 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

#### Movement and control

| Capability | TallyPrime | Marg ERP | BUSY | Vyapar | myBillBook | Zoho Inventory | Zoho Books | Unicommerce | Vinculum | Ginesys | LOGIC ERP | GoFrugal | Swipe | RealBooks | ERPNext | Odoo |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Purchase receipt with rejects |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 15-018 |  |
| Delivery linked to sales order | 15-230 |  |  |  |  |  |  |  |  |  |  |  |  |  | 15-020 |  |
| Delivery to invoice tracking number | 15-230 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Independent delivery note | 15-230 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Sales return handling | 15-230 |  |  |  |  |  |  |  | 15-262 |  |  |  |  |  | 15-236 |  |
| Purchase or supplier return |  | 15-049 15-046 |  |  |  |  |  |  |  |  |  |  |  |  | 15-234 |  |
| Return at receipt rate |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 15-234 |  |
| Purchase debit note |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 15-235 |  |
| Trace returns to batch | 15-038 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Return quality inspection |  |  |  |  |  |  |  | 15-264 | 15-262 |  |  |  |  |  |  |  |
| Stock journal transfer | 15-036 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Physical count adjustment | 15-229 |  |  |  |  |  |  |  |  |  |  |  | 15-257 |  | 15-008 |  |
| Barcode or serial count |  |  |  |  |  | 15-210 |  |  |  |  |  |  |  |  | 15-008 |  |
| Mobile count |  |  |  |  |  | 15-209 |  |  |  |  |  |  |  |  |  |  |
| Damage or expiry adjustments |  | 15-048 |  | 15-054 |  |  |  |  |  |  |  |  | 15-257 |  |  |  |
| Expiry alert or warning |  |  |  |  | 15-061 |  |  |  |  |  |  |  | 15-260 |  |  |  |
| Expired batch suppression |  |  |  |  |  |  |  | 15-079 |  |  |  |  | 15-260 |  |  |  |
| Expiry-oriented picking |  |  |  |  |  |  |  | 15-079 |  |  |  |  |  |  | 15-015 | 15-115 |
| Free quantity setup |  | 15-062 | 15-168 |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Batch scheme |  | 15-063 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Breakage supplier identification |  | 15-049 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Expired goods to scrap |  | 15-048 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| E-way bill from invoice |  |  |  |  |  |  |  |  |  |  |  |  | 15-082 |  |  |  |
| Barcode save restriction |  |  | 15-161 |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Negative billing or stock guard |  |  |  |  |  |  |  |  |  | 15-076 |  |  |  |  | 15-014 |  |
| Negative stock close guard |  |  |  |  |  |  | 15-091 |  |  |  |  |  |  |  |  |  |

#### Planning and production

| Capability | TallyPrime | Marg ERP | BUSY | Vyapar | myBillBook | Zoho Inventory | Zoho Books | Unicommerce | Vinculum | Ginesys | LOGIC ERP | GoFrugal | Swipe | RealBooks | ERPNext | Odoo |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Minimum or reorder threshold | 15-119 |  | 15-267 | 15-051 | 15-057 |  |  |  |  |  |  |  | 15-258 |  | 15-239 |  |
| Low stock list | 15-120 |  |  |  | 15-057 |  |  |  |  |  |  |  | 15-258 |  |  |  |
| Minimum purchase quantity | 15-119 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Sales or margin in reorder |  | 15-047 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Warehouse reorder |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 15-240 | 15-243 |
| Variant threshold inheritance |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 15-240 |  |
| Automatic material request |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 15-239 |  |
| Outlet indent consolidation |  |  |  |  |  |  |  |  |  |  |  | 15-068 |  |  |  |  |
| Purchase and sales orders |  |  |  |  |  | 15-207 |  |  |  |  |  |  |  | 15-086 |  |  |
| Partial fulfilment |  |  |  |  |  |  |  |  | 15-080 |  |  |  |  |  | 15-020 |  |
| Automatic warehouse choice |  |  |  |  |  |  |  |  | 15-080 |  |  |  |  |  |  |  |
| Split warehouses |  |  |  |  |  |  |  |  | 15-080 |  |  |  |  |  |  |  |
| Backorder purchase |  |  |  |  |  | 15-207 |  |  |  |  |  |  |  |  |  |  |
| Direct supplier shipment |  |  |  |  |  | 15-208 |  |  |  |  |  |  |  |  |  |  |
| Stock reservation |  |  |  |  |  |  |  |  |  | 15-075 |  |  |  |  | 15-012 |  |
| Sales order auto-reservation |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 15-013 |  |
| Bin reservation |  |  |  |  |  |  |  |  |  | 15-075 |  |  |  |  |  |  |
| Projected quantity |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 15-238 |  |
| Beat mapping |  |  |  |  |  |  |  |  |  |  |  | 15-242 |  |  |  |  |
| Manufacturing BOM | 15-121 |  | 15-226 |  |  |  |  |  |  |  |  |  |  |  | 15-202 |  |
| Multiple BOM selection | 15-121 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Kit or composite item |  |  |  |  |  | 15-095 | 15-093 |  |  |  |  |  |  |  | 15-017 |  |
| Child pick list |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 15-021 |  |
| Raw material conversion | 15-269 |  |  |  |  |  |  |  |  |  |  |  | 15-083 |  |  |  |
| By-product tracking |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 15-202 |  |
| Split output cost |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 15-203 |  |
| WIP accounting |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 15-187 |
| Overhead account for WIP |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 15-188 |
| Wastage quantity sign | 15-269 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Recipe quantity control |  |  |  |  |  |  |  |  |  |  |  | 15-066 |  |  |  |  |
| Central kitchen transfer |  |  |  |  |  |  |  |  |  |  |  | 15-065 |  |  |  |  |
| Principal job work | 15-040 15-227 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Worker inward and outward | 15-233 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Incomplete job pre-close | 15-039 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |

#### Cost and reporting

| Capability | TallyPrime | Marg ERP | BUSY | Vyapar | myBillBook | Zoho Inventory | Zoho Books | Unicommerce | Vinculum | Ginesys | LOGIC ERP | GoFrugal | Swipe | RealBooks | ERPNext | Odoo |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Costing options | 15-029 | 15-150 | 15-041 | 15-053 |  | 15-094 | 15-089 |  |  |  | 15-316 |  |  |  | 15-003 | 15-110 |
| Cost method lock |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 15-004 |  |
| Per-item valuation method | 15-031 |  |  |  |  | 15-095 | 15-089 |  |  |  |  |  |  |  |  |  |
| Closing method comparison | 15-032 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Moving average recalculation |  |  |  |  |  | 15-266 |  |  |  |  |  |  |  |  |  |  |
| Lot or batch value or cost | 15-037 |  |  |  |  |  |  | 15-078 |  |  |  |  |  |  |  | 15-113 |
| Serial cost |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 15-010 | 15-113 |
| Landed cost |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 15-016 |  |
| Extra costs by basic amount |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 15-007 |  |
| Negative correction posting |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 15-204 |  |
| Backdated valuation update |  |  |  |  |  |  |  |  |  |  |  |  |  | 15-087 | 15-011 |  |
| Periodic and perpetual choice |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 15-114 |
| Warehouse GL posting |  |  |  |  |  |  |  |  |  |  |  |  |  |  | 15-009 |  |
| Separate physical and financial balances |  |  |  |  |  | 15-096 15-097 |  |  |  |  |  |  |  |  |  |  |
| Stock summary | 15-154 |  |  | 15-225 |  |  |  |  |  |  |  |  |  |  |  |  |
| Item movement history |  |  |  |  |  |  |  |  |  |  |  |  | 15-261 |  | 15-237 |  |
| Ageing | 15-215 |  |  |  |  |  |  |  |  |  |  |  |  | 15-085 |  |  |
| Movement analysis | 15-033 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Expiry range | 15-153 |  |  |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Negative balance visibility | 15-154 |  |  |  |  |  |  |  |  |  |  |  |  | 15-088 |  |  |
| Gross profit | 15-152 |  |  |  |  |  |  |  |  |  |  |  |  |  | 15-200 |  |
| Production variance |  |  | 15-226 |  |  |  |  |  |  |  |  |  |  |  |  |  |
| Slow movers |  |  |  |  |  |  |  |  |  |  | 15-070 |  |  |  |  |  |

#### Integration

| Capability | TallyPrime | Marg ERP | BUSY | Vyapar | myBillBook | Zoho Inventory | Zoho Books | Unicommerce | Vinculum | Ginesys | LOGIC ERP | GoFrugal | Swipe | RealBooks | ERPNext | Odoo |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Channel stock or order handling |  |  |  |  |  | 15-098 | 15-093 | 15-192 | 15-262 | 15-075 |  |  |  |  |  |  |
| Inventory sync comparison |  |  |  |  |  |  |  | 15-193 |  |  |  |  |  |  |  |  |
| Sync auto-disable |  |  |  |  |  |  |  | 15-194 |  |  |  |  |  |  |  |  |
| Failed order repair |  |  |  |  |  |  |  | 15-197 |  |  |  |  |  |  |  |  |
| ERP master sync |  |  |  |  |  |  |  |  | 15-263 |  |  |  |  |  |  |  |
| Quantity adjustment field |  |  |  |  |  | 15-107 |  |  |  |  |  |  |  |  |  |  |
| Batch creation fields |  |  |  |  |  | 15-319 |  |  |  |  |  |  |  |  |  |  |
| Serial adjustment API |  |  |  |  |  | 15-106 |  |  |  |  |  |  |  |  |  |  |
| API minute limit |  |  |  |  |  | 15-104 |  |  |  |  |  |  |  |  |  |  |
| API concurrency control |  |  |  |  |  | 15-211 |  |  |  |  |  |  |  |  |  |  |

### 2. Valuation method matrix

|Product or policy|Methods verified|Boundary and evidence|
|---|---|---|
|TallyPrime|Zero, average (default), FIFO, FIFO perpetual, last purchase, LIFO annual and perpetual, standard, monthly average|Item-level selection and closing comparison. 15-029, 15-030, 15-031, 15-032|
|Marg ERP|Average rate or last rate|Report basis only. Last purchase equivalence UNVERIFIED. 15-150|
|BUSY|FIFO, LIFO, last purchase, last quantity in, last sale, self evaluation, weighted average, average price by quantity in or invoice|Closing report options. 15-041, 15-042|
|Vyapar|FIFO|Advertised item cost and margin. 15-053|
|myBillBook|UNVERIFIED|Reviewed stock and reorder documentation. 15-056, 15-057|
|Zoho Inventory|FIFO or WAC|Moving average changes with differently priced additions and affects later sales. 15-094, 15-095, 15-266|
|Zoho Books|FIFO or WAC in preferences|FIFO-specific FAQ has narrower wording. 15-089, 15-090|
|Unicommerce|Financial formula UNVERIFIED|Batch cost plus FIFO/FEFO enforcement does not establish GL valuation. 15-078, 15-079|
|Vinculum|UNVERIFIED|Reviewed allocation and ERP sync. 15-080, 15-263|
|Ginesys|UNVERIFIED|Reviewed batch, bin and POS material. 15-074, 15-076, 15-265|
|LOGIC ERP|FIFO, LIFO, weighted average, moving weightage average, standard|Actual appears under movement. 15-316|
|GoFrugal|UNVERIFIED|Reviewed pharmacy, restaurant and distribution features. 15-065, 15-067, 15-242|
|Swipe|UNVERIFIED|Reviewed item history and controls. 15-257, 15-261|
|RealBooks|UNVERIFIED|Ageing, valuation and backdated update documented. 15-085, 15-087|
|ERPNext|FIFO default, moving average, LIFO, standard cost|Method lock, serial actual cost example, proportional basic-amount allocation and automatic backdated repost. 15-003, 15-004, 15-010, 15-007, 15-011|
|Odoo|Standard price, FIFO, AVCO|Manual standard cost, periodic or perpetual, lot and serial display constrained to FIFO or AVCO. 15-110 through 15-114|
|AS 2|Lower of cost and NRV. FIFO or weighted average outside specific identification.|Standard and retail techniques require approximation to actual cost. Consider normal capacity, conversion, abnormal waste and selling costs. 04-052, 04-053, 04-054, 04-231, 04-232, 04-305, 15-125|
|Ind AS 2|Lower of cost and NRV. Specific identification for non-interchangeable or segregated projects, otherwise FIFO or weighted average.|Common formula for similar nature and use. Standard and retail techniques subject to approximation. 04-086, 04-088, 15-126 through 15-129|
|Income tax|Business income under section 277 uses lower of actual cost or NRV per notified standards. Department guide lists specific identification, FIFO and weighted average.|Include relevant taxes, duties, cess and fees incurred to bring goods to location and condition. Keep a tax bridge and standard-cost approximation details. Check savings and applicability. 15-130 through 15-133, 15-220, 15-250|

**Design implication.** Keep last sale, last purchase, zero and LIFO as analytical or migration bases until a permitted reporting basis is documented. Preserve the costing method, version and evidence on every valuation run. For negative issues show the provisional cost and subsequent receipt correction. Investigate a small remaining quantity with residual value before publishing gross margin. 15-041, 15-198, 15-199, 15-204, 15-174, 15-175

### 3. India-specific operating nuances

The audience column is a proposed user group. Product examples cover the stated operational step only. A rule-only entry leaves vendor execution UNVERIFIED.

| # | Nuance | Who needs it | Product examples | Evidence |
| --- | --- | --- | --- | --- |
| 1 | Strip versus tablet | Chemist | Marg ERP | 15-122 |
| 2 | Salt and rack search with dispensing guard | Pharmacist | Marg ERP | 15-122 15-247 |
| 3 | Schedule warnings at billing | Pharmacy counter | GoFrugal | 15-124 15-246 |
| 4 | Prescriber and patient register at supply | Pharmacy compliance | UNVERIFIED | 15-140 |
| 5 | Schedule X copy retention | Pharmacy records | UNVERIFIED | 15-272 |
| 6 | Restricted Schedule X storage | Store keeper | UNVERIFIED | 15-268 |
| 7 | H1 master change for Pregabalin | Drug master administrator | UNVERIFIED | 15-314 15-315 |
| 8 | Near-expiry supplier return | Stockist | Marg ERP | 15-046 |
| 9 | Pool short-dated stock across outlets | Chain pharmacy | GoFrugal | 15-067 |
| 10 | Bulk breakage and purchase return claims | Distributor | Marg ERP | 15-049 |
| 11 | Expired goods into scrap store | Pharmacy warehouse | Marg ERP | 15-048 |
| 12 | Regular dealer fresh return invoice | Wholesaler | UNVERIFIED | 15-141 |
| 13 | Composition return bill and ITC treatment | Small chemist | UNVERIFIED | 15-142 |
| 14 | Commercial document for unregistered returner | Supplier desk | UNVERIFIED | 15-143 |
| 15 | Credit note route with challan | Manufacturer | UNVERIFIED | 15-218 15-219 |
| 16 | Destruction reversal tied to return route | Drug manufacturer | UNVERIFIED | 15-144 15-146 15-274 |
| 17 | Batch-specific free scheme | FMCG distributor | Marg ERP | 15-063 |
| 18 | Ten plus one paid and bonus quantities | Stockist | Marg ERP | 15-062 |
| 19 | Voucher free-quantity switch | Billing operator | BUSY | 15-168 |
| 20 | Paid bundle classification | GST reviewer | UNVERIFIED | 15-134 15-135 |
| 21 | Schedule I gift or sample exception | Promotions accountant | UNVERIFIED | 15-248 |
| 22 | Van as mobile stock | Route salesperson | GoFrugal | 15-123 |
| 23 | Beat-level collections | Distributor supervisor | GoFrugal | 15-242 |
| 24 | Outlet indents to common purchase order | Chain buyer | GoFrugal | 15-068 |
| 25 | Dealer versus retailer breaks | Wholesaler | TallyPrime | 15-022 15-023 |
| 26 | Batch MRP and manufacture date | Packaged goods | Unicommerce | 15-078 |
| 27 | Original MRP visibility on qualifying old packs | Manufacturer or importer | UNVERIFIED | 15-136 |
| 28 | Tax-inclusive MRP history | GST operator | TallyPrime | 15-118 |
| 29 | Item rate changes by effective date | Tax master owner | TallyPrime | 15-117 |
| 30 | HSN with cess fields | Taxable goods trader | RealBooks | 15-151 |
| 31 | Godown to shop transfer | Retailer | Swipe, myBillBook | 15-084 15-060 |
| 32 | Local same-registration receipt | Branch accountant | TallyPrime | 15-231 |
| 33 | Local outward delivery note | Dispatch clerk | TallyPrime | 15-276 |
| 34 | Different registrations in one State | Branch controller | TallyPrime | 15-232 |
| 35 | Interstate integrated tax | Multi-State trader | TallyPrime | 15-275 |
| 36 | Invoice to e-way bill | Distributor | Swipe | 15-082 |
| 37 | Principal sends inputs and receives outputs | Contract manufacturer | TallyPrime | 15-040 |
| 38 | Material in and out on worker side | Job worker | TallyPrime | 15-233 |
| 39 | Incomplete job closure | Principal | TallyPrime | 15-039 |
| 40 | ITC-04 same-worker receipt and waste | Principal | UNVERIFIED | 15-147 |
| 41 | ITC-04 another worker returns | Principal | UNVERIFIED | 15-148 |
| 42 | ITC-04 supply from worker premises | Principal | UNVERIFIED | 15-149 |
| 43 | Garment size and colour classification | Apparel buyer | LOGIC ERP, BUSY | 15-069 15-267 |
| 44 | Fashion jewellery master import and labels | Fashion jewellery retailer | LOGIC ERP | 15-071 |
| 45 | Weighed goods with prepacked barcodes | Grocery counter | LOGIC ERP | 15-073 |
| 46 | IMEI with warranty history | Electronics service desk | myBillBook | 15-221 |
| 47 | Central kitchen outlet requirements | Restaurant group | GoFrugal | 15-065 |
| 48 | Storage conditions controlling expiry | Food packer | UNVERIFIED | 15-270 |
| 49 | Short-life date precision | Food distributor | UNVERIFIED | 15-139 15-278 |
| 50 | Fresh produce expiry exception | Greengrocer | UNVERIFIED | 15-271 |
| 51 | Batch or lot label | Food processor | UNVERIFIED | 15-137 |
| 52 | Wastage remaining in godown | Fabric processor | TallyPrime | 15-269 |
| 53 | Stock statement exclusions by facility | Working capital borrower | UNVERIFIED | 08-074 |
| 54 | Job-work clock and exceptional assets | Principal | UNVERIFIED | 01-195 04-280 |
| 55 | State-specific movement exemption | West Bengal dispatcher | UNVERIFIED | 01-285 |
| 56 | HSN split for outward supplies | Return preparer | UNVERIFIED | 01-031 06-072 |
| 57 | Imported origin filter from July 2027 | Online importer | UNVERIFIED | 15-305 |
| 58 | Mixed non-retail packs from July 2027 | Food logistics | UNVERIFIED | 15-306 15-309 |

### 4. Pain-point ledger

A row is a distinct test case or report, not a count of affected firms. The quote ID links to its exact 15–60 word passage in the companion ledger. Forum, issue and review rows record reports without asserting a reproducible bug. Support rows are vendor troubleshooting scenarios. Constraint rows are risks inferred from documented controls. Prior workflow rows describe the problem in a vendor case study before or around adoption and must not be attributed to that vendor as a defect.

|Repeated theme|Independent evidence within this sample|Test to run|
|---|---|---|
|Quantity and value disagree|BUSY 15-042, ERPNext 15-174 and 15-175, Odoo 15-184|Reconcile each movement, warehouse and layer before aggregating.|
|Backdating and lag|ERPNext 15-179, 15-279, 15-290, 15-291|Display the oldest unfinished event, impacted reports and safe retry status.|
|Pack conversion changes a transaction|BUSY 15-162, ERPNext 15-281 and 15-294, Odoo 15-299|Compare checkout, picking and work order base quantities.|
|A scan changes quantity or price|ERPNext 15-177 and 15-183, Odoo 15-298|Replay a first scan, repeated scan and terminal Enter separately.|
|Location ambiguity|TallyPrime 15-154, BUSY 15-156, Odoo 15-303 and 15-304|Show source and destination on every confirmation.|
|Special movements collide with ordinary checks|ERPNext 15-288 and 15-289, India Compliance 15-297|Validate return direction and transfer value independently.|
|Channel stock diverges|Zoho Inventory 15-098 and 15-099, Unicommerce 15-189 through 15-192|Simulate one remaining unit, concurrent orders and a stalled connector.|

| # | Product or source | Signal | Workflow | Finding and first-person or issue excerpt where available | Quote ID |
| --- | --- | --- | --- | --- | --- |
| 1 | BUSY | Constraint | Barcode prevents save | In the disallow mode for adjustment without stock, saving requires parameter details and barcode adjustment. | [15-161](claims/15-inventory-products-india.jsonl#L161) |
| 2 | BUSY | Constraint | Used unit locked | Voucher use prevents changing the alternate unit. | [15-166](claims/15-inventory-products-india.jsonl#L166) |
| 3 | ERPNext | Constraint | Changing method after posting | The valuation method locks after stock transactions. | [15-004](claims/15-inventory-products-india.jsonl#L4) |
| 4 | ERPNext | Constraint | Rounding across units | Whole-number stock units can make conversion factors inaccurate. | [15-005](claims/15-inventory-products-india.jsonl#L5) |
| 5 | ERPNext | Constraint | Tracked stock override fails | From version 15 the negative-stock switch excludes serial and batch items. | [15-014](claims/15-inventory-products-india.jsonl#L14) |
| 6 | ERPNext | Constraint | Damage treated as available | Segregating rejects keeps damage out of usable stock. | [15-019](claims/15-inventory-products-india.jsonl#L19) |
| 7 | ERPNext | Constraint | Late price difference | Old or estimated outbound rates can leave a value gap when receipt rates differ. | [15-198](claims/15-inventory-products-india.jsonl#L198) |
| 8 | ERPNext | Constraint | Zero cost intake | A zero-rate receipt or reconciliation depresses average cost. | [15-199](claims/15-inventory-products-india.jsonl#L199) |
| 9 | ERPNext | Constraint | Profit source mismatch | The report uses invoice items while profit and loss uses the GL. | [15-201](claims/15-inventory-products-india.jsonl#L201) |
| 10 | Ginesys | Constraint | Checkout below zero | POS supports label printing and ERP control of billing into negative stock. | [15-076](claims/15-inventory-products-india.jsonl#L76) |
| 11 | Marg ERP | Constraint | Supplier return window | The workflow calls for returning near-expiry goods to the supplier before expiry. | [15-046](claims/15-inventory-products-india.jsonl#L46) |
| 12 | Marg ERP | Constraint | Expired stock still on hand | Self breakage and waste can move expired stock to a scrap store. | [15-048](claims/15-inventory-products-india.jsonl#L48) |
| 13 | Odoo | Constraint | Lot cost not displayed | Displaying cost here requires FIFO or AVCO. | [15-112](claims/15-inventory-products-india.jsonl#L112) |
| 14 | Odoo | Constraint | Stale WIP | WIP entries reflect consumption at posting rather than automatically following manufacturing progress. | [15-187](claims/15-inventory-products-india.jsonl#L187) |
| 15 | RealBooks | Constraint | Revalue late journals | The Inventory DayBook can update valuation for backdated stock journals created today. | [15-087](claims/15-inventory-products-india.jsonl#L87) |
| 16 | Swipe | Constraint | Short free history | Per-item movement history includes manual changes with only recent entries on free. | [15-261](claims/15-inventory-products-india.jsonl#L261) |
| 17 | TallyPrime | Constraint | Rounding beyond unit precision | Unit precision is capped at four decimal places with automatic rounding beyond that. | [15-027](claims/15-inventory-products-india.jsonl#L27) |
| 18 | TallyPrime | Constraint | Wrong alternate unit locked in | An assigned alternate unit cannot be altered. | [15-028](claims/15-inventory-products-india.jsonl#L28) |
| 19 | TallyPrime | Constraint | Master versus actual pack | The example overrides a master box of 10 as 5 in a voucher. | [15-217](claims/15-inventory-products-india.jsonl#L217) |
| 20 | Vyapar | Constraint | Manual serial errors | The guide warns of manual serial errors and suggests scanning and recording warranty date in description. | [15-055](claims/15-inventory-products-india.jsonl#L55) |
| 21 | Zoho Inventory | Constraint | Request quota | Exceeding plan requests returns HTTP 429. | [15-105](claims/15-inventory-products-india.jsonl#L105) |
| 22 | Zoho Inventory | Constraint | Mobile dependency | The stock counts guide specifies mobile-only counting. | [15-209](claims/15-inventory-products-india.jsonl#L209) |
| 23 | Zoho Inventory | Constraint | Concurrent requests | The concurrent limit example pairs HTTP 429 with code 1070. | [15-212](claims/15-inventory-products-india.jsonl#L212) |
| 24 | ERPNext | Forum | Zero quantity residual | A user saw zero quantity and negative value after reconciliation. <br>“In the Stock Balance Report, I am getting an item with 0 Balance Qty and negative Balance Value after I did a Stock Reconciliation.” | [15-174](claims/15-inventory-products-india.jsonl#L174) |
| 25 | ERPNext | Forum | Residuals of both signs | A poster saw nonzero values of either sign with zero balance quantities. <br>“The Stock Balance report shows 0 for some items’ Balance Qty but nonzero Balance Value both over and sub zero.” | [15-175](claims/15-inventory-products-india.jsonl#L175) |
| 26 | ERPNext | Forum | Mixed batch formats | A user says automatic quantity retrieval fails when batch-only and bundle entries coexist. <br>“Stock Reconciliation shows incorrect “auto-fetching of existing quantity” when the item has Batch number and has transactions both with Batch number only and Serial and Batch Bundle.” | [15-176](claims/15-inventory-products-india.jsonl#L176) |
| 27 | ERPNext | Forum | First scan price | A user reports a rate and amount error when inserting items by barcode. <br>“There is error in calculation of item’s rate and amount when inserting items using barcode for the firs entry as illustrated in the figure below:” | [15-177](claims/15-inventory-products-india.jsonl#L177) |
| 28 | ERPNext | Forum | Cannot delete count | A poster reports a deletion deadlock after submitting a batched count with a bundle. <br>“Serial and Batch Bundle causes deadlock during deleting Stock Reconciliation when a reconciliation ivolves batch numbers and have been accidentally Submiited with the bundle.” | [15-178](claims/15-inventory-products-india.jsonl#L178) |
| 29 | ERPNext | Forum | Stuck valuation | A user says cancelling a backdated transaction left repost queued and the ledger stale. <br>“When any back dated stock transaction is cancelled then repost item valuation get stuck in Queued and stock ledger is not getting updated.” | [15-179](claims/15-inventory-products-india.jsonl#L179) |
| 30 | ERPNext | Forum | Ledger quantity | A user attributes wrong balance quantities to a ledger inconsistency. <br>“I have noticed some Inconsistency in Stock Ledger. This inconsistency is leading to wrong Balance Qty in ERPNext.” | [15-180](claims/15-inventory-products-india.jsonl#L180) |
| 31 | ERPNext | Forum | Camera lookup | A user asks for camera QR scanning in quick stock balance. <br>“Please help me how to add the QR code camera access in quick stock balance how to enable the QRcode scanner in the barcode section” | [15-181](claims/15-inventory-products-india.jsonl#L181) |
| 32 | ERPNext | Forum | Bin then item | A user asks to scan the storage location before the item. <br>“Is there a way to scan the barcode of a storage location and then the barcode of the item in order to assign the item to that location?” | [15-182](claims/15-inventory-products-india.jsonl#L182) |
| 33 | ERPNext | Forum | Extra checkout key | A user reports needing Enter after scanning to add the product to cart. <br>“After scanning a barcode, the product is not getting added to cart automatically, i have to press enter key, (it slows down the billing process).” | [15-183](claims/15-inventory-products-india.jsonl#L183) |
| 34 | ERPNext | Forum | Pick scan regression | A poster reports scanning affected only on the pick list, with other documents working. <br>“Barcode scanning still works correctly in all other documents (Purchase Receipt, Delivery Note, Stock Entry, Transfer, etc.) – only the Pick List is affected.” | [15-241](claims/15-inventory-products-india.jsonl#L241) |
| 35 | ERPNext | Forum | Report during repost | A user associates a large valuation repost with incorrect balance sheet or stock balance output. <br>“The transactions that occurred formed a very large “Repost Item Valuation” So that my report (Balance Sheet or Stock Balance) did not display the correct data.” | [15-279](claims/15-inventory-products-india.jsonl#L279) |
| 36 | ERPNext | Forum | Reporting unit | A user wants box reports while maintaining stock in units. <br>“I maintain my stock in Units as default UOM but want my reports in Boxes.” | [15-280](claims/15-inventory-products-india.jsonl#L280) |
| 37 | ERPNext | Forum | Tiny factor rejected | A user reports rejection of conversion factor 0.00002345 for Gram. <br>“So, I put Gram, and Conversion Factor 0.00002345 (1/42638), but it will not accept it.” | [15-281](claims/15-inventory-products-india.jsonl#L281) |
| 38 | ERPNext | Forum | Transfer valuation | A poster describes an unexpected adjustment when transferring across different warehouse rates. <br>“While creating stock transfer from one warehouse to another(which is having different valuation rate), instead of transferring that item to second warehouse its adding accounting entry for stock adjustment.” | [15-282](claims/15-inventory-products-india.jsonl#L282) |
| 39 | ERPNext | Forum | Missing transferred items | A poster cannot find items after warehouse transfer. <br>“I have entered a stock entry for Item transfer in warehouse. But all the items on this transfer are missing on the system.” | [15-283](claims/15-inventory-products-india.jsonl#L283) |
| 40 | ERPNext | Forum | Destination selection | A poster asks how to target a branch warehouse from the main warehouse. <br>“i need to show the target warehouse so that i would be able to issue stocks from our main warehouse to branch warehouse” | [15-284](claims/15-inventory-products-india.jsonl#L284) |
| 41 | ERPNext | Forum | Transfer without sale | A poster needs an eway for warehouse movement while sales orders are mandatory for delivery. <br>“I am trying to move stock from one warehouse to another and need to create eway for the same. Currently we have sales order mandatory to create delivery.” | [15-285](claims/15-inventory-products-india.jsonl#L285) |
| 42 | ERPNext | Forum | Interstate posting | A poster asks about GST booking directly on interstate material transfer. <br>“Can we manage GST booking for inter state stock transfers through material transfer entry directly.” | [15-286](claims/15-inventory-products-india.jsonl#L286) |
| 43 | ERPNext | Forum | Job documentation | A poster describes needing a challan or transfer note alongside an eway bill. <br>“while transfering material we have to issue delivery challan/stock transfer note along with eway bill.” | [15-287](claims/15-inventory-products-india.jsonl#L287) |
| 44 | ERPNext | Forum | Expired purchase return | A poster could not find a supplier return path for expired items. <br>“but keeping the same validator for Returns is not a good idea. Well I cannot find anyway to return expired items to the supplier.” | [15-288](claims/15-inventory-products-india.jsonl#L288) |
| 45 | ERPNext | Forum | Expired sales return | A poster reports expiry validation interfering with sales returns. <br>“I am not able to make sales returns for expired items, I think the validator needs to be disables when the ‘Is Return’ is checked.” | [15-289](claims/15-inventory-products-india.jsonl#L289) |
| 46 | ERPNext | Forum | Revaluation audit trail | A user reports eventual rate correction but cannot find the revaluation start and finish times. <br>“The job eventually finished, and the rate updated correctly, but I cannot find record when the revaluation start and finished.” | [15-324](claims/15-inventory-products-india.jsonl#L324) |
| 47 | ERPNext | Forum | Variable yield | A user describes a need for batch conversion factors that differ from the standard between KG and Meters. <br>“Every batch (lot) recorded into the inventory could have its own conversion factor which could slightly differ from standard conversion factor between KG, Meters for the item .” | [15-325](claims/15-inventory-products-india.jsonl#L325) |
| 48 | ERPNext | Forum | Transfer timing | A poster proposes two-step movement through transit to reconcile balances. <br>“In this situation two step stock transfer (stock out from Source warehouse to Transit and Transit to Stock in at Receiving warehouse) is more appropriate to reconcile stock balances.” | [15-326](claims/15-inventory-products-india.jsonl#L326) |
| 49 | ERPNext | Forum | Legacy scan omission | A poster reports that scanning in V9 found the item without adding it to the invoice. <br>“In V9 this is not so, if you scan the item, the system brings up the item but does not list it on the invoice.” | [15-327](claims/15-inventory-products-india.jsonl#L327) |
| 50 | ERPNext | Forum | Multi-scan dispatch | A user asks for delivery from multiple gun-scanned product barcodes. <br>“And please help us with our delivery process of scanning multiple barcode products with the gun and then make delivery against the scanned items.” | [15-328](claims/15-inventory-products-india.jsonl#L328) |
| 51 | Odoo | Forum | Valuation versus product | A poster saw negative quantity and total value in valuation but positive on hand on the product. <br>“In inventory valuation the product quantity and total value is showing negative but the product on hand quantity is positive in product template.” | [15-184](claims/15-inventory-products-india.jsonl#L184) |
| 52 | Odoo | Forum | Unexplained journal | A poster queries a Revaluation of PM/DO/XXX journal linked to negative inventory. <br>“The Odoo system is generating a journal entry labeled "Revaluation of PM/DO/XXX" related to negative inventory .” | [15-185](claims/15-inventory-products-india.jsonl#L185) |
| 53 | Odoo | Forum | Missing dropship receipt | A poster asks about -200 stock after a dropship-style sale without a recorded receipt. <br>“How to clear negative stock (-200) after a dropshipping-style sale where the receipt was never registered?” | [15-186](claims/15-inventory-products-india.jsonl#L186) |
| 54 | Odoo | Forum | Scan adds one | A poster reports an extra unit of 1 on each barcode quantity scan. <br>“When scanning a quantity within the Barcode app, a unit of 1 is added every time.” | [15-298](claims/15-inventory-products-india.jsonl#L298) |
| 55 | Odoo | Forum | Pack scan | Packaging scans expected to add 6 units instead prompt a picking location message according to a poster. <br>“I have confirmed the purchase order and now jump to barcode app to Scan Product Packaging Barcode. It must add 6 units every time but it is giving me this error. You are expected to scan one or more products or a package available at the picking location.” | [15-299](claims/15-inventory-products-india.jsonl#L299) |
| 56 | Odoo | Forum | Landed cost on unsold stock | A poster says landed value treated unsold stock as sold after a negative valuation layer. <br>“in case odoo found last stock valuation layer for the product with minus quantity, the landed value generated to the total amount as it's sold , which in fact it wasn't sold,” | [15-300](claims/15-inventory-products-india.jsonl#L300) |
| 57 | Odoo | Forum | Blocked validation | A poster reports Invalid Operation on delivery validation in V18 with an unavailable order message. <br>“I'm receiving an 'Invalid Operation' error when I try to validate a delivery order in Odoo V18. The error says - not available for current order.” | [15-301](claims/15-inventory-products-india.jsonl#L301) |
| 58 | Odoo | Forum | Cannot unreserve | A poster reports an unreserve limit while processing or cancelling a manufacturing order. <br>“getting this error when trying to process or cancel a manufacturing order. " It is not possible to unreserve more products of Pimenton than you have in stock.” | [15-302](claims/15-inventory-products-india.jsonl#L302) |
| 59 | Odoo | Forum | POS sees all stock | A user reports that multiple POS still show all stock and asks about warehouse linkage. <br>“as i can make multiple pos but it keep seeing all stock that i had, i cannot connect it to the new warehouse i made.” | [15-303](claims/15-inventory-products-india.jsonl#L303) |
| 60 | Odoo | Forum | Store stock lookup | A user asks how to see stock by store for an item available in multiple stores. <br>“but do not see an easy way to see what's in every moment in each warehouse (the same article can be serve in several stores, each with its stock) How I can obtain the stock of each product store?” | [15-304](claims/15-inventory-products-india.jsonl#L304) |
| 61 | ERPNext | Issue | Backdated repack refused | A reporter saw Negative Stock Error on backdating after a repack took out and restored a batch. <br>“Backdated entries wrongly refused with "Negative Stock Error" on a batch when a Stock Entry takes the batch out and puts it back (Repack)” | [15-170](claims/15-inventory-products-india.jsonl#L170) |
| 62 | ERPNext | Issue | Dimensions lost at count | A v16 report alleges false negative stock when reconciliation ignores batch inventory dimensions. <br>“[v16 Blocker] Stock Reconciliation ignores Inventory Dimensions for batched items and causes false negative stock” | [15-171](claims/15-inventory-products-india.jsonl#L171) |
| 63 | ERPNext | Issue | Opening balance dispute | A reporter describes an opening balance of 172,800 units followed by negative stock. <br>“You can clearly see that the Opening Balance is 172,800 units, and all subsquent movements done has caused the stock level balance to go into negative.” | [15-172](claims/15-inventory-products-india.jsonl#L172) |
| 64 | ERPNext | Issue | Scrap exceeds inputs | An issue alleges scrap above raw material cost and negative finished valuation during repost on v16.34.1 and v16.34.2. <br>“Manufacture Repost Item Valuation may assign Scrap value greater than RM cost, producing negative Finished Good valuation (v16.34.1 / v16.34.2)” | [15-173](claims/15-inventory-products-india.jsonl#L173) |
| 65 | ERPNext | Issue | Repost stalls operations | A stuck repost reportedly prevented further stock processing. <br>“repost gets stuck, system gets extremely slow and we are not able to process any stock related transaction.” | [15-290](claims/15-inventory-products-india.jsonl#L290) |
| 66 | ERPNext | Issue | Balance lag | A user reports a ledger entry preceding balance updates by 3 to 5 hours and sometimes one day. <br>“stock ledger shows inventory entry but stock balance report not updating qty on real-time its take 3 to 5 hours to updating qty in Stock Balance sometime its take one day to update stock balance” | [15-291](claims/15-inventory-products-india.jsonl#L291) |
| 67 | ERPNext | Issue | Invalid edit options | An issue reports unconfigured units in Update Items. <br>“The Update Items dialog displays alternative UOMs that are not configured in the selected Item's UOM Conversion Detail table” | [15-292](claims/15-inventory-products-india.jsonl#L292) |
| 68 | ERPNext | Issue | Global UOM leak | An issue alleges the sales default accepts units outside the item configuration. <br>“The Default Sales Unit of Measure field in the Item master allows users to select and save any UOM available in the global UOM master, including UOMs that are not configured for the specific Item.” | [15-293](claims/15-inventory-products-india.jsonl#L293) |
| 69 | ERPNext | Issue | Unconverted consumption | A work order reportedly displayed transferred and consumed quantities of 19 instead of 760 with stock unit Kg. <br>“The Work Order shows Stock UOM = Kg However, Transferred Qty and Consumed Qty are displayed as 19 instead of 760” | [15-294](claims/15-inventory-products-india.jsonl#L294) |
| 70 | ERPNext | Issue | Partial disassembly rounding | A user reports that 1134 units became 922.6887805 and failed whole-number validation. <br>“For example, a component originally consumed at 1134 units becomes 922.6887805 units. Keeping this quantity fails the whole-number UOM validation.” | [15-295](claims/15-inventory-products-india.jsonl#L295) |
| 71 | ERPNext | Issue | Invoice price variance | An issue links failure to repost receipts at invoice rates with inconsistent inventory valuation and Stock Received But Not Billed. <br>“If the Purchase Receipt is not reposted based on the Purchase Invoice rate, it creates inconsistencies in both the Stock Received But Not Billed (SRBNB) account and the inventory valuation.” | [15-329](claims/15-inventory-products-india.jsonl#L329) |
| 72 | ERPNext | Issue | Asset capitalisation cost | A poster reports incorrect rates on new warehouse documents after asset capitalisation. <br>“Valuation rates are not updated correctly after Asset Capitalization. The system fetches an incorrect valuation rate when creating new documents from the warehouse.” | [15-330](claims/15-inventory-products-india.jsonl#L330) |
| 73 | ERPNext | Issue | Negative delivery balance | A delivery note reportedly triggered a negative stock error of -28250 units. <br>“Then when I try to make a delivery note, it shows an error that I have negative -28250 units in stock.” | [15-331](claims/15-inventory-products-india.jsonl#L331) |
| 74 | India Compliance | Issue | Internal e-way request | A v15 user requests in-system e-waybill generation for internal stock transfers. <br>“on ERPNext v15 with the Indian Compliance app, we are looking for a way to generate e-waybills for such internal stock transfers directly from the system.” | [15-296](claims/15-inventory-products-india.jsonl#L296) |
| 75 | India Compliance | Issue | Zero goods value | An issue reports 1,64,459.59 in the stock entry and zero goods value in the generated ewaybill. <br>“The total incoming value and total outgoing value in the stock entry is 1,64,459.59 The generated ewaybill bill shows Value of Goods as 0.” | [15-297](claims/15-inventory-products-india.jsonl#L297) |
| 76 | Unicommerce | Prior workflow | Pre-adoption warehouse search | A case study describes difficulty locating inventory and updating channels across warehouses. | [15-245](claims/15-inventory-products-india.jsonl#L245) |
| 77 | Zoho Inventory | Prior workflow | Pre-adoption stock visibility | A case describes weak visibility, reconciliation difficulty and missing or ageing stock. | [15-251](claims/15-inventory-products-india.jsonl#L251) |
| 78 | Zoho Inventory | Prior workflow | Platform re-entry before adoption | A case reports heavy manual entry between Interspire, Busy and Shopify. | [15-252](claims/15-inventory-products-india.jsonl#L252) |
| 79 | Zoho Inventory | Prior workflow | Pre-adoption remote lookup | An owner previously needed somebody at a store or warehouse computer to check stock. | [15-253](claims/15-inventory-products-india.jsonl#L253) |
| 80 | Vyapar | Review | Site profitability | A reviewer finds it user-friendly but requests project-level P&L. <br>“I have been using Vyapar for almost 3 years. The software is user-friendly, but it needs a Project-Wise Profit & Loss feature.” | [15-206](claims/15-inventory-products-india.jsonl#L206) |
| 81 | BUSY | Support | Ledger versus valuation | The FAQ records a valuation total differing from the stock ledger. | [15-042](claims/15-inventory-products-india.jsonl#L42) |
| 82 | BUSY | Support | Sale before purchase | The FAQ attributes a negative stock balance after purchase to buying after selling. | [15-043](claims/15-inventory-products-india.jsonl#L43) |
| 83 | BUSY | Support | Wrong valuation setting | Incorrect postings and method selection are possible causes of wrong stock values. | [15-044](claims/15-inventory-products-india.jsonl#L44) |
| 84 | BUSY | Support | Transfer missing | Transfer reports may omit movements when head office and branch voucher series are mistagged. | [15-156](claims/15-inventory-products-india.jsonl#L156) |
| 85 | BUSY | Support | Barcode collision | Shared numbering can assign identical barcodes to different items at head office and branch. | [15-157](claims/15-inventory-products-india.jsonl#L157) |
| 86 | BUSY | Support | Omitted voucher | The FAQ links mismatch to omitted or incorrect voucher entries. | [15-158](claims/15-inventory-products-india.jsonl#L158) |
| 87 | BUSY | Support | Legacy barcode drift | The FAQ covers inconsistent legacy barcode data. | [15-159](claims/15-inventory-products-india.jsonl#L159) |
| 88 | BUSY | Support | Printed total | The FAQ addresses wrong total quantity on printed invoices. | [15-160](claims/15-inventory-products-india.jsonl#L160) |
| 89 | BUSY | Support | Opening unit mismatch | The FAQ advises comparing opening stock with physical inventory to avoid negatives with alternate units. | [15-162](claims/15-inventory-products-india.jsonl#L162) |
| 90 | BUSY | Support | Hidden barcode | Missing barcode numbers may reflect disabled Maintain BCN on the item. | [15-163](claims/15-inventory-products-india.jsonl#L163) |
| 91 | BUSY | Support | Missing pending batch | Check the date when purchased batches disappear from pending data. | [15-164](claims/15-inventory-products-india.jsonl#L164) |
| 92 | BUSY | Support | Clipped code | The FAQ records clipped or undersized e-invoice barcodes and QR codes. | [15-165](claims/15-inventory-products-india.jsonl#L165) |
| 93 | BUSY | Support | Rounded quantity | The inventory tab allows more decimal places for quantity rounding errors. | [15-167](claims/15-inventory-products-india.jsonl#L167) |
| 94 | BUSY | Support | Cannot enter scheme quantity | Free quantity requires enabling the option for voucher entry. | [15-168](claims/15-inventory-products-india.jsonl#L168) |
| 95 | BUSY | Support | Missing order reference | The FAQ records a missing sales order reference window. | [15-169](claims/15-inventory-products-india.jsonl#L169) |
| 96 | TallyPrime | Support | Wrong godown or batch | The FAQ ties a negative balance in an empty godown to wrong batch or godown selection during allocation. | [15-154](claims/15-inventory-products-india.jsonl#L154) |
| 97 | TallyPrime | Support | Offsetting balances | Equal positive and negative quantities across godowns or batches cancel while the value on the positive side remains. | [15-155](claims/15-inventory-products-india.jsonl#L155) |
| 98 | Unicommerce | Support | Channel ahead of ERP | The troubleshooting guide describes stock on channel but missing in Uniware. | [15-189](claims/15-inventory-products-india.jsonl#L189) |
| 99 | Unicommerce | Support | Mapping before sync | A mapped product can still await stock sync. | [15-190](claims/15-inventory-products-india.jsonl#L190) |
| 100 | Unicommerce | Support | Unprotected channel | Orders may arrive on a channel with sync inactive. | [15-191](claims/15-inventory-products-india.jsonl#L191) |
| 101 | Unicommerce | Support | Last-unit race | The guide describes multiple channels ordering the same last unit. | [15-192](claims/15-inventory-products-india.jsonl#L192) |
| 102 | Unicommerce | Support | Automatic disable | After five consecutive unsuccessful attempts a listing moves to Sync Disabled in the stated Yes error case. | [15-194](claims/15-inventory-products-india.jsonl#L194) |
| 103 | Unicommerce | Support | State mapping error | An incorrect billing address with unrecognised state code can fail the order. | [15-195](claims/15-inventory-products-india.jsonl#L195) |
| 104 | Unicommerce | Support | SKU mapping error | Missing SKU mapping causes order failure. | [15-196](claims/15-inventory-products-india.jsonl#L196) |
| 105 | Zoho Books | Support | Hidden branch deficit | A negative balance at one branch or location can block locking. | [15-091](claims/15-inventory-products-india.jsonl#L91) |
| 106 | Zoho Inventory | Support | Decimal sync failure | The FAQ warns that fractional item quantities can break Shopify stock updates. | [15-098](claims/15-inventory-products-india.jsonl#L98) |
| 107 | Zoho Inventory | Support | Channel inactive | The sync checklist includes inactive channels or disabled stock sync. | [15-099](claims/15-inventory-products-india.jsonl#L99) |

#### What users praise

Vendor-selected testimony and case narratives. Treat outcomes as attributed experiences. The Vyapar review also praises ease of use while requesting project reporting (15-206).

| Source | Feedback | Published wording | Quote ID |
| --- | --- | --- | --- |
| GoFrugal | A customer credits ingredient quantity settings with reducing waste. | “With Gofrugal's inventory management system, we were able to minimize wastage by configuring the right quantity of ingredients required to prepare a particular food item.” | [15-066](claims/15-inventory-products-india.jsonl#L66) |
| Zoho Inventory | A customer praises visibility into current stock, sales and restocking time. | “We now know what we currently have in stock, how the product is selling, and when we need to restock.” | [15-254](claims/15-inventory-products-india.jsonl#L254) |
| Zoho Inventory | The case credits live stock visibility with helping rotation and reducing missing inventory. | “Real-time stock visibility helped reduce missing inventory, prevent stockouts, and maintain proper stock rotation across warehouses,” | [15-255](claims/15-inventory-products-india.jsonl#L255) |
| Unicommerce | A testimonial credits timely order management. | “we have been able to manage our orders timely while giving an immersive shopping experience to our customers.” | [15-256](claims/15-inventory-products-india.jsonl#L256) |

### 5. Table stakes and differentiation

These are product priorities inferred from the evidence. A differentiation opportunity makes no claim of exclusivity.

|Workflow|Table stakes|Differentiator to test|Evidence|
|---|---|---|---|
|Pack and loose sales|Multiple units and price breaks|Explain the exact pack conversion at scan time and trace the saved factor on return|15-002, 15-023, 15-122, 15-217, 15-299|
|Location|Transfers and signed stock reports|Show stock owned, physically held, quarantined, travelling and promised separately|15-018, 15-088, 15-116, 15-244|
|Finance|Costing, landed charges and gross profit|Simulate the impact of a late bill on affected layers and journal lines before applying it|15-007, 15-011, 15-016, 15-198, 15-300|
|Compliance|GST history, movement documents and return linkage|Route a destruction event to the right credit source and surface missing evidence|15-117, 15-144, 15-146, 15-277|
|Demand|Reorder alerts and purchase planning|Explain suggested orders with sales commitments, WIP demand and receipts already travelling|15-119, 15-207, 15-238, 15-244|
|Fulfilment|Warehouse selection, reservations and returns|Reserve atomically, detect listing drift and replay failed messages without duplicating stock|15-012, 15-075, 15-080, 15-192, 15-194|
|Audit|Ledger, ageing and counts|Offer a read-only assistant that traces an unexplained amount to the first divergent posting|15-085, 15-174, 15-201, 15-237|
|Sector depth|Batch trace, IMEI and BOM|Ship pharmacy return, weighed goods and secondary output tests alongside the generic stock API|15-046, 15-073, 15-202, 15-221, 15-288|

## Conflicts and unknowns

|Question|Evidence, authority and remaining uncertainty|
|---|---|
|Food labelling commencement|The earlier FSSAI compilation cites compliance from 1 July 2022 (15-313). The later compilation states 1 July 2027 with a transition condition (15-312). Both texts contain the cited batch and date provisions (15-137 through 15-139, 15-270, 15-271, 15-278). Use the Gazette for the specific 2027 amendment (15-306). A blanket deferral of existing duties is **UNVERIFIED**. Do not disable label controls based on the compilation header.|
|Pharmacy scope|The Drugs Rules compilation renders the register and substitution passages as “HI” while another retail clause reads “H1” (15-140, 15-247, 15-246). Preserve the source wording. Exact mapping of the extracted characters and the commencement day of the later amendment remain **UNVERIFIED**. A search function or billing warning cannot override prescription rules.|
|Promotions versus gifts|Paid combinations and samples have different analysis. Check the Schedule I condition and the consideration for the entire supply before disallowing credit. The circular takes precedence over a software free-quantity flag. 15-062, 15-134, 15-135, 15-248, 15-249|
|Late return tax adjustment|Use the current section 34 deadline in 01-070 over historical timing examples in the expired-goods circular. Keep the adjustment and commercial credit separate. 15-145, 15-277|
|Tax formula authority|The Act controls measurement and savings (15-130, 15-131, 15-220, 15-250). The department guide supports the formula list (15-132, 15-133). Exact notification continuity, taxpayer-specific exceptions and any fresh notification under section 276(2) are **UNVERIFIED** after checking the Act, department guide and notification search. Do not infer eligibility from software options.|
|Zoho Books costing|The India COGS FAQ describes FIFO (15-090). The item preferences explicitly name both FIFO and WAC (15-089). Prefer the field-level preferences for configuration. Eligibility by edition, migration restrictions and historical repricing are **UNVERIFIED**.|
|ERPNext valuation|Use Stock Settings and the item lock for current selectable defaults (15-003, 15-004). The sale example lists a narrower set plus serial cost (15-010). General negative issue handling (15-204) must be read with the version 15 tracked-item restriction (15-014). An issue title cannot establish ongoing failure in a later build. The older V9 scan report (15-327) and a request for two-stage transfer (15-326) do not override the documented count and transit workflows (15-008, 15-006).|
|Tally units|An alternate unit assignment lock (15-028) and a voucher conversion override (15-217) concern different edits. A fixed compound conversion uses a separate rule (15-216).|
|Pricing|The Vyapar inventory offer (15-224) differs from the monthly three-year figure in 06-354. Neither establishes checkout or renewal value. Zoho Inventory India pricing (15-100 through 15-103) and API daily tiers (15-109) have different plan labels. Plus daily quota is **UNVERIFIED**. Use the API page for quotas and India plan page for pricing.|
|Integration coverage|Visited product and API pages establish the individual fields above. Cross-product idempotency guarantees, replay windows, webhook ordering, barcode symbology and scale driver compatibility are **UNVERIFIED**. The US marketplace troubleshooting article (15-098) is a test lead for India.|
|Sector gaps|After reviewing LOGIC fashion jewellery, Marg pharmacy and GoFrugal distribution material, fine-weight purity accounting, substitute authorisation workflows and offline van conflict resolution are **UNVERIFIED**. The old-stock sticker advisory (15-136) establishes a specific eligibility window. A permanent unrestricted MRP relabelling right is **UNVERIFIED**.|
|Reviews and prices|Read Google Play listings, issue trackers and forums. G2 required JavaScript, Capterra returned a security check and Software Advice returned an access challenge. No review frequency estimate or India residency is inferred. Inventory-only pricing is **UNVERIFIED** for products without a cited price after reviewing their linked vendor pages and ledger 06.|
|Bank output and tolerances|The bank example in 08-072 and 08-074 is facility specific. A common bank template, universal count tolerance and mandatory valuation rounding rule are **UNVERIFIED** after reviewing stock reports, count guides and earlier accounting and use-case ledgers.|

## Product requirements derived

The following are proposed acceptance criteria for the platform and its API and MCP tools.

|Priority|Acceptance test|Claim IDs|
|---|---|---|
|MUST|Keep immutable movement lines with effective and posted times, item, owner, location, condition, source document, unit, conversion and base quantity. Reversals reference the original line.|15-116, 15-217, 15-234, 15-237|
|MUST|Require registration, destination, ownership and reason before a transfer posts. Preview tax treatment, invoice or challan, e-way dependencies and missing fields. Reject an unexplained zero goods value.|01-008, 01-048, 01-068, 01-110, 01-112, 15-231, 15-297|
|MUST|Preserve dispatch and receipt legs independently. Return missing, damaged and in-transit quantities on every stock lookup. Show local deficits even when the organisation nets to zero.|15-006, 15-018, 15-091, 15-155, 15-243|
|MUST|Only accept conversions defined for the item or explicitly authorised for the voucher. Round once under the stock unit policy. Validate every update, import, scan and disassembly against that policy.|15-005, 15-027, 15-217, 15-292 through 15-295|
|MUST|Separate printed MRP, sale price, effective GST history and promotional consideration. Preserve the original label and a qualifying old-stock revision as separate facts.|15-022, 15-117, 15-134, 15-136|
|MUST|Apply atomic reservations to available stock. A retried API or MCP write with the same key returns the original result. Two orders for the last unit cannot both be promised.|15-012, 15-075, 15-192|
|MUST|Track receipt batches and unique serial custody through sale, return and repair. Permit expired goods only through authorised exception paths such as quarantine or supplier return. Log the reason.|15-038, 15-221, 15-260, 15-288, 15-289|
|MUST|Store job-worker custody by original challan, onward worker, due date and exception. Reconcile receipts, losses and onward supplies to the relevant ITC-04 table before filing.|01-193, 01-194, 01-195, 04-280, 15-147 through 15-149|
|MUST|Route stock loss, gift, offer and expired-return destruction separately. Require the tax reviewer to confirm the credit basis, return document, adjustment eligibility and prior reversal before posting.|04-388, 01-070, 15-144, 15-146, 15-248, 15-277|
|MUST|Keep policy-controlled books, tax adjustments and analytical costs separate. Retain NRV tests, formula consistency and standard-to-actual evidence. Reconcile stock value to GL on close.|04-052, 04-086, 15-125 through 15-133, 15-201|
|MUST|Default to blocking unsupported negative issues. Preview any approved provisional costing, replay from the first changed event, expose progress and prevent closing a stale period.|15-011, 15-014, 15-179, 15-198, 15-290, 15-291|
|MUST|Give the assistant separate read, simulate, approve and post actions. Each explanation returns source rows and timestamps. Reject stale approval if balance or rules change between preview and commit.|15-087, 15-193, 15-237, 15-279|
|SHOULD|Use projected demand by warehouse, variant and production commitments. Explain whether to transfer, backorder, split or buy. Combine outlet indents without losing line provenance.|15-068, 15-080, 15-207, 15-238, 15-240|
|SHOULD|Count by bin then serial or barcode. Require separate approval of variances and display movements since count start. Re-scan after resolving duplicate labels.|15-008, 15-157, 15-182, 15-210|
|SHOULD|Version BOMs and WIP cut-offs. Require output shares to reconcile with allocated input cost and surface negative finished values before posting.|15-121, 15-173, 15-187, 15-202, 15-203|
|SHOULD|Ship an adapter contract test for each batch field spelling and quota bucket. Show failed listing, last sync, retry status and affected orders.|15-108, 15-194, 15-211 through 15-214, 15-319, 15-320|
|SHOULD|For pharmacy rollout, require prescription review, restricted stock access and a retrievable supply register. A salt match may suggest a review only.|15-122, 15-140, 15-246, 15-247, 15-268, 15-272|
|SHOULD|Before the 2027 cutover, test imported origin search and sort and generate non-retail labels or traceable transport documents. Keep the effective-date gate per obligation.|15-305 through 15-311, 15-321, 15-322|
|COULD|Generate a facility-specific stock statement with exclusions, evidence and sign-off, reconciled to closing stock and lender submissions.|08-072, 08-074, 02-197, 15-085|
|COULD|Offer a route close that reconciles van loads, sales, samples, paid bundles, breakage and returns to the day's remaining stock.|15-049, 15-062, 15-123, 15-242|

## Sources

The ledger holds one record per line in ID order. Each record has the source URL, short passage, type and confidence. Whitespace between text nodes or across PDF lines is collapsed. The source list groups claims sharing a URL. Context identifies the first claim in each group. Forum JSON links expose the original post text. Null dates mean no verified calendar start was assigned. Release numbers, publication dates, eligibility cut-offs and plan snapshots are distinct from commencement.

Earlier dependencies are in [GST](claims/01-gst.jsonl), [direct tax and company law](claims/02-direct-tax-company-law.jsonl), [accounting](claims/04-accounting-rules-coa.jsonl), [competitors](claims/06-competitors.jsonl) and [SME use cases](claims/08-sme-usecases.jsonl).

| Context | Type | Source | Claims |
| --- | --- | --- | --- |
| ERPNext · Alternate units | official-vendor | [docs.frappe.io](<https://docs.frappe.io/erpnext/item>) | 15-001, 15-002 |
| ERPNext · Cost methods | official-vendor | [docs.frappe.io](<https://docs.frappe.io/erpnext/stock-settings>) | 15-003, 15-004, 15-005 |
| ERPNext · Transit | official-vendor | [docs.frappe.io](<https://docs.frappe.io/erpnext/stock-entry>) | 15-006, 15-007 |
| ERPNext · Scan counts | official-vendor | [docs.frappe.io](<https://docs.frappe.io/erpnext/stock-reconciliation>) | 15-008 |
| ERPNext · Warehouse GL | official-vendor | [docs.frappe.io](<https://docs.frappe.io/erpnext/perpetual-inventory>) | 15-009, 15-010 |
| ERPNext · Repost | official-vendor | [docs.frappe.io](<https://docs.frappe.io/erpnext/repost-item-valuation>) | 15-011 |
| ERPNext · Reservation | official-vendor | [docs.frappe.io](<https://docs.frappe.io/erpnext/stock-reservation>) | 15-012, 15-013 |
| ERPNext · Negative guard | official-vendor | [docs.frappe.io](<https://docs.frappe.io/erpnext/serial-and-batch-bundle>) | 15-014, 15-015 |
| ERPNext · Landed cost | official-vendor | [docs.frappe.io](<https://docs.frappe.io/erpnext/landed-cost-voucher>) | 15-016 |
| ERPNext · Kit parent | official-vendor | [docs.frappe.io](<https://docs.frappe.io/erpnext/product-bundle>) | 15-017 |
| ERPNext · Reject location | official-vendor | [docs.frappe.io](<https://docs.frappe.io/erpnext/purchase-receipt>) | 15-018, 15-019 |
| ERPNext · Partial delivery | official-vendor | [docs.frappe.io](<https://docs.frappe.io/erpnext/delivery-note>) | 15-020, 15-021 |
| TallyPrime · Tier pricing | official-vendor | [help.tallysolutions.com](<https://help.tallysolutions.com/set-up-price-list/>) | 15-022, 15-023, 15-024 |
| TallyPrime · Batch sale | official-vendor | [help.tallysolutions.com](<https://help.tallysolutions.com/sales-with-batches/>) | 15-025 |
| TallyPrime · Alternate units | official-vendor | [help.tallysolutions.com](<https://help.tallysolutions.com/units-of-measurement/>) | 15-026, 15-027, 15-028 |
| TallyPrime · Cost methods | official-vendor | [help.tallysolutions.com](<https://help.tallysolutions.com/costing-methods/>) | 15-029, 15-030 |
| TallyPrime · Item costing | official-vendor | [help.tallysolutions.com](<https://help.tallysolutions.com/stock-valuation-methods-tallyprime/>) | 15-031, 15-032 |
| TallyPrime · Movement analysis | official-vendor | [help.tallysolutions.com](<https://help.tallysolutions.com/movement-analysis-tally/>) | 15-033 |
| TallyPrime · Location hierarchy | official-vendor | [help.tallysolutions.com](<https://help.tallysolutions.com/godowns/>) | 15-034 |
| TallyPrime · Classification | official-vendor | [help.tallysolutions.com](<https://help.tallysolutions.com/inventory-tally/>) | 15-035, 15-036, 15-037, 15-038, 15-039, 15-040 |
| BUSY · Cost methods | official-vendor | [busy.in](<https://busy.in/faqs/features/inventory-other-features/10/>) | 15-041 |
| BUSY · Ledger versus valuation | official-vendor | [busy.in](<https://busy.in/faqs/inventory-reports/stock-status/26/>) | 15-042 |
| BUSY · Sale before purchase | official-vendor | [busy.in](<https://busy.in/faqs/inventory-reports/stock-status/29/>) | 15-043, 15-044 |
| Marg ERP · Rack lookup | official-vendor | [margcompusoft.com](<https://margcompusoft.com/pharma-software.html>) | 15-045, 15-046 |
| Marg ERP · Reorder drivers | official-vendor | [margcompusoft.com](<https://margcompusoft.com/retail/drug-inventory-management-software.html>) | 15-047 |
| Marg ERP · Scrap transfer | official-vendor | [care.margcompusoft.com](<https://care.margcompusoft.com/margerp/stock-issue/177840/1/How-to-remove-Expired-stock>) | 15-048 |
| Marg ERP · Supplier returns | official-vendor | [care.margcompusoft.com](<https://care.margcompusoft.com/margerp/purchase-return/165216/1/what-is-the-process-of-purchase-return-bulk-issue-in-marg-software>) | 15-049 |
| Vyapar · Batch MRP | official-vendor | [vyaparapp.in](<https://vyaparapp.in/videos/how-to-manage-inventory>) | 15-050, 15-051 |
| Vyapar · IMEI | official-vendor | [vyaparapp.in](<https://vyaparapp.in/guides/how-to-add-item-batches-serial-numbers-in-vyapar>) | 15-052 |
| Vyapar · Cost methods | official-vendor | [vyaparapp.in](<https://vyaparapp.in/free/inventory-management-software>) | 15-053, 15-054, 15-224, 15-225 |
| Vyapar · Serial scan | official-vendor | [vyaparapp.in](<https://vyaparapp.in/blog/electronic-store-management-with-vyapar/>) | 15-055 |
| myBillBook · Batch expiry | official-vendor | [freetrial.mybillbook.in](<https://freetrial.mybillbook.in/best-inventory-management-software.html>) | 15-056, 15-057, 15-058 |
| myBillBook · Print labels | official-vendor | [mybillbook.in](<https://mybillbook.in/inventory-management-software>) | 15-059 |
| myBillBook · Transfer | official-vendor | [mybillbook.in](<https://mybillbook.in/s/best-inventory-management-software/>) | 15-060, 15-061, 15-221, 15-222, 15-223 |
| Marg ERP · Free quantity | official-vendor | [care.margcompusoft.com](<https://care.margcompusoft.com/margerp/inventory-master/3238/1/how-to-create-new-item-in-marg-erp-software>) | 15-062 |
| Marg ERP · Batch scheme | official-vendor | [care.margcompusoft.com](<https://care.margcompusoft.com/margerp/inventory-master/2508/1/how-to-pick-batch-wise-scheme-while-billing-in-marg-erp-software>) | 15-063 |
| Marg ERP · Scale | official-vendor | [margcompusoft.com](<https://margcompusoft.com/distribution/fmcg_software_india.html>) | 15-064 |
| GoFrugal · Kitchen transfer | official-vendor | [www.gofrugal.com](<https://www.gofrugal.com/restaurant/inventory-management/>) | 15-065, 15-066 |
| GoFrugal · Short expiry pooling | official-vendor | [www.gofrugal.com](<https://www.gofrugal.com/retail/pharmacy-software/>) | 15-067, 15-068 |
| LOGIC ERP · Variant attributes | official-vendor | [www.logicerp.com](<https://www.logicerp.com/retail/apparel-retail-software>) | 15-069, 15-070 |
| LOGIC ERP · Import items | official-vendor | [www.logicerp.com](<https://www.logicerp.com/retail/lifestyle-and-fashion/fashion-jewelry-retail-store-software>) | 15-071 |
| LOGIC ERP · Scale | official-vendor | [www.logicerp.com](<https://www.logicerp.com/retail-pos-software/features/pos-integrated-weighing-scale>) | 15-072, 15-073 |
| Ginesys · Bin sync | official-vendor | [www.ginesys.in](<https://www.ginesys.in/products/retail-erp/inventory-management>) | 15-074, 15-075, 15-265 |
| Ginesys · Negative guard | official-vendor | [www.ginesys.in](<https://www.ginesys.in/products/desktop-pos>) | 15-076, 15-077 |
| Unicommerce · Batch MRP | official-vendor | [unicommerce.com](<https://unicommerce.com/products/inventory-management-system/>) | 15-078, 15-079, 15-256, 15-264 |
| Vinculum · Partial delivery | official-vendor | [www.vinculumgroup.com](<https://www.vinculumgroup.com/products/vin-eretail/>) | 15-080, 15-262, 15-263 |
| Swipe · Tracking tier | official-vendor | [getswipe.in](<https://getswipe.in/inventory-management-software>) | 15-081, 15-082, 15-083, 15-084, 15-257, 15-258, 15-259, 15-260, 15-261 |
| RealBooks · Ageing | official-vendor | [www.realbooks.in](<https://www.realbooks.in/features/>) | 15-085, 15-086 |
| RealBooks · Repost | official-vendor | [www.realbooks.in](<https://www.realbooks.in/newreleases/new-stock-valuation-update-option-in-inventory-daybook/>) | 15-087 |
| RealBooks · Negative report | official-vendor | [www.realbooks.in](<https://www.realbooks.in/newreleases/stock-valuation-report-enhancement/>) | 15-088 |
| Zoho Books · Cost methods | official-vendor | [www.zoho.com](<https://www.zoho.com/in/books/help/settings/preferences.html>) | 15-089 |
| Zoho Books · FIFO | official-vendor | [www.zoho.com](<https://www.zoho.com/in/books/kb/items/calculate-cogs.html>) | 15-090 |
| Zoho Books · Close guard | official-vendor | [www.zoho.com](<https://www.zoho.com/in/books/kb/accountant/transactionlock-negative-stock-error.html>) | 15-091 |
| Zoho Books · Price | official-vendor | [www.zoho.com](<https://www.zoho.com/in/books/pricing/>) | 15-092, 15-093 |
| Zoho Inventory · Cost methods | official-vendor | [www.zoho.com](<https://www.zoho.com/in/inventory/kb/items/item-inventory-evaluation.html>) | 15-094 |
| Zoho Inventory · Default cost | official-vendor | [www.zoho.com](<https://www.zoho.com/in/inventory/help/settings/preferences.html?src=settings-overview>) | 15-095, 15-266 |
| Zoho Inventory · Accounting balance | official-vendor | [www.zoho.com](<https://www.zoho.com/us/inventory/kb/items/stock-tracking-mode-in-transactions.html>) | 15-096, 15-097 |
| Zoho Inventory · Decimal sync failure | official-vendor | [www.zoho.com](<https://www.zoho.com/us/inventory/kb/marketplace-integration/stock-update-stall.html>) | 15-098, 15-099 |
| Zoho Inventory · Price | official-vendor | [www.zoho.com](<https://www.zoho.com/in/inventory/pricing/>) | 15-100, 15-101, 15-102, 15-103 |
| Zoho Inventory · Rate limit | official-vendor | [www.zoho.com](<https://www.zoho.com/inventory/api/v1/introduction/>) | 15-104, 15-105, 15-109, 15-211, 15-212, 15-213, 15-214 |
| Zoho Inventory · Serial API | official-vendor | [www.zoho.com](<https://www.zoho.com/inventory/api/v1/inventoryadjustments/>) | 15-106, 15-107, 15-108 |
| Odoo · Cost methods | official-vendor | [www.odoo.com](<https://www.odoo.com/documentation/19.0/applications/finance/accounting/get_started/inventory_valuation.html>) | 15-110 |
| Odoo · Standard lock | official-vendor | [www.odoo.com](<https://www.odoo.com/documentation/19.0/applications/inventory_and_mrp/inventory/inventory_valuation/operations_valuation.html>) | 15-111 |
| Odoo · Lot cost guard | official-vendor | [www.odoo.com](<https://www.odoo.com/documentation/19.0/applications/inventory_and_mrp/inventory/inventory_valuation/valuation_by_lots.html>) | 15-112, 15-113 |
| Odoo · Accounting basis | official-vendor | [www.odoo.com](<https://www.odoo.com/documentation/19.0/applications/inventory_and_mrp/inventory/inventory_valuation/cheat_sheet.html>) | 15-114 |
| Odoo · Expiry picking | official-vendor | [www.odoo.com](<https://www.odoo.com/documentation/19.0/applications/inventory_and_mrp/inventory/shipping_receiving/removal_strategies/fefo.html>) | 15-115 |
| Odoo · Consignment | official-vendor | [www.odoo.com](<https://www.odoo.com/documentation/19.0/applications/inventory_and_mrp/inventory/shipping_receiving/daily_operations/owned_stock.html>) | 15-116 |
| TallyPrime · GST history | official-vendor | [help.tallysolutions.com](<https://help.tallysolutions.com/set-up-stock-items-for-gst/>) | 15-117, 15-118 |
| TallyPrime · Minimum order | official-vendor | [help.tallysolutions.com](<https://help.tallysolutions.com/tally-prime/inventory/reorder-stock-items-reorder-status-and-reorder-quantity/>) | 15-119, 15-120 |
| TallyPrime · BOM selection | official-vendor | [help.tallysolutions.com](<https://help.tallysolutions.com/job-worker/>) | 15-121, 15-233 |
| Marg ERP · Loose sale | official-vendor | [margcompusoft.com](<https://margcompusoft.com/bangalore/pharmacy-software.html>) | 15-122 |
| GoFrugal · Van sales | official-vendor | [www.gofrugal.com](<https://www.gofrugal.com/distribution/fmcg-software/>) | 15-123 |
| GoFrugal · Schedule warning | official-vendor | [www.gofrugal.com](<https://www.gofrugal.com/blog/download-medical-billing-software/>) | 15-124 |
| Indian rules · AS 2 | primary | [indasaccess.icai.org](<https://indasaccess.icai.org/Volume-III/AS/asb.html?a=105>) | 15-125 |
| Indian rules · Ind AS 2 | primary | [indasaccess.icai.org](<https://indasaccess.icai.org/2025-2026/AS/asb.html?a=18>) | 15-126, 15-127, 15-128, 15-129 |
| Indian rules · Tax | primary | [incometaxindia.gov.in](<https://incometaxindia.gov.in/documents/d/guest/income_tax_act_2025_as_amended_by_fa_act_2026-pdf>) | 15-130, 15-131, 15-220, 15-250 |
| Indian rules · Tax | primary | [incometaxindia.gov.in](<https://incometaxindia.gov.in/en/income-computation-and-disclosure-standards-icds-1>) | 15-132, 15-133 |
| Indian rules · Promotion | primary | [cbic-gst.gov.in](<https://cbic-gst.gov.in/pdf/circular-cgst-92.pdf>) | 15-134, 15-135, 15-248, 15-249 |
| Indian rules · Old MRP | primary | [www.pib.gov.in](<https://www.pib.gov.in/PressReleasePage.aspx?PRID=2168208&lang=2&reg=3>) | 15-136 |
| Indian rules · Food | primary | [fssai.gov.in](<https://fssai.gov.in/upload/uploadfiles/files/Compendium_Labelling_Display_17_10_2022.pdf>) | 15-137, 15-138, 15-139, 15-270, 15-271, 15-278, 15-313 |
| Indian rules · Drug | primary | [cdsco.gov.in](<https://cdsco.gov.in/opencms/resources/UploadCDSCOWeb/2022/drug_rules/Drugs%20Rules%201945_2024%2009.09.2024.pdf>) | 15-140, 15-246, 15-247, 15-268, 15-272 |
| Indian rules · Expiry | primary | [cbic-gst.gov.in](<https://cbic-gst.gov.in/pdf/Circular-72-46-EXPIRED-DRUGS.pdf>) | 15-141, 15-142, 15-143, 15-144, 15-145, 15-146, 15-218, 15-219, 15-273, 15-274, 15-277 |
| Indian rules · Job work | primary | [tutorial.gst.gov.in](<https://tutorial.gst.gov.in/userguide/inputtaxcredit/FAQs_itc04.htm>) | 15-147, 15-148, 15-149 |
| Marg ERP · Cost methods | official-vendor | [care.margcompusoft.com](<https://care.margcompusoft.com/margerp/stock-valuation/91672/1/how-to-view-stock-valuation-in-marg-erp-software>) | 15-150 |
| RealBooks · Item tax | official-vendor | [www.realbooks.in](<https://www.realbooks.in/help/items/>) | 15-151 |
| TallyPrime · Gross profit | official-vendor | [help.tallysolutions.com](<https://help.tallysolutions.com/tally/track-your-inventory-stock-summary-tally/>) | 15-152 |
| TallyPrime · Expiry range | official-vendor | [help.tallysolutions.com](<https://help.tallysolutions.com/batch-summary/>) | 15-153 |
| TallyPrime · Wrong godown or batch | official-vendor | [help.tallysolutions.com](<https://help.tallysolutions.com/tally-prime/inventory/stock-valuation-faq/>) | 15-154 |
| TallyPrime · Offsetting balances | official-vendor | [help.tallysolutions.com](<https://help.tallysolutions.com/inventory-reports/stock-summary-faq-tally/>) | 15-155 |
| BUSY · Transfer missing | official-vendor | [busy.in](<https://busy.in/faqs/features/ho-bo/23/>) | 15-156, 15-157 |
| BUSY · Omitted voucher | official-vendor | [busy.in](<https://busy.in/faqs/inventory-reports/stock-status/24/>) | 15-158 |
| BUSY · Legacy barcode drift | official-vendor | [busy.in](<https://busy.in/faqs/features/inventory-parameter-batch-serial-number/41/>) | 15-159 |
| BUSY · Printed total | official-vendor | [busy.in](<https://busy.in/faqs/features/inventory-parameter-batch-serial-number/31/>) | 15-160 |
| BUSY · Barcode save guard | official-vendor | [busy.in](<https://busy.in/faqs/features/inventory-parameter-batch-serial-number/59/>) | 15-161 |
| BUSY · Opening unit mismatch | official-vendor | [busy.in](<https://busy.in/faqs/inventory-reports/stock-status/20/>) | 15-162 |
| BUSY · Barcode setting | official-vendor | [busy.in](<https://busy.in/faqs/features/inventory-parameter-batch-serial-number/55/>) | 15-163 |
| BUSY · Missing pending batch | official-vendor | [busy.in](<https://busy.in/faqs/features/inventory-parameter-batch-serial-number/56/>) | 15-164 |
| BUSY · Clipped code | official-vendor | [busy.in](<https://busy.in/faqs/barcode-qr-code-lable-printing/barcode/3/>) | 15-165 |
| BUSY · Unit lock | official-vendor | [busy.in](<https://busy.in/faqs/features/inventory-other-features/27/>) | 15-166 |
| BUSY · Unit precision | official-vendor | [busy.in](<https://busy.in/faqs/features/inventory-other-features/55/>) | 15-167, 15-168 |
| BUSY · Missing order reference | official-vendor | [busy.in](<https://busy.in/faqs/features/inventory-other-features/26/>) | 15-169 |
| ERPNext · Backdated repack refused | community | [github.com](<https://github.com/frappe/erpnext/issues/72023>) | 15-170 |
| ERPNext · Dimensions lost at count | community | [github.com](<https://github.com/frappe/erpnext/issues/55589>) | 15-171 |
| ERPNext · Opening balance dispute | community | [github.com](<https://github.com/frappe/erpnext/issues/41580>) | 15-172 |
| ERPNext · Scrap exceeds inputs | community | [github.com](<https://github.com/frappe/erpnext/issues/59038>) | 15-173 |
| ERPNext · Zero quantity residual | community | [discuss.frappe.io](<https://discuss.frappe.io/t/item-with-wrong-balance-value/138315.json>) | 15-174 |
| ERPNext · Residuals of both signs | community | [discuss.frappe.io](<https://discuss.frappe.io/t/how-to-validate-stock-balance-report-when-report-shows-0-balance-qty-but-nonzero-balance-value/79277.json>) | 15-175 |
| ERPNext · Mixed batch formats | community | [discuss.frappe.io](<https://discuss.frappe.io/t/stock-reconciliation-bug-with-serial-and-batch-bundle/130635.json>) | 15-176 |
| ERPNext · First scan price | community | [discuss.frappe.io](<https://discuss.frappe.io/t/error-in-computation-of-rate-and-amount-when-items-inserted-using-barcode/147684.json>) | 15-177 |
| ERPNext · Cannot delete count | community | [discuss.frappe.io](<https://discuss.frappe.io/t/serial-and-batch-bundle-deadlock-during-deleting-stock-reconciliation/121545.json>) | 15-178 |
| ERPNext · Stuck valuation | community | [discuss.frappe.io](<https://discuss.frappe.io/t/incorrect-valuation-rate-in-stock-ledger-and-repost-item-valuation-not-working-for-back-dated-cancelation-release-v13-0-0/73587.json>) | 15-179 |
| ERPNext · Ledger quantity | community | [discuss.frappe.io](<https://discuss.frappe.io/t/inconsistency-in-stock-ledger/80355.json>) | 15-180 |
| ERPNext · Camera lookup | community | [discuss.frappe.io](<https://discuss.frappe.io/t/how-to-add-the-qr-code-camera-access-in-quick-stock-balance/128198.json>) | 15-181 |
| ERPNext · Bin then item | community | [discuss.frappe.io](<https://discuss.frappe.io/t/barcode-for-storage-location/29805.json>) | 15-182 |
| ERPNext · Extra checkout key | community | [discuss.frappe.io](<https://discuss.frappe.io/t/v13-point-of-sales-beta-item-is-not-getting-added-in-cart-if-scanned-using-a-barcode-scanner/64886.json>) | 15-183 |
| Odoo · Valuation versus product | community | [www.odoo.com](<https://www.odoo.com/forum/help-1/how-to-remove-negative-total-value-and-quantity-from-inventory-valuation-in-odoo-15-219089>) | 15-184 |
| Odoo · Unexplained journal | community | [www.odoo.com](<https://www.odoo.com/forum/help-1/negative-inventory-journal-entry-revaluation-of-pm-do-xxx-277194>) | 15-185 |
| Odoo · Missing dropship receipt | community | [www.odoo.com](<https://www.odoo.com/uk_UA/forum/%D0%B4%D0%BE%D0%BF%D0%BE%D0%BC%D0%BE%D0%B3%D0%B0-1/how-to-clear-negative-stock-200-after-a-dropshipping-style-sale-where-the-receipt-was-never-registered-306621>) | 15-186 |
| Odoo · WIP timing | official-vendor | [www.odoo.com](<https://www.odoo.com/documentation/19.0/applications/inventory_and_mrp/manufacturing/basic_setup/work_in_progress.html>) | 15-187, 15-188 |
| Unicommerce · Channel ahead of ERP | official-vendor | [support.unicommerce.com](<https://support.unicommerce.com/index.php/knowledge-base/q-how-to-identify-reasons-for-why-an-order-item-went-unfulfillable/>) | 15-189, 15-190, 15-191, 15-192, 15-193 |
| Unicommerce · Sync suspension | official-vendor | [support.unicommerce.com](<https://support.unicommerce.com/index.php/knowledge-base/my-amazon-inventory-is-not-updating-syncing/>) | 15-194 |
| Unicommerce · State mapping error | official-vendor | [support.unicommerce.com](<https://support.unicommerce.com/index.php/knowledge-base/what-is-a-failed-order/>) | 15-195, 15-196, 15-197 |
| ERPNext · Late price difference | official-vendor | [docs.frappe.io](<https://docs.frappe.io/erpnext/why-is-my-valuation-rate-or-stock-value-negative-or-abnormally-high>) | 15-198, 15-199 |
| ERPNext · Gross profit | official-vendor | [docs.frappe.io](<https://docs.frappe.io/erpnext/gross-profit-report-differences>) | 15-200, 15-201 |
| ERPNext · By-products | official-vendor | [docs.frappe.io](<https://docs.frappe.io/erpnext/secondary-items>) | 15-202, 15-203 |
| ERPNext · Negative adjustment | official-vendor | [docs.frappe.io](<https://docs.frappe.io/erpnext/stock-adjustment-cogs-with-negative-stock>) | 15-204 |
| Vyapar · Pack conversion | official-vendor | [vyaparapp.in](<https://vyaparapp.in/videos/how-to-add-inventory-units>) | 15-205 |
| Vyapar · Site profitability | community | [play.google.com](<https://play.google.com/store/apps/details?hl=en_IN&id=in.android.vyapar>) | 15-206 |
| Zoho Inventory · Backorder | official-vendor | [www.zoho.com](<https://www.zoho.com/in/inventory/help/backorder/backorders.html>) | 15-207, 15-208 |
| Zoho Inventory · Mobile count | official-vendor | [www.zoho.com](<https://www.zoho.com/in/inventory/help/items/stock-counts.html>) | 15-209 |
| Zoho Inventory · Scan counts | official-vendor | [www.zoho.com](<https://www.zoho.com/inventory/help/items/stock-counting.html>) | 15-210 |
| TallyPrime · Ageing | official-vendor | [help.tallysolutions.com](<https://help.tallysolutions.com/stock-ageing-analysis-report-tally/>) | 15-215 |
| TallyPrime · Fixed pack | official-vendor | [help.tallysolutions.com](<https://help.tallysolutions.com/stock-items-faq/>) | 15-216, 15-217 |
| BUSY · Batch dates | official-vendor | [busy.in](<https://busy.in/pricing/>) | 15-226, 15-267 |
| TallyPrime · Third-party stock | official-vendor | [help.tallysolutions.com](<https://help.tallysolutions.com/knowledgebase/manage-godowns-for-third-party-tally/>) | 15-227, 15-228 |
| TallyPrime · Count adjustment | official-vendor | [help.tallysolutions.com](<https://help.tallysolutions.com/physical-stock/>) | 15-229 |
| TallyPrime · Dispatch | official-vendor | [help.tallysolutions.com](<https://help.tallysolutions.com/delivery-note/>) | 15-230 |
| TallyPrime · Branch receipt | official-vendor | [help.tallysolutions.com](<https://help.tallysolutions.com/tally-prime/india-gst/india-gst-record-stock-transfers-as-gst-purchases-and-sales-tally/>) | 15-231, 15-232, 15-275, 15-276 |
| ERPNext · Supplier returns | official-vendor | [docs.frappe.io](<https://docs.frappe.io/erpnext/purchase-return>) | 15-234, 15-235 |
| ERPNext · Customer return | official-vendor | [docs.frappe.io](<https://docs.frappe.io/erpnext/sales-return>) | 15-236 |
| ERPNext · Stock ledger | official-vendor | [docs.frappe.io](<https://docs.frappe.io/erpnext/stock-ledger>) | 15-237 |
| ERPNext · Projection | official-vendor | [docs.frappe.io](<https://docs.frappe.io/erpnext/projected-quantity>) | 15-238 |
| ERPNext · Auto request | official-vendor | [docs.frappe.io](<https://docs.frappe.io/erpnext/auto-creation-of-material-request>) | 15-239, 15-240 |
| ERPNext · Pick scan regression | community | [discuss.frappe.io](<https://discuss.frappe.io/t/pick-list-barcode-scanning-broken-in-v15-76-0/152565.json>) | 15-241 |
| GoFrugal · Beat planning | official-vendor | [www.gofrugal.com](<https://www.gofrugal.com/distribution/specialized/>) | 15-242 |
| Odoo · Paired transfer | official-vendor | [www.odoo.com](<https://www.odoo.com/documentation/19.0/applications/inventory_and_mrp/inventory/warehouses_storage/replenishment/resupply_warehouses.html>) | 15-243, 15-244 |
| Unicommerce · Pre-adoption warehouse search | official-vendor | [unicommerce.com](<https://unicommerce.com/cases/case-study-fashion-accessories-brand/>) | 15-245 |
| Zoho Inventory · Pre-adoption stock visibility | official-vendor | [www.zoho.com](<https://www.zoho.com/us/inventory/case-study/blue-tyga/>) | 15-251, 15-255 |
| Zoho Inventory · Platform re-entry before adoption | official-vendor | [www.zoho.com](<https://www.zoho.com/us/inventory/case-study/cricketer-shop/>) | 15-252, 15-254 |
| Zoho Inventory · Pre-adoption remote lookup | official-vendor | [www.zoho.com](<https://www.zoho.com/us/inventory/case-study/rscar-accessories/>) | 15-253 |
| TallyPrime · Scrap sign | official-vendor | [help.tallysolutions.com](<https://help.tallysolutions.com/stock-journal/>) | 15-269 |
| ERPNext · Report during repost | community | [discuss.frappe.io](<https://discuss.frappe.io/t/repost-item-valuation-queue-on-many-transactions-big-data/132898.json>) | 15-279 |
| ERPNext · Reporting unit | community | [discuss.frappe.io](<https://discuss.frappe.io/t/show-stock-report-in-uom-different-from-default-uom/31984.json>) | 15-280 |
| ERPNext · Tiny factor rejected | community | [discuss.frappe.io](<https://discuss.frappe.io/t/uom-conversion-factor/40143.json>) | 15-281 |
| ERPNext · Transfer valuation | community | [discuss.frappe.io](<https://discuss.frappe.io/t/wrong-accounting-entries-while-stock-transfer/84170.json>) | 15-282 |
| ERPNext · Missing transferred items | community | [discuss.frappe.io](<https://discuss.frappe.io/t/stock-entry-items-missing/63141.json>) | 15-283 |
| ERPNext · Destination selection | community | [discuss.frappe.io](<https://discuss.frappe.io/t/material-issuance-target-warehouse-not-showing/39128.json>) | 15-284 |
| ERPNext · Transfer without sale | community | [discuss.frappe.io](<https://discuss.frappe.io/t/create-eway-for-stock-entry-with-stock-entry-type-as-material-transfer/161545.json>) | 15-285 |
| ERPNext · Interstate posting | community | [discuss.frappe.io](<https://discuss.frappe.io/t/gst-management-on-inter-state-material-transfers/166560.json>) | 15-286 |
| ERPNext · Job documentation | community | [discuss.frappe.io](<https://discuss.frappe.io/t/how-to-generate-delivery-note-e-way-bill-for-job-work-stock-transfer/124208.json>) | 15-287 |
| ERPNext · Expired purchase return | community | [discuss.frappe.io](<https://discuss.frappe.io/t/expired-batch-purchase-sales-return/49215.json>) | 15-288, 15-289 |
| ERPNext · Repost stalls operations | community | [github.com](<https://github.com/frappe/erpnext/issues/26625>) | 15-290 |
| ERPNext · Balance lag | community | [github.com](<https://github.com/frappe/erpnext/issues/35546>) | 15-291 |
| ERPNext · Invalid edit options | community | [github.com](<https://github.com/frappe/erpnext/issues/59698>) | 15-292 |
| ERPNext · Global UOM leak | community | [github.com](<https://github.com/frappe/erpnext/issues/59697>) | 15-293 |
| ERPNext · Unconverted consumption | community | [github.com](<https://github.com/frappe/erpnext/issues/52856>) | 15-294 |
| ERPNext · Partial disassembly rounding | community | [github.com](<https://github.com/frappe/erpnext/issues/61729>) | 15-295 |
| India Compliance · Internal e-way request | community | [github.com](<https://github.com/resilient-tech/india-compliance/issues/3666>) | 15-296 |
| India Compliance · Zero goods value | community | [github.com](<https://github.com/resilient-tech/india-compliance/issues/3932>) | 15-297 |
| Odoo · Scan adds one | community | [www.odoo.com](<https://www.odoo.com/forum/help-1/barcode-app-default-quantity-238524>) | 15-298 |
| Odoo · Pack scan | community | [www.odoo.com](<https://www.odoo.com/forum/help-1/barcode-app-error-odoo-v15-you-are-expected-to-scan-one-or-more-products-or-a-package-available-at-the-picking-location-197289>) | 15-299 |
| Odoo · Landed cost on unsold stock | community | [www.odoo.com](<https://www.odoo.com/forum/help-1/issue-in-landed-cost-shown-as-already-out-by-the-total-quantity-which-increase-the-cost-of-goods-sold-account-and-decrease-the-inventory-by-fake-amounts-because-the-quantity-wasn-t-sold-245793>) | 15-300 |
| Odoo · Blocked validation | community | [www.odoo.com](<https://www.odoo.com/ca_ES/forum/ajuda-1/validate-delivery-order-invalid-operation-not-available-for-current-order-304613>) | 15-301 |
| Odoo · Cannot unreserve | community | [www.odoo.com](<https://www.odoo.com/forum/help-1/it-is-not-possible-to-unreserve-more-products-of-than-you-have-in-stock-138783>) | 15-302 |
| Odoo · POS sees all stock | community | [www.odoo.com](<https://www.odoo.com/forum/help-1/multiple-pos-and-multiple-warehouse-283681>) | 15-303 |
| Odoo · Store stock lookup | community | [www.odoo.com](<https://www.odoo.com/forum/help-1/odoo-stock-from-warehouse-70133>) | 15-304 |
| Indian rules · Metrology | primary | [consumeraffairs.gov.in](<https://consumeraffairs.gov.in/public/upload/files/2026.4.27%20PCR%202nd%20COO%20from%201.7.2027_1777348681.pdf>) | 15-305 |
| Indian rules · Food | primary | [fssai.gov.in](<https://fssai.gov.in/upload/uploadfiles/files/Notification%20dt%2024_03_2026_NRC.pdf>) | 15-306, 15-307, 15-308, 15-309, 15-310, 15-311, 15-321, 15-322 |
| Indian rules · Food | primary | [fssai.gov.in](<https://fssai.gov.in/docs/food-law/regulations/Comp_Labelling_Display_Version_IX_04_12_2026.pdf>) | 15-312 |
| Indian rules · Drug | primary | [cdsco.gov.in](<https://cdsco.gov.in/opencms/resources/UploadCDSCOWeb/2018/UploadGazette_NotificationsFiles/2026.05.13%20G.S.R.%20377%28E%29_Notification%20for%20amendment%20in%20Schedule%20H1%20for%20inclusion%20of%20Pregabalin%20and%20its%20drug%20formulations.pdf>) | 15-314, 15-315, 15-323 |
| LOGIC ERP · Cost methods | official-vendor | [www.logicerp.com](<https://www.logicerp.com/modules/inventory-management-software>) | 15-316 |
| Ginesys · Price | official-vendor | [www.ginesys.in](<https://www.ginesys.in/pricing>) | 15-317, 15-318 |
| Zoho Inventory · Batch API | official-vendor | [www.zoho.com](<https://www.zoho.com/inventory/api/v1/batches/>) | 15-319, 15-320 |
| ERPNext · Revaluation audit trail | community | [discuss.frappe.io](<https://discuss.frappe.io/t/how-to-know-if-stock-revaluation-job-is-done/77845.json>) | 15-324 |
| ERPNext · Variable yield | community | [discuss.frappe.io](<https://discuss.frappe.io/t/dual-uom-batch-lot-level-uom-conversion-factor/70249.json>) | 15-325 |
| ERPNext · Transfer timing | community | [discuss.frappe.io](<https://discuss.frappe.io/t/stock-in-transit-during-stock-transfer/9969.json>) | 15-326 |
| ERPNext · Legacy scan omission | community | [discuss.frappe.io](<https://discuss.frappe.io/t/bar-code-scanning-behaviour-at-pos/29080/1.json>) | 15-327 |
| ERPNext · Multi-scan dispatch | community | [discuss.frappe.io](<https://discuss.frappe.io/t/barcode-scan-error/81397.json>) | 15-328 |
| ERPNext · Invoice price variance | community | [github.com](<https://github.com/frappe/erpnext/issues/57877>) | 15-329 |
| ERPNext · Asset capitalisation cost | community | [github.com](<https://github.com/frappe/erpnext/issues/54734>) | 15-330 |
| ERPNext · Negative delivery balance | community | [github.com](<https://github.com/frappe/erpnext/issues/41507>) | 15-331 |



## Audit corrections

An independent audit re-opened the sources for 60 of the 331 claims (a spread sample; every quote had already been found on its page by script). 53 were confirmed, 7 of them from another source. The 7 below were not, and where this note and the correction differ, the correction stands. The claims ledger carries the same corrections.

| Claim | Verdict | Correction or note |
|---|---|---|
| 15-011 | claim overstated | ERPNext can automatically create valuation repost entries for backdated stock submissions or cancellations. In v16, the controller tests for later ledger entries, a queue requirement or a forced repost. Cancellation skips vouchers without stock ledger entries. |
| 15-121 | claim overstated | In TallyPrime’s Manufacturing Journal, the Name of BOM field displays a list when the selected product has multiple bills of material. |
| 15-131 | claim overstated | From 1 April 2026, when computing business or professional income under section 277(1)(ii), include in purchase, sale and inventory valuations any tax, duty, cess or fee actually paid or incurred to bring goods or services to their location and condition at valuation. |
| 15-136 | outdated | Under the September 2025 GST concession, manufacturers, packers and importers could add revised price stickers through 31 March 2026 to unsold packages made before 22 September 2025 while keeping the original MRP visible. Corrected packages may still be sold within their lifetime. |
| 15-141 | claim overstated | For expired drugs or medicines, a GST-registered retailer or wholesaler outside the composition scheme may invoice the return as a fresh supply under Circular 72/46/2018-GST. |
| 15-146 | claim overstated | When a manufacturer destroys expired medicines returned by a retailer or wholesaler, the credit-note route requires reversal of manufacturing ITC. The fresh-supply route requires reversal of ITC availed on the return supply. |
| 15-276 | claim overstated | For an outward local transfer between branches with the same GSTIN, TallyPrime’s guide specifies branch and sales ledgers followed by a Delivery Note. |
