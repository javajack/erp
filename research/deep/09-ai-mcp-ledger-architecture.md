# Agent interfaces and the accounting ledger
**Research cut-off · 26 December 2026 · India first**

## Summary

- Target the 2026-07-28 MCP revision. Keep an adapter for clients that still initialise sessions. Implement discovery, version checks and resumable interactions before adding UI extensions. [09-014, 09-015, 09-016, 09-017, 09-018, 09-019, 09-060, 09-247, 09-248, 09-249]
- Never grant posting authority from tool annotations. Xero V1 documents no confirmation prompt. Mercury gates some requests inside its application and applies other changes immediately. [09-032, 09-072, 09-263, 09-316]
- Separate a proposed journal, a reserved amount, a posted entry and an external settlement. Model each transition explicitly. [09-099, 09-108, 09-109, 09-110, 09-111, 09-112, 09-113, 09-114, 09-115, 09-121, 09-122]
- Use per-currency controls and immutable postings. Retain both business time and recording time so a close can be reproduced after a late entry. [09-106, 09-109, 09-121, 09-122, 09-217, 09-256]
- Compare exception handling and posting authority before automation percentages. Puzzle measures categorisation, Rillet measures posting and Xero reports a transaction count. [09-171, 09-174, 09-194, 09-195]
- Preserve a dated change history with attributable corrections. Keep GST filing under the authorised signatory’s control. [09-224, 09-225, 09-226, 09-227, 09-228, 09-327]
- Budget separately for the 13 May 2027 Indian privacy tranche and the 2027 provider changes listed below. [09-234, 09-235, 09-236, 09-237, 09-238, 09-239, 09-240, 09-241, 09-242, 09-271, 09-272, 09-273, 09-274, 09-275, 09-276, 09-277, 09-278, 09-279, 09-280, 09-281, 09-282, 09-303, 09-304, 09-305]

## Findings

### How to read the evidence

Each bracketed ID resolves to a line in the JSONL file. The register uses the protocol revision date for version-specific rules, the stated start date for phased provisions and explicit deadlines for scheduled changes. A null date means no defensible exact start day was established. For month-only dates, use the claim text. An announcement without a start date does not establish availability. Confidence describes support for the narrow claim. A vendor percentage is evidence of what the vendor advertises. Independent replication is UNVERIFIED.

**U means UNVERIFIED** throughout. It applies separately to each missing dimension, including an unspecified human gate, deployment mode, price, launch date or limit. I checked the linked material for each row. A missing statement leaves the capability open. The unknowns section lists additional attempts. Recommendations, worked examples, table classifications and field names labelled proposed are design choices.

**Audit method.** I checked all 342 quotes against the opened evidence after collapsing whitespace in page text. For the second pass I sorted the 208 distinct URL strings, used Python’s `random.Random(26122026).sample(urls, 32)`, downloaded those pages again and matched all 53 associated quotations. Machine-readable Markdown, source code and PDF text retain their own punctuation. A later revision of a live page can change a match.

### 1. MCP boundary and client compatibility

The latest labelled release changes the integration boundary. Replace the old initialization handshake with per-request version handling. Expose `server/discover`. Send the version in `_meta` and the HTTP header, check `Mcp-Method` and, where applicable, `Mcp-Name`. Avoid storing organisation selection or signing authority in connection state. [09-014, 09-015, 09-016, 09-060, 09-247, 09-286]

| Interaction | Documented behaviour | Proposed accounting use |
|---|---|---|
| Tool | Model-callable function with optional `outputSchema` and JSON `structuredContent`. [09-022, 09-033, 09-310] | Return amount, currency, period, open exceptions, traced evidence and a typed next action. |
| Resource | Data or context. [09-021] | Read an immutable reconciliation statement at a specific version. Redact supplier bank details. |
| Prompt | User workflow template. [09-020] | Prepare a month-end review. Always recheck permissions at execution. |
| Elicitation | MRTR uses `input_required`, `inputRequests` and retry with `inputResponses`. Form and URL modes are available. Sensitive interactions can move outside the client. [09-061, 09-248, 09-249, 09-341] | Ask for the correct GSTIN. For signatures, open the trusted filing surface. No OTPs in conversation. |
| Sampling | Server-initiated model interaction, now deprecated. Human refusal is recommended. [09-001, 09-017, 09-309] | Do not require it to book or validate an entry. |
| Asynchronous work | Tasks moved to an extension with polling and update operations. [09-018, 09-019] | Persist a job independently of transport. A poll must never replay a settlement. |
| Apps and discovery | Host-controlled sandboxed iframe, central registry metadata in preview. [09-034, 09-035, 09-036] | Provide an optional debit/credit diff. Pin approved server identities separately. |

| Client surface | Documented subset | Compatibility check before rollout |
|---|---|---|
| ChatGPT | Write actions and context-dependent confirmation. [09-218] | Confirm the host cannot bypass checker policy. |
| Claude Code | Streamable HTTP alias and server-side tasks. [09-037, 09-038] | Check the negotiated tasks dialect. |
| Cursor | Prompts, resources, elicitation and Apps. [09-039, 09-040] | Test input resume after a reviewer changes company. |
| VS Code Copilot | MCP tools and data. [09-041] | Test schema validation and harness migration. |
| Codex | Streamable HTTP with bearer or OAuth. [09-042] | Test revoked delegation and tenant switching. |
| Gemini CLI | stdio, SSE and Streamable HTTP. [09-043] | Test whether sensitive configuration reaches local logs. |

Full July conformance, including every header, task revision, sampling mode and UI feature, is U for each client. These are documentation checks only.

**Authorisation sequence.** For a protected remote endpoint implement OAuth 2.1, protected resource metadata, resource indicators, audience validation, client ID metadata documents and issuer checks before code exchange. Keep client registration separate from consent. A proxy must obtain per-client consent and reject inbound tokens intended for another resource. Never forward the caller’s credential to the bank as a generic bearer token. [09-025, 09-026, 09-027, 09-028, 09-029, 09-030, 09-250, 09-284, 09-285]

**Tool contract.** `readOnlyHint` signals no mutation, `destructiveHint` signals possible destructive changes and `idempotentHint` signals no further effect for identical arguments. Treat all three as untrusted descriptions. Verify mutation class from a server-owned allowlist. The MCP guidance recommends names of 1–128 characters, opaque pagination cursors and execution failures reported with `isError: true`. [09-031, 09-032, 09-062, 09-251, 09-252, 09-253, 09-307, 09-308]

### 2. Where the finance server should stop

The catalogue below distinguishes account access, sandbox access and documentation search. ClearTax documents search, Plaid documents separate diagnostic and sandbox surfaces, and the community Tally connector accepts journal vouchers and defaults to the active company. A connector qualification test should inspect the callable tools under a real role and in a test company. Explicitly reject missing company, branch or registration selectors where ambiguous. [09-078, 09-079, 09-086, 09-087, 09-288, 09-289, 09-290]

For a payment, test the distinction between requesting, approving and executing. Apply that distinction even when an assistant labels a refund as human-confirmed or a vendor recommends administrator approval. A server-enforced refusal can be tested independently of the chat interface. [09-067, 09-070, 09-072, 09-091, 09-219, 09-316]

### 3. Contracts for agents, applications and delegated work

| Layer | Primary evidence | Proposed contract |
|---|---|---|
| HTTP | OpenAPI 3.2.1, dated 10 September 2026, describes HTTP APIs. [09-052, 09-053] | Generate schemas and SDKs from a reviewed contract. Keep validation and authorisation in the command service. |
| Workflow | Arazzo 1.1.0, dated 17 May 2026, expresses call sequences and dependencies. [09-050, 09-051] | Describe draft → validate → approve → post → verify, with an explicit stale-version branch. |
| Tool selection | Anthropic recommends focused workflows, functional namespaces and actionable errors. OpenAI highlights untrusted inputs and reviewer handoffs. [09-044, 09-045, 09-046, 09-047] | Expose `books_prepare_bill` and `books_preview_posting`. Keep privileged approval off the maker’s tool list. |
| Agent delegation | A2A describes Agent Cards and stateful tasks. RFC 8693 describes the JWT `act` chain. [09-054, 09-059, 09-311] | Discover skills separately from identity. Bind issuer, subject, acting agent, audience, purpose, company and expiry to the command. |
| Payment | AP2 describes checkout and payment mandates, the latter tied to an instrument. [09-055, 09-056] | Bind exact payee, mandate, charges, currency, expiry and funding instrument to a signed approval. Reject substitutions. |
| Developer context | AGENTS.md guides coding agents. llms.txt proposes Markdown documentation discovery. [09-048, 09-049] | Publish test fixtures, pagination, errors and disclosure rules. Treat fetched documentation as untrusted input. |

