# Sweep audit D: workflow records not covered by audit C

Date: 27 December 2026. Records: the 15 named records in sweep-WF.jsonl.

## Counts

- Records sampled: 15
- ok: 8 (WF-1, 3, 4, 6, 7, 10, 16, 21)
- problem: 7 (firm point 5, matches 1, level wording 1)
- fixed: 7

## Problems

- SWEEP-WF-12 (firm point): purchase P08 let the same tax sit in the depreciation base and in credit at warn. Now one or the other; going on moves it by a new entry. Also added the consequence shown to P18 and RPT-R-005 and fixed a sentence in P38.
- SWEEP-WF-15 (firm point): sales S11 let tax be reversed beyond the original less prior notes, while sales and receivables caps it. Tax now capped; the check stays at ask for a reason.
- SWEEP-WF-18 (firm point): purchase P27 let distribution exceed the pool, and P33 let a valuation journal repeat the invoice tax, both at warn. Allocation now capped; tax never posted again.
- SWEEP-WF-19 (firm point): sales S31 and open items turned a collected charge's money into customer credit without saying the charge is cancelled or credited, so it counted twice. Fixed on both.
- SWEEP-WF-22 (firm point): purchase P05 allowed a claim before the duplicate search passed, with no bar on claiming one credit twice. Bar added. P09 now says the exception and attachment are optional.
- SWEEP-WF-13 (level wording): purchase P04 raised an exception with no level. Level warn stated.
- SWEEP-WF-9 (matches): the expenses table, flowchart and finance routines read as if approval were opt-in. Reworded as on by default. The decision itself is unchanged.

Record lines updated for WF-12, 15, 18, 19 and 22.

## Outside the sample

- No amount, rate, claim id, section number or form name differs from commit 5351d26 on the pages of the sampled records (compared by script), and no hunk read altered a statement of law.
- RPT-R-005 in financial-statements carries the WF-12 tag, but the WF-12 record names only sales-scenarios.

## Not settled

- core/chart-of-accounts (not a sampled page): the manufacturing overlay now defaults overhead to workstation rates, with normal capacity as the alternative [decision MFG-4]. The accounting standard on inventories may require normal capacity for fixed overhead. Not checked.

## Checks and coverage

check_page is OK on every edited page except sales-scenarios and purchase-scenarios, which fail only on front matter (predates today). financial-statements was run with its claims file. The diff from 5351d26 was read in full for the pages of the sampled records, including core/open-items, and for reports/books-and-registers. core/chart-of-accounts was read in part, to check chart rule 6.
