# Notes for inventory-documents

## Output

inventory-documents.md, inventory-documents-2.md, inventory-documents-3.md, inventory-documents-4.md. 200 requirements (STK-R ids; numbering has intentional gaps). All four pass check_synthesis.py.

## Coverage

Target kinds are calculation, posting, validation, state and automation.

| Package | Target rules cited / total | All rules cited / total |
|---|---|---|
| E-STK-ENTRY | 313 / 313 | 320 / 456 |
| E-STK-RCPT-DLV | 380 / 380 | 380 / 1053 |
| E-STK-PLAN | 302 / 302 | 302 / 459 |
| E-STK-REST | 64 / 64 | 64 / 154 |
| E-SUBCON | 170 / 170 | 170 / 299 |

No target-kind rule is uncited. Some cited target rules describe form or screen behaviour; they are summarised briefly (for example STK-R-188, STK-R-226, STK-R-249, STK-R-301, STK-R-310 to STK-R-314).

Rules of other kinds (data model, naming, permission, defaulting, integration, report) are outside the coverage target and are mostly not cited. Permissions, field defaults, reports and integrations of these documents are therefore not specified on this page.
- E-STK-ENTRY: 136 uncited (data-model 17, defaulting 73, integration 27, permission 15, naming 2, report 2)
- E-STK-RCPT-DLV: 673 uncited (permission 44, defaulting 126, integration 53, data-model 434, naming 15, report 1)
- E-STK-PLAN: 157 uncited (permission 19, defaulting 48, report 8, integration 48, data-model 26, naming 8)
- E-STK-REST: 90 uncited (data-model 10, permission 9, report 58, integration 7, defaulting 6)
- E-SUBCON: 129 uncited (data-model 46, naming 13, permission 9, report 15, defaulting 21, integration 25)

Citation means a rule is referenced by a requirement. It does not mean every condition and edge case of that rule is restated: many requirements group several rules and compress them. A builder needs the rule record for exact detail, most of all for STK-R-188, STK-R-226, STK-R-267, STK-R-311 to STK-R-314 and the subcontracting cost requirements.

## What was read

- Brief, task file and the five domain chapters in full.
- Rule records: every target-kind rule of the five packages was opened (statement, conditions, steps, formula, settings, errors, edge cases, open questions). For E-STK-ENTRY the statements of the other kinds were also read. For the other four packages, rules of other kinds were not opened apart from the few used (for example settings lines).
- Research: claims ledger filtered to audit_verdict confirmed, or no verdict with confidence high (157 claims, claim text read). From the research note only the India, pain-point, differentiation, conflicts, requirements and audit sections were read.
- Spot re-check against rule records after writing: STK-R-101, 155, 181, 203, 213, 245, 261, 313, 406, 431. Wording was tightened in 101, 261 and 313. The other requirements were not re-checked a second time.

## Unsure or worth a second look

- Numerical examples in section 5 are constructed by me from the rules; they were not run against any system. The 105.01 case in 5.8 sits on a floating-point boundary.
- E-STK-RCPT-DLV-276 says receipt putaway does not exclude the source warehouse (it reads a field receipt lines do not use), while E-STK-PLAN-011 states that the source warehouse of each line is excluded. Both can be true, but a new build should decide it explicitly.
- Sales, request and receipt progress each use slightly different tolerance tests (more than 0.01 percentage points, or unrounded comparisons); they are stated per requirement and not unified.
- Test hints in the traceability table are test names recorded on the rules; the tests were not opened or run.
- E-STK-REST and E-SUBCON had one extraction pass.
- Sidebar order: the task asked for 4 onwards (parts use 4 to 7). The inventory-core pages already use overlapping order values, so the sidebar will need renumbering.
- Other packages were not searched for e-way bill, ITC-04 or pharmacy controls, so the gap statement in section 8 is about these five packages only.
