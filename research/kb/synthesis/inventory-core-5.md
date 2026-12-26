---
title: "Inventory core (part 5)"
description: "Calculations, settings, architecture properties, India, competitors, open questions and traceability."
sidebar:
  order: 14
---

## 5. Calculations in full

Rounding in these examples is to 2 decimal places and no case falls on a tie.

### 5.1 FIFO and LIFO

Start: no stock. Receive 10 at 100, then 10 at 120, then issue 15 with no outgoing rate and no return.

| Step | FIFO layers | FIFO value | LIFO layers | LIFO value |
| --- | --- | --- | --- | --- |
| Receive 10 at 100 | 10@100 | 1000.00 | 10@100 | 1000.00 |
| Receive 10 at 120 | 10@100, 10@120 | 2200.00 | 10@100, 10@120 | 2200.00 |
| Issue 15 | 5@120 | 600.00 | 5@100 | 500.00 |

FIFO value difference = 600 - 2200 = -1600 (10 at 100 plus 5 at 120), rate 120. LIFO value difference = 500 - 2200 = -1700 (10 at 120 plus 5 at 100), rate 100. Rules: (E-STK-LEDGER-056, E-STK-LEDGER-057, E-STK-LEDGER-058, E-STK-LEDGER-059, E-STK-LEDGER-323, E-STK-LEDGER-293).

### 5.2 Moving Average

| Step | Rate calculation | Quantity | Rate | Value | Difference |
| --- | --- | --- | --- | --- | --- |
| Receive 10 at 100 | from zero: incoming rate | 10 | 100.00 | 1000.00 | +1000.00 |
| Receive 10 at 120 | (10x100 + 10x120) / 20 | 20 | 110.00 | 2200.00 | +1200.00 |
| Issue 15, no outgoing rate | rate unchanged | 5 | 110.00 | 550.00 | -1650.00 |

Rules: (E-STK-LEDGER-320, E-STK-LEDGER-293).

### 5.3 Negative stock under FIFO

Negative stock is permitted. Stock is 5 at 120 (value 600). Issue 8 with no outgoing rate, then receive 10 at 130.

1. Issue: the layer of 5 is consumed; the shortage of 3 becomes a layer -3 at the removed rate 120. Value -360, difference -960 (E-STK-LEDGER-059, E-STK-LEDGER-323).
2. Receipt: the newest layer is not positive, so the receipt nets against it: -3 + 10 = 7, which is positive, so the layer takes rate 130. Value 910, difference +1270 (E-STK-LEDGER-056).

### 5.4 Production output residual

A manufacture entry consumes materials with total value change -1000, has additional costs 100, no landed cost, a by-product valued at 200 and one finished output of 10 units that disallows zero valuation. Rate = max(1000 + 100 + 0 - 200, 0) / 10 = 90.00. Rules: (E-STK-LEDGER-308, E-STK-LEDGER-309).

### 5.5 Purchase valuation rate

Net amount 1000, item tax in valuation 180, landed cost 70, no invoice difference, 10 stock units: (1000 + 180 + 70 + 0) / 10 = 125.00 (E-STK-LEDGER-484).

### 5.6 Reorder quantity

Level 10, reorder quantity 5, projected 2. Projected is at or below the level, so a request is needed. 2 + 5 = 7 is still at or below 10, so request 5 + (10 - 2) = 13 (E-STK-ITEM-282). For a purchase unit of 12 pieces that must be whole, the line is 13 / 12 rounded up = 2 units (E-STK-ITEM-284).

### 5.7 Unit factor from a reverse record

Stock unit S, transaction unit U. No direct record U to S, one record S to U with value 0.001. Factor U to S = 1 / 0.001 = 1000, rounded to the precision of the value field (E-STK-ITEM-103).

### 5.8 Individually valued batches

Batch A holds 10 received at 10, batch B holds 10 received at 20, in one warehouse. Issuing 4 from B uses B's own accumulated value over quantity: 200 / 10 = 20, value 80. Batch A is untouched (E-STK-SERIAL-095, E-STK-SERIAL-097).

## 6. Settings

| Setting (neutral name) | Values and default | Effect | Rules |
| --- | --- | --- | --- |
| Item naming mode | Item Code (default), Naming Series | How item codes are assigned | (E-STK-ITEM-418, E-STK-ITEM-032) |
| Default item group, default stock unit | link | Defaults for new items | (E-STK-ITEM-418, E-STK-ITEM-174) |
| Default valuation method | FIFO, Moving Average, LIFO, Standard Cost; FIFO used when none | Used only without item or company method; locked while items relying on it have entries | (E-STK-LEDGER-156, E-STK-ITEM-179) |
| Allow negative stock | off | Permits negative balances; not together with reservation | (E-STK-ITEM-420, E-STK-ITEM-182, E-STK-LEDGER-359) |
| Item: allow negative stock | per item | Same for one item | (E-STK-LEDGER-359) |
| Allow negative stock for batch (global and per batch) | off | Permits negative batch balances | (E-STK-ITEM-427, E-STK-SERIAL-203) |
| Stock frozen up to date | empty | Refuses postings on or before it | (E-STK-LEDGER-052, E-STK-ITEM-181) |
| Stock frozen older than N days | 0 or empty (off) | Refuses old postings | (E-STK-LEDGER-053) |
| Stock authorization role | role | Exempt from both freezes | (E-STK-LEDGER-052) |
| Back-dated transaction role | role | Who may back-date | (E-STK-LEDGER-039) |
| Enable serial and batch | off | Required for any tracking; cannot be off while tracked data exist | (E-STK-ITEM-091, E-STK-ITEM-178) |
| Use global batch series; prefix | off; BATCH- | Batch naming fallback | (E-STK-ITEM-421, E-STK-SERIAL-012, E-STK-SERIAL-013) |
| Picking order | FIFO (default), LIFO, Expiry | Automatic serial and batch selection | (E-STK-ITEM-423, E-STK-SERIAL-236) |
| Auto-create outward bundle | on | Automatic picking on issues | (E-STK-ITEM-423, E-CTL-STOCK-031) |
| Use serial and batch fields on lines | on | Typed values converted to bundles | (E-STK-ITEM-424, E-CTL-STOCK-050) |
| Do not copy serial and batch to lines from auto bundles | on | Suppresses mirroring | (E-STK-ITEM-424, E-STK-SERIAL-071) |
| Allow re-receipt of issued serials | on | Off: refuses re-receipt | (E-STK-ITEM-425, E-STK-SERIAL-128) |
| Pooled batch valuation (do not use batch-wise valuation) | off | New Moving Average batches pooled; cannot be switched back off once bundles exist | (E-STK-ITEM-425, E-STK-ITEM-177, E-STK-SERIAL-017) |
| Bundle naming by series | off | Bundle names | (E-STK-ITEM-426, E-STK-SERIAL-123) |
| Restrict units to item conversions | off | Line units must be allowed | (E-STK-ITEM-106, E-STK-ITEM-426) |
| Allow editing stock quantity (sales, purchase, stock entry) | off | Factor precision becomes 9 | (E-STK-ITEM-184) |
| Over delivery or receipt allowance | percent, not negative | Internal receipt ceiling | (E-STK-ITEM-418, E-CTL-STOCK-115) |
| Stock reservation; partial; auto reserve | off; on; off | Reservation protection | (E-STK-ITEM-422, E-STK-ITEM-423, E-STK-ITEM-512, E-STK-ITEM-513) |
| Auto reorder; notify by mail | off; off | Daily reorder run | (E-STK-ITEM-279, E-STK-ITEM-285) |
| Auto insert price; update existing; basis | off; off; Rate | Price maintenance | (E-STK-ITEM-249, E-STK-ITEM-250, E-STK-ITEM-426) |
| Show barcode fields; clean descriptions | on; on | Display and text cleaning | (E-STK-ITEM-176, E-STK-ITEM-419) |
| Validate transfer warehouses | off | Same-warehouse transfer check | (E-STK-ITEM-427, E-CTL-STOCK-428) |
| Value rejected materials (buying) | setting | Gives rejected purchases a rate | (E-STK-LEDGER-312, E-STK-SERIAL-156) |
| Perpetual inventory (company) | on | Stock accounting and missing-rate refusal | (E-CTL-STOCK-017, E-STK-LEDGER-344) |
| Item-wise inventory account (company) | off | Account from item, not warehouse | (E-CTL-STOCK-013) |
| Stock expense booking (accounting) | off | Extra expense pair | (E-CTL-STOCK-054) |
| Rounding method (system) | legacy banker (default), banker, commercial | All rounding | (E-STK-LEDGER-422) |
| Item-based reposting | on | Per pair rather than per voucher revaluation | (E-CTL-STOCK-125) |
| Parallel reposting; number | off unless set; 4 | Scheduling | (E-STK-LEDGER-129) |
| Limit reposting time slot | off; window widened to at least 10 hours; exempt weekday | When revaluation may run | (E-STK-LEDGER-030, E-STK-LEDGER-135) |
| Do not take incoming rate from serial master during repost | off | Valuation source for serials | (E-STK-SERIAL-045) |
| Weekly valuation audit | switch | Creates repairs for inconsistent pairs | (E-STK-LEDGER-060, E-STK-LEDGER-064, E-STK-LEDGER-065) |

