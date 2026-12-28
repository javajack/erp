---
title: "AI-first principles"
description: "What \"AI-first\" means for an accounting system: one operation surface for people and agents, a deterministic core, and proposals instead of silent mutations."
sidebar:
  order: 1
---

[core] Shared interface and policy. Each module action keeps its [registered owner](/product/layer-map/#operation-contract).

"AI-first" here does not mean a chat window on top of an accounting package. It means the system is **designed so that software agents can do most of the routine work safely**, with people supervising, and that people get the same power through the same operations.

## Ten principles

### 1. One operation surface

Every capability is defined once as an **operation**: name, input schema, output schema, permission, side-effect class, validations and description. The REST API, the MCP tools, the user-interface forms and the command line are all generated from that definition.

~~~mermaid
flowchart TD
  OP[Operation registry<br/>schema, permission, side-effect class, docs] --> REST[REST API]
  OP --> MCP[MCP tools and resources]
  OP --> UI[Web and mobile forms]
  OP --> CLI[Command line]
  OP --> DOC[Reference documentation]
  REST & MCP & UI & CLI --> CORE[Same validations, same rules, same audit]
~~~

Consequences: no agent path skips a check a person would face, and any feature a person can use can be granted to an agent, except the human release of payments and filings. [review S5-7] Each definition names allowed channels, principals and downstream effects. Generate only permitted projections. Human release stays on trusted pages. A tool, job or extension cannot grant a stronger effect than its caller holds. Run identical input, scope and pack fixtures across all exposed channels and compare checks, journal, audit and errors.

### 2. Deterministic core, probabilistic edge

Language models are used where judgment over unstructured input is needed. They are never the source of a number in the books.

| Models do | Engines do |
|---|---|
| Read documents and messages; extract fields | Compute tax, withholding, interest, depreciation |
| Classify: category, party, likely account | Choose accounts by rule tables |
| Match: bank line to invoice, bill to order | Enforce double entry and locks |
| Draft: messages, explanations, commentary, journals for review | Allocate numbers, post, file |
| Detect: anomalies, duplicates, missing items | Produce returns from stored tax lines |
| Translate a question into a governed query | Execute the query under access scope |

### 3. Proposals, not mutations

An agent's default output is a **proposal**: a document in the Proposed state with evidence, confidence and reasoning. Policy decides what happens next.

### 4. Preview everything

Every write operation accepts `dry_run`. The response is exactly what would happen: the journal, tax lines with traces, validations, approvals that would be required, freeze-level consequences. Agents are expected to preview before they write; people see the same preview in the interface.

### 5. Side effects are classified

| Class | Meaning | Examples | Default policy for agents |
|---|---|---|---|
| Read | No change | Reports, explain, search | Allowed within scope |
| Draft | Creates or edits something not yet in the books | Create proposal, edit draft, attach evidence | Allowed |
| Reversible post | Changes the books; can be reversed inside the platform | Post invoice, post bill, match bank line, reverse journal | Allowed within limits set per agent and entity |
| External reversible | Leaves the platform; can be undone for a while | Register an invoice inside its cancellation window; schedule a message that can still be withdrawn | Prepared by default. A person or a recorded, bounded standing grant sends it. Verify provider state before relying on the undo [review S5-8] |
| External irreversible | Cannot be undone | Release payment, file a return, send a message, register a statutory document beyond its cancellation window. A cancellation is a separate attempt and may fail | Human release for payments and filing. Other sends need a person or a recorded, bounded standing grant [review S5-8] |
| Administrative | Changes who can do what or how rules work | Roles, configuration, rule overrides, period reopen | Human only by default |

### 6. Agents are principals

An agent has its own identity, role, scope and limits, and acts **on behalf of** a named person or the tenant. Every action records both. Agents never borrow a user's session or a shared key.

### 7. Everything can explain itself

| Question | Operation |
|---|---|
| Why this balance? | `explain_balance`: movements, top contributors, links to documents |
| Why this journal? | `explain_journal`: event, posting rule, account determination rows |
| Why this tax? | `explain_tax`: stored determination trace |
| Why this setting? | `explain_setting`: resolution chain |
| Why was I blocked? | Structured error with the rule, the offending field and allowed fixes |
| Why did the agent do this? | The proposal's evidence, reasoning summary and the policy row that allowed it |

Explanations are structured data first and prose second, so an agent can act on them and a person can read them.

### 8. Errors that teach

[review S5-9] Example for a caller entitled to see the earlier bill under the [API error contract](/ai/api-design/#errors).

~~~json
{
  "type": "urn:problem:reason-required", "title": "Reason requested", "status": 422,
  "rule": "PURCHASE_BILL_DUPLICATE", "trace_id": "tr_412",
  "code": "REASON_REQUIRED",
  "detail": "A bill with this supplier and number already exists for this year. Give a reason to post this one.",
  "field": "supplier_bill_number",
  "existing": {"document": "pb_8841", "status": "posted", "date": "2026-11-03"},
  "fix_hints": [
    {"action": "link_as_duplicate", "description": "Discard this proposal and attach its evidence to pb_8841"},
    {"action": "change_number", "description": "If the number was typed wrongly, correct it"},
    {"action": "post_with_reason", "description": "If both bills are real, send the request again with a reason"}
  ],
  "retryable": false
}
~~~

An agent that receives this can recover without guessing. A person sees the same message with buttons.

The matching number is a check at level ask for a reason, not a refusal; the entity may raise it. An override is recorded and shown on the exception list. [decision SWEEP-PLT-3]

### 9. Learned behaviour is visible

When the system learns that supplier X's bills go to "Repairs", that knowledge becomes a **rule a person can see, edit and delete**, with a note of how it was learned. There is no hidden per-tenant model state that silently changes postings.

### 10. Measured, not assumed

Every agent task has an evaluation set, a shadow mode before it acts, live accuracy tracking against human corrections, and an automatic step-down in autonomy when accuracy drops.

## What this buys

| For | Benefit |
|---|---|
| Owner | Books that are current without an accountant keying entries; answers in plain language with proof |
| Accountant | Reviews exceptions instead of typing; keeps keyboard speed for what remains |
| External CA | One worklist across clients; fewer back-and-forth requests |
| Developer and partner | A complete, documented surface; nothing hidden behind the interface |
| The business's own AI tools | A standard connection (MCP) to act on the books under the same controls |

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| AI-01 | Operation registry generating REST, MCP, forms, CLI and documentation | P0 |
| AI-02 | `dry_run` on every write operation | P0 |
| AI-03 | Side-effect class on every operation, enforced in policy | P0 |
| AI-04 | Proposed state with evidence, confidence and reasoning | P0 |
| AI-05 | Agent principals with on-behalf-of recorded on every action | P0 |
| AI-06 | Explain operations for balance, journal, tax, setting and agent action | P0 |
| AI-07 | Structured errors with fix hints | P0 |
| AI-08 | Learned mappings stored as visible rules | P0 |
| AI-09 | Evaluation sets, shadow mode and autonomy step-down per agent task | P1 |
