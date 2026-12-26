# E-ACC-GL audit, round 3

Sample: 30 rules, 0 dispositions, 4 functions. All cited code was read in the pinned sources; nothing was executed.

## Counts

| Rule verdict | Count |
|---|---|
| faithful | 26 |
| incomplete | 3 |
| inaccurate | 1 |
| wrong-citation | 0 |

Severity: high 1, medium 2, low 1, none 26. Dispositions: none sampled. Functions: 4 checked, no uncaptured behaviour found.

## High severity

**E-ACC-GL-402 (Stock and asset batch selection), incomplete, not covered.** The cited Asset.make_gl_entries (asset.py 1114-1160) is described as posting whenever date, amount and purchase document conditions hold. Its only submit caller (asset.py 270-275) also requires the asset not already booked, not a Composite Component, and validate_make_gl_entry (1041-1076) to be true; the later bulk path at 1334 applies that same check. For noncomposite assets it skips when there is no purchase document, when a stock-updating purchase invoice already posted to the fixed asset account, or when work in progress was not booked by the purchase document. No E-ACC-GL rule states these gates. Following the rule would debit the fixed asset a second time. The missing fixed asset account error (1090-1098) is also absent.

Correction: Keep the controller batching behaviour as stated. Book an asset only if it is not yet booked, is not a Composite Component and passes the eligibility check: composite assets pass to the capitalization test; other assets need a purchase document; a stock-updating invoice must not already have posted to the fixed asset account and must have posted to work in progress; a receipt needs a work-in-progress account and a posting to it. Then apply the date, amount and capitalization conditions, post work-in-progress credit and fixed asset debit, and mark the asset booked. A missing fixed asset account refuses the operation.

## Other findings

- E-ACC-GL-421 (medium, not covered): The Sales Invoice customer handler continues after the cited lines (sales_invoice.js 488-511): with a customer set it looks up loyalty programs, asks the user to choose when more than one is returned, and when exactly one is returned sends a write that assigns it to the customer. The rule omits this side effect and no E-ACC-GL rule states it.
- E-ACC-GL-277 (medium, in cited lines): The preliminary query also excludes delinked payment ledger rows (utils.py 2560). The rule lists the restrictions but omits this one, so including delinked rows would change shortlist balances and which invoices are returned. Other parts match 2544-2575 and the caller limit at payment_reconciliation.py 404.
- E-ACC-GL-441 (low): Purchase Receipt mapping does not set supplier terms before loading the mapped invoice. purchase_receipt.py 1886 builds the invoice document first, line 1887 then overwrites its terms template with the supplier lookup, and 1889 fills missing values. The rest matches party.py 756-775 and the three set_missing_values callers.

## Pattern

The two "not covered" gaps are at the edge of a cited range: the caller that decides whether a cited posting method runs (402), and the tail of a cited event handler (421). Rules that describe a posting or event function should be checked against its callers and its whole body. No field or setting was found to be systematically misread.
