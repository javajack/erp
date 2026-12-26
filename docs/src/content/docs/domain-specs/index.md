---
title: "Domain specifications"
description: "Requirements for inventory, trade, manufacturing, HR, payroll and GST, each traced to the rules in the source knowledge base, with a gap analysis against the finance core."
sidebar:
  order: 0
---

This section turns the [source knowledge base](/kb/) into requirements a team, or a coding agent, can build from. The knowledge base says what mature open-source ERP code does, one rule at a time. These pages say what our system must do in each domain, and name the rules each requirement rests on.

They extend the specification beyond the finance core. The finance core (ledger, posting engine, tax engine, documents, workflows, India compliance packs, AI and MCP interfaces) stays as specified in the earlier sections. The domains here are separate modules that post to it.

**Start with the [guide for coding agents](/domain-specs/agent-guide/).**

## The pages

There are 51 pages with 2363 numbered requirements and gap rows.

| Specification | Parts | Size | Built from |
|---|---:|---|---|
| [Inventory core: items, stock ledger, valuation, serial and batch](/domain-specs/inventory-core/) | 9 | 551 requirements | Items, item details lookup, prices, warehouses and stock settings; Stock ledger, valuation, bins, reposting and stock closing; Serial numbers, batches and serial-batch bundles; Stock and subcontracting controllers |
| [Stock documents, planning and subcontracting](/domain-specs/inventory-documents/) | 4 | 200 requirements | Stock entry; Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection; Pick lists, reservation, reconciliation, material requests and putaway; Remaining stock documents, pages and helpers; Subcontracting |
| [Selling and buying cycles, pricing and tax rules](/domain-specs/trade-cycles/) | 3 | 287 requirements | Buying, selling, returns and status tracking controllers; Sales orders, quotations and related selling documents; Remaining selling documents and reports; Buying; Pricing rules, promotions, tax rules, tax templates and tax withholding |
| [Manufacturing](/domain-specs/manufacturing/) | 1 | 114 requirements | Bills of material, production planning and scheduling; Work orders and job cards; Remaining manufacturing documents and reports; Subcontracting |
| [HR: leave, attendance, claims, lifecycle, recruitment](/domain-specs/hr/) | 5 | 201 requirements | Leave management and holidays; Attendance, shifts, check-ins and overtime; Expense claims, advances, full and final settlement and employee lifecycle; Recruitment, appraisal, training and remaining HR documents |
| [Payroll and income tax on salary](/domain-specs/payroll/) | 6 | 174 requirements | Salary structures, components and salary slip calculation; Payroll runs, income tax, benefits, gratuity and payroll reports; India payroll rules, APIs, setup and hooks |
| [GST on transactions, e-invoice and e-way bill](/domain-specs/gst-transactions/) | 5 | 196 requirements | GST on transactions: validation, tax determination, ineligible credit and overrides; E-invoice, e-way bill, GSTIN and PAN checks and the government API clients; GST constants, custom fields, setup and shared utilities |
| [GST returns and reconciliation](/domain-specs/gst-returns/) | 10 | 180 requirements | GSTR-1: data, sections, books mapping, filing and logs; Inward supplies, GSTR-2A and 2B, purchase reconciliation and invoice management; GSTR-3B, input service distribution, ITC-04, bill of entry and return export; GST reports; Income tax, audit trail, VAT and remaining India compliance modules |
| [Fixed assets and projects](/domain-specs/assets-projects/) | 5 | 157 requirements | Fixed assets; Projects and timesheets |
| [Gap analysis: ledger, structure, periods, banking](/domain-specs/finance-gap-ledger/) | 1 | 187 gap rows | Finance core pages compared with the accounting packages |
| [Gap analysis: invoices, journals, payments, pricing](/domain-specs/finance-gap-documents/) | 1 | 116 gap rows | Finance core pages compared with the accounting packages |
| [Open decisions from the gap analysis](/domain-specs/open-decisions/) | 1 | 14 decisions | Review of the finance core pages after the gap rows were applied |

