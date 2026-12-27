# Sweep audit C: workflows and platform

Date: 27 December 2026. Records: sweep-WF.jsonl and sweep-PLT.jsonl, every 3rd record from the 2nd, plus every kept record.

## Counts

- Records sampled: 20
- ok: 15
- problem: 5 (firm point 1, level wording 1, level and case 1, wrong kept 1, page against module 1)
- fixed: 5

## Problems

- SWEEP-WF-11 (level wording): finance-routines said open items never stop a filing, although the entity may raise the check to stop (F2); reworded as the default.
- SWEEP-WF-14 (firm point): Four places in purchase-scenarios let a matched event be counted twice at warn; matched events now count once, look-alikes stay at warn.
- SWEEP-PLT-5 (level and case): Trade parity gave warn for expired batches while SEC-PHA-R-014 sets ask for a reason for pharmacy; added, case h to c.
- SWEEP-PLT-10 (case (wrong kept)): Duplicate barcode breaks none of the five firm points; now a check at ask for a reason. Not kept.
- SWEEP-PLT-11 (matches): Parity row said one live slip only, but the module also allows off-cycle slips; row, record and coverage counts corrected.

## Found outside the sample and fixed

- SWEEP-WF-12, purchase-scenarios P38: a new, unsourced statement that the portal will not accept a set-off below zero; reworded to say the user is told where the portal would refuse it.
- SWEEP-WF-15, sales-scenarios advances: applying more than the unapplied balance used one receipt twice; now capped at warn, as open items does for over-allocation.
- SWEEP-WF-18, purchase-scenarios P27: allowed the same credit to be distributed and claimed directly; now counted once.

## Not settled

- WF-26 and PLT-8: payment maker-checker, separate vendor editor and payment approver, and bank-change review remain mandatory. The owner may prefer these as approvals an entity can switch off.
- PLT-12: who may release a Controller agent hold is not stated.
- PLT-10: domain-specs/inventory-core-2 INV-R-011 still says a duplicate barcode is refused (generated page describing the source system; not edited).

## Coverage

The git diff from 5351d26 was read in full for every page named in the two record files that had changes. reporting.md, agent-model.md and built-in-agents.md had no diff; only the sections behind their kept records were searched and read. In books-and-registers.md only the tagged hunks were read; its full diff was not.
