# Payroll synthesis notes

Output: payroll.md, payroll-2.md to payroll-5.md (orders 8 to 12; the next page takes 13 unless renumbered).

## Read
- Chapters H-PAY-SLIP, H-PAY-RUN-TAX, H-REST: read in full.
- Rule records: H-PAY-SLIP all 381; H-PAY-RUN-TAX essentially all of 619; H-REST only the payroll-related subset (about 002-025, 073, 086-092, 097-100, 128, 145, 155, 159, 185-209).
- Research: claim files filtered to confirmed, or unaudited with high confidence (200 of 321 and 135 of 245). Report prose only skimmed at the end.

## Citation coverage (distinct rules cited / rules in package)
- H-PAY-SLIP 311 / 381; H-PAY-RUN-TAX 401 / 619; H-REST 32 / 219.
- Uncited rules are mostly field definitions, form behaviour, role grants, and HR topics in H-REST that belong to other pages.

## Checks
- check_synthesis.py reports OK for all five files.
- Ten requirements re-read against records: PAY-R-018, 031, 115, 134, 214, 223, 251, 310, 330, 351. No differences found.

## Unsure
- Traceability test hints are scenario names derived from upstream test symbols on the cited rules; they were not opened.
- Worked examples use invented figures; the June tax spread and arrears examples were computed by hand and not run.
- H-PAY-SLIP-209 month-end drift and H-PAY-RUN-TAX-617 are medium confidence, read from code and not executed.

## Odd or contradictory in the knowledge base
- H-PAY-RUN-TAX-083 and 542: gratuity method written to a field the calculation does not read.
- H-PAY-RUN-TAX-087: "Take Exact Completed Years" does not truncate to whole years.
- H-PAY-RUN-TAX-186 against H-PAY-SLIP-189: report uses 24/6 periods where assignments use 26/24.
- H-PAY-RUN-TAX-049: a test expects refusal where the calculation caps.
- H-PAY-SLIP-255, 096, 107 against H-PAY-RUN-TAX-283: no role can create benefit ledger rows.
- H-PAY-RUN-TAX-500 to 504 and several H-PAY-SLIP and H-PAY-RUN-TAX rules state the same facts twice; no conflict seen.
- Claim 03-033 (part year strictly over six months) differs from the ties-to-even rounding in H-PAY-RUN-TAX-087.

## 2026-12-26: payroll-6.md (H-PAY-RUN-TAX uncited rules)

- Read README-synthesis.md and the earlier page files of this family (traceability tables not read).
- Rule records: the 85 listed H-PAY-RUN-TAX records (all fields except tests in full; tests sampled) and H-PAY-SLIP-271.
- Ids start at PAY-R-401: the task asked for PAY-R-201, which part 3 already uses.
- PAY-R-146 (part 2) gives the repayment posting date as the slip end; H-PAY-RUN-TAX-546 and H-PAY-SLIP-271 say the slip posting date is passed and the slip end is the value date.
- H-PAY-RUN-TAX-516 and H-PAY-RUN-TAX-523 differ on whether a missing holiday calendar is refused when holidays are included.
- Front matter order 8 follows the task and equals that of payroll.md.
