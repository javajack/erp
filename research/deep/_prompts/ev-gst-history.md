You are writing evidence pages for a documentation site (Astro Starlight, plain Markdown). Work only from the files named below. Do NOT browse the web and do NOT add facts from memory: every statement must trace to a claim id in the claims ledger.

CONTEXT
The site specifies an AI-first, API- and MCP-driven accounting and finance platform for Indian small and medium businesses (multi-branch, multi-company; inventory and operational modules are out of scope). The research notes were compiled earlier, each claim with a source URL and verbatim quote. A script checked the quotes against the live pages, and an independent audit then reviewed the failures and a sample. Today's date is 26 December 2026.

PAGES TO WRITE
- docs/src/content/docs/evidence/gst-rules.md  (title: "GST rules", sidebar order 6)
  Source notes: research/deep/01-gst.md, research/deep/claims/01-gst.jsonl
  Machine check results: research/deep/validation/01-gst.json
  Audit results (may be absent for a topic; if absent, say so on the page): research/deep/validation/01-gst.audit.jsonl
  Must cover: registration and thresholds; supply, place and time of supply rules that drive tax determination; rate structure after the 2025 restructuring and the compensation cess timeline; tax invoice and other documents; e-invoicing (thresholds by date, 30-day limit, schema, cancellation, exemptions); e-way bill (limits, validity, state variation, 2026 changes and holds); returns (GSTR-1, 1A, 3B, 2B, IMS, annual) with due dates and locking; input tax credit conditions, blocks and reversals; reverse charge; input service distributor; composition and QRMP; exports and SEZ; TCS and TDS under GST; interest, late fees and penalties; announced 2027 changes
- docs/src/content/docs/evidence/regulatory-change-history.md  (title: "Regulatory change history", sidebar order 13)
  Source notes: research/deep/01-gst.md, research/deep/claims/01-gst.jsonl; research/deep/02-direct-tax-company-law.md, research/deep/claims/02-direct-tax-company-law.jsonl; research/deep/03-payroll-labour.md, research/deep/claims/03-payroll-labour.jsonl; research/deep/10-rules-as-code-platform-integrations.md, research/deep/claims/10-rules-as-code-platform-integrations.jsonl
  Machine check results: research/deep/validation/01-gst.json, research/deep/validation/02-direct-tax-company-law.json, research/deep/validation/03-payroll-labour.json, research/deep/validation/10-rules-as-code-platform-integrations.json
  Audit results (may be absent for a topic; if absent, say so on the page): research/deep/validation/01-gst.audit.jsonl, research/deep/validation/02-direct-tax-company-law.audit.jsonl, research/deep/validation/03-payroll-labour.audit.jsonl, research/deep/validation/10-rules-as-code-platform-integrations.audit.jsonl
  Must cover: a dated log of the historical changes recorded in the four topics (GST, direct tax and company law, payroll and labour, and how vendors shipped changes), each classified by what kind of thing changed (a rate or threshold value, a rule or condition, a document or return schema, a workflow or process step, an integration or API, a report format, a whole regime, a withdrawal or deferral), with counts by type and by year computed from the rows you classify, the notice period between announcement and effect where both dates are in the ledger, retrospective changes, deferrals and reversals, and what this history implies for system design. Put the full dated log in a details block; put the frequency tables and patterns in the body. State clearly that classification is your judgment

HOW TO USE THE AUDIT FILES
Each audit line has id, verdict, note, correction. Apply them strictly:
- verdict "wrong" or "outdated": do not repeat the original claim. Use the correction text instead, and list the item in a "Corrections applied" table at the end of the page (claim id, what was wrong, corrected statement).
- verdict "claim_overstated": use the wording of the correction, which is the narrower statement the source supports. Do not list these individually; give only their count.
- verdict "quote_missing" or "unreachable": leave the claim out of the body; list its id under "Not verified, excluded".
- Claims marked UNVERIFIED in the notes, or with confidence "low": leave out of the body, or include only in a clearly labelled "Unverified or conflicting" section.

PAGE FORMAT
- Start with YAML frontmatter exactly in this shape:
---
title: "<title>"
description: "<one sentence>"
sidebar:
  order: <n>
---
- Then a short opening paragraph (what this page establishes and how it was checked), then a "Key findings" list of 6 to 12 bullets with the most decision-relevant facts.
- Then the detail, organised under H2 and H3 headings with compact tables. Prefer tables over prose for rules, thresholds, dates, rates, features and comparisons. Keep every number, date, threshold, section reference and product name exact.
- Cite evidence inline: after each fact or table row give the claim id(s) in backticks and a Markdown link to the source, for example: (`01-123`, [CBIC notification](https://...)). In tables use a last column "Evidence" holding claim ids and one link. Use the source_url from the ledger; never invent a URL.
- Where it helps understanding, include at most two Mermaid diagrams per page in fenced code blocks with language "mermaid" (timeline, flowchart or pie are safe; avoid experimental diagram types). Keep diagram labels short and free of parentheses, quotes and colons inside node text.
- End with these sections: "Validation of this page" (counts for the topic: total claims, machine-confirmed exact or near, fetch failed, not found, audited, audit verdict counts, all computed from the json and jsonl files, not estimated), "Corrections applied", "Not verified, excluded", and "What this does not establish" (honest limits).
- Length: complete but digestible. A reader should get every rule, threshold, date and comparison that matters for building the product, without the full raw ledger. Target 500 to 1200 lines per page depending on topic size. Large reference tables (for example state-by-state rows, the full feature matrix, the full change log) should be included in full inside a <details><summary>…</summary> block with a blank line after the summary tag and before the closing tag.
- Plain Markdown only (file extension .md). No JSX, no imports. Escape pipe characters inside table cells as \|. Do not use curly braces outside code. Write a literal less-than sign followed by a number as "under" or "below" in words, to avoid HTML parsing problems.
- Writing style: plain, direct English for a mixed audience of founders, accountants and engineers. Define an acronym at first use. No marketing language. No em dashes; use commas, colons or parentheses.
- Links to other pages of the site are allowed only to these paths: /product/capability-map/, /product/disruption-thesis/, /core/tax-engine/, /compliance/gst/, /compliance/withholding-tax/, /compliance/company-law-and-entities/, /compliance/payroll-statutory/, /compliance/calendar/, /multi-entity/patterns/, /adaptability/regulatory-change-model/, /adaptability/rule-packs/, /ai/mcp-server/, /ai/api-design/, /platform/integrations/, /platform/security-and-privacy/, /evidence/validation-report/.

SELF-CHECK BEFORE FINISHING (write a small script if useful)
1. Every claim id cited on a page exists in the ledger for that topic.
2. No claim with audit verdict wrong, outdated, quote_missing or unreachable is used in its original form.
3. Every URL on the page appears as a source_url in the ledger.
4. Frontmatter parses as YAML; tables have consistent column counts; every Mermaid block and details block is closed.
5. Validation counts match the json and jsonl files.

Write only the page files listed above. Do not modify any other file. Reply with ONLY the JSON verdict {status, summary, artifacts, checks}.