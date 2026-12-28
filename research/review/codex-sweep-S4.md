# S4 review · Compliance and adaptability · 28 December 2026

Reviewed all 10 pages and retained 102 requirements. The log records 90 changes and open issues, 68 high and 22 medium. The claims ledger contains 49 primary-source entries. Rates and dates serve as dated tests. The five firm points apply across every channel.

## Ten findings that matter most

1. **A short payment could invent a tax asset.** Apply only identified deductions. Keep the unexplained amount collectible and reconcile each invoice to evidence. S4-19, 86.
2. **A single deduction could trip every later threshold.** Test single and cumulative bases separately. Replay late entries in event order and serialize shared limits across TANs. S4-22 to 24.
3. **A payment date could select the wrong Act or PAN status.** Use the row's actual trigger, including deemed credits and collection on earlier debit or receipt. Route combined statements separately. S4-16 to 20, 81.
4. **Supplier disputes and March bills could escape review.** Start from acceptance, track written terms and revisit post-close payments. Separate principal timing, interest and Form I. S4-30 to 32.
5. **GST eligibility could be overstated.** Acceptance, availment and use need separate records. Non-payment and supplier default can affect the same credit without duplicating reversal or reclaim. S4-46 to 48.
6. **A headline rate misses important exceptions.** Exercise staggered goods changes, hotel credit, waste purchases, direct ISD allocations and future recipient invoicing independently. S4-43, 49, 50, 53, 74.
7. **Payroll calendars missed distinct duties.** Split September PF, separate wage and exit deadlines, and track ESI contributions, Form 2 and monthly Form 8B independently. S4-35 to 38, 80.
8. **A timeout could lead to a second submission.** Bind approval to the exact packet. Reconcile by original intent before retry. Separate book, payment and portal outcomes. S4-4 to 6, 89.
9. **Publication alone cannot reproduce a decision.** Preserve effective, recorded and activation history. Pin inputs and bundle versions. Distinguish replay from correction transport. S4-59, 62 to 66.
10. **Extensions could overrule user choices or expose pay.** Keep business levels adjustable, enforce field grants on derived data and track DPDP phases independently of retention holds. S4-7, 25, 75 to 79.

## Redesign

Use one allocation ledger for advances, credits, challans and settlements. Every movement consumes a known balance and every correction links back. Give owners an aged cash and exception view and accountants the same rows with evidence. Test content-only changes against a fixed engine and adapter set. New authentication protocols and missing calculation primitives still need software.

## Cross-part issues left with their owners

- `product/flexibility-register.md` keeps SWEEP-CMP-21 as a refusal. Preserve questionable certificates for review without fabricating capacity. Clarify SWEEP-CMP-10 and the no-gaps wording in `core/documents.md` alongside its provisional issuance path.
- `evidence/payroll-and-labour-rules.md` still treats ESI procedures as secondary. Compare the Gazette sources in `R-CMP-013`, `R-CMP-014` and `R-CMP-043`.
- `roadmap/verify-before-build.md` describes the January recipient change as announced. `R-CMP-021` establishes notification. Live acceptance and straddling documents still need checks.

## Limits

This is a specification review. No production filing or engine replay was run. Camofox search was supplemented by web search and direct official documents. The five page-end question lists cover GST endpoints and state rules, withholding exceptions and legacy utilities, entity and MSME edge cases, payroll implementation and privacy commencement. The research does not establish exhaustive coverage of later amendments or local schedules.
