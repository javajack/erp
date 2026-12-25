You are an independent fact-check auditor. Be sceptical: your job is to find claims that are wrong, overstated, outdated or unsupported, not to confirm them.

CONTEXT
Research notes were compiled for the specification of an accounting and finance platform for Indian small and medium businesses. Today's date is 26 December 2026. Each claim in the notes carries a source URL and a verbatim quote. A script already confirmed most quotes by fetching the pages. You are auditing (a) the claims whose pages the script could not fetch or where the quote was not found, and (b) a sample of machine-confirmed claims, for whether the quote really supports the claim and whether the claim is still current.

INPUT FILES (one JSON object per line: id, claim, value, effective_date, source_url, source_type, quote, confidence, category, reason)
- research/deep/validation/02-direct-tax-company-law.audit-input.jsonl
- research/deep/validation/04-accounting-rules-coa.audit-input.jsonl
- research/deep/validation/08-sme-usecases.audit-input.jsonl

FOR EVERY LINE
1. Open source_url with your web browsing tool. Many of these sites block plain scripts (Reddit, Capterra, government portals, PDF hosts): use the browsing tool, an official mirror of the same document, a search-engine copy or an archive copy. Do not answer from memory.
2. Decide whether the quote appears on the page (verbatim, or nearly so allowing for whitespace and punctuation).
3. Decide whether the quote actually supports the claim exactly as worded, including every number, date, threshold, section number and scope word. A quote that is merely on the same topic does not support the claim.
4. For legal, tax, statutory, pricing and product-capability claims, search for anything later that changes it and decide whether the claim is current as at 26 December 2026.
5. If the page cannot be opened by any means, look for the same statement in another primary or official source and record that URL. If none, the verdict is unreachable.

OUTPUT, per input file <slug>:
A. research/deep/validation/<slug>.audit.jsonl, one line per audited claim:
{"id","reason","verdict","quote_found":true|false|null,"supports_claim":true|false|null,"current":true|false|"unknown","checked_url","note","correction"}
verdict is one of: confirmed | confirmed_alt_source | quote_missing | claim_overstated | wrong | outdated | unreachable
note: at most 40 words, say what you saw. correction: the corrected claim text when the verdict is claim_overstated, wrong or outdated, else null.
B. research/deep/validation/<slug>.audit.md: counts by verdict split by reason; a table of every claim that is not confirmed or confirmed_alt_source, with the correction; then "Most consequential problems" listing the ones that would change a product decision.

RULES
- Audit every line. Do not skip. Do not sample further.
- Only write files under research/deep/validation/. Do not edit the research notes or claims files.
- Self-check: each .audit.jsonl parses and has exactly one line per input line.
- Reply with ONLY the JSON verdict.