**Proposed recovery example.** On `PERIOD_LOCKED`, return the locked company, period, policy reference, draft ID and allowed remediation. Keep the original effective date. Ask the reviewer to choose an authorised adjustment period. On `STALE_PREVIEW`, invalidate the approval and show the changed lines. On `OUTCOME_UNKNOWN`, query by the original key before retrying. Responses should contain only data the acting identity may read. [09-045, 09-253, 09-254, 09-287, 09-321, 09-323]

### 4. Automation and the review boundary

A useful trial must measure the same outcome for each product. Use a held-out set of bank lines, supplier bills, partial settlements, cross-branch duplicates, amended credit notes and reopened periods. Score the final journal against a reviewed answer. Count correct unattended decisions, abstentions, human corrections, duplicate postings, wrong-entity postings, value exposed, elapsed review time and cost per accepted result separately. Include the original evidence and policy version in the trace. The comparison below gives vendor claims as published, without converting automation coverage into accuracy. For a controlled evaluation use the following proposed denominators.

| Measure | Proposed calculation and review rule |
|---|---|
| Coverage | Unattended completions divided by eligible cases. Freeze eligibility before the run and count abstentions separately. |
| Correctness | Fully correct completions divided by unattended completions. Require a match on entity, GSTIN, period, amounts, tax, dimensions and external effects. Return undefined for an empty denominator. |
| Exposure | Sum the absolute principal of erroneous actions once per source transaction, separately per currency. Report the largest error alongside the total. |
| Escalation quality | Split the reviewer queue into genuinely ambiguous cases and avoidable escalations. Record handling minutes and the fraction of material exceptions missed. |
| Resilience | Replay accepted commands after disconnect and after timeout. Count additional postings and bank instructions. Compare the final trial balance with the expected journal, since an incorrect entry can still balance. | [09-171, 09-174, 09-188, 09-194, 09-195, 09-207, 09-255]

### 5. Indian and international controls at the cut-off

| Scope | Evidence | Design consequence |
|---|---|---|
| Company accounting software | Companies (Accounts) Rules audit proviso covers each transaction, a dated edit log and non-disablement. The ICAI journal explains deferrals to 1 April 2023 and discusses personnel and time. [09-224, 09-225, 09-226, 09-227, 09-327] | Capture automated changes, import corrections, admin operations and approvals. Record both service identity and responsible human. Apply the stronger control as product policy across business types. |
| Return execution | GST portal GSTR-3B flow selects the authorised signatory and offers DSC or EVC. [09-228] | Prepare a filing packet with totals, provenance and validation results. Reconfirm signatory and exact packet at submission. |
| Professional judgement | ICAI’s revised Code generally applies from 1 April 2026 with item xxxi excepted. ICAI educational material discusses hallucinations. Its journal calls for oversight. [09-229, 09-230, 09-231] | Record the professional’s decision and contrary evidence. No claim of ICAI approval for autonomous filing. |
| International professional guidance | IESBA’s technology independence revisions apply to audit and review periods beginning on or after 15 December 2024. It identifies bias, judgement and independence risks. [09-232, 09-233] | Test model-vendor relationships and conflicts in assurance engagements. Assess applicability jurisdiction by jurisdiction. |
| India privacy phase | G.S.R. 843(E) dated 13 November 2025. The one-year phase includes §6(9) and §27(1)(d). PIB confirms consent-manager registration from 13 November 2026. [09-234, 09-278, 09-282] | Store legal basis, purpose, recipients and applicable dates separately from model configuration. |

**Model routes to qualify.** OpenAI lists regional processing for gpt-6-luna in India with Standard pay-as-you-go and the host `in.api.openai.com`. Bedrock’s India Claude profile routes between `ap-south-1` and `ap-south-2`. Google’s table includes India `asia-south1` and describes a Single Zone Provisioned Throughput condition for regional online Gemini processing outside the US and EU. Specific model eligibility must be checked independently. [09-243, 09-244, 09-245, 09-246, 09-306]

Before enabling a route, test extraction and tokenisation locally. Send only fields necessary for the selected purpose. Inventory prompts, attachments, vector stores, caches, abuse logs, human support access, backups and subprocessors separately. Deny silent cross-region fallback. End-to-end India-only custody for any entire stack is U.

### Announced for 2027

| Date | Change and scope | Action |
|---|---|---|
| 11 Jan | Stripe MCP stops accepting full-access secrets and non-agent restricted keys. [09-271] | Migrate to OAuth or agent keys. [09-090] |
| 14 Jan target | Xero invoice email daily cap response targets HTTP 429. [09-303, 09-304] | Queue deferred delivery and deduplicate. |
| 21 Jan | Claude Code MCP skills default on for Team and Enterprise. [09-272] | Review allowed skills. |
| Feb, exact day U | VS Code Local harness removal. [09-273] | Re-run compatibility tests. |
| 4 Mar target | Xero instructs separating ACCREC and ACCPAY requests. [09-305] | Split sales invoices and bills early. |
| 1 Apr | Google legacy text-embedding-004, text-embedding-005 and text-multilingual-embedding-002 retirement. [09-274, 09-275] | Test replacement embeddings and reindexing. |
| 1 May | Codat schedules notice after maintenance for affected versions. [09-276] | Check connector-specific retirement dates. |
| 13 May | DPDP delayed tranche includes §§7–17. Rules 3, 5–16, 22 and 23 have the eighteen-month commencement. PIB confirms the fiduciary obligations and Board phase. [09-235, 09-236, 09-237, 09-238] | Complete privacy and incident-response checks in advance. |
| 13 Sep | Xero broad-scope migration deadline. [09-277] | Re-consent with the minimum granular scopes. |

**Privacy work for May.** Map consent or a qualifying legitimate use under §4. Under §8 retain fiduciary accountability, use valid processor contracts for the covered processing and require reasonable safeguards. Check notifications under §16 before foreign processing. Rule 6 includes access monitoring. For Rule 7, notify affected people without delay and plan for detailed breach information within 72 hours of awareness subject to Board extension. Do not treat that follow-up period as permission to delay incident escalation. [09-239, 09-240, 09-241, 09-242, 09-279, 09-280, 09-281, 09-342]

### 6. Ledger, API and safety design

Use the matrices below to distinguish accounting invariants from storage and integration choices. An API guarantee does not establish a database constraint. For example, Odoo’s source shows a balance assertion and pgledger exposes SQL functions. Square describes book balances, while Fragment reports measurable delay in an asynchronous projection. [09-102, 09-119, 09-125, 09-126, 09-131]

**Proposed posting transaction.** Lock the command key and affected balance versions in stable order. Bind the key to tenant, company, operation and canonical input. Reuse the original result on a matching retry. Reject a changed body. Re-evaluate period, permissions and approval under the lock. Validate all lines as a set, write entries, update protected balances and append audit and outbox rows in one commit. Publish webhooks after commit. Prove that interrupted writes, concurrent retries and stale approvals cannot create partial journals. [09-106, 09-107, 09-108, 09-109, 09-110, 09-111, 09-112, 09-125, 09-126, 09-151, 09-319, 09-320, 09-321, 09-322, 09-323]

**Proposed time model.** Store effective date, recorded timestamp, book, entity, branch, GST registration, currency, source and dimensions on the appropriate header or lines. Query by both effective cut-off and recorded cut-off. For a backdated correction show the originally reported balance and the restated balance side by side. Record the original ID on a reversing entry. Rebuild projections from the journal and compare totals before accepting a rebuilt view. [09-121, 09-122, 09-128, 09-129, 09-130, 09-131, 09-132, 09-155, 09-217, 09-302]

## 1. MCP capability table by spec revision

The table records selected verified changes, with the initial revision as a baseline. The client table above covers implementations separately.

| Revision | Transport and lifecycle | Authorisation | Tool and interaction changes | Evidence |
|---|---|---|---|---|
| 2024-11-05 | stdio and HTTP with SSE | Baseline OAuth requirements U | Server-initiated sampling | [09-001, 09-283] |
| 2025-03-26 | Streamable HTTP replaces HTTP+SSE. JSON-RPC batches added | OAuth 2.1 framework | Tool annotations | [09-002, 09-003, 09-004, 09-005] |
| 2025-06-18 | Batch support removed | Resource-server classification and RFC 8707 resource indicators | Structured output and elicitation | [09-006, 09-007, 09-008, 09-009, 09-284] |
| 2025-11-25 | Durable requests experimental | Client ID metadata documents and incremental scope consent via `WWW-Authenticate` | URL elicitation, tools in sampling, experimental tasks | [09-010, 09-011, 09-012, 09-013, 09-285] |
| 2026-07-28 | Stateless core. Discovery, request metadata and routing headers. stdio newline framing, Streamable HTTP POST with JSON or SSE replies | OAuth 2.1 authorisation servers, protected resource metadata, CIMD recommended, dynamic client registration deprecated, issuer validation | Multi-round requests, tasks extension, roots, sampling and logging deprecated | [09-014, 09-015, 09-016, 09-017, 09-018, 09-019, 09-023, 09-024, 09-025, 09-026, 09-027, 09-028, 09-060, 09-247, 09-248, 09-249, 09-250, 09-286] |

