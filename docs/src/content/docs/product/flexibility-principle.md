---
title: "Flexibility principle: guide, do not gate"
description: "The product owner's rule for every design decision: the system stays flexible and never blocks a user when a rule and the real situation conflict."
sidebar:
  order: 0
---

This page states the principle that decides every open design question in this specification. The product owner set it on 27 December 2026:

> We never become a rigid system. We always remain flexible in all possibilities, and we never block users with rule gating in conflicting situations.

The rest of this page says what that means in practice. The rules F1 to F10 and the list of what stays firm are this specification's reading of the principle, written so that builders and agents can apply it the same way each time.

## The rules

| No. | Rule | What it means |
|---|---|---|
| F1 | A check guides; it does not stop | When a business rule and what the user wants to do disagree, the system says so and lets the user go on. |
| F2 | Every check has a level, and the product ships none at "stop" | The levels are: off, inform, warn, ask for a reason, ask for approval, stop. The default is warn. An entity may raise any check for itself, up to stop, and lower it again. Stop is the entity's own choice, never the product's. |
| F3 | Every override is recorded | Who went on, when, what the check said and the reason given. Overrides stay on an exception list until someone reviews them, and reports can show them. |
| F4 | Options are offered, not removed | Where two legitimate ways exist, both are available and the entity chooses. The page states the default. |
| F5 | When two rules conflict, the user may proceed | The more permissive rule applies, with a warning and a record. |
| F6 | Nothing waits on missing set-up | A missing account, rate, number series or master record does not stop the business event. The entry goes to a clearly named holding place (the unassigned postings account, a provisional rate, a draft number) and an exception asks someone to clear it. |
| F7 | Statutory rules are advice with the consequence shown | The pack tells the user what the law expects and what the choice does to the statutory reports. The user decides. Where a government system would reject the document, the user is told before it is sent, and the document still stands in the books. |
| F8 | The answer is the same for people, API callers and agents | Every check runs on the server. How far an agent may go on its own is a separate matter, set in the [agent model](/ai/agent-model/). |
| F9 | Build order is not a product limit | A feature scheduled for later must not be designed out by what is built first. |
| F10 | A check that protects someone outside the business asks for a reason | Where a check protects a patient, money held for a client or subscriber, a lender or a donor, the default level is ask for a reason instead of warn, and the screen states the consequence in plain words. The user is still not blocked. |

## What stays firm

Five things are not open to override. They are what make the flexibility safe: because nothing is ever lost or counted twice, almost any choice can be allowed and corrected later.

1. **A journal balances.** Debits equal credits. A difference the user cannot place goes to round-off within its bound, or to the unassigned postings account if the user chooses.
2. **Posted history is corrected by a new entry.** A posted entry is never edited or deleted; a reversal or adjustment is posted instead. Indian company law also requires this audit trail.
3. **Access rights.** Who may see and do what is set by the entity. This principle is about business rules, not about permissions or the separation between tenants. Separation of duties belongs here too: who may approve a payment, a bank detail change, or a claim that pays the person who raised it.
4. **An outside system's answer cannot be invented.** An invoice reference number, an e-way bill number, a bank acknowledgement or a filing acknowledgement comes only from the system that issues it.
5. **An event is counted once, from figures that can be worked out.** The same document or feed session is never posted twice, two documents never share one identity, and no amount is worked out from a zero or negative exchange rate. This is about identity, not likeness: two different documents that merely look alike, such as a second supplier bill with the same number, are an ordinary check that the user may pass with a reason.

## How to decide a new question

1. Would going on break one of the five firm points? If not, the answer is never "refuse".
2. Is it a conflict between a rule and what the user wants? Allow it at level warn, record it (F1 to F3).
3. Is it a choice between two legitimate ways? Offer both and state the default (F4).
4. Is something missing? Use a holding place and raise an exception (F6).
5. Is it only a question of what to build first? Record the order and keep the door open (F9).

## What this costs

- More exceptions to review. Permissive defaults move work from the moment of entry to a review list. The exception list and the period-end review exist for this.
- More responsibility with the user. Someone who overrides a statutory warning carries the consequence. The record of the override shows it was their decision.
- An entity that wants tight control must set it. The levels are there, but the entity has to raise them.

## Decisions taken under this principle

- [Module decisions](/modules/open-decisions/): 52 decisions, 11 further points, 25 older refusals revised and 53 posting rules.
- [Finance core decisions](/domain-specs/open-decisions/): 15 decisions, 16 further points, 28 older refusals revised, and the design decisions on defects found in the source code.
- [Flexibility register](/product/flexibility-register/): 391 older refusals on the sector, workflow, compliance, platform and product pages, each with what the system does now.

## How far the revision has gone

The specification was written before this principle. On 27 December 2026 it was revised in three steps:

1. Every point that had been left as an open decision was decided, and the 31 core and module pages those decisions touch were rewritten and then read in full by independent reviewers.
2. The 53 most significant refusals the reviewers found on those pages were decided. Three were kept whole and one in part, each with its reason; the rest were revised.
3. The other pages that contained refusals (25 sector packs, workflows and scenarios, reports, compliance, adaptability, platform, AI and product pages) were read in full and revised, and the result is the register. Independent audits then checked every entry in the register against the page and against the version before the change. They corrected 52 of the 388 entries they read; the most serious kind was a change that would have let the same event be counted twice.

What is not revised:

- The generated domain specifications and the source knowledge base. They describe how the source applications behave, refusals included. The [guide for coding agents](/domain-specs/agent-guide/) says how to read a refusal there: as a check with a level, not a wall.
- Pages on which a keyword search found no refusal were not re-read.
- On the revised pages, a refusal may remain where no reviewer or editor noticed it. Where any page conflicts with this page, this page wins.
