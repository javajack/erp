# E-STK-LEDGER audit, round 3 (26 December 2026)

## Counts

Rules sampled: 30.

| Verdict | Count |
|---|---|
| faithful | 26 |
| incomplete | 4 |
| inaccurate | 0 |
| wrong-citation | 0 |

| Severity | Count |
|---|---|
| high | 0 |
| medium | 0 |
| low | 4 |
| none | 26 |

Incomplete by gap scope: covered-by-other-rule 2, in-cited-lines 1, not-covered 1.

Dispositions sampled: 0 (the input list is empty).

Functions checked: 4. Behaviours missing: 0.

## High-severity findings

None.

## Low-severity findings

- E-STK-LEDGER-180 (covered-by-other-rule, E-STK-LEDGER-181): The formula and order of fallbacks are right (lines 316-322, 575-579). The trigger names only issue_from_batch and issue_serial; issue_from_pool also calls the fallback when the pool is empty and has no remembered rate (line 329).
- E-STK-LEDGER-411 (covered-by-other-rule, E-STK-LEDGER-408): The per-batch averaging (lines 1112-1131) runs only when the movement quantity is not positive; for a positive quantity the value change is the bundle total_amount and no batch rate is computed (serial_batch_bundle.py:941-944, not cited). The rule does not state this limit.
- E-STK-LEDGER-514 (not-covered): Lines 1153-1232 match what is said. Not stated: how the two accounts are resolved (stock_controller.py:3691-3714, not cited): Item Defaults, then Item Group, then Brand, chosen on whether the debit account is set, with any still blank field taken from Company. No rule in this package states it (E-CTL-STOCK-444 in another package does). The project is also set from the group or the voucher (line 1207).
- E-STK-LEDGER-334 (in-cited-lines): Lines 2829-2847 match. The cited lines 2865-2909 also filter by item_code and warehouse (only when truthy) and, when no posting instant is supplied, default a missing date to 1900-01-01 and a missing time to 00:00. The rule omits the item and warehouse scope and both defaults; E-STK-LEDGER-335 and 336 state them.

## Patterns

- No operator, sign, default, field or account was found misread in the sample.
- The package splits one function across several rules. Read alone, a rule can lack a limit or follow-on step that its neighbour states (411/408, 180/181, 334/335-336). Cross-references would help an implementer.
- Where a later or neighbouring step is stated by another rule and does not change the meaning of the sampled rule (016, 075, 082, 225, 488), the rule was judged faithful and the note names the other rule. A stricter reading would count these as incomplete.
- E-STK-LEDGER-477 (7 rules in the package use the same wording) says the logic runs only on an uncached replay refresh. That is true of the replay path, but the same Stock Entry code also runs when the document is rated. The wording could be read as excluding that; rewording to "on the replay path" would remove the doubt.

## Limits of the check

- Judgements come from reading the code; nothing was executed.
- For E-STK-LEDGER-477, the nested-yield helper get_secondary_items_from_sub_assemblies (manufacturing/doctype/bom/bom.py) and get_bom_items_as_dict were not opened. The yield-per-unit and required-quantity meanings rest on their callers and on the description in E-STK-ENTRY-003.
- Some other helpers reached only indirectly (for example get_rate_for_return, get_item_defaults and the Item Group and Brand default readers, the FIFO ageing engine behind the closing queues) were not opened; no sampled statement depends on their internals.
