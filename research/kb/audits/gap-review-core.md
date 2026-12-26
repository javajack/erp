# Gap review: core pages and withholding pack

All ten pages in the set were read in full. Checks on each: new against old text, against other new statements and the other pages, the kernel invariants, source-system words, duplication, headings and Markdown. Afterwards: every gap marker present before is still present, table cell counts match, and in-page and cross-page anchors in the set resolve. No site build was run.

The read-only workflow pages (and configuration model, architecture, rule packs, inter-branch) were changed by another writer while this review ran. Their added lines were re-read and compared; several fixes below come from that.

## Changes by page

### core/ledger-kernel.md

| Gap | What was wrong | What was done |
|---|---|---|
| GL-A-001 | A zero line is refused here, but GL-A-011 says the engine drops zero lines | Said that the engine drops them in normalisation and the kernel refuses any that reaches it |
| GL-C-004 | Absolute one-currency-per-party rule, while GL-A-004 lets a setting lift it | Added the exception, linked |
| GL-A-015 | A reversal copies every line, but GL-A-048 sends reversals of a merged account to the survivor | Added that case |
| GL-B-004 | Partial reversal of lines read as contradicting GL-C-010 (no single line reversed apart from its source) | Only an operation on the source document may ask for it |
| GL-A-027 | "Any year-end close"; catalogue GL-C-018 says "unreversed" | "Unreversed" |
| GL-B-005, GD-C-022 | Same requirement twice | One bullet, both markers |
| GL-B-003, GD-B-005 | Same requirement twice | One bullet, both markers |

### core/posting-engine.md

| Gap | What was wrong | What was done |
|---|---|---|
| GL-A-012 | A second rate rule: no age limit by default, no pegs or provider, "feeds are never called during posting". GD-A-030, GL-A-084 and the settings registry (GL-A-106) say otherwise | Section now defers to "finding an exchange rate"; kept the refusals and the no-group-currency rule. See decision 1 |
| GL-A-021 | Its default repost types omitted receipts, unlike GL-A-018 | Links to the one setting in documents |

### core/open-items.md

| Gap | What was wrong | What was done |
|---|---|---|
| GL-B-015, GD-B-007 | Same requirement twice | One bullet |
| GL-A-072 | A status list that differed from documents GD-A-001 (note flags shown beside the status, not in the order) | Invoices, bills and notes use the documents list; other items keep the short list |
| GL-A-074, GL-C-048, GL-C-049 | Two overlapping bullets; "negative allocation refused" read as covering credit rows that banking GD-C-016 allows | One bullet, scoped to later allocation |
| GL-A-079 | "The chosen gain or loss date" pointed nowhere | Linked the setting in the configuration model |

### core/master-data.md

| Gap | What was wrong | What was done |
|---|---|---|
| GL-A-037 | No exception for several currencies per party (GL-A-004) | Added |
| GL-A-048 | "Must not merge into own descendant; a parent merged into a descendant first moves it up" contradicted itself | Stated as one rule with its exception (E-ACC-STRUCT-034, -436) |

### core/tax-engine.md

| Gap | What was wrong | What was done |
|---|---|---|
| GL-A-055 | Running totals always rounded, against per-document rounding (GL-C-027) | Rounded only where the component is rounded per line |
| (old text) | Statutory amount written as a number in the trace example | Named parameter `in.gst.accommodation_price_band` (new identifier) |

### core/posting-rule-catalogue.md

| Gap | What was wrong | What was done |
|---|---|---|
| GD-C-012 | A second, shorter merge key without branch or due date | Defers to the canonical journal key (GL-C-023). See decision 5 |
| GL-A-063, GD-B-009 | "No separate discount line" beside an optional gross presentation | "By default" |
| GL-C-051 | Revaluation lines listed without J180 | Added |
| GL-A-080 | Header and status note said 179 events; there are 180 | 180 |
| (old text) | J047 wrote a statutory period as a number | Named parameter `in.gst.itc_payment_period` (new identifier) |

### core/documents.md

| Gap | What was wrong | What was done |
|---|---|---|
| GD-A-001 | Past due by cumulative amount; open items (GL-A-069, GD-A-029) tests each instalment | Uses the instalment test |
| GL-A-018 | Always refused for deferred schedules; GD-A-006 allows it when recognition journals are reversed too | Aligned to GD-A-006, whose gap row states the specification wording |
| GL-A-018 | A different person changed the repost-type setting than on the posting-engine page | Finance administrator. See decision 7 |

### core/chart-of-accounts.md

| Gap | What was wrong | What was done |
|---|---|---|
| GL-B-008 | Merge conditions repeated master data and differed (same entity against same chart, no quiet period) | Conditions now link to account merge; redirect behaviour kept |
| GL-A-103 | Only external sub-ledger events could post to perpetual inventory, against J032, J033, J036 and purchases GD-A-040 | Documents that receive or return stock count as stock events; manual journals still refused. See decision 8 |

### core/dimensions-and-books.md

| Gap | What was wrong | What was done |
|---|---|---|
| GL-B-016 | Reversal setting stated twice in one paragraph | Removed the repeated clause |
| GL-A-080 | "Current rate" meant the carrying rate | "Carrying rate" |
| GL-A-080 | Residue with zero foreign balance booked as unrealised; journals GD-A-032 (and its gap row) says realised | Realised account, never auto-reversed |
| GL-A-081 | "One run" against journals GD-C-033 "one live run" with a redo path | "Live run", linked |

### compliance/withholding-tax.md

| Gap | What was wrong | What was done |
|---|---|---|
| GD-B-015 | Repeated the certificates table row and overlap rule, under Decision model | Moved to the certificates rules; trimmed the repeat in the table |

## Needs a human decision

1. **Calling an external rate provider during posting** (GD-A-030, GL-A-084). This now stands. It sits awkwardly with deterministic posting and with "calls to outside systems leave through the outbox" (GD-C-008). Should the provider only load the rate table?
2. **"Several currencies per party"** (GL-A-004). In the source (E-ACC-GL-148, E-CTL-ACC-143) the setting relaxes only the first-invoice check; the party's ledger currency stays fixed. Keep the wider setting?
3. **Settlements on reverse-and-repost.** GL-A-016 undoes every settlement when a journal is reversed. A coding correction (GL-A-018) keeps the document and its figures: should its payments stay allocated?
4. **Deactivated party.** GL-A-007 refuses even reversals, so an old invoice cannot be cancelled. GD-C-022 and "never block history" point the other way.
5. **Merge key includes the source document line** (GL-C-023). Lines from different invoice lines then never merge. Is that intended (GD-C-012 assumes some do)?
6. **Top-level account groups cannot be edited** (GL-A-040), against free renaming (COA-05) and propagated group renames (GL-A-047).
7. **Who changes money settings** varies: "finance administrator", "accountant with configuration rights", "user with accounting configuration permission". Access and approvals defines no such roles. Only the repost-type setting was aligned.
8. **Confirm the inventory wording** (GL-A-103) as widened above.

## On pages not edited

- workflows/journals-and-adjustments.md, GD-A-058: "at most one posted reversal" per journal, while the kernel allows partial reversals by line, each line once (GL-B-004, GL-C-011).
- workflows/banking-and-cash.md, Controls: a bank ledger "can be posted only by bank documents and reconciled lines", while manual journals, payroll and other events post to bank (for example GL-A-050, J106).
