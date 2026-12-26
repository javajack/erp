---
title: "Method and limits"
description: "How the knowledge base was built and checked, what each check establishes, and what none of them can."
sidebar:
  order: 2
---

This page explains how the knowledge base was produced and how much weight it can bear. The short version: every rule is mechanically tied to the code it cites, correctness is estimated by independent audits of random samples, and nothing was verified by running the software.

## Steps

1. **Pin.** Each repository is cloned at one commit, recorded in `research/kb/sources.lock.json`.
2. **Inventory by parser, with no model involved.** A script parses every file (syntax trees for code, JSON for definitions; nothing is executed) and lists every document type and field, every function with its line range, every place the code refuses an operation, every test and every event hook.
3. **Package.** Every in-scope logic file is assigned to exactly one package. Each package gets a checklist: its files, functions, refusal sites, document types and tests.
4. **Digest.** An AI agent reads the package and writes one rule per behaviour, with citations, plus a chapter explaining the area.
5. **Check mechanically.** A script verifies every rule and the coverage of the checklist (next section). The agent must reach a pass before it finishes.
6. **Audit independently.** A second agent, which did not write the rules, is given a seeded random sample. It re-reads the cited code and gives a verdict on each sampled rule. It also reads a few whole functions line by line and lists every behaviour no rule captures.
7. **Line-by-line pass.** The package is split into chunks of roughly 1,300 to 3,000 lines. Each chunk is re-read slowly against its rules by a separate agent, which rewrites what is wrong, adds what is missing and deals with every audit finding. Chunks are merged and checked again.
8. **Audit again** on rules that were not in an earlier sample.

Steps 4 to 8 were carried out partly by OpenAI Codex and partly by Claude subagents. The status page shows how far each package has gone.

## What the script checks

| Check | A rule or package fails when |
|---|---|
| Citation | A cited file, function or line range does not exist at the pinned commit, a range is longer than 150 lines, or an anchor token is not in the range |
| Evidence binding | A number, a code-like constant or a field, setting or function name used in the rule text does not appear in the lines the rule cites |
| Refusals | The cited lines contain more places where the operation is refused than the rule lists |
| Granularity | A heavily branched function is described by too few rules |
| Function coverage | A non-trivial function in the package is cited by no rule and has no stated reason for being left out |
| Refusal coverage | A place where the code refuses an operation is inside no rule's cited lines |
| Entity coverage | A document type defined in the package is mentioned by no rule and not in the chapter |
| Chapter links | The chapter refers to a rule that does not exist |
| Copying | Rule text reproduces a run of the cited source |

## What the checks establish, and what they do not

| Check | Establishes | Does not establish |
|---|---|---|
| Mechanical checks | Each rule is about real code at a known commit, the specific values it states are in that code, and every function and refusal site is accounted for | That the rule describes the code correctly, or that every behaviour inside a function was captured |
| Audit of sampled rules | For the sample, whether a careful second reader agrees | Anything certain about rules outside the sample: it gives an error rate, not a guarantee |
| Whole-function audit | For the sampled functions, how many behaviours no rule captures | That unsampled functions are complete |
| Tests cited | That the original authors tested the behaviour | That the tests pass: they were not run |

## What the audits found

The first audits were sobering and are the reason step 7 exists.

- After the first digest, auditors judged roughly **6 in 10** sampled rules fully faithful. Most of the rest were correct but left out something an implementer needs: rounding at an intermediate step, a setting that switches the behaviour, a side effect on child rows, a second caller. A few in every hundred stated something the code does not do.
- In whole-function checks, about **1 behaviour in 6** was captured by no rule.
- A first correction pass, driven by the audit findings, removed the outright inaccuracies in a fresh sample but still left about 1 behaviour in 10 unstated.
- After the line-by-line pass on the first package to receive it (general ledger), a fresh sample came back with **26 of 30** rules fully faithful and no missing behaviour in four whole functions.

**Those two sets of numbers cannot be compared.** The auditor changed between the rounds, from Codex to a Claude subagent, and the two do not hold the same standard. In a calibration run the new auditor re-judged 64 rules of the GSTR-1 package that the old one had already judged:

| | Old auditor (Codex) | New auditor (Claude Sonnet) |
|---|---|---|
| Fully faithful | 39 of 64 | 59 of 64 |
| Incomplete | 21 | 5 |
| Inaccurate | 4 | 0 |
| Behaviours missed in six whole functions | 16 of 71 | 3 |

They agreed on 40 rules. The old auditor marks a rule down when its trigger does not list every caller, when a helper's behaviour is named but not explained, or when an unhandled error path is not mentioned. The new one mostly checks the statement against the cited lines. Three of the four rules the old auditor called inaccurate were re-read by hand: in each, the statement matched the code, and the objection was to an imprecise trigger or an unmentioned failure on malformed input.

So the honest reading is a range. By the lenient standard about 9 rules in 10 are faithful before the line-by-line pass. By the strict one about 6 in 10 are, and the strict auditor's findings are real omissions that matter to someone re-implementing the behaviour. The line-by-line pass added roughly a quarter more rules to the general ledger package, which is the clearest sign of how much the first pass left out.

