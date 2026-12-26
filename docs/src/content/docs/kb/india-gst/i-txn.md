---
title: "GST on transactions: validation, tax determination, ineligible credit and overrides"
description: "What the resilient-tech/india-compliance code does in this area: entities, flows, calculations, postings and settings, with links to every rule."
sidebar:
  order: 1
pagefind: true
---

:::note[Where this comes from]
Digested from `resilient-tech/india-compliance` at commit `e5fa88154747` (7,102 lines of logic in 27 files). **331 rules**, each citing the code it describes.

Mechanical check: **pass**. Line-by-line re-read: **done**. Independent audit after the re-read: **27 of 30** sampled rules judged fully faithful, 0 high-severity findings; the findings were then corrected. Treat every rule as a claim to confirm against the linked code before relying on it.
:::


## Purpose and scope

This chapter describes the India Compliance version-16 checkout at `e5fa881547471e1e668e6c1298310ec408e62948`, reviewed on 26 December 2026. It covers how a transaction gets its GST treatment, which taxes can be charged, how input tax credit (ITC) changes cost and how paid advances are reconciled. It also covers the shared input to e-invoice and e-waybill generation. The rules describe the pinned implementation, including its exceptions. They do not establish what a taxpayer is legally obliged to do.

Start by separating three decisions. **Registration** determines whether ordinary checks run. **Scope** can exclude a registered transaction. **Tax treatment** determines how each item is reported. An opening invoice can be excluded while retaining its tax rows. An import can be taxable without a GST row. A payment can have a place of supply without getting a template. See [I-TXN-040](/kb/rules/i-txn-1/#i-txn-040) to [I-TXN-044](/kb/rules/i-txn-1/#i-txn-044), [I-TXN-083](/kb/rules/i-txn-1/#i-txn-083) and [I-TXN-099](/kb/rules/i-txn-1/#i-txn-099).

The source checklist contains 27 server files, no client scripts and no new document schemas. The catalog also records form behaviour from the browser scripts wired to these functions (see Browser behaviour); much of it has no server counterpart or differs from the server. The records below belong to the surrounding applications. The JSONL catalog gives the conditions, algorithms, failure paths and source ranges for each numbered rule.

## Entities

| Entity | Represents | Key data | Relations | Lifecycle flags |
|---|---|---|---|---|
| Company, Customer, Supplier | Registered parties | GSTIN, category, PAN | Linked Address records, default accounts | Country change, import, new record |
| Address | A registration at a location | Country, state, postal code, registration | Dynamic links to parties | Previous registration, primary and shipping flags |
| GST Settings, Tax Category | Account configuration and geographic scenarios | Account groups, interstate and reverse charge flags | Company and tax templates | Enabled, selected companies, India Compliance default |
| Item, GST HSN Code, Item Tax Template | Classification, rates and component accounts | HSN/SAC, treatment, rate, effective date and rate limits | Item group and tax template details | Sales item, disabled template |
| Quotation, Sales Order, Delivery Note, Sales Invoice, POS Invoice | Sales side | Billing registration, supply destination, item and tax tables | Customer and shipping links | Opening, exclusion, return, debit note, submission |
| Supplier Quotation, Purchase Order, Purchase Receipt, Purchase Invoice | Buying side | Supplier registration, billing link, reverse charge, credit reason | Supplier, linked receipts, GST Inward Supply | Return, update stock, claim and reconciliation status |
| Bill of Entry, Landed Cost Voucher | Import valuation | Invoice detail, declared taxes, applicable charges | Purchase Invoice Item and customs detail | Pending quantity, submission and cancellation |
| Payment Entry, Payment Entry Reference, Payment Reconciliation, Unreconcile Payment | Advances and their allocations | Party currency, included taxes, allocations, outstanding balance | Sales Invoice or Journal Entry and voucher detail | Submitted reference, delinked payment row |
| GL Entry, Payment Ledger Entry, Journal Entry | Accounting evidence | Account, component, party, cost center, currency legs | Voucher, detail and against voucher | Cancelled, delinked, immutable ledger |
| Subcontracting Order, Subcontracting Receipt, Subcontracting Inward Order | Work and material flows | Original references, material rates, consumed and produced quantities | Purchase orders and Stock Entry | Return and customer-provided flags |
| Stock Entry, Asset Movement | Movement under a waybill | Purpose, billing and shipping roles, item or asset values | Asset, warehouse and order details | Return or receipt direction |
| GSTIN, GST Return Log, e-Invoice Log, e-Waybill Log | Registration and portal history | Status dates, filing period, acknowledgement and creation times | Registration or electronic number | Filed, stale, cancelled, retry |

## Lifecycle and states

The event map below resolves the document events, virtual resolvers, dashboard replacements, method replacement and India regional overrides from the extracted hooks and `india_compliance/hooks.py`. A draft has status zero, a submitted document one and a cancelled document two. Some functions check these values directly. Others rely on dispatch at the correct event. An explicit false return from shared validation tells the enclosing handler to stop. It need not indicate an exception.

### Document events

| Document | Trigger and action | Rules |
|---|---|---|
| Company | Validate party data. On update install fixtures only for a flagged change to India. On trash clear singleton selections and company settings. | [I-TXN-001](/kb/rules/i-txn-1/#i-txn-001) to [I-TXN-007](/kb/rules/i-txn-1/#i-txn-007), [I-TXN-016](/kb/rules/i-txn-1/#i-txn-016) to [I-TXN-025](/kb/rules/i-txn-1/#i-txn-025), [I-TXN-258](/kb/rules/i-txn-3/#i-txn-258) to [I-TXN-261](/kb/rules/i-txn-3/#i-txn-261) |
| Customer and Supplier | Validate registration, category, PAN and references to a replaced registration. Supplier runs transporter and tax-category checks first. After insertion create an address from the special first line. | [I-TXN-001](/kb/rules/i-txn-1/#i-txn-001) to [I-TXN-008](/kb/rules/i-txn-1/#i-txn-008), [I-TXN-013](/kb/rules/i-txn-1/#i-txn-013) to [I-TXN-015](/kb/rules/i-txn-1/#i-txn-015) |
| Address | Validate registration and category, country, state and postal code, then discover records sharing the old number. On update promote eligible linked parties. | [I-TXN-001](/kb/rules/i-txn-1/#i-txn-001) to [I-TXN-004](/kb/rules/i-txn-1/#i-txn-004), [I-TXN-006](/kb/rules/i-txn-1/#i-txn-006), [I-TXN-009](/kb/rules/i-txn-1/#i-txn-009) to [I-TXN-012](/kb/rules/i-txn-1/#i-txn-012) |
| Email Template | After rename redirect the reconciliation default. On trash clear it. | [I-TXN-035](/kb/rules/i-txn-1/#i-txn-035) |
| Fee Category, Clinical Procedure Template, Observation Template, Therapy Type, Healthcare Service Unit Type, Therapy Plan Template, Medication Linked Item | Before insert and before validation pass the HSN to the next item through request state. | [I-TXN-028](/kb/rules/i-txn-1/#i-txn-028) |
| Tax Category, Item, Item Tax Template, GL Entry, Journal Entry | Validate default uniqueness, item classification, template rates, ledger registration and journal registration respectively. | [I-TXN-027](/kb/rules/i-txn-1/#i-txn-027), [I-TXN-029](/kb/rules/i-txn-1/#i-txn-029) to [I-TXN-034](/kb/rules/i-txn-1/#i-txn-034), [I-TXN-036](/kb/rules/i-txn-1/#i-txn-036) to [I-TXN-039](/kb/rules/i-txn-1/#i-txn-039) |
| All nine ordinary sales and buying types in the entities table | Run shared preparation before validation. Quotations, orders and POS Invoice call shared validation directly. The two invoices, receipt and delivery handlers add their own checks. | [I-TXN-040](/kb/rules/i-txn-1/#i-txn-040) to [I-TXN-078](/kb/rules/i-txn-1/#i-txn-078), [I-TXN-091](/kb/rules/i-txn-1/#i-txn-091) to [I-TXN-110](/kb/rules/i-txn-1/#i-txn-110) |
| Sales Order, Purchase Order, both ordinary invoices, Delivery Note and Purchase Receipt | After mapping, reconsider scope, remove excluded GST, refresh cross-direction data and copy transport data from qualifying sources. | [I-TXN-114](/kb/rules/i-txn-1/#i-txn-114) to [I-TXN-116](/kb/rules/i-txn-1/#i-txn-116) |
| Quotation Item, Supplier Quotation Item, Sales Order Item, Purchase Order Item | On change flag a privileged item update. Their parents choose item recalculation or address synchronization before an update after submit. | [I-TXN-117](/kb/rules/i-txn-1/#i-txn-117) to [I-TXN-118](/kb/rules/i-txn-1/#i-txn-118) |
| Both ordinary invoices, Delivery Note, Purchase Receipt, Stock Entry, Asset Movement and Subcontracting Receipt | Before insert clear supported inherited electronic fields on amendment. Before an update after submission check transporter edits first. | [I-TXN-113](/kb/rules/i-txn-1/#i-txn-113), [I-TXN-119](/kb/rules/i-txn-1/#i-txn-119) |
| Delivery Note and Purchase Receipt | Load log data, run the port warning or ITC warning respectively after shared validation and synchronize addresses before a submitted edit. Receipt also refreshes valuation before save and before submit. | [I-TXN-120](/kb/rules/i-txn-1/#i-txn-120) to [I-TXN-122](/kb/rules/i-txn-2/#i-txn-122), [I-TXN-142](/kb/rules/i-txn-2/#i-txn-142) to [I-TXN-143](/kb/rules/i-txn-2/#i-txn-143), [I-TXN-184](/kb/rules/i-txn-2/#i-txn-184) to [I-TXN-185](/kb/rules/i-txn-2/#i-txn-185), [I-TXN-192](/kb/rules/i-txn-2/#i-txn-192) |
| Purchase Invoice | Load pending customs quantity and logs. Validate credit and customs details. Refresh valuation before save and submit. On submit consider automatic generation. Before a submitted update synchronize address then validate changed period. Before cancel coordinate electronic cancellation and on cancel unlink inward records. | [I-TXN-128](/kb/rules/i-txn-2/#i-txn-128) to [I-TXN-143](/kb/rules/i-txn-2/#i-txn-143), [I-TXN-191](/kb/rules/i-txn-2/#i-txn-191) to [I-TXN-195](/kb/rules/i-txn-2/#i-txn-195) |
| Sales Invoice | Load logs and validate notes, electronic details, grouping, port and advances. On submit gate by filing and revalidate before generation. Before submitted edits check address then shipping after transporter checks. After updates warn about regrouping. Before cancellation run electronic checks before filing and payment reversal. | [I-TXN-112](/kb/rules/i-txn-1/#i-txn-112), [I-TXN-120](/kb/rules/i-txn-1/#i-txn-120) to [I-TXN-122](/kb/rules/i-txn-2/#i-txn-122), [I-TXN-176](/kb/rules/i-txn-2/#i-txn-176) to [I-TXN-190](/kb/rules/i-txn-2/#i-txn-190) |
| Payment Entry and Unreconcile Payment | Load purchase statuses, validate advances, check filing on customer submission and before cancellation, process adjustments on submission and after submitted updates. Unreconciliation selects detail reversals before submit. | [I-TXN-159](/kb/rules/i-txn-2/#i-txn-159) to [I-TXN-180](/kb/rules/i-txn-2/#i-txn-180), [I-TXN-270](/kb/rules/i-txn-3/#i-txn-270) |
| Subcontracting Order and Subcontracting Receipt | Validate and run custom pre-save handling. Map the order after purchase conversion. Receipt sets the child map before mapping, loads log info and checks original references after custom pre-save handling. | [I-TXN-198](/kb/rules/i-txn-2/#i-txn-198) to [I-TXN-207](/kb/rules/i-txn-2/#i-txn-207), [I-TXN-211](/kb/rules/i-txn-2/#i-txn-211) to [I-TXN-218](/kb/rules/i-txn-2/#i-txn-218) |
| Stock Entry and Asset Movement | On load project registrations then load waybill info. Validate and run custom pre-save handling. Stock Entry maps after conversion and checks original references before submission. | [I-TXN-198](/kb/rules/i-txn-2/#i-txn-198) to [I-TXN-215](/kb/rules/i-txn-2/#i-txn-215), [I-TXN-217](/kb/rules/i-txn-2/#i-txn-217) to [I-TXN-234](/kb/rules/i-txn-2/#i-txn-234) |

The separate virtual-field hooks run on load and before print. The nine detailed transaction types receive the GST breakdown. Sales Order, Delivery Note and Sales Invoice also receive the marketplace category. Purchase Receipt adds its ineligibility reason ([I-TXN-127](/kb/rules/i-txn-2/#i-txn-127)). Stock Entry and Asset Movement receive four address displays. On load these live in response metadata. Printing merges them into the document. The dashboard overrides cover both ordinary invoices, Delivery Note, Purchase Receipt, Asset Movement, Stock Entry and Subcontracting Receipt ([I-TXN-123](/kb/rules/i-txn-2/#i-txn-123) to [I-TXN-127](/kb/rules/i-txn-2/#i-txn-127), [I-TXN-197](/kb/rules/i-txn-2/#i-txn-197), [I-TXN-204](/kb/rules/i-txn-2/#i-txn-204)). Resolvers run in subscription order, starting with the breakdown where subscribed. Later values replace earlier ones with the same key. An empty resolver list gives an empty mapping.

### Regional entry points

| ERPNext operation in India | Result | Rules |
|---|---|---|
| `get_regional_round_off_accounts` | Extend eligible tax rounding accounts. | [I-TXN-111](/kb/rules/i-txn-1/#i-txn-111) |
| `update_gl_dict_with_regional_fields` | Carry the registration to the ledger. | [I-TXN-037](/kb/rules/i-txn-1/#i-txn-037) |
| `get_advance_payment_entries_for_regional` | Show available amounts including unreversed tax when a condition is supplied. | [I-TXN-174](/kb/rules/i-txn-2/#i-txn-174), [I-TXN-291](/kb/rules/i-txn-3/#i-txn-291) |
| `update_regional_item_valuation_rate` | Capitalize denied credit. | [I-TXN-144](/kb/rules/i-txn-2/#i-txn-144) to [I-TXN-147](/kb/rules/i-txn-2/#i-txn-147), [I-TXN-292](/kb/rules/i-txn-3/#i-txn-292) to [I-TXN-294](/kb/rules/i-txn-3/#i-txn-294) |
| `adjust_allocations_for_taxes` | Convert a reconciliation selection to net allocation. | [I-TXN-175](/kb/rules/i-txn-2/#i-txn-175), [I-TXN-278](/kb/rules/i-txn-3/#i-txn-278) to [I-TXN-280](/kb/rules/i-txn-3/#i-txn-280) |
| Purchase Invoice `make_regional_gl_entries` and Purchase Receipt `update_regional_gl_entries` | Modify the accounting batch before final processing. | [I-TXN-148](/kb/rules/i-txn-2/#i-txn-148) to [I-TXN-155](/kb/rules/i-txn-2/#i-txn-155), [I-TXN-269](/kb/rules/i-txn-3/#i-txn-269) |
| Payment Entry `add_regional_gl_entries` | Add reference-based GST reversals to the batch. | [I-TXN-164](/kb/rules/i-txn-2/#i-txn-164) to [I-TXN-171](/kb/rules/i-txn-2/#i-txn-171) |
| `get_regional_address_details` | Merge fresh GST and supply details into party data. | [I-TXN-080](/kb/rules/i-txn-1/#i-txn-080) to [I-TXN-090](/kb/rules/i-txn-1/#i-txn-090) |

## Main flows

### Determine taxes on an ordinary transaction

1. Resolve scope before the validation bypass, again during active validation after any new address refresh, and on mapping with a source. Write only where the reason field exists. A populated document registration establishes registration immediately. Otherwise check the company’s country and category. Only registered Sales Invoice and Purchase Invoice have automatic exclusions. Opening takes priority over a populated company GSTIN matching the billing or supplier GSTIN. Next, a linked original passes on only a user exclusion. Nonopening exclusions suppress automatic tax and clear supported reverse charge and export payment flags. Opening or inclusion releases only suppression owned by this logic ([I-TXN-040](/kb/rules/i-txn-1/#i-txn-040) to [I-TXN-043](/kb/rules/i-txn-1/#i-txn-043)).
2. Resolve the destination separately from the source. Sales can use shipping details. Customer payments use the billing route. Purchases and subcontracting prefer the company GSTIN for the destination. For the source, sales and payments use the company prefix, Stock Entry and Asset Movement use bill-side data and all remaining types use the supplier route. SEZ forces interstate treatment. Otherwise a missing destination counts as local, but the local waybill threshold still needs the source ([I-TXN-079](/kb/rules/i-txn-1/#i-txn-079) to [I-TXN-090](/kb/rules/i-txn-1/#i-txn-090), [I-TXN-183](/kb/rules/i-txn-2/#i-txn-183), [I-TXN-290](/kb/rules/i-txn-3/#i-txn-290)).
3. Distinguish an empty response, which preserves existing values, from explicit empty taxes, which replace them. Payment Entry returns before template selection. Check exclusion reason, equal registrations and unpaid export tax under [I-TXN-086](/kb/rules/i-txn-1/#i-txn-086). Non-sales types, including movements and subcontracting using sales templates, always clear for Registered Composition. They also clear for a missing party registration unless reverse charge applies. Try the explicit category before the enabled geographic default. Fetching rows requires selection permission ([I-TXN-082](/kb/rules/i-txn-1/#i-txn-082) to [I-TXN-088](/kb/rules/i-txn-1/#i-txn-088), [I-TXN-266](/kb/rules/i-txn-3/#i-txn-266)).
4. Before validation fill a missing destination and consider automatic reverse charge. If the framework supplies a new document’s missing party address later, replace taxes and recompute totals only if the fresh place changed ([I-TXN-044](/kb/rules/i-txn-1/#i-txn-044) to [I-TXN-050](/kb/rules/i-txn-1/#i-txn-050)).
5. Reclassify tax heads and item treatments. Validate required fields, registrations, geography, charge basis and signs. Allocate charges to lines, compute and balance the item details, then check treatment against actual rates ([I-TXN-051](/kb/rules/i-txn-1/#i-txn-051) to [I-TXN-078](/kb/rules/i-txn-1/#i-txn-078), [I-TXN-091](/kb/rules/i-txn-1/#i-txn-091) to [I-TXN-110](/kb/rules/i-txn-1/#i-txn-110)).
6. Before a submitted address edit refresh dependent registration and category. Compare the derived scope flag without writing it, even on an unchanged address. Reject a scope transition, then check electronic locks and the sales filing cutoff before rerunning tax tests. The system checks existing accounts without replacing the template. An adjacent hook reevaluates electronic status and preserves a failed or retry state if the invoice still needs generation ([I-TXN-119](/kb/rules/i-txn-1/#i-txn-119) to [I-TXN-122](/kb/rules/i-txn-2/#i-txn-122), [I-TXN-263](/kb/rules/i-txn-3/#i-txn-263)). A marked item update on a submitted order or quotation takes a different path: it reruns the item, classification and account checks, rebuilds taxable values and reallocates item GST, including the one-unit tolerance, without the address synchronization ([I-TXN-106](/kb/rules/i-txn-1/#i-txn-106), [I-TXN-109](/kb/rules/i-txn-1/#i-txn-109), [I-TXN-118](/kb/rules/i-txn-1/#i-txn-118)).

### Decide who carries input GST

1. Determine whether a missing credit is item-specific or document-wide. A place restriction wins over a section 17(5) item flag except for the two special territories. The receipt computes the reason when needed. The invoice stores it ([I-TXN-142](/kb/rules/i-txn-2/#i-txn-142), [I-TXN-145](/kb/rules/i-txn-2/#i-txn-145)).
2. Classify the purchase before deciding whether a Bill of Entry can be created. A single qualifying goods row makes a mixed import a goods import. A zero-rate GST row still blocks customs applicability ([I-TXN-129](/kb/rules/i-txn-2/#i-txn-129) to [I-TXN-135](/kb/rules/i-txn-2/#i-txn-135)).
3. After the inward comparison, clear the claim period to null on exclusion. Otherwise preserve the supplied period or default to the posting month and year. A filed GSTR-3B produces a warning. Write reconciliation status and each row’s signed pending customs quantity, using zero when customs does not apply. Next determine electronic status. An applicable self-invoice faces strict numbering before the final advisory check for reverse charge without a supplier GSTIN ([I-TXN-128](/kb/rules/i-txn-2/#i-txn-128), [I-TXN-132](/kb/rules/i-txn-2/#i-txn-132), [I-TXN-137](/kb/rules/i-txn-2/#i-txn-137) to [I-TXN-141](/kb/rules/i-txn-2/#i-txn-141), [I-TXN-182](/kb/rules/i-txn-2/#i-txn-182), [I-TXN-194](/kb/rules/i-txn-2/#i-txn-194)).
4. Compute ordinary buying valuation before the regional adjustment. Repeat the restricted tax selection independently for valuation and ledger preparation. Each pass resets the document marker even when no typed taxes exist. Decide whether stock accounting already carried the debit. Customs valuation also runs directly during landed cost preparation ([I-TXN-143](/kb/rules/i-txn-2/#i-txn-143) to [I-TXN-158](/kb/rules/i-txn-2/#i-txn-158), [I-TXN-292](/kb/rules/i-txn-3/#i-txn-292) to [I-TXN-296](/kb/rules/i-txn-3/#i-txn-296)).

### Match an advance to an invoice

1. Select submitted payments in posting date order, limiting the order and unallocated queries separately. Read actual credits and debits on configured GST accounts. For a nonempty search condition distribute unreversed tax once across each payment’s returned balances, rounding the converted total and each cumulative share ([I-TXN-172](/kb/rules/i-txn-2/#i-txn-172) to [I-TXN-174](/kb/rules/i-txn-2/#i-txn-174), [I-TXN-291](/kb/rules/i-txn-3/#i-txn-291)).
2. Reconciliation skips an empty table or empty summaries. Fetch summaries for the entire table and divide each payment’s taxable amount by taxable amount plus booked tax before editing any row. A zero denominator fails at this point. Match by reference name alone. Reset amount and unreconciled amount to the unallocated balance. Multiply the selected allocation by the fraction and round once at row precision. Invoice advances instead start with net amounts and add rounded booked tax shares for the gross ceiling and schedule in receivable currency ([I-TXN-175](/kb/rules/i-txn-2/#i-txn-175) to [I-TXN-178](/kb/rules/i-txn-2/#i-txn-178), [I-TXN-278](/kb/rules/i-txn-3/#i-txn-278) to [I-TXN-280](/kb/rules/i-txn-3/#i-txn-280), [I-TXN-297](/kb/rules/i-txn-3/#i-txn-297) to [I-TXN-298](/kb/rules/i-txn-3/#i-txn-298)).
3. On the payment side allocate tax by head. Use the later posting date. Repair an existing adjustment’s missing payment link without posting the general ledger twice. Otherwise check the outstanding amount before creating the credit and debits ([I-TXN-164](/kb/rules/i-txn-2/#i-txn-164) to [I-TXN-171](/kb/rules/i-txn-2/#i-txn-171)).
4. Invoice cancellation and unreconciliation reverse by payment detail. Payment cancellation itself follows the controller’s batch route ([I-TXN-179](/kb/rules/i-txn-2/#i-txn-179) to [I-TXN-180](/kb/rules/i-txn-2/#i-txn-180), [I-TXN-270](/kb/rules/i-txn-3/#i-txn-270)).

### Value movements and prepare electronic documents

1. Map billing and shipment roles from the source. For subcontract dispatches from buying documents check whether the direction requires swapping both pairs. For inward work use the company and customer defaults ([I-TXN-211](/kb/rules/i-txn-2/#i-txn-211) to [I-TXN-216](/kb/rules/i-txn-2/#i-txn-216)).
2. Select the custom controller and apply its eligibility and bypass rules independently. Even on a bypass calculate totals. When generation is disabled the pre-save hook clears the template and taxes without recalculating those totals there ([I-TXN-198](/kb/rules/i-txn-2/#i-txn-198) to [I-TXN-201](/kb/rules/i-txn-2/#i-txn-201)).
3. For eligible assets read depreciated value and set quantity to one. For stock reset stale additions and include customer-provided materials only for the two specified inward purposes. Rebuild row rate maps and compute charges before checking custom GST details ([I-TXN-208](/kb/rules/i-txn-2/#i-txn-208) to [I-TXN-209](/kb/rules/i-txn-2/#i-txn-209), [I-TXN-222](/kb/rules/i-txn-2/#i-txn-222) to [I-TXN-234](/kb/rules/i-txn-2/#i-txn-234)). The rate API can restrict either table by row name. Bill of Entry runs the same rate lookup after checking its template ([I-TXN-226](/kb/rules/i-txn-2/#i-txn-226) to [I-TXN-230](/kb/rules/i-txn-2/#i-txn-230)).
4. Select the reporting party name. Stock Entry may use the inward order’s customer name without changing the selected supplier field for later lookup. Check cancellation, numbering, date order, codes, addresses, transport and rates. Group items when requested, carry component errors and reconcile the header before formatting ([I-TXN-235](/kb/rules/i-txn-2/#i-txn-235) to [I-TXN-257](/kb/rules/i-txn-3/#i-txn-257), [I-TXN-274](/kb/rules/i-txn-3/#i-txn-274), [I-TXN-277](/kb/rules/i-txn-3/#i-txn-277), [I-TXN-284](/kb/rules/i-txn-3/#i-txn-284) to [I-TXN-287](/kb/rules/i-txn-3/#i-txn-287)).

## Calculations

**Taxable value.** Only the nine ordinary sales and buying documents rebuild item values. Start from each base net amount. Use the first previous-total reference among nonzero GST rows, considering zero rows only if all GST rows have zero amounts. A missing or malformed reference on a selected row converts to zero and selects the last row after index subtraction. With GST but no qualifying row, allocate nothing. With charges but no GST rows, use the last total and remove signed withholding. Allocate the difference from base net total by value, then quantity, then equal shares as denominators vanish. Round each share at taxable value precision and give the last item the exact residual ([I-TXN-096](/kb/rules/i-txn-1/#i-txn-096) to [I-TXN-097](/kb/rules/i-txn-1/#i-txn-097), [I-TXN-275](/kb/rules/i-txn-3/#i-txn-275) to [I-TXN-276](/kb/rules/i-txn-3/#i-txn-276)).

**Buying valuation.** The ordinary rate is computed first and denied GST is added afterwards ([I-TXN-143](/kb/rules/i-txn-2/#i-txn-143), [I-TXN-147](/kb/rules/i-txn-2/#i-txn-147), [I-TXN-292](/kb/rules/i-txn-3/#i-txn-292) to [I-TXN-294](/kb/rules/i-txn-3/#i-txn-294)).

**Item component rounding.** Each component is rounded cumulatively across items; what remains against the posted tax total goes to the last item that received any tax, and a remaining deviation above one unit is refused ([I-TXN-104](/kb/rules/i-txn-1/#i-txn-104) to [I-TXN-109](/kb/rules/i-txn-1/#i-txn-109)).

**Rounding.** Ordinary numeric conversion removes commas and treats a failed conversion as zero. With precision it rounds signed values using the configured method. Legacy rounding breaks exact halves to even at zero precision and toward positive infinity otherwise ([I-TXN-289](/kb/rules/i-txn-3/#i-txn-289)). Use the company-currency component field precision, falling back to the configured float precision or three places. A percentage applies to taxable value divided by 100. Quantity cess uses quantity. Round each cumulative component sum, subtract the preceding rounded sum and round the delta. Apply remaining discrepancies to the last item with any tax. Reject deviations above one unit per component. Whole-account rounding is skipped for nonzero exchange rates other than one. Portal serialization separately rounds magnitudes before restoring signs ([I-TXN-103](/kb/rules/i-txn-1/#i-txn-103) to [I-TXN-111](/kb/rules/i-txn-1/#i-txn-111), [I-TXN-236](/kb/rules/i-txn-2/#i-txn-236) to [I-TXN-237](/kb/rules/i-txn-2/#i-txn-237)).

**Credit example.** In `TestIneligibleITC.test_purchase_invoice_with_update_stock`, the restricted stock line has three units at 19 with 18 percent GST. Its 10.26 of restricted tax increases valuation by 3.42 per unit to 22.42. The test’s restricted asset and service add 179.82 and 179.64. The combined 369.72 credits two input heads by 184.86 each. The expense account shows both a debit and a credit of 369.72 ([I-TXN-146](/kb/rules/i-txn-2/#i-txn-146) to [I-TXN-153](/kb/rules/i-txn-2/#i-txn-153)).

**Advance example.** In `TestAdvancePaymentEntry.test_advance_payment_entry`, allocating 100 out of a net 500 carrying two taxes of 45 reverses 9 per head. Receivables fall by 118. Cancelling the invoice releases the payment links. A new payment adjustment tolerates an excess of one party currency unit. The invoice check instead blocks any positive excess after rounding ([I-TXN-166](/kb/rules/i-txn-2/#i-txn-166) to [I-TXN-180](/kb/rules/i-txn-2/#i-txn-180)).

**Material value.** For subcontract delivery divide consumed value by actual produced stock units before multiplying by delivered stock units. A raw-material return replaces the movement value with declared value by adding the difference. The adjustment can be negative. Independently round the movement amount and the addition before summing. Custom taxes accumulate in row order ([I-TXN-222](/kb/rules/i-txn-2/#i-txn-222) to [I-TXN-231](/kb/rules/i-txn-2/#i-txn-231)). Actual charges retain their numeric amounts. For other custom charges only eligible regional heads round to whole units, using native nearest-even rounding. India’s GST rounding switch must be on and the conversion rate must be absent, numerically zero or one ([I-TXN-111](/kb/rules/i-txn-1/#i-txn-111), [I-TXN-230](/kb/rules/i-txn-2/#i-txn-230)). The browser copy instead uses the tax row rate for items missing from the rate map and rounds halves with `Math.round`, so it can differ from the server. Bill of Entry reuses this calculation on assessable value plus customs duty ([I-TXN-230](/kb/rules/i-txn-2/#i-txn-230)).

**Electronic totals.** Sum individually rounded line values even when grouped. In `TestTransactionData.test_transaction_total_equals_sum_of_rounded_item_values`, three inclusive lines each contribute 5,275.42. The result is 15,826.26. Rounding the unrounded sum would add a cent. Assign the entire line magnitude to taxable value for Taxable or Zero-Rated treatment and to nontaxable value otherwise. Zero the other field. Grouped and zero lines also receive all five component amounts. Subtract signed discounted base refunds from the extended header and round to two places even with no taxes. Reconcile the remaining header difference as rounding only in the open interval from −0.1 to zero. A positive difference becomes charges and other nonpositive values increase discount by magnitude ([I-TXN-238](/kb/rules/i-txn-2/#i-txn-238) to [I-TXN-241](/kb/rules/i-txn-2/#i-txn-241), [I-TXN-247](/kb/rules/i-txn-3/#i-txn-247) to [I-TXN-251](/kb/rules/i-txn-3/#i-txn-251)). The refund subtraction uses the signed row amount against an already positive total, so return documents may move the total the other way ([I-TXN-240](/kb/rules/i-txn-2/#i-txn-240)). Distance of 4000 or more is sent as zero ([I-TXN-243](/kb/rules/i-txn-3/#i-txn-243)).

### Value an ordinary purchase before GST capitalization

1. Before save and again before submission the buying document recomputes its valuation ([I-TXN-143](/kb/rules/i-txn-2/#i-txn-143)). Only tax rows marked Valuation or Valuation and Total count, with Deduct rows negative ([I-TXN-292](/kb/rules/i-txn-3/#i-txn-292)).
2. Pooled net-total charges and each separately spread charge are shared over items by base net amount, falling back to quantity; rejected quantity can stand in on some receipt rows ([I-TXN-292](/kb/rules/i-txn-3/#i-txn-292), [I-TXN-293](/kb/rules/i-txn-3/#i-txn-293)).
3. The per-unit rate is stored for stock and fixed asset rows with a quantity or rejected quantity, then the denied GST of [I-TXN-147](/kb/rules/i-txn-2/#i-txn-147) is added on top ([I-TXN-294](/kb/rules/i-txn-3/#i-txn-294)).

### Rebuild an invoice payment schedule after advances

Point-of-sale and opening invoices drop the payment terms template and skip the schedule. Otherwise totals less write-off and gross advance are derived in both currencies, and terms are either copied from a single common sales order or recalculated row by row ([I-TXN-297](/kb/rules/i-txn-3/#i-txn-297), [I-TXN-298](/kb/rules/i-txn-3/#i-txn-298)).

### Carry customs GST into landed cost

Purchase invoice lines are linked to customs rows directly for stock-updating invoices, otherwise through submitted receipt lines (prorating duty by quantity when found by invoice). The full denied GST of each matched customs row is then added to the applicable charges ([I-TXN-156](/kb/rules/i-txn-2/#i-txn-156), [I-TXN-158](/kb/rules/i-txn-2/#i-txn-158), [I-TXN-296](/kb/rules/i-txn-3/#i-txn-296)).

## Ledger postings

The table gives ordinary directions. A return interchanges debit and credit for restricted ITC. Sum absolute numeric ordinary component amounts by mapped account, excluding reverse charge and refund variants. For ordinary stock or fixed asset valuation negate the return numerator and divide by signed stock quantity without extra rounding. Customs replaces the rate with the full signed amount. Each matched landed cost row receives that full value even on split receipts. Restricted-tax legs carry base value as account currency and divide by the document conversion rate, default one, for transaction currency ([I-TXN-144](/kb/rules/i-txn-2/#i-txn-144) to [I-TXN-150](/kb/rules/i-txn-2/#i-txn-150), [I-TXN-156](/kb/rules/i-txn-2/#i-txn-156) to [I-TXN-158](/kb/rules/i-txn-2/#i-txn-158), [I-TXN-296](/kb/rules/i-txn-3/#i-txn-296)).

| Event | Debit | Credit | Basis and reversal | Rules |
|---|---|---|---|---|
| Invoice or customs input reversal | Company GST expense | Each mapped input head | Full restricted item value against component shares. Voucher cancellation reverses the batch. | [I-TXN-149](/kb/rules/i-txn-2/#i-txn-149), [I-TXN-269](/kb/rules/i-txn-3/#i-txn-269) |
| Receipt transfer (fixed asset or stock rows) | Asset received but not billed, or stock received but not billed | Company GST expense | Restricted value. Only marked stock rows then get the stock correction below; other receipt rows post nothing. | [I-TXN-150](/kb/rules/i-txn-2/#i-txn-150), [I-TXN-154](/kb/rules/i-txn-2/#i-txn-154) |
| Expense transfer | Item expense, warehouse account, fixed asset or work in progress | Company GST expense | Full restricted value. Skip a separate debit if stock valuation already carries it under the invoice conditions. Reverse on voucher cancellation. | [I-TXN-150](/kb/rules/i-txn-2/#i-txn-150) to [I-TXN-154](/kb/rules/i-txn-2/#i-txn-154) |
| Receipt stock correction | Company expense or stock received but not billed | Stock account | Increase the first matching expense debit and decrease the stock debit. Append missing sides instead. Match exact item cost center. Returns operate on credits. | [I-TXN-155](/kb/rules/i-txn-2/#i-txn-155) |
| Customs stock or asset | Subsequent landed cost allocation | GST expense used as landed cost source | Customs skips direct transfer for these rows. The voucher receives additional charges and one aggregate expense row for a nonzero sum. | [I-TXN-156](/kb/rules/i-txn-2/#i-txn-156) to [I-TXN-158](/kb/rules/i-txn-2/#i-txn-158) |
| Advance tax adjustment | Each payment GST head | Party reference account | Base shares on both sides. Convert the party amount at payment rate and reference allocation precision. Unlinking reverses by detail. | [I-TXN-165](/kb/rules/i-txn-2/#i-txn-165) to [I-TXN-171](/kb/rules/i-txn-2/#i-txn-171), [I-TXN-180](/kb/rules/i-txn-2/#i-txn-180) |
| Missing payment link | No new general debit | Payment ledger impact of reference credit | Recreate the payment ledger entry only, without reducing outstanding again. | [I-TXN-169](/kb/rules/i-txn-2/#i-txn-169) |
| Full cancellation | Original credits | Original debits | Preserve currency values. Immutable accounting dates active compensating rows at cancellation. Ordinary reversals retain dates and carry cancellation flags. | [I-TXN-269](/kb/rules/i-txn-3/#i-txn-269) to [I-TXN-270](/kb/rules/i-txn-3/#i-txn-270) |

A receipt never performs the invoice’s input reversal. Invoice processing also distinguishes ordinary expenses from asset, liability and equity account roots. Posting requires the GST expense default as soon as the document contains restricted value, even if a later branch does not transfer a particular line. Preserve both clearing entries for audit ([I-TXN-148](/kb/rules/i-txn-2/#i-txn-148) to [I-TXN-155](/kb/rules/i-txn-2/#i-txn-155)).

Cancelling a voucher is refused when a closed Accounting Period, the account freeze date or a submitted Period Closing Voucher covers the relevant date; an opening entry is also refused once any Period Closing Voucher is submitted ([I-TXN-269](/kb/rules/i-txn-3/#i-txn-269)).

## Validations by document

| Document | Refusal or warning | Rules |
|---|---|---|
| Party or address | Block invalid registration, category, standalone PAN or transporter identity as applicable. A foreign address requires Overseas. Indian addresses need a recognized state and compatible registration prefix. | [I-TXN-001](/kb/rules/i-txn-1/#i-txn-001) to [I-TXN-015](/kb/rules/i-txn-1/#i-txn-015) |
| Item and tax masters | Check sales classifications when enabled, enforce template rate magnitudes and reject duplicate enabled defaults for the same flag pair. | [I-TXN-027](/kb/rules/i-txn-1/#i-txn-027) to [I-TXN-034](/kb/rules/i-txn-1/#i-txn-034) |
| Journal Entry and GL Entry | A typed journal can infer a unique company registration. A noncancelled GST ledger row for a registered company must carry one. | [I-TXN-036](/kb/rules/i-txn-1/#i-txn-036) to [I-TXN-039](/kb/rules/i-txn-1/#i-txn-039) |
| Ordinary transaction | Enforce required links and place, consistent repeated-item templates when taxes are frozen, permitted accounts, geography, common reference and signs. On sales outside reverse charge, refunds must be nonpositive, or nonnegative on returns. Even a zero refund requires all recognized discounted base taxes to balance at field precision. Missing template accounts warn. Item treatment conflicts block. | [I-TXN-052](/kb/rules/i-txn-1/#i-txn-052) to [I-TXN-078](/kb/rules/i-txn-1/#i-txn-078), [I-TXN-091](/kb/rules/i-txn-1/#i-txn-091) to [I-TXN-110](/kb/rules/i-txn-1/#i-txn-110) |
| Quotation and POS Invoice | A noncustomer quotation can default an absent category. POS Invoice rejects qualifying overseas transactions. | [I-TXN-054](/kb/rules/i-txn-1/#i-txn-054), [I-TXN-058](/kb/rules/i-txn-1/#i-txn-058) |
| Sales Invoice and Delivery Note | Missing export port warns. A sales invoice rejects incompatible note options, invalid numbering, inconsistent grouped items and excessive gross advances. | [I-TXN-176](/kb/rules/i-txn-2/#i-txn-176) to [I-TXN-184](/kb/rules/i-txn-2/#i-txn-184), [I-TXN-246](/kb/rules/i-txn-3/#i-txn-246) |
| Purchase, stock and subcontracting custom accounts | Movement documents check account direction, the same-party restriction, geography and quantity cess only. Identical registrations are allowed for Asset Movement and nonreturn material transfer or issue. | [I-TXN-205](/kb/rules/i-txn-2/#i-txn-205) to [I-TXN-207](/kb/rules/i-txn-2/#i-txn-207) |
| Sales parties on ordinary transactions | Refuse online-service-provider (OIDAR) buyers, reverse charge without a buyer GSTIN, unsupported overseas combinations and invalid or inactive registrations for the date. | [I-TXN-054](/kb/rules/i-txn-1/#i-txn-054), [I-TXN-057](/kb/rules/i-txn-1/#i-txn-057) to [I-TXN-065](/kb/rules/i-txn-1/#i-txn-065) |
| Purchase Invoice | In-scope import categories require strict HSN even in drafts. Reject reverse charge on goods imports. Enforce supplier numbering when configured. Distributor goods, inward discrepancies and filing of a chosen claim period produce notices. | [I-TXN-129](/kb/rules/i-txn-2/#i-txn-129) to [I-TXN-139](/kb/rules/i-txn-2/#i-txn-139) |
| Payment Entry | Noncustomer advances reject nonzero recognized GST. Customer tax rows enable export payment and enter sales-mode checks. Active customer payments and sales reject OIDAR billing registrations, including applicable submitted sales edits. Only recognized nonzero GST triggers the payment filing cutoff. | [I-TXN-063](/kb/rules/i-txn-1/#i-txn-063), [I-TXN-122](/kb/rules/i-txn-2/#i-txn-122), [I-TXN-161](/kb/rules/i-txn-2/#i-txn-161) to [I-TXN-162](/kb/rules/i-txn-2/#i-txn-162) |
| Movement and subcontracting | Block non-GST charges with value and Actual rows when applicable. A returning material transfer requires an original reference before submit. A nonreturn subcontract receipt warns on save. | [I-TXN-201](/kb/rules/i-txn-2/#i-txn-201), [I-TXN-205](/kb/rules/i-txn-2/#i-txn-205) to [I-TXN-207](/kb/rules/i-txn-2/#i-txn-207), [I-TXN-217](/kb/rules/i-txn-2/#i-txn-217), [I-TXN-232](/kb/rules/i-txn-2/#i-txn-232) |
| Electronic upload | A cancelled document is refused. A waybill uses the supplier bill number only on a nonreturn Purchase Invoice with that number populated. Otherwise the document name applies. Strict numbering, date order, supported percentages and complete location data are separate from draft validation. The direct HSN check uses lengths four, six and eight independently of the ordinary settings. It warns on drafts and combines defects into a refusal on submission. | [I-TXN-242](/kb/rules/i-txn-3/#i-txn-242) to [I-TXN-257](/kb/rules/i-txn-3/#i-txn-257), [I-TXN-274](/kb/rules/i-txn-3/#i-txn-274) |

**Upload addresses.** The cached address must exist. A failed lookup can stop preparation before labelled field errors. State number 97 substitutes postal code 999999. Foreign addresses use state number 96 and the same code. Indian addresses need six digits with a nonzero first digit. The selected fields omit the state name, so the prefix table below does not apply to uploads. Stored GSTIN validation defaults off. When required, it precedes any transaction override. After filtering, title and city need three characters, line one needs one, and a short second line becomes null. City is limited to 50 characters and the other fields to 100 ([I-TXN-253](/kb/rules/i-txn-3/#i-txn-253) to [I-TXN-257](/kb/rules/i-txn-3/#i-txn-257), [I-TXN-284](/kb/rules/i-txn-3/#i-txn-284) to [I-TXN-287](/kb/rules/i-txn-3/#i-txn-287)).

## Browser behaviour

These rules run only in the form. A replacement must decide for each whether to keep it in the interface or enforce it on the server.

| Area | What the form does | Rules |
|---|---|---|
| Company and party setup | Offers tax template creation and print label choices, confirms propagation of a replaced GSTIN. | [I-TXN-007](/kb/rules/i-txn-1/#i-txn-007), [I-TXN-021](/kb/rules/i-txn-1/#i-txn-021), [I-TXN-026](/kb/rules/i-txn-1/#i-txn-026) |
| Address and party entry | Infers category and PAN as typed (without preserving composition, SEZ, deemed export or distributor), checks duplicates, sets party type, prefills the transporter ID, autofills from a GSTIN in quick entry and checks registration status. | [I-TXN-307](/kb/rules/i-txn-3/#i-txn-307), [I-TXN-310](/kb/rules/i-txn-3/#i-txn-310), [I-TXN-312](/kb/rules/i-txn-3/#i-txn-312), [I-TXN-329](/kb/rules/i-txn-3/#i-txn-329), [I-TXN-332](/kb/rules/i-txn-3/#i-txn-332) |
| Item masters | Fills or completes item tax template rates and copies classification taxes onto items without the net-rate limits. | [I-TXN-305](/kb/rules/i-txn-3/#i-txn-305), [I-TXN-306](/kb/rules/i-txn-3/#i-txn-306) |
| Any transaction | Refreshes GST details on field changes, blocks the overseas category when disabled, previews marketplace supply type, restricts port and waybill status choices, reminds about missing waybill addresses. | [I-TXN-304](/kb/rules/i-txn-3/#i-txn-304), [I-TXN-322](/kb/rules/i-txn-3/#i-txn-322), [I-TXN-323](/kb/rules/i-txn-3/#i-txn-323), [I-TXN-328](/kb/rules/i-txn-3/#i-txn-328), [I-TXN-330](/kb/rules/i-txn-3/#i-txn-330), [I-TXN-331](/kb/rules/i-txn-3/#i-txn-331) |
| Sales Invoice | Comments on a taxable sale that charges no GST. | [I-TXN-324](/kb/rules/i-txn-3/#i-txn-324) |
| Purchases | Moves a draft claim period with the posting date (the server alone would keep it), locks reverse charge for imported goods, refuses uncoded import lines, offers Bill of Entry and ISD follow-ups, shows reconciliation status (also on drafts, an apparent defect) and links the new invoice back to reconciliation. | [I-TXN-316](/kb/rules/i-txn-3/#i-txn-316) to [I-TXN-321](/kb/rules/i-txn-3/#i-txn-321) |
| Payment Entry | Flags unreconciled bills, refreshes customer address and supply details. | [I-TXN-313](/kb/rules/i-txn-3/#i-txn-313) to [I-TXN-315](/kb/rules/i-txn-3/#i-txn-315) |
| Journal Entry | Offers and requires the company GSTIN when GST accounts are used. | [I-TXN-308](/kb/rules/i-txn-3/#i-txn-308) |
| Movement and subcontracting | Fills asset values and movement addresses, collects original references, limits tax templates, loads supplier details. | [I-TXN-081](/kb/rules/i-txn-1/#i-txn-081), [I-TXN-309](/kb/rules/i-txn-3/#i-txn-309), [I-TXN-325](/kb/rules/i-txn-3/#i-txn-325) to [I-TXN-327](/kb/rules/i-txn-3/#i-txn-327) |
| Delivery Note | Loads waybill hints and details; server validation adds only the export port notice. | [I-TXN-303](/kb/rules/i-txn-3/#i-txn-303), [I-TXN-304](/kb/rules/i-txn-3/#i-txn-304) |

## Configuration switches

Unqualified settings belong to GST Settings. Field names identify data that must survive the port.

| Setting | Effect | Rules |
|---|---|---|
| `enable_api`, `api_secret` or site `ic_api_secret`, `sandbox_mode`, `autofill_party_info` | API and sandbox default off, autofill on. API access needs the switch and a secret. Autofill is skipped in sandbox mode and during a data import, when the category is only inferred locally; a lookup reporting an unregistered registration leads to a refusal because a GSTIN is present ([I-TXN-002](/kb/rules/i-txn-1/#i-txn-002), [I-TXN-004](/kb/rules/i-txn-1/#i-txn-004)). Custom waybill eligibility checks the raw switch directly. | [I-TXN-002](/kb/rules/i-txn-1/#i-txn-002), [I-TXN-198](/kb/rules/i-txn-2/#i-txn-198) |
| `gst_accounts`, `enable_reverse_charge_in_sales` | Map account roles and tolerate a missing sales reverse charge group when disabled. Sales reverse charge defaults off. | [I-TXN-025](/kb/rules/i-txn-1/#i-txn-025), [I-TXN-048](/kb/rules/i-txn-1/#i-txn-048), [I-TXN-051](/kb/rules/i-txn-1/#i-txn-051), [I-TXN-288](/kb/rules/i-txn-3/#i-txn-288) |
| `validate_hsn_code`, `min_hsn_digits` | Ordinary sales checks default on with a six-digit minimum. Imports and electronic requests use separate checks. | [I-TXN-030](/kb/rules/i-txn-1/#i-txn-030), [I-TXN-060](/kb/rules/i-txn-1/#i-txn-060), [I-TXN-129](/kb/rules/i-txn-2/#i-txn-129), [I-TXN-245](/kb/rules/i-txn-3/#i-txn-245) |
| `enable_overseas_transactions` | Defaults off. Permission for qualifying overseas or SEZ processing leaves the POS restriction in force. Forms also warn after saving an import-category party and refuse the category on transactions. | [I-TXN-058](/kb/rules/i-txn-1/#i-txn-058), [I-TXN-311](/kb/rules/i-txn-3/#i-txn-311), [I-TXN-330](/kb/rules/i-txn-3/#i-txn-330) |
| `enable_sales_through_ecommerce_operators` | Gates only the form preview of the marketplace supply type. | [I-TXN-125](/kb/rules/i-txn-2/#i-txn-125), [I-TXN-331](/kb/rules/i-txn-3/#i-txn-331) |
| System Settings `apply_strict_user_permissions` | When off, a multi-value accounting dimension filter on advance payments also accepts blank values. | [I-TXN-291](/kb/rules/i-txn-3/#i-txn-291) |
| `enable_rcm_for_unregistered_supplier`, `rcm_threshold` | Defaults off with threshold 5,000. A nonzero total must exceed it. A missing or zero total passes this test. | [I-TXN-045](/kb/rules/i-txn-1/#i-txn-045) to [I-TXN-047](/kb/rules/i-txn-1/#i-txn-047) |
| `validate_gstin_status`, `gstin_status_refresh_interval` | Defaults on. Refresh stale registrations at or beyond the interval, initially 30 days, when the production API and transaction date are available. The form runs its own check on field change. | [I-TXN-064](/kb/rules/i-txn-1/#i-txn-064) to [I-TXN-065](/kb/rules/i-txn-1/#i-txn-065), [I-TXN-267](/kb/rules/i-txn-3/#i-txn-267), [I-TXN-332](/kb/rules/i-txn-3/#i-txn-332) |
| `round_off_gst_values`, System Settings `rounding_method`, `float_precision` | Whole-unit GST rounding defaults off. System settings govern numeric conversion, legacy banker rounding fallback and missing precision. | [I-TXN-103](/kb/rules/i-txn-1/#i-txn-103), [I-TXN-111](/kb/rules/i-txn-1/#i-txn-111), [I-TXN-236](/kb/rules/i-txn-2/#i-txn-236) to [I-TXN-237](/kb/rules/i-txn-2/#i-txn-237), [I-TXN-289](/kb/rules/i-txn-3/#i-txn-289) |
| `restrict_changes_after_gstr_1`, `role_allowed_to_modify` | Defaults off. Protect dates through the filed cutoff with a role or Administrator exception. Allowed actions request stale-data marking. | [I-TXN-112](/kb/rules/i-txn-1/#i-txn-112), [I-TXN-265](/kb/rules/i-txn-3/#i-txn-265) |
| `require_supplier_invoice_no` | Defaults on. Exempt Unregistered suppliers and drafts with mandatory validation suppressed. | [I-TXN-136](/kb/rules/i-txn-2/#i-txn-136) |
| `enable_e_invoice`, `e_invoice_applicable_from`, `apply_e_invoice_only_for_selected_companies`, `e_invoice_applicable_companies`, `e_invoice_from_pi_applicable_from` | E-invoicing and company selection default off. Select the company start date and the later purchase self-invoice date. Deleting the last selected company can disable generation. | [I-TXN-018](/kb/rules/i-txn-1/#i-txn-018), [I-TXN-194](/kb/rules/i-txn-2/#i-txn-194), [I-TXN-262](/kb/rules/i-txn-3/#i-txn-262) |
| `nil_exempt_e_invoice_treatment`, `auto_generate_e_invoice`, `auto_generate_e_waybill` | The default Do Not Generate policy requires a Taxable or Zero-Rated line. Both automatic switches default on. Pending invoice generation takes priority. | [I-TXN-187](/kb/rules/i-txn-2/#i-txn-187), [I-TXN-193](/kb/rules/i-txn-2/#i-txn-193) to [I-TXN-194](/kb/rules/i-txn-2/#i-txn-194) |
| `enable_e_waybill`, `e_waybill_threshold`, `e_waybill_threshold_for_intrastate` | Defaults on with an inclusive threshold of 50,000 against absolute base value. State rows override the threshold or disable local eligibility. | [I-TXN-183](/kb/rules/i-txn-2/#i-txn-183) |
| `enable_e_waybill_from_dn`, `enable_e_waybill_from_pi`, `enable_e_waybill_from_pr` | All three default off. Each permits log retrieval on the corresponding document. Automatic cancellation is an alternative. | [I-TXN-185](/kb/rules/i-txn-2/#i-txn-185), [I-TXN-191](/kb/rules/i-txn-2/#i-txn-191) to [I-TXN-192](/kb/rules/i-txn-2/#i-txn-192) |
| `enable_e_waybill_for_sc`, `enable_e_waybill_from_asset_movement` | Both default off. Gate custom validation and tax retention. Enabling asset handling can change future names. | [I-TXN-198](/kb/rules/i-txn-2/#i-txn-198) to [I-TXN-201](/kb/rules/i-txn-2/#i-txn-201), [I-TXN-210](/kb/rules/i-txn-2/#i-txn-210) |
| `restrict_cancel_if_e_invoice_final`, `auto_cancel_e_invoice`, `auto_cancel_e_waybill`, `reason_for_e_invoice_cancellation`, `reason_for_e_waybill_cancellation` | Restriction and automatic cancellation default off. Each reason defaults to Data Entry Mistake. When enabled, check the cancellation window and defer eligible work. | [I-TXN-195](/kb/rules/i-txn-2/#i-txn-195), [I-TXN-264](/kb/rules/i-txn-3/#i-txn-264) |
| `gst_uom_map`, `hsn_wise_tax_breakup` | Translate reporting units and choose print grouping. HSN grouping defaults on. | [I-TXN-249](/kb/rules/i-txn-3/#i-txn-249), [I-TXN-268](/kb/rules/i-txn-3/#i-txn-268) |
| Accounts Settings `determine_address_tax_category_from`, `merge_similar_account_heads` | Billing takes precedence by default. Payment batch merging defaults off. | [I-TXN-084](/kb/rules/i-txn-1/#i-txn-084), [I-TXN-213](/kb/rules/i-txn-2/#i-txn-213), [I-TXN-270](/kb/rules/i-txn-3/#i-txn-270) |
| Company `default_gst_rate`, `enable_perpetual_inventory`, `default_gst_expense_account`, `default_expense_account` | Seed rates, classify stock, identify the GST clearing account and choose stock adjustment expense. Perpetual inventory defaults on. | [I-TXN-019](/kb/rules/i-txn-1/#i-txn-019) to [I-TXN-025](/kb/rules/i-txn-1/#i-txn-025), [I-TXN-144](/kb/rules/i-txn-2/#i-txn-144) to [I-TXN-155](/kb/rules/i-txn-2/#i-txn-155) |
| `archive_party_info_days` | Reuse a completed public lookup newer than the cutoff. The default is seven days. A false duration disables reuse. | [I-TXN-300](/kb/rules/i-txn-3/#i-txn-300) |
| Buying Settings `set_valuation_rate_for_rejected_materials`, `bill_for_rejected_quantity_in_purchase_invoice` | Rejected material valuation defaults off and rejected quantity billing defaults on. Both are required to add rejected quantity to the valuation basis. | [I-TXN-293](/kb/rules/i-txn-3/#i-txn-293) to [I-TXN-294](/kb/rules/i-txn-3/#i-txn-294) |
| Accounts Settings `automatically_fetch_payment_terms` | Defaults off. Enables automatic terms from a qualifying common sales order when rebuilding the invoice schedule. | [I-TXN-297](/kb/rules/i-txn-3/#i-txn-297) to [I-TXN-298](/kb/rules/i-txn-3/#i-txn-298) |

## Scheduled and background work

No periodic job in the extracted schedule targets these modules. Work is event-driven. Registration checks enqueue a short-queue refresh after commit with a job identifier derived from number, day and hour. The worker can save without normal permissions. Its validation callback logs defects after the transaction is committed ([I-TXN-064](/kb/rules/i-txn-1/#i-txn-064) to [I-TXN-065](/kb/rules/i-txn-1/#i-txn-065), [I-TXN-267](/kb/rules/i-txn-3/#i-txn-267)). Fresh public autofill success also queues a long-queue registration update. An archive hit avoids this fetch. The nonthrowing lookup clears caught failures and can suppress fresh requests for 60 seconds after a server error ([I-TXN-300](/kb/rules/i-txn-3/#i-txn-300)).

After the sales filing and validation checks, API-enabled automatic generation dispatches a Pending invoice with throwing disabled. This ends the submission handler on both dispatch paths. Otherwise an automatic Pending waybill can run for an ordinary sale excluding returns and debit notes. The purchase handler checks API access, automatic invoicing and Pending status. After commit, a waiting request with a responsive portal defers work until after the response. Other requests use the dedicated GST queue when configured or the short queue otherwise ([I-TXN-187](/kb/rules/i-txn-2/#i-txn-187), [I-TXN-193](/kb/rules/i-txn-2/#i-txn-193) to [I-TXN-196](/kb/rules/i-txn-2/#i-txn-196), [I-TXN-264](/kb/rules/i-txn-3/#i-txn-264)).

Deferred cancellation reloads with permission and checks current identifiers and API access. Automatic invoice cancellation takes priority. A linked waybill cancellation commits first outside tests, so it survives an IRN failure. Otherwise an ineligible invoice can still allow independent waybill cancellation. For codes one to four, invoice reasons are Duplicate, Data Entry Mistake, Order Cancelled and Others. Waybills exchange the middle two. Send the identifier, mapped code and remark or reason. The invoice log keeps the original reason and uses the current time for text error code 9999. Clear the IRN, persist the resulting status and save a version. A waybill is cancelled through the invoice API only for a sandbox Sales Invoice with an IRN that is neither return nor debit note; its log takes the current time on response error 312. Waybill cleanup removes matching attached PDFs ([I-TXN-264](/kb/rules/i-txn-3/#i-txn-264), [I-TXN-271](/kb/rules/i-txn-3/#i-txn-271) to [I-TXN-273](/kb/rules/i-txn-3/#i-txn-273), [I-TXN-299](/kb/rules/i-txn-3/#i-txn-299)).

## Callable methods

All names below are relative to `india_compliance.gst_india`. The payment outstanding method replaces the ERPNext Payment Entry method of the same name.

| Method | Purpose and access | Rules |
|---|---|---|
| `overrides.company.make_default_tax_templates` | Install tax defaults with Company write permission. Resolve company accounts by label, retaining the last returned name even for disabled or group records. | [I-TXN-021](/kb/rules/i-txn-1/#i-txn-021) to [I-TXN-025](/kb/rules/i-txn-1/#i-txn-025), [I-TXN-258](/kb/rules/i-txn-3/#i-txn-258) to [I-TXN-261](/kb/rules/i-txn-3/#i-txn-261), [I-TXN-288](/kb/rules/i-txn-3/#i-txn-288) |
| `overrides.company.get_default_print_options` | Return static bank or registration print choices. | [I-TXN-026](/kb/rules/i-txn-1/#i-txn-026) |
| `overrides.item_tax_template.get_valid_gst_accounts` | Return account groups and negative-rate choices with template read permission. | [I-TXN-034](/kb/rules/i-txn-1/#i-txn-034), [I-TXN-048](/kb/rules/i-txn-1/#i-txn-048) |
| `overrides.party.update_docs_with_previous_gstin` | Save supplied replacements with document save permissions. | [I-TXN-007](/kb/rules/i-txn-1/#i-txn-007) |
| `overrides.payment_entry.get_outstanding_reference_documents` | Enrich standard outstanding results with visible purchase reconciliation states. | [I-TXN-159](/kb/rules/i-txn-2/#i-txn-159), [I-TXN-301](/kb/rules/i-txn-3/#i-txn-301) to [I-TXN-302](/kb/rules/i-txn-3/#i-txn-302) |
| `overrides.payment_entry.update_party_details` | Resolve default customer address and refresh supply details. | [I-TXN-163](/kb/rules/i-txn-2/#i-txn-163) |
| `overrides.subcontracting_transaction.get_relevant_references` | Parse text filters and return the first column of each search by type, requiring linked stock entries. | [I-TXN-219](/kb/rules/i-txn-2/#i-txn-219) |
| `overrides.subcontracting_transaction.get_subcontracting_receipt_references` | Supply a mapping directly. The wrapper validates the search field and paging inputs. Match text against the name and return name then posting date without applying the supplied paging. | [I-TXN-220](/kb/rules/i-txn-2/#i-txn-220), [I-TXN-281](/kb/rules/i-txn-3/#i-txn-281) to [I-TXN-283](/kb/rules/i-txn-3/#i-txn-283), [I-TXN-301](/kb/rules/i-txn-3/#i-txn-301) |
| `overrides.subcontracting_transaction.get_stock_entry_references` | Search submitted dispatches, optionally requiring a matching order. | [I-TXN-221](/kb/rules/i-txn-2/#i-txn-221), [I-TXN-301](/kb/rules/i-txn-3/#i-txn-301) |
| `overrides.transaction.get_party_details_for_subcontracting` | Resolve supplier address and fetched details after a Supplier read check. | [I-TXN-081](/kb/rules/i-txn-1/#i-txn-081) |
| `overrides.transaction.get_gst_details` | Determine place, party and template changes. The template row loader checks selection rights. | [I-TXN-082](/kb/rules/i-txn-1/#i-txn-082) to [I-TXN-090](/kb/rules/i-txn-1/#i-txn-090), [I-TXN-266](/kb/rules/i-txn-3/#i-txn-266) |
| `utils.taxes_controller.set_item_wise_tax_rates` | Return updated caller-supplied data for all or named rows without saving. | [I-TXN-226](/kb/rules/i-txn-2/#i-txn-226) to [I-TXN-228](/kb/rules/i-txn-2/#i-txn-228) |

## India-specific behaviour

### Registration formats

Apply these character tests after normalization. Letters in this table are uppercase English letters, digits are decimal digits, and an alphanumeric is either. The last character is also the check character in [I-TXN-001](/kb/rules/i-txn-1/#i-txn-001) except on the transporter path. [I-TXN-003](/kb/rules/i-txn-1/#i-txn-003) to [I-TXN-005](/kb/rules/i-txn-1/#i-txn-005) and [I-TXN-014](/kb/rules/i-txn-1/#i-txn-014) specify the selection and exceptions.

| Category | Ordered character groups |
|---|---|
| Ordinary registered format | Two digits, five letters, four digits, one letter, a nonzero digit or letter, one of Z, digits one through nine, A, B or D through J, then one alphanumeric. |
| Alternative government format | Two digits, four letters, five digits, one letter, one digit, Z, one digit. Either registered format is accepted for regular, composition, SEZ, deemed export and distributor categories. |
| Tax Collector | Two digits, five letters, four digits, one letter, a nonzero digit or letter, C, one alphanumeric. |
| Tax Deductor | Two digits, four letters, one alphanumeric, four digits, one letter, a nonzero digit or letter, D, one alphanumeric. |
| UIN Holders | Four digits, three letters, five digits, U or O, N, one alphanumeric. |
| Overseas | Four digits, three letters, five digits, NR and one alphanumeric. Alternatively use two nines, two digits, three letters, five digits, OS and one alphanumeric for OIDAR. |

The place and address checks use the following exact names and two-character numbers. A range covers both endpoints of the first three postal digits. A dash means no mapped prefix check. Address master validation uses the state name for the prefix check. The upload projection can check only the format of Indian postal codes ([I-TXN-010](/kb/rules/i-txn-1/#i-txn-010) to [I-TXN-011](/kb/rules/i-txn-1/#i-txn-011), [I-TXN-285](/kb/rules/i-txn-3/#i-txn-285), [I-TXN-290](/kb/rules/i-txn-3/#i-txn-290)).

| Number | State or territory | Postal prefixes |
|---|---|---|
| 01 | Jammu and Kashmir | 180–194 |
| 02 | Himachal Pradesh | 171–177 |
| 03 | Punjab | 140–160 |
| 04 | Chandigarh | 140, 160 |
| 05 | Uttarakhand | 244–263 |
| 06 | Haryana | 121–136 |
| 07 | Delhi | 110 |
| 08 | Rajasthan | 301–345 |
| 09 | Uttar Pradesh | 201–285 |
| 10 | Bihar | 800–855 |
| 11 | Sikkim | 737 |
| 12 | Arunachal Pradesh | 790–792 |
| 13 | Nagaland | 797–798 |
| 14 | Manipur | 795 |
| 15 | Mizoram | 796 |
| 16 | Tripura | 799 |
| 17 | Meghalaya | 793–794 |
| 18 | Assam | 781–788 |
| 19 | West Bengal | 700–743 |
| 20 | Jharkhand | 813–835 |
| 21 | Odisha | 751–770 |
| 22 | Chhattisgarh | 490–497 |
| 23 | Madhya Pradesh | 450–488 |
| 24 | Gujarat | 360–396 |
| 26 | Dadra and Nagar Haveli and Daman and Diu | 362, 396 |
| 27 | Maharashtra | 400–445 |
| 29 | Karnataka | 560–591 |
| 30 | Goa | 403 |
| 31 | Lakshadweep Islands | 682 |
| 32 | Kerala | 670–695 |
| 33 | Tamil Nadu | 600–643 |
| 34 | Puducherry | 533, 605, 607, 609, 673 |
| 35 | Andaman and Nicobar Islands | 744 |
| 36 | Telangana | 500–509, 518, 533 |
| 37 | Andhra Pradesh | 500–535 |
| 38 | Ladakh | 180, 181, 184, 190–191, 194 |
| 96 | Other Countries | — |
| 97 | Other Territory | — |

### Reporting units

[I-TXN-249](/kb/rules/i-txn-3/#i-txn-249) gives precedence to configured units. The fallback recognizes either the uppercase code or the uppercase description. For duplicate descriptions use the first code in dictionary order.

| Unit code | Recognized description | Unit code | Recognized description |
|---|---|---|---|
| BAG | BAGS | BAL | BALE |
| BDL | BUNDLES | BKL | BUCKLES |
| BOU | BILLION OF UNITS | BOX | BOX |
| BTL | BOTTLES | BUN | BUNCHES |
| CAN | CANS | CBM | CUBIC METERS |
| CCM | CUBIC CENTIMETERS | CMS | CENTIMETERS |
| CTN | CARTONS | DOZ | DOZENS |
| DRM | DRUMS | GGK | GREAT GROSS |
| GMS | GRAMMES | GRS | GROSS |
| GYD | GROSS YARDS | KGS | KILOGRAMS |
| KLR | KILOLITRE | KME | KILOMETRE |
| LTR | LITRES | MLT | MILILITRE |
| MTR | METERS | MTS | METRIC TON |
| NOS | NUMBERS | OTH | OTHERS |
| PAC | PACKS | PCS | PIECES |
| PRS | PAIRS | QTL | QUINTAL |
| ROL | ROLLS | SET | SETS |
| SQF | SQUARE FEET | SQM | SQUARE METERS |
| SQY | SQUARE YARDS | TBS | TABLETS |
| TGM | TEN GROSS | THD | THOUSANDS |
| TON | TONNES | TUB | TUBES |
| UGS | US GALLONS | UNT | UNITS |
| YDS | YARDS |  |  |

## Reports

The package supplies an embedded GST breakdown for forms and prints. There is no standalone report definition in this checklist. The breakdown answers how much taxable value and component tax belong to each classification or item on the current document. It requires a place, company registration and active validation. It has no independent date or company filters ([I-TXN-124](/kb/rules/i-txn-2/#i-txn-124), [I-TXN-268](/kb/rules/i-txn-3/#i-txn-268)). The resolver returns `gst_breakup_table` even if prerequisites fail or rendering produces nothing, with null in those cases. Otherwise remove newlines and nonoverlapping groups of four spaces. Shorter remainders survive ([I-TXN-123](/kb/rules/i-txn-2/#i-txn-123) to [I-TXN-124](/kb/rules/i-txn-2/#i-txn-124)).

The first column identifies HSN/SAC or item. HSN grouping also keys on the first nonzero rate among central, state and integrated tax. Item grouping falls back to item name. Taxable Amount sums each rounded line value. Interstate supply shows IGST, local supply shows CGST and SGST. Either nonzero cess adds both cess columns. Each column retains the first rate and accumulates individually rounded amounts at tax-row amount precision. Suppress the percentage only for a zero rate with nonzero amount. Display INR and use magnitudes on returns. This grouping differs from electronic item grouping in [I-TXN-246](/kb/rules/i-txn-3/#i-txn-246) to [I-TXN-251](/kb/rules/i-txn-3/#i-txn-251).

## Porting notes

- Keep requested field changes separate from persistent writes. Load-only registrations and virtual values are absent from bare reads. Direct party, asset and inward supply updates bypass regular save hooks. Preserve before-save snapshots for changed-field tests and scope comparisons ([I-TXN-006](/kb/rules/i-txn-1/#i-txn-006), [I-TXN-012](/kb/rules/i-txn-1/#i-txn-012), [I-TXN-120](/kb/rules/i-txn-1/#i-txn-120) to [I-TXN-123](/kb/rules/i-txn-2/#i-txn-123), [I-TXN-141](/kb/rules/i-txn-2/#i-txn-141), [I-TXN-152](/kb/rules/i-txn-2/#i-txn-152), [I-TXN-202](/kb/rules/i-txn-2/#i-txn-202)).
- Preserve collection order and distinguish an absent key from a supplied zero. Template fallback, the single matching deduction convention, duplicate address keys, the first GST rate and both last-row corrections depend on these details. In particular, the shipped negative sales reverse charge rows lose their original sign when a nonstandard setup rate is substituted ([I-TXN-022](/kb/rules/i-txn-1/#i-txn-022), [I-TXN-034](/kb/rules/i-txn-1/#i-txn-034), [I-TXN-083](/kb/rules/i-txn-1/#i-txn-083), [I-TXN-097](/kb/rules/i-txn-1/#i-txn-097), [I-TXN-101](/kb/rules/i-txn-1/#i-txn-101), [I-TXN-107](/kb/rules/i-txn-1/#i-txn-107), [I-TXN-253](/kb/rules/i-txn-3/#i-txn-253), [I-TXN-258](/kb/rules/i-txn-3/#i-txn-258)).
- Use a consistent rounding implementation. The custom charge path includes native whole-unit rounding. Framework conversion, progressive portal errors and live item cumulative allocation have different intermediate steps. Treat stored detail reconstruction as a separate path and test missing item links ([I-TXN-105](/kb/rules/i-txn-1/#i-txn-105) to [I-TXN-108](/kb/rules/i-txn-1/#i-txn-108), [I-TXN-230](/kb/rules/i-txn-2/#i-txn-230), [I-TXN-234](/kb/rules/i-txn-2/#i-txn-234) to [I-TXN-237](/kb/rules/i-txn-2/#i-txn-237), [I-TXN-250](/kb/rules/i-txn-3/#i-txn-250)).
- Maintain permission-filtered searches, restricted template reads and request-local flags independently. The bulk registration endpoint relies on each save and does not recheck the prior number. A stale selection can overwrite intervening edits. Category uniqueness and payment duplicate checks use reads before writes. A port should exercise interleaved requests against these paths ([I-TXN-007](/kb/rules/i-txn-1/#i-txn-007), [I-TXN-027](/kb/rules/i-txn-1/#i-txn-027), [I-TXN-169](/kb/rules/i-txn-2/#i-txn-169), [I-TXN-219](/kb/rules/i-txn-2/#i-txn-219) to [I-TXN-221](/kb/rules/i-txn-2/#i-txn-221), [I-TXN-266](/kb/rules/i-txn-3/#i-txn-266)). Grouped subcontracting searches ordinarily return newest records first without a row limit. PostgreSQL skips the grouped ordering ([I-TXN-283](/kb/rules/i-txn-3/#i-txn-283), [I-TXN-301](/kb/rules/i-txn-3/#i-txn-301)).
- Preserve the expense bridge and temporary item markers until the host has merged the batch. Avoid eagerly loading the warehouse map. Cache invalidation after singleton edits matters. Lookup per item template, per payment reference and per address can dominate large batches. The stock correction edits the first matching line, so changing ledger order can change results ([I-TXN-016](/kb/rules/i-txn-1/#i-txn-016), [I-TXN-078](/kb/rules/i-txn-1/#i-txn-078), [I-TXN-145](/kb/rules/i-txn-2/#i-txn-145) to [I-TXN-155](/kb/rules/i-txn-2/#i-txn-155), [I-TXN-168](/kb/rules/i-txn-2/#i-txn-168) to [I-TXN-171](/kb/rules/i-txn-2/#i-txn-171)).
- A posted return, cancellation, amendment and partial unlink are separate operations. Do not reuse return sign normalization for cancellation. A partial reversal obtains explicit rows without the fallback voucher lock. Run portal work only after commit so rolled-back submissions cannot create external documents ([I-TXN-091](/kb/rules/i-txn-1/#i-txn-091) to [I-TXN-095](/kb/rules/i-txn-1/#i-txn-095), [I-TXN-113](/kb/rules/i-txn-1/#i-txn-113), [I-TXN-180](/kb/rules/i-txn-2/#i-txn-180), [I-TXN-196](/kb/rules/i-txn-2/#i-txn-196), [I-TXN-269](/kb/rules/i-txn-3/#i-txn-269) to [I-TXN-270](/kb/rules/i-txn-3/#i-txn-270)).

## Open questions

1. Which integration guarantees prevent simultaneous recovery of a delinked payment entry from creating duplicate payment ledger rows? The regional existence checks alone supply no lock ([I-TXN-169](/kb/rules/i-txn-2/#i-txn-169)).
2. What should happen if payment cancellation reconstructs a batch while a previously posted adjustment is suppressed by the duplicate check? Preserve that ordering until the replacement’s cancellation tests cover the case ([I-TXN-169](/kb/rules/i-txn-2/#i-txn-169), [I-TXN-270](/kb/rules/i-txn-3/#i-txn-270)).
3. Can the port distinguish GST heads used only as deductions when another tax keeps the payment tax total nonzero? The existing summary filters on the total and can include those heads ([I-TXN-172](/kb/rules/i-txn-2/#i-txn-172)).
4. Does the signed refund subtraction give the intended total on a return upload ([I-TXN-240](/kb/rules/i-txn-2/#i-txn-240))?
5. Does a missing read permission on one of the related record types really interrupt an ordinary party save? This was inferred from the query engine, not tested ([I-TXN-006](/kb/rules/i-txn-1/#i-txn-006)).
6. Which roles may create a GST Return Log when the filing gate records an exception ([I-TXN-265](/kb/rules/i-txn-3/#i-txn-265))?
7. What does the framework return for a party-name lookup with an empty record key ([I-TXN-277](/kb/rules/i-txn-3/#i-txn-277))?
8. Do Subcontracting Order and Receipt carry `company_address`, which the inherited geography check reads ([I-TXN-206](/kb/rules/i-txn-2/#i-txn-206))?
9. Must the two child-item filters of the return receipt search match the same row ([I-TXN-220](/kb/rules/i-txn-2/#i-txn-220))?
10. What happens in a form with a PAN field when the browser check reads characters from an emptied GSTIN ([I-TXN-310](/kb/rules/i-txn-3/#i-txn-310))?

## Rule catalogue

| Page | Rules |
|---|---|
| [Part 1](/kb/rules/i-txn-1/) | I-TXN-001 to I-TXN-121 |
| [Part 2](/kb/rules/i-txn-2/) | I-TXN-122 to I-TXN-241 |
| [Part 3](/kb/rules/i-txn-3/) | I-TXN-242 to I-TXN-332 |
