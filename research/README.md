---
type: research
title: ERP building blocks - index
created: 2026-12-26
updated: 2026-12-26
agent: claude-code
repo: erp
status: draft
tags: [erp, architecture, india, accounting]
---

# ERP building blocks — research index

**Question:** What are the building blocks of an ERP-like system, in general and for India specifically, and does a solid accounting system really sit at the core of it?

## Short answers

1. **Common blocks** fall into five layers: platform, master data, kernel (ledgers and engines), process modules, and insight/experience. See [01](01-common-building-blocks.md).
2. **India-specific blocks** fall into seven groups: GST, direct tax (TDS/TCS), company law and audit, payroll and labour, banking and payments, trade and customs, and Indian business practice. Most of them are not add-on reports; they cut into the transaction path. See [02](02-india-specific-building-blocks.md).
3. **Is accounting the core?** Yes as a kernel, no as a module. The core is a posting kernel: masters, a document engine, and two append-only ledgers (stock and general ledger) fed by one posting engine. The accounting screens an accountant uses are just one consumer of that kernel. In India the case is stronger than elsewhere, because tax compliance is invoice-level and real-time. See [03](03-is-accounting-the-core.md).
4. **Build order** follows the dependency graph: kernel first, then billing and accounting with GST, then inventory and orders, then everything else. See [04](04-build-sequence.md).

## Files

| File | What it holds |
|---|---|
| [01-common-building-blocks.md](01-common-building-blocks.md) | The universal blocks, layer by layer, and which business types need which |
| [02-india-specific-building-blocks.md](02-india-specific-building-blocks.md) | India blocks, where each plugs into the common blocks, and a verify-before-coding list |
| [03-is-accounting-the-core.md](03-is-accounting-the-core.md) | The argument for and against, the resolution, and the invariants that make accounting "solid" |
| [04-build-sequence.md](04-build-sequence.md) | Dependency graph, phases, day-one decisions, open questions |
| [erp-building-blocks-map.html](erp-building-blocks-map.html) | One-page visual map of all blocks with India overlays |

## How far to trust this

- The architecture content (01, 03, 04) is reasoning from how established ERPs are built (SAP, Oracle, Dynamics, Odoo, ERPNext, Tally). It is stable knowledge.
- The India regulatory content (02) was spot-checked by web search on 2026-12-26 for the items that changed recently: GST rate slabs, e-invoicing limits, GSTR-3B locking, the Income-tax Act 2025, the labour codes, DPDP rules. The sources found were mostly secondary (tax-software vendors, law firms), not gazette notifications. Thresholds, rates and section numbers must be checked against official notifications before anyone writes code against them. File 02 ends with the list of items to verify.

## Deep research and specification (added 2026-12-26)

A second, much deeper pass. The first-pass files above are kept for history; where they differ from the material below, the material below is the better source.

### Where things are

| What | Path |
|---|---|
| **Specification site** (Astro + Starlight, 77 pages) | `../docs/` — run `cd docs && npm run dev`, or `npm run build` |
| Research notes, one per topic | `deep/01-gst.md` … `deep/10-rules-as-code-platform-integrations.md` |
| Claims ledgers (3,396 claims with source URL and verbatim quote) | `deep/claims/*.jsonl` |
| Machine quote-check results | `deep/validation/*.json` |
| Independent audit inputs and verdicts | `deep/validation/*.audit-input.jsonl`, `*.audit.jsonl`, `*.audit.md` |
| Spec-versus-evidence consistency review | `deep/validation/spec-consistency.md`, `.jsonl` |
| Quote checker | `deep/_tools/verify_claims.py` |
| Prompts given to the research, audit and drafting agents | `deep/_prompts/` |
| Map of Codex task directories | `deep/_tasks.json` (task output under `../.codex-tasks/`) |

### Topics

| # | Topic | Claims |
|---|---|---|
| 01 | GST | 427 |
| 02 | Direct tax and company law | 367 |
| 03 | Payroll and labour | 321 |
| 04 | Accounting rules and charts of accounts | 402 |
| 05 | Multi-entity, multi-branch, franchise | 253 |
| 06 | Competitors (22 products) | 391 |
| 07 | Pain points | 193 |
| 08 | SME use cases (30 business types, 102 use cases) | 315 |
| 09 | AI, MCP and ledger architecture | 342 |
| 10 | Rules-as-code, platform, integrations | 385 |

### How it was produced and checked

1. Research by OpenAI Codex with live web search, one task per topic.
2. A script fetched every source and looked for the quote: found for 2,977 of 3,396 claims (87.7%).
3. A separate sceptical Codex pass audited all 419 failures and a random sample of 255 passes.
4. Ten high-stakes facts were spot-checked again by web search.
5. The specification was written from the digested research; evidence pages were drafted by Codex from the audited ledgers and independently checked for claim ids and source URLs.

Honest results, limits and corrections are in the site's Validation report (`docs/src/content/docs/evidence/validation-report.md`). The list of things to settle from primary sources before building is `docs/src/content/docs/roadmap/verify-before-build.md`.

### Second pass (26 December 2026)

- **Finance routines and scenario catalogues.** The site now has a page on what a finance team does daily, weekly, monthly, quarterly and yearly (`docs/src/content/docs/workflows/finance-routines.md`) and two catalogues of 40 sales and 40 purchase scenarios with GST, withholding, accounting entry, return effect and deadlines for each (`workflows/sales-scenarios.md`, `workflows/purchase-scenarios.md`).
- **New ledgers.** `deep/claims/11-ar-ap-scenarios.jsonl` (127 claims) and `deep/claims/12-spec-gaps.jsonl` (35 claims), each with a machine check and an audit under `deep/validation/`. Total evidence base: 3,558 claims.
- **Consistency review.** `deep/validation/spec-consistency.md` and `.jsonl` list 254 places where the specification disagreed with, or went beyond, the evidence. `deep/validation/spec-fixes.md` logs every correction made and the 22 questions left open.
- **Posting catalogue.** Now 179 rules and 337 account roles after review amendments and scenario additions.
- The site has 77 pages. Results of all checks are in the site's validation report.
