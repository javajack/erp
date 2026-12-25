---
title: "AI, MCP and ledger architecture evidence"
description: "Protocol revisions, approval controls and ledger guarantees show how accounting agents can read, propose and post financial changes."
sidebar:
  order: 11
---

This page traces how artificial intelligence (AI) assistants use the Model Context Protocol (MCP), where people approve financial actions and how ledgers record the results. It compares specification text, vendor documentation and implementation examples using automated quote checks and an independent audit of failures and a sample.

## Key findings

- The latest labelled revision, 2026-07-28, removes protocol sessions, requires `server/discover` and deprecates roots, sampling and logging. (`09-014`, `09-015`, `09-016`, `09-017`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/changelog))
- A proxy needs consent for each client. An MCP server must reject a token issued for another audience. (`09-029`, `09-030`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices))
- Tool annotations are untrusted by default. Sage Intacct’s query tool, for example, carries a destructive hint. (`09-032`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)) (`09-335`, `09-336`, [developer.sage.com](https://developer.sage.com/intacct/mcps/tools/1/intacct-mcp-server.md))
- Approval varies by surface. ChatGPT asks according to context and app permissions, while Xero’s remote V1 tools do not ask for confirmation. (`09-218`, [help.openai.com](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt)) (`09-263`, [developer.xero.com](https://developer.xero.com/faq/remote-mcp))
- Truewind leaves final posting authority with the customer’s team. Zeni sends low-confidence cases to an accountant. (`09-186`, [truewind.ai](https://www.truewind.ai)) (`09-188`, [zeni.ai](https://www.zeni.ai))
- Stripe reports five billion events daily in its immutable double-entry ledger. Square requires each journal to sum to zero. (`09-096`, `09-097`, `09-098`, [stripe.com](https://stripe.com/blog/ledger-stripe-system-for-tracking-and-validating-money-movement)) (`09-101`, [developer.squareup.com](https://developer.squareup.com/blog/books-an-immutable-double-entry-accounting-database-service/))
- A reversal can affect an earlier period while leaving a new record of the correction. Fragment preserves the original posting time and assigns a new creation time. (`09-121`, `09-122`, [fragment.dev](https://fragment.dev/docs/reverse-ledger-entries.md))
- Retry protection and webhook delivery have different time limits. Stripe v1 can remove keys after at least 24 hours, while live webhook retries can run for up to three days. (`09-148`, [docs.stripe.com](https://docs.stripe.com/api/idempotent_requests)) (`09-150`, [docs.stripe.com](https://docs.stripe.com/webhooks))
- The Companies (Accounts) Rules proviso covers each transaction and requires a dated edit log and an audit trail that cannot be disabled. (`09-224`, `09-225`, `09-327`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/6f39d8f6-c407-4693-8538-514e96fbb814/content))
- The eighteen-month Digital Personal Data Protection (DPDP) phase includes sections 7–17 from 13 May 2027. (`09-235`, `09-236`, [MeitY](https://www.meity.gov.in/static/uploads/2025/11/c56ceae6c383460ca69577428d36828b.pdf))

## Protocol revisions and compatibility

### Changes by revision

HTTP means Hypertext Transfer Protocol. Server-sent events (SSE) carry streamed replies. JSON is JavaScript Object Notation and RPC means remote procedure call. (`09-002`, `09-003`, [MCP specification](https://modelcontextprotocol.io/specification/2025-03-26/changelog)) (`09-024`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports))

| Revision | Change | Evidence |
| --- | --- | --- |
| 2024-11-05 | The baseline transports were standard input and output (`stdio`) and HTTP with SSE. | `09-283`, [MCP specification](https://modelcontextprotocol.io/specification/2024-11-05/basic/transports) |
| 2024-11-05 | Sampling let a server start recursive interactions with a large language model. | `09-001`, [MCP specification](https://modelcontextprotocol.io/specification/2024-11-05) |
| 2025-03-26 | Streamable HTTP replaced HTTP with SSE. This revision added JSON-RPC batches. | `09-002`, `09-003`, [MCP specification](https://modelcontextprotocol.io/specification/2025-03-26/changelog) |
| 2025-03-26 | Tool annotations and an OAuth 2.1 authorisation framework appeared. | `09-004`, `09-005`, [MCP specification](https://modelcontextprotocol.io/specification/2025-03-26/changelog) |
| 2025-06-18 | Batch support ended. Tools gained structured output and servers could ask users for additional input through elicitation. | `09-006`, `09-007`, `09-008`, [MCP specification](https://modelcontextprotocol.io/specification/2025-06-18/changelog) |
| 2025-06-18 | MCP servers became OAuth resource servers. | `09-009`, [MCP specification](https://modelcontextprotocol.io/specification/2025-06-18/changelog) |
| 2025-06-18 | Clients had to use resource indicators under Request for Comments (RFC) 8707. | `09-284`, [MCP specification](https://modelcontextprotocol.io/specification/2025-06-18/changelog.md) |
| 2025-11-25 | Elicitation gained a uniform resource locator (URL) mode and sampling gained tool calls. | `09-010`, `09-011`, [MCP specification](https://modelcontextprotocol.io/specification/2025-11-25/changelog) |
| 2025-11-25 | Tasks introduced experimental durable requests. Registration gained support for client identifier (ID) metadata documents. | `09-012`, `09-013`, [MCP specification](https://modelcontextprotocol.io/specification/2025-11-25/changelog) |
| 2025-11-25 | Incremental authorisation used `WWW-Authenticate`. | `09-285`, [MCP specification](https://modelcontextprotocol.io/specification/2025-11-25/changelog.md) |
| 2026-07-28 | This revision carries the latest label. It removes protocol sessions and requires `server/discover`. | `09-014`, `09-015`, `09-016`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| 2026-07-28 | The initialisation handshake was removed. | `09-247`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/changelog.md) |
| 2026-07-28 | Roots, sampling and logging became deprecated. | `09-017`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| 2026-07-28 | Tasks moved out of core into `io.modelcontextprotocol/tasks`. Poll with `tasks/get` and update with `tasks/update`. | `09-018`, `09-019`, [blog.modelcontextprotocol.io](https://blog.modelcontextprotocol.io/posts/2026-07-28/) |

### What travels with a request

| Surface | 2026-07-28 behaviour | Evidence |
| --- | --- | --- |
| Version | Each request declares its version in `_meta`. HTTP also carries `MCP-Protocol-Version`. | `09-060`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle) |
| Routing | HTTP uses `Mcp-Method` and, depending on the operation, `Mcp-Name`. | `09-286`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http) |
| Local transport | Newlines separate `stdio` messages. | `09-023`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports) |
| Remote transport | Each message uses HTTP POST to a single endpoint. The reply is a JSON object or a request-specific SSE stream. | `09-024`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports) |
| Pagination | The cursor is opaque. | `09-308`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/server/utilities/pagination) |

### What the server can offer

| Feature | Meaning | Evidence |
| --- | --- | --- |
| Prompt | A template for a user workflow. | `09-020`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28) |
| Resource | Data or context. | `09-021`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28) |
| Tool | An executable function. | `09-022`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28) |
| Tool output | `structuredContent` carries a JSON value. The tool can supply an optional `outputSchema` using JSON Schema. | `09-033`, `09-310`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) |
| Names and errors | Recommended tool names are 1–128 characters long. An execution failure can set `isError` to true so the caller can recover. | `09-252`, `09-253`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools.md) |
| Registry | The central public server metadata registry is in preview. | `09-034`, `09-035`, [MCP specification](https://modelcontextprotocol.io/registry/about) |
| MCP Apps | The host controls the sandboxed frame that contains the app. | `09-036`, [MCP specification](https://modelcontextprotocol.io/extensions/apps/overview) |

### Asking for missing information

The protocol distinguishes a request for user input from a request to run a model. Elicitation supports forms and URLs. The sampling guidance recommends letting a person deny the model request. (`09-341`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation)) (`09-309`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/client/sampling))

| Step | Multi-round request | Evidence |
| --- | --- | --- |
| Ask | The server returns `InputRequiredResult` with `resultType` set to `input_required` and the questions in `inputRequests`. | `09-248`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/changelog.md) |
| Collect | URL mode can keep a sensitive interaction outside the client. | `09-061`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/client/elicitation) |
| Resume | The retry supplies `inputResponses`. | `09-249`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/changelog.md) |

### Authorisation for a protected server

OAuth is the authorisation framework here. Registration identifies a client, while proxy consent covers each client separately. (`09-025`, `09-027`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)) (`09-029`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices))

| Check | Requirement or recommendation | Evidence |
| --- | --- | --- |
| Authorisation server | Must implement OAuth 2.1. | `09-025`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) |
| Discovery | The resource server must implement OAuth 2.0 Protected Resource Metadata. | `09-026`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) |
| Registration | Support for OAuth Client ID Metadata Documents is recommended. | `09-027`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) |
| Older registration path | Dynamic Client Registration is deprecated. | `09-028`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) |
| Issuer | Before sending the authorisation code, the client must apply RFC 9207 section 2.4 validation. | `09-250`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization.md) |
| Proxy | Obtain consent per client. | `09-029`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) |
| Audience | Accept only tokens explicitly issued for this MCP server. | `09-030`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) |

### Hints and actual permissions

The three fields below are optional true-or-false values. The specification treats annotations as untrusted by default. (`09-031`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/schema)) (`09-032`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools))

| Field | Meaning when true | Evidence |
| --- | --- | --- |
| `readOnlyHint` | The tool says it leaves its environment unchanged. | `09-307`, [modelcontextprotocol source](https://raw.githubusercontent.com/modelcontextprotocol/modelcontextprotocol/main/schema/2025-11-25/schema.ts) |
| `destructiveHint` | An update may be destructive. | `09-062`, [MCP specification](https://modelcontextprotocol.io/specification/2025-11-25/schema) |
| `idempotentHint` | Repeating the same arguments has no further effect. | `09-251`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/schema.md) |

### Documented client support

| Client | Documented capability | Evidence |
| --- | --- | --- |
| ChatGPT | Apps can write. Confirmation depends on permissions and the action’s context. | `09-218`, [help.openai.com](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt) |
| Claude Code | Accepts `streamable-http` as an alias for `http` and documents tasks running on the server. | `09-037`, `09-038`, [code.claude.com](https://code.claude.com/docs/en/mcp) |
| Grok Build | Grok Build, formerly Cursor, lists MCP elicitation and the Apps extension as supported. | `09-040`, [cursor.com](https://cursor.com/docs/context/mcp) |
| Earlier Cursor documentation | Lists prompts and resources. | `09-039`, [cursor.com](https://cursor.com/docs/context/mcp) |
| Visual Studio Code (VS Code) Copilot | Users can add servers for tools and data. | `09-041`, [code.visualstudio.com](https://code.visualstudio.com/docs/copilot/customization/mcp-servers) |
| Codex | Supports Streamable HTTP with a bearer token or OAuth. | `09-042`, [developers.openai.com](https://developers.openai.com/codex/mcp/) |
| Gemini command-line interface (CLI) | Supports `stdio`, SSE and Streamable HTTP. | `09-043`, [geminicli.com](https://geminicli.com/docs/tools/mcp-server/) |

## Agent safety and delegation

### Attack classes and the checks they motivate

OpenAI advises assuming that prompt injection and malicious inputs will reach the server. The examples below describe what to check at each boundary. (`09-254`, [developers.openai.com](https://developers.openai.com/apps-sdk/guides/security-privacy/))

| Risk | Documented protection or warning | Evidence |
| --- | --- | --- |
| Instructions embedded in untrusted input | Review each handoff, the data passed to tools and where someone approves sensitive actions. | `09-047`, [platform.openai.com](https://platform.openai.com/docs/guides/agent-builder-safety) |
| Malicious tool arguments | Validate every input and keep audit logs. | `09-254`, [developers.openai.com](https://developers.openai.com/apps-sdk/guides/security-privacy/) |
| Misleading tool annotations | Treat tool hints as untrusted by default. | `09-032`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools) |
| A proxy acting for a client without consent | Require per-client consent. | `09-029`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) |
| Reuse of a token meant for a different service | Reject a token outside the server’s audience. | `09-030`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) |
| Issuer mix-up during authorisation | Validate the issuer before transmitting the code. | `09-250`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization.md) |
| Excessive access to data or networks | Request only the scopes, storage and network access needed. | `09-287`, [developers.openai.com](https://developers.openai.com/apps-sdk/guides/security-privacy.md) |
| Sensitive, irreversible or high-stakes action | Trigger human oversight. | `09-219`, [cdn.openai.com](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf?file=a-practical-guide-to-building-agents.pdf) |

### What an approval covers

A payment request, a posting and an automated classification involve different controls. Mercury names the requests that require approval. Light describes approval of each posting. Zeni escalates on low confidence. (`09-072`, [docs.mercury.com](https://docs.mercury.com/docs/what-is-mercury-mcp)) (`09-178`, [light.inc](https://www.light.inc)) (`09-188`, [zeni.ai](https://www.zeni.ai))

| Control question | Documented example | Evidence |
| --- | --- | --- |
| Can a read-only user see a write tool? | Ramp hides tools that make changes on a read-only connection. | `09-094`, [docs.ramp.com](https://docs.ramp.com/llms-full.txt) |
| Can the user inspect a proposed record? | Odoo offers an optional preview menu when creating records. | `09-085`, [odoo.com](https://odoo.com/documentation/20.0/applications/productivity/ai/mcp_server/mcp_tools.html) |
| Whose identity appears on the action? | Ramp attributes actions to the user who connected the account. | `09-265`, [support.ramp.com](https://support.ramp.com/ramp-mcp/) |
| Can the reviewer distinguish AI from human work? | Clear shows who set the case state and why. | `09-208`, [docs.cleartax.in](https://docs.cleartax.in/product-help-and-support/clear-finance-cloud/release-notes-clear-finance-cloud) |

### Who can act for whom

| Mechanism | What it describes | Evidence |
| --- | --- | --- |
| Open Policy Agent (OPA) | Separates the policy decision from enforcement. | `09-057`, [openpolicyagent.org](https://www.openpolicyagent.org/docs) |
| Cedar | An authorisation request identifies principal, action, resource and context. | `09-058`, [docs.cedarpolicy.com](https://docs.cedarpolicy.com/) |
| RFC 8693 | The `act` claim can record a chain of delegation. | `09-059`, [rfc-editor.org](https://www.rfc-editor.org/rfc/rfc8693.html) |
| Agent2Agent (A2A) | A JSON Agent Card exposes identity and skills. | `09-054`, [a2a-protocol.org](https://a2a-protocol.org/latest/specification/) |
| A2A task | Each task has an identifier and tracks state over its lifetime. | `09-311`, [a2a-protocol.org](https://a2a-protocol.org/latest/topics/key-concepts/) |
| Agent Payments Protocol (AP2) checkout mandate | References the particular items and purchase details. | `09-055`, [ap2-protocol.org](https://ap2-protocol.org/) |
| AP2 payment mandate | Authorises payment against a particular instrument. | `09-056`, [ap2-protocol.org](https://ap2-protocol.org/) |

### Designing tools and evaluating outcomes

| Question | Published guidance or contract | Evidence |
| --- | --- | --- |
| Which tools belong together? | Anthropic recommends focusing on high-impact workflows and grouping names by function. | `09-044`, `09-046`, [anthropic.com](https://www.anthropic.com/engineering/writing-tools-for-agents) |
| How does the caller recover? | Give an actionable error. | `09-045`, [anthropic.com](https://www.anthropic.com/engineering/writing-tools-for-agents) |
| What counts as an outcome? | Evaluate the final state of the environment at the end of the trial. | `09-255`, [anthropic.com](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents) |
| How are application programming interfaces (APIs) described? | OpenAPI 3.2.1, dated 10 September 2026, describes HTTP interfaces. | `09-052`, `09-053`, [spec.openapis.org](https://spec.openapis.org/oas/latest.html) |
| How are dependent calls described? | Arazzo 1.1.0, dated 17 May 2026, describes sequences and dependencies. | `09-050`, `09-051`, [spec.openapis.org](https://spec.openapis.org/arazzo/latest.html) |
| Where can a coding agent find instructions? | `AGENTS.md` provides guidance for coding agents. | `09-048`, [agents.md](https://agents.md) |
| How can documentation be exposed? | `llms.txt` proposes a Markdown convention. | `09-049`, [llmstxt.org](https://llmstxt.org) |

## What finance MCP servers expose

A documentation search, a sandbox payment and a live financial action have different consequences. ClearTax describes search and reading, Modern Treasury shows a sandbox payment order and Mercury identifies changes requiring approval. (`09-086`, [docs.cleartax.in](https://docs.cleartax.in/cleartax-docs/llms.txt)) (`09-267`, [docs.moderntreasury.com](https://docs.moderntreasury.com/platform/reference/mcp.md)) (`09-072`, [docs.mercury.com](https://docs.mercury.com/docs/what-is-mercury-mcp))

### Approval and business selection

| Server | Where control sits | Evidence |
| --- | --- | --- |
| Ramp | Connections last 30 days and apply per business. The user chooses full or read-only access. | `09-093`, `09-337`, [docs.ramp.com](https://docs.ramp.com/llms-guides/ramp-mcp.txt) |
| Ramp | OAuth connects the account. A read-only connection hides tools that make changes. | `09-094`, `09-095`, [docs.ramp.com](https://docs.ramp.com/llms-full.txt) |
| Ramp | Actions are attributed to the connecting user. | `09-265`, [support.ramp.com](https://support.ramp.com/ramp-mcp/) |
| Mercury | Payment, transfer and recipient requests and reimbursement approvals need approval in Mercury. | `09-072`, [docs.mercury.com](https://docs.mercury.com/docs/what-is-mercury-mcp) |
| Mercury | Other changes apply immediately. | `09-316`, [docs.mercury.com](https://docs.mercury.com/docs/connecting-mercury-mcp) |
| Tally community connector | Company selection defaults to the active company. | `09-289`, [dhananjay1405 repository](https://github.com/dhananjay1405/tally-mcp-server) |
| Stripe | Refund creation carries a human confirmation label. | `09-091`, [docs.stripe.com](https://docs.stripe.com/mcp) |
| Zoho Books | The guide recommends obtaining administrator approval. | `09-067`, [zoho.com](https://www.zoho.com/books/help/mcp/zoho-books-mcp.html) |
| Brex | The vendor recommends enabling confirmations. | `09-070`, [developer.brex.com](https://developer.brex.com/docs/mcp) |

### Server catalogue

<details><summary>Compare account access, credentials, tool examples and documented limits for the finance servers</summary>

| Server | Surface | Documented behaviour | Evidence |
| --- | --- | --- | --- |
| Xero Developer Remote MCP | Launch | The changelog records 15 October 2026 and 39 tools across invoicing, accounting, reporting and payments. | `09-260`, `09-261`, [developer.xero.com](https://developer.xero.com/changelog) |
| Xero remote | Consent | OAuth 2.0 with Proof Key for Code Exchange (PKCE). V1 tools do not elicit confirmation. | `09-262`, `09-263`, [developer.xero.com](https://developer.xero.com/faq/remote-mcp) |
| Xero local | Connection | OAuth2 custom connections support contact management, chart of accounts management and invoice creation. | `09-063`, `09-064`, [XeroAPI repository](https://github.com/XeroAPI/xero-mcp-server) |
| Xero local | Permissions | Granular V2 scopes from 29 April 2026. | `09-065`, [XeroAPI repository](https://github.com/XeroAPI/xero-mcp-server) |
| QuickBooks | Discovery | Tool discovery uses client credentials. | `09-312`, [developer.intuit.com](https://developer.intuit.com/llms-full.txt) |
| QuickBooks | Write | `qbo_sales_create_invoice` uses `sales.tools.invoice`. | `09-092`, [developer.intuit.com](https://developer.intuit.com/llms-full.txt) |
| Zoho Books | Actions | Create and send invoices, record expenses and reconcile bank activity. | `09-066`, [zoho.com](https://www.zoho.com/books/help/mcp/zoho-books-mcp.html) |
| Zoho Books | Claude agent | Uses MCP OAuth with on-demand authorisation by default. | `09-313`, `09-314`, [zoho.com](https://www.zoho.com/ca/books/help/ai-features/claude-agents.html) |
| Stripe | Refunds | OAuth or agent API keys. Refund creation is marked for human confirmation. | `09-090`, `09-091`, [docs.stripe.com](https://docs.stripe.com/mcp) |
| Ramp | Operations | Look up bills and vendors and handle approvals. | `09-264`, [support.ramp.com](https://support.ramp.com/ramp-mcp/) |
| Ramp | Connection | Full or read-only for 30 days per business. | `09-093`, `09-337`, [docs.ramp.com](https://docs.ramp.com/llms-guides/ramp-mcp.txt) |
| Brex | Operations | Employee capabilities bound the OAuth tools, which include `add_comment`. | `09-068`, `09-069`, [developer.brex.com](https://developer.brex.com/docs/mcp) |
| Brex | Registration | Automatic OAuth through Dynamic Client Registration or an API key. | `09-315`, [developer.brex.com](https://developer.brex.com/docs/mcp/) |
| Brex | Beta | The April 2026 beta includes card management writes such as `create_employee_card`. | `09-223`, `09-328`, [developer.brex.com](https://developer.brex.com/changelog) |
| Mercury | Account | OAuth connection with in-product approval for selected changes. | `09-071`, `09-072`, [docs.mercury.com](https://docs.mercury.com/docs/what-is-mercury-mcp) |
| Razorpay | Payment links | Remote dashboard OAuth supports live mode only. Local API keys support test and live modes. | `09-073`, `09-074`, [razorpay.com](https://razorpay.com/docs/mcp-server) |
| Razorpay | Announcement | The announcement carries a 29 April 2025 dateline and displays 30 June 2025 as the article date. | `09-220`, `09-221`, `09-222`, [razorpay.com](https://razorpay.com/newsroom/?p=4564) |
| Cashfree | Repository | `create-payment-link` uses the documented sandbox or production key setup. Parameter elicitation defaults off. | `09-075`, `09-076`, `09-077`, [cashfree repository](https://github.com/cashfree/cashfree-mcp) |
| Cashfree | Refund | `create-refund` initiates a refund. | `09-317`, [cashfree source](https://raw.githubusercontent.com/cashfree/cashfree-mcp/main/README.md) |
| Cashfree | Hosted client | OAuth connection. Disconnecting revokes the refresh token. | `09-329`, `09-330`, [cashfree.com](https://cashfree.com/docs/tools-ai/mcp-server) |
| Plaid Dashboard | Account | Diagnostics and analytics use client credentials and `mcp:dashboard`. Access tokens expire after 15 minutes. | `09-078`, `09-079`, `09-333`, [plaid.com](https://plaid.com/docs/resources/mcp) |
| Plaid development | Sandbox | Search documentation, run sandbox tests and simulate a webhook. | `09-290`, `09-334`, [plaid repository](https://github.com/plaid/ai-coding-toolkit/blob/main/sandbox/README.md) |
| NetSuite | Standard Tools SuiteApp | Record creation and updates through the representational state transfer (REST) interface follow user interface access controls. | `09-080`, `09-081`, [docs.oracle.com](https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/article_143403258.html) |
| NetSuite | Reports | The server can run reports. | `09-291`, [docs.oracle.com](https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/article_0902023508.html) |
| Sage Intacct | Queries | `listAvailableModels` discovers objects. `executeQuery` supports filtering and pagination. | `09-082`, `09-083`, `09-335`, [developer.sage.com](https://developer.sage.com/intacct/mcps/tools/1/intacct-mcp-server.md) |
| Sage Intacct | Query metadata | `readOnlyHint` is false and `destructiveHint` is true. | `09-336`, [developer.sage.com](https://developer.sage.com/intacct/mcps/tools/1/intacct-mcp-server.md) |
| Odoo | Connection | OAuth or an API key. | `09-084`, [odoo.com](https://odoo.com/documentation/20.0/applications/productivity/ai/mcp_server.html) |
| Odoo | Create Records | An optional preview menu is available. | `09-085`, [odoo.com](https://odoo.com/documentation/20.0/applications/productivity/ai/mcp_server/mcp_tools.html) |
| ERPNext community connector | Documents | `create_document` and `update_document` are available. The API key field is optional. | `09-088`, `09-089`, [rakeshgangwar repository](https://github.com/rakeshgangwar/erpnext-mcp-server) |
| Tally community connector | Books | Reads a ledger-account statement and can create a journal voucher. The active company is the default. | `09-087`, `09-288`, `09-289`, [dhananjay1405 repository](https://github.com/dhananjay1405/tally-mcp-server) |
| Tally community connector | Settings | `voucher-journal` has an optional voucher flag. A password setting covers the OAuth login screen. | `09-318`, `09-331`, `09-332`, [dhananjay1405 source](https://raw.githubusercontent.com/dhananjay1405/tally-mcp-server/main/README.md) |
| ClearTax | Documentation | Search and read documentation. | `09-086`, [docs.cleartax.in](https://docs.cleartax.in/cleartax-docs/llms.txt) |
| Modern Treasury | Sandbox | An API key and organisation ID accompany the payment order example. | `09-266`, `09-267`, [docs.moderntreasury.com](https://docs.moderntreasury.com/platform/reference/mcp.md) |

</details>

## Human review in accounting products

### Where a person intervenes

| Decision | Example | Evidence |
| --- | --- | --- |
| Set policy and approve | At Light, people set policy and a person approves each posting in the described workflow. | `09-178`, `09-179`, [light.inc](https://www.light.inc) |
| Release a journal | Truewind prepares journal entries for review. Its separate product explanation says the customer’s team retains final posting authority. | `09-185`, `09-186`, [truewind.ai](https://www.truewind.ai) |
| Resolve exceptions | Numeric automates balance sheet reconciliation and presents exceptions for review. | `09-180`, [numeric.io](https://www.numeric.io) |
| Handle low confidence | Zeni routes uncertain cases to an accountant. | `09-188`, [zeni.ai](https://www.zeni.ai) |
| Finish bank reconciliation | Xero leaves uncertain items to the user. | `09-194`, [blog.xero.com](https://blog.xero.com/product-updates/auto-bank-rec-updates/) |
| Review risk | Ramp automates routine, low-risk approvals and flags ambiguous or risky transactions. | `09-190`, [ramp.com](https://ramp.com/ai) |
| Decide on a rule | Microsoft Finance Agent lets the user accept, regenerate or remove proposed rules. | `09-202`, [learn.microsoft.com](https://learn.microsoft.com/copilot/finance/reconcile) |

### Workflow comparison

<details><summary>Compare the documented automation and human actions across accounting products</summary>

| Product | Step in the workflow | Evidence |
| --- | --- | --- |
| Digits | Continuous categorisation with accountant review. | `09-167`, `09-168`, [digits.com](https://digits.com) |
| Puzzle | Automatic categorisation followed by user review and approval of draft financial statements. | `09-171`, `09-172`, [puzzle.io](https://puzzle.io) |
| Rillet | Routes data for approval where needed before posting to the general ledger. | `09-175`, [rillet.com](https://www.rillet.com) |
| Campfire Ember | Matches transactions, processes bills, manages accruals in the background and identifies duplicates. | `09-176`, `09-177`, [campfire.ai](https://www.campfire.ai) |
| Light | People set policy and approve postings. | `09-178`, `09-179`, [light.inc](https://www.light.inc) |
| Numeric | Automates balance sheet reconciliation with exception review. | `09-180`, [numeric.io](https://www.numeric.io) |
| Basis | Prepares reconciliations and reporting. | `09-296`, [getbasis.ai](https://www.getbasis.ai/in-house-teams) |
| Basis | Guides review by role. | `09-181`, [getbasis.ai](https://www.getbasis.ai) |
| Pilot Essentials | Categorisation, reconciliation and monthly close. | `09-184`, [pilot.com](https://pilot.com/pricing) |
| Truewind | The customer’s team retains posting authority. | `09-186`, [truewind.ai](https://www.truewind.ai) |
| Zeni | Coding and reconciliation with escalation to an accountant. | `09-187`, `09-188`, [zeni.ai](https://www.zeni.ai) |
| Ramp | Routine spend approvals with risk escalation. | `09-190`, [ramp.com](https://ramp.com/ai) |
| Brex | Spend review and approval against policy. | `09-191`, [brex.com](https://www.brex.com/platform/intelligent-finance) |
| Intuit Assist | Helps with receipts, bills, estimates and invoices. | `09-294`, [quickbooks.intuit.com](https://quickbooks.intuit.com/r/product-update/whats-new-quickbooks-online-december-2024/) |
| Intuit Accounting Agent | Categorises, resolves anomalies, reconciles and flags items for approval. | `09-193`, [quickbooks.intuit.com](https://quickbooks.intuit.com/learn-support/en-us/quickbooks-online/intuit-platform/) |
| Xero Auto Bank Reconciliation | JAX powers the workflow. A user deals with uncertainty. | `09-194`, `09-338`, [blog.xero.com](https://blog.xero.com/product-updates/auto-bank-rec-updates/) |
| Zoho | Lists Ask Zia as live in Zoho Books and Zoho Billing. | `09-340`, [zoho.com](https://www.zoho.com/blog/general/zoho-finance-ai-features.html) |
| Zoho | Uses the Zia Agents name. | `09-198`, [zoho.com](https://www.zoho.com/zia/agents/) |
| Zoho Books CoCreate | Helps prepare quotes, sales orders and invoices. Take Control allows manual changes. | `09-196`, `09-197`, [zoho.com](https://www.zoho.com/uk/books/help/ai-features/ai-features.html) |
| Tally Docs by Ira | Processes invoices and bank statements. | `09-199`, [tallysolutions.com](https://tallysolutions.com/do-more-with-tallyprime/tally-ira/) |
| TallyPrime | Keeps review, verification and approval before posting under user control. | `09-200`, [tallysolutions.com](https://tallysolutions.com/ai-for-business/tallyprime-ai-invoice-processing/) |
| Sage Accounting Copilot | Drafts a tailored email and allows regeneration. | `09-292`, `09-293`, [communityhub.sage.com](https://communityhub.sage.com/za/sage-accounting/f/announcements/272414/try-it-now-in-sage-accounting-draft-email-feature-with-sage-copilot) |
| NetSuite Finance Analyst | Analyses close, variances, aging and reconciliation. | `09-201`, [docs.oracle.com](https://docs.oracle.com/en/cloud/saas/netsuite/ns-online-help/article_0331053010.html?source=%3Aow%3Ams%3Apt%3A%3A+%3Aow%3Ams%3Apt%3A%3A) |
| Microsoft Finance Agent in Excel | A user can accept, regenerate or remove proposed reconciliation rules. | `09-202`, `09-339`, [learn.microsoft.com](https://learn.microsoft.com/copilot/finance/reconcile) |
| Suvit / Vyapar TaxOne | Suvit is now Vyapar TaxOne. The product page requires registration for pricing access. | `09-203`, `09-204`, [suvit.io](https://www.suvit.io/pricing) |
| Vyapar TaxOne | Reconciles Goods and Services Tax (GST) data and identifies errors. | `09-205`, [suvit.io](https://www.suvit.io) |
| Vyapar | Scanning a bill produces a draft purchase for review. | `09-206`, [vyaparapp.in](https://vyaparapp.in/ocr-scanner-software) |
| Clear | The case history identifies whether Clear AI or a team member set the case state and gives a reason. | `09-208`, [docs.cleartax.in](https://docs.cleartax.in/product-help-and-support/clear-finance-cloud/release-notes-clear-finance-cloud) |

</details>

### What the reported figures measure

Puzzle counts transactions categorised automatically. Rillet counts transactions posted automatically. Brex reports coding at one customer. These percentages describe different steps in the workflow. (`09-171`, [puzzle.io](https://puzzle.io)) (`09-174`, [rillet.com](https://www.rillet.com)) (`09-192`, [brex.com](https://www.brex.com/platform/intelligent-finance))

| Vendor | Published measure | Evidence |
| --- | --- | --- |
| Digits | 400+ certified firms. | `09-169`, [digits.com](https://digits.com) |
| Puzzle | 85–90% of transactions categorised automatically. | `09-171`, [puzzle.io](https://puzzle.io) |
| Rillet | 99.7% of transactions posted automatically. | `09-174`, [rillet.com](https://www.rillet.com) |
| Basis | A customer example reports 85% less preparation time for tax returns. | `09-182`, [getbasis.ai](https://www.getbasis.ai) |
| Brex | SeatGeek example, 99.7% coded to the general ledger. | `09-192`, [brex.com](https://www.brex.com/platform/intelligent-finance) |
| Xero | More than 100 million transactions automatically reconciled. | `09-195`, [blog.xero.com](https://blog.xero.com/product-updates/auto-bank-rec-updates/) |
| ClearTax | Advertises AI reconciliation of 6,000 invoices per second. | `09-207`, [cleartax.in](https://cleartax.in/enterprise) |

### Displayed pricing and access

| Product | Offer shown | Evidence |
| --- | --- | --- |
| Digits business-owner page | Essentials $65/month and Core $100/month. | `09-295`, [digits.com](https://digits.com/pricing/businessowners/) |
| Digits for firms | Free trial on the firm’s own books. | `09-170`, [digits.com](https://digits.com/pricing) |
| Puzzle Starter | $30/month with 25 lifetime AI credits. | `09-173`, [puzzle.io](https://puzzle.io/pricing) |
| Pilot Essentials | $99/month for up to $100,000 in monthly expenses. | `09-183`, [pilot.com](https://pilot.com/pricing) |
| Zeni Starter | $494/month equivalent, billed annually. | `09-189`, [zeni.ai](https://www.zeni.ai/pricing) |

## Ledger architecture

### Which balances must agree

| System | Accounting or storage guarantee | Evidence |
| --- | --- | --- |
| Stripe Ledger | An immutable, auditable double-entry log. | `09-096`, `09-097`, [stripe.com](https://stripe.com/blog/ledger-stripe-system-for-tracking-and-validating-money-movement) |
| Stripe Ledger | Clearing checks whether the flow of funds completed correctly. | `09-099`, [stripe.com](https://stripe.com/blog/ledger-stripe-system-for-tracking-and-validating-money-movement) |
| Square Books | Immutable double entry. Each journal must sum to zero. | `09-100`, `09-101`, [developer.squareup.com](https://developer.squareup.com/blog/books-an-immutable-double-entry-accounting-database-service/) |
| Square Books | Maintains a balance per book and uses Google Cloud Spanner and Google Kubernetes Engine. | `09-102`, `09-103`, [developer.squareup.com](https://developer.squareup.com/blog/books-an-immutable-double-entry-accounting-database-service/) |
| Uber LedgerStore | Immutable storage with verifiable completeness. | `09-104`, [uber.com](https://www.uber.com/us/en/blog/how-ledgerstore-supports-trillions-of-indexes/) |
| Uber LedgerStore | Uber describes a separate background builder for LedgerStore’s eventually consistent indexes. | `09-259`, [uber.com](https://www.uber.com/us/en/blog/how-ledgerstore-supports-trillions-of-indexes/) |
| Airbnb payments | The architecture lists Ledger separately from Settlement & Reconciliation. | `09-105`, [airbnb.tech](https://airbnb.tech/payments/pay-as-a-local/) |
| Modern Treasury | Credits and debits must balance within each currency in a transaction. | `09-106`, [docs.moderntreasury.com](https://docs.moderntreasury.com/ledgers/docs/ledgers-guarantees) |
| Modern Treasury | All entries in the transaction succeed or fail together. | `09-112`, [docs.moderntreasury.com](https://docs.moderntreasury.com/ledgers/docs/ledgers-guarantees.md) |
| TigerBeetle | Total posted debits equal total posted credits. | `09-116`, [docs.tigerbeetle.com](https://docs.tigerbeetle.com/reference/account/) |
| Fragment | Uses double entry for embedded payments. | `09-118`, [fragment.dev](https://fragment.dev/llms.txt) |
| Medici | Requires a journal to sum to zero. | `09-124`, [flash-oss repository](https://github.com/flash-oss/medici) |
| Odoo 19 | `account.move` checks that debits and credits balance. | `09-131`, [odoo source](https://raw.githubusercontent.com/odoo/odoo/19.0/addons/account/models/account_move.py) |

### Pending, final and reversed entries

Modern Treasury allows changes while a transaction is pending and makes a completed transaction immutable. TigerBeetle treats the transfer itself as immutable and allows a pending transfer to resolve once. (`09-109`, `09-110`, [docs.moderntreasury.com](https://docs.moderntreasury.com/ledgers/docs/transaction-status-and-balances)) (`09-113`, `09-114`, [docs.tigerbeetle.com](https://docs.tigerbeetle.com/reference/transfer/))

| System | State or correction behaviour | Evidence |
| --- | --- | --- |
| Modern Treasury | The listed transaction states are `pending`, `posted` and `archived`. | `09-108`, [docs.moderntreasury.com](https://docs.moderntreasury.com/ledgers/docs/transaction-status-and-balances) |
| TigerBeetle | A transfer involves two accounts. A pending transfer can be resolved only once. | `09-113`, `09-114`, [docs.tigerbeetle.com](https://docs.tigerbeetle.com/reference/transfer/) |
| TigerBeetle | A pending transfer can post, be voided or time out. | `09-115`, [docs.tigerbeetle.com](https://docs.tigerbeetle.com/coding/two-phase-transfers/) |
| TigerBeetle | Events in one request succeed or fail independently unless linked explicitly with `flags.linked`. | `09-320`, [docs.tigerbeetle.com](https://docs.tigerbeetle.com/coding/linked-events/) |
| TigerBeetle | Direct transfers stay in one ledger. Foreign exchange can use atomically linked transfers that succeed or fail together. | `09-256`, [docs.tigerbeetle.com](https://docs.tigerbeetle.com/coding/data-modeling/) |
| Odoo | Secured entries are locked. | `09-322`, [odoo.com](https://www.odoo.com/documentation/19.0/applications/finance/accounting/reporting/data_inalterability.html) |
| Odoo 19 | `reversed_entry_id` links a reversal to the original move. | `09-132`, [odoo source](https://raw.githubusercontent.com/odoo/odoo/19.0/addons/account/models/account_move.py) |
| ERPNext | Cancellation produces a reversal. | `09-130`, [docs.frappe.io](https://docs.frappe.io/erpnext/immutable-ledger-in-erpnext) |
| Medici | Voiding marks the original and creates an opposite journal. | `09-123`, [flash-oss repository](https://github.com/flash-oss/medici) |

### Bitemporal data and backdated corrections

A bitemporal view distinguishes when a transaction took effect from when it entered the ledger. Formance distinguishes those times in history queries. Fragment’s reversal shows why the answers can differ. (`09-217`, [docs.formance.com](https://docs.formance.com/v3.2/modules/ledger/working-with/bi-temporality)) (`09-121`, `09-122`, [fragment.dev](https://fragment.dev/docs/reverse-ledger-entries.md))

| System | Time recorded | Evidence |
| --- | --- | --- |
| Formance | The effective transaction time can differ from insertion time. | `09-217`, [docs.formance.com](https://docs.formance.com/v3.2/modules/ledger/working-with/bi-temporality) |
| Modern Treasury | `effective_at` uses ISO 8601 to six decimal places. | `09-155`, [docs.moderntreasury.com](https://docs.moderntreasury.com/platform/reference/create-ledger-transaction.md) |
| Modern Treasury | If omitted, `effective_at` defaults to insertion time. | `09-302`, [docs.moderntreasury.com](https://docs.moderntreasury.com/platform/reference/create-ledger-transaction) |
| Fragment reversal | Keeps the original posted timestamp. | `09-121`, [fragment.dev](https://fragment.dev/docs/reverse-ledger-entries.md) |
| Fragment reversal | Receives a new creation timestamp. | `09-122`, [fragment.dev](https://fragment.dev/docs/reverse-ledger-entries.md) |

### Repeating a request safely

Idempotency means repeating the same operation has no further effect. The examples differ in how they identify a retry. (`09-251`, [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/schema.md)) (`09-319`, [docs.tigerbeetle.com](https://docs.tigerbeetle.com/coding/reliable-transaction-submission/)) (`09-323`, [pgr0ss source](https://raw.githubusercontent.com/pgr0ss/pgledger/main/README.md))

| System | How it recognises a retry | Evidence |
| --- | --- | --- |
| Modern Treasury | Supports deduplication for POST requests. | `09-107`, [docs.moderntreasury.com](https://docs.moderntreasury.com/ledgers/docs/ledgers-guarantees) |
| Modern Treasury | An `external_id` must be unique for transactions within the ledger. | `09-111`, [docs.moderntreasury.com](https://docs.moderntreasury.com/ledgers/docs/ledgers-guarantees.md) |
| TigerBeetle | The transfer ID is the deduplication key. | `09-319`, [docs.tigerbeetle.com](https://docs.tigerbeetle.com/coding/reliable-transaction-submission/) |
| Fragment | An idempotency key accompanies the transaction parameters. | `09-120`, [fragment.dev](https://fragment.dev/docs/post-ledger-entries.md) |
| Fragment | Reuse the key if the outcome is uncertain. | `09-321`, [fragment.dev](https://fragment.dev/docs/call-the-api.md) |
| pgledger | A retry with the same `idempotency_key` must carry the same arguments. | `09-323`, [pgr0ss source](https://raw.githubusercontent.com/pgr0ss/pgledger/main/README.md) |

### Posting engines and reporting dimensions

| Implementation | Documented choice | Evidence |
| --- | --- | --- |
| Formance | Models transactions in Numscript. | `09-117`, [formancehq repository](https://github.com/formancehq/ledger) |
| pgledger | PostgreSQL functions and views expose the ledger. Balance constraints are checked per request within a batch. | `09-125`, `09-126`, [pgr0ss repository](https://github.com/pgr0ss/pgledger) |
| pgledger | Each account has one currency. | `09-324`, [pgr0ss source](https://raw.githubusercontent.com/pgr0ss/pgledger/main/README.md) |
| Plutus | A double-entry engine for Rails. | `09-127`, [mbulat repository](https://github.com/mbulat/plutus) |
| ERPNext GL Entry | The general ledger (GL) entry includes `project`, `cost_center`, `finance_book` and `company`. | `09-128`, [frappe source](https://raw.githubusercontent.com/frappe/erpnext/develop/erpnext/accounts/doctype/gl_entry/gl_entry.json) |
| ERPNext GL Entry | Separate exchange rate fields cover transaction and reporting currencies. | `09-129`, [frappe source](https://raw.githubusercontent.com/frappe/erpnext/develop/erpnext/accounts/doctype/gl_entry/gl_entry.json) |
| Oracle Subledger Accounting | Transfer and posting can be deferred. | `09-133`, [docs.oracle.com](https://docs.oracle.com/en/cloud/saas/financials/26b/fausl/post-subledger-transactions-to-the-general-ledger.html) |
| Oracle Subledger Accounting | Entries can be summarised before import to the general ledger. | `09-134`, [docs.oracle.com](https://docs.oracle.com/en/cloud/saas/financials/26b/faiac/how-subledger-journal-entries-are-created-and-processed-in.html) |
| SAP Universal Journal | Finance and controlling share line items in the `ACDOCA` table. | `09-257`, `09-258`, [learning.sap.com](https://learning.sap.com/courses/outlining-cost-management-and-profitability-analysis/discussing-the-concept-of-the-universal-journal_f62cf151-5562-44f5-8ff6-df16fb232e94) |
| Medici | Caches balance snapshots with a default lifetime of 48 hours. | `09-325`, `09-326`, [flash-oss source](https://raw.githubusercontent.com/flash-oss/medici/master/README.md) |

### Scale and balance freshness

| Report | Workload | Published result | Evidence |
| --- | --- | --- | --- |
| Stripe Ledger | Events | Five billion daily. | `09-098`, [stripe.com](https://stripe.com/blog/ledger-stripe-system-for-tracking-and-validating-money-movement) |
| TigerBeetle | Large batches | 454,518 transactions per second, representing 909,162 transfers per second. | `09-216`, [tigerbeetle.com](https://tigerbeetle.com/blog/2026-09-17-performant-use-of-tigerbeetle/) |
| Fragment | Eventually consistent balances at 10,000 ledger entries per second | The 95th percentile delay was 10 seconds. | `09-119`, [fragment.dev](https://fragment.dev/blog/building-balances-high-throughput-writes.md) |

## Finance API precedents

### Rate limits by account and environment

| Provider | Scope | Published limit | Evidence |
| --- | --- | --- | --- |
| Xero | Minute and day | 60 calls per minute. Free plans allow 1,000 daily and higher plans allow 5,000. | `09-209`, [developer.xero.com](https://developer.xero.com/faq) |
| Xero | Simultaneous calls | 5 concurrent. | `09-210`, [developer.xero.com](https://developer.xero.com/faq/limits) |
| QuickBooks Online | Production | 500 per minute per realm ID. | `09-139`, [developer.intuit.com](https://developer.intuit.com/llms-full.txt) |
| Zoho Books | Organisation | Identify the organisation on requests. Limit of 100 per minute per organisation. | `09-143`, `09-144`, [zoho.com](https://www.zoho.com/books/api/v3/introduction/) |
| Zoho Books | Daily by plan | Free 1,000, Standard 2,000 and Professional 5,000. Premium, Elite and Ultimate allow 10,000 each. | `09-145`, `09-146`, [zoho.com](https://www.zoho.com/books/api/v3/webhooks/) |
| Zoho Books | Concurrent | Free 5, paid soft cap 10. | `09-268`, [zoho.com](https://www.zoho.com/books/api/v3/introduction) |
| Stripe | Global | Live 100 per second, sandbox 25 per second. | `09-147`, [docs.stripe.com](https://docs.stripe.com/rate-limits) |
| Modern Treasury | Default | Production 100 per second, sandbox 25 per second. | `09-152`, [docs.moderntreasury.com](https://docs.moderntreasury.com/platform/reference/rate-limits) |
| Modern Treasury | List operations | Production 20 per second, sandbox 5 per second. | `09-214`, [docs.moderntreasury.com](https://docs.moderntreasury.com/platform/reference/rate-limits.md) |
| Codat | Active connected companies | 1,000 × (1 + number of active connected companies) per day. 10 concurrent per active connected company. | `09-158`, [docs.codat.io](https://docs.codat.io/using-the-api/rate-limits) |
| Rutter | 10-second window | Paid 500, free, test and sandbox 100. | `09-163`, [docs.rutter.com](https://docs.rutter.com/rest/2024-08-31/rate-limiting) |
| Merge | Per linked account per minute | Launch 100, Professional 400, Enterprise 600. | `09-164`, [docs.merge.dev](https://docs.merge.dev/basics/rate-limits/) |

### Retry identity and retention

| Provider | Key or constraint | Evidence |
| --- | --- | --- |
| Xero | `Idempotency-Key` has a maximum length of 128 characters. | `09-137`, `09-138`, [XeroAPI source](https://raw.githubusercontent.com/XeroAPI/Xero-OpenAPI/master/xero_accounting.yaml) |
| QuickBooks Online | `DocNumber` is insufficient as a general idempotency key. | `09-141`, [developer.intuit.com](https://developer.intuit.com/llms-full.txt) |
| Stripe v1 | Keys can be removed once they are at least 24 hours old. | `09-148`, [docs.stripe.com](https://docs.stripe.com/api/idempotent_requests) |
| Modern Treasury | Repeating a request within 24 hours with the same credentials and key returns the original response. | `09-154`, [docs.moderntreasury.com](https://docs.moderntreasury.com/platform/reference/idempotent-requests.md) |
| Rutter | Creates accept `Idempotency-Key`. | `09-161`, [docs.rutter.com](https://docs.rutter.com/implementation-guides/making-idempotent-requests) |
| Merge | POST supports `Idempotency-Key`. The deduplication log covers 24 hours. | `09-269`, `09-270`, [docs.merge.dev](https://docs.merge.dev/merge-unified/writing-data/writes/idempotency) |

### Webhooks and recovery

| Provider | How changes reach a client | Evidence |
| --- | --- | --- |
| Xero | Invoice create and update events. | `09-211`, [XeroAPI source](https://raw.githubusercontent.com/XeroAPI/Xero-OpenAPI/master/xero-webhooks.yaml) |
| QuickBooks Online | Callbacks on entity changes. | `09-142`, [developer.intuit.com](https://developer.intuit.com/llms.txt) |
| Zoho Books | Workflows can trigger webhooks. | `09-213`, [zoho.com](https://www.zoho.com/books/help/settings/automation.html) |
| Stripe | Live retries run for up to three days. Delivery order is not guaranteed. | `09-150`, `09-151`, [docs.stripe.com](https://docs.stripe.com/webhooks) |
| Modern Treasury | Webhooks carry an `X-Signature` header. | `09-153`, [docs.moderntreasury.com](https://docs.moderntreasury.com/platform/docs/webhooks) |
| Codat | Events indicate reaching a limit or a limit reset. | `09-159`, [docs.codat.io](https://docs.codat.io/using-the-api/rate-limits) |
| Rutter | Retries use exponential backoff with jitter, which varies the wait between attempts. | `09-162`, [docs.rutter.com](https://docs.rutter.com/implementation-guides/webhooks) |
| Merge Accounting | Recommends combining webhooks with polling. | `09-165`, [docs.merge.dev](https://docs.merge.dev/accounting/overview/) |

### Versioning, operations and pagination

<details><summary>Compare published resource and version contracts</summary>

| Platform | Contract | Evidence |
| --- | --- | --- |
| Xero | Accounting schema 21.0.0 includes the invoices path. | `09-135`, `09-136`, [XeroAPI source](https://raw.githubusercontent.com/XeroAPI/Xero-OpenAPI/master/xero_accounting.yaml) |
| QuickBooks Online | The default minor version is 75. | `09-140`, [developer.intuit.com](https://developer.intuit.com/llms-full.txt) |
| Zoho Books | Invoices use v3. | `09-212`, [zoho.com](https://www.zoho.com/books/api/v3/invoices/) |
| Stripe | Create, update and retrieve a `PaymentIntent`. | `09-301`, [docs.stripe.com](https://docs.stripe.com/api/payment_intents) |
| Stripe | Monthly compatible releases and two major releases a year. | `09-149`, [docs.stripe.com](https://docs.stripe.com/api/versioning) |
| Modern Treasury | `after_cursor` and `per_page` control pagination. Default 25, maximum 100. | `09-156`, `09-157`, [docs.moderntreasury.com](https://docs.moderntreasury.com/platform/reference/pagination.md) |
| Codat | Connected accounting reads and writes. | `09-300`, [docs.codat.io](https://docs.codat.io/integrations/accounting/overview/) |
| Codat | At least three months’ notice of deprecation. | `09-215`, [docs.codat.io](https://docs.codat.io/using-the-api/change-policy/) |
| Rutter | Dated `X-Rutter-Version` values include `2024-08-31` and `2024-04-30`. | `09-160`, [docs.rutter.com](https://docs.rutter.com/reference/versioning) |
| Rutter | Create, patch and delete invoices. | `09-299`, [docs.rutter.com](https://docs.rutter.com/rest/2024-08-31/invoices) |
| Merge Accounting | Create invoices. | `09-166`, [docs.merge.dev](https://docs.merge.dev/accounting/overview/) |
| Merge Unified | API v1 with advance notice of breaking changes. | `09-297`, `09-298`, [docs.merge.dev](https://docs.merge.dev/merge-unified/hris/merge-api-basics/versioning) |

</details>

## Accounting controls, AI and personal data

### Indian books and returns

| Source | Control or interpretation | Evidence |
| --- | --- | --- |
| Companies (Accounts) Rules | The audit trail covers each transaction. The edit log records each change and its date. | `09-224`, `09-327`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/6f39d8f6-c407-4693-8538-514e96fbb814/content) |
| Companies (Accounts) Rules | The audit trail cannot be disabled. | `09-225`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/6f39d8f6-c407-4693-8538-514e96fbb814/content) |
| Institute of Chartered Accountants of India (ICAI) journal | The Rule 11(g) discussion reports two deferrals and mandatory application from 1 April 2023. | `09-226`, [cajournal.icai.org](https://cajournal.icai.org/article-details/audit-trail-practical-approach-for-effective-implementation-of-rule-11g-of-the-companies-audit-and-auditors-rules-2014) |
| ICAI journal | The implementation discussion covers personnel identity, time and date. | `09-227`, [cajournal.icai.org](https://cajournal.icai.org/article-details/audit-trail-practical-approach-for-effective-implementation-of-rule-11g-of-the-companies-audit-and-auditors-rules-2014) |
| GST portal | The GSTR-3B workflow selects the authorised signatory and uses a digital signature certificate (DSC) or electronic verification code (EVC). | `09-228`, [GST portal](https://tutorial.gst.gov.in/userguide/returns/Create_and_Submit_GSTR3B.htm) |

### Professional judgement

| Source | Scope | Evidence |
| --- | --- | --- |
| ICAI revised Code | Volumes I, II and III apply generally from 1 April 2026, except item xxxi. | `09-229`, [icai.org](https://www.icai.org/post/revised-code-of-ethics-13th-edition) |
| ICAI journal | The ethics discussion calls for oversight and accountability. | `09-230`, [cajournal.icai.org](https://cajournal.icai.org/article-details/ethics-in-the-age-of-intelligent-technology-indias-leadership-and-a-global-public-interest-imperative) |
| ICAI educational material | Discusses hallucination risks and prompt engineering. | `09-231`, [ai.icai.org](https://ai.icai.org/assets/upload/attachment/AICA_L1.pdf) |
| International Ethics Standards Board for Accountants (IESBA) | Technology revisions to independence standards cover audit and review periods beginning on or after 15 December 2024. | `09-232`, [ethicsboard.org](https://www.ethicsboard.org/publications/final-pronouncement-technology-related-revisions-code) |
| IESBA | Technology can affect judgement, introduce bias, obscure accountability and threaten independence. | `09-233`, [ethicsboard.org](https://www.ethicsboard.org/news-events/2026-06/iesba-snapshot-ethics-and-independence-approach-use-technology) |

### Digital Personal Data Protection Act and Rules

The DPDP schedule separates Consent Manager registration from the later duties of a Data Fiduciary. (`09-278`, [pib.gov.in](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2336151)) (`09-237`, [pib.gov.in](https://www.pib.gov.in/PressReleaseIframePage.aspx?Lang=1&PRID=2336151&Reg=3))

| Date | Provision | Evidence |
| --- | --- | --- |
| 13 November 2025 | Date of commencement instrument G.S.R. 843(E). | `09-234`, [MeitY](https://www.meity.gov.in/static/uploads/2025/11/c56ceae6c383460ca69577428d36828b.pdf) |
| 13 November 2026 | The one-year phase includes section 6(9) and section 27(1)(d). | `09-282`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/f332ce85-e020-4958-a095-e018f2ab312b/content) |
| 13 November 2026 | The Consent Manager registration framework took effect. | `09-278`, [pib.gov.in](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2336151) |
| 13 May 2027 | The eighteen-month phase includes sections 7–17. | `09-235`, `09-236`, [MeitY](https://www.meity.gov.in/static/uploads/2025/11/c56ceae6c383460ca69577428d36828b.pdf) |
| 13 May 2027 | The delayed Rules include 3, 5–16, 22 and 23. | `09-238`, [MeitY](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf?v=20261027115856) |
| 13 May 2027 | The published schedule includes fiduciary obligations and Board inquiry and penalty processes. | `09-237`, [pib.gov.in](https://www.pib.gov.in/PressReleaseIframePage.aspx?Lang=1&PRID=2336151&Reg=3) |

### Duties scheduled for 13 May 2027

| Provision | Scope | Evidence |
| --- | --- | --- |
| Section 4 | Processing rests on consent or certain legitimate uses. | `09-280`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/52f9ecbb-b927-4ba6-ae6f-ca2fac50d4df/content) |
| Section 8(1) | From 13 May 2027, §8(1) keeps the Data Fiduciary responsible for compliance for its own processing and processing on its behalf, regardless of contrary agreements or a Data Principal’s failure to perform duties. | `09-279`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/52f9ecbb-b927-4ba6-ae6f-ca2fac50d4df/content) |
| Section 8(2) | From 13 May 2027, §8(2) requires a valid contract for a fiduciary engaging a processor on its behalf in connection with offering goods or services to Data Principals. | `09-239`, [MeitY](https://www.meity.gov.in/static/uploads/2024/02/Digital-Personal-Data-Protection-Act-2023.pdf) |
| Section 8(5) | Take reasonable safeguards to prevent a personal data breach. | `09-240`, [MeitY](https://www.meity.gov.in/static/uploads/2024/02/Digital-Personal-Data-Protection-Act-2023.pdf) |
| Section 16 | Transfers can be subject to notified restrictions. | `09-241`, [MeitY](https://www.meity.gov.in/static/uploads/2024/02/Digital-Personal-Data-Protection-Act-2023.pdf) |
| Rule 6 | Use logs, monitoring and review to track personal data access. | `09-242`, [MeitY](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf) |
| Rule 7 | Notify affected individuals clearly and without delay. | `09-342`, [MeitY](https://www.meity.gov.in/static/uploads/2025/11/53450e6e5dc0bfa85ebd78686cadad39.pdf) |
| Rule 7 | Provide detailed breach information within 72 hours of awareness unless the Board allows longer. | `09-281`, [India Code](https://indiacode.gov.in/server/api/core/bitstreams/0bb99ad9-b9e6-44cc-9de2-642d4ff0ed01/content) |

### Model processing in India

| Provider | Published route or condition | Evidence |
| --- | --- | --- |
| OpenAI | India regional processing for `gpt-6-luna` uses Standard pay-as-you-go only. The India host is `in.api.openai.com`. | `09-243`, `09-244`, [developers.openai.com](https://developers.openai.com/api/docs/guides/data-residency) |
| Amazon Bedrock | The Claude India profile routes inference between `ap-south-1` and `ap-south-2` within India. | `09-245`, [aws.amazon.com](https://aws.amazon.com/blogs/machine-learning/amazon-bedrock-expands-claude-model-availability-to-india-cross-region-inference/) |
| Google Cloud | The residency matrix lists India `asia-south1`. | `09-246`, [docs.cloud.google.com](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/data-residency) |
| Google Cloud | For Gemini generative models, regional online processing outside the United States and European Union requires Single Zone Provisioned Throughput. | `09-306`, [docs.cloud.google.com](https://docs.cloud.google.com/gemini/platform/resources/data-residency) |

## Announced client and API changes for 2027

| Date | Announced change | Evidence |
| --- | --- | --- |
| 11 January 2027 | Stripe MCP will reject full-access secret keys and non-agent restricted API keys. | `09-271`, [docs.stripe.com](https://docs.stripe.com/mcp.md) |
| 14 January 2027 target | Xero targets HTTP 429 for the daily invoice email limit. | `09-303`, `09-304`, [developer.xero.com](https://developer.xero.com/changelog?rl_entry=f23bc9b7d710) |
| 21 January 2027 | Claude Code MCP skills turn on by default for Team and Enterprise. | `09-272`, [code.claude.com](https://code.claude.com/docs/en/mcp.md) |
| February 2027 | VS Code schedules removal of the Local harness. | `09-273`, [code.visualstudio.com](https://code.visualstudio.com/docs/copilot/customization/mcp-servers) |
| 4 March 2027 target | Xero asks clients to send `ACCREC` sales invoices and `ACCPAY` bills in separate requests. | `09-305`, [developer.xero.com](https://developer.xero.com/changelog/) |
| 1 April 2027 | Google schedules retirement of `text-embedding-004`, `text-embedding-005` and `text-multilingual-embedding-002`. | `09-274`, `09-275`, [docs.cloud.google.com](https://docs.cloud.google.com/vertex-ai/generative-ai/docs/learn/data-residency) |
| 1 May 2027 | Codat schedules a deprecation notice for affected versions after the 12-month maintenance period. | `09-276`, [docs.codat.io](https://docs.codat.io/updates/260330-product-lifecycle-changes/) |
| 13 September 2027 | Xero’s migration deadline for broad scopes. | `09-277`, [developer.xero.com](https://developer.xero.com/changelog) |

## Validation of this page

The counts cover the entire topic as of 26 December 2026. Each machine result compares a quotation with page text. The independent audit checked failures and a sample of other claims. Its results overlap the machine counts.

| Machine check | Claims |
| --- | ---: |
| Total ledger claims | 342 |
| Exact | 333 |
| Near | 1 |
| Machine-confirmed, exact or near | 334 |
| Fetch failed | 6 |
| Not found | 2 |

| Independent audit | Claims |
| --- | ---: |
| Audited | 33 |
| `confirmed` | 27 |
| `confirmed_alt_source` | 1 |
| `claim_overstated` | 4 |
| `wrong` | 0 |
| `outdated` | 1 |
| `quote_missing` | 0 |
| `unreachable` | 0 |

The page uses the audit’s narrower wording for all 4 overstated claims. The audit confirmed the Zoho Books daily plan limits using an alternative source. (`09-145`, [zoho.com](https://www.zoho.com/books/api/v3/webhooks/))

## Corrections applied

| What was wrong | Corrected statement | Evidence |
| --- | --- | --- |
| The client name was out of date after the rename. | Grok Build, formerly Cursor, lists MCP elicitation and the Apps extension as supported. | `09-040`, [cursor.com](https://cursor.com/docs/context/mcp) |

## Not verified, excluded

No IDs were excluded for a missing quotation or an unreachable source. The ledger contains no low-confidence entries. Unverified details in the notes are omitted.

## What this does not establish

- Client feature lists leave full revision conformance open. A confirmation label alone cannot establish enforcement across clients. (`09-037`, `09-038`, [code.claude.com](https://code.claude.com/docs/en/mcp)) (`09-091`, [docs.stripe.com](https://docs.stripe.com/mcp)) (`09-218`, [help.openai.com](https://help.openai.com/en/articles/12584461-connecting-custom-mcp-servers-in-chatgpt))
- Vendor automation percentages leave the accuracy of unattended postings and the cost of corrections unresolved. (`09-171`, [puzzle.io](https://puzzle.io)) (`09-174`, [rillet.com](https://www.rillet.com))
- Events, transfers and balance freshness measure different workloads. These figures cannot predict this platform’s posting throughput. (`09-098`, [stripe.com](https://stripe.com/blog/ledger-stripe-system-for-tracking-and-validating-money-movement)) (`09-216`, [tigerbeetle.com](https://tigerbeetle.com/blog/2026-09-17-performant-use-of-tigerbeetle/)) (`09-119`, [fragment.dev](https://fragment.dev/blog/building-balances-high-throughput-writes.md))
- The April 2023 deferral history rests on ICAI journal commentary. The register does not independently verify the final deferral instrument. (`09-226`, [cajournal.icai.org](https://cajournal.icai.org/article-details/audit-trail-practical-approach-for-effective-implementation-of-rule-11g-of-the-companies-audit-and-auditors-rules-2014))
- The listed model routes do not establish where every log, backup or support copy resides. (`09-243`, [developers.openai.com](https://developers.openai.com/api/docs/guides/data-residency)) (`09-245`, [aws.amazon.com](https://aws.amazon.com/blogs/machine-learning/amazon-bedrock-expands-claude-model-availability-to-india-cross-region-inference/)) (`09-306`, [docs.cloud.google.com](https://docs.cloud.google.com/gemini/platform/resources/data-residency))
