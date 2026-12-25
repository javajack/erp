You are reviewing a specification for factual consistency against a research evidence base. This is a read-and-report task: do NOT edit any file under docs/. You may create files only under research/deep/validation/. Do NOT browse the web.

CONTEXT
docs/src/content/docs/ holds a specification (Astro Starlight Markdown) for an accounting and finance platform for Indian small and medium businesses. The pages under core/, workflows/, multi-entity/, compliance/, ai/, adaptability/, platform/, product/, roadmap/ and start/ were written by a designer drawing on research notes. The research evidence is in research/deep/claims/*.jsonl (id, claim, value, effective_date, source_url, quote, confidence) with summaries in research/deep/*.md. An independent audit produced research/deep/validation/*.audit.jsonl (id, verdict, note, correction). Today's date is 26 December 2026.

TASK
1. Read every spec page in the folders listed above (not evidence/).
2. Extract every statement of external fact: a number, rate, threshold, date, deadline, section or rule reference, form name, product capability, protocol behaviour, statistic, or a claim about what the law requires or what a competitor does. Ignore design decisions (what the platform will do) and requirement tables.
3. For each such statement find the matching claim(s) in the ledgers. Classify:
   - SUPPORTED: matches a claim (cite the id).
   - CONTRADICTED: conflicts with a claim, or relies on a claim the audit marked wrong or outdated, or uses the broader wording of a claim the audit marked claim_overstated where the difference matters. Give the correct statement.
   - UNSUPPORTED: no matching claim found in any ledger. These came from the designer's own knowledge and need a source or removal.
   - CITED-ID PROBLEM: the page cites a claim id that does not exist or whose claim is about something else.
4. Also check accounting sanity of core/posting-rule-catalogue.md: for every rule row J001 to J163 check that the debit and credit sides describe a journal that can balance and that the direction of each leg is correct for the event described (for example an expense accrual debits expense and credits a liability). Report any row whose direction looks wrong or which cannot balance, with reasoning. Check core/chart-of-accounts.md for accounts whose type or normal balance looks wrong.

OUTPUT
Write research/deep/validation/spec-consistency.md with:
- A summary table: counts of SUPPORTED, CONTRADICTED, UNSUPPORTED, CITED-ID PROBLEM per spec section.
- A table of every CONTRADICTED item: file, line number, the statement as written, the claim id, the corrected statement.
- A table of every UNSUPPORTED item: file, line number, the statement, and whether it is high stakes (drives tax, filing, deadlines or money) or low stakes.
- A table of every CITED-ID PROBLEM.
- A table of posting-rule and chart findings.
Also write research/deep/validation/spec-consistency.jsonl with one object per CONTRADICTED, UNSUPPORTED or CITED-ID item: {file, line, kind, statement, claim_id, correction, stakes}.
Be thorough and sceptical. Do not pad with SUPPORTED rows; list only counts for those.

Reply with ONLY the JSON verdict {status, summary, artifacts, checks}.