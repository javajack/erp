# Notes for manufacturing.md

## What was read
- Chapters read in full: E-MFG-BOM-PLAN, E-MFG-WO, E-MFG-REST, E-SUBCON.
- Rule files: all records of all four (E-MFG-BOM-PLAN 653, E-MFG-WO 475, E-MFG-REST 389, E-SUBCON 299) were read in compact form (statement, conditions, steps, formula, settings, errors, edge cases, porting notes, open questions, confidence). Source locations, triggers and ledger_effects fields were not read record by record. Tests fields were used by script to pick the traceability hints.
- Rules cited: 1029 distinct. Rules not cited were judged to be detail below page level; they were not each checked off.
- Research: the two named files were searched by keyword and only the relevant claims and sections were read, not the whole documents.

## Verification
- check_synthesis.py: OK.
- Re-read against rule records: MFG-R-013, 021, 039, 053, 056, 072, 089, 092, 095, 100, 108, 113. Corrected: 013 (conversion factor on valuation and last purchase rates), 089 (from and to times are not shown to be mandatory), 092 (order of purchase and work order supply). Calculation 3 step 5 also corrected.
- The other requirements were not re-verified one by one.

## Unsure points
- Test hints are matched by word overlap between requirement and test name; some may fit loosely. Hints marked "(no matching test)" are proposals.
- Non-high-confidence records: E-MFG-BOM-PLAN-141:medium, E-MFG-BOM-PLAN-185:medium, E-MFG-BOM-PLAN-282:medium, E-MFG-BOM-PLAN-288:medium, E-MFG-BOM-PLAN-313:medium, E-MFG-BOM-PLAN-356:medium, E-MFG-BOM-PLAN-380:medium, E-MFG-BOM-PLAN-594:medium, E-MFG-BOM-PLAN-635:medium, E-MFG-WO-204:medium, E-MFG-WO-261:medium, E-MFG-WO-291:medium, E-MFG-WO-343:medium, E-MFG-WO-397:medium, E-MFG-WO-407:medium, E-MFG-WO-417:medium, E-MFG-WO-426:medium, E-MFG-WO-439:medium, E-MFG-WO-451:medium, E-MFG-REST-006:medium, E-MFG-REST-075:medium, E-MFG-REST-132:medium, E-MFG-REST-139:medium, E-MFG-REST-153:medium, E-MFG-REST-155:medium, E-SUBCON-262:medium.
- Worked examples use invented numbers; example 7 assumes a single order line.

## Contradictions and oddities in the knowledge base
- Two lead-time methods: E-MFG-BOM-PLAN-443/444 (shift working minutes, capacity) against E-MFG-REST-316 (1,440-minute day, no capacity).
- E-MFG-BOM-PLAN-634 and E-MFG-BOM-PLAN-638 use different default warehouses.
- Work order status text differs in case: E-MFG-WO-014 and E-MFG-WO-018.
- research/deep/15 cites claims 15-173, 15-294, 15-295, 15-325 and 15-302 as user pain points; they are medium confidence and unaudited, so this page does not use them. It also cites 01- and 04- claims on job-work time limits which are outside the claim files named for this page.