## 7. Architecture-neutral requirements

Each property below is required whatever the implementation.

- **Architecture-neutral requirement: order.** Movements of one item and warehouse must have a total order by posting instant then creation, used for balances, layers and replay (E-STK-LEDGER-006, E-STK-LEDGER-239).
- **Architecture-neutral requirement: atomicity.** A voucher's entries, balances, batch totals and accounting must commit or fail together; a late refusal such as a shortage relies on rollback (E-STK-LEDGER-328, E-CTL-STOCK-089).
- **Architecture-neutral requirement: locking.** Balances of all affected pairs must be locked in one deterministic order before posting; batch totals, serial picks and number counters must be read under lock (E-CTL-STOCK-121, E-STK-SERIAL-121, E-STK-SERIAL-241, E-STK-SERIAL-322).
- **Architecture-neutral requirement: uniqueness.** One balance per item and warehouse, unique serial and batch identifiers, and concurrent creation must resolve to one record (E-STK-LEDGER-014, E-STK-LEDGER-147).
- **Architecture-neutral requirement: back-dating.** Every back-dated change must shift later quantities immediately and revalue later movements and accounting, and may run asynchronously (E-STK-LEDGER-346, E-STK-LEDGER-418).
- **Architecture-neutral requirement: resumability and idempotency.** Revaluation must be checkpointed, resumable and safe to repeat, and must skip work already covered (E-STK-LEDGER-255, E-STK-LEDGER-253). Voucher bundles must not be usable twice (E-CTL-STOCK-010).
- **Architecture-neutral requirement: snapshot validity.** A closing must detect changes made while it was generated and mark itself outdated (E-STK-LEDGER-081).
- **Architecture-neutral requirement: audit trail.** Cancellation must keep the original entry and add a reversal, both marked, with user and time (E-STK-LEDGER-505, E-STK-LEDGER-245).
- **Architecture-neutral requirement: reconstructibility.** A balance must be rebuildable from the ledger and open documents (E-STK-LEDGER-007, E-STK-LEDGER-008).
- **Architecture-neutral requirement: exact arithmetic policy.** The design must fix rounding method, precisions and near-zero thresholds; the source uses binary floating point with a 10 to the power -7 threshold and boundary comparisons such as the 0.01 bundle gap (E-STK-LEDGER-054, E-STK-SERIAL-171).

## 8. India

No rule in the four packages contains an India-specific branch; the purchase valuation step calls a regional extension point that does nothing by default (E-STK-LEDGER-484). The statements below come from research and are requirements for the product to consider, not behaviour of the source.

| Topic | Finding | Product consequence |
| --- | --- | --- |
| [India] Cost formula under Ind AS 2 | Specific identification for items not ordinarily interchangeable or segregated for projects (claim 15-126); otherwise FIFO or weighted average (claim 15-127); same formula for similar nature and use (claim 15-128) | Gap: the source offers LIFO and per-item methods with no guard; a company reporting under Ind AS 2 needs a restriction or warning |
| [India] Standard and retail cost | Acceptable if results approximate actual cost (claim 15-125, claim 15-129) | Keep evidence that standard cost approximates actual |
| [India] Income-tax | Lower of actual cost or net realisable value (claim 15-130); specific identification, FIFO and weighted average listed (claim 15-132); inventory details and confirmation for standard costing (claim 15-133) | Gap: no net realisable value write-down rule is in the packages |
| [India] Income-tax Act 2025 | General commencement 1 April 2026 (claim 15-220); older notifications continue where consistent (claim 15-250) | Section references must be effective-dated |
| [India] Food labelling | Batch, code or lot number (claim 15-137); manufacture and expiry or use-by dates (claim 15-138); date format rules (claim 15-139, claim 15-278); storage conditions (claim 15-270); non-retail container rules (claim 15-307, claim 15-308, claim 15-322), effective 1 July 2027 amendment (claim 15-306); information by documents or electronic exchange (claim 15-321) | Batch records need lot, manufacture, expiry and storage data printable on labels |
| [India] Drugs | Schedule H, H1, X retail sale needs a prescription (claim 15-246); Schedule X storage and record retention (claim 15-268, claim 15-272); Schedule H1 list changes (claim 15-314, claim 15-323) | Gap: item schedule classification and prescription capture are not in the packages |
| [India] Expired goods returns | Options include credit note, supply by the returner or delivery challan, with ITC consequences (claim 15-142, claim 15-143, claim 15-144, claim 15-218, claim 15-219, claim 15-273, claim 15-274, claim 15-277, claim 15-145) | Gap: expiry-return workflow needs batch, original invoice and tax handling |
| [India] GST item data | HSN code, GST rate and cess (claim 15-151); rate history by effective date (claim 15-117); GST on tax-inclusive MRP (claim 15-118) | Item tax data must be effective-dated |
| [India] Branch transfers | Same GSTIN and different GSTIN branch transfers are treated differently (claim 15-231, claim 15-232, claim 15-275) | Transfers need GSTIN awareness, specified on the documents and tax pages |
| [India] E-way bill | A user asks for in-system e-way bill generation for internal transfers (claim 15-296) | Integration point |
| [India] E-commerce imports | From 1 July 2027 listings of imported products need a country-of-origin filter (claim 15-305) | Item needs country of origin |
| [India] Promotions | Gift and free-sample treatment affects ITC (claim 15-134, claim 15-135, claim 15-248, claim 15-249) | Free quantities need a tax classification |
| [India] Job work returns | ITC-04 tables 5A, 5B, 5C cover returns, losses and wastes (claim 15-147, claim 15-148, claim 15-149) | Job work stock must be traceable; see documents and manufacturing pages |

## 9. What competing products do, and user pain points

All items are from research.

| Product | Behaviour |
| --- | --- |
| ERPNext | Alternate units (claim 15-001); default methods with FIFO initial (claim 15-003); method locks after transactions (claim 15-004); FIFO, LIFO or expiry selection (claim 15-015); reservation entry (claim 15-012); accepted and rejected warehouses (claim 15-018); reorder per warehouse with variant inheritance (claim 15-240) |
| TallyPrime | Price levels and quantity or date breaks (claim 15-022, claim 15-023); unit precision capped at four decimals (claim 15-027); assigned alternate unit cannot change (claim 15-028); many costing methods, average by default, per item (claim 15-029, claim 15-030, claim 15-031); compare closing value across methods (claim 15-032); batches with cost and dates, return tracing (claim 15-037, claim 15-038) |
| BUSY | Many cost methods including last sale and self evaluation (claim 15-041); alternate unit locked after use (claim 15-166); barcode save guard (claim 15-161) |
| Marg ERP | Return near-expiry goods to supplier before expiry (claim 15-046) |
| Vyapar, myBillBook, Swipe | Minimum stock alert and rack location (claim 15-051); batch expiry and alerts (claim 15-056, claim 15-061); serial and IMEI with warranty (claim 15-221); tracking features gated by plan (claim 15-081) |
| Zoho | A negative balance at one location can block closing (claim 15-091); batch and serial API fields (claim 15-106, claim 15-319); batch prices (claim 15-320); API rate limits (claim 15-104) |
| Odoo | Standard, FIFO and average cost (claim 15-110); standard cost not recalculated by operations (claim 15-111); lot-level valuation (claim 15-113); FEFO (claim 15-115); consigned goods excluded from valuation (claim 15-116); periodic or perpetual (claim 15-114) |
| Ginesys | POS control of billing into negative stock (claim 15-076) |

