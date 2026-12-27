---
title: "API design"
description: "The REST contract: resources and actions, preview and commit, idempotency, versioning, events, limits and how it is published for developers and agents."
sidebar:
  order: 2
---

The API is the product. The web and mobile apps, the MCP server and every built-in agent call the same operations a customer's developer can call. This page fixes the conventions; the resource list follows the domain pages.

## Shape

| Convention | Rule |
|---|---|
| Style | JSON over HTTPS; resources for things, action sub-resources for state changes |
| Contract | Published as an OpenAPI description generated from the [operation registry](/ai/principles/#1-one-operation-surface); multi-step flows published as Arazzo workflows |
| Scope in every call | Tenant from the token; legal entity always explicit; branch and tax registration explicit wherever they could be ambiguous. Nothing about "current company" is held in a session |
| Identifiers | Opaque, prefixed by type (`inv_`, `pb_`, `jr_`); external systems attach their own `source_key` |
| Time | `business_date` (date) and `recorded_at` (timestamp) are distinct on every posted object; reads accept `as_known_on` |
| Money | Decimal strings with currency; never floating point |
| Expansion | `expand` to embed related objects; `fields` to trim |

### Resources and actions

~~~text
POST   /v1/entities/{entity}/purchase-bills                 create draft or proposal
GET    /v1/entities/{entity}/purchase-bills/{id}
PATCH  /v1/entities/{entity}/purchase-bills/{id}            edit draft (If-Match required)
POST   /v1/entities/{entity}/purchase-bills/{id}:preview    what posting would do
POST   /v1/entities/{entity}/purchase-bills/{id}:submit
POST   /v1/entities/{entity}/purchase-bills/{id}:approve
POST   /v1/entities/{entity}/purchase-bills/{id}:post
POST   /v1/entities/{entity}/purchase-bills/{id}:cancel
GET    /v1/entities/{entity}/purchase-bills/{id}/journals
GET    /v1/entities/{entity}/purchase-bills/{id}/explain
GET    /v1/entities/{entity}/purchase-bills/{id}/allowed-actions
~~~

`allowed-actions` returns what the caller may do to this object now, given its state, freeze level and the caller's grants. Interfaces render buttons from it; agents plan from it.

## Preview, then commit

~~~mermaid
sequenceDiagram
  participant C as Caller (person's app or agent)
  participant P as Platform
  C->>P: POST …:preview
  P-->>C: preview_id, journal, tax traces, validations,<br/>approvals needed, expires_at, bound versions
  Note over C: person or policy reviews the exact effect
  C->>P: POST …:post {preview_id}  + Idempotency-Key
  alt nothing material changed
    P-->>C: 200 posted, journal ids
  else rates, period, party, policy or the document changed
    P-->>C: 409 STALE_PREVIEW with the differences
  end
~~~

A preview runs the same validator and posting engine as a commit and has no side effects: no numbers allocated, no webhooks, no outbound calls. An approval is bound to a preview; if anything material changes, the approval is void and a fresh one is needed.

## Idempotency

| Rule | Detail |
|---|---|
| Header | `Idempotency-Key` on every state-changing call; required for agents and integrations |
| Binding | The key is bound to tenant, entity, operation and a digest of the request body |
| Repeat with same body | Returns the original result, whatever its outcome |
| Repeat with different body | Refused as a conflict |
| Retention | Keys are remembered for a stated window; **business uniqueness** of source system plus source key is enforced forever, independent of that window. A repeat of supplier plus bill number plus year is checked, also independent of the window, at level ask for a reason; the entity may raise it. An override is recorded and shown on the exception list [decision SWEEP-PLT-3] |
| Unknown outcome | After a timeout the caller retries with the same key or looks the result up by key; it never issues a new key for the same intent |

## Concurrency

Edits require `If-Match` with the object's version. A stale version is refused with the current state attached. Posting takes locks in a stable order on the command key and affected balances, re-checks period, permission and approval under the lock, writes journal, balances, audit and outbox rows in one commit, and publishes events only after commit.

## Errors

Errors follow the problem-details format with platform extensions:

| Field | Purpose |
|---|---|
| `type`, `title`, `status`, `detail` | Standard problem details |
| `code` | Stable machine code such as `STALE_PREVIEW`, `DUPLICATE_SOURCE_KEY`, `APPROVAL_REQUIRED`, `SCOPE_DENIED`, `OUTCOME_UNKNOWN` |
| `field`, `rule` | What failed and which rule or setting caused it |
| `fix_hints` | Allowed remediations as actions the caller can take next |
| `retryable`, `retry_after` | Whether and when to retry |
| `trace_id` | For support |

A date in a closed or locked period is not an error. An actor with the right to post there posts on the date; otherwise the entry posts in the first open period, linked to the intended date, and the response carries a note. [decision SWEEP-PLT-2]

Responses never reveal data outside the caller's scope, including in error text.

## Lists, search and bulk

| Need | Convention |
|---|---|
| Pagination | Opaque cursors; stable ordering; page size bounded |
| Filtering | Declared filter fields per resource; `updated_since` for incremental sync |
| Search | One endpoint across documents and parties, scope-filtered |
| Bulk write | Asynchronous **jobs**: submit up to many thousand rows; receive a job id; poll or subscribe; per-row results; resumable after interruption; safe to resubmit with the same job key |
| Bulk read | Export jobs to files for large extracts |
| Long operations | Any call that may exceed a few seconds returns a job handle; polling a job never repeats its effect |

## Events and webhooks

| Property | Detail |
|---|---|
| Catalogue | Every state change emits an event: `document.posted`, `bank_line.unmatched`, `approval.requested`, `period.locked`, `pack.version.activated`, `return.due_soon` |
| Delivery | At least once, signed, with a unique event id; order is not guaranteed, so each event carries the object's version |
| Retry | Backoff over a stated window; a dead-letter view; a replay endpoint by time range or object |
| Reconciliation | An `events` list endpoint lets a consumer fetch anything it missed |
| Filters | Subscribe by event type, entity, branch |

## Rate limits and fairness

Limits are per tenant and per principal, published, and reported on every response (remaining, reset). Batch work belongs in jobs, which have their own generous quotas, so that a month-end import cannot be cut off mid-run. A tenant can see its own consumption and which agent or integration is using it.

## Versioning and change

| Policy | Detail |
|---|---|
| Version pinning | Dated API versions selected by header; a tenant's integrations stay on their version until moved |
| Compatible change | Additive changes ship continuously; clients must ignore unknown fields |
| Breaking change | New dated version; old version supported for a published minimum period with advance notice, deprecation headers and a migration guide with fixtures |
| Statutory change | Reaches clients as pack versions, not API versions, wherever the document shape is unchanged |

## Authentication and authorisation

| Caller | Mechanism |
|---|---|
| People in first-party apps | OAuth 2.1 authorisation-code flow with proof key; second factor at sign-in and step-up on sensitive actions |
| Third-party apps and personal assistants | OAuth 2.1 with consent listing scopes and entities; short-lived access tokens |
| Server integrations | A service principal with client credentials or workload identity; scoped to declared event types |
| Agents acting for a person | Token exchange producing a token that names both the person and the acting agent; the platform evaluates the intersection of their grants |
| Practice members | Their practice identity plus the client's practice-access grant |

Scopes are coarse (`books.read`, `books.draft`, `books.post`, `compliance.prepare`, `payments.prepare`, `admin.config`); fine-grained control comes from [grants](/multi-entity/access-and-approvals/).

## Developer experience

| Item | Detail |
|---|---|
| Sandbox | A free test tenant with sample data and **simulators** for government and bank systems, so e-invoice registration, return upload and payment release can be exercised without touching the real ones |
| Golden fixtures | Sample requests and the journals they must produce, per document type and pack version |
| SDKs and CLI | Generated from the contract |
| Machine-readable docs | The contract, workflows, event catalogue and error codes are published in forms agents can fetch and read, alongside human guides |
| Change log | Dated, with pack releases and API releases separated |
| Status and limits | Public status page; per-tenant usage endpoint |

## Evidence

- Idempotency keys, cursor pagination, signed webhooks with unordered delivery and published deprecation windows are the common practice across the accounting and payments APIs studied; several incumbent APIs for Indian SMEs publish daily and per-minute caps that interrupt batch work. See [API policy comparison](/evidence/ai-and-architecture/) (claims 09-135 to 09-166) and pain point 07-032.
- OpenAPI and Arazzo as the contract and workflow formats: claims 09-050 to 09-053.
- Token exchange with an actor chain for delegated agents: claim 09-059.

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| API-01 | Resource and action API generated from the operation registry, with entity explicit in every call | P0 |
| API-02 | Preview and commit with version-bound `preview_id` and `STALE_PREVIEW` | P0 |
| API-03 | Idempotency keys bound to request digest, plus permanent business uniqueness | P0 |
| API-04 | Problem-details errors with stable codes and fix hints | P0 |
| API-05 | `allowed-actions` and `explain` on every document | P0 |
| API-06 | Asynchronous jobs for bulk and long operations, resumable and idempotent | P0 |
| API-07 | Signed, replayable event delivery with an events list endpoint | P0 |
| API-08 | Dated API versions with published support window | P1 |
| API-09 | OAuth 2.1 for all callers; token exchange for agent delegation | P0 |
| API-10 | Sandbox tenant with government and bank simulators | P1 |
| API-11 | Published limits with per-tenant usage visibility | P1 |
