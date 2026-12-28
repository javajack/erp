---
title: "Built-in agents"
description: "The agents that ship with the platform, what each does, the operations it uses and how its work is measured."
sidebar:
  order: 5
---

[core] Shared interface and policy. Each module action keeps its [registered owner](/product/layer-map/#operation-contract).

Each built-in agent owns one job, uses a declared set of operations, and launches at most at level 2. Levels below are suggested targets after shadow evaluation and explicit human grants within the ceilings [review S5-19] in the [agent model](/ai/agent-model/).

## Catalogue

| Agent | Job | Reads | Writes | Target level | Measured by |
|---|---|---|---|---|---|
| Intake | Turn incoming bills, receipts and statements into proposals | Mailbox, uploads, chat, portal downloads | Proposed purchase bills and expense claims | 2, rising to 3 for known suppliers | Field accuracy, auto-post rate, correction rate |
| Bank | Keep every bank and clearing account reconciled | Bank feeds, open items, rules | Matches, proposed receipts, payments and bank entries | 3 | Unreconciled lines at day end, wrong-match rate |
| Collections | Get invoices paid | Open items, payment history, promises | Reminder messages from templates, drafts of personal follow-ups, promise records | 3 for templates, 2 for custom messages | Days sales outstanding, response rate |
| Supplier compliance | Protect input credit | Portal statements of supplier filings, purchase register | Match states, mismatch tasks, messages to suppliers | 3 for matching, 2 for messages | Credit at risk, time to resolve |
| Tax preparer | Prepare returns and statutory payments | Stored tax lines, withholding ledger, portal data | Return drafts, challan drafts, reconciliation notes | 2 (never files) | Differences found before filing, late filings |
| Close | Run the period-close checklist | Authorised close inputs only [review S5-19] | Checklist progress, proposed accruals and provisions, variance commentary | 3 for checks, 2 for journals | Days to close, post-close adjustments |
| Controller | Watch for errors and fraud signals | Journals, masters, approvals | Alerts, holds on suspicious items pending review by an authorised person, who may release them [decision SWEEP-PLT-12] [review S5-19] | 3 (hold and alert) | Precision of alerts, losses prevented |
| Analyst | Answer questions and build reports | Semantic layer under the asker's scope | Saved report definitions | 1 to 2 | Answer correctness on the evaluation set |
| Onboarding | Migrate from the previous system and set up | Exports from prior software, uploaded statements | Proposed masters, opening balances, mappings | 2 | Trial-balance tie-out, open items tie-out |
| Regulatory watcher | Notice changes in law and draft pack updates | Official sources | Draft change notes and pack diffs for expert review | 2 (platform-side) | Time from notification to reviewed release |
| Feed | Receive and post external sub-ledger feeds | POS, PMS, marketplace, payroll feeds | Journals from mapped events, exceptions | 4 for valid feeds | Feed completeness, control-total breaks |
| Concierge | Chat front door for owners and staff | Routes to the others | Only the intersection of user, router, destination agent and channel grants [review S5-19] | Lowest applicable level | Task completion |

## Example: Intake

~~~mermaid
flowchart TD
  IN[Bill arrives] --> T{Structured source<br/>available?}
  T -->|yes: registered e-invoice,<br/>trading-partner link| S[Import exact data]
  T -->|no| X[Extract with vision model]
  S --> V[Run validations]
  X --> V
  V --> C[Code using visible rules;<br/>ask the tax engine for credit and withholding]
  C --> P{Policy}
  P -->|post| POST[Post; add to sample pool]
  P -->|propose| Q[Review queue with evidence]
  Q -->|corrected| L[Offer to update rule]
~~~

Steps and the operations used:

| Step | Operation | Side-effect class |
|---|---|---|
| Fetch | `record.search`, `document.get` | Read |
| Identify supplier | `record.search` by registration number, name, bank | Read |
| Check duplicate | The checks returned by `purchase_bill` with `dry_run` | Read |
| Extract | Approved, minimised model request under region and purpose controls [review S5-94] | Restricted processing |
| Code | The coding and tax trace returned by `purchase_bill` with `dry_run` | Read |
| Preview | Simulate the intended proposal or post with `dry_run`. Repeat for a changed action [review S5-94] | Read |
| Decide | The server applies the agent policy. It is not a call the agent makes | Read |
| Create | `purchase_bill`, then `document.post` where policy allows | Draft or reversible post |
| Ask | `follow_up` to a person for missing information | Draft |

[review S5-94] An extraction worker can only read assigned evidence and return field candidates. A separate orchestrator checks trusted records, current scope and server policy on the exact effect before commit. Neither may copy untrusted text into an instruction. Keep template destinations and action names in the registry. Log the model version, evidence ids, rule version and resulting command id. Intake has no operation that pays, changes a supplier's bank details or alters configuration.

[review S5-21] Intake accepts supplier JSON, mapped CSV and multi-page photos. Keep line evidence for pack unit, paid and free quantity, scheme, batch, expiry, MRP, taxable value and tax. Compare totals and flag uncertain mappings at warn. Test a 100-line bill arriving twice through different channels. Link confirmed duplicates to one origin and ask for a reason for distinct look-alikes.

Collections shows paid, withheld, disputed and unexplained amounts by bill. Recheck open balance, recent receipts, disputes, promises, recipient and consent at dispatch. Default to a proposal on uncertainty. Deduplicate by bill, reminder stage and recipient. Close can assemble a scoped site or invoice evidence pack with missing documents, hashes and source links. Preview redactions and recipients before a person shares it.

## Example: Bank

| Situation | Behaviour |
|---|---|
| Credit with a virtual-account number or payment-link reference | Confirm account, final provider status, currency and unused transaction id. Match existing receipt or clearing entry first. Allocate only the open amount and carry excess on account [review S5-20] |
| Credit matching one open invoice by amount and payer name | Propose with evidence even if unique. A name and amount alone do not identify a receipt [review S5-20] |
| Credit that could match several | Propose with ranked options |
| Debit matching a payment released from the platform | Match by bank reference |
| Recurring bank charge or interest | Post by bank rule |
| Card or UPI settlement | Use the shared settlement match. Link the bank leg once and age missing advice. Never post fees twice [review S5-20] |
| Unknown debit | Ask the authorised account custodian for evidence through a private link [review S5-20]; park in the suspense list |
| Unknown credit | Ask the owner or sales team; never guess a customer |

## Example: Close

On the first working day after month-end the Close agent opens the checklist, runs every automated check, attaches the evidence, and messages owners of open items. It proposes accruals with their basis ("electricity: no bill received; last three months averaged ₹48,200; proposing ₹48,000"), runs depreciation and schedules, drafts variance commentary and reports readiness. A person reviews proposals, approves and locks.

## Conversation as an interface

People can ask the Concierge in the app, on messaging channels the tenant enables, or from their own AI client through MCP.

| They say | What happens |
|---|---|
| "How much does Sharma Traders owe us?" | Analyst answers with open items and a statement link |
| "Bill ₹18,000 plus tax to Apex for November retainer" | A draft invoice is previewed in the chat; the user confirms the exact version on the verified channel or in authenticated review, and it posts within rights [review S5-19] |
| "Why is profit down this month?" | Analyst drills into variances and cites documents |
| "Pay the electricity bill" | A payment is prepared and sent to the releaser; the chat says who must approve |
| "What do I need to file this week?" | Compliance calendar for the user's scope |
| A photo of a bill | Intake creates a proposal and replies with what it read |

Chat never widens permissions: the answer to a cashier and to the owner differs because their scopes differ.

## Evaluation

| Layer | What is tested | How |
|---|---|---|
| Component | Extraction, matching, classification | Labelled sets by document type and language; regression on every model or prompt change |
| Task | An agent completing its job end to end | Replays of real, anonymised cases with known correct outcomes |
| Safety | Injection attempts, scope escapes, policy bypass | Adversarial suites that must all fail safely |
| Live | Production accuracy | Human corrections, sampled reviews, reversals traced to agent actions |
| Tenant | Fit to this business | Shadow mode on the tenant's own data before autonomy is raised |

## Daily reviews

[core] Intake uses the [capture grid](/core/documents/#purchase-bill-capture). Collections uses [claim deadlines](/core/documents/#principal-and-supplier-claims). Bank uses the [payout bridge](/core/external-subledgers/#settlement-matching). Close uses [holder differences](/core/open-items/#cash-and-field-custody). Read one authorised cut and key each proposal to its source version. [pack] Templates change labels and due filters. They grant no additional authority.

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| BIA-01 | Intake, Bank, Collections and Feed agents | P0 |
| BIA-02 | Supplier compliance and Tax preparer agents | P0 |
| BIA-03 | Analyst and Concierge with messaging-channel access | P1 |
| BIA-04 | Close and Controller agents | P1 |
| BIA-05 | Onboarding agent for migration | P0 |
| BIA-06 | Regulatory watcher feeding the pack pipeline | P1 |
| BIA-07 | Declared operation set per agent, enforced | P0 |
| BIA-08 | Evaluation layers with regression tests before any live agent task [review S5-94] | P0 |