Pain points:
- Whole-number stock units can make conversion factors inaccurate (claim 15-005).
- Estimated or old outbound rates leave value gaps when receipts differ (claim 15-198); zero-rate receipts depress averages (claim 15-199); late correction of negative stock books adjustments (claim 15-204).
- A report alleges false negative stock when reconciliation ignores batch dimensions (claim 15-171).
- Balance updates lagging ledger entries by hours (claim 15-291).
- Profit reports and the ledger disagree because they use different sources (claim 15-201).
- Transfer reports omit movements when voucher series are mistagged (claim 15-156).
- Weak visibility and reconciliation difficulty before adopting a system (claim 15-251); channel and SKU mapping failures (claim 15-191, claim 15-196).

The source's negative-stock switch is reported to exclude serial and batch items from version 15 (claim 15-014). The rules above treat batch balances through a separate permission (E-STK-SERIAL-203); confirm which behaviour the product wants.

## 10. Do not copy without a decision

Each row is behaviour of the source that looks like a defect or accident.

| What the code does | Why doubtful | Rules |
| --- | --- | --- |
| Commitment figures on a balance are read and written without a lock; purchase order reservations in one older flow drop out | Lost updates and missing quantities | (E-STK-LEDGER-016, E-STK-LEDGER-008) |
| A rebuild switches the global negative-stock setting and swallows errors | Affects all concurrent postings and hides failures | (E-STK-LEDGER-018, E-STK-LEDGER-019) |
| The repost time window is widened to 10 hours while related text speaks of 12 | Inconsistent limit | (E-STK-LEDGER-030) |
| A locked closing row is skipped silently when outdating closings | A closing may stay valid wrongly | (E-STK-LEDGER-067) |
| Closing overlap check misses a range that contains an earlier closing | Overlapping closings possible | (E-STK-LEDGER-071) |
| Cancelled closing keeps its old status; restart of a failed revaluation skips validation; rebuilding recreation flips the source document status | Status and validation integrity | (E-STK-LEDGER-109, E-STK-LEDGER-112, E-STK-LEDGER-120) |
| Component lookup uses columns that do not exist; buying price fallback has no ordering | Non-deterministic or failing | (E-STK-LEDGER-312, E-STK-LEDGER-345) |
| Accounting entries are deleted and regenerated during revaluation | Breaks an immutable ledger; the accounting platform of the new product never edits posted entries, so corrections should be reversal and repost | (E-STK-LEDGER-402) |
| A missing bundle leaves the balance unchanged without an error | Silent wrong stock | (E-STK-LEDGER-508) |
| The later-shortage check takes the first negative later balance and rounds only that one | A larger deficit after a negligible first one passes | (E-STK-LEDGER-354) |
| A shortage is raised after intermediate commits; report row order for future shortages is unspecified | Partial state and unstable messages | (E-STK-LEDGER-255, E-STK-LEDGER-267, E-STK-LEDGER-355) |
| Unused functions for shortage and rate calculation remain | Do not treat as behaviour | (E-STK-LEDGER-326, E-STK-LEDGER-357, E-STK-LEDGER-358) |
| Batch name generation can race; counters can be reverted | Duplicate identifiers | (E-STK-SERIAL-012, E-STK-SERIAL-014) |
| Letter case mismatch in a serial check; request-level caching of serial data | Missed matches, stale reads | (E-STK-SERIAL-035, E-STK-SERIAL-043) |
| Batch balance read for the whole warehouse per batch; packed line link never cleared | Performance and stale links | (E-STK-SERIAL-051, E-STK-SERIAL-075) |
| Draft bundles can bypass the batch deficit check; any later reconciliation blocks posting; a loop may not terminate; the 0.01 gap comparison sits on a floating boundary | Control gaps and instability | (E-STK-SERIAL-154, E-STK-SERIAL-165, E-STK-SERIAL-169, E-STK-SERIAL-171) |
| The sales-return batch check never restricts; detaching clears other links; negative-stock switches are ignored by one batch check | Controls that do not act as named | (E-STK-SERIAL-187, E-STK-SERIAL-193, E-STK-SERIAL-200) |
| Availability queries have no status or date filter; back-dated cap uses the end balance, not the minimum; disabled batches can be picked in one path | Over-allocation | (E-STK-SERIAL-242, E-STK-SERIAL-251, E-STK-SERIAL-252, E-STK-SERIAL-257, E-STK-SERIAL-258, E-STK-SERIAL-261) |
| Point of sale lookup quirk; typed rates overwritten with zero; a series without placeholder is accepted on one path | Data loss and naming errors | (E-STK-SERIAL-324, E-STK-SERIAL-327, E-STK-SERIAL-333, E-STK-SERIAL-341) |
| Company restriction filter has gaps | Restricted items may be visible | (E-STK-ITEM-003, E-STK-ITEM-006) |
| Tax row validity judged on today; item details lookup writes to the item master; a bulk price flag update bypasses validation | Back-dated documents and side effects | (E-STK-ITEM-236, E-STK-ITEM-250, E-STK-ITEM-169) |
| A minimum or maximum tax rate check has a quirk; a price list caller passes a wrong argument name; an ancestor query returns nothing | Defects | (E-STK-ITEM-046, E-STK-ITEM-521, E-STK-ITEM-515) |
| Group projected quantity depends on row order; variant unit factor forced to 1; bulk limit of 600 versus a message saying 500; warehouse tree not compacted on delete | Wrong reorder or confusing behaviour | (E-STK-ITEM-281, E-STK-ITEM-284, E-STK-ITEM-465, E-STK-ITEM-197) |

## 11. Open questions

1. Does the new product contain the operational inventory core, or only receive accounting effects from an external system? The accounting platform pages say the latter. This page specifies the core; the owner must decide.
2. How are stock accounting corrections made after revaluation: reversal and repost, or replacement? The source replaces (E-STK-LEDGER-402).
3. Which valuation methods may a company use under its reporting framework, in particular LIFO under Ind AS 2 (claim 15-127)?
4. Should negative stock be allowed at all for serial and batch items? Research (claim 15-014) and the batch permission rules (E-STK-SERIAL-203) need to be reconciled.
5. Batch total quantity refuses a negative total even where batch negative stock is permitted (E-STK-SERIAL-121, E-STK-SERIAL-203). Decide whether both are intended.
6. Is a net realisable value write-down required (claim 15-130)? No rule covers it.
7. Which timezone and clock define today, the posting instant and expiry? The rules compare dates without stating a timezone.
8. Exact decimal or floating arithmetic, and which tolerances at boundaries (E-STK-LEDGER-054, E-STK-SERIAL-171).
9. Whether pooled batch valuation should exist, given it cannot be switched back off (E-STK-ITEM-177).
10. Should a company without a valuation method fall back to FIFO? With a company supplied the source returns an empty method (E-STK-LEDGER-156).
11. Behaviour of expiry-return, drug schedule and food labelling workflows is research only (section 8); no rules exist in these packages.

Not covered by this page: quality inspection and subcontracting rules of the stock control package, stock document lifecycles, reservation, pick lists, putaway, manufacturing documents, pricing rules and tax calculation.

## 12. Traceability

Test hints are suggested checks; where the rules name source tests, up to two are listed.

