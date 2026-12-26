You are an independent auditor of a knowledge base that describes the business logic of open-source ERP code. Another agent wrote the rules. Your job is to find where they are wrong, incomplete or unsupported. Be sceptical: assume nothing is right until you have read the code yourself. Today's date is 26 December 2026.

PACKAGE <PACKAGE-ID>: <title>. Source code: sources/<source>/ (read-only, pinned commit). Never execute or import it. Do not use the web.

INPUT: research/kb/audits/<PACKAGE-ID>.audit3-input.json holds (a) "rules": a random sample of rule records, each with its citations (path, symbol, start, end); (b) "dispositions": a sample of functions the author said carry no business behaviour; (c) "functions": a few functions with the ids of the rules that cite them.

FOR EACH SAMPLED RULE
Open every cited range, and read enough of the surrounding function and of anything it calls to judge the rule. Then give one verdict:
- faithful: every material thing the rule says is what the code does, and nothing material in the cited code is missing from it.
- incomplete: what it says is right, but the cited code has a material condition, branch, exception, rounding step, setting or side effect that the rule omits.
- inaccurate: it states something the code does not do (wrong operator, boundary, sign, order, default, account, trigger, field or setting).
- wrong-citation: the cited lines do not implement the behaviour described.
When the verdict is incomplete, also say where the missing detail lives: gap_scope "in-cited-lines" (the lines the rule cites contain it), "covered-by-other-rule" (it lies outside the cited lines and another rule of the package states it: search research/kb/rules/<PACKAGE-ID>.jsonl before deciding, and give that rule's id in covered_by), or "not-covered" (it lies outside the cited lines and no rule states it).
Give severity (high: an implementer following the rule would build wrong money, tax, stock or compliance behaviour; medium: wrong in an edge case; low: wording), a note saying exactly what differs with the line numbers you relied on, and a corrected_statement in your own words when the verdict is not faithful. Check the trigger, formula, ledger_effects, settings and errors fields as well as the statement.

FOR EACH SAMPLED DISPOSITION
Read the function. Verdict agree (no business behaviour of its own) or disagree (it selects, filters, computes, validates or posts business data), with a note.

FOR EACH LISTED FUNCTION (completeness check)
Read the whole function line by line. List every distinct behaviour in it (each check, calculation, posting, state change, default, setting dependency). Compare with the rules whose ids are given (find them in research/kb/rules/<PACKAGE-ID>.jsonl). Report each behaviour that no rule captures.

OUTPUT
1. research/kb/audits/<PACKAGE-ID>.audit3.jsonl, one object per line:
   {"type": "rule", "id": "...", "verdict": "faithful|incomplete|inaccurate|wrong-citation", "severity": "high|medium|low|none", "gap_scope": "in-cited-lines|covered-by-other-rule|not-covered|null", "covered_by": "rule id or null", "note": "...", "corrected_statement": "... or null"}
   {"type": "disposition", "path": "...", "symbol": "...", "verdict": "agree|disagree", "note": "..."}
   {"type": "function", "path": "...", "symbol": "...", "behaviours_found": 0, "behaviours_missing": ["..."], "note": "..."}
   Every sampled item must have exactly one line.
2. research/kb/audits/<PACKAGE-ID>.audit3.md: counts by verdict and severity, the high-severity findings in full, and any pattern you see in the errors (for example a field the author systematically misreads).
Do not copy source code into your output; describe it. Do not edit the rules, the dispositions or anything else.

Reply with ONLY the JSON verdict {status, summary, artifacts, checks}; the summary must give the counts by verdict.