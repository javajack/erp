# Notes for the assets-projects page

## Files written
assets-projects.md and assets-projects-2.md to -5.md (sidebar order 18 to 22), 157 requirements, AST-R-001 to AST-R-157.

## Read
- Chapters E-ASSETS.md and E-PROJECTS.md: in full.
- Rule files: every rule of E-ASSETS.jsonl (276) and E-PROJECTS.jsonl (332), first to last: statement, conditions, steps, formula, settings, errors, ledger effects, edge cases, porting notes, open questions. The tests field was seen only as a truncated first 160 characters; sources fields were not opened and nothing under sources/ was read.
- Research: claim files 04 and 02 filtered by topic keywords to confirmed or high-confidence claims, plus the depreciation, books and Schedule III section of report 02 and keyword hits in report 04. The two reports were not read in full.

## Coverage (cited in the page)
| Package | Cited | Total |
|---|---|---|
| E-ASSETS | 276 | 276 |
| E-PROJECTS | 332 | 332 |

No calculation, posting, validation, state or automation rule is left out. Citation does not mean full restatement: data-model, permission, report and screen-behaviour rules are often summarised in a table row or a grouped requirement, and some screen rules are only listed (timer, pickers, list indicators, dialogs).

## Checks
- check_synthesis.py on the five files: OK.
- Ten requirements (finance book validation, first and last row, weighted shifts, invoice allocations, completing a log, disposal lines, cost drivers, date conflicts, budget stages, time log rates) were compared with their rule records after writing; one was corrected (the order of the residual check is not stated).
- Worked examples were computed from the rules. Examples that depend on an unclear point say so.

## Unsure
- Date and amount of the last prorated schedule row (E-ASSETS-182): statement and formula differ on the date.
- Income-root depreciation expense account: E-ASSETS-088 posts it, E-ASSETS-089 would not link or reduce. This is my reading of the two rules together, not stated by either.
- Order-stage budget comparison against current-year orders only (E-PROJECTS-101, E-PROJECTS-115): also my inference.
- That disposal lines of a sale balance only with the sales document's receivable is inferred (E-ASSETS-103, E-ASSETS-058).
- The split-journal replacement by a transfer journal, the concurrency requirements and other lines starting "Design decision" are our choices.
- Test hints are my short descriptions; the named source test is the first one found among the cited rules and may cover only part of the requirement.

## Contradictions or faults found in the knowledge base
- E-ASSETS-182: posting date moved by used days minus one, against formula "date = final boundary"; "used days" is undefined in the branch without an opening balance.
- E-ASSETS-088 against E-ASSETS-089 (income-root case above).
- E-PROJECTS-084 (browser resets billing hours to worked hours) against E-PROJECTS-287 (server keeps a reduced value).
- E-PROJECTS-171 (margin without expense claims) against E-PROJECTS-127 and E-PROJECTS-133 (cost with them).
- E-PROJECTS-085 (no rounding) against E-PROJECTS-306 (rounded base values).

## Not covered
- Research with only medium confidence (Schedule II useful lives, 5 percent residual, extra shift, audit trail rule) is mentioned but not used.
- No competitor or user pain research exists for this domain beyond claims 04-323 and 04-341.
- Sales invoice posting of an asset sale, the budget enforcement engine, and stock valuation are outside these packages.
