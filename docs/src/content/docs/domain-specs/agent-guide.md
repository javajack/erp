---
title: "Guide for coding agents"
description: "How an LLM coding agent, or an engineer, should build from the specification, the domain pages and the rule records."
sidebar:
  order: 1
---

This page tells a coding agent how to turn the material on this site into working software. It names what to read, in what order, how far each layer can be trusted, and when to stop and ask a person.

## The layers

| Layer | Where | What it is | Use it for |
|---|---|---|---|
| Finance core specification | The sections Start here to Roadmap of this site | Our design: ledger kernel, posting engine, tax engine, documents, workflows, India compliance packs, AI and MCP interfaces | What the system is. It wins over every other layer |
| Domain specifications | This section | Requirements for inventory, HR, payroll, GST, manufacturing and trade cycles, each with an id and the rules it rests on | What to build in each domain |
| Rule records | The section Source knowledge base, and `research/kb/rules/<PACKAGE>.jsonl` in the repository | About 25,750 statements of what the ERPNext, HRMS and India Compliance code does, each citing file and lines at a pinned commit | The exact detail behind a requirement |
| Source code | Linked from every rule | The code the rule describes | Confirming a rule before relying on it |
| Research evidence | The section Evidence, and `research/deep/` | Regulatory and market research with checked claims | Why a requirement exists; what the law and the market expect |

The domain pages and the rules describe behaviour. They do not choose a programming language, a database or a deployment design. Those are decided elsewhere.

## How to implement one requirement

1. Read the requirement and the section around it.
2. Open every rule it cites. In the repository each rule is one JSON line; find it with a text search for its id. On the site, follow the link.
3. Read these fields of each rule: `statement`, `conditions`, `steps`, `formula`, `settings`, `errors`, `ledger_effects`, `edge_cases`, `porting_notes`, `open_questions`. The requirement is a summary. The rule holds the boundaries, the rounding and the order of steps.
4. Where money, tax, stock value or a statutory figure depends on it, follow the rule's source link and confirm the rule against the code. Rules are claims; see the trust table below.
5. Write tests first. Use the rule's `tests` field for cases the original code tests, and turn every item in `edge_cases` and `errors` into a test.
6. Implement. Put the requirement id and the rule ids in the test names or in a traceability file, so that a later change to a rule can be traced to code.
7. If a rule has an entry in `open_questions`, or the requirement appears under "Do not copy without a decision", stop and ask. Do not choose silently.

## How far to trust each part

| Material | Checks it has had | Treat it as |
|---|---|---|
| Rules of the 57 packages marked "done" on the status page | Script checks, a full line-by-line re-read, and for 43 of them an independent audit afterwards in which about 90% of sampled rules were fully faithful; the findings were then corrected | Reliable in the main; confirm money, tax and stock-value rules against the code |
| Rules of packages marked "single pass" | Script checks; an earlier audit found such rules often incomplete | A good map. Confirm every rule you build from |
| Domain specification pages | Written by an AI agent from the rules; every cited id exists; every requirement then checked against its rules by a second agent and corrected; three independent audits and then a one-by-one check of every requirement against its rules (figures on the section index) | Good enough to plan and build from. For money, tax, stock value and statutory figures, the rule record decides |
| Gap analysis pages | Every row checked on both sides: against the rules, and against all finance core pages. The rows of all three pages have been applied to the finance core; those of the budgets and recurring billing page were applied on 27 December 2026 without a separate consistency review | A list of decisions to take, not decisions taken. Each proposed requirement is marked as a design decision |
| Tax rates, thresholds, due dates, statutory formulas | Research with cited sources, checked by a second agent | Never hard-code from these pages. Take the value from the notified text when building a rule pack |

Nothing here has been reviewed by a chartered accountant, a tax professional or a lawyer, and no code was executed to produce it.

## Rules every implementation must keep

- **The finance core decides.** Where a domain page and the finance core differ, follow the finance core and raise the difference.
- **Stock and money move together.** A document that changes stock value must post to the stock ledger and the general ledger as one unit, or not at all.
- **Order matters for stock.** Valuation depends on the order of movements for an item in a warehouse. Apply them in posting order, and recompute what follows when a movement is inserted or removed in the past.
- **A retry must not post twice.** Every posting request needs an idempotency key.
- **A refusal in the source is a check, not a wall.** The domain pages describe how the source applications behave, and they refuse often. This product follows the [flexibility principle](/product/flexibility-principle/), set on 27 December 2026: build each such refusal as a check with a level (off, inform, warn, ask for a reason, ask for approval, stop). The default is warn, the user may go on, and the override is recorded. Keep a hard refusal only where going on would break one of the five things that stay firm on that page: a journal that does not balance, editing posted history, access rights, inventing an outside system's answer, or counting an event twice. The [module decisions](/modules/open-decisions/) and [finance core decisions](/domain-specs/open-decisions/) are the precedents.
- **A check still returns a structured result.** Say what the check found, its level, and what would clear it, so that a person, an API caller or an agent can act on it.
- **Statutory rules change.** Keep rates, thresholds, formats and due dates in dated rule packs, not in code.
- **India-specific behaviour is tagged [India].** Keep it separable from the general behaviour.

## Do not copy the source

ERPNext, HRMS and India Compliance are licensed under GPL-3.0. This site describes their behaviour in its own words and links to the code; it does not contain the code. Build from the descriptions. Do not copy source code, comments or message text into a new system. This is not legal advice; take advice before shipping software derived from this material.

## Where to find things

| You need | Look at |
|---|---|
| Every question a rule author left open | Source knowledge base, Reference, Open questions in the rules |
| Which packages were re-read and audited | Source knowledge base, Coverage and audit status |
| How the rules were made and checked | Source knowledge base, Method and limits |
| The record types of the source applications | Source knowledge base, Reference, Data model catalogue |
| What runs on which document event | Source knowledge base, Reference, Event wiring |
| Differences between the finance core and what the source code does | This section, the two gap analysis pages |
