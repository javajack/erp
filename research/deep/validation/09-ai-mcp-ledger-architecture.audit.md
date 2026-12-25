# AI, MCP and ledger architecture · Evidence audit

**26 December 2026** · 33 claims reviewed · 28 confirmed on the cited page or an alternative · 5 exceptions

## Verdicts by input reason

| Verdict | `machine_fetch_failed` | `machine_not_found` | `sample_semantic_check` | Total |
|---|---:|---:|---:|---:|
| confirmed | 5 | 2 | 20 | 27 |
| confirmed_alt_source | 0 | 0 | 1 | 1 |
| quote_missing | 0 | 0 | 0 | 0 |
| claim_overstated | 1 | 0 | 3 | 4 |
| wrong | 0 | 0 | 0 | 0 |
| outdated | 0 | 0 | 1 | 1 |
| unreachable | 0 | 0 | 0 | 0 |
| Total | 6 | 2 | 25 | 33 |

## How to read the findings

Each row was checked against the cited page, an indexed copy, or the linked replacement. Shared pages were reviewed for each distinct assertion. Quote matching allows spacing, punctuation and document layout. A match on an alternative applies to the linked copy. The JSONL preserves the input order and reason.

The support test uses the supplied words in their identified section or product context. A missing material condition, number, date or capability earns `claim_overstated` even when the rest of the page confirms it. Corrections narrow the assertion or restore qualifying context from the linked evidence. A reference to a provision or version identifies the passage. Commencement metadata was checked separately.

Currency concerns the broader evidence at the cutoff. “Yes” can accompany an incomplete quote. “No” includes future provisions and superseded offerings. Historical statements are assessed as descriptions of the cited release, document or event. “Unknown” indicates unresolved evidence.

## Exceptions

| ID and evidence | Claim as supplied | Verdict | Current | Finding | Correction |
|---|---|---|---|---|---|
| [09-259](https://www.uber.com/us/en/blog/how-ledgerstore-supports-trillions-of-indexes/) | Uber — asynchronous index construction | claim_overstated | Yes | The phrase describes background construction. Uber expressly limits this mechanism to eventually consistent indexes, contrasting strongly consistent indexes. | Uber describes a separate background builder for LedgerStore’s eventually consistent indexes. |
| [09-040](https://docs.grok.com/build/agents-window/mcp) | Cursor — elicitation and Apps supported | outdated | No | Cursor’s December announcement confirms the Grok Build rename. The redirect now lists both capabilities for Grok Build. | Grok Build, formerly Cursor, lists MCP elicitation and the Apps extension as supported. |
| [09-185](https://www.truewind.ai) | Truewind — journal preparation with final authority retained | claim_overstated | Yes | Reviewable journals alone do not establish posting authority. Truewind’s separate explanation confirms the team retains that authority. | Truewind prepares journal entries for review. Its separate product explanation says the customer’s team retains final posting authority. |
| [09-239](https://www.meity.gov.in/static/uploads/2024/02/Digital-Personal-Data-Protection-Act-2023.pdf) | DPDP §8(2) processor engagement for covered goods or services — valid contract | claim_overstated | No | The valid-contract condition appears. The fragment omits engagement of a processor and the goods-or-services scope. G.S.R. 843(E) supplies prospective commencement. | From 13 May 2027, §8(2) requires a valid contract for a fiduciary engaging a processor on its behalf in connection with offering goods or services to Data Principals. |
| [09-279](https://indiacode.gov.in/server/api/core/bitstreams/52f9ecbb-b927-4ba6-ae6f-ca2fac50d4df/content) | DPDP §8(1) — fiduciary responsibility persists | claim_overstated | No | The fragment states responsibility. The clauses preserving it despite agreements and covering processor activity are outside it. Section 8 is prospective. | From 13 May 2027, §8(1) keeps the Data Fiduciary responsible for compliance for its own processing and processing on its behalf, regardless of contrary agreements or a Data Principal’s failure to perform duties. |

## Most consequential problems

- **09-225, 09-239, 09-279 · Separate the effective dates.** The [accounting-software rule](https://indiacode.gov.in/server/api/core/bitstreams/6f39d8f6-c407-4693-8538-514e96fbb814/content) already applies to covered companies from financial years beginning on or after 1 April 2023 under the [2022 amendment](https://www.mca.gov.in/bin/dms/getdocument?mds=IzW7fqstVJYuFz6gHMSkKw%253D%253D&type=open). Build non-disableable logging into the ledger. [DPDP section 8](https://indiacode.gov.in/server/api/core/bitstreams/52f9ecbb-b927-4ba6-ae6f-ca2fac50d4df/content) starts 13 May 2027 under [G.S.R. 843(E)](https://upload.indiacode.nic.in/showfile?actid=AC_CEN_45_0_00003_2023-22_1763464807080&filename=c56ceae6c383460ca69577428d36828b.pdf&type=hindinotification). Track processor contracts and fiduciary responsibility as scheduled obligations.

- **09-040, 09-307 · Client compatibility.** [Cursor announced the rename](https://forum.cursor.com/t/cursor-is-now-grok-build/179623). Track elicitation and Apps under [Grok Build](https://docs.grok.com/build/agents-window/mcp). The [MCP schema](https://raw.githubusercontent.com/modelcontextprotocol/modelcontextprotocol/main/schema/2025-11-25/schema.ts) treats readOnlyHint as a declaration. Enforce ledger permissions independently.

- **09-185, 09-193 · Posting authority.** Reviewable drafts alone cannot establish mandatory human approval. [Truewind describes team posting authority separately](https://truewind.ai/why-truewind) and routes exceptions to reviewers. [Intuit](https://quickbooks.intuit.com/learn-support/en-us/quickbooks-online/intuit-platform/) describes flagging selected items. Specify which entries require approval.

- **09-259, 09-119 · Read consistency.** [Uber](https://www.uber.com/us/en/blog/how-ledgerstore-supports-trillions-of-indexes/) distinguishes background indexing from strongly consistent indexes. [Fragment’s 10-second p95 at 10,000 entries per second](https://fragment.dev/blog/building-balances-high-throughput-writes.md) is a test result for eventual consistency. Benchmark the proposed ledger under its own load before promising a freshness bound.

- **09-145, 09-159 · Connector backpressure.** [Zoho’s API introduction](https://www.zoho.com/books/api/v3/introduction/) contains the daily limits. Use the complete event names in [Codat’s migration table](https://docs-integration.codat.io/updates/241004-deprecation-legacy-webhook-event-types/) when subscribing to rate-limit notifications.
