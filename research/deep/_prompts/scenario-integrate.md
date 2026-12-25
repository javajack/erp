You are integrating two new scenario catalogues into an existing specification. Today's date is 26 December 2026. No web research is needed; work only from the files named.

FILES
- docs/src/content/docs/workflows/sales-scenarios.md and purchase-scenarios.md (scenario catalogues S01 to S40 and P01 to P40).
- docs/src/content/docs/core/posting-rule-catalogue.md (rules J001 to J163, six-column tables, a "Review notes" section).
- docs/src/content/docs/core/chart-of-accounts.md (role library with ids such as A099, L..., E..., I..., X...).
- docs/src/content/docs/workflows/sales-and-receivables.md, purchases-and-payables.md, banking-and-cash.md, finance-routines.md.
- docs/src/content/docs/compliance/gst.md, withholding-tax.md.
- docs/src/content/docs/roadmap/verify-before-build.md.
- research/deep/validation/11-ar-ap-scenarios.audit.jsonl (independent audit of the new claims: verdict, note, corrected_claim).
- research/deep/validation/spec-fixes.md (section "Unresolved high-stakes findings").
Do not touch anything under docs/src/content/docs/evidence/ or research/deep/claims/.

TASKS
1. Audit corrections. For every row in 11-ar-ap-scenarios.audit.jsonl whose verdict is not confirmed or confirmed_alt_source (claims 11-046, 11-049, 11-064, 11-102, 11-111, 11-114, 11-025, 11-030, 11-088 and any other), find each sentence in the two scenario pages that relies on that claim and make it agree with the corrected claim (for 11-046 state the rate applicable from 1 November 2026 and note the earlier figure as historical). Keep edits minimal.

2. Posting rules. The scenario pages contain 25 places marked "No catalogue rule: proposed entry". For each:
   a. If an existing rule J001 to J163 already covers the entry (check carefully, for example realised exchange differences on settlement, branch allocations, advances), replace the marker with that rule id and its one-line entry.
   b. Otherwise add a new rule, numbered J164 onward, to posting-rule-catalogue.md in a new group "### Additions from the scenario catalogues" placed as the last group before "## Worked tests", using the same six columns as the other groups and the chart's account role names. Each entry must balance and must clear (say which later rule or leg clears any clearing or receivable account it opens). If a needed account role does not exist in chart-of-accounts.md, add it in the right group with the next free id in that group's sequence and the same columns.
   c. In the scenario page replace "No catalogue rule: proposed entry" with the new rule id in backticks followed by the entry, in the same style as the other rule references on that row.
   d. Add one worked numeric check per three or four new rules to "## Worked tests" or a short list under the new group, showing debits equal credits.
   Update any sentence in the catalogue that states the number of rules or the id range, and the same in start/, core/ or evidence/validation pages only if they state "163" as the rule count (do not edit evidence/ pages; just list them in your summary).

3. Illustrations. Near the top of each scenario page, after "How to read a scenario", add a section "Which scenario applies" with one Mermaid flowchart (flowchart TD or LR, at most 22 nodes) that routes a reader from the basic facts of a transaction to the scenario groups and ids. Sales: who the buyer is, where the supply goes, what is supplied, whether money came first, whether a correction. Purchases: supplier registered or not, domestic or import, goods or service or asset, reverse charge, withholding, correction or settlement. STRICT Mermaid rules, because earlier diagrams failed to parse: node ids are plain letters and digits; every label is inside square brackets or curly braces for decisions; labels contain only letters, digits, spaces, commas, hyphens and <br/>; no semicolons, colons, quotes, parentheses, ampersands, slashes, percent signs or rupee signs anywhere in labels; edge labels use the form A -- yes --> B with plain words. Use a fenced block that starts with three backticks and the word mermaid.

4. Cross-links, so that each use case is found from the right place.
   - In workflows/sales-and-receivables.md add a section "Scenario catalogue" before the Requirements section: a table mapping each stage or topic of that page to the relevant scenario ids as links of the form [S10](/workflows/sales-scenarios/#anchor). Use the exact heading anchors of the scenario page (lower case, spaces to hyphens, punctuation removed, as Starlight generates them; copy the anchors already used in that page's own Scenario index).
   - Same in workflows/purchases-and-payables.md for P scenarios.
   - In compliance/gst.md and compliance/withholding-tax.md add a short "Worked scenarios" paragraph or table near the end (before Evidence or Requirements) pointing to the scenarios that exercise each rule family.
   - In workflows/banking-and-cash.md add one line linking the receipt, payment-run and foreign-currency scenarios.
   - In workflows/finance-routines.md, in the daily and weekly tables where an activity matches a scenario, no table change; just add one sentence under the "Every day" heading linking the two catalogues if not already present.

5. Open questions. In roadmap/verify-before-build.md add two sections at the end:
   - "## From the invoice and payables scenarios": the open questions listed in the "Not verified" sections of both scenario pages, as a table (scenario link, open question).
   - "## Left open by the consistency review": the items under "Unresolved high-stakes findings" in spec-fixes.md, as a table (page link, what is not verified), written for a reader, without finding numbers.

QUALITY RULES
Plain Markdown, plain words, no em dashes, no curly braces outside code and Mermaid decision nodes, escape pipes in table cells, keep every table's column count consistent. Do not add any tax or legal fact. Run the site build yourself (cd docs && npm run build) and fix anything you broke. Verify that every J id you cite exists in the catalogue and every internal link target exists.

Reply with ONLY the JSON verdict {status, summary, artifacts, checks}. In the summary state how many markers were mapped to existing rules, how many new rules and new account roles were added, and the final rule id.