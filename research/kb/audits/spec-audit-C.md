# Specification audit C

92 sampled items (76 requirements, 16 gap rows). Every cited rule record was opened for every item. Gap rows were also checked against the named specification pages; for longer neighbouring pages the check was by text search and the relevant sections.

| Family | faithful | minor | wrong | unsupported | Total |
|---|---|---|---|---|---|
| inventory-core | 12 | 0 | 0 | 0 | 12 |
| inventory-documents | 7 | 0 | 1 | 0 | 8 |
| trade-cycles | 8 | 0 | 0 | 0 | 8 |
| manufacturing | 7 | 1 | 0 | 0 | 8 |
| hr | 8 | 0 | 0 | 0 | 8 |
| payroll | 8 | 0 | 0 | 0 | 8 |
| gst-transactions | 8 | 0 | 0 | 0 | 8 |
| gst-returns | 7 | 1 | 0 | 0 | 8 |
| assets-projects | 6 | 1 | 1 | 0 | 8 |
| finance-gap-ledger | 8 | 0 | 0 | 0 | 8 |
| finance-gap-documents | 8 | 0 | 0 | 0 | 8 |
| **All** | 87 | 3 | 2 | 0 | 92 |

## Non-faithful items

### STK-R-175 (wrong) - inventory-documents-2.md

- "sum the original and earlier returns per warehouse" - E-STK-RCPT-DLV-411: Only receipts are limited to this warehouse. For sales the postings are grouped across all warehouses on these rows and on earlier rows of this return with the same reference. A per-warehouse cap would treat a delivery return into another warehouse differently.
- "a linked return without a tracking package takes the remaining balance" - E-STK-RCPT-DLV-410: Applies to unbundled receipt returns, and to delivery returns only when the row has no target warehouse, bundle or packed row; other rows use the rounded conversion.
- "Return and internal mapping ... computed per warehouse" - E-STK-RCPT-DLV-363: The cited mapping rules (353, 363, 382) cover returns only; none states internal mapping. E-STK-RCPT-DLV-353 and 382 also do not split by warehouse.

### MFG-R-028 (minor) - manufacturing.md

- "must hold ... demand rows each with a quantity" - E-MFG-BOM-PLAN-642: A forecast with no demand rows passes; only rows that exist need a quantity.

### GSTR-R-133 (minor) - gst-returns-3.md

- "Every download needs registration access and GSTR-1 export permission" - I-GSTR1-293: The cited rules state these checks for the books workbook (I-GSTR1-200) and the JSON (I-GSTR1-207) only; I-GSTR1-293, which covers the government spreadsheet and reconciliation workbook, states no permission or registration check.

### AST-R-065 (wrong) - assets-projects-3.md

- "On restore, under the India override ... cancel every linked journal" - E-ASSETS-098: The rule is titled "India disposal cancellation" and works from the disposal fiscal year; it names no restore event. Corroboration outside the cited set: E-ASSETS-097 (cited by AST-R-063) says the regional cancellation is invoked while depreciating up to a disposal, and the restore sequence E-ASSETS-096 does not invoke it. Building this on restore would leave the disposal-year tax-book depreciation in place at disposal and cancel it at the wrong event.

### AST-R-085 (minor) - assets-projects-3.md

- "deleting or discarding a Pending repair logs closure and queues the same" - E-ASSETS-222: Only the closure log is limited to Pending; delete and discard always request the status refresh.

## Omitted refusals and boundaries (not counted in verdicts)

19 requirements.

- INV-R-052: A Standard Cost default set only in Stock Settings produces no boundary. (E-STK-LEDGER-242)
- STK-R-430: Populating from a sales order refuses a service row without a finished good item. (E-SUBCON-128)
- STK-R-069: Reopening a Closed inward order is refused when its sales order is Closed or On Hold. (E-STK-ENTRY-392)
- TRD-R-225: Standard Cost rows dated before the latest revaluation boundary are refused (ties on cancellation by creation time). (E-CTL-TRADE-072) Cancellation is refused while a matching valuation repost is in progress. (E-CTL-TRADE-072)
- TRD-R-015: Alternative rows and rows that have alternatives are mapped only when selected. (E-SELL-ORDER-314)
- TRD-R-060: Portal submission is refused unless the request is submitted (and is POST only). (E-BUY-244) A submitted line that is not part of the request is refused. (E-BUY-247)
- MFG-R-038: Rejected warehouses are excluded from transfer source locations (untracked items). (E-MFG-BOM-PLAN-607)
- MFG-R-058: Close needs a submitted order that is not already Closed. (E-MFG-WO-442)
- MFG-R-098: A purchase order of the old subcontracting flow is refused. (E-SUBCON-158)
- HR-R-251: A promotion may change only a fixed list of eleven fields (grade, designation, department, branch, supervisor and others). (H-RECRUIT-PERF-263) An assignment linked to a promotion is refused unless that promotion is submitted and for the same employee. (H-CLAIMS-LIFECYCLE-597)
- HR-R-041: Encashment against a lapsed, non-carry allocation also posts an offsetting positive row. (H-LEAVE-224)
- PAY-R-118: The zero-days shortcut applies outside preview only. (H-PAY-SLIP-237)
- PAY-R-004: The payout method sets accrual only while flexible benefit is on. (H-PAY-SLIP-140)
- PAY-R-219: The draft journal is made only when the total to pay is positive. (H-PAY-RUN-TAX-153)
- PAY-R-320: Negative maximum amounts are refused on category and subcategory. (H-PAY-RUN-TAX-323)
- GST-R-050: Movement validation also checks repeated items, party status, transporter and category compatibility. (I-TXN-205)
- GSTR-R-214: A still-queued response is left alone for the next run. (I-GSTR2-RECO-052)
- GSTR-R-553: Branch turnover is read for the year before the distribution date on screen but before the purchase date in bulk creation. (I-GSTR3B-ISD-390) Bulk recipient lookup requires party type and party, and read access to party, Address and Turnover Record. (I-GSTR3B-ISD-117)
- AST-R-134: Parent task, child task and project date checks also apply. (E-PROJECTS-234)
