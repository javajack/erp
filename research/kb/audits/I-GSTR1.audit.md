# I-GSTR1 business rule audit

26 December 2026 · Round 1 · India Compliance at `e5fa881547471e1e668e6c1298310ec408e62948`

The sample contains 64 of 275 rules, 245 source ranges, six function reviews and no dispositions. I inspected the pinned text, including cited ERPNext and Frappe dependencies. I did not run or import the source. These counts describe the sample only.

## Rule verdicts

| Verdict | High | Medium | Low | None | Total |
|---|---:|---:|---:|---:|---:|
| faithful | 0 | 0 | 0 | 39 | 39 |
| incomplete | 5 | 15 | 1 | 0 | 21 |
| inaccurate | 0 | 1 | 3 | 0 | 4 |
| wrong-citation | 0 | 0 | 0 | 0 | 0 |
| Total | 5 | 16 | 4 | 39 | 64 |

I assessed each sampled record independently. A separate rule may document a missing step. I identify those overlaps below so a correction can point to an existing rule. Shared framework rounding follows rules 005–006 unless a local calculation specifies another method.

## High-severity findings

### I-GSTR1-048 · Sign and distribute advances

**Incomplete · High**

gstr_1_books_map.py 335–363 supports the sign, rate and distribution, but 513–544 changes the shared business filter, requires company Output accounts and selects distinct 11A and 11B queries. utils/__init__.py 785–815 throws for missing company or configuration. gstr_1_data.py 1021–1022 and 1081–1088 use those accounts in selection. Rule 047 documents the query selection separately.

Using the wrong accounts can change which advances enter the return. A missing configuration can stop preparation entirely.

**Corrected rule**

Set the business filter and require the company’s Output accounts from GST Settings. Fail if company or configuration is missing. Use 11A for Advances with positive sign and 11B otherwise with negative sign and a reference field. Retain payment identity, party, date and place, adding a truthy reference. Group by place and floating whole rate rounded ties-to-even from tax divided by taxable value times 100, without a zero guard. Sign taxable value and cess. For matching two-character prefixes halve signed tax into CGST and SGST without rounding, otherwise assign it all to IGST. Zero unused components.

### I-GSTR1-090 · Render portal summary hierarchy

**Incomplete · High**

summary.py 185–197 accumulates amended parent amounts before testing whether a present base is empty. Lines 218–227 can append an additional liability row included in both totals. The rule omits that effect from its hierarchy. Rule 091 covers it separately. Lines 207–215 set inclusion flags on children for later totals.

Omitting the closing row can leave amended tax out of the displayed liability, even when the base parent is suppressed.

**Corrected rule**

Build the last-description index and visit categories in configured order. For each present parent accumulate its amended count, taxable amount and four taxes before skipping zero parents. Emit nonzero parents and children at depths zero and one. Mark children with HSN, documents and section 52 excluded from both totals and registered reverse charge and section 9(5) excluded from tax alone. If the six accumulated fields sum to a nonzero amount at two places, append a top-level net amendment row with both inclusion flags true and displayed count zero.

### I-GSTR1-226 · Balance rounding losses in account currency

**Incomplete · High**

The signs, cess priority and strict net test match gstr_1.js 627–632 and 661–711. The formula’s no-extra-rounding description holds only in that client calculation. The cited gstr_1_books_map.py 379–394 uses currency precision with fallback two before display. journal_entry.py 1171–1219 filters and rounds movements again. gstr_1.py 361–403 also requires a Round Off account even when the net would be zero.

Treating the proposed amounts as final postings can produce a different ledger balance or a proposal the application would suppress.

**Corrected rule**

Map residuals to document fields and round to configured currency precision or two. Require journal permission, Output accounts and a Round Off account. From the first row skip taxable value, false amounts and unmapped taxes. Route IGST, CGST and SGST to their respective Output accounts. Use regular cess before non-ad valorem. Debit positive and credit absolute negative residuals. Skip an empty suggestion and offset a strictly nonzero signed net without further client rounding. Save first and submit only for auto-submit equal to one. Ordinary GL rows require company-side movement and apply field precision to company and account amounts. Use account amounts for matching transaction currency or divide rounded company amounts by the transaction rate. Cancellation swaps sides.

