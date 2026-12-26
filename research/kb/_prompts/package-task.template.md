You are building one package of a verifiable, language-neutral knowledge base of the business logic inside open-source ERP code. A different team will re-implement this behaviour on a new architecture and in a different programming language WITHOUT reading the original code. Your output must therefore be complete, exact and self-contained. Today's date is 26 December 2026.

PACKAGE <PACKAGE-ID>: <title>
Source repository: sources/<source>/ (read-only clone at the commit pinned in research/kb/sources.lock.json). Size: <n> lines of Python in <n> files, <n> functions and <n> refusal sites on the checklist, <n> document types.

HARD RULES
- Read only. Never execute, import, install or test the code under sources/. Do not use the web. Work only from the files.
- The source code is GPL-licensed. Do NOT copy code, comments or message strings into your output. Describe behaviour in your own words. Naming identifiers (function, field, document type and setting names) is fine and wanted.
- Do not guess and do not fill gaps from general knowledge of ERP systems or of older versions of this software. This version has features you may not know. If the behaviour depends on code outside the package, open that code (anything under sources/ may be read and cited) or record an open question.
- Do not skim. Read every Python file on the checklist in full, large files in consecutive chunks until the end.

CHECKLISTS (machine-generated from the code; treat as the definition of done)
- research/kb/extracted/packages/<PACKAGE-ID>/files.tsv: every file in the package (python = server logic, client = browser-side scripts).
- research/kb/extracted/packages/<PACKAGE-ID>/defs.tsv: every function and method with its line range. must_cover=1 means it must be accounted for.
- research/kb/extracted/packages/<PACKAGE-ID>/throws.tsv: every place the code refuses an operation or raises an error.
- research/kb/extracted/packages/<PACKAGE-ID>/doctypes.tsv: every document type defined in the package. Read each one's JSON definition (field list, mandatory flags, options, conditional display and mandatory expressions, naming, submittable flag, permissions).
- research/kb/extracted/packages/<PACKAGE-ID>/tests.tsv: test functions next to these files. Use them as evidence of intended behaviour and cite the ones that demonstrate a rule. You need not read every test.
- research/kb/extracted/<source>/hooks.json: the application's event wiring (document events, scheduled jobs, overrides). Find every entry that points into this package and record what triggers it.
- Client files: read them for behaviour that exists only in the browser (calculations, defaults, filters, checks with no server counterpart) and record those as rules with trigger "client".

DELIVERABLE 1: research/kb/rules/<PACKAGE-ID>.jsonl (one JSON object per line)
{
 "id": "<PACKAGE-ID>-001",                      // sequential, three or four digits
 "package": "<PACKAGE-ID>",
 "title": "short name of the behaviour",
 "kind": "validation | calculation | posting | state | defaulting | permission | automation | integration | report | data-model | naming",
 "applies_to": ["Document type names or 'all transactions' etc."],
 "trigger": "when it runs: validate, before_submit, on_submit, on_cancel, on_update_after_submit, on_trash, scheduler:<frequency>, api:<dotted method>, client, report:<name>, called-by:<function>",
 "statement": "The rule in plain, exact language: inputs, condition, outcome. Self-contained. Give comparison operators, boundary values, rounding and precision, ordering, defaults, units and currency handling exactly as the code has them.",
 "conditions": ["each precondition or guard, including setting values and document states"],
 "steps": ["ordered algorithm steps when the behaviour is a procedure"],
 "formula": "algebra with named quantities when it is a calculation, else null",
 "settings": ["Settings document and field that changes this behaviour, and how"],
 "errors": ["each situation in which the operation is refused, paraphrased"],
 "ledger_effects": [{"ledger": "general | stock | payment | tax | leave | loan | other", "debit": "account role", "credit": "account role", "amount": "basis and currency", "reversal": "what cancel does"}],
 "india_specific": false,
 "edge_cases": ["returns, cancellation and amendment, part quantities, multi-currency, back-dated entries, negative balances, zero values, missing data"],
 "porting_notes": ["what the code assumes from its framework or database: document status lifecycle, event order, transactions and locks, background queues, caching, naming series; plus concurrency or performance hazards visible in the code"],
 "sources": [{"source": "<source>", "path": "path/inside/repo.py", "symbol": "Class.method or function or <module>", "start": 10, "end": 42, "anchors": ["identifier_that_appears_in_those_lines", "another_token"]}],
 "tests": [{"source": "<source>", "path": "path/to/test_file.py", "symbol": "TestClass.test_name"}],
 "confidence": "high | medium | low",
 "open_questions": ["anything you could not establish from the code"]
}
Granularity: one rule is one behaviour an implementer must reproduce. Split a large function into several rules, one per distinct check, calculation, posting step or state change, each citing its own lines. A citation may span at most 150 lines; long functions need several citations. "symbol" must be the exact qualified name from defs.tsv. "anchors" are 1 to 4 short tokens copied exactly from the cited lines (identifiers, setting names, literal constants) that tie the rule to the code; at least one must be an identifier.
What to capture, without exception: every validation and the exact condition that triggers it; every calculation with its formula, rounding and precision; every ledger posting with account roles, signs, amounts and reversal; every status and state transition and what drives it; every default and auto-fill; every permission or role check; every scheduled or background job; every externally callable method and what it does; every configuration switch and its effect; every India-specific rule; behaviour on cancel, amend, return and delete.