| Requirement | Rules | Test hint |
| --- | --- | --- |
| INV-R-001 | E-STK-ITEM-032, E-STK-ITEM-456, E-STK-ITEM-033 | Name an item in series mode with a typed code; the typed code is replaced. Source tests: TestItem.test_autoname_series, TestItem.test_rename_attribute_abbr_updates_variant_item_code. |
| INV-R-002 | E-STK-ITEM-033 | An item with two errors reports the earlier one in this order. Source tests: TestItem.test_opening_stock_as_string. |
| INV-R-003 | E-STK-ITEM-094, E-STK-ITEM-095, E-STK-ITEM-096, E-STK-LEDGER-048, E-STK-ITEM-207 | Use an item whose end of life is today; the line is refused. Source tests: TestItem.test_validate_stock_item. |
| INV-R-004 | E-STK-ITEM-035 | Save a customer-supplied item with a non-zero valuation rate; refused. |
| INV-R-005 | E-STK-ITEM-042 | Mark an item with stock history as fixed asset; refused. |
| INV-R-006 | E-STK-ITEM-091, E-STK-ITEM-050, E-STK-ITEM-089, E-STK-ITEM-087, E-STK-ITEM-043 | Turn on batch tracking while the global switch is off; refused. Source tests: TestItem.test_serial_and_batch_flags_blocked_when_not_activated, TestItem.test_non_stock_item_has_no_batch_flags. |
| INV-R-007 | E-STK-ITEM-088 | Switch per-serial valuation off and choose FIFO in one save; refused. |
| INV-R-008 | E-STK-ITEM-084, E-STK-ITEM-085 | Change FIFO to LIFO after a receipt; refused. Change to Moving Average; accepted. Source tests: TestItem.test_customer_provided_flag_is_locked_after_stock_transactions, TestItem.test_maintain_stock_cannot_be_turned_on_after_an_invoice. |
| INV-R-009 | E-STK-ITEM-086 | Switch off with a negative ordered quantity; refused. Source tests: TestItem.test_maintain_stock_cannot_be_turned_off_while_a_sales_order_reserves_it. |
| INV-R-010 | E-STK-ITEM-083 | Change Moving Average to Standard Cost after a receipt; refused. Source tests: TestItemStandardCost.test_valuation_method_change_blocked_with_stock. |
| INV-R-011 | E-STK-ITEM-046, E-STK-ITEM-054, E-STK-ITEM-055, E-STK-ITEM-052, E-STK-ITEM-057, E-STK-ITEM-058, E-STK-ITEM-056 | Add an existing barcode to a second item; refused. Source tests: TestItem.test_add_item_barcode, TestItem.test_reorder_group_change_is_checked. |
| INV-R-012 | E-STK-ITEM-070, E-STK-ITEM-108, E-STK-ITEM-110, E-STK-ITEM-109 | Put another company's warehouse in a default row; refused. Source tests: TestItem.test_item_defaults, TestItem.test_item_default_validations. |
| INV-R-013 | E-STK-ITEM-060, E-STK-ITEM-064, E-STK-ITEM-065, E-STK-ITEM-066, E-STK-ITEM-063, E-STK-ITEM-061, E-STK-ITEM-062, E-STK-ITEM-067, E-STK-ITEM-068, E-STK-ITEM-489 | Merge two items with different stock units; refused. Source tests: TestItem.test_item_cannot_be_merged_into_a_template, TestItem.test_item_can_be_merged_into_a_variant. |
| INV-R-014 | E-STK-LEDGER-156, E-STK-ITEM-031 | Item and company without method, with a company supplied: the result is empty rather than FIFO. Source tests: TestStockLedgerEntry.test_repost_values_dependant_item_with_its_own_valuation_method. |
| INV-R-015 | E-STK-ITEM-045, E-STK-ITEM-048, E-STK-ITEM-079, E-STK-ITEM-078, E-STK-ITEM-049 | Remove a unit that a price uses; refused. Source tests: TestItem.test_erasure_of_old_conversions, TestItem.test_invalid_uom_conversion_factor. |
| INV-R-016 | E-STK-ITEM-103, E-STK-ITEM-104 | Direct record absent, reverse record 0.001: factor 1000. Source tests: TestItem.test_uom_conversion_factor, TestItem.test_uom_conv_base_case. |
| INV-R-017 | E-STK-ITEM-265, E-STK-ITEM-230, E-STK-ITEM-105, E-STK-ITEM-080, E-STK-ITEM-106, E-CTL-STOCK-007 | Variant without own row uses the template's factor. Source tests: TestItem.test_item_uom_conversion_factor_overrides_global_factor, TestItem.test_variant_default_uom_can_use_template_conversion. |
| INV-R-018 | E-STK-ITEM-099, E-STK-ITEM-078 | Change the stock unit of an item with a ledger entry; refused. Source tests: TestItem.test_stock_uom_cannot_change_while_a_work_order_reserves_it, TestItem.test_check_stock_uom_with_bin. |
| INV-R-019 | E-STK-ITEM-072, E-STK-ITEM-073, E-STK-ITEM-461, E-STK-ITEM-081 | Give a variant an attribute the template does not list; refused. Source tests: TestItem.test_item_attribute_change_after_variant, TestItem.test_disabled_attribute_blocks_only_attribute_changes. |
| INV-R-020 | E-STK-ITEM-082, E-STK-ITEM-459 | Create the same size and colour twice; the second is refused. Source tests: TestItem.test_edited_variant_is_checked_for_duplicates_and_range. |
| INV-R-021 | E-STK-ITEM-460, E-STK-ITEM-137, E-STK-ITEM-138, E-STK-ITEM-136 | Range 0 to 10 step 0.5, value 2.3: refused. Source tests: TestItem.test_numeric_range_is_read_per_template, TestItem.test_numeric_attribute_refuses_text. |
| INV-R-022 | E-STK-ITEM-074, E-STK-ITEM-075, E-STK-ITEM-076, E-STK-ITEM-077 | Change a variant's attribute after a receipt; refused. Source tests: TestItem.test_item_attribute_change_after_variant, TestItem.test_stock_exists_against_template_item. |
| INV-R-023 | E-STK-ITEM-071, E-STK-ITEM-457 | Change the template's brand; all variants follow. Source tests: TestItem.test_copy_fields_from_template_to_variants, TestItemVariantSettings.test_template_save_keeps_variant_uom_when_different_uom_allowed. |
| INV-R-024 | E-STK-ITEM-462, E-STK-ITEM-463, E-STK-ITEM-139 | Swap two attribute values; variants keep consistent values. Source tests: TestItem.test_rename_attribute_value_updates_variants, TestItem.test_swapped_attribute_value_renames_update_variants. |
| INV-R-025 | E-STK-ITEM-465 | Request 600 combinations; refused. |
| INV-R-026 | E-STK-ITEM-132, E-STK-ITEM-133, E-STK-ITEM-134 | Stock entry with an unapproved substitute; refused. Source tests: TestItemAlternative.test_item_and_alternative_item_are_mandatory. |
| INV-R-027 | E-STK-ITEM-039, E-STK-ITEM-040, E-STK-ITEM-041, E-STK-ITEM-038 | Serial item without a series and opening quantity: refused. Source tests: TestItem.test_opening_stock_requires_serial_and_batch_settings, TestItem.test_opening_stock_for_batch_without_series. |
| INV-R-028 | E-STK-ITEM-113, E-STK-ITEM-114, E-STK-ITEM-115, E-STK-ITEM-116, E-STK-ITEM-117 | Manual opening on a batch item; refused. Source tests: TestItem.test_opening_stock_as_string, TestItem.test_opening_stock_for_serial_batch. |
| INV-R-029 | E-STK-ITEM-186, E-STK-ITEM-193, E-STK-ITEM-514, E-STK-ITEM-201 | Parent a warehouse under its own child; refused. Source tests: TestWarehouse.test_naming, TestWarehouse.test_parent_warehouse_must_be_group_of_same_company. |
| INV-R-030 | E-STK-ITEM-190, E-STK-ITEM-191, E-STK-ITEM-192, E-STK-ITEM-194, E-STK-ITEM-197, E-STK-ITEM-198 | Disable a warehouse with quantity -1; refused. Source tests: TestWarehouse.test_group_flag_cannot_be_flipped_by_save, TestWarehouse.test_convert_to_group_refused_with_open_orders_or_item_default. |
| INV-R-031 | E-STK-ITEM-195, E-STK-ITEM-278 | Choose a non-transit warehouse as in-transit default; refused. Source tests: TestWarehouse.test_default_in_transit_warehouse_must_be_transit_ledger. |
| INV-R-032 | E-STK-ITEM-188, E-STK-ITEM-189, E-CTL-STOCK-014, E-STK-ITEM-196 | New leaf warehouse with two Stock accounts and no default: refused. Source tests: TestWarehouse.test_warehouse_account_must_be_stock_ledger, TestWarehouse.test_warehouse_account_company_validation. |
| INV-R-033 | E-STK-ITEM-014, E-STK-ITEM-017, E-STK-ITEM-019 | Rename a used dimension; refused. Source tests: TestInventoryDimension.test_validate_inventory_dimension, TestInventoryDimension.test_delete_inventory_dimension. |
| INV-R-034 | E-STK-ITEM-026, E-STK-ITEM-470, E-STK-ITEM-471, E-CTL-STOCK-086, E-CTL-STOCK-087, E-CTL-STOCK-088, E-CTL-STOCK-414 | Stock entry transfer: issue row carries the source value, receipt row the destination value. Source tests: TestInventoryDimension.test_dimension_condition_limits_rows, TestInventoryDimension.test_dimension_condition_reads_field_values_only. |
| INV-R-035 | E-STK-ITEM-027, E-STK-ITEM-469, E-CTL-STOCK-083, E-CTL-STOCK-084, E-CTL-STOCK-085 | Leave a required dimension blank on a receipt line; refused. Source tests: TestInventoryDimension.test_check_mandatory_dimensions, TestInventoryDimension.test_check_mandatory_depends_on_backend. |
| INV-R-036 | E-STK-ITEM-001, E-STK-ITEM-002, E-STK-ITEM-007, E-STK-ITEM-008, E-STK-ITEM-009, E-STK-ITEM-488 | A user of company A opens a company B restricted item; denied. Source tests: TestCompanyRestriction.test_unrestricted_party_ignores_company_permission, TestCompanyRestriction.test_unrestricted_item_is_not_blocked. |
| INV-R-037 | E-STK-ITEM-166, E-STK-ITEM-167, E-STK-ITEM-172, E-STK-ITEM-173, E-STK-ITEM-171 | Change currency of a list with prices; refused. Source tests: TestPriceList.test_currency_cannot_change_while_list_has_prices, TestPriceList.test_selling_cannot_be_removed_while_customer_default. |
| INV-R-038 | E-STK-ITEM-144, E-STK-ITEM-145, E-STK-ITEM-146, E-STK-ITEM-147 | Duplicate dimensions with different rate: refused. Source tests: TestItemPrice.test_dates_validation_error, TestItemPrice.test_invalid_item. |
| INV-R-039 | E-STK-ITEM-252, E-STK-ITEM-255, E-STK-ITEM-257, E-STK-ITEM-247, E-STK-ITEM-248, E-STK-ITEM-260, E-STK-ITEM-271 | Packing quantity 12 and order of 18: that price is not selected. Source tests: TestItemPrice.test_prices_at_date, TestItemPrice.test_prices_at_invalid_date. |
| INV-R-040 | E-STK-ITEM-212, E-STK-ITEM-213, E-STK-ITEM-214 | Delivery from a sales order with locked rate ignores a newer price list. |
| INV-R-041 | E-STK-ITEM-249, E-STK-ITEM-250, E-STK-ITEM-251 | Sell a new item at 120 per box of 10: price stored 12. Source tests: TestStockSettings.test_auto_price_update_keeps_other_customer_price. |
| INV-R-042 | E-STK-ITEM-227, E-STK-ITEM-232, E-STK-ITEM-235, E-STK-ITEM-243, E-STK-ITEM-245, E-STK-ITEM-246, E-STK-ITEM-237, E-STK-ITEM-238, E-STK-ITEM-239, E-STK-ITEM-240 | Variant without tax rows takes the template's. Source tests: TestItem.test_item_tax_template, TestItem.test_item_follows_item_group_tax_changes. |
| INV-R-043 | E-STK-ITEM-279, E-STK-ITEM-280, E-STK-ITEM-281, E-STK-ITEM-282 | Level 10, quantity 5, projected 2: requested 5 + 8 = 13. Source tests: TestStockEntry.test_auto_material_request, TestMaterialRequest.test_variant_without_reorder_levels_is_reordered_from_its_template. |
| INV-R-044 | E-STK-ITEM-283, E-STK-ITEM-284, E-STK-ITEM-285, E-STK-ITEM-286, E-STK-ITEM-090 | One failing request still lets the others submit. Source tests: TestStockEntry.test_auto_reorder_level_with_lead_time_days, TestMaterialRequest.test_reorder_mail_goes_to_the_company_and_shows_stock_qty. |
| INV-R-045 | E-STK-ITEM-119, E-STK-ITEM-120, E-STK-ITEM-121, E-STK-ITEM-122, E-STK-ITEM-123, E-STK-ITEM-051 | Series with no prefix before the counter; refused. Source tests: TestItem.test_faulty_serial_and_batch_series_are_rejected, TestItem.test_valid_serial_and_batch_series_are_accepted. |
| INV-R-046 | E-STK-ITEM-149, E-STK-ITEM-150, E-STK-ITEM-151, E-STK-ITEM-152, E-STK-ITEM-153, E-STK-ITEM-154, E-STK-ITEM-155, E-STK-ITEM-156, E-STK-ITEM-158, E-STK-ITEM-159, E-STK-ITEM-157, E-STK-ITEM-479 | Second standard cost dated before the latest movement; refused. Source tests: TestItemStandardCost.test_only_for_standard_cost_items, TestItemStandardCost.test_future_effective_date_blocked. |
| INV-R-047 | E-STK-LEDGER-050 | Try to cancel one ledger entry; refused. |
| INV-R-048 | E-CTL-STOCK-076, E-CTL-STOCK-446, E-CTL-STOCK-384 | Post then cancel; net quantity is zero. |
| INV-R-049 | E-STK-LEDGER-048, E-STK-LEDGER-049, E-STK-SERIAL-300 | Receipt of a batch item without a bundle; refused. Source tests: TestSerialandBatchBundle.test_auto_created_serial_bundle_is_inserted_once, TestSerialandBatchBundle.test_auto_create_serial_and_batch_bundle_for_outward_for_batch_item. |
| INV-R-050 | E-STK-LEDGER-052, E-STK-LEDGER-053, E-STK-LEDGER-039, E-CTL-STOCK-386 | Freeze to 31 March, post on 31 March without role: refused. Source tests: TestRepostItemValuation.test_repost_refused_inside_stock_freeze, TestStockLedgerEntry.test_back_dated_entry_not_allowed. |
| INV-R-051 | E-STK-LEDGER-066, E-STK-LEDGER-240, E-CTL-STOCK-435 | Cancel a voucher inside a closed stock period; refused. Source tests: TestStockClosingEntryDates.test_reposting_ignores_completed_draft_closing, TestStockClosingEntryDates.test_backdated_entry_before_open_closing_is_reposted. |
| INV-R-052 | E-STK-LEDGER-242, E-STK-LEDGER-243, E-CTL-STOCK-426 | Post one minute before the revaluation; refused. Source tests: TestItemStandardCost.test_entries_before_revaluation_time_and_their_cancellation_blocked, TestItemStandardCost.test_cancelling_movement_at_revaluation_time_is_blocked. |
| INV-R-053 | E-STK-LEDGER-236, E-STK-LEDGER-237 | Back-date before an adjustment entry; refused. |
| INV-R-054 | E-STK-LEDGER-359 | Item switch on, global off: negative allowed. Source tests: TestStockLedgerEntry.test_negative_fifo_valuation. |
| INV-R-055 | E-STK-LEDGER-288, E-STK-LEDGER-327, E-STK-LEDGER-328 | Issue 11 from 10: refused with the shortfall. Source tests: TestStockLedgerEntry.test_repost_values_dependant_item_with_its_own_valuation_method, TestStockLedgerEntry.test_negative_qty_with_precision. |
| INV-R-056 | E-STK-LEDGER-353, E-STK-LEDGER-354, E-STK-LEDGER-355, E-STK-LEDGER-356 | Back-date an issue that leaves a later balance at -1; refused. Source tests: TestStockLedgerEntry.test_future_negative_qty_with_precision, TestStockLedgerEntry.test_one_unit_shortfall_at_precision_is_negative_stock. |
| INV-R-057 | E-STK-LEDGER-014, E-STK-LEDGER-147, E-STK-LEDGER-006, E-STK-LEDGER-007, E-STK-LEDGER-390 | Delete all entries; balance is zero. Source tests: TestBin.test_concurrent_inserts, TestBin.test_index_exists. |
| INV-R-058 | E-STK-LEDGER-008, E-STK-LEDGER-020, E-STK-LEDGER-021, E-STK-LEDGER-022, E-STK-LEDGER-023, E-STK-LEDGER-024, E-STK-LEDGER-025 | Order 10, receive 4: ordered shows 6. |
| INV-R-059 | E-STK-LEDGER-009, E-STK-LEDGER-015, E-STK-ITEM-499 | Actual 10, ordered 5, reserved 3: projected 12. Source tests: TestBin.test_repost_recomputes_projected_qty, TestBin.test_update_bin_qty_keeps_stock_movement_after_read. |
| INV-R-060 | E-STK-LEDGER-290, E-STK-LEDGER-291, E-STK-LEDGER-292, E-STK-LEDGER-509 | A Standard Cost item with a bundle uses the standard rate. Source tests: TestStockLedgerEntry.test_batchwise_item_valuation_fifo, TestStockLedgerEntry.test_batchwise_item_valuation_moving_average. |
| INV-R-061 | E-STK-LEDGER-286, E-STK-LEDGER-287, E-STK-LEDGER-390 | Rate 50, quantity 4: value 200. |
| INV-R-062 | E-STK-LEDGER-320, E-STK-LEDGER-292 | See worked example 2. Source tests: TestRepostItemValuation.test_repost_multi_line_moving_average_return, TestStockLedgerEntry.test_purchase_return_valuation_reposting. |
| INV-R-063 | E-STK-LEDGER-321 | Stock -5 at rate 10, receive 2 at 20: rate stays 10. Source tests: TestStockLedgerEntry.test_negative_stock_fallback_rate_ignores_later_entries. |
| INV-R-064 | E-STK-LEDGER-056, E-STK-LEDGER-322, E-STK-LEDGER-057, E-STK-LEDGER-058, E-STK-LEDGER-059, E-STK-LEDGER-054 | See worked example 1. Source tests: TestStockLedgerEntry.test_negative_fifo_valuation, TestStockLedgerEntry.test_purchase_return_valuation_reposting. |
| INV-R-065 | E-STK-LEDGER-323 | Empty the stock; a zero layer remains. Source tests: TestStockLedgerEntry.test_fifo_rate_survives_a_balance_below_qty_precision, TestStockLedgerEntry.test_queue_rate_for_small_leftover. |
| INV-R-066 | E-STK-LEDGER-293, E-STK-LEDGER-294 | Last issue empties stock: value exactly 0. Source tests: TestStockLedgerEntry.test_zero_quantity_clears_residual_stock_value, TestStockLedgerEntry.test_fifo_rate_survives_a_balance_below_qty_precision. |
| INV-R-067 | E-STK-LEDGER-341, E-STK-LEDGER-342, E-STK-LEDGER-343, E-STK-LEDGER-344, E-STK-LEDGER-345, E-STK-LEDGER-511, E-STK-LEDGER-325, E-CTL-STOCK-008 | Issue an item with no history and no item rate under perpetual inventory; refused. Source tests: TestStockLedgerEntry.test_batchwise_item_valuation_fifo, TestStockLedgerEntry.test_negative_stock_fallback_rate_ignores_later_entries. |
| INV-R-068 | E-STK-LEDGER-289, E-STK-LEDGER-306, E-STK-LEDGER-512, E-STK-LEDGER-361 | Transfer at cost 40 with no extra cost arrives at 40. Source tests: TestRepostItemValuation.test_repost_recalculates_transfer_with_additional_cost_once, TestStockLedgerEntry.test_transfer_invariants. |
| INV-R-069 | E-STK-LEDGER-308, E-STK-LEDGER-309 | Consume 1000, add 100, by-product 200: main output receives 900. Source tests: TestStockLedgerEntry.test_fifo_multi_item_repack_consumption, TestStockLedgerEntry.test_fifo_dependent_consumption. |
| INV-R-070 | E-STK-LEDGER-484, E-STK-LEDGER-312, E-STK-SERIAL-156 | Net 1000, tax 180, freight 70, 10 units: rate 125. Source tests: TestRepostItemValuation.test_recalculate_valuation_rate_for_purchase_receipt. |
| INV-R-071 | E-STK-LEDGER-414, E-CTL-STOCK-389, E-STK-LEDGER-311, E-STK-LEDGER-415, E-STK-LEDGER-416, E-CTL-STOCK-071, E-CTL-STOCK-073 | Return 2 of a sale that cost 50 each: value 100 comes back. Source tests: TestStockLedgerEntry.test_purchase_return_valuation_reposting, TestStockLedgerEntry.test_sales_return_valuation_reposting. |
| INV-R-072 | E-STK-LEDGER-422, E-STK-LEDGER-423, E-STK-LEDGER-424, E-STK-LEDGER-425, E-STK-LEDGER-507, E-STK-ITEM-447, E-STK-ITEM-448 | 2.345 to 2 places under commercial rounding gives 2.35. Source tests: TestStockLedgerEntry.test_negative_qty_with_precision. |
| INV-R-073 | E-STK-LEDGER-346, E-STK-LEDGER-347, E-STK-LEDGER-348, E-STK-LEDGER-349, E-STK-LEDGER-350, E-STK-LEDGER-351, E-STK-LEDGER-352, E-STK-LEDGER-418, E-STK-LEDGER-419, E-CTL-STOCK-124, E-CTL-STOCK-125, E-CTL-STOCK-166 | Insert an earlier receipt; all later balances rise by its quantity. Source tests: TestStockLedgerEntry.test_update_qty_in_future_sle_shifts_same_timestamp_later_entry, TestStockLedgerEntry.test_cancel_first_of_two_same_timestamp_entries. |
| INV-R-074 | E-STK-LEDGER-095, E-STK-LEDGER-096, E-STK-LEDGER-097, E-STK-LEDGER-098, E-STK-LEDGER-099, E-STK-LEDGER-101, E-STK-LEDGER-103, E-STK-LEDGER-105, E-STK-LEDGER-503, E-STK-LEDGER-100 | Request a date on the period end; refused. Source tests: TestRepostItemValuation.test_repost_refused_inside_stock_freeze, TestRepostItemValuation.test_recalculate_valuation_rate_for_purchase_receipt. |
| INV-R-075 | E-STK-LEDGER-108, E-STK-LEDGER-134, E-STK-LEDGER-111, E-STK-LEDGER-129, E-STK-LEDGER-132, E-STK-LEDGER-135, E-STK-LEDGER-115, E-STK-LEDGER-116, E-STK-LEDGER-117, E-STK-LEDGER-118, E-STK-LEDGER-253 | Two requests for one pair; the later one is Skipped. Source tests: TestRepostItemValuation.test_prevention_of_cancelled_transaction_riv, TestRepostItemValuation.test_parallel_reposting_excludes_items_with_active_jobs. |
| INV-R-076 | E-STK-LEDGER-124, E-STK-LEDGER-112, E-STK-LEDGER-255, E-STK-LEDGER-270 | Kill a run midway; resume continues from the checkpoint. Source tests: TestRepostItemValuation.test_restart_only_failed_reposts, TestRepostItemValuation.test_restart_checks_the_saved_status. |
| INV-R-077 | E-STK-LEDGER-272, E-STK-LEDGER-273, E-STK-LEDGER-274, E-STK-LEDGER-275, E-STK-LEDGER-276 | A replay over unchanged history terminates early. |
| INV-R-078 | E-STK-LEDGER-296, E-STK-LEDGER-399, E-STK-LEDGER-400, E-STK-LEDGER-401, E-STK-LEDGER-402 | Change a receipt rate; the delivery's cost entry is updated. Source tests: TestStockLedgerEntry.test_dependent_gl_entry_reposting, TestRepostItemValuation.test_gl_repost_progress. |
| INV-R-079 | E-STK-LEDGER-249, E-CTL-STOCK-427, E-STK-LEDGER-245 | Cancel while revaluation runs; refused. Source tests: TestStockLedgerEntry.test_transfer_after_cancel_with_pending_repost, TestStockLedgerEntry.test_fifo_transfer_after_cancel_with_pending_repost. |
| INV-R-080 | E-STK-LEDGER-069, E-STK-LEDGER-070, E-STK-LEDGER-071, E-STK-LEDGER-076, E-STK-LEDGER-077, E-STK-LEDGER-078, E-STK-LEDGER-080, E-STK-LEDGER-081, E-STK-LEDGER-072, E-STK-LEDGER-073, E-STK-LEDGER-074, E-STK-LEDGER-075, E-STK-LEDGER-079 | Back-date into a completed closing: it becomes Outdated. Source tests: TestStockClosingEntryDates.test_future_to_date_is_rejected, TestStockClosingEntryDates.test_from_date_follows_previous_closing. |
| INV-R-081 | E-STK-LEDGER-082, E-STK-LEDGER-083, E-STK-LEDGER-085, E-STK-SERIAL-093, E-STK-SERIAL-094, E-STK-LEDGER-067, E-STK-LEDGER-241 | Report from a closing equals report from full history. Source tests: TestStockClosingBalance.test_closing_stores_stock_value_and_valuation_rate, TestStockClosingBalance.test_fifo_queue_consumes_lots_in_order. |
| INV-R-082 | E-CTL-STOCK-017, E-CTL-STOCK-051, E-CTL-STOCK-053, E-CTL-STOCK-052, E-CTL-STOCK-013, E-CTL-STOCK-014, E-CTL-STOCK-015, E-CTL-STOCK-184, E-CTL-STOCK-063, E-CTL-STOCK-064, E-CTL-STOCK-065, E-CTL-STOCK-054, E-CTL-STOCK-055, E-CTL-STOCK-056, E-CTL-STOCK-057 | Receipt of 100 debits inventory 100 and credits the offset 100. Source tests: TestExpensesAddedToStock.test_material_receipt_books_expenses_added_to_stock. |
| INV-R-083 | E-STK-ITEM-480, E-STK-ITEM-485 | Opening reconciliation against an expense account; refused. Source tests: TestItemStandardCost.test_rate_change_revalues_on_hand_stock, TestItemStandardCost.test_cancel_reverses_revaluation. |
| INV-R-084 | E-CTL-STOCK-016, E-CTL-STOCK-385 | Cancel a receipt; accounting nets to zero. |
| INV-R-085 | E-STK-ITEM-481, E-STK-ITEM-482 | Count equals balance and rate: refused as no change. Source tests: TestItemStandardCost.test_rate_change_revalues_on_hand_stock, TestItemStandardCost.test_opening_reconciliation_creates_standard_cost. |
| INV-R-086 | E-STK-SERIAL-001, E-STK-SERIAL-015, E-STK-SERIAL-011, E-STK-SERIAL-012, E-STK-SERIAL-013 | Create a batch with no id on an item without automatic creation; refused. Source tests: TestBatch.test_item_has_batch_enabled, TestBatch.test_batch_name_with_naming_series. |
| INV-R-087 | E-STK-SERIAL-018, E-STK-SERIAL-019 | Manufactured 1 March, shelf life 30: expiry 31 March. Source tests: TestBatch.test_auto_created_batch_expiry_counts_from_receipt_date, TestBatch.test_batch_with_only_expiry_date_cannot_expire_before_manufacturing. |
| INV-R-088 | E-STK-SERIAL-017 | Turn the pooling setting on; old batches keep individual valuation. Source tests: TestBatch.test_basic_batch_wise_valuation, TestBatch.test_update_batch_properties. |
| INV-R-089 | E-CTL-STOCK-019, E-CTL-STOCK-020, E-CTL-STOCK-021, E-CTL-STOCK-022, E-CTL-STOCK-188, E-STK-SERIAL-316, E-STK-SERIAL-317 | Issue an expired batch on a delivery: refused; on a material issue: allowed. Source tests: TestBatch.test_expired_batch_of_serial_item_can_be_transferred, TestBatch.test_disabled_batch_cannot_be_issued. |
| INV-R-090 | E-STK-SERIAL-121, E-STK-LEDGER-447, E-CTL-STOCK-089, E-STK-SERIAL-020 | Cancel a receipt whose batch was consumed; refused. Source tests: TestBatch.test_batch_negative_stock_error, TestBatch.test_total_batch_qty. |
| INV-R-091 | E-STK-SERIAL-201, E-STK-SERIAL-203, E-STK-SERIAL-204, E-CTL-STOCK-049, E-STK-SERIAL-334 | Back-date an issue so a later balance is -1; refused. Source tests: TestSerialandBatchBundle.test_auto_cancel_serial_and_batch, TestSerialandBatchBundle.test_cancelling_backdated_inward_cannot_make_future_batch_stock_negative. |
| INV-R-092 | E-STK-SERIAL-154 | Submit an issue exceeding the batch balance; refused. Source tests: TestBatch.test_batch_negative_stock_error. |
| INV-R-093 | E-STK-SERIAL-023, E-STK-SERIAL-024, E-STK-SERIAL-025, E-STK-SERIAL-326, E-STK-SERIAL-327 | Split 4 of 10 at rate 25: new batch has 4 at 100 total. Source tests: TestBatch.test_split_batch_keeps_source_dates_and_parent, TestBatch.test_split_batch_moves_the_serial_nos_of_a_serial_and_batch_item. |
| INV-R-094 | E-STK-SERIAL-003, E-STK-SERIAL-004 | Duplicate serial name; refused. |
| INV-R-095 | E-STK-SERIAL-031, E-STK-SERIAL-032, E-STK-SERIAL-035 | Edit warehouse on a serial form; refused. Source tests: TestSerialNo.test_cannot_create_direct, TestSerialNo.test_stock_managed_fields_cannot_be_edited. |
| INV-R-096 | E-STK-SERIAL-058, E-STK-SERIAL-059 | Deliver a serial: Delivered; cancel: Active again. Source tests: TestSerialNo.test_cancelled_stock_reconciliation_marks_serials_inactive, TestSerialNo.test_purchase_return_marks_serial_inactive. |
| INV-R-097 | E-STK-SERIAL-078, E-STK-SERIAL-079, E-STK-SERIAL-033, E-STK-SERIAL-034 | Delivery of a 365 day warranty item sets expiry one year later. Source tests: TestSerialNo.test_purchase_return_marks_serial_inactive, TestSerialNo.test_inter_company_transfer. |
| INV-R-098 | E-STK-SERIAL-077, E-STK-SERIAL-080 | Reconcile an older date; the serial keeps its latest location. Source tests: TestSerialNo.test_cancelled_stock_reconciliation_marks_serials_inactive, TestSerialNo.test_purchase_return_marks_serial_inactive. |
| INV-R-099 | E-STK-SERIAL-199, E-STK-SERIAL-202 | Cancel the receipt; the source is cleared. Source tests: TestSerialandBatchBundle.test_reference_voucher_on_cancel. |
| INV-R-100 | E-STK-SERIAL-116, E-STK-SERIAL-117, E-STK-SERIAL-118, E-STK-SERIAL-322, E-STK-SERIAL-320, E-STK-SERIAL-342 | Receive 3 units: three consecutive numbers. Source tests: TestSerialNo.test_serial_no_series_with_fieldname, TestSerialandBatchBundle.test_auto_created_serial_bundle_is_inserted_once. |
| INV-R-101 | E-STK-SERIAL-125, E-STK-SERIAL-180, E-STK-SERIAL-181, E-STK-SERIAL-182, E-STK-SERIAL-183, E-STK-SERIAL-184, E-STK-SERIAL-185 | Repeat a serial in one bundle; refused. Source tests: TestSerialandBatchBundle.test_serial_and_batch_item_refuses_a_batch_of_another_item, TestSerialandBatchBundle.test_batch_not_belong_to_serial_no. |
| INV-R-102 | E-STK-SERIAL-149, E-STK-SERIAL-170, E-STK-SERIAL-171, E-STK-SERIAL-067 | Line 10, bundle 9.98; refused. Source tests: TestSerialandBatchBundleLogic.test_calculate_total_qty_normalizes_and_signs. |
| INV-R-103 | E-STK-SERIAL-195, E-STK-SERIAL-196, E-STK-SERIAL-197, E-STK-SERIAL-163, E-STK-SERIAL-162, E-STK-SERIAL-312, E-CTL-STOCK-010, E-STK-SERIAL-073, E-STK-SERIAL-313, E-STK-SERIAL-314, E-CTL-STOCK-004, E-CTL-STOCK-005 | Attach a posted bundle to a new draft; refused. Source tests: TestSerialandBatchBundleLogic.test_voucher_no_is_mandatory, TestSerialandBatchBundle.test_bundle_cannot_be_submitted_apart_from_its_voucher. |
| INV-R-104 | E-STK-SERIAL-131, E-STK-SERIAL-132, E-STK-SERIAL-134, E-STK-SERIAL-128, E-STK-SERIAL-133 | Receive a serial that is already in stock; refused. Source tests: TestSerialandBatchBundleLogic.test_serial_validation_reads_only_requested_serial_nos, TestSerialandBatchBundle.test_same_new_serial_on_two_rows_of_one_receipt_is_refused. |
| INV-R-105 | E-STK-SERIAL-164, E-STK-SERIAL-165, E-STK-SERIAL-166, E-STK-SERIAL-200 | Cancel a receipt whose serial was delivered; refused. Source tests: TestSerialandBatchBundle.test_serial_availability_at_posting_cutoff, TestSerialandBatchBundle.test_cancelling_backdated_inward_cannot_make_future_batch_stock_negative. |
| INV-R-106 | E-STK-SERIAL-061, E-STK-SERIAL-068, E-STK-LEDGER-429, E-STK-SERIAL-064 | Receive a batch item with automatic creation off and no batch; refused. Source tests: TestSerialandBatchBundle.test_auto_created_serial_bundle_is_inserted_once, TestSerialandBatchBundle.test_auto_create_serial_and_batch_bundle_for_outward_for_batch_item. |
| INV-R-107 | E-STK-SERIAL-236, E-STK-SERIAL-241, E-STK-SERIAL-256, E-STK-SERIAL-260, E-STK-SERIAL-261, E-STK-SERIAL-251, E-STK-SERIAL-252, E-STK-SERIAL-255, E-STK-SERIAL-237, E-STK-SERIAL-248, E-STK-SERIAL-258, E-STK-SERIAL-259 | Expiry picking takes the earliest expiry first. Source tests: TestSerialandBatchBundle.test_expiry_picks_serials_of_the_batch_that_expires_first, TestBatch.test_backdated_delivery_picks_a_batch_that_expired_after_its_posting_date. |
| INV-R-108 | E-STK-SERIAL-074, E-STK-SERIAL-075, E-STK-SERIAL-191, E-STK-SERIAL-209 | Cancel a POS consolidation; the shared bundle stays. Source tests: TestSerialandBatchBundle.test_auto_cancel_serial_and_batch, TestSerialandBatchBundle.test_cancel_marks_bundle_entries_cancelled_by_parent. |
| INV-R-109 | E-STK-SERIAL-085, E-STK-SERIAL-086, E-STK-SERIAL-044, E-STK-SERIAL-045, E-STK-SERIAL-304, E-STK-LEDGER-509 | Two serials bought at 10 and 12; issuing the second costs 12. Source tests: TestSerialandBatchBundle.test_inward_outward_serial_valuation, TestSerialandBatchBundle.test_outward_serial_valued_at_latest_inward_rate_in_warehouse. |
| INV-R-110 | E-STK-SERIAL-092, E-STK-SERIAL-095, E-STK-SERIAL-096, E-STK-SERIAL-097, E-STK-SERIAL-093, E-STK-SERIAL-094 | Batch A at 10 and batch B at 20 keep their own rates. Source tests: TestSerialandBatchBundle.test_inward_outward_batch_valuation, TestSerialandBatchBundle.test_old_batch_valuation. |
| INV-R-111 | E-STK-SERIAL-049, E-STK-SERIAL-053, E-STK-SERIAL-054, E-STK-SERIAL-055, E-STK-SERIAL-056, E-STK-SERIAL-139, E-STK-SERIAL-158, E-STK-LEDGER-363 | Pooled batch with drained pool is issued at the fallback rate. Source tests: TestSerialandBatchBundle.test_old_moving_avg_item_with_without_batchwise_valuation, TestSerialandBatchBundle.test_moving_avg_item_with_mixed_batchwise_valuation. |
| INV-R-112 | E-STK-SERIAL-113, E-STK-SERIAL-157, E-STK-SERIAL-172, E-STK-SERIAL-173, E-STK-SERIAL-174, E-STK-SERIAL-175 | Transfer a serial with 5 extra cost per unit; incoming rate is source rate plus 5. Source tests: TestSerialandBatchBundle.test_transfer_saves_entry_rates_with_one_update_per_rate, TestSerialandBatchBundle.test_amended_material_receipt_rate_after_batch_selection. |
| INV-R-113 | E-STK-SERIAL-137, E-STK-SERIAL-138, E-STK-SERIAL-141, E-STK-SERIAL-142, E-STK-SERIAL-186, E-STK-SERIAL-187, E-STK-SERIAL-188, E-STK-SERIAL-189 | Return a serial that was not delivered; refused. Source tests: TestSerialandBatchBundle.test_purchase_return_uses_item_valuation_method_when_disabled, TestSerialandBatchBundle.test_purchase_return_uses_serial_rate_when_enabled. |
| INV-R-114 | E-STK-SERIAL-307, E-STK-SERIAL-100, E-STK-SERIAL-338 | Manufactured batch receives consumed cost. Source tests: TestBatch.test_batch_split. |
| INV-R-115 | E-CTL-STOCK-097 | Receipt into a group warehouse; refused. |
| INV-R-116 | E-CTL-STOCK-003 | Two errors report the earlier. |
| INV-R-117 | E-CTL-STOCK-023, E-STK-SERIAL-335, E-CTL-STOCK-024, E-CTL-STOCK-025, E-CTL-STOCK-026, E-CTL-STOCK-048 | Text "A, B" yields two serials. |
| INV-R-118 | E-CTL-STOCK-121, E-CTL-STOCK-123, E-STK-LEDGER-148 | Two concurrent issues cannot both take the last unit. |
| INV-R-119 | E-CTL-STOCK-108, E-CTL-STOCK-110, E-CTL-STOCK-111, E-CTL-STOCK-112, E-CTL-STOCK-113, E-CTL-STOCK-114, E-CTL-STOCK-115, E-CTL-STOCK-119, E-CTL-STOCK-428 | Receipt earlier than dispatch; refused. |
| INV-R-120 | E-CTL-STOCK-090, E-CTL-STOCK-091, E-CTL-STOCK-092, E-CTL-STOCK-093, E-CTL-STOCK-186 | Issue reserved batch quantity to another order; refused. |
