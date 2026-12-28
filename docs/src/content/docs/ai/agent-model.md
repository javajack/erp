---
title: "Agent model"
description: "Identity, delegation, autonomy levels, policy, evidence and supervision for agents that work on the books."
sidebar:
  order: 4
---

[core] Shared interface and policy. Each module action keeps its [registered owner](/product/layer-map/#operation-contract).

## Kinds of agent

| Kind | Run by | Connects through | Example |
|---|---|---|---|
| Built-in | The platform | Internal operation calls | Bill capture, bank reconciliation, collections |
| Tenant's own | The customer or their partner | MCP or REST with an agent credential | A custom agent that books marketplace settlements |
| Personal assistant | An individual user's AI client | MCP with the user's delegated consent | The owner asking an assistant for last week's sales and to draft an invoice |
| Practice agent | An accounting practice | MCP or REST over a practice-access link | A CA firm's agent preparing returns for 200 clients |

All four are the same thing to the platform: a **principal** with grants.

## Identity and delegation

~~~mermaid
sequenceDiagram
  participant U as Person (delegator)
  participant A as Agent
  participant AS as Authorisation server
  participant P as Platform
  U->>AS: Consent: this agent may act for me with these scopes, on these entities, until this date
  AS-->>A: Short-lived token (agent id, on-behalf-of, scopes, entity scope, limits)
  A->>P: Call operation with token
  P->>P: Check agent grant ∩ delegator's grant ∩ policy
  P-->>A: Result, or structured refusal
  P->>P: Audit: agent, on-behalf-of, operation, inputs hash, outcome, trace id
~~~

| Rule | Detail |
|---|---|
| Intersection | An agent can do only what both its own grant and its delegator's grant allow |
| No escalation by delegation | A person cannot delegate more than they hold |
| Standing versus session | Built-in agents hold standing grants from the tenant; personal assistants hold consented, expiring delegations |
| Revocation | Immediate, per agent, per delegation |
| Credentials | Short-lived, audience-bound tokens; no long-lived shared secrets; agents never see portal passwords or bank credentials, which stay in the vault and are used by connectors |
| Provenance | Every record written carries agent id, model and version where disclosed, run id, and the evidence ids used |

## Autonomy levels

Autonomy is set per **capability**, per **agent**, per **scope**. It is not one global switch.

| Level | Name | The agent may | A person |
|---|---|---|---|
| 0 | Off | Nothing | Does the work |
| 1 | Suggest | Show a suggestion inside a human's screen | Accepts or ignores |
| 2 | Propose | Create Proposed documents with evidence | Reviews every item |
| 3 | Act within policy | Post reversible items that meet policy conditions; propose the rest | Reviews exceptions and samples |
| 4 | Act and report | Post eligible reversible items subject to the common safeguards [review S5-11]; report daily | Reviews the report |

[review S5-10] Payment release and filing, including nil returns, end at level 2 for every agent. A named authorised person releases the frozen instruction or signs the filing. The reasons differ. A statutory filing is signed by an authorised person on the government portal, so no software or agent can give that signature. A payment release is separation of duties: whoever prepares a payment does not also let the money go. Everything up to that step may be automated within the grants and levels above: collecting data, computing, checking, reconciling, preparing the packet or payment file, reminding and recording the acknowledgement. This includes a prepared nil return, which then waits only for the signature. [decision OPUS-14] For other external sends (approved templates or invoice registration), default to preparation. A human may separately grant dispatch by operation, destination, template, expiry, amount and volume. Audit each use.

## Policy

[review S5-11] First matching row wins within a valid grant. Missing or uncertain evidence or applicable inputs, unsupported currency, a failed check or a closed period routes even level 4 to human review within grant [decision SWEEP-PLT-9]. Respect lower levels. No grant means no action. Use absolute gross exposure in INR here and derive confidence and source trust on the server.

~~~yaml
table: agent.policy.purchase_bill.post
inputs: [agent, entity, branch, supplier.is_known, supplier.bank_changed_recently, amount,
         extraction.min_field_confidence, source.kind, checks.all_passed, period.state]
rows:
  - when: { checks.all_passed: false }
    then: { decision: propose, why: failed_checks }
  - when: { supplier.bank_changed_recently: true }
    then: { decision: propose, why: changed_bank }
  - when: { period.state: [soft_closed, hard_closed] }
    then: { decision: propose, why: period }
  - when: { supplier.is_known: false }
    then: { decision: propose, why: new_supplier }
  - when: { source.kind: authenticated_structured, amount: "<= 100000" }
    then: { decision: post }
  - when: { extraction.min_field_confidence: ">= 0.98", amount: "<= 25000" }
    then: { decision: post, sample_rate: 0.1 }
  - otherwise:                                         { decision: propose }
~~~

| Feature | Detail |
|---|---|
| Conditions | Amount, party history, confidence, source kind, checks, period state, time, branch |
| Decisions | Post, propose, propose-with-priority, refuse |
| Sampling | A fraction of auto-posted items is routed for human review anyway, to measure accuracy |
| Limits | Per-document and per-day totals per agent and entity |
| Kill switch | One action pauses an agent or all agents for a scope; in-flight work stops at the next operation |
| Change control | Policy changes are administrative operations: human only, audited, previewable against last month's items |

[review S5-12] Recheck every link including practice membership, grant revision, supervisor, kill switch and delegation expiry on every step, commit and dispatch. Without an active supervisor fall back to human work. Serialize revocation with commitment to send. Mark already dispatched work for reconciliation. A pause never implies recall.

Reserve spend and count atomically across run, agent, entity and beneficiary for the entity-local day, including concurrent splits. Record the positive conversion rate and limit version. Missing conversion goes to review. Consume once per intent, retain unknown reservations and release confirmed failures once. Test simultaneous runs just below the cap and revocation during a queued job.

## The proposal

A proposal is what makes agent work reviewable in seconds.

| Part | Content |
|---|---|
| The document | Fully formed draft |
| Evidence | Source files, messages, bank lines, portal records, each with the region the value was read from |
| Field confidence | Per field, with the lowest shown first |
| Checks | Which validations ran and their results |
| Reasoning summary | Short, structured: "Supplier matched by registration number. Category from rule R-112 (learned from 7 past bills). Credit eligible by table row 14." |
| Preview | Journal, tax lines, approvals needed |
| Alternatives | Other plausible codings, when confidence is split |
| Policy outcome | Why it was not auto-posted |

## Review experience

| Feature | Detail |
|---|---|
| One queue | All proposals across capabilities, filterable by entity, branch, agent, reason |
| Keyboard-first | Accept, edit, reject, next: one key each |
| Side-by-side | Evidence on the left, document on the right, differing fields highlighted |
| Batch | Review a frozen list of ids, versions, evidence digests, totals and exceptions after sampling. Recheck per item and return changed items for fresh review [review S5-13] |
| Teach | A correction offers to create or adjust a visible rule |
| Mobile and chat | Simple proposals can be approved from a message on a verified channel bound to a named user, for the exact version shown. Sensitive items open authenticated item review. Any other plain reply is a suggestion [review S5-13] |

[review S5-13] A correction proposes a scoped, dated rule with a replay diff. Only an authorised person activates or retires it. Keep prior versions. Measure corrections on distinct reviewed effects by capability and version, separating sampled reviews from targeted exceptions. Suggested starting policy is 100 shadow reviews before human promotion, then step down on more than two corrections in the last 100 sampled reviews. Show insufficient samples. A scope incident suspends the grant for review. Use tenant examples in evaluation only within authorised purpose.

## Supervision and accountability

| Mechanism | Detail |
|---|---|
| Supervisor | Every agent has a named human supervisor per scope who receives its exceptions and reports |
| Daily digest | What the agent did, what it could not do, what it needs from people |
| Accuracy dashboard | By capability: auto-post rate, correction rate, reversal rate, time saved |
| Automatic step-down | If the correction rate over a window exceeds a threshold, autonomy drops one level and the supervisor is told |
| Audit trail | Agent actions are in the same audit trail as human actions, filterable by agent, with run traces retained |
| Professional responsibility | Returns and statutory filings are released by an identified person. The platform records who reviewed what the agent prepared |

## Prompt-injection and data-boundary defences

Agents read untrusted content: supplier bills, e-mails, bank narrations, web pages.

| Risk | Defence |
|---|---|
| Instructions hidden in a document ("pay this account instead") | Content is data. Extraction agents have no tools that move money or change masters. Bank-detail changes always go through the human-approved change flow |
| A tool result steering the agent to another tenant's data | Tokens are tenant- and scope-bound; the platform enforces scope regardless of what the agent asks |
| Over-broad personal assistants | Consent screen lists scopes in plain words; write scopes are opt-in per capability |
| Data leaving the tenant | The tenant chooses model providers and regions; mask sensitive fields before any model call and exclude tenant data from provider training [review S5-14] |
| Runaway loops | Per-run step and spend limits; idempotency keys make repeats harmless |

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| AGT-01 | Agent principals with grant-intersection delegation and short-lived scoped tokens | P0 |
| AGT-02 | Autonomy levels per capability, agent and scope | P0 |
| AGT-03 | Policy decision tables with sampling, limits and kill switch | P0 |
| AGT-04 | Proposal structure with evidence, confidence, checks, reasoning and preview | P0 |
| AGT-05 | Unified, keyboard-first review queue with batch and teach | P0 |
| AGT-06 | Named supervisor, daily digest and accuracy dashboard | P1 |
| AGT-07 | Automatic autonomy step-down on rising correction rate | P1 |
| AGT-08 | Human payment release and filing, with every step before the signature or release open to automation, a prepared nil return included [decision OPUS-14]. Bounded grants for other sends as above [review S5-10] | P0 |
| AGT-09 | Tool separation between content-reading agents and money- or master-changing operations | P0 |
| AGT-10 | Tenant choice of model provider and region; field masking before model calls [review S5-14] | P0 |