Per-package numbers are on the status page. A package that has not had the line-by-line pass should be read with the first-audit numbers in mind.

## The line-by-line re-read

The audits above showed that first-pass rules were often incomplete. The core packages were therefore re-read in full: each package was cut into chunks of about 1,300 lines, and for each chunk an agent compared every existing rule with the lines it cites, then read every function from first line to last and wrote rules for behaviour no rule stated. The chunks were merged, a final step consolidated duplicate rules and brought the chapter into line, and the script checks were run again.

| | |
|---|---:|
| Packages re-read and finalised | 27 (first re-read; 17 more followed, see below) |
| Chunks | 137 |
| Existing rules checked | about 10,200 |
| Left unchanged | about 5,300 |
| Revised | about 4,800 |
| Added | about 690 |
| Dropped as duplicates or merged within a chunk | about 150 |
| Removed in the final consolidation | 39 |

The figures are approximate: a few chunks were re-read twice after a first attempt proved shallow, and for those the comparison is with the first attempt.

What the re-read established, and what it did not:

- **Every chunk passes the script checks** after revision, including full coverage of functions and refusals.
- **Revisions add content.** Where a lane revised most of a chunk, the revised rules were measured against the old ones: unique text grew in every case checked and no rule lost a substantial part of its content.
- **Agents report their own gaps.** Almost every lane said it had not re-opened the tests that rules cite, and many said helpers outside their chunk or framework internals were read only as far as a rule depended on them. Three times an agent reported a slip of its own; each was checked against the code and corrected by hand.
- **Chunks overlap.** A pass sees only its own chunk, so it sometimes added a rule for behaviour another chunk's rule already stated. Later lanes were told to check the whole package first, and each final step now judges every candidate pair: of 203 pairs judged, 26 were the same behaviour and were folded together, 75 were a proper refinement and 102 were different behaviours. The ten packages finalised before this was noticed were consolidated afterwards in the same way (74 rules folded together), and every removal was compared with the rule it was folded into; two kept rules had lost a detail and were repaired by hand.
- **The orchestrating model hand-checked a small sample**: about twenty functions, each read whole and compared with every rule citing it. Those in re-read packages were accurate; one in a package that was not re-read was accurate but left out a rounding default and a returned value. The record is in `research/kb/audits/_orchestrator-spot-checks.md`.
- **An independent audit was run after the re-read** on thirteen core packages; see the next section.
- **Suspected defects in the source are kept as open questions**, not smoothed over. Example: at quarter end the GSTR-1 code appears to set aside the invoices that were *not* filed in the two earlier months, the reverse of what its own naming implies.

## The audit after the re-read

Once the re-read was finished, thirteen core packages were audited again by an independent agent that had not written the rules: general ledger, accounts controller, sales invoice, purchase invoice and journal, payments, stock ledger, stock entry, salary slip, payroll run and tax, GST on transactions, e-invoice and e-way bill, GSTR-1, and GSTR-3B with input service distribution. For each package the auditor received a fresh random sample of 30 rules that no earlier audit had seen, and 4 whole functions to read line by line and compare with every rule that cites them.

| | |
|---|---:|
| Sampled rules | 390 |
| Judged fully faithful | 347 (89%) |
| Not faithful, high severity | 2 |
| Not faithful, medium severity | 10 |
| Not faithful, low severity | 31 |
| Behaviours found in whole-function checks | 430 |
| Of those, stated by no rule | 7 (under 2%) |

Before the re-read, the strict auditor judged about 6 in 10 first-pass rules fully faithful and found about 1 behaviour in 6 missing. The two rounds used different auditing models, so the comparison is indicative, not exact.

Every finding was then given to a separate agent with the instruction to read the code before changing anything, since the auditor can be wrong. It corrected 292 rules, extended 9 with behaviour that had been missing, and disputed 0. Of those changes, 52 came from sampled findings and 254 from sweeps for the same kind of mistake in rules the audit had not sampled, for example rules about collapsible form sections that had read the framework setting backwards, and rules that described a step without the condition that gates it. Most sweep changes add a missing condition or a reference to the rule that states it. The sweeps were screened by pattern and were not exhaustive; the agents said so.

The orchestrating model checked the result: every corrected package passes the script checks, no rule was removed or shortened without a stated reason, no rule refers to an id that does not exist, and the two high-severity corrections (the amount filled on a payment form, and when an asset purchase is booked) were read against the code and are right.

What this does not establish: 11% of sampled rules in these packages still had something wrong or missing before correction, and unsampled rules will have a similar rate of low-severity gaps. The 14 packages of this first re-read that were outside the audit have no audit after it.

## The second read of the business-logic packages

The first re-read covered 27 core packages. Seventeen more were then given the same treatment, because the domain specifications are built on them: the three manufacturing packages, buying, the two selling packages, subcontracting, fixed assets, projects, the remaining stock documents, the smaller shared controllers, budgets and recurring billing, the remaining accounting documents, recruitment and appraisal, and the three remaining India packages (setup and constants, GST reports, and income tax, audit trail and other modules).

