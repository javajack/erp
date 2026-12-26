# Notes for the HR specification (hr.md, hr-2.md, hr-3.md, hr-4.md)

## What was read

| Source | Extent |
|---|---|
| README-synthesis.md and the task file | In full |
| Chapters H-LEAVE, H-ATTEND, H-CLAIMS-LIFECYCLE, H-RECRUIT-PERF | In full, except that one long output of the H-LEAVE chapter had its callable-method table partly cut in the middle |
| Rule records, H-LEAVE | Statements (with shortened conditions, formula and errors) of nearly all records other than data-model and naming kinds |
| Rule records, H-ATTEND | Same; the end of H-ATTEND-072 to 074 was partly cut in display (the chapter covers it) |
| Rule records, H-CLAIMS-LIFECYCLE | Statements of most behaviour records; browser and mapping rules 055 to 220 and 599 to 608 (statements cut to about 330 characters); not the checklist class (072 to 103 except a few), company setup (255 to 270) or dashboard (283 to 301) |
| Rule records, H-RECRUIT-PERF | Behaviour records, including the browser rules 157 to 263 (statements cut to about 260 characters for that range); a few data-model records |
| Data-model records | Only those opened for defaults and field facts |
| Research | Claim files 14 and 03, filtered to confirmed or high-confidence claims; the two narrative research files were not read |

Rule records were shown in a condensed form: steps, edge_cases, porting_notes, tests and open_questions fields were mostly not read record by record. Defects listed under "Do not copy" come from statements and chapter porting notes.

The traceability test hints are written from the requirements, with the first source test name of a cited rule appended where one exists. That test was not opened and may cover only part of the requirement.

## Unsure

- Permission grants are not restated; an access-control pass is needed.
- Worked examples follow the rules but were not run against code.
- HR-R-115, HR-R-122 and other "Design decision" items need product owner confirmation.
- The India statutory points come from research claims; coverage of a given employer needs legal review.
- A requirement's rule list can include rules describing source behaviour that a design decision changes.

## Found wrong or inconsistent in the knowledge base

| Item | Rules |
|---|---|
| H-ATTEND-137 excludes touching shift times while H-ATTEND-114 allows them (source behaviour, two answers) | H-ATTEND-114, H-ATTEND-137 |
| Interview reminder lead time: field default 00:15:00; the chapter scheduler table and job fallback give 01:00:00 | H-RECRUIT-PERF-068, H-RECRUIT-PERF-370 |
| Distance helper recorded in both H-LEAVE and H-ATTEND | H-LEAVE-283, H-ATTEND-072 |
| Settlement totals include salary-paid lines that the journal skips | H-CLAIMS-LIFECYCLE-229, H-CLAIMS-LIFECYCLE-232 |

No other disagreement between a rule and its chapter was noticed; this was not checked systematically. Medium-confidence rules that matter are named in each part's open questions.

## Checks

check_synthesis.py was run on all four parts and printed OK. Eleven requirements from all four parts (HR-R-011, 024, 037, 052, 105, 121, 135, 211, 244, 311, 333) were compared again with their rule records. HR-R-311 cites the server rule that checks neither acceptance nor bonus eligibility; the form-only gate was missing and is now HR-R-345.

## 2026-12-26: hr-5.md (H-CLAIMS-LIFECYCLE uncited rules)

- Read README-synthesis.md and the earlier page files of this family (traceability tables not read).
- Rule records: the 113 listed H-CLAIMS-LIFECYCLE records (all fields except tests), plus the statements of a few neighbouring records for context (071, 073, 075, 076, 085, 087, 253, 283 and others).
- Onboarding checklist rules are specified but marked not active (H-CLAIMS-LIFECYCLE-071).
- Front matter order 6 follows the task and equals that of hr.md.
- hr.md to hr-3.md still say the specification has four or fewer parts and list some of these areas as not covered; they were not edited.
