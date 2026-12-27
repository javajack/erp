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

There are 52 pages with 2466 numbered requirements and gap rows.

| Specification | Parts | Size | Built from |
|---|---:|---|---|
| [Inventory core: items, stock ledger, valuation, serial and batch](/domain-specs/inventory-core/) | 9 | 551 requirements | Items, item details lookup, prices, warehouses and stock settings; Stock ledger, valuation, bins, reposting and stock closing; Serial numbers, batches and serial-batch bundles; Stock and subcontracting controllers |
| [Stock documents, planning and subcontracting](/domain-specs/inventory-documents/) | 4 | 200 requirements | Stock entry; Purchase receipt, delivery note, landed cost, packing, shipping and quality inspection; Pick lists, reservation, reconciliation, material requests and putaway; Remaining stock documents, pages and helpers; Subcontracting |
| [Selling and buying cycles, pricing and tax rules](/domain-specs/trade-cycles/) | 3 | 292 requirements | Buying, selling, returns and status tracking controllers; Sales orders, quotations and related selling documents; Remaining selling documents and reports; Buying; Pricing rules, promotions, tax rules, tax templates and tax withholding |
| [Manufacturing](/domain-specs/manufacturing/) | 1 | 114 requirements | Bills of material, production planning and scheduling; Work orders and job cards; Remaining manufacturing documents and reports; Subcontracting |
| [HR: leave, attendance, claims, lifecycle, recruitment](/domain-specs/hr/) | 5 | 201 requirements | Leave management and holidays; Attendance, shifts, check-ins and overtime; Expense claims, advances, full and final settlement and employee lifecycle; Recruitment, appraisal, training and remaining HR documents |
| [Payroll and income tax on salary](/domain-specs/payroll/) | 6 | 174 requirements | Salary structures, components and salary slip calculation; Payroll runs, income tax, benefits, gratuity and payroll reports; India payroll rules, APIs, setup and hooks |
| [GST on transactions, e-invoice and e-way bill](/domain-specs/gst-transactions/) | 5 | 198 requirements | GST on transactions: validation, tax determination, ineligible credit and overrides; E-invoice, e-way bill, GSTIN and PAN checks and the government API clients; GST constants, custom fields, setup and shared utilities |
| [GST returns and reconciliation](/domain-specs/gst-returns/) | 10 | 184 requirements | GSTR-1: data, sections, books mapping, filing and logs; Inward supplies, GSTR-2A and 2B, purchase reconciliation and invoice management; GSTR-3B, input service distribution, ITC-04, bill of entry and return export; GST reports; Income tax, audit trail, VAT and remaining India compliance modules |
| [Fixed assets and projects](/domain-specs/assets-projects/) | 5 | 159 requirements | Fixed assets; Projects and timesheets |
| [Gap analysis: ledger, structure, periods, banking](/domain-specs/finance-gap-ledger/) | 1 | 187 gap rows | Finance core pages compared with the accounting packages |
| [Gap analysis: invoices, journals, payments, pricing](/domain-specs/finance-gap-documents/) | 1 | 116 gap rows | Finance core pages compared with the accounting packages |
| [Gap analysis: budgets, recurring billing, dunning and statements](/domain-specs/finance-gap-periodic/) | 1 | 90 gap rows | Budgets, subscriptions, dunning, statements and report templates; Remaining accounting documents and helpers |
| [Finance core decisions](/domain-specs/open-decisions/) | 1 | 15 decisions, all taken | Review of the finance core pages after the gap rows were applied; decided under the flexibility principle |

## How the pages were made and checked

