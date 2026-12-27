# Sweep audit E6 (CMP and PLT records)

Audited 27 December 2026 against git revision 5351d26.

## Counts

- Records sampled: 29
- OK: 27
- Problems: 2 (FIRM POINTS: 2), both fixed

## Problems in sampled records

- SWEEP-CMP-5 (FIRM POINTS): Allowed the same tax amount to be taken both as credit and in the depreciation base at warn; now counted once, matching the sector and purchase-scenario pages. Fixed on the page, the register row and the record line.
- SWEEP-CMP-12 (FIRM POINTS): Rule-packs row gave every approval a default of ask for a reason, which would lower separation-of-duties approvals (access rights). Fixed on the page, the register row and the record line.

## Outside the sample (statements of law reworded by today's edits, restored)

- compliance/company-law-and-entities.md (SWEEP-CMP-2): "the method of accounting allowed" had become "the law expects"; now "the law allows".
- compliance/withholding-tax.md (SWEEP-CMP-14): treaty rate "needs" residency evidence had become "expects"; "needs" restored. The warn check is unchanged.

No figure, rate, date, section number, form name or claim id change was seen in any hunk. The parity-page totals changed with the status changes and add up.

## Left as judgement calls

- SWEEP-CMP-17: the old cash-limit row on the withholding page required a reason to override. It is now warn, as on the sector pages. Raise it to ask for a reason everywhere if the reason should stay compulsory.

## Coverage

The diffs of all pages named in the two record files, plus adaptability/regulatory-change-model.md, were read in full. ai/agent-model.md and ai/built-in-agents.md show no diff against 5351d26, so no hunk was checked there.
