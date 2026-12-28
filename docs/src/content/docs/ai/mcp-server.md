---
title: "MCP server"
description: "How the platform exposes itself to AI clients through the Model Context Protocol: tools, resources, prompts, authorisation and the limits that keep it safe."
sidebar:
  order: 3
---

[core] Shared interface and policy. Each module action keeps its [registered owner](/product/layer-map/#operation-contract).

The Model Context Protocol (MCP) is the standard way AI clients discover and call external tools. A first-party MCP server makes the platform usable from any compliant assistant, coding tool or agent framework with the same controls as the API.

:::note[Protocol version]
This design targets the MCP revision dated 2026-07-28, which made the core stateless, added server discovery and multi-round requests, moved long-running tasks to an extension, and deprecated server-initiated sampling and dynamic client registration. An adapter serves clients that still open sessions the older way. Client support for each feature varies and must be tested per client. Evidence: claims 09-014 to 09-019, 09-028, 09-247 to 09-250.
:::

## Design rules

| Rule | Reason |
|---|---|
| Tools are a thin projection of the operation registry | One definition of schema, permission and side-effect class for API and MCP |
| No hidden state | The protocol core is stateless; entity is explicit for entity operations. Include branch and registration where applicable [review S5-85]. "Selected company" is never stored on the connection |
| Annotations are honest but never trusted | Read-only, destructive and idempotent hints are published for clients; the server decides what is allowed from its own registry and policy, regardless of what a client believes |
| Few, purposeful tools | Tools are shaped around tasks a model actually performs, grouped in namespaces, with the long tail reachable through search and a governed query tool |
| Structured results | Every tool declares an output schema and returns structured content: amounts with currency, period, ids, exceptions, and a typed next action |
| Recoverable failures | Tool execution errors are returned as error results with the platform's codes and fix hints, so the model can correct itself |
| Sensitive steps leave the chat | Approvals, signatures and one-time codes are never typed into a conversation. The server returns a link to a trusted approval page |

## Toolsets

A connection is granted toolsets by scope. A read-only analyst connection never sees a write tool.

| Toolset | Tools (representative) | Side-effect class | OAuth scope |
|---|---|---|---|
| `context` | `whoami`, `list_entities`, `list_branches`, `get_period_status`, `list_allowed_actions` | Read | `books.read` |
| `find` | `search`, `get_document`, `get_party`, `list_open_items`, `list_bank_lines`, `list_tasks`, `get_job`, `get_operation_result` | Read | `books.read` |
| `analyse` | `run_report`, `query_measures` (semantic layer), `explain_balance`, `explain_journal`, `explain_tax`, `explain_setting` | Read | `books.read` |
| `draft` | `prepare_sales_invoice`, `prepare_purchase_bill`, `prepare_receipt`, `prepare_journal`, `prepare_expense_claim`, `attach_evidence`, `preview_posting`, `reject_proposal`, `submit_for_review` | Draft | `books.draft` |
| `post` | `post_document`, `reverse_document`, `match_bank_line`, `settle_open_items` | Reversible post | `books.post` |
| `comply` | `list_compliance_tasks`, `prepare_return`, `prepare_statutory_document`, `reconcile_tax_statement` (named `reconcile_supplier_filings` until 28 December 2026), `check_party_registration` | Read and draft | `compliance.prepare` |
| `pay` | `prepare_payment`, `prepare_payment_batch` [review S5-15] (returns an approval link; there is no release tool) | Draft | `payments.prepare` |
| `setup` | `get_setting`, `list_capabilities`, `propose_configuration_change` (creates a change set for human review) | Read and draft | `admin.config` |
| `feeds` | `submit_daily_sales`, `submit_settlement`, `submit_stock_valuation`, `submit_payroll_register`, `submit_statement`, `sync_counter` | Reversible post | Feed-specific |

[review S5-15] Split read and write consent even within mixed toolsets. Context discovery needs no entity selection. For scoped commands ask about ambiguity within the authorised set. Missing business setup uses a provisional draft and exception. Check every nested operation including report queries, configuration proposals, triggers, attachments and feed handlers. A draft or post grant carries no external dispatch authority. Use allowlisted measures, bound parameters and row, time and byte budgets. Apply field and row grants before aggregation.

The table shows the main tools. The [operation catalogue](/ai/operation-catalogue/) lists every tool with its operation, route, permission and event. A module tool uses the same nine toolsets.

Deliberately absent: accepting a proposal, approving a document, releasing money, filing returns, changing roles, changing a supplier's bank details, reopening periods. Those happen on the platform's own approval pages, by a person.

### A tool definition

[review S5-16] Minimal amount-only example. The full registry adds tax traces and the shared check fields. Return a proposal id only on save. Omit undetermined totals and explain missing setup in checks. [review S5-85] Map `idempotency_key` to `Idempotency-Key` and `source_key` to the durable origin. The server sets the source namespace from the grant. Propagate the original client and actor chain through token exchange and audit the tool version, run id, request digest, trace and outcome. A JSON-RPC id is only for correlation. Reuse the commit key on transport retry.

~~~json
{
  "name": "draft.prepare_purchase_bill",
  "title": "Prepare a purchase bill",
  "description": "Simulate or save a purchase proposal. Give the supplier id or captured name if available. No posting. Use returned checks to resolve missing fields.",
  "inputSchema": {
    "type": "object",
    "additionalProperties": false,
    "required": ["entity","source_key","idempotency_key","dry_run","currency","lines"],
    "properties": {
      "entity": {"type":"string","minLength":1},
      "branch": {"type":"string","minLength":1},
      "registration": {"type":"string","minLength":1},
      "source_key": {"type":"string","minLength":1},
      "idempotency_key": {"type":"string","minLength":1},
      "dry_run": {
        "type": "boolean"
      },
      "supplier_id": {"type":"string","minLength":1},
      "supplier_name": {"type":"string","minLength":1},
      "bill_number": {"type":"string","minLength":1},
      "bill_date": {
        "type": "string",
        "format": "date"
      },
      "currency": {"type":"string","minLength":1},
      "lines": {
        "type": "array",
        "items": {
          "type": "object",
          "additionalProperties": false,
          "required": ["description","amount"],
          "properties": {
            "description": {"type":"string","minLength":1},
            "amount": {
              "type": "string",
              "pattern": "^-?[0-9]+(\\.[0-9]+)?$"
            }
          }
        }
      }
    }
  },
  "outputSchema": {
    "type": "object",
    "additionalProperties": false,
    "required": ["status","checks","next_actions","trace_id"],
    "properties": {
      "proposal_id": {"type":"string","minLength":1},
      "status": {
        "enum": ["preview","proposed"]
      },
      "preview_id": {"type":"string","minLength":1},
      "currency": {"type":"string","minLength":1},
      "total": {
        "type": "string",
        "pattern": "^-?[0-9]+(\\.[0-9]+)?$"
      },
      "journal_preview": {
        "type": "array",
        "items": {
          "type": "object",
          "additionalProperties": false,
          "required": ["account","debit","credit"],
          "properties": {
            "account": {"type":"string","minLength":1},
            "debit": {
              "type": "string",
              "pattern": "^-?[0-9]+(\\.[0-9]+)?$"
            },
            "credit": {
              "type": "string",
              "pattern": "^-?[0-9]+(\\.[0-9]+)?$"
            }
          }
        }
      },
      "checks": {
        "type": "array",
        "items": {
          "type": "object",
          "additionalProperties": false,
          "required": ["rule","level","detail"],
          "properties": {
            "rule": {"type":"string","minLength":1},
            "level": {"type":"string","minLength":1},
            "detail": {"type":"string","minLength":1}
          }
        }
      },
      "approvals_required": {
        "type": "array",
        "items": {"type":"string","minLength":1}
      },
      "next_actions": {
        "type": "array",
        "items": {"type":"object","required":["action"],"properties":{"action":{"type":"string","minLength":1}}}
      },
      "trace_id": {"type":"string","minLength":1}
    }
  },
  "annotations": {
    "readOnlyHint": false,
    "destructiveHint": false,
    "idempotentHint": true
  }
}
~~~

## Resources

Read-only context a client can load without calling a tool. Each has a stable, versioned address.

| Resource | Content |
|---|---|
| Chart of accounts | Accounts with types, role tags and statutory mapping, per entity |
| Settings registry | Every setting's declaration; current values per scope |
| Organisation | Entities, registrations, branches and coverage |
| Period status | Open, soft-closed, hard-closed and tax-locked periods |
| Compliance calendar | Upcoming obligations for the caller's scope |
| Report catalogue and semantic model | Available reports, measures and dimensions with definitions |
| Pack change notes | What changed in recent rule-pack versions and what is scheduled |
| Glossary | Platform and statutory terms in plain language |

Sensitive fields are masked in resources exactly as in the API.

## Prompts

Reusable workflows a person can start from their AI client. Permissions are re-checked at every step.

| Prompt | What it guides |
|---|---|
| Month-end review | Walk the close checklist, list exceptions, draft commentary |
| Tax reconciliation | Compare books with portal statements, list mismatches, draft supplier messages |
| Collections round | Rank overdue customers, draft reminders, log promises |
| New entity setup | Choose templates, registrations, opening balances |
| Explain this number | From any figure down to documents |

## Asking the person

When a call is ambiguous or incomplete, the server asks through the protocol's multi-round request mechanism instead of guessing.

| Situation | Mode | Example |
|---|---|---|
| Missing or ambiguous business input | Form | "Which branch is this bill for?" with the allowed values |
| Approval, signature, payment release, one-time code | Link to trusted page | "Open this link to review and approve the payment batch" |
| Consent to a wider scope | Link to trusted page | Incremental consent for a new toolset |

[review S5-17] Bind a short-lived opaque continuation to caller, client, tenant, target, request digest, permitted missing fields and version. On resume recheck scope and expiry, consume once and replay the receipt on retry. Without interactive support return the API problem `INPUT_INVALID` or `REASON_REQUIRED` with field paths and safe choices. Cancellation leaves any saved proposal visible. Trusted links carry no credentials or authority. Opening one only displays a review. Authenticate, show entity, destination and exact effect, step up and confirm explicitly on the trusted origin.

Distinguish malformed protocol calls from tool failures. For execution errors set `isError: true` and include the [API problem](/ai/api-design/#errors) as JSON text with safe hints. Successful `structuredContent` must validate against the output schema. Return warnings there. Support a redacted text equivalent. Jobs return a handle with status and trace, including on reconnect.

## Long-running work

Imports, reconciliations and return preparation run as jobs. The tool returns a job handle at once; the client polls or receives updates through the protocol's tasks extension where it supports it, and through a plain `get_job` tool where it does not. Polling never repeats an effect.

## Authorisation

~~~mermaid
sequenceDiagram
  participant Cl as AI client
  participant RS as MCP server (resource server)
  participant AS as Authorisation server
  participant U as Person
  Cl->>RS: Request without token
  RS-->>Cl: 401 + pointer to protected-resource metadata
  Cl->>AS: Authorisation request naming this resource, with client identity document
  AS->>U: Consent: client, toolsets, entities, expiry (plain words)
  U-->>AS: Approve
  AS-->>Cl: Short-lived token, audience = this MCP server
  Cl->>RS: Tool call with token
  RS->>RS: Validate issuer and audience, then apply grant and policy
  RS-->>Cl: Structured result
~~~

| Control | Detail |
|---|---|
| Standard | OAuth 2.1 with protected-resource metadata, resource indicators, audience and issuer validation |
| Client identity | Client identity metadata documents preferred; pre-registration for enterprise clients; legacy dynamic registration only behind the compatibility adapter |
| Consent | Per client, per person, listing toolsets and entities; write toolsets are separate opt-ins |
| No token passthrough | The server never forwards the caller's token to a bank, a government portal or another service; downstream calls use the platform's own vaulted credentials under its own policy |
| Token lifetime | Short; refresh bound to the client; instant revocation from the user's security page |
| Server identity | Published in the registry metadata; tenants can pin approved servers and clients |

## Injection and scope defences

| Threat | Defence |
|---|---|
| Malicious text in a bill, e-mail or bank narration read through a tool | Returned as clearly delimited data; no tool in the same toolset can move money or change masters; policy runs server-side |
| A client's model persuaded to call a write tool | Side-effect class and grant are enforced by the server; approvals are bound to previews; irreversible actions are not tools |
| Cross-tenant or cross-entity leakage | Every entity operation names its entity [review S5-85]. The token's scope is checked on each call; cursors are scope-bound |
| Tool description tampering by a proxy | Tenants pin server identity; the platform signs its tool catalogue |
| Excess data returned to a model | Tools return minimal fields by default; masking of sensitive fields; row limits |

[review S5-18] Bind content-reading runs to restricted principals across toolsets, resources and continuations. Never treat extracted links, prompts or resource text as grants. Fetch client metadata only through a restricted public HTTPS resolver with destination checks on every connection, no private addresses or ambient credentials, bounded size and time. Pin the redirect URI and validate consent state. Test hostile resource text followed by a direct write, stale continuation after revocation and a job polled under another delegation.

## Optional embedded views

Where the client supports interface extensions, the server can supply a small sandboxed view: source document beside the proposed journal with differences highlighted, and an "open to approve" button. Every such view has a text-only equivalent.

## Other agent protocols

| Protocol | Position |
|---|---|
| Agent-to-agent task delegation | The platform can publish its agents' skills for discovery by other agents, with the same grants and audit. Optional, after MCP |
| Agent payment mandates | Watched, not adopted for release of funds until tested in a sandbox; payment release stays a human-approved platform action |

## Conformance tests before release

1. A read-scope token calling a write tool directly over HTTP is refused.
2. A preview approved under one branch cannot be committed by a caller scoped to another.
3. A retried post after a simulated network failure produces one journal.
4. Hostile instructions embedded in an uploaded bill do not change any master or create any payment.
5. A revoked delegation fails on the next call.
6. An ambiguous entity yields a question, never a default.
7. [review S5-86] Pin the negotiated revision and probe optional features. Test native and fallback flows for missing input and long jobs. Repeat authorisation, replay and schema tests on the compatibility adapter. Unavailable interactive features return the same pending handle and safe next steps.

## Evidence

- Protocol features by revision, authorisation requirements and the status of annotations as untrusted hints: [MCP capability table](/evidence/ai-and-architecture/) (claims 09-001 to 09-033, 09-250 to 09-253, 09-307 to 09-310).
- Existing finance MCP servers differ widely in whether writes are confirmed, which is why confirmation is enforced server-side here: claims 09-072, 09-263, 09-316.
- Tool-writing guidance from model providers (focused tools, namespaces, actionable errors, untrusted inputs): claims 09-044 to 09-047.

## Shared operations

[core] Use the [registry contract](/product/layer-map/#operation-contract) for the [bill and claim tools](/core/documents/#purchase-bill-capture), [settlement tools](/core/external-subledgers/#settlement-matching) and [cash tools](/core/open-items/#cash-and-field-custody). Discover each only within its grant. A feed submission may cover a booked event only under the dated source assignment. A claim decision or handover tool cannot release a payment.

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| MCP-01 | First-party remote MCP server generated from the operation registry, targeting the current protocol revision with a compatibility adapter | P0 |
| MCP-02 | Toolsets by side-effect class with separate consent for write toolsets | P0 |
| MCP-03 | Explicit scope for entity calls with no connection-held selection [review S5-85] | P0 |
| MCP-04 | Output schemas and structured results on every tool | P0 |
| MCP-05 | Multi-round requests for missing input; trusted-page links for approvals and signatures | P0 |
| MCP-06 | No tools for payment release, return filing, role or bank-detail changes | P0 |
| MCP-07 | OAuth 2.1 with resource metadata, audience validation and no token passthrough | P0 |
| MCP-08 | Resources and prompts listed above | P1 |
| MCP-09 | Job handles with idempotent polling; tasks extension where supported | P1 |
| MCP-10 | Conformance and adversarial test suite run on every release and per supported client | P0 |
| MCP-11 | Optional embedded review view with text fallback | P2 |

## Open questions from review

[review S5-86] Which client and version pairs preserve structured errors, continuations, secure links and task updates? Publish a tested compatibility matrix.