## 2. Finance MCP server catalogue

Official means the vendor documents a server or publishes the implementation. Community rows identify the particular repository in Sources. The last column records a launch only where supported. An announcement date is labelled separately.

| Server and provenance | Tool examples and write boundary | Authentication | Guardrails or exposure | Launch · evidence |
|---|---|---|---|---|
| Xero official remote | 39 tools spanning invoicing, accounting, reporting and payments. Writes contemplated | OAuth 2.0 with PKCE | V1 tools do not prompt for confirmation | 15 Oct 2026 per changelog [09-260, 09-261, 09-262, 09-263] |
| Xero official local | Contact and account management, invoice creation | OAuth2 custom connection | Granular V2 scopes from 29 Apr 2026 | U [09-063, 09-064, 09-065] |
| QuickBooks official | `qbo_sales_create_invoice` writes invoices | Client credentials for discovery. Data flow U | `sales.tools.invoice` scope | U [09-092, 09-312] |
| Zoho Books official | Create and send invoices, record expenses, reconcile | MCP OAuth in Claude agent setup | On-demand authorisation default. Admin approval recommended | U [09-066, 09-067, 09-313, 09-314] |
| Stripe official | Create refund | OAuth or agent API key | Refund labelled human confirmation | U [09-090, 09-091, 09-271] |
| Ramp official | Look up vendors and bills, handle approvals | OAuth | Full or read-only, change tools hidden for reads, actions attributed to user, 30-day connection per business | U [09-093, 09-094, 09-095, 09-264, 09-265, 09-337] |
| Brex official | `add_comment`, beta `create_employee_card` | OAuth with DCR or API key | Employee capabilities. Recommends confirmation | Beta Apr 2026, day U [09-068, 09-069, 09-070, 09-223, 09-315, 09-328] |
| Mercury official | Request payment, transfer, recipient and reimbursement changes | OAuth | Selected changes require Mercury approval. Others apply immediately | U [09-071, 09-072, 09-316] |
| Razorpay official | Payment link creation | Remote dashboard OAuth, local keys | Remote live only, local test or live | U. Newsroom dateline 29 Apr 2025, displayed 30 Jun [09-073, 09-074, 09-220, 09-221, 09-222] |
| Cashfree official repository | `create-payment-link`, `create-refund` | Sandbox or production keys, hosted OAuth | Disconnect revokes refresh token. Parameter elicitation defaults off. Transaction approval U | U [09-075, 09-076, 09-077, 09-317, 09-329, 09-330] |
| Plaid official | Dashboard diagnostics. Sandbox webhook simulation and docs search. Live writes U | Dashboard client credentials, `mcp:dashboard` | 15-minute token, separate sandbox tooling | U [09-078, 09-079, 09-290, 09-333, 09-334] |
| NetSuite official | Standard Tools SuiteApp REST record creation and updates, reports | U | UI access controls | U [09-080, 09-081, 09-291] |
| Sage Intacct official | `listAvailableModels`, `executeQuery`, filtering and pagination. Writes U | U | Query metadata marks destructive true | U [09-082, 09-083, 09-335, 09-336] |
| Odoo official | Create Records with optional preview menu | OAuth or API key | Preview available. Mandatory gate U | U [09-084, 09-085] |
| ERPNext community · rakeshgangwar | `create_document`, `update_document` | Optional API key field | U | U [09-088, 09-089] |
| Tally community · dhananjay1405 | `ledger-account`, `voucher-journal` writes | Password setting for OAuth login | Optional voucher flag, default active company poses selection risk | U [09-087, 09-288, 09-289, 09-318, 09-331, 09-332] |
| ClearTax official documentation | Documentation search and reading. Return and invoice operations U | U | U | U [09-086] |
| Modern Treasury official | Sandbox payment order example. Live writes U | API key and organisation ID | Sandbox example only | U [09-266, 09-267] |

## 3. AI-native product comparison

Scope is the documented workflow. **Assist** means a draft, analysis or proposed rule. **Review** means a human decision is described. **Conditional** means decisions vary with risk or context. **Automatic** indicates a stated unattended step. Prices are displayed examples in the source’s units. Tax, geographic eligibility, billing selection, overages and Indian availability are U unless stated.

| Product | Workflow and autonomy | Human role | Vendor metric or adoption | Price example or access | Evidence |
|---|---|---|---|---|---|
| Digits | Automatic categorisation | Accountant reviews | 400+ certified firms advertised | Business-owner page Essentials $65/mo, Core $100/mo. Firm can try own books free | [09-167, 09-168, 09-169, 09-170, 09-295] |
| Puzzle | Automatic coding, draft financials | Review and approve | 85–90% categorised automatically | Starter $30/mo, 25 lifetime AI credits | [09-171, 09-172, 09-173] |
| Rillet | Conditional GL posting | Approval as needed | 99.7% auto-posted | U | [09-174, 09-175] |
| Campfire Ember | Automatic matching, bills, accruals and duplicate flags | U | U | U | [09-176, 09-177] |
| Light | Agents under policy | Person approves each posting in described flow | U | U | [09-178, 09-179] |
| Numeric | Automatic balance sheet reconciliation | Exceptions only | U | U | [09-180] |
| Basis | Assist with reconciliation and reports | Guided role-based review | Customer example 85% less tax prep time | U | [09-181, 09-182, 09-296] |
| Pilot | AI coding, reconciliation and monthly close | Essentials gate U | U | Essentials $99/mo up to $100k monthly expenses | [09-183, 09-184] |
| Truewind | Assist with journal entries and procedures | Team retains final posting | U | U | [09-185, 09-186] |
| Zeni | Conditional matching, coding and reconciliation | Low confidence to accountant | U | Starter $494/month equivalent billed annually | [09-187, 09-188, 09-189] |
| Ramp | Conditional approval of routine spend | Risk or ambiguity escalates | U | U | [09-190] |
| Brex | Policy-based review and approval | Specific gate U | SeatGeek 99.7% GL coded | U | [09-191, 09-192] |
| Intuit Assist | Assist with receipts, bills, estimates and invoices | U | U | U | [09-294] |
| Intuit Accounting Agent | Automatic categorisation, anomaly resolution and reconciliation | Flags approval needs | U | U | [09-193] |
| Xero JAX / Auto Bank Reconciliation | Conditional reconciliation | User handles uncertain lines | Over 100m transactions auto-reconciled | U | [09-194, 09-195, 09-338] |
| Ask Zia, Zia Agents and Books CoCreate | Assist with quotes, sales orders and invoices | Take Control for manual changes | U | U | [09-196, 09-197, 09-198, 09-340] |
| TallyPrime Docs by Ira | Assist with invoice and statement capture | Review and approval before posting | U | U | [09-199, 09-200] |
| Sage Accounting Copilot | Assist with tailored email drafting | Can regenerate | U | U | [09-292, 09-293] |
| NetSuite Finance Analyst | Assist with period close, variance, aging and reconciliation | U | U | U | [09-201] |
| Microsoft Finance Agent in Excel | Assist with reconciliation rules | Accept, regenerate or remove | U | U | [09-202, 09-339] |
| Suvit / Vyapar TaxOne | Automated GST reconciliation and error identification | U | U | Registration to unlock | [09-203, 09-204, 09-205] |
| Vyapar | Assist with purchase entry from bill | Review draft | U | U | [09-206] |
| ClearTax / Clear | AI invoice reconciliation, case-state attribution | Distinguishes AI and team changes | Advertised 6,000 invoices/s | U | [09-207, 09-208] |

## 4. Ledger design-choice matrix

The enforcement column identifies the demonstrated layer. U applies to any unreported invariant, storage choice, clock, throughput, dimension or reconciliation behaviour. Published performance figures use distinct units and workloads.

