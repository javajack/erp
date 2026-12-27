# Sweep audit E1: SEC1 records not covered by the earlier sample

27 December 2026. Records file: research/modules/sweep-SEC1.jsonl. Verdicts: research/modules/sweep-audit-E1.jsonl.

## Counts

- Sampled: 49
- Ok: 37
- Problem: 12, all fixed on the page (firm-points 9, matches 1, law-changed 2)

## Problems

- SWEEP-SEC1-1 (firm-points): Manual output-tax reversal had no cap or link to a later credit note, so tax could be reversed above the original or twice.
- SWEEP-SEC1-7 (firm-points): Hand-added tax adjustment after the cutoff (ecommerce R-027 and edge 1, hotel R-031) omitted the core rule that only a person may override computed tax, with a reason.
- SWEEP-SEC1-8 (matches): Petrol R-018 and R-037 dropped the approval without stating ask for a reason, so they fell to the section default of warn.
- SWEEP-SEC1-9 (firm-points): Sale without an order from an unallocated UPI advance had no guard against a second sale when the order arrives.
- SWEEP-SEC1-10 (law-changed): Hotel returns text weakened "needs the company GSTIN" for an e-invoice to "should carry".
- SWEEP-SEC1-13 (firm-points): A second settlement line differing only in amount under the same reference could be posted on top of the first.
- SWEEP-SEC1-14 (firm-points): Hand incentive accrual could be accrued again when a parameter for the same shipping bill loads later.
- SWEEP-SEC1-26 (firm-points): Hand-set integrated tax omitted the mandatory reason for a place-of-supply or tax override (hotel R-014, edge 5).
- SWEEP-SEC1-36 (firm-points): Same-line credit claim above the computed figure had no bound at the tax on the purchase or against claiming twice.
- SWEEP-SEC1-53 (law-changed): Guideline fact that sales from a nozzle beyond the legal limit stop (S-PET-032) was lost from the licences row and edge 13.
- SWEEP-SEC1-56 (firm-points): An opening totaliser below the previous closing passed at warn, which would bill the same litres twice.
- SWEEP-SEC1-64 (firm-points): Manual tender clearing had no guard against clearing again when the settlement line arrives.

No record line or register row was changed: each "now" still describes the page.

## Whole-diff check

The diffs against 5351d26 for the five sector pages were read in full. A token comparison of removed and added lines found no changed figure, parameter name or claim id (the three changed bullet-list lines were compared by eye). No untagged hunk changes a statement of law.

## Judgement calls left as they are

- Society records 41 and 47 (fund use and waiver of dues without a resolution) stay at warn. F10 could be read to cover members' money, which would make them ask for a reason.
- Record 38: "stop applying section 9(5) treatment by default" keeps the editor's wording; the law itself is stated in the rate and tax text and in SEC-HTL-R-033.
- Exporters SEC-EXP-R-004 says a government system "may" reject the refund; the restriction itself is still stated in the route table.
