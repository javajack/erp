---
title: "Human experience"
description: "The interface for people: keyboard-first entry, command search, review queues, chat, mobile, offline and progressive disclosure."
sidebar:
  order: 6
---

[core] Shared interface and policy. Each module action keeps its [registered owner](/product/layer-map/#operation-contract).

An AI-first system still succeeds or fails with the accountant at a keyboard and the owner on a phone. The research is blunt about what people value in today's tools: speed of keyboard entry, spreadsheet import, simplicity, access from anywhere. And about what hurts: re-typing, being tied to one machine, losing connectivity, being disrupted by updates.

## Five surfaces, one system

| Surface | For | Characteristics |
|---|---|---|
| **Workbench** (web, desktop-class) | Accountants, finance teams, CAs | Keyboard-first; dense; multi-tab; command search; grids |
| **Simple mode** (web and mobile) | Owners and small shops | A handful of large actions; plain language; no accounting terms unless asked |
| **Counter** (phone, tablet, desktop, offline [review S5-22]) | Billing staff | Scan, type, tender, print; works without internet |
| **Chat** (in-app and messaging channels) | Everyone | Ask, approve, forward a bill, get a report |
| **Assistant clients** (through MCP) | People using their own AI tools | Same operations, same permissions |

All five call the same operations. A document started in one can be finished in another.

## Keyboard-first workbench

| Feature | Detail |
|---|---|
| Command search | One shortcut opens a palette: go to any ledger, party, report or document; run any action; create anything. Fuzzy, ranked by the user's habits |
| No-mouse entry | Every form is completable with keys alone: predictable tab order, type-ahead on every lookup, inline creation of a missing party or account without leaving the form |
| Familiar shortcuts | A selectable key map close to what Tally users know for vouchers and reports |
| Line speed | Duplicate line, repeat last, paste rows from a spreadsheet, calculator in amount fields, amount in words |
| Defaults that learn | Last-used accounts, terms and narrations per party, shown as suggestions the user can accept with one key |
| Drill everywhere | Enter on any figure drills down; back returns exactly where the user was |
| Non-blocking validation | Errors appear inline as the user types; a draft can always be saved |
| Preview pane | The journal and tax lines the document will post are visible on demand before posting |
| Multi-entity switch | A visible, colour-coded entity and branch context; switching is one shortcut; cross-entity search |

Target: a practised user posts a ten-line purchase bill in under 30 seconds without the mouse.

## Spreadsheet as a first-class citizen

| Feature | Detail |
|---|---|
| Paste | Paste rows into any grid: invoice lines, journal lines, opening balances, budgets |
| Import | Any list can be imported from a sheet with column mapping remembered per source; validation report before commit; a downloadable rejection file |
| Export | Any list or report to a sheet with formulas where helpful and a link back to source documents |
| Round trip | Export, edit and re-import for bulk corrections of drafts and masters, with a change preview |
| Live connection | A connector lets a workbook pull governed measures by formula under the user's permissions |

[review S5-26] Import untrusted cells as data without executing macros, links or formulas. Export untrusted text as literal cells and escape formula prefixes in CSV including after leading whitespace. Preserve leading zeros and decimal strings. Only platform templates generate formulas. Round trips bind entity, row id and version, preview conflicts and offer linked adjustments for posted rows.

## Review queue

The place where people supervise agents; described in the [agent model](/ai/agent-model/#review-experience). Design goals: one key per decision, evidence beside the proposal, lowest-confidence field first, batch acceptance after sampling, corrections that teach.

## Simple mode

[review S5-24] A batch opens for review before acceptance.

~~~text
┌──────────────────────────────────────────────┐
│  Good morning. 3 things need you today.      │
│                                              │
│  ₹ 4,82,300 in bank   ₹ 2,10,000 to collect  │
│  ₹ 96,400 to pay this week                   │
│                                              │
│  [ Bill a customer ]   [ Record a payment ]  │
│  [ Add a bill (photo) ] [ Ask a question ]   │
│                                              │
│  • GST return due in 4 days: ready to review │
│  • Sharma Traders is 21 days overdue: remind?│
│  • 6 bills read from e-mail: review batch?   │
└──────────────────────────────────────────────┘
~~~

No ledgers, no debit or credit. The same books sit underneath; the accountant or CA sees the workbench view of the same data.

[review S5-23] The owner's daily list ranks unexplained till differences, voids after collection, cash still with staff, net payouts, overdue scheme credits and tax risks by age and value. Each opens evidence, actor, reason, owner, due date and assign, chase or resolve actions. The accountant sees the same ids in a keyboard grid with opening, added, cleared and closing counts and values by cause. Reopen on changed evidence and retain prior decisions. Expose both views to authorised API and MCP callers.

Filter dues by salesman, beat, broker, town, traveller, site and season. Split cash, withholding, returns, retention and disputed amounts. Show wages, GST, supplier and platform settlements against dated likely receipts, a delayed-receipt scenario and the first cash deficit. Estimate carrying cost per customer from daily funded balances, a stated annual rate and day basis. Show assumptions and offer an authorised financing referral with consent.

## Chat and messaging

| Capability | Detail |
|---|---|
| Forward to book | A bill photo or PDF sent to the business's number or mailbox becomes a proposal |
| Ask | Balances, dues, sales, "why" questions, answered with links to proof |
| Approve | Simple, reversible approvals by reply, on a verified channel bound to a named user and tenant, for the exact version shown. The entity may turn this off. Anything sensitive (payments, filings, bank details, sends outside the business) opens the trusted page for the exact version, with step-up. Shared numbers receive only a generic notice [review S5-24] |
| Nudge | Reminders the user chose: dues, deadlines, low balance, unusual transactions |
| Languages | Interface and chat in English, Hindi and major regional languages; documents in the language the customer needs |
| Voice | Dictated entries become drafts for confirmation |

## Mobile

Everything an owner needs: invoice, collect, approve, see position, photograph bills, chat. The accountant's heavy entry stays on the workbench, but nothing is workbench-only by design.

[review S5-22] On a phone, offer camera or paired scan and manual lookup, large one-handed quantity and split-tender controls, change due, receipt copy and shift hand-in. A collector or site cashier can select beat, site, person and bills, take a partial payment or attach a photographed expense, print or queue a numbered receipt and capture a handover to a named recipient. Keep advances and unsupported spend visible separately. Show expected, counted, acknowledged and banked cash. A delayed acknowledgement leaves cash in transit.

Show device, local reference, last successful sync, pending count, oldest age and per-item state in words. Offer resume, retry with the original key and conflict review. Test loss of signal after print, app restart during upload and a second tap after server commit. Recover one receipt and the original evidence. Show pending electronic tender until verified.

## Offline

Counter billing and capture work offline as described under [multi-tenancy and scale](/platform/multi-tenancy-and-scale/#offline-and-poor-connectivity). The interface shows sync state plainly and never hides an offline document that failed to sync or that carries an exception. [decision SWEEP-PLT-2]

[review S5-93] Reconcile opening float plus cash collections and transfers in less refunds, authorised expenses, transfers out and deposits to the counted closing cash by shift and custodian. Count a handover once using the same transfer id for dispatch and receipt. Show cash in transit separately. A short count warns and remains a variance. Cancelling a paid bill leaves the cash or refund obligation visible until settled. Post-collection discounts, voids and concessions protect only the business itself: warn by default and route them to the [owner's daily exception list](/workflows/reporting/#daily-and-month-end-views). The entity may raise the level. From 28 December 2026 this replaces the default level ask for a reason on this page [decision OPUS-12]. A refund without its original bill still asks for a reason [decision POS-6]. Preserve original and revised amounts, actor, time, beneficiary and evidence. Show the consequence and route every override to the daily list.

## Progressive disclosure

| Trigger | What appears |
|---|---|
| Second user invited | Roles and approvals |
| Second place of business | Branches and branch reports |
| Second registration | Registration selector; transfers |
| Second entity | Entity switcher; inter-company; combined views |
| Turnover nearing a threshold | The upcoming obligation and its setup |
| First foreign-currency document | Currency, rates, revaluation |
| First employee paid | Payroll booking and statutory payables |

Capabilities can also be turned on directly. Nothing that is off leaves dead fields or menu items behind.

## Updates without disruption

[review S5-25] Web updates are automatic. Offline client upgrades preserve and migrate queued items with their original schema and keys. Statutory changes arrive as pack versions with a notice of what changes for this business. Interface changes to established screens are opt-in for a period. Saved reports and print formats are versioned and never altered by an update.

[review S5-25] Deliver critical entry, exception and recovery screens in English, Hindi and a pilot regional language from phase 1. Allow independent user and print locales. Keep original names and source text beside transliteration. Search either script. Parse Indian digit grouping and local numerals, echo the exact amount and unambiguous date before commit and never translate identifiers. Flag missing translations at inform with English fallback. Test a 360 px screen, enlarged text, screen reader, offline fonts and thermal output with mixed scripts, long names and ₹1,23,456.78.

## Accessibility and print

Screen-reader labels, contrast and scalable text throughout. Print and PDF templates for every document with the statutory fields the pack requires, in multiple languages, on common paper and thermal sizes.

## Evidence

Liked behaviours to preserve (command search, spreadsheet import, simplicity, reminders while billing, mobile lookup): claims 07-098 to 07-109. Pains addressed (re-typing, device lock-in, connectivity, update disruption): 07-049, 07-052, 07-055, 07-079. Offline workflow, WhatsApp channel, mobile apps and spreadsheet exchange are table stakes across the leading families ([competitors](/evidence/competitors/)).

## Requirements

| ID | Requirement | Priority |
|---|---|---|
| HUX-01 | Command search and complete keyboard operation of every form | P0 |
| HUX-02 | Paste, import, export and round trip with spreadsheets on every list | P0 |
| HUX-03 | Simple mode for owners on web and mobile | P0 |
| HUX-04 | Chat intake, questions, simple approvals by reply and authenticated approval links for sensitive actions, in app and on messaging channels [review S5-24] | P0 |
| HUX-05 | Journal and tax preview on every document form | P0 |
| HUX-06 | Offline counter with visible sync state | P0 |
| HUX-07 | Progressive disclosure by capability and detected need | P0 |
| HUX-08 | Interface and documents in multiple Indian languages | P1 |
| HUX-09 | Versioned saved reports and print formats untouched by updates | P1 |
| HUX-10 | Familiar shortcut map for users coming from desktop accounting | P1 |
| HUX-11 | [review S5-93] Offline field handover, post-collection changes and daily cash reconciliation on phone and workbench | P0 |
