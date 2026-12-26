# E-CTL-MISC audit (round 3), 27 December 2026

Rules judged: 30. Dispositions sampled: 0. Functions checked: 4.

## Counts

| Verdict | Count |
|---|---|
| faithful | 27 |
| incomplete | 2 |
| inaccurate | 1 |
| wrong-citation | 0 |

| Severity | Count |
|---|---|
| high | 0 |
| medium | 1 |
| low | 2 |
| none | 27 |

## High-severity findings

None.

## Medium and low findings

- E-CTL-MISC-152 (incomplete, low): Lines 120-129 of website_list_for_contact.py hold two branches the statement does not give. A request for quotation returns from its own supplier query (line 122), so the condition that other request filters are kept is false for that type. In custom mode with no party, ignore_permissions is turned back off and every filter is cleared (127-129); the statement only says what a normal list does. Companion rules E-CTL-MISC-153, 156 and 178 state both, so the risk is limited to reading this rule alone.
- E-CTL-MISC-056 (inaccurate, medium): The claim covers both outstanding documents and party details. For party details (payment_entry.py 2968-2970) the permission type is select when the user holds only select permission on the party type, otherwise read; only the outstanding lookup (2546-2548) always checks read. The cited range covers only the latter.
- E-CTL-MISC-160 (incomplete, low): Lines 293-305 return None for the side that does not apply to the type (suppliers only when there is a supplier field, customers only when there is a customer field and no supplier field). The statement says the user gets both sets and that others get empty sets. E-CTL-MISC-161 states this masking.

## Completeness check

- make_variant_based_on_manufacturer: 6 behaviours, 0 missing. Reuse, field copy (variant_of and description via E-CTL-MISC-034/037), code with numeric suffix, mandatory bypass, Item Manufacturer row and return are all captured.
- get_party_advance_accounts: 5 behaviours, 0 missing. Party type check, currency set, narrowing by row account, empty result and query are captured by E-CTL-MISC-112/113.
- get_webform_transaction_list: 4 behaviours, 0 missing. Filter default, per-Link-field restriction with blank allowed, custom lookup and final permission-checked list are captured by E-CTL-MISC-150/177/178.
- get_columns: 4 behaviours, 0 missing. Filter validation call, column layout, query context and company currency are captured by E-CTL-MISC-115/116; validation detail belongs to other rules.

## Patterns and limits

The few errors are summaries that flatten a branch present in or next to the cited lines (permission type, custom mode, the non-applicable party side). No systematic field misreading. The dispositions sample in the input is empty, so none were judged. Behaviour was read statically; framework rendering of an empty in-list (E-CTL-MISC-090 open question) was not checked.
