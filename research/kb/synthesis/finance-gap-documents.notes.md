# Notes: finance-gap-documents

## Read in full

* Task file and README-synthesis.md.
* All 14 pages in docs/src/content/docs/workflows/ and all 6 in compliance/.
* start/glossary.md and start/scope-and-non-goals.md.
* Chapters E-ACC-SINV, E-ACC-PINV-JE, E-ACC-PAY, E-ACC-PRICE-TAX.

## Also consulted (not required)

* core/documents, ledger-kernel, posting-engine, open-items, tax-engine, dimensions-and-books, master-data.
* core/posting-rule-catalogue: first part only, plus targeted searches.

## Not covered

* core/chart-of-accounts, configuration-model, external-subledgers, organisation-model, extensibility pages; domain-specs, multi-entity, platform, product and ai pages. A row saying the specification does not address something refers to the pages above; these other pages could cover it.
* Rules outside the four packages (for example the shared accounts controller, bank reconciliation and clearance, general ledger engine, subscriptions, deferred revenue jobs, dunning set-up, statements, budgets, assets). Behaviour owned only by those packages is missing from the page.
* Not every rule record in the four packages was opened. Records were opened selectively by topic (roughly 800 or more of about 2,700); form, screen and framework rules were mostly skipped. Behaviour in unopened records could be missing.
* No source code was read, executed or imported. No web use. Statutory statements in the specification were not verified.

## Checks

* check_synthesis.py: OK.
* Cited statements were compared with their rule records; several overstated rows were corrected or removed. Claims of absence ("the specification does not address") rest on reading and keyword searches and carry the most risk.
* Ten or more rows from different sections were re-checked against rule records and specification text; quoted specification phrases were matched by search.
* Impact ratings, proposed requirements and recommendations are judgements.