### I-GSTR1-245 · Poll action status on a fixed schedule

**Incomplete · High**

gstr_1.js 2333–2344 and 2461–2473 support the delays and extra retry. The same cited block at 2475–2503 also drives filing preparation, error display, reset reload and notifications. Calling these ordinary handling leaves those transitions unspecified. Rule 246 covers them separately.

A successful upload must advance to filing preparation. Treating a successful response as the end of polling can leave filing unfinished.

**Corrected rule**

Poll with captured filters and delays of 2, 3, 15, 30, 60, 120, 300, 600 and 720 seconds, using zero initially on resume. A false status exits with controls disabled. IP recurses through one extra undefined delay. Upload P immediately proceeds to filing preparation and returns. Upload PE activates errors. For every result that reaches the next step, reenable controls, throw the report message on ER, regenerate and reload after reset, and process proceed responses as upload for notifications. Limit the final alert to the matching route and period.

### I-GSTR1-250 · Reverse the linked journal independently

**Incomplete · High**

journal_entry.py 309–334 and 1254–1275 also invoke withholding cancellation and cancellation of linked exchange gain or loss journals. general_ledger.py 756–775 checks the accounting period against original entries but uses the effective reversal date for freezing and closing. Lines 160–191 and 849–899 specify exceptions and inclusive cutoffs. The rule omits these distinctions and the cancellation remark at 836.

Using the cancellation date for every check can allow reversal of a journal whose original accounting period is closed.

**Corrected rule**

For a submitted journal with a GL map, cancel payment-ledger effects. Check the original accounting period and its exempt role. Use the reversal date, normally today for immutable books under Accounts Settings or the original date otherwise, for freeze and closing checks. Through the freeze date require the allowed role and reject Administrator. Reject dates through the latest submitted closing period and opening entries with a submitted close. For full mutable cancellation mark originals by name or voucher and reversals cancelled. Immutable reversals stay active without marking originals. Swap all three currency pairs for nonzero company or account movements and record the cancellation remark. Cancel linked exchange gain or loss journals and run withholding cancellation.

## Patterns

The most consequential omissions occur where one function hands work to another. The caller requests deletion for uploads, but the exporter can disable it and include uploaded entries (209). A failed generation can subsequently mark books current and notify the user (145). The journal dialog can display a different explanation from the one the server saves (227).

Several records combine stages under a single trigger. Dropping an incoming flag does not run date or place conversion (058). Readers and writers use different item helpers (060), and mapper initialization only prepares the state lookup (092).

Input shape affects the result. Unknown numeric document natures fail when constructing a key (081). A missing HSN unit can have a fallback in the grouping key while the row still lacks a unit (084). A session expiry or key without a token does not enter the credential writer (255).

## Function coverage

Each count groups repeated field assignments with the same purpose. The JSONL notes list the checks, calculations and effects examined. Each gap below is a group of related details absent from the specified rule IDs.

| Function | Compared rules | Behaviours | Gap groups |
|---|---|---:|---:|
| `process_gstr_1_returns_info` | I-GSTR1-110, I-GSTR1-111 | 11 | 2 |
| `auto_refresh_authtoken` | I-GSTR1-125, I-GSTR1-254 | 15 | 2 |
| `get_journal_entries` | I-GSTR1-184 | 14 | 2 |
| `BooksDataMapper.process_data_for_b2cs` | I-GSTR1-042 | 10 | 4 |
| `GSTR1DocumentIssuedSummary.seperate_data_by_nature_of_document` | I-GSTR1-030 | 11 | 3 |
| `perform_gstr1_action` | I-GSTR1-180 | 10 | 3 |

The most important gaps for implementation are the quarter-end date expansion in journal suggestions, the effective permissions and settings for server-generated uploads, and the distinction between a qualifying renewal credential and the credential actually loaded. Function gaps are separate from the rule verdict counts.