## How the pages were made and checked

1. **Written from the rules.** Each page was written by an AI agent from the rule records of the packages listed, with the instruction to take every number, boundary, rounding step, order of steps and refusal from the rule record and to cite the rule ids. A script checked that every cited rule id and research claim id exists.
2. **Coverage pass.** For the packages where exactness matters most, a second agent went through every rule the first pages had not cited and either specified it, showed that an existing requirement already states it, or recorded why it is outside the page (screen behaviour, or code that nothing calls).
3. **First independent audit.** An auditing agent that had not written the pages compared a random sample of 120 requirements and gap rows with the rules they cite: 82 were fully faithful, 33 had a minor inaccuracy and 5 were wrong. The gap analysis rows were the weakest, mostly because they overstated what the finance core leaves out.
4. **Verification of every requirement.** Because of that result, a separate agent then checked every requirement and every gap row, 2363 in all, against each rule it cites, corrected inaccurate statements with the smallest edit and added refusals and boundaries that had been left out. 1074 of them (45%) were corrected or extended. Gap rows were also checked against all the finance core pages, not only the ones the first author had read. The result for each requirement is recorded in `research/kb/audits/spec-verify-*.jsonl`.
5. **Second independent audit.** A fresh random sample of 92 requirements and gap rows, none of them in the first sample, was audited by the same standard after the verification: 87 were fully faithful (95%), 3 had a minor inaccuracy and 2 were wrong or unsupported. The five findings were then corrected by hand against the rule records.
6. **Checks by the orchestrating model.** About twenty requirements across all pages were compared by hand with their rule records, during writing and after correction; three of them needed a correction, and the five findings of the second audit were corrected the same way.

