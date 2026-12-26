# E-ACC-REST: audit round 3

Audited against the pinned source in sources/erpnext/ by reading the code; nothing was executed or imported.

## Rules judged: 30

| Verdict | Count |
|---|---|
| faithful | 29 |
| incomplete | 1 |
| inaccurate | 0 |
| wrong-citation | 0 |

| Severity (non-faithful) | Count |
|---|---|
| high | 0 |
| medium | 0 |
| low | 1 |

## Dispositions: 0

The input sample holds no dispositions.

## Functions checked: 4

Behaviours found 29, missing from the cited rules 0.

- `get` (erpnext/accounts/dashboard_chart_source/account_balance_timeline/account_balance_timeline.py): 13 found, 0 missing
- `build_result` (erpnext/accounts/dashboard_chart_source/account_balance_timeline/account_balance_timeline.py): 4 found, 0 missing
- `PartyLink.validate` (erpnext/accounts/doctype/party_link/party_link.py): 4 found, 0 missing
- `address_query` (erpnext/accounts/custom/address.py): 8 found, 0 missing

## High-severity findings

None.

## Other findings

- E-ACC-REST-106 (incomplete, low): Both buttons sit inside the saved-record branch of refresh (customer.js line 163 tests !__islocal; supplier.js lines 125-128 take the else branch), so they never appear on a new unsaved Customer or Supplier. The rule names only the setting and the create permission. The dialog and call details match.

## Patterns

- The only defect in the sample is a visibility condition that sits outside the cited lines (106): the cited range starts at the inner if, inside the saved-record branch.
- Sibling rules split some cited ranges between them (087/088, 070/062/063); each was judged within its own subject.
- The sample had no dispositions, so none were judged.
