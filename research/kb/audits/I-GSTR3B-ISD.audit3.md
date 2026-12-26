# I-GSTR3B-ISD audit, round 3

Audited 26 December 2026 by reading the pinned sources. Nothing was executed or imported from them.

## Counts

| Verdict | high | medium | low | none | total |
|---|---|---|---|---|---|
| faithful | 0 | 0 | 0 | 25 | 25 |
| incomplete | 0 | 0 | 5 | 0 | 5 |
| inaccurate | 0 | 0 | 0 | 0 | 0 |
| wrong-citation | 0 | 0 | 0 | 0 | 0 |

- Rules sampled: 30.
- Dispositions sampled: 0 (the input list is empty, so the dispositions were not tested in this round).
- Functions checked for completeness: 4. Three have no uncaptured behaviour; one has one (below).
- Gap scope of the incomplete rules: in-cited-lines 3 (192, 304, 367), not-covered 2 (276, 365).

## High-severity findings

None.

## Low-severity findings

- I-GSTR3B-ISD-192: The cited JSON has two material attributes the statement leaves out: gst_treatment is no_copy (bill_of_entry_item.json 224-233), so it is not only the tax rates and amounts that are omitted from copies; and there is an editable item_name field (53-57).
- I-GSTR3B-ISD-276: The step "ask the portal for the fiscal year's filing list" goes through update_gstr_returns_info (gstin_info.py 355-391), which also queues process_gstr_returns_info after commit and so creates or updates GSTR-1 and GSTR-3B GST Return Log filing status, acknowledgement number and date. That write is a side effect of a GSTR-2B download that no rule in the package states. A failed query is logged and swallowed (throw=False). The rest matches gstr_2/__init__.py 164-242 and 295-314.
- I-GSTR3B-ISD-304: amend_text (template_exporter.py 134-135) writes the literal cell values "Amendment" (for A) and "Addition" (for G or D). The statement says A "means modification" and gives neither literal, so an implementer could print a different word. percent_text (130-131) also appends a % sign, only implied. Everything else matches 107-127.
- I-GSTR3B-ISD-365: The merge step the rule names (general_ledger.py 202-203 into merge_similar_entries, 351-362) also drops every row whose debit and credit both round to zero. For a Bill of Entry this removes zero customs-duty and zero tax rows before the row count test at 52-68; ISD posting skips merging. No rule in the package states the removal.
- I-GSTR3B-ISD-367: Each reversal row has its remarks replaced with "On cancellation of " followed by the voucher number (general_ledger.py 836, inside the cited range). The rule, which describes how reversals are marked, does not say so. The swap, immutable-ledger dating and nonzero test match 728-846.

## Completeness finding

- ISDRecipientInvoice.reconcile_distributed_amounts: Effective tolerance boundary: the difference of the two rounded aggregates is compared with 0.01 as a raw float (isd_recipient_invoice.py 222-224), so a one-paisa difference is rejected for many value pairs (100.00 against 100.01, 1.00 against 1.01) and accepted for others (0.01 against 0.02). I-GSTR3B-ISD-171 says a 0.01 difference is allowed. This also bears on I-GSTR3B-ISD-171, which was not in the rule sample and so has no verdict of its own. The boundary follows from binary floating-point arithmetic on the code as read.

## Pattern

No field is systematically misread. The gaps are small omissions of one detail: a field flag or output literal in descriptive rules (192, 304), and an effect inside a called or cited routine (276 return-log writes, 365 zero-row removal, 367 replaced remark).
