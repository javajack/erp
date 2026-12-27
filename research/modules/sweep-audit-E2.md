# Sweep audit E2: SEC2 records not covered by the earlier sample

Date: 27 December 2026. Records: the 46 named records in sweep-SEC2.jsonl.

## Counts

- Records sampled: 46
- ok: 41
- problem: 5 (case right 2, law unchanged 2, matches 1)
- fixed: 5

## Problems

- SWEEP-SEC2-1 (matches): pharmacy R-058, restaurant R-054 and travel R-028 omitted the legal consequence the record promises. Added.
- SWEEP-SEC2-15 (law unchanged): clinics R-051 had gained an [India] marker that narrows its scope and is not in the record. Removed.
- SWEEP-SEC2-21 (case right): reducing caution money or a security deposit was at warn. It is money held for a student, so F10 gives ask for a reason. Page, record and register updated.
- SWEEP-SEC2-60 (law unchanged): the valuation option "locked for the year" had become only a default. The warning now says the option is taken for the whole financial year. No claim id on the page sources this rule; it restates the old wording.
- SWEEP-SEC2-61 (case right): moving a patient deposit to income without a bill was at warn. It is money held for a patient, so F10 gives ask for a reason. Page, record and register updated.

## Firm points

No sampled change lets a matched or identical event count twice, unbalances a journal, edits posted history, bypasses access rights or invents an outside answer.

## Not settled (owner to decide)

1. SWEEP-SEC2-13: billing above the ceiling price or MRP stays at warn (clinics R-055, pharmacy R-016 and R-017). It could be read as a check that protects a patient (F10). The retail sector page also uses warn for MRP.

## Coverage

- The diff against 5351d26 of the five SEC2 pages was read in full, with one line of context. The pages themselves were not read in full.
- A script comparing claim ids, rupee amounts, percentages, years, section, rule and form numbers before and after shows no difference on any of the five pages. No hunk outside the sample was found to alter a statement of law.
- check_page.py returns OK on the five pages (with claims files) and on the flexibility register.