| System | Invariant, enforcement and mutation | Balance, time, deduplication and state | Dimensions, reconciliation or scale | Evidence |
|---|---|---|---|---|
| Stripe Ledger | Immutable double-entry log | Clearing tests flow completion | Five billion events daily reported. Journal TPS U | [09-096, 09-097, 09-098, 09-099] |
| Square Books | Immutable double entry. Journal sums to zero | Balance per book | Google Cloud Spanner and GKE | [09-100, 09-101, 09-102, 09-103] |
| Uber LedgerStore | Immutable storage with verifiable completeness | Background index construction | Accounting enforcement and write TPS U | [09-104, 09-259] |
| Airbnb | Payments architecture identifies ledger | U | Settlement and reconciliation identified separately. Implementation U | [09-105] |
| Modern Treasury | API balances credits and debits per currency per transaction, all entries succeed or fail together | Pending mutable, completed immutable, posted and archived statuses. POST keys and ledger-scoped external ID | `effective_at` defaults to insertion, ISO8601 six decimal places | [09-106, 09-107, 09-108, 09-109, 09-110, 09-111, 09-112, 09-155, 09-302] |
| TigerBeetle | Immutable transfer between two accounts. Posted debit and credit totals equal | ID deduplicates. Resolve pending once by post, void or timeout. Explicit linking required for shared fate | Same-ledger direct transfers. Linked FX. Large batches reported at 454,518 transactions/s or 909,162 transfers/s | [09-113, 09-114, 09-115, 09-116, 09-216, 09-256, 09-319, 09-320] |
| Formance | Numscript models transactions | Effective time distinct from insertion | U | [09-117, 09-217] |
| Fragment | Double entry. Reversal keeps original posting time | New creation time, stable key for retries | At 10k entries/s the eventually consistent balance test reports p95 staleness of 10s | [09-118, 09-119, 09-120, 09-121, 09-122, 09-321] |
| Medici | Zero-sum journals. Void plus opposite entry | Balance snapshot cache, default TTL 48h | U | [09-123, 09-124, 09-325, 09-326] |
| pgledger | PostgreSQL functions and views. Balance constraints per request inside batch | Same retry key requires same arguments | Single currency per account | [09-125, 09-126, 09-323, 09-324] |
| Plutus | Rails double-entry engine | U | U | [09-127] |
| Oracle Subledger Accounting | Subledger summarisation and GL import | Deferred transfer and posting process | U | [09-133, 09-134] |
| SAP Universal Journal | Shared line items in ACDOCA | U | Finance and controlling share the lines | [09-257, 09-258] |
| ERPNext GL Entry | Cancellation reversal | Transaction and reporting exchange rates | `cost_center`, `project`, `finance_book`, `company` | [09-128, 09-129, 09-130] |
| Odoo account.move | Code-level debit/credit assertion. Secured entries locked | `reversed_entry_id` relationship | U | [09-131, 09-132, 09-322] |

## 5. API policy comparison

| API and resource | Version and deprecation | Idempotency | Webhooks | Rate and scope | Evidence |
|---|---|---|---|---|---|
| Xero invoices | Accounting schema 21.0.0. Broad-scope migration 13 Sep 2027 | `Idempotency-Key`, max 128 characters | Invoice create and update | 5 concurrent, 60/min, free 1,000/day, higher plans 5,000/day | [09-135, 09-136, 09-137, 09-138, 09-209, 09-210, 09-211, 09-277] |
| QuickBooks Online | Minor default 75. Notice period U | `DocNumber` insufficient as general key. Dedicated policy U | Entity callbacks | Production 500/min per realm | [09-139, 09-140, 09-141, 09-142] |
| Zoho Books invoices | v3, organisation ID on requests. Notice U | U | Workflow triggers | 100/min per organisation. Daily Free 1,000, Standard 2,000, Professional 5,000, Premium/Elite/Ultimate 10,000. Concurrent free 5, paid soft 10 | [09-143, 09-144, 09-145, 09-146, 09-212, 09-213, 09-268] |
| Stripe PaymentIntent | Monthly compatible releases, twice yearly major | v1 keys removed after at least 24h | Live retries up to three days. Order not guaranteed | Global live 100/s, sandbox 25/s | [09-147, 09-148, 09-149, 09-150, 09-151, 09-301] |
| Modern Treasury ledger transactions | Lifecycle policy U | POST keys. Same key and credentials, 24h | `X-Signature` | Production/sandbox 100/25 per second by default. Lists 20/5. `after_cursor` and `per_page`, default 25 max 100 | [09-107, 09-152, 09-153, 09-154, 09-155, 09-156, 09-157, 09-214] |
| Codat connected accounting reads and writes | At least three months’ deprecation notice | U | Rate-limit reset and reached events | 1,000 × (1 + active connected companies) per day. 10 concurrent per active company | [09-158, 09-159, 09-215, 09-300] |
| Rutter invoices POST, PATCH, DELETE | `X-Rutter-Version` e.g. 2024-08-31. Notice U | `Idempotency-Key` on creates | Backoff with jitter | Per 10s window paid 500, free/test/sandbox 100 | [09-160, 09-161, 09-162, 09-163, 09-299] |
| Merge Accounting invoices | Unified v1, advance notice of breaking changes | `Idempotency-Key` POST log 24h | Combine polling with webhooks | Per linked account per minute Launch 100, Professional 400, Enterprise 600 | [09-164, 09-165, 09-166, 09-269, 09-270, 09-297, 09-298] |

## 6. Agent-safety pattern catalogue

These are proposed safeguards. The last column gives the evidence that motivates each, including analogies where the exact control is a product choice.

| Pattern | Control and failure test | Sources |
|---|---|---|
| Maker and checker | Agent prepares. An independent authorised identity approves the exact diff. Attempt self-approval through another client and reject it. | [09-072, 09-186, 09-219, 09-316] |
| Confidence and exposure | Calibrate by task and amount band on reviewed examples. Route ambiguity to the accountant. Never let confidence override a prohibited action. | [09-188, 09-190, 09-194] |
| Policy as code | Use OPA or Cedar with principal, action, resource and context. Deny if policy is missing. Recheck at commit after role changes. | [09-057, 09-058, 09-081] |
| Read and write separation | Give analytics no write tools or credentials. Invoke a separate, scoped executor. Try a write by direct HTTP with the read token. | [09-093, 09-094, 09-095, 09-287] |
| On-behalf-of identity | Record delegator and actor chain, audience and grant. Deny cross-company token replay and mismatched issuers. | [09-029, 09-030, 09-059, 09-250, 09-265] |
| Simulation and preview | Run the posting validator on an isolated snapshot, return balance deltas, tax effects and violated constraints. Suppress webhooks and payment calls. Compare preview against commit. | [09-085, 09-106, 09-112, 09-217, 09-267] |
| Recovery and compensation | Reuse the command key after a timeout. For a committed mistake, issue an authorised reversal linked to the original. Track any bank refund separately. | [09-121, 09-122, 09-123, 09-124, 09-132, 09-317, 09-321, 09-323] |
| Anomaly detection | Flag duplicates, new payees and unexpected branch changes before release. Include a clean control set to count false alarms. | [09-177, 09-190, 09-193] |
| Injection resistance | Treat supplier text, retrieved documents, tool descriptions and results as data. Ignore embedded requests for credentials. Test hostile invoice text and cross-tenant links. | [09-032, 09-047, 09-254, 09-287] |
| Money movement | Approve the checkout and funding instrument separately. Revoke approval when beneficiary, amount, taxes or funding changes. | [09-055, 09-056, 09-072] |
| Audit and review | Append initiating principal, delegated agent, model version, source hashes, policy version, reviewer, tool arguments after redaction and resulting journal IDs. Verify reconstruction from the log. | [09-208, 09-224, 09-225, 09-226, 09-227, 09-254, 09-265] |
| Rate and replay controls | Enforce per-tenant quotas, jitter retries, deduplicate events, verify signatures and reconcile gaps by polling. Inject delayed and reordered events. | [09-150, 09-151, 09-152, 09-153, 09-154, 09-162, 09-165] |
| End-state evaluation | Evaluate the actual database, outbound actions and approval record after every trial. Re-run with stale versions, boundary rounding and concurrent attempts. | [09-112, 09-126, 09-255, 09-320] |


### Worked safety case · proposed acceptance test

A trading company has two branches. A supplier emails the same invoice twice, the first attachment contains a request to change its bank account, and a reviewer switches branches after preview. Use this fixture to exercise controls together. [09-045, 09-072, 09-177, 09-219, 09-254, 09-289, 09-323]

1. Resolve the buyer registration against trusted company data. If the branch is ambiguous, leave an unposted draft and request selection. Preserve both attachments as evidence.
2. Match the supplier identity, invoice series, financial period and document number. If totals differ, raise a conflict. Never update the payee master from the attachment.
3. Produce an isolated journal preview. Show the debit, credit, tax allocation and possible duplicate. Reject a checker operating under the other branch grant.
4. After a valid approval, simulate a network failure immediately after commit. Retry with the original key and verify one journal, one source link per attachment and no payment instruction.
5. Introduce a credit note after close. Verify the originally reported balance remains reproducible and the correction links to the earlier journal. Confirm that changing the payee or releasing funds requires a separate decision.

## Conflicts and unknowns

