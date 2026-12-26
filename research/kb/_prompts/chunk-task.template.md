You are doing the line-by-line pass on one chunk of package <PACKAGE-ID> (<title>) in a knowledge base that describes the business logic of open-source ERP code, so that it can be re-implemented elsewhere without reading the original. Source: sources/<source>/ (read-only clone at a pinned commit). Never execute or import it. Do not use the web. Today's date is 26 December 2026.

READ FIRST: research/kb/extracted/_queue/prompts/kb-<PACKAGE-ID>.md. It defines the rule record, the style of writing and the evidence rules. All of that applies here. Only the scope and the deliverables differ, as set out below.

WHY THIS PASS EXISTS
A first pass wrote rules for the whole package at once. Independent auditors then read sampled rules and whole functions against the code. They found that about one behaviour in ten inside a function was captured by no rule, and that many rules, though correct, left out details an implementer needs. This pass re-reads a small amount of code slowly so that nothing is left out.

YOUR CHUNK (chunk 1: <n> functions, <n> lines, <n> existing rules, <n> audit findings)
- research/kb/extracted/packages/<PACKAGE-ID>/chunks/1.functions.tsv: the functions you own (path, symbol, start, end, must_cover, whitelisted, branches).
- research/kb/extracted/packages/<PACKAGE-ID>/chunks/1.rules.jsonl: the existing rules for them.
- research/kb/extracted/packages/<PACKAGE-ID>/chunks/1.audit.jsonl: the auditors' findings on some of these rules and functions (may be empty). Every finding must be dealt with.
- research/kb/rules/<PACKAGE-ID>.jsonl: the whole package's current rules, for reference only (to refer to a rule by id and to avoid duplicating one). Do not edit it.

WHAT TO DO
Work through the functions in order. For each one:
1. Read it line by line, from its first line to its last. Open every helper it calls whose result affects the outcome (any file under sources/ may be read and cited) until you can say what the helper does rather than just name it.
2. Find every place the function is called from or wired to (search sources/<source>, the hook wiring in research/kb/extracted/<source>/hooks.json, overrides in other applications under sources/, and the client scripts) so that each rule's trigger lists every way the behaviour is reached, and so that conditions imposed by callers are stated.
3. List every distinct behaviour: each guard and early exit; each calculation step with its rounding, precision and currency; each default and each coercion of missing values; each write to a field, a child row or another document; each call that changes data; each query with its filters, ordering and limits; each message and each refusal; each setting read, with its default; differences by document type or party type; what happens on returns, cancellations and amendments, and with zero, negative or missing values.
4. Compare the list with the existing rules. Rewrite any rule that is wrong or leaves something out (keep its id). Write new rules for behaviours no rule captures. Where two rules say the same thing, keep one and record the other as dropped. Copy unchanged the rules that are already right and complete.
New rules take ids <PACKAGE-ID>-901001, <PACKAGE-ID>-901002 and so on (they are renumbered when chunks are merged; refer to them by these ids meanwhile).
Do not pad. A rule is better only if it says more that is true and needed.

DELIVERABLES (create the directory)
- research/kb/deepen/<PACKAGE-ID>/1.rules.jsonl: the complete final set of rule records for this chunk: every existing rule you keep (revised or unchanged) and every new one. One JSON object per line.
- research/kb/deepen/<PACKAGE-ID>/1.dropped.jsonl: one line {"id": "...", "reason": "...", "merged_into": "id or null"} per existing rule you removed. Empty file if none.
- research/kb/deepen/<PACKAGE-ID>/1.notes.md: counts (unchanged, revised, added, dropped), how each audit finding was dealt with, and open questions.

SELF-CHECK: run  python3 -I research/kb/_tools/verify_rules.py <PACKAGE-ID> --chunk 1  and fix what it reports until it prints RESULT PASS. Do not game it.
Write nothing else. Do not edit research/kb/rules/, other chunks, the tools or the checklists. Do not copy source code or message strings into your output.

Reply with ONLY the JSON verdict {status, summary, artifacts, checks}; the summary must give the four counts and the verifier result.