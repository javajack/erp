---
title: "Extensibility"
description: "How a business, partner or developer adapts the platform without forking it: typed fields, custom documents, workflows, sandboxed logic and apps."
sidebar:
  order: 4
---

Configurability has a cost if it is unbounded: upgrades break, agents cannot reason about the system, and support becomes guesswork. The platform offers a ladder. Each rung is more powerful and more controlled than the last, and nothing on any rung can violate a kernel invariant.

## The ladder

~~~mermaid
flowchart TB
  A[1. Settings and capabilities] --> B[2. Templates and decision-table rows]
  B --> C[3. Custom fields and dimensions]
  C --> D[4. Custom document types and workflows]
  D --> E[5. Formulas and sandboxed functions]
  E --> F[6. Apps and connectors through the API]
~~~

| Rung | What a tenant can do | Guard rails |
|---|---|---|
| 1. Settings and capabilities | Turn features on, choose behaviours, layer values by scope | Typed registry; locks from statute; preview and change sets |
| 2. Templates and table rows | Print layouts, message templates, approval rows, coding rules, bank rules, account determination rows | Tables have declared inputs and hit policies; conflicts detected; tests run on change |
| 3. Custom fields and dimensions | Add typed fields to masters and documents; add dimensions with value lists and validity rules | Stable id, type, scale, sensitivity and visibility; exposed automatically in API, MCP, import and reports; never used in statutory logic unless mapped |
| 4. Custom document types and workflows | Define a document with fields, number series, states and approvals; attach a posting template from allowed events | Must post through the posting engine; cannot write journals directly; statutory document types cannot be altered |
| 5. Formulas and functions | Computed fields, validations, allocation formulas; small functions reacting to events | Restricted expression language first. Functions run in an isolated sandbox with no ambient network, storage, clock or secrets; time and memory budgets per call and per tenant; reviewed before activation |
| 6. Apps and connectors | External systems using REST, events and MCP; partner apps listed in a catalogue | OAuth scopes and grants; per-app rate limits; signed provenance, permission diff and revocation for listed apps |

## What can never be customised

| Invariant | Reason |
|---|---|
| Double-entry balance and immutability of posted journals | Kernel |
| Period locks and freeze levels | Control |
| The audit trail, including for custom objects and agent actions | Statute for companies; policy for all |
| Mandatory statutory validations and locked settings | Statute |
| Tenant and entity isolation | Security |
| Number-series gaplessness for statutory documents | Statute |

A narrower configuration layer may add restrictions and supply facts; it may not relax an invariant set above it.

## Custom fields in detail

~~~yaml
field: sales_invoice.x_contract_ref
type: text
max_length: 40
label: { en: "Contract reference", hi: "अनुबंध संदर्भ" }
required_when: "customer.x_segment == 'government'"
sensitivity: normal
searchable: true
show_on: [form, print, list, api, mcp, export]
carry_to: [credit_note, receipt]
history: keep_labels
~~~

Changing a field from optional to required, or reducing its precision, runs a migration check against existing data before it is allowed.

## Configuration as code

Everything on rungs 1 to 5 can be exported as a signed bundle of readable files, compared between tenants or between sandbox and production, and applied as a change set. Accounting practices and franchisors use this to maintain a standard setup across many clients or outlets, with drift reports showing where a tenant has departed from the standard.

## Why not a scripting language everywhere

Incumbent desktop products owe much of their reach to deep customisation languages, and much of their upgrade pain to the same thing. The research on pain points records updates disrupting billing and customisations blocking upgrades (see [pain points](/evidence/pain-points/)). The ladder keeps the 95% case declarative so that pack updates, agents and support all see a system they can understand, and confines code to a sandbox with a contract.

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| XTN-01 | Typed custom fields surfaced in forms, API, MCP, import, export and reports | P0 |
| XTN-02 | Tenant decision-table rows at declared extension points with conflict detection | P0 |
| XTN-03 | Custom dimensions with validity rules | P0 |
| XTN-04 | Custom document types and workflows posting through the engine | P1 |
| XTN-05 | Restricted formula language | P1 |
| XTN-06 | Sandboxed functions with budgets and review | P2 |
| XTN-07 | Configuration export, diff, apply and drift report | P1 |
| XTN-08 | App catalogue with signed provenance and permission review | P2 |
