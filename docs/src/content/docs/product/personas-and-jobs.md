---
title: "Personas and jobs"
description: "Who uses the platform, human and machine, and what each is trying to get done."
sidebar:
  order: 2
---

## People

| Persona | Context | Jobs | Measures of success |
|---|---|---|---|
| **Owner** | Runs the business; often on a phone; not an accountant | Know cash and dues today; get paid; pay the right people on time; stay out of trouble; decide with numbers | Minutes per week on books; no penalties; days to collect |
| **In-house accountant** | Keys entries all day; lives on the keyboard | Enter fast and accurately; reconcile; prepare returns; close the month; answer the owner and the CA | Entries per hour; unreconciled items; days to close |
| **Counter staff** | Bills customers; variable connectivity | Bill quickly; take payment; close the day | Seconds per bill; cash variance |
| **Collector or site cashier** [review S5-63] | Intermittent signal, many small cash events | Allocate by bill, record spend, print receipts, hand cash in and prove receipt | Unacknowledged handovers, value and age |
| **Claims accountant** | Supplier schemes, principal deductions and partial notes | Reconcile statement to bill, challenge shortages and chase expiry | Unrecovered value by age and deadline |
| **External CA or tax practitioner** | Serves tens to hundreds of clients | Get clean books without re-entry; reconcile and file on time; advise; spot problems early | Clients per staff member; rework; missed dates |
| **Finance head of a group** | Several entities and branches | Control, consolidate, allocate, forecast; satisfy auditors and lenders | Close time; inter-company differences; audit adjustments |
| **Branch or outlet manager** | Responsible for one location | Day close, petty cash, local purchases, branch results | Variances; approvals turnaround |
| **Franchisor operations** | Network of independent outlets | See network sales; compute and collect royalty | Royalty disputes; reporting lag |
| **Auditor** | Read-only, periodic | Trace any number to evidence; test controls; export samples | Time on fieldwork; queries raised |
| **Developer or integrator** | Connects other systems | Post and read reliably; never be surprised by limits or changes | Time to first integration; incidents |
| **Lender or investor** (indirect) | Receives information | Trust the numbers; get periodic packs | Turnaround on requests |

Where work piles up, according to the research: reconciliation of supplier filings and bank at month-end (accountant and CA); conversion between systems (CA); chasing payments (owner); re-typing invoices and bills (accountant, counter staff).

## Machines

| Persona | Context | Needs from the platform |
|---|---|---|
| **Built-in agents** | Run by the platform for a tenant | Narrow, well-described operations; previews; structured errors; policy that says when to act |
| **Personal AI assistants** | An owner's or accountant's own AI client connected by MCP | Discoverable tools; consented scopes; answers with proof; safe drafting |
| **Practice agents** | A CA firm's automation across clients | Cross-client access through practice links; bulk jobs; fair rate limits |
| **Operational systems** | POS, PMS, e-commerce, payroll | Stable feed contracts; idempotency; clear rejections |
| **Partner apps** | Lenders, payment providers, vertical software | Events; scoped read access with consent; sandbox |

## Jobs to be done, ranked by evidence

The ranking uses the pain-point ledger (independent accounts and severity). It ranks the evidence collected, not the market.

| Rank | Job | Persona | Platform answer |
|---|---|---|---|
| 1 | Know which input credit I can actually claim this month and why some is missing | Accountant, CA | [Credit lifecycle](/compliance/gst/#inward-side-the-credit-lifecycle) with per-invoice status and reasons |
| 2 | Deal with suppliers who have not filed | Accountant, owner | Supplier-compliance agent; credit-at-risk view; hold-payment option |
| 3 | Know when e-invoicing starts for me, before it does | Owner, accountant | Turnover fact with early warning; guided enablement |
| 4 | Pick the right withholding category and rate | Accountant | [Decision model](/compliance/withholding-tax/#decision-model) with explanations |
| 5 | Give my CA the books without conversion | Owner, CA | Practice access; Tally-compatible export |
| 6 | Get paid without awkward chasing | Owner | Collections agent; payment links; reminders set while billing |
| 7 | Stop re-typing | Accountant, counter staff | Intake agent; spreadsheet paste and import; line duplication |
| 8 | Work from anywhere | Owner | Cloud, mobile, chat |
| 9 | Not be disrupted by updates | Everyone | Server-side pack updates; offline queue preserved through client upgrades [review S5-64]; previews of changes |
| 10–12 | Not be blocked at the moment of invoicing or dispatch | Counter staff, accountant | Preview known checks with version and untested fields. Show actual portal errors separately [review S5-64] |
| 13 | Fix a filed statement cleanly | Accountant, CA | Corrections as linked versions with default estimates |
| 14 | Run batch work without hitting a wall | Developer, CA | Jobs with generous quotas; published limits |
| 15 | Keep billing when the internet drops | Counter staff | Offline billing |
| 16–17 | Never lose my data or access to it | Owner | Export; hosted backups; no licence lock |
| 22 | Trace a correction through to returns | Accountant, CA | Lineage and amendment-first ordering |

[review S5-63] Test the [sector hypotheses](/evidence/sector-pain-points/) separately from this ranking. At day end the owner should trace every short till, manual discount and refund to its actor and next action on a phone. At month end the accountant should tie the same cases to balances, compare tax expected with filed evidence and issue a statement by beat, site or broker without retyping. Count unexplained rupees, duplicate entries and minutes to resolve against the old workflow.

## What people like today and must keep

| Liked behaviour | Seen in | Platform commitment |
|---|---|---|
| Command search and full keyboard operation | TallyPrime | [Keyboard-first experience](/ai/human-experience/) |
| Spreadsheet import that speeds bulk work | Tally | Paste and import everywhere, with validation |
| Billing simple enough for a non-expert | Vyapar | Progressive disclosure; a simple mode |
| Setting a reminder while billing | Vyapar | Reminder and due date on the invoice form |
| Bank and GST data pulled in directly | Zoho Books | Feeds and connectors |
| Checking things on a phone | Zoho Books | Mobile and chat |
| Mismatches highlighted automatically | Design goal only | Controller and reconciliation agents |
| Deep customisation | Marg | [Extensibility ladder](/adaptability/extensibility/) |
| Structured files accepted from clients | CA workflow | JSON and spreadsheet intake |
| Being able to verify AI output independently | AI-assisted filers | Explain paths and evidence on every proposal |
