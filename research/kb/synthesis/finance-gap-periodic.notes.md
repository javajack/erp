# Notes: finance-gap-periodic

## Read
- Specification pages, in full: workflows/budgets-and-forecasts, sales-and-receivables, purchases-and-payables, period-close, reporting, journals-and-adjustments, banking-and-cash; core/open-items, dimensions-and-books, master-data, documents, posting-rule-catalogue, ledger-kernel; start/glossary, scope-and-non-goals.
- Chapters, in full: research/kb/domains/E-ACC-BUDGET.md and E-ACC-REST.md.
- Rule files: E-ACC-BUDGET.jsonl and E-ACC-REST.jsonl, read as title, statement, conditions, steps, formula, edge cases, porting notes and open questions. The errors, settings, tests, sources, applies_to, trigger, ledger_effects and india_specific fields were not read. E-ACC-REST address and fixture rules (001 to 010, 104, 107 to 109, 112 to 118) were seen only by title and the start of the statement.
- Also consulted, in part: sales scenarios S26, S31 and S40, domain-specs/open-decisions (keyword hits), the two earlier gap pages (rows on these topics), and a keyword search of the other specification pages.

## Not covered
- Other specification pages were searched by keyword only; a differently worded passage could be missed.
- Rules of other packages (for example E-ACC-GL on deferral and budgets) were not opened; where the chapters say the two overlap, this page rests on E-ACC-BUDGET and E-ACC-REST only.
- Address handling and test fixtures of E-ACC-REST have no rows.
- No source code was opened or run.

## Unsure
- Rules marked medium confidence that rows rest on include E-ACC-BUDGET-397, E-ACC-BUDGET-398 and E-ACC-REST-070 and E-ACC-REST-072.
- E-ACC-REST-067 (billing stops after the first paid period following a trial) is severe and was read from code, not run.
