You are correcting a specification so that it agrees with its evidence base. Today's date is 26 December 2026.

INPUTS
- Spec pages: docs/src/content/docs/ (Astro Starlight Markdown).
- Review findings: research/deep/validation/spec-consistency.md and spec-consistency.jsonl (one object per finding: file, line, kind, statement, claim_id, correction, stakes). Line numbers may have drifted slightly; locate each statement by its text.
- Evidence: research/deep/claims/*.jsonl (id, claim, value, effective_date, source_url, source_type, quote, confidence) and audit verdicts research/deep/validation/*.audit.jsonl.

DO NOT TOUCH
- Anything under docs/src/content/docs/evidence/.
- docs/src/content/docs/workflows/sales-scenarios.md and purchase-scenarios.md (another task is writing them).
- Findings about the table-stakes count in product/disruption-thesis.md and product/capability-map.md (already handled; skip those findings, but do apply the other findings in those files).
- Frontmatter, requirement tables' ids, page structure, Mermaid diagrams (unless a finding is inside one).

TASKS
1. CONTRADICTED findings (all of them, both stakes): edit the statement so it agrees with the correction. Change as few words as possible, keep the page's plain style and table shape, keep it short. Where the correction adds a necessary condition, add it. Do not paste the reviewer's sentence verbatim if it reads as an instruction; write it as a statement of fact or of platform behaviour.
2. CITED-ID PROBLEM findings: replace the claim ids with the correct ones given.
3. UNSUPPORTED findings with stakes "high": for each, in this order:
   a. Look again for a supporting claim in any ledger (including research/deep/claims/11-ar-ap-scenarios.jsonl if it exists). If found, add the claim id to the page's Evidence section or inline in backticks.
   b. Otherwise research it on the live web, preferring primary sources (cbic-gst.gov.in, gstcouncil.gov.in, gst.gov.in, incometax.gov.in, incometaxindia.gov.in, egazette.gov.in, indiacode.nic.in, mca.gov.in, msme.gov.in, rbi.org.in, npci.org.in, icai.org, meity.gov.in). Open the page and copy a verbatim contiguous quote of 15 to 60 words that carries every number, date and condition in the claim. Add it as a new line in research/deep/claims/12-spec-gaps.jsonl (same fields; ids 12-001 onward; confidence high for primary, medium for secondary), then cite the id on the page. If the source shows the statement is wrong or too broad, correct the statement.
   c. If it cannot be verified in reasonable effort, reword the statement so it no longer asserts the fact (for example make it an explicit design assumption, or add "to be confirmed from the notified text"), and list it as unresolved in the change log.
   d. If the statement is in truth a design decision about platform behaviour and not an external fact, leave it and say so in the change log.
   Findings in roadmap/verify-before-build.md describe doubts found by web spot-checks; for those, keep the doubt but correct any mis-description of what the ledger holds.
4. UNSUPPORTED findings with stakes "low": leave the text; no action.
5. Posting rules and chart (section "Posting rules and chart of accounts" in spec-consistency.md): apply each finding.
   - In core/posting-rule-catalogue.md amend the affected rows (J004, J019, J020, J023 to J025, J026 to J028, J031, J080, J115, J116, J121) so the event, gate, debit and credit columns state the entry unambiguously and can clear, keeping the six-column table shape. Add a short section "Review notes" before "How rules are extended" that explains each amendment in one or two sentences with a small numeric check.
   - In core/chart-of-accounts.md rename the A099 account so it cannot be read as loan principal, fix the E187 and E188 gross-versus-net wording, and add a rule under "Rules the chart enforces" that reserves for translation and other comprehensive income, inventory-change accounts and reconciliation-difference accounts may carry either sign.
   - In core/open-items.md correct the supplier credit note description.
6. Write research/deep/validation/spec-fixes.md: a table of every change made (file, finding kind, before, after, basis: claim id or new claim id), a list of findings left unresolved with the reason, and counts by kind.

QUALITY RULES
Plain Markdown. No em dashes. Do not use curly braces outside code. Escape pipes inside table cells. Keep tables well formed. Do not introduce any new tax or legal fact that lacks a claim id. After editing, re-read each edited table to check column counts, and check that the new JSONL parses.

Reply with ONLY the JSON verdict {status, summary, artifacts, checks}.