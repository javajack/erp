You are continuing work on package <PACKAGE-ID> (<title>) of a knowledge base of ERP business logic. The full instructions are in research/kb/extracted/_queue/prompts/kb-<PACKAGE-ID>.md. Read that file in full first and follow every rule in it.

A previous run stopped before its self-check passed. Run:  python3 -I research/kb/_tools/verify_rules.py <PACKAGE-ID>
and read research/kb/verification/<PACKAGE-ID>.json for the full list of errors and uncovered items.

Fix every reported problem properly, by reading the source code concerned:
- A value or identifier "not in the cited lines": find where the code shows it and add that citation, or remove the unsupported detail. Never delete true content just to pass when the code supporting it exists.
- A refusal site not listed: read it and add the error to the rule, or write a separate rule for it.
- Uncovered functions, refusal sites or document types: read them and write the missing rules (or an honest disposition).
- A heavily branched function with too few rules: read it again and write a rule for each distinct behaviour.
- If the rules file, the dispositions file or the chapter research/kb/domains/<PACKAGE-ID>.md is missing or clearly unfinished, complete it as the instruction file requires.
Re-run the verifier until it prints RESULT PASS. Do not edit the tools or the checklists. Never execute code under sources/. Do not use the web.

Reply with ONLY the JSON verdict {status, summary, artifacts, checks}; the summary must give the final verifier line.