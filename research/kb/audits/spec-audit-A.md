# Spec audit A

60 sampled requirements (no gap rows in the sample). Every cited rule record was opened.

| Family | Faithful | Minor | Wrong | Unsupported |
|---|---|---|---|---|
| gst-transactions | 9 | 3 | 0 | 0 |
| gst-returns | 10 | 2 | 0 | 0 |
| manufacturing | 5 | 6 | 1 | 0 |
| trade-cycles | 8 | 2 | 2 | 0 |
| inventory-documents | 6 | 5 | 1 | 0 |
| Total | 38 | 18 | 4 | 0 |

Omitted refusals and boundaries are recorded per item in spec-audit-A.jsonl.

## Wrong

### MFG-R-078 (manufacturing.md)
- "consumption is transferred - consumed, or the required quantity pro rata on BOM basis" (E-MFG-WO-208): Transferred minus consumed applies only when the basis is not BOM AND material transfer is not skipped. With transfer skipped, the pro-rata required quantity is used whatever the basis. Following the page would consume nothing for skip-transfer orders on a non-BOM basis.

### TRD-R-234 (trade-cycles-3.md)
- "of sales and point-of-sale invoices that move stock or are internal transfers" (E-CTL-TRADE-193): Processes Delivery Note and Sales Invoice; POS Invoice only for a standalone return (which also needs stock update). Ordinary stock-moving POS invoices are not processed.

### TRD-R-133 (trade-cycles-2.md)
- "not on point-of-sale documents" (E-ACC-PRICE-TAX-521): The document method that applies a chosen shipping rule has no point-of-sale exemption; only the totals pass (462) skips POS.

### STK-R-432 (inventory-documents-3.md)
- "producible = minimum over materials" (E-SUBCON-135): Minimum is over customer provided material rows with a required quantity only. Including other materials (nothing received) would give zero and block work orders.

## Minor

### GST-R-084 (gst-transactions-2.md)
- "added only from the rollout date for types 2 and 4" (I-CONST-SETUP-040): In sandbox the distinct ship-to GSTIN requirement is on immediately; the date gate applies only outside sandbox.

### GST-R-066 (gst-transactions-2.md)
- "The posting date is on or after the start date" (I-EINV-EWB-200): A sandbox Purchase Invoice needs a resolvable start date but then accepts any posting date.
- ""Do Not Generate" (default)" (I-EINV-EWB-199): Cited rules state no default. (True per uncited I-EINV-EWB-369 and I-CONST-SETUP-130.)
- "the self-invoice path is applied to any posting date that passes the start dates" (I-EINV-EWB-196): The server self-invoice rule itself has no start date condition; the note garbles this.

### GST-R-404 (gst-transactions-6.md)
- "The source passes the response key on even when the reply has none" (I-EINV-EWB-058): Says the client "decrypts any response key with the session key"; it states nothing about behaviour when the key is absent.

### GSTR-R-414 (gst-returns-6.md)
- "Exempt and non-GST purchases split" (I-GSTR3B-ISD-233): The split applies when the combined composition group (composition, exempt, nil) or the non-GST category is selected; composition and nil are not named.

### GSTR-R-138 (gst-returns-3.md)
- "in Ready to File only the filing tab stays" (I-GSTR1-218): Books, unfiled and reconcile tabs are hidden; the errors tab is hidden only when there are no errors.
- "Staleness and failure events warn the matching open form" (I-GSTR1-216): The missing-credentials and generation-failure events are not filtered against the current selection.

### MFG-R-025 (manufacturing.md)
- "two assemblies mapped to one item with different materials" (E-MFG-BOM-PLAN-347): For the operation plan, any two BOM nodes mapped to the same item are a problem, even with identical materials (the different-materials test, 357, is the part-tree plan).
- "sibling assemblies sharing an item" (E-MFG-BOM-PLAN-356): Two sibling rows with the same item are a problem if either one has children (assembly plus leaf too).

### MFG-R-022 (manufacturing.md)
- "finished quantity, company, currency, costing basis, optional routing" (E-MFG-BOM-PLAN-031): Cited rules cover finished item and company, not finished quantity, currency or costing basis as design fields. (They are in uncited E-MFG-BOM-PLAN-032 and 034.)

### MFG-R-072 (manufacturing.md)
- "With sub-operations, completion needs a running log" (E-MFG-WO-206): The running-log check applies only when an End Time is supplied; without one it is skipped.

### MFG-R-051 (manufacturing.md)
- "flattened when multi-level is on, default on" (E-MFG-WO-357): Says exploded when multi level is on; no cited rule states a default.

### MFG-R-027 (manufacturing.md)
- "estimated raw material cost rolled up the part tree" (E-MFG-BOM-PLAN-369): For a design that produces an item at each operation, the part-tree cost is then replaced by the cost of the operation plan materials.

### MFG-R-017 (manufacturing.md)
- "consumed per unit = stock quantity / BOM quantity" (E-MFG-BOM-PLAN-216): Says consumption per unit is computed; none of the three cited rules gives the formula.

### TRD-R-134 (trade-cycles-2.md)
- "Each charge row must use ... a cost centre of the company" (E-ACC-PRICE-TAX-188): Rows with no cost center are skipped; a cost center is checked only when present.

### TRD-R-291 (trade-cycles-3.md)
- "none gives no rate" (E-CTL-TRADE-398): A missing standard cost record yields null "for fallback": the lookup goes on to fallback pricing rather than ending with no rate.

### STK-R-264 (inventory-documents-3.md)
- "topping up with available serials or batches (creation order)" (E-STK-PLAN-285): Cited rules give creation order for batches only (287). Serials (286) come from a lookup with no stated order; uncited E-STK-PLAN-250 says FIFO cannot be relied on when other reservations exist.

### STK-R-006 (inventory-documents.md)
- "Before anything else at validation the system must refuse ... a posting-time instant earlier than the outgoing entry's" (E-STK-ENTRY-014): Only reference company and parentage come first; work order context, warehouse company and duplicate bundle precede the posting-time check (the page's own next bullet says so).

### STK-R-185 (inventory-documents-2.md)
- "Production plan demand is reserved after that" (E-STK-RCPT-DLV-320): No cited rule orders plan reservation after sales order reservation. (True per uncited E-STK-RCPT-DLV-289.)

### STK-R-133 (inventory-documents-2.md)
- "from all submitted vouchers" (E-STK-RCPT-DLV-128): Says only "recompute landed amounts"; no cited rule says which vouchers are summed.

### STK-R-172 (inventory-documents-2.md)
- "sum of each billed amount capped at its own reference" (E-STK-RCPT-DLV-400): Each ABSOLUTE billed amount is capped at its absolute reference; rounding is nearest-even.
