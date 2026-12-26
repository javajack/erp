# Notes for gst-transactions (parts 1 to 3)

## Outputs
- gst-transactions.md (order 10), gst-transactions-2.md (order 11), gst-transactions-3.md (order 12)
- 100 requirements, GST-R-001 to GST-R-100. check_synthesis.py: OK on all three.

## Read
- Chapters in full: I-TXN, I-EINV-EWB, I-CONST-SETUP.
- I-TXN records: all (001-332, there is no 056).
- I-EINV-EWB records: all.
- I-CONST-SETUP records: C001-C153 and C458-C552. C154-C457 (code lists and custom field definitions) not opened.
- Record fields read: statement, conditions, steps, formula, settings, errors, edge_cases, porting_notes, open_questions. tests used for hints. ledger_effects checked only for the I-TXN posting rules.
- Also: docs glossary and compliance/gst, research 13 (selected sections) and claims 13 and 01 (confirmed, or high confidence without verdict).

## Unsure
- Traceability test hints come from test symbol names on cited rules; no test was opened or run.
- A consistency re-read covered about a dozen requirements against records, not all 100.
- Design decision items are proposals.
- Competitor section is thin: it rests on vendor help and API claims in research 13, not a product comparison.
- Advance tax on goods versus services (claim 01-043) conflicts with the source applying advance GST without that split; needs a legal decision.

## KB errors, contradictions and oddities
- I-EINV-EWB-118 and I-EINV-EWB-468 describe the same block-flag behaviour; 468 calls it a defect.
- I-TXN-332 (browser) reports a problem for an unknown GSTIN where the server rule I-TXN-065 passes.
- I-EINV-EWB-305 and I-EINV-EWB-318 treat a missing creation time as now, I-EINV-EWB-336 blocks on it.
- I-EINV-EWB-403 and I-EINV-EWB-303: per-document e-way bill switches exist only in the browser.
- Reason codes differ between IRN (I-EINV-EWB-191) and e-way bill (I-EINV-EWB-305) for Data Entry Mistake and Order Cancelled; confirmed in both, recorded as is.
- Research 13 claim 13-224 is worded as "active waybill prevents IRN cancellation" with a value of 24 hours from generation; the value and the statement describe two different things.
