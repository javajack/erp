# Notes: inventory-core

## Sources read
- Chapters read in full: E-STK-ITEM, E-STK-LEDGER, E-STK-SERIAL, E-CTL-STOCK.
- Research: deep/15-inventory-products-india.md and its claims file; only usable claims cited.
- Rule records opened (approximate): E-STK-LEDGER nearly all records bearing on the ledger, valuation, reposting and closing (most of the package; not every report or audit record); E-STK-SERIAL nearly all of 001-343; E-STK-ITEM most of 001-515; E-CTL-STOCK about a third: 001-010, 013-099, 108-127, 157-168, 184-189, 291, 380-389, 413-435, 446.
- E-CTL-STOCK not opened: 011-012, 100-107, 128-156, 169-183, 190-379 (inspection, subcontracting, transfer bundles, return allocation), 390-412, 415, 436-445.

## Citation coverage (distinct rules cited / rules in package)
- E-STK-ITEM: 207 / 521
- E-STK-LEDGER: 167 / 488
- E-STK-SERIAL: 145 / 343
- E-CTL-STOCK: 74 / 444

Uncited rules were not turned into requirements. A cited id in a range means the requirement summarises it, not that every detail is restated.

## Not covered or only summarised
- Stock document lifecycles, reservation, planning: page inventory-documents.
- Quality inspection and subcontracting rules in E-CTL-STOCK: left to the documents and manufacturing pages; confirm those pages pick them up.
- Item search index, screen behaviour, record field definitions, permission grants, serial/batch import and selector screens, weekly valuation audit (settings table only), stock reports, most item-detail lookup conveniences.
- Test hints in section 12 are written for this page; source test names are appended where records have them.

## Verification
- check_synthesis.py prints OK for all five files.
- Re-read against records after drafting (well over ten requirements) and corrected: pooled batch valuation condition was inverted in the draft (E-STK-SERIAL-049); expired/disabled batch scope (E-CTL-STOCK-020, 022); same-warehouse transfer check depends on a setting (E-CTL-STOCK-428); reconciliation account checks apply under perpetual inventory (E-STK-ITEM-480); price packing-unit selection (E-STK-ITEM-255); rejected subcontracting quantity (E-STK-LEDGER-312).

## Unsure, or tensions in the knowledge base
- core/master-data and core/external-subledgers place inventory outside the platform; this page specifies it.
- Accounting repost deletes and regenerates entries (E-STK-LEDGER-402), against the platform's no-edit rule in core/posting-engine.
- Batch total refusal ignores negative batch permission (E-STK-SERIAL-121 versus E-STK-SERIAL-203).
- Claim 15-014 (negative stock switch excludes serial and batch items) is not obviously reflected in the rules.
- E-STK-ITEM-465: limit 600, message says 500. E-STK-ITEM-050 carries an unverified framework assumption.
- Effective valuation method is empty, not FIFO, for a company without one (E-STK-LEDGER-156); E-STK-SERIAL-049 agrees.