| | |
|---|---:|
| Packages re-read and finalised | 17 (146,472 lines of code) |
| Rules before | 5,794 |
| Revised | 2,248 (39%) |
| Added | 331 |
| Folded into another rule as duplicates | 104 |
| Rules after | 6,021 |

All 17 were then audited by an independent agent, 30 freshly sampled rules and 4 whole functions per package:

| | |
|---|---:|
| Sampled rules | 510 |
| Judged fully faithful | 464 (91%) |
| Not faithful, high severity | 0 |
| Not faithful, medium severity | 15 |
| Not faithful, low severity | 31 |
| Whole functions read | 68 |
| Behaviours in those functions stated by no rule | 5 |

A separate agent then decided every finding from the code. It corrected 281 rules and added 5 missing behaviours; it disputed none. 52 of those changes came from sampled findings and 234 from sweeps for the same kind of mistake elsewhere in the package. 145 of the sweep changes are in the fixed assets package, where the auditor found the rules accurate but written so tersely that they were hard to follow; they were rewritten as plain sentences, and a script confirmed that no field name or number was lost in the rewrite, apart from one identifier that the new wording replaces with a description.

The orchestrating model checked the result as before: every package passes the script checks, no rule was removed, no rule refers to an id that does not exist, and seven functions and corrections were read by hand against the code (recorded in `research/kb/audits/_orchestrator-spot-checks.md`).

After this, 44 of the 62 packages have had a full line-by-line re-read and 18 have not: the report packages for accounts, stock and HR, company setup, CRM, support, the framework packages, lending and payment gateways. The audit of the second read used the more lenient of the two auditing models described above, so its 91% is comparable with the 89% of the first re-read audit, not with the strict figures before it.

## From rules to domain specifications

The rules say what the source code does. The [domain specifications](/domain-specs/) say what our system must do, one numbered requirement at a time, each citing the rules it rests on. They were written by AI agents from the rule records, extended until the important rules were covered, audited on a random sample by an agent that had not written them, then verified requirement by requirement against every cited rule, and audited again on a fresh sample. The figures for each step are on the [section index](/domain-specs/).

Two findings from that work are worth knowing:

- **A summary drifts from its source.** In the first audit, about 1 requirement in 3 differed from its rules in some detail, usually a dropped condition or a rule about one document type stated for several. In the full verification, requirements that restate one or a few rules needed a correction or an addition about 1 time in 6; requirements that summarise many rules needed one about 1 time in 2.
- **A specification goes stale when its rules are corrected.** After the second read, every requirement that cites a revised rule was checked again: 292 of 401 needed a correction or an addition, most often a condition or boundary that the rule now states. The explanatory sections needed far less: 32 of 317 lines.
- **"Not addressed" is the hardest claim to get right.** In the gap analysis, most first-draft rows overstated what the finance core leaves out, because the author had not read every page. Each row was re-checked against all the finance core pages.

## Limits

- **AI wrote it and AI audited it.** No accountant, tax professional or ERPNext maintainer has reviewed any of it.
- **Nothing was executed.** Behaviour that only appears at run time (database defaults, framework hooks added by site configuration, race conditions) is described only where the code makes it visible.
- **One commit.** The projects change weekly. A rule is true of the pinned commit and may not be true of the version you have.
- **Scope.** Tests, data-migration patches, translations, demo data and installation fixtures were inventoried but not digested, apart from being cited as evidence. Framework code was digested only where the applications depend on it for business outcomes.
- **Statutory content.** Where the code embeds Indian tax rules, the rule records what the code does, not what the law currently says. Rates and thresholds must come from the notified text.
- **The audit standard is strict but fallible.** Auditors sometimes disagree with each other, and a rule judged faithful can still be wrong.

## Using it to build

For an engineer or a coding agent implementing an area:

1. Read the chapter to get the entities, flows and settings.
2. Pull the package's rules from `research/kb/rules/<package>.jsonl`. Group them by `applies_to` and `trigger` to get, for each document and event, the ordered list of validations, calculations, postings and state changes.
3. Treat each rule as a requirement with a citation. Where the stakes are high (money, tax, stock valuation), open the cited lines and confirm before coding. The cited tests are ready-made acceptance cases.
4. Read the porting notes. They flag where the original relies on its framework: document status and event order, implicit transactions, row locks, background queues, cached settings, naming series. Those are the places a new architecture must make an explicit decision.
5. Decide deliberately what not to copy. The rules record what the code does, including workarounds and legacy switches. This specification's own design pages say what the new system should do.

## Reproduce

```bash
research/kb/_tools/fetch_sources.sh                      # clone the pinned commits
python3 -I research/kb/_tools/extract_inventory.py       # parser inventory
python3 -I research/kb/_tools/build_packages.py          # packages and checklists
python3 -I research/kb/_tools/verify_rules.py E-ACC-GL   # mechanical checks for one package
python3 -I research/kb/_tools/build_audit_sample.py E-ACC-GL 3   # redraw an audit sample
python3 -I research/kb/_tools/build_docs.py              # regenerate these pages
```

The instructions given to the digesting, auditing and line-by-line agents are in `research/kb/_prompts/`.
