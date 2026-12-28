# Product specification integration

28 December 2026

The pass covered **118 pages**, all five sweep summaries and **77 of 77 sector requests**. The [layer map](../../docs/src/content/docs/product/layer-map.md) identifies the owner of each major capability. A page, section or table tag applies to its contents unless a narrower tag changes the owner. Each of the ten deep dives has a placement table and links to the shared specifications. Both the sector index and the priority evidence page link to the dives in rank order.

## Shared behaviour

| Core capability | Authoritative specification | Examples of pack inputs |
|---|---|---|
| Settlement matching | [External subledgers](../../docs/src/content/docs/core/external-subledgers.md#settlement-matching) | File layouts, fee labels and tolerances |
| Principal and supplier claims | [Documents](../../docs/src/content/docs/core/documents.md#principal-and-supplier-claims) | Evidence templates and claim windows |
| Cash and field custody | [Open items](../../docs/src/content/docs/core/open-items.md#cash-and-field-custody) | Handover forms and review thresholds |
| Purchase-bill capture | [Documents](../../docs/src/content/docs/core/documents.md#purchase-bill-capture) | Supplier layouts and matching tolerances |

The owners specify records, states, checks, postings, API and MCP actions, and agent jobs. Optional operations use the module contract. Packs configure the shared behaviour. The [posting catalogue](../../docs/src/content/docs/core/posting-rule-catalogue.md) retains 228 base rules and identifies 52 variants. Corrections include job-work reversals, return clearing, payroll deductions and partial bank allocations. Splitting 41 ranges removed references to unassigned requirement numbers.

## Verification and limits

The [change log](codex-integration.jsonl) contains 763 records covering 486 layering edits, 82 core changes, 74 ID corrections, 65 contradictions and 56 cross-part edits. Counts include successive edits to a passage. The 77 requests are traceable by input file and line.

All 118 pages printed OK with `python3 -I research/_tools/check_page.py` and applicable claims files. Separate checks covered internal links, posting and requirement references, range gaps, request coverage and rank order. These were source checks. The site was not built and no runtime, provider or filing tests were run.

Five entries in the protected flexibility register still need owner review. [Reading the earlier register](../../docs/src/content/docs/product/layer-map.md#reading-the-earlier-register) points from SWEEP-WF-18, SWEEP-WF-27, SWEEP-WF-28, SWEEP-CMP-10 and SWEEP-CMP-21 to the corrected behaviour. No new web claims were added. Current statutory coverage, state variations, the January 2027 transition and provider formats were not independently verified. The sector ranking remains a hypothesis for customer validation.