Each requirement has an id such as INV-R-204 or PAY-R-020. Rule ids such as [E-STK-LEDGER-113](/kb/rules/e-stk-ledger-1/#e-stk-ledger-113) link to the rule, and from there to the source code at a pinned commit.

## How much of the knowledge base each page uses

"Core rules" are rules about calculation, posting, validation, state changes and automation. The other kinds are data model, permissions, naming, defaults, integration plumbing and reports.

| Specification | Package | Rules were | Rules cited | Core rules cited |
|---|---|---|---:|---:|
| Inventory core | Items, item details lookup, prices, warehouses and stock settings | re-read line by line | 330 of 521 | 236 of 253 |
| Inventory core | Stock ledger, valuation, bins, reposting and stock closing | re-read line by line | 423 of 488 | 310 of 322 |
| Inventory core | Serial numbers, batches and serial-batch bundles | re-read line by line | 279 of 343 | 186 of 200 |
| Inventory core | Stock and subcontracting controllers | re-read line by line | 375 of 444 | 326 of 327 |
| Stock documents, planning and subcontracting | Stock entry | re-read line by line | 334 of 456 | 313 of 313 |
| Stock documents, planning and subcontracting | Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection | re-read line by line | 383 of 1053 | 380 of 380 |
| Stock documents, planning and subcontracting | Pick lists, reservation, reconciliation, material requests and putaway | re-read line by line | 305 of 459 | 302 of 302 |
| Stock documents, planning and subcontracting | Remaining stock documents, pages and helpers | single pass | 64 of 154 | 64 of 64 |
| Stock documents, planning and subcontracting | Subcontracting | single pass | 170 of 299 | 170 of 170 |
| Selling and buying cycles, pricing and tax rules | Buying, selling, returns and status tracking controllers | re-read line by line | 475 of 513 | 333 of 343 |
| Selling and buying cycles, pricing and tax rules | Sales orders, quotations and related selling documents | single pass | 181 of 437 | 122 of 179 |
| Selling and buying cycles, pricing and tax rules | Remaining selling documents and reports | single pass | 17 of 243 | 6 of 93 |
| Selling and buying cycles, pricing and tax rules | Buying | single pass | 151 of 431 | 105 of 174 |
| Selling and buying cycles, pricing and tax rules | Pricing rules, promotions, tax rules, tax templates and tax withholding | re-read line by line | 329 of 523 | 226 of 248 |
| Manufacturing | Bills of material, production planning and scheduling | single pass | 392 of 653 | 285 of 408 |
| Manufacturing | Work orders and job cards | single pass | 279 of 475 | 215 of 308 |
| Manufacturing | Remaining manufacturing documents and reports | single pass | 216 of 389 | 119 of 178 |
| Manufacturing | Subcontracting | single pass | 153 of 299 | 129 of 170 |
| HR | Leave management and holidays | re-read line by line | 242 of 404 | 190 of 215 |
| HR | Attendance, shifts, check-ins and overtime | re-read line by line | 175 of 359 | 125 of 149 |
| HR | Expense claims, advances, full and final settlement and employee lifecycle | re-read line by line | 348 of 630 | 241 of 245 |
| HR | Recruitment, appraisal, training and remaining HR documents | single pass | 194 of 461 | 135 of 193 |
| Payroll and income tax on salary | Salary structures, components and salary slip calculation | re-read line by line | 311 of 381 | 196 of 206 |
| Payroll and income tax on salary | Payroll runs, income tax, benefits, gratuity and payroll reports | re-read line by line | 457 of 619 | 196 of 217 |
| Payroll and income tax on salary | India payroll rules, APIs, setup and hooks | re-read line by line | 32 of 219 | 21 of 88 |
| GST on transactions, e-invoice and e-way bill | GST on transactions: validation, tax determination, ineligible credit and overrides | re-read line by line | 318 of 331 | 223 of 226 |
| GST on transactions, e-invoice and e-way bill | E-invoice, e-way bill, GSTIN and PAN checks and the government API clients | re-read line by line | 407 of 469 | 225 of 235 |
| GST on transactions, e-invoice and e-way bill | GST constants, custom fields, setup and shared utilities | single pass | 63 of 552 | 40 of 135 |
| GST returns and reconciliation | GSTR-1: data, sections, books mapping, filing and logs | re-read line by line | 308 of 308 | 145 of 145 |
| GST returns and reconciliation | Inward supplies, GSTR-2A and 2B, purchase reconciliation and invoice management | re-read line by line | 286 of 286 | 146 of 146 |
| GST returns and reconciliation | GSTR-3B, input service distribution, ITC-04, bill of entry and return export | re-read line by line | 394 of 394 | 206 of 206 |
| GST returns and reconciliation | GST reports | single pass | 160 of 170 | 72 of 76 |
| GST returns and reconciliation | Income tax, audit trail, VAT and remaining India compliance modules | single pass | 70 of 252 | 33 of 115 |
| Fixed assets and projects | Fixed assets | single pass | 276 of 276 | 202 of 202 |
| Fixed assets and projects | Projects and timesheets | single pass | 332 of 332 | 166 of 166 |

A rule that is cited is not always restated in full: some requirements group several rules and summarise them. The rule record remains the authority.

## What to keep in mind

- **Written and checked by AI agents.** No accountant, tax professional or domain expert has reviewed these pages, and no code was run. The audits above measure agreement between a page and the rule records, not whether the rule records or the original code are right.
- **Still not perfect.** The second audit shows what share of requirements can still carry a small inaccuracy. Where money, tax, stock value or a statutory figure depends on a requirement, open the rules it cites.
- **Tags.** `[India]` marks India-specific behaviour. `[single pass]` marks requirements resting on rules that were not re-read line by line; confirm those against the code before building.
- **Not a tour of ERPNext.** Each page separates what our system must do from what the source happens to do, and lists source behaviour that should not be copied without a decision.
- **No technology choice.** The pages state behaviour, data and guarantees (for example ordering and idempotency), not a language, database or framework.
- **Licence.** The source applications are GPL-3.0. These pages describe behaviour in their own words and contain no source code. This is not legal advice; take advice before shipping software derived from this material.