1. **Written from the rules.** Each page was written by an AI agent from the rule records of the packages listed, with the instruction to take every number, boundary, rounding step, order of steps and refusal from the rule record and to cite the rule ids. A script checked that every cited rule id and research claim id exists.
2. **Coverage pass.** For the packages where exactness matters most, a second agent went through every rule the first pages had not cited and either specified it, showed that an existing requirement already states it, or recorded why it is outside the page (screen behaviour, or code that nothing calls).
3. **First independent audit.** An auditing agent that had not written the pages compared a random sample of 120 requirements and gap rows with the rules they cite: 82 were fully faithful, 33 had a minor inaccuracy and 5 were wrong. The gap analysis rows were the weakest, mostly because they overstated what the finance core leaves out.
4. **Verification of every requirement.** Because of that result, a separate agent then checked every requirement and every gap row, 2453 in all, against each rule it cites, corrected inaccurate statements with the smallest edit and added refusals and boundaries that had been left out. 1158 of them (47%) were corrected or extended. Gap rows were also checked against all the finance core pages, not only the ones the first author had read. The result for each requirement is recorded in `research/kb/audits/spec-verify-*.jsonl`.
5. **Second independent audit.** A fresh random sample of 92 requirements and gap rows, none of them in the first sample, was audited by the same standard after the verification: 87 were fully faithful (95%), 3 had a minor inaccuracy and 2 were wrong or unsupported. The five findings were then corrected by hand against the rule records.
6. **Checks by the orchestrating model.** About twenty-five requirements across all pages were compared by hand with their rule records, during writing and after correction; three of them needed a correction, and the five findings of the second audit were corrected the same way.
7. **Re-verification after the second read of the rules.** Seventeen further packages (manufacturing, buying, selling, subcontracting, assets, projects, recruitment, budgets and the remaining India modules) were then re-read line by line, audited and corrected, which revised about four rules in ten. Every requirement that cites a revised rule, 401 in all, was checked again against the new rule text: 109 needed no change, 35 were corrected, 179 were extended with a condition or boundary the rule now states, and 78 were both corrected and extended. Of 85 newly written rules about calculation, posting, validation, state or automation, 71 were added to an existing requirement and 14 became 13 new requirements. In the explanatory sections (records, worked examples, settings, "do not copy" lists and open questions) 317 lines citing a revised rule were checked and 32 corrected. This step has not been followed by another independent audit of the pages.

8. **Third independent audit, after that re-verification.** On 27 December 2026 a fresh random sample of 100 requirements from the families the re-verification had touched (assets and projects, GST on transactions, inventory documents, trade cycles, manufacturing and HR) was audited by an agent that had neither written nor re-verified them: 78 were fully faithful, 12 had a minor inaccuracy, 6 were wrong and 4 made a statement no cited rule supports. All 22 were corrected. This is a lower rate than the second audit found, so the re-verification had left errors behind.