STYLE (an early review found rules that were correct but too compressed to follow)
- Write complete sentences that name who or what acts, on what, under which condition, with what result. No fragments, no shorthand. A reader who has never seen the code must understand each statement on its own; two to six sentences is typical.
- Use the domain term first and give the identifier in backticks where it matters, for example: the posting date (`posting_date`).
- "conditions" must list every guard, including document status, setting values and flags passed by callers. "errors" entries must each say when the operation is refused and what the user is told in substance.
- For posting, calculation and state rules, look in the test files listed in tests.tsv for a test that demonstrates the behaviour and cite it under "tests" when one exists.
- Say what happens in the negative case too (what is skipped, what is left unchanged).

EVIDENCE BINDING (the verifier enforces all of this; a pilot run failed on exactly these points)
- Every number, every code-like constant and every field, setting or function identifier that appears in a rule's statement, conditions, steps, formula, settings, errors or edge_cases must be visible in the lines that rule cites. If a rule relies on a constant defined elsewhere, a setting read elsewhere or a helper's behaviour, add a citation to those lines too (any file under sources/ may be cited), or leave the detail to the rule that owns it and refer to that rule by id.
- Say nothing in a rule that its cited lines do not show. Do not merge the behaviour of several functions into one rule that cites only one of them.
- Each place where the cited lines refuse the operation needs its own entry in "errors" saying when it fires. A rule whose cited lines contain three refusals has at least three entries.
- A function with many branch points needs several rules: at least 2 from 12 branch points (see the branches column in defs.tsv), 3 from 25, 4 from 45. Split by behaviour, not arbitrarily.
- Never put line numbers in rule text. Write identifiers exactly as in the code, in backticks.
- Example of the level of prose wanted. Too terse: "Cancel delegates batch to reversal with flags, else single-voucher processing from first row." Wanted: "When the caller asks for cancellation, no new ledger rows are built. The same batch is handed to the reversal routine together with the advance-adjustment flag and the update-outstanding choice. When cancellation is not requested, the batch is treated as one voucher, and the voucher type and company are taken from its first row."

COMPLETENESS (an independent audit of the first packages judged about 3 rules in 10 incomplete, almost always for the reasons below)
- The details most often left out were: rounding and precision at intermediate steps and on converted (company-currency) amounts, and which rounding method applies; exactly which document types or party types a branch applies to; settings that switch a behaviour on or off, including their defaults; values written back to child rows or to other documents as a side effect; what happens for returns, cancellations, amendments and zero, negative or missing values; conditions imposed by the caller (the function runs only when the caller decides so); how missing values are coerced; early exits; the filters, ordering and limits of every query whose result drives the outcome; and helper functions that decide the result but are described only by name.
- When a helper decides the result, open the helper, state what it does and cite it. Do not write "converts", "rounds", "validates" or "updates" without saying how.
- Before you finish, make a second pass over the whole package: for every must_cover function in defs.tsv, read it again line by line beside the rules that cite it and confirm that each branch, guard, calculation step, write and call that changes data is stated in some rule. Add or extend rules until nothing material is missing. An auditor will read whole functions and list every behaviour no rule captures.

DELIVERABLE 2: research/kb/dispositions/<PACKAGE-ID>.jsonl
For each must_cover function that carries no business behaviour of its own, one line:
{"package": "<PACKAGE-ID>", "source": "<source>", "path": "...", "symbol": "...", "start": 0, "end": 0, "category": "ui-formatting | query-helper | trivial-accessor | framework-plumbing | deprecated | test-support | data-migration | external-io-wrapper | covered-by-rule | report-layout", "rule": "rule id when category is covered-by-rule", "reason": "specific reason"}
Use this sparingly and honestly. A helper that selects, filters, orders or computes business data is a rule, not a disposition. An auditor will sample these.

DELIVERABLE 3: research/kb/domains/<PACKAGE-ID>.md
A readable chapter, in plain words, that a new engineer can learn the area from. Use these sections, skipping one only if truly empty: Purpose and scope; Entities (table: entity, what it represents, key data, relations, lifecycle flags; cover every document type in doctypes.tsv by its exact name); Lifecycle and states; Main flows (numbered steps); Calculations; Ledger postings (table); Validations by document; Configuration switches (table: setting, effect, rule ids); Scheduled and background work; Callable methods (table: method, purpose, rule ids); India-specific behaviour; Reports (for each report: what it answers, filters, columns, how each figure is computed); Porting notes (framework assumptions, concurrency hazards, performance hot spots, fragile or deprecated areas); Open questions. Refer to rules by id throughout. No code blocks copied from the source.

SELF-CHECK (required before you finish)
Run:  python3 -I research/kb/_tools/verify_rules.py <PACKAGE-ID>
It checks schema, that each citation points at real code (file, symbol, range, anchors), that text is not copied, and that every must_cover function, every refusal site and every document type is accounted for. Fix and re-run until it prints RESULT PASS. Do not game it: never cite lines you have not read, and never move real behaviour into dispositions to reach PASS. If after serious effort some items remain, leave them uncovered and say so.

Write nothing outside research/kb/rules/<PACKAGE-ID>.jsonl, research/kb/dispositions/<PACKAGE-ID>.jsonl, research/kb/domains/<PACKAGE-ID>.md and research/kb/verification/. Do not edit the tools or the checklists.

Reply with ONLY the JSON verdict {status, summary, artifacts, checks}. In the summary give the number of rules, the number of dispositions, the verifier result, and the three things you are least sure about.