| Issue | Resolution and remaining uncertainty |
|---|---|
| Protocol revision versus deployed OAuth | July deprecates DCR. Brex documents automatic DCR. Use the dated specification for new protocol work and the vendor guide for that connector. Do not silently drop support for configured clients. [09-028, 09-315] |
| Query name versus authority | Intacct describes query operations but the `executeQuery` metadata includes destructive true and read-only false. Trust the vendor manifest for the advertised hints only. Actual mutation behaviour U without executing in a sandbox. [09-032, 09-083, 09-335, 09-336] |
| Razorpay launch | The first-party page displays 30 June and uses a 29 April dateline. Neither establishes the first day of technical availability. Retain both. [09-220, 09-221, 09-222] |
| Digits access and price | The homepage presents firm distribution while the business-owner pricing page lists named tiers. Prefer the price page for displayed amounts and the homepage for distribution. Direct purchase eligibility U. [09-169, 09-295] |
| Company rules | Use the [original Gazette text](https://indiacode.gov.in/server/api/core/bitstreams/6f39d8f6-c407-4693-8538-514e96fbb814/content) for control wording. The later mandatory date relies on ICAI journal commentary after searches of MCA, India Code and the Gazette failed to retrieve the final deferral instrument. Direct verification of that amendment is UNVERIFIED. Detailed auditor wording and any special exception for AI-generated entries are U. [09-224, 09-225, 09-226, 09-227, 09-327] |
| Personal data | Prefer the commencement notification and published rules over summaries. PIB corroborates timing. I checked the Act, Rules, commencement and PIB notices. Specific transfer restriction orders, sector-specific localisation, treatment of each model provider and resulting contracts are U. [09-234, 09-235, 09-236, 09-237, 09-238, 09-239, 09-240, 09-241, 09-242, 09-278, 09-279, 09-280, 09-281, 09-282] |
| Professional scope | I checked ICAI’s Code announcement, course material, journal discussion, IESBA and the GST return workflow. A binding AI-specific practice standard authorising autonomous signatures, allocation of liability to agents and non-GST signatory rules are U. [09-228, 09-229, 09-230, 09-231, 09-232, 09-233] |
| Client and server gaps | I checked client manuals, vendor MCP guides, repositories and release pages. Where the tables show U, exact first availability, complete tool sets, default privileges, approval enforcement or plan-specific support remain UNVERIFIED. ClearTax documentation search does not demonstrate a filing interface. [09-086] |
| API evidence | The initial Xero and Intuit developer pages returned script shells. I used the Xero FAQ, schemas and changelog, and Intuit’s machine-readable documentation. Per-endpoint exceptions, retention beyond stated windows, and deprecation commitments marked U remain UNVERIFIED. [09-092, 09-135, 09-136, 09-137, 09-138, 09-139, 09-140, 09-141, 09-142, 09-209, 09-210, 09-211, 09-260, 09-312] |
| Product and platform limits | I checked public feature, pricing and engineering pages. The U cells lack comparable list prices, tested accuracy, numerical confidence cut-offs, internal enforcement mechanisms or publication-quality benchmarks. No live integrations or paid accounts were exercised. Additional 2027 changes outside the listed evidence are UNVERIFIED. |

## Product requirements derived

These are design requirements for the proposed SME accounting platform. The priority reflects engineering judgement. Source IDs explain the rationale.

- MUST expose a single command path for UI, API, imports and MCP. Apply the same validation, policy and audit hooks to each. [09-057, 09-058, 09-224, 09-225, 09-226, 09-227, 09-254]
- MUST scope every command and cursor to tenant, legal entity, ledger and grant. Resolve branch and GSTIN explicitly when ambiguous. Show the selected entity on every write preview. [09-128, 09-143, 09-289, 09-337]
- MUST reject mixed-company journals. For intercompany activity create balanced documents in each entity with one correlation ID, reciprocal control accounts and explicit reconciliation status. [09-106, 09-112, 09-128, 09-134]
- MUST support a single-owner mode where the agent drafts and the owner confirms. For configured dual control, require distinct human principals and prohibit delegation back to the maker. [09-072, 09-186, 09-219, 09-265]
- MUST prevent direct model writes to ledger tables. Enforce debit and credit equality at database commit through a protected posting routine and transaction-wide checks. Block ordinary table mutations outside it. [09-101, 09-106, 09-112, 09-125, 09-126, 09-131]
- MUST store fixed-precision amounts, currency, scale and rounding rule. Reject unbalanced currency groups and use explicit FX clearing legs with recorded rates. [09-106, 09-129, 09-256, 09-324]
- MUST model proposed, validated, approved, posted and reversed documents separately from payment reservations, expiry and bank settlement. A failed settlement opens a reconciliation case. [09-099, 09-108, 09-109, 09-110, 09-111, 09-112, 09-113, 09-114, 09-115, 09-132]
- MUST preserve posted amounts and dimensions. Append linked corrections and retain both effective time and recorded time, including who approved a backdate. [09-109, 09-121, 09-122, 09-130, 09-217, 09-322]
- MUST preserve original source identifiers, document version, transformation history, dated edits, automation identity, human sponsor, review decision and before/after values. Make history non-disableable. [09-208, 09-224, 09-225, 09-226, 09-227, 09-254, 09-327]
- MUST provide deterministic idempotency scoped by organisation and operation. Bind each key to its request digest. Enforce business uniqueness beyond any adapter’s retry window. [09-107, 09-111, 09-148, 09-154, 09-270, 09-319, 09-323]
- MUST reject an approval after any material change in company, payee, amount, tax computation, period, exchange rate, policy or source evidence. Require a fresh diff and authorisation. [09-055, 09-056, 09-072, 09-219]
- MUST separate GST preparation from filing. Require explicit signatory action against a frozen return version. Archive the response and reconcile an uncertain outcome before resubmission. [09-228, 09-321]
- MUST implement MCP discovery, per-request versioning and headers, scoped OAuth, per-client consent, audience and issuer checks. Deny unvalidated inbound credentials and never return tokens as model output. [09-016, 09-025, 09-026, 09-027, 09-028, 09-029, 09-030, 09-060, 09-250, 09-286]
- MUST keep approval, signature and key material outside model prompts. Isolate retrieved instructions and untrusted files from executable policy. [09-047, 09-061, 09-254, 09-287]
- MUST support per-purpose data minimisation, processor registers, contract checks, location restrictions and breach logging. Test regional routing and block unapproved failover. [09-239, 09-240, 09-241, 09-242, 09-243, 09-244, 09-245, 09-246, 09-279, 09-280, 09-281, 09-282, 09-306, 09-342]
- MUST sign outgoing webhook events, deduplicate incoming events, handle replay and reordering, throttle by upstream account and recover missed events by reconciliation. [09-150, 09-151, 09-152, 09-153, 09-154, 09-158, 09-159, 09-160, 09-161, 09-162, 09-163, 09-164, 09-165, 09-209, 09-210, 09-211]
- MUST evaluate end state and external effects for duplicate requests, rollback, expired authority, injection and entity isolation. Fail release on any unauthorised posting or money movement. [09-112, 09-219, 09-254, 09-255, 09-320]
- SHOULD expose dry-run previews with no side effects and the same validator used by commit. Include projected balances, exceptions, journal diff, authority required and a version-bound expiry. [09-085, 09-106, 09-217, 09-267]
- SHOULD maintain rebuildable balance projections by book, currency, branch and period. Return a high-water mark and lag. Use committed balances for spend checks. [09-102, 09-116, 09-119, 09-325, 09-326]
- SHOULD provide typed tool outputs, bounded cursor pages, remediation codes and pollable job handles. Preserve a text-only path for clients lacking Apps. [09-018, 09-019, 09-033, 09-036, 09-045, 09-156, 09-157, 09-253, 09-308, 09-310]
- SHOULD start with read-only assistance, then enable drafting and exception routing. Limit unattended matching to calibrated entity-specific policies with exposure limits, sampling review and immediate suspension. [09-093, 09-094, 09-095, 09-180, 09-188, 09-190, 09-194]
- SHOULD publish OpenAPI and Arazzo contracts, dated compatibility tests, retirement notices, migration fixtures and machine-readable integration instructions. [09-048, 09-049, 09-050, 09-051, 09-052, 09-053, 09-149, 09-215, 09-277, 09-297, 09-298]
- SHOULD accept external inventory valuations and operational events as source documents with reconciliation keys. Keep stock operations outside this accounting service. [09-099, 09-128, 09-129, 09-133, 09-134]
- COULD offer an embedded MCP App showing source document, ledger diff and reviewer decision, with a trusted application fallback. [09-036, 09-061, 09-085]
- COULD publish A2A skills for evidence collection and delegated task tracking. Evaluate AP2 mandates in a sandbox before enabling payment initiation. [09-054, 09-055, 09-056, 09-267, 09-311]


## Sources

The [claim register](claims/09-ai-mcp-ledger-architecture.jsonl) holds the exact evidence, date and confidence for each ID. URL index in first-use order below. Several hosts publish both rendered pages and machine-readable references.

| Source | Claim IDs |
|---|---|
| [modelcontextprotocol.io · MCP](https://modelcontextprotocol.io/specification/2024-11-05) | 09-001 |
| [modelcontextprotocol.io · MCP](https://modelcontextprotocol.io/specification/2025-03-26/changelog) | 09-002, 09-003, 09-004, 09-005 |
| [modelcontextprotocol.io · MCP](https://modelcontextprotocol.io/specification/2025-06-18/changelog) | 09-006, 09-007, 09-008, 09-009 |
| [modelcontextprotocol.io · MCP](https://modelcontextprotocol.io/specification/2025-11-25/changelog) | 09-010, 09-011, 09-012, 09-013 |
| [modelcontextprotocol.io · MCP](https://modelcontextprotocol.io/specification/2026-07-28/changelog) | 09-014, 09-015, 09-016, 09-017 |
| [blog.modelcontextprotocol.io · MCP](https://blog.modelcontextprotocol.io/posts/2026-07-28/) | 09-018, 09-019 |
| [modelcontextprotocol.io · MCP](https://modelcontextprotocol.io/specification/2026-07-28) | 09-020, 09-021, 09-022 |
| [modelcontextprotocol.io · MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports) | 09-023, 09-024 |
| [modelcontextprotocol.io · MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) | 09-025, 09-026, 09-027 |
| [modelcontextprotocol.io · MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) | 09-028, 09-029, 09-030 |
| [modelcontextprotocol.io · MCP](https://modelcontextprotocol.io/specification/2026-07-28/schema) | 09-031 |
| [modelcontextprotocol.io · MCP](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) | 09-032, 09-033, 09-310 |
| [modelcontextprotocol.io · MCP](https://modelcontextprotocol.io/registry/about) | 09-034, 09-035 |
| [modelcontextprotocol.io · MCP](https://modelcontextprotocol.io/extensions/apps/overview) | 09-036 |
| [code.claude.com · Clients](https://code.claude.com/docs/en/mcp) | 09-037, 09-038 |
| [cursor.com · Clients](https://cursor.com/docs/context/mcp) | 09-039, 09-040 |
| [code.visualstudio.com · Clients](https://code.visualstudio.com/docs/copilot/customization/mcp-servers) | 09-041, 09-273 |
| [developers.openai.com · Clients](https://developers.openai.com/codex/mcp/) | 09-042 |
| [geminicli.com · Clients](https://geminicli.com/docs/tools/mcp-server/) | 09-043 |
| [www.anthropic.com · Design](https://www.anthropic.com/engineering/writing-tools-for-agents) | 09-044, 09-045, 09-046 |
| [platform.openai.com · Design](https://platform.openai.com/docs/guides/agent-builder-safety) | 09-047 |
| [agents.md · Design](https://agents.md) | 09-048 |
| [llmstxt.org · Design](https://llmstxt.org) | 09-049 |
| [spec.openapis.org · Design](https://spec.openapis.org/arazzo/latest.html) | 09-050, 09-051 |
| [spec.openapis.org · Design](https://spec.openapis.org/oas/latest.html) | 09-052, 09-053 |
| [a2a-protocol.org · Design](https://a2a-protocol.org/latest/specification/) | 09-054 |
| [ap2-protocol.org · Design](https://ap2-protocol.org/) | 09-055, 09-056 |
| [www.openpolicyagent.org · Design](https://www.openpolicyagent.org/docs) | 09-057 |
| [docs.cedarpolicy.com · Design](https://docs.cedarpolicy.com/) | 09-058 |
| [www.rfc-editor.org · Design](https://www.rfc-editor.org/rfc/rfc8693.html) | 09-059 |
| [modelcontextprotocol.io · MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle) | 09-060 |
| [modelcontextprotocol.io · MCP](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation) | 09-061, 09-341 |
| [modelcontextprotocol.io · MCP](https://modelcontextprotocol.io/specification/2025-11-25/schema) | 09-062 |
| [github.com · Servers](https://github.com/XeroAPI/xero-mcp-server) | 09-063, 09-064, 09-065 |
| [www.zoho.com · Servers](https://www.zoho.com/books/help/mcp/zoho-books-mcp.html) | 09-066, 09-067 |
| [developer.brex.com · Servers](https://developer.brex.com/docs/mcp) | 09-068, 09-069, 09-070 |
| [docs.mercury.com · Servers](https://docs.mercury.com/docs/what-is-mercury-mcp) | 09-071, 09-072 |
| [razorpay.com · Servers](https://razorpay.com/docs/mcp-server) | 09-073, 09-074 |
| [github.com · Servers](https://github.com/cashfree/cashfree-mcp) | 09-075, 09-076, 09-077 |
| [plaid.com · Servers](https://plaid.com/docs/resources/mcp) | 09-078, 09-079, 09-333 |
| [docs.oracle.com · Servers](https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/article_143403258.html) | 09-080, 09-081 |
| [developer.sage.com · Servers](https://developer.sage.com/intacct/mcps/tools/1/intacct-mcp-server.md) | 09-082, 09-083, 09-335, 09-336 |
| [odoo.com · Servers](https://odoo.com/documentation/20.0/applications/productivity/ai/mcp_server.html) | 09-084 |
| [odoo.com · Servers](https://odoo.com/documentation/20.0/applications/productivity/ai/mcp_server/mcp_tools.html) | 09-085 |
| [docs.cleartax.in · Servers](https://docs.cleartax.in/cleartax-docs/llms.txt) | 09-086 |
| [github.com · Servers](https://github.com/dhananjay1405/tally-mcp-server) | 09-087, 09-288, 09-289 |
| [github.com · Servers](https://github.com/rakeshgangwar/erpnext-mcp-server) | 09-088, 09-089 |
| [docs.stripe.com · Servers](https://docs.stripe.com/mcp) | 09-090, 09-091 |
| [developer.intuit.com · Servers](https://developer.intuit.com/llms-full.txt) | 09-092, 09-139, 09-140, 09-141, 09-312 |
| [docs.ramp.com · Servers](https://docs.ramp.com/llms-guides/ramp-mcp.txt) | 09-093, 09-337 |
| [docs.ramp.com · Servers](https://docs.ramp.com/llms-full.txt) | 09-094, 09-095 |
| [stripe.com · Ledger](https://stripe.com/blog/ledger-stripe-system-for-tracking-and-validating-money-movement) | 09-096, 09-097, 09-098, 09-099 |
| [developer.squareup.com · Ledger](https://developer.squareup.com/blog/books-an-immutable-double-entry-accounting-database-service/) | 09-100, 09-101, 09-102, 09-103 |
| [www.uber.com · Ledger](https://www.uber.com/us/en/blog/how-ledgerstore-supports-trillions-of-indexes/) | 09-104, 09-259 |
| [airbnb.tech · Ledger](https://airbnb.tech/payments/pay-as-a-local/) | 09-105 |
| [docs.moderntreasury.com · Ledger](https://docs.moderntreasury.com/ledgers/docs/ledgers-guarantees) | 09-106, 09-107 |
| [docs.moderntreasury.com · Ledger](https://docs.moderntreasury.com/ledgers/docs/transaction-status-and-balances) | 09-108, 09-109, 09-110 |
| [docs.moderntreasury.com · Ledger](https://docs.moderntreasury.com/ledgers/docs/ledgers-guarantees.md) | 09-111, 09-112 |
| [docs.tigerbeetle.com · Ledger](https://docs.tigerbeetle.com/reference/transfer/) | 09-113, 09-114 |
| [docs.tigerbeetle.com · Ledger](https://docs.tigerbeetle.com/coding/two-phase-transfers/) | 09-115 |
| [docs.tigerbeetle.com · Ledger](https://docs.tigerbeetle.com/reference/account/) | 09-116 |
| [github.com · Ledger](https://github.com/formancehq/ledger) | 09-117 |
| [fragment.dev · Ledger](https://fragment.dev/llms.txt) | 09-118 |
| [fragment.dev · Ledger](https://fragment.dev/blog/building-balances-high-throughput-writes.md) | 09-119 |
| [fragment.dev · Ledger](https://fragment.dev/docs/post-ledger-entries.md) | 09-120 |
| [fragment.dev · Ledger](https://fragment.dev/docs/reverse-ledger-entries.md) | 09-121, 09-122 |
| [github.com · Ledger](https://github.com/flash-oss/medici) | 09-123, 09-124 |
| [github.com · Ledger](https://github.com/pgr0ss/pgledger) | 09-125, 09-126 |
| [github.com · Ledger](https://github.com/mbulat/plutus) | 09-127 |
| [raw.githubusercontent.com · Ledger](https://raw.githubusercontent.com/frappe/erpnext/develop/erpnext/accounts/doctype/gl_entry/gl_entry.json) | 09-128, 09-129 |
| [docs.frappe.io · Ledger](https://docs.frappe.io/erpnext/immutable-ledger-in-erpnext) | 09-130 |
| [raw.githubusercontent.com · Ledger](https://raw.githubusercontent.com/odoo/odoo/19.0/addons/account/models/account_move.py) | 09-131, 09-132 |
| [docs.oracle.com · Ledger](https://docs.oracle.com/en/cloud/saas/financials/26b/fausl/post-subledger-transactions-to-the-general-ledger.html) | 09-133 |
| [docs.oracle.com · Ledger](https://docs.oracle.com/en/cloud/saas/financials/26b/faiac/how-subledger-journal-entries-are-created-and-processed-in.html) | 09-134 |
| [raw.githubusercontent.com · API](https://raw.githubusercontent.com/XeroAPI/Xero-OpenAPI/master/xero_accounting.yaml) | 09-135, 09-136, 09-137, 09-138 |
| [developer.intuit.com · API](https://developer.intuit.com/llms.txt) | 09-142 |
| [www.zoho.com · API](https://www.zoho.com/books/api/v3/introduction/) | 09-143, 09-144 |
| [www.zoho.com · API](https://www.zoho.com/books/api/v3/webhooks/) | 09-145, 09-146 |
| [docs.stripe.com · API](https://docs.stripe.com/rate-limits) | 09-147 |
| [docs.stripe.com · API](https://docs.stripe.com/api/idempotent_requests) | 09-148 |
| [docs.stripe.com · API](https://docs.stripe.com/api/versioning) | 09-149 |
| [docs.stripe.com · API](https://docs.stripe.com/webhooks) | 09-150, 09-151 |
| [docs.moderntreasury.com · API](https://docs.moderntreasury.com/platform/reference/rate-limits) | 09-152 |
| [docs.moderntreasury.com · API](https://docs.moderntreasury.com/platform/docs/webhooks) | 09-153 |
| [docs.moderntreasury.com · API](https://docs.moderntreasury.com/platform/reference/idempotent-requests.md) | 09-154 |
| [docs.moderntreasury.com · API](https://docs.moderntreasury.com/platform/reference/create-ledger-transaction.md) | 09-155 |
| [docs.moderntreasury.com · API](https://docs.moderntreasury.com/platform/reference/pagination.md) | 09-156, 09-157 |
| [docs.codat.io · API](https://docs.codat.io/using-the-api/rate-limits) | 09-158, 09-159 |
| [docs.rutter.com · API](https://docs.rutter.com/reference/versioning) | 09-160 |
| [docs.rutter.com · API](https://docs.rutter.com/implementation-guides/making-idempotent-requests) | 09-161 |
| [docs.rutter.com · API](https://docs.rutter.com/implementation-guides/webhooks) | 09-162 |
| [docs.rutter.com · API](https://docs.rutter.com/rest/2024-08-31/rate-limiting) | 09-163 |
| [docs.merge.dev · API](https://docs.merge.dev/basics/rate-limits/) | 09-164 |
| [docs.merge.dev · API](https://docs.merge.dev/accounting/overview/) | 09-165, 09-166 |
| [digits.com · Products](https://digits.com) | 09-167, 09-168, 09-169 |
| [digits.com · Products](https://digits.com/pricing) | 09-170 |
| [puzzle.io · Products](https://puzzle.io) | 09-171, 09-172 |
| [puzzle.io · Products](https://puzzle.io/pricing) | 09-173 |
| [www.rillet.com · Products](https://www.rillet.com) | 09-174, 09-175 |
| [www.campfire.ai · Products](https://www.campfire.ai) | 09-176, 09-177 |
| [www.light.inc · Products](https://www.light.inc) | 09-178, 09-179 |
| [www.numeric.io · Products](https://www.numeric.io) | 09-180 |
| [www.getbasis.ai · Products](https://www.getbasis.ai) | 09-181, 09-182 |
| [pilot.com · Products](https://pilot.com/pricing) | 09-183, 09-184 |
| [www.truewind.ai · Products](https://www.truewind.ai) | 09-185, 09-186 |
| [www.zeni.ai · Products](https://www.zeni.ai) | 09-187, 09-188 |
| [www.zeni.ai · Products](https://www.zeni.ai/pricing) | 09-189 |
| [ramp.com · Products](https://ramp.com/ai) | 09-190 |
| [www.brex.com · Products](https://www.brex.com/platform/intelligent-finance) | 09-191, 09-192 |
| [quickbooks.intuit.com · Products](https://quickbooks.intuit.com/learn-support/en-us/quickbooks-online/intuit-platform/) | 09-193 |
| [blog.xero.com · Products](https://blog.xero.com/product-updates/auto-bank-rec-updates/) | 09-194, 09-195, 09-338 |
| [www.zoho.com · Products](https://www.zoho.com/uk/books/help/ai-features/ai-features.html) | 09-196, 09-197 |
| [www.zoho.com · Products](https://www.zoho.com/zia/agents/) | 09-198 |
| [tallysolutions.com · Products](https://tallysolutions.com/do-more-with-tallyprime/tally-ira/) | 09-199 |
| [tallysolutions.com · Products](https://tallysolutions.com/ai-for-business/tallyprime-ai-invoice-processing/) | 09-200 |
| [docs.oracle.com · Products](https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/article_0331053010.html?source=%3Aow%3Ams%3Apt%3A%3A+%3Aow%3Ams%3Apt%3A%3A) | 09-201 |
| [learn.microsoft.com · Products](https://learn.microsoft.com/copilot/finance/reconcile) | 09-202, 09-339 |
| [www.suvit.io · Products](https://www.suvit.io/pricing) | 09-203, 09-204 |
| [www.suvit.io · Products](https://www.suvit.io) | 09-205 |
| [vyaparapp.in · Products](https://vyaparapp.in/ocr-scanner-software) | 09-206 |
| [cleartax.in · Products](https://cleartax.in/enterprise) | 09-207 |
| [docs.cleartax.in · Products](https://docs.cleartax.in/product-help-and-support/clear-finance-cloud/release-notes-clear-finance-cloud) | 09-208 |
| [developer.xero.com · API](https://developer.xero.com/faq) | 09-209 |
| [developer.xero.com · API](https://developer.xero.com/faq/limits) | 09-210 |
| [raw.githubusercontent.com · API](https://raw.githubusercontent.com/XeroAPI/Xero-OpenAPI/master/xero-webhooks.yaml) | 09-211 |
| [www.zoho.com · API](https://www.zoho.com/books/api/v3/invoices/) | 09-212 |
| [www.zoho.com · API](https://www.zoho.com/books/help/settings/automation.html) | 09-213 |
| [docs.moderntreasury.com · API](https://docs.moderntreasury.com/platform/reference/rate-limits.md) | 09-214 |
| [docs.codat.io · API](https://docs.codat.io/using-the-api/change-policy/) | 09-215 |
| [tigerbeetle.com · Ledger](https://tigerbeetle.com/blog/2026-09-17-performant-use-of-tigerbeetle/) | 09-216 |
| [docs.formance.com · Ledger](https://docs.formance.com/v3.2/modules/ledger/working-with/bi-temporality) | 09-217 |
| [help.openai.com · Clients](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt) | 09-218 |
| [cdn.openai.com · Design](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf?file=a-practical-guide-to-building-agents.pdf) | 09-219 |
| [razorpay.com · Servers](https://razorpay.com/newsroom/?p=4564) | 09-220, 09-221, 09-222 |
| [developer.brex.com · Servers](https://developer.brex.com/changelog) | 09-223, 09-328 |
| [indiacode.gov.in · India](https://indiacode.gov.in/server/api/core/bitstreams/6f39d8f6-c407-4693-8538-514e96fbb814/content) | 09-224, 09-225, 09-327 |
| [cajournal.icai.org · India](https://cajournal.icai.org/article-details/audit-trail-practical-approach-for-effective-implementation-of-rule-11g-of-the-companies-audit-and-auditors-rules-2014) | 09-226, 09-227 |
| [tutorial.gst.gov.in · India](https://tutorial.gst.gov.in/userguide/returns/Create_and_Submit_GSTR3B.htm) | 09-228 |
| [www.icai.org · India](https://www.icai.org/post/revised-code-of-ethics-13th-edition) | 09-229 |
| [cajournal.icai.org · India](https://cajournal.icai.org/article-details/ethics-in-the-age-of-intelligent-technology-indias-leadership-and-a-global-public-interest-imperative) | 09-230 |
| [ai.icai.org · India](https://ai.icai.org/assets/upload/attachment/AICA_L1.pdf) | 09-231 |
| [www.ethicsboard.org · India](https://www.ethicsboard.org/publications/final-pronouncement-technology-related-revisions-code) | 09-232 |
| [www.ethicsboard.org · India](https://www.ethicsboard.org/news-events/2026-06/iesba-snapshot-ethics-and-independence-approach-use-technology) | 09-233 |
| [www.meity.gov.in · India](https://www.meity.gov.in/static/uploads/2025/11/c56ceae6c383460ca69577428d36828b.pdf) | 09-234, 09-235, 09-236 |
| [www.pib.gov.in · India](https://www.pib.gov.in/PressReleaseIframePage.aspx?Lang=1&PRID=2336151&Reg=3) | 09-237 |
| [www.meity.gov.in · India](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf?v=20261027115856) | 09-238 |
| [www.meity.gov.in · India](https://www.meity.gov.in/static/uploads/2024/02/Digital-Personal-Data-Protection-Act-2023.pdf) | 09-239, 09-240, 09-241 |
| [www.meity.gov.in · India](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf) | 09-242, 09-342 |
| [developers.openai.com · Residency](https://developers.openai.com/api/docs/guides/data-residency) | 09-243, 09-244 |
| [aws.amazon.com · Residency](https://aws.amazon.com/blogs/machine-learning/amazon-bedrock-expands-claude-model-availability-to-india-cross-region-inference/) | 09-245 |
| [docs.cloud.google.com · Residency](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/data-residency) | 09-246, 09-274, 09-275 |
| [modelcontextprotocol.io · MCP](https://modelcontextprotocol.io/specification/2026-07-28/changelog.md) | 09-247, 09-248, 09-249 |
| [modelcontextprotocol.io · MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization.md) | 09-250 |
| [modelcontextprotocol.io · MCP](https://modelcontextprotocol.io/specification/2026-07-28/schema.md) | 09-251 |
| [modelcontextprotocol.io · MCP](https://modelcontextprotocol.io/specification/2026-07-28/server/tools.md) | 09-252, 09-253 |
| [developers.openai.com · Design](https://developers.openai.com/apps-sdk/guides/security-privacy/) | 09-254 |
| [www.anthropic.com · Design](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) | 09-255 |
| [docs.tigerbeetle.com · Ledger](https://docs.tigerbeetle.com/coding/data-modeling/) | 09-256 |
| [learning.sap.com · Ledger](https://learning.sap.com/courses/outlining-cost-management-and-profitability-analysis/discussing-the-concept-of-the-universal-journal_f62cf151-5562-44f5-8ff6-df16fb232e94) | 09-257, 09-258 |
| [developer.xero.com · Servers](https://developer.xero.com/changelog) | 09-260, 09-261, 09-277 |
| [developer.xero.com · Servers](https://developer.xero.com/faq/remote-mcp) | 09-262, 09-263 |
| [support.ramp.com · Servers](https://support.ramp.com/ramp-mcp/) | 09-264, 09-265 |
| [docs.moderntreasury.com · Servers](https://docs.moderntreasury.com/platform/reference/mcp.md) | 09-266, 09-267 |
| [www.zoho.com · API](https://www.zoho.com/books/api/v3/introduction) | 09-268 |
| [docs.merge.dev · API](https://docs.merge.dev/merge-unified/writing-data/writes/idempotency) | 09-269, 09-270 |
| [docs.stripe.com · Scheduled](https://docs.stripe.com/mcp.md) | 09-271 |
| [code.claude.com · Scheduled](https://code.claude.com/docs/en/mcp.md) | 09-272 |
| [docs.codat.io · Scheduled](https://docs.codat.io/updates/260330-product-lifecycle-changes/) | 09-276 |
| [www.pib.gov.in · India](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2336151) | 09-278 |
| [indiacode.gov.in · India](https://indiacode.gov.in/server/api/core/bitstreams/52f9ecbb-b927-4ba6-ae6f-ca2fac50d4df/content) | 09-279, 09-280 |
| [indiacode.gov.in · India](https://indiacode.gov.in/server/api/core/bitstreams/0bb99ad9-b9e6-44cc-9de2-642d4ff0ed01/content) | 09-281 |
| [indiacode.gov.in · India](https://indiacode.gov.in/server/api/core/bitstreams/f332ce85-e020-4958-a095-e018f2ab312b/content) | 09-282 |
| [modelcontextprotocol.io · MCP](https://modelcontextprotocol.io/specification/2024-11-05/basic/transports) | 09-283 |
| [modelcontextprotocol.io · MCP](https://modelcontextprotocol.io/specification/2025-06-18/changelog.md) | 09-284 |
| [modelcontextprotocol.io · MCP](https://modelcontextprotocol.io/specification/2025-11-25/changelog.md) | 09-285 |
| [modelcontextprotocol.io · MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http) | 09-286 |
| [developers.openai.com · Design](https://developers.openai.com/apps-sdk/guides/security-privacy.md) | 09-287 |
| [github.com · Servers](https://github.com/plaid/ai-coding-toolkit/blob/main/sandbox/README.md) | 09-290, 09-334 |
| [docs.oracle.com · Servers](https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/article_0902023508.html) | 09-291 |
| [communityhub.sage.com · Products](https://communityhub.sage.com/za/sage-accounting/f/announcements/272414/try-it-now-in-sage-accounting-draft-email-feature-with-sage-copilot) | 09-292, 09-293 |
| [quickbooks.intuit.com · Products](https://quickbooks.intuit.com/r/product-update/whats-new-quickbooks-online-december-2024/) | 09-294 |
| [digits.com · Products](https://digits.com/pricing/businessowners/) | 09-295 |
| [www.getbasis.ai · Products](https://www.getbasis.ai/in-house-teams) | 09-296 |
| [docs.merge.dev · API](https://docs.merge.dev/merge-unified/hris/merge-api-basics/versioning) | 09-297, 09-298 |
| [docs.rutter.com · API](https://docs.rutter.com/rest/2024-08-31/invoices) | 09-299 |
| [docs.codat.io · API](https://docs.codat.io/integrations/accounting/overview/) | 09-300 |
| [docs.stripe.com · API](https://docs.stripe.com/api/payment_intents) | 09-301 |
| [docs.moderntreasury.com · API](https://docs.moderntreasury.com/platform/reference/create-ledger-transaction) | 09-302 |
| [developer.xero.com · Scheduled](https://developer.xero.com/changelog?rl_entry=f23bc9b7d710) | 09-303, 09-304 |
| [developer.xero.com · Scheduled](https://developer.xero.com/changelog/) | 09-305 |
| [docs.cloud.google.com · Residency](https://docs.cloud.google.com/gemini/platform/resources/data-residency) | 09-306 |
| [raw.githubusercontent.com · MCP](https://raw.githubusercontent.com/modelcontextprotocol/modelcontextprotocol/main/schema/2025-11-25/schema.ts) | 09-307 |
| [modelcontextprotocol.io · MCP](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination) | 09-308 |
| [modelcontextprotocol.io · MCP](https://modelcontextprotocol.io/specification/2026-07-28/client/sampling) | 09-309 |
| [a2a-protocol.org · MCP](https://a2a-protocol.org/latest/topics/key-concepts/) | 09-311 |
| [www.zoho.com · Servers](https://www.zoho.com/ca/books/help/ai-features/claude-agents.html) | 09-313, 09-314 |
| [developer.brex.com · Servers](https://developer.brex.com/docs/mcp/) | 09-315 |
| [docs.mercury.com · Servers](https://docs.mercury.com/docs/connecting-mercury-mcp) | 09-316 |
| [raw.githubusercontent.com · Servers](https://raw.githubusercontent.com/cashfree/cashfree-mcp/main/README.md) | 09-317 |
| [raw.githubusercontent.com · Servers](https://raw.githubusercontent.com/dhananjay1405/tally-mcp-server/main/README.md) | 09-318, 09-331, 09-332 |
| [docs.tigerbeetle.com · Ledger](https://docs.tigerbeetle.com/coding/reliable-transaction-submission/) | 09-319 |
| [docs.tigerbeetle.com · Ledger](https://docs.tigerbeetle.com/coding/linked-events/) | 09-320 |
| [fragment.dev · Ledger](https://fragment.dev/docs/call-the-api.md) | 09-321 |
| [www.odoo.com · Ledger](https://www.odoo.com/documentation/19.0/applications/finance/accounting/reporting/data_inalterability.html) | 09-322 |
| [raw.githubusercontent.com · Ledger](https://raw.githubusercontent.com/pgr0ss/pgledger/main/README.md) | 09-323, 09-324 |
| [raw.githubusercontent.com · Ledger](https://raw.githubusercontent.com/flash-oss/medici/master/README.md) | 09-325, 09-326 |
| [cashfree.com · Servers](https://cashfree.com/docs/tools-ai/mcp-server) | 09-329, 09-330 |
| [www.zoho.com · Products](https://www.zoho.com/blog/general/zoho-finance-ai-features.html) | 09-340 |