9. **One-by-one check of every other requirement.** Because of that result, every requirement not in that sample was then audited one by one against the rules it cites, family by family, by agents that had not written it: 1,977 requirements in all nine families, of which 1,781 were fully faithful, 157 had a minor inaccuracy, 33 were wrong and 6 made a statement no cited rule supports. All 196 were corrected on the pages. The share corrected ran from about 3% (HR) to 18% (inventory documents). The orchestrating model read two of the corrections and three of the "faithful" verdicts against their rules by hand; all five held. The check compares a requirement with the rule records, not with the code, so an error in a rule passes through it.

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
| Stock documents, planning and subcontracting | Remaining stock documents, pages and helpers | re-read line by line | 65 of 158 | 65 of 65 |
| Stock documents, planning and subcontracting | Subcontracting | re-read line by line | 175 of 309 | 175 of 175 |
| Selling and buying cycles, pricing and tax rules | Buying, selling, returns and status tracking controllers | re-read line by line | 475 of 513 | 333 of 343 |
| Selling and buying cycles, pricing and tax rules | Sales orders, quotations and related selling documents | re-read line by line | 189 of 455 | 133 of 190 |
| Selling and buying cycles, pricing and tax rules | Remaining selling documents and reports | re-read line by line | 23 of 248 | 11 of 97 |
| Selling and buying cycles, pricing and tax rules | Buying | re-read line by line | 155 of 432 | 109 of 173 |
| Selling and buying cycles, pricing and tax rules | Pricing rules, promotions, tax rules, tax templates and tax withholding | re-read line by line | 329 of 523 | 226 of 248 |
| Manufacturing | Bills of material, production planning and scheduling | re-read line by line | 390 of 647 | 289 of 402 |
| Manufacturing | Work orders and job cards | re-read line by line | 275 of 470 | 212 of 300 |
| Manufacturing | Remaining manufacturing documents and reports | re-read line by line | 216 of 395 | 121 of 177 |
| Manufacturing | Subcontracting | re-read line by line | 152 of 309 | 130 of 175 |
| HR | Leave management and holidays | re-read line by line | 242 of 404 | 190 of 215 |
| HR | Attendance, shifts, check-ins and overtime | re-read line by line | 175 of 359 | 125 of 149 |
| HR | Expense claims, advances, full and final settlement and employee lifecycle | re-read line by line | 348 of 630 | 241 of 245 |
| HR | Recruitment, appraisal, training and remaining HR documents | re-read line by line | 194 of 464 | 136 of 194 |
| Payroll and income tax on salary | Salary structures, components and salary slip calculation | re-read line by line | 311 of 381 | 196 of 206 |
| Payroll and income tax on salary | Payroll runs, income tax, benefits, gratuity and payroll reports | re-read line by line | 457 of 619 | 196 of 217 |
| Payroll and income tax on salary | India payroll rules, APIs, setup and hooks | re-read line by line | 32 of 219 | 21 of 88 |
| GST on transactions, e-invoice and e-way bill | GST on transactions: validation, tax determination, ineligible credit and overrides | re-read line by line | 318 of 331 | 223 of 226 |
| GST on transactions, e-invoice and e-way bill | E-invoice, e-way bill, GSTIN and PAN checks and the government API clients | re-read line by line | 407 of 469 | 225 of 235 |
| GST on transactions, e-invoice and e-way bill | GST constants, custom fields, setup and shared utilities | re-read line by line | 67 of 555 | 44 of 137 |
| GST returns and reconciliation | GSTR-1: data, sections, books mapping, filing and logs | re-read line by line | 308 of 308 | 145 of 145 |
| GST returns and reconciliation | Inward supplies, GSTR-2A and 2B, purchase reconciliation and invoice management | re-read line by line | 286 of 286 | 146 of 146 |
| GST returns and reconciliation | GSTR-3B, input service distribution, ITC-04, bill of entry and return export | re-read line by line | 394 of 394 | 206 of 206 |
| GST returns and reconciliation | GST reports | re-read line by line | 161 of 180 | 73 of 77 |
| GST returns and reconciliation | Income tax, audit trail, VAT and remaining India compliance modules | re-read line by line | 76 of 261 | 38 of 119 |
| Fixed assets and projects | Fixed assets | re-read line by line | 306 of 429 | 236 of 236 |
| Fixed assets and projects | Projects and timesheets | re-read line by line | 337 of 344 | 172 of 172 |
| Gap analysis | Budgets, subscriptions, dunning, statements and report templates | re-read line by line | 238 of 382 | 141 of 183 |
| Gap analysis | Remaining accounting documents and helpers | re-read line by line | 65 of 120 | 41 of 60 |

A rule that is cited is not always restated in full: some requirements group several rules and summarise them. The rule record remains the authority.

## What to keep in mind

- **Written and checked by AI agents.** No accountant, tax professional or domain expert has reviewed these pages, and no code was run. The audits above measure agreement between a page and the rule records, not whether the rule records or the original code are right.
- **Still not perfect.** The second audit shows what share of requirements can still carry a small inaccuracy. Where money, tax, stock value or a statutory figure depends on a requirement, open the rules it cites.
- **Tags.** `[India]` marks India-specific behaviour. Every package these pages are built from has now been read twice, the second time line by line, so no requirement carries the earlier `[single pass]` tag.
- **Not a tour of ERPNext.** Each page separates what our system must do from what the source happens to do, and lists source behaviour that should not be copied without a decision.
- **No technology choice.** The pages state behaviour, data and guarantees (for example ordering and idempotency), not a language, database or framework.
- **Licence.** The source applications are GPL-3.0. These pages describe behaviour in their own words and contain no source code. This is not legal advice; take advice before shipping software derived from this material